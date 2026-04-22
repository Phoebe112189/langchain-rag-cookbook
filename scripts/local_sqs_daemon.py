#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import logging
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, Optional, Tuple
from urllib.parse import unquote_plus

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Local SQS daemon: S3 event -> fetch -> apply graph writes")
    parser.add_argument("--sqs-queue-url", required=True, help="SQS queue URL")
    parser.add_argument("--aws-region", default=None, help="AWS region, optional if provided by env/instance profile")
    parser.add_argument("--poll-interval-sec", type=float, default=1.0, help="Sleep interval between polling loops")
    parser.add_argument("--local-dir", default=None, help="Local directory for downloaded queue files")
    parser.add_argument("--neo4j-uri", default="bolt://localhost:7687")
    parser.add_argument("--neo4j-user", default="neo4j")
    parser.add_argument("--neo4j-password", default="")
    parser.add_argument("--neo4j-database", default=None)
    parser.add_argument("--audit-dir", default="test_outputs/graph_queue")
    parser.add_argument("--log-level", default="INFO")
    return parser


def _parse_s3_event_from_message(message_body: str) -> Tuple[str, str]:
    payload = json.loads(message_body)
    if not isinstance(payload, dict):
        raise ValueError("SQS message body is not a JSON object")

    records = payload.get("Records")
    if not isinstance(records, list) or not records:
        raise ValueError("SQS message does not contain S3 Records")

    rec = records[0]
    if not isinstance(rec, dict):
        raise ValueError("S3 record is not an object")

    event_source = str(rec.get("eventSource") or "").strip().lower()
    if event_source and event_source != "aws:s3":
        raise ValueError(f"unexpected eventSource: {event_source}")

    s3 = rec.get("s3")
    if not isinstance(s3, dict):
        raise ValueError("S3 record missing s3 object")

    bucket = ((s3.get("bucket") or {}).get("name") or "").strip()
    key = ((s3.get("object") or {}).get("key") or "").strip()
    if not bucket or not key:
        raise ValueError("S3 record missing bucket name or object key")
    return bucket, unquote_plus(key)


def _run_cmd(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        cwd=str(PROJECT_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )


def _extract_decompressed_path(fetch_stdout: str) -> str:
    payload = json.loads(fetch_stdout)
    path = payload.get("decompressed_jsonl_path")
    if not path:
        raise ValueError("fetch script output missing decompressed_jsonl_path")
    return str(path)


def _handle_message(
    message: Dict[str, Any],
    *,
    local_dir: Path,
    neo4j_uri: str,
    neo4j_user: str,
    neo4j_password: str,
    neo4j_database: Optional[str],
    audit_dir: Path,
) -> bool:
    body = message.get("Body", "")
    bucket, key = _parse_s3_event_from_message(body)
    logging.info("Received S3 event: bucket=%s key=%s", bucket, key)

    fetch_cmd = [
        sys.executable,
        "scripts/fetch_graph_write_queue_from_s3.py",
        "--s3-bucket",
        bucket,
        "--s3-key",
        key,
        "--local-dir",
        str(local_dir),
    ]
    fetch_proc = _run_cmd(fetch_cmd)
    if fetch_proc.returncode != 0:
        logging.error("fetch_graph_write_queue_from_s3 failed rc=%s stderr=%s", fetch_proc.returncode, fetch_proc.stderr.strip())
        return False

    try:
        queue_path = _extract_decompressed_path(fetch_proc.stdout)
    except Exception as exc:
        logging.error("failed to parse fetch output: %s; stdout=%s", exc, fetch_proc.stdout.strip())
        return False

    audit_dir.mkdir(parents=True, exist_ok=True)
    queue_name = Path(queue_path).stem
    audit_path = audit_dir / f"{queue_name}__apply_audit.json"
    deadletter_path = audit_dir / f"{queue_name}__apply_deadletter.jsonl"
    apply_cmd = [
        sys.executable,
        "scripts/apply_graph_writes.py",
        "--queue",
        queue_path,
        "--neo4j-uri",
        neo4j_uri,
        "--neo4j-user",
        neo4j_user,
        "--neo4j-password",
        neo4j_password,
        "--audit-output",
        str(audit_path),
        "--deadletter-output",
        str(deadletter_path),
    ]
    if neo4j_database:
        apply_cmd.extend(["--neo4j-database", neo4j_database])

    apply_proc = _run_cmd(apply_cmd)
    if apply_proc.returncode != 0:
        logging.error("apply_graph_writes failed rc=%s stderr=%s", apply_proc.returncode, apply_proc.stderr.strip())
        return False

    logging.info("graph writes applied successfully for key=%s", key)
    return True


def main() -> None:
    args = _build_parser().parse_args()
    logging.basicConfig(
        level=getattr(logging, str(args.log_level).upper(), logging.INFO),
        format="%(asctime)s [%(levelname)s] %(message)s",
    )
    local_dir = Path(args.local_dir).expanduser().resolve() if args.local_dir else Path(tempfile.gettempdir()) / "graph_queue_s3"
    local_dir.mkdir(parents=True, exist_ok=True)
    audit_dir = Path(args.audit_dir).expanduser().resolve()

    sqs_kwargs: Dict[str, Any] = {}
    if args.aws_region:
        sqs_kwargs["region_name"] = args.aws_region
    import boto3
    sqs = boto3.client("sqs", **sqs_kwargs)

    logging.info("SQS daemon started. queue=%s", args.sqs_queue_url)
    while True:
        try:
            response = sqs.receive_message(
                QueueUrl=args.sqs_queue_url,
                MaxNumberOfMessages=1,
                WaitTimeSeconds=20,
            )
            messages = response.get("Messages", [])
            if not messages:
                time.sleep(args.poll_interval_sec)
                continue

            msg = messages[0]
            receipt_handle = msg.get("ReceiptHandle")
            if not receipt_handle:
                logging.error("message missing ReceiptHandle; skip")
                continue

            try:
                ok = _handle_message(
                    msg,
                    local_dir=local_dir,
                    neo4j_uri=args.neo4j_uri,
                    neo4j_user=args.neo4j_user,
                    neo4j_password=args.neo4j_password,
                    neo4j_database=args.neo4j_database,
                    audit_dir=audit_dir,
                )
            except Exception:
                logging.exception("unexpected error while handling message")
                ok = False

            if ok:
                sqs.delete_message(QueueUrl=args.sqs_queue_url, ReceiptHandle=receipt_handle)
                logging.info("SQS message deleted (success)")
            else:
                logging.error("processing failed; keep message for retry after visibility timeout")

            time.sleep(args.poll_interval_sec)
        except KeyboardInterrupt:
            logging.info("SQS daemon interrupted by user, exiting")
            break
        except Exception:
            logging.exception("SQS polling loop error")
            time.sleep(max(args.poll_interval_sec, 2.0))


if __name__ == "__main__":
    main()
