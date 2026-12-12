#!/usr/bin/env python3
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, Iterable, List

PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def _load_json_or_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"input not found: {path}")
    if path.suffix.lower() == ".jsonl":
        items: List[Dict[str, Any]] = []
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                if isinstance(obj, dict):
                    items.append(obj)
        return items
    payload = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(payload, list):
        return [x for x in payload if isinstance(x, dict)]
    if isinstance(payload, dict):
        for key in ("items", "records", "detailed_results", "documents"):
            val = payload.get(key)
            if isinstance(val, list):
                return [x for x in val if isinstance(x, dict)]
    raise ValueError(f"unsupported input shape: {path}")


def _write_jsonl(path: Path, records: Iterable[Dict[str, Any]]) -> None:
    _ensure_parent(path)
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


def _run_subprocess(cmd: List[str]) -> int:
    env = os.environ.copy()
    existing_pythonpath = env.get("PYTHONPATH", "")
    project_root_str = str(PROJECT_ROOT)
    if existing_pythonpath:
        if project_root_str not in existing_pythonpath.split(":"):
            env["PYTHONPATH"] = f"{project_root_str}:{existing_pythonpath}"
    else:
        env["PYTHONPATH"] = project_root_str
    proc = subprocess.run(cmd, cwd=str(PROJECT_ROOT), env=env)
    return proc.returncode


def _gzip_jsonl(input_path: Path, output_path: Path | None = None) -> Path:
    if not input_path.exists():
        raise FileNotFoundError(f"input not found: {input_path}")
    if output_path is None:
        output_path = input_path.with_suffix(input_path.suffix + ".gz")
    _ensure_parent(output_path)
    with open(input_path, "rb") as src, gzip.open(output_path, "wb") as dst:
        while True:
            chunk = src.read(1024 * 1024)
            if not chunk:
                break
            dst.write(chunk)
    return output_path


def _upload_to_s3(local_path: Path, bucket: str, key: str) -> None:
    import boto3

    client = boto3.client("s3")
    client.upload_file(str(local_path), bucket, key)


def _upload_eval_artifacts_to_s3(
    run_root: Path,
    run_id: str,
    bucket: str,
    market_context: str | None = None,
) -> Dict[str, Any]:
    market = _normalize_market_context(market_context or os.getenv("MARKET_CONTEXT"))
    uploaded: List[Dict[str, str]] = []
    targets = [
        ("final_merged_results.json", "final_merged_results.json"),
        ("final_summary.json", "final_summary.json"),
        ("final_report.md", "final_report.md"),
        ("run_manifest.json", "run_manifest.json"),
    ]
    for local_name, remote_name in targets:
        local_path = run_root / local_name
        if not local_path.exists():
            continue
        key = f"eval/{market}/{run_id}/{remote_name}"
        _upload_to_s3(local_path, bucket, key)
        uploaded.append({"local_path": str(local_path), "key": key})
    return {"bucket": bucket, "market_context": market, "uploaded": uploaded}


def _download_from_s3(bucket: str, key: str, local_path: Path) -> None:
    import boto3

    _ensure_parent(local_path)
    client = boto3.client("s3")
    client.download_file(bucket, key, str(local_path))


def _upload_directory_to_s3(local_dir: Path, bucket: str, prefix: str) -> List[str]:
    if not local_dir.exists():
        return []
    import boto3

    uploaded_keys: List[str] = []
    clean_prefix = prefix.strip("/")
    client = boto3.client("s3")
    for path in sorted(local_dir.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(local_dir).as_posix()
        key = f"{clean_prefix}/{relative}" if clean_prefix else relative
        client.upload_file(str(path), bucket, key)
        uploaded_keys.append(key)
    return uploaded_keys


def _download_s3_prefix_to_dir(bucket: str, prefix: str, local_dir: Path) -> List[str]:
    import boto3

    clean_prefix = (prefix or "").strip().lstrip("/")
    client = boto3.client("s3")
    downloaded: List[str] = []
    continuation_token: str | None = None

    while True:
        kwargs: Dict[str, Any] = {"Bucket": bucket, "Prefix": clean_prefix}
        if continuation_token:
            kwargs["ContinuationToken"] = continuation_token
        resp = client.list_objects_v2(**kwargs)
        contents = resp.get("Contents") or []
        for obj in contents:
            key = str(obj.get("Key") or "")
            if not key or key.endswith("/"):
                continue
            if not key.lower().endswith(".md"):
                continue
            rel = key[len(clean_prefix):].lstrip("/") if clean_prefix and key.startswith(clean_prefix) else key
            target = local_dir / rel
            _ensure_parent(target)
            client.download_file(bucket, key, str(target))
            downloaded.append(key)
        if not resp.get("IsTruncated"):
            break
        continuation_token = resp.get("NextContinuationToken")

    return downloaded


def _download_s3_keys_to_dir(bucket: str, keys: List[str], local_dir: Path) -> List[str]:
    import boto3

    client = boto3.client("s3")
    downloaded: List[str] = []
    for key in keys:
        k = (key or "").strip().lstrip("/")
        if not k:
            continue
        suffix = Path(k).suffix.lower() or ".md"
        short_name = f"obj_{hashlib.sha1(k.encode('utf-8')).hexdigest()}{suffix}"
        target = local_dir / short_name
        _ensure_parent(target)
        client.download_file(bucket, k, str(target))
        downloaded.append(k)
    return downloaded


def _load_key_manifest(bucket: str, manifest_key: str) -> List[str]:
    import boto3

    client = boto3.client("s3")
    obj = client.get_object(Bucket=bucket, Key=manifest_key)
    raw = obj["Body"].read().decode("utf-8", errors="ignore")
    payload = json.loads(raw)
    if isinstance(payload, list):
        return [str(x).strip() for x in payload if str(x).strip()]
    if isinstance(payload, dict):
        keys = payload.get("keys")
        if isinstance(keys, list):
            return [str(x).strip() for x in keys if str(x).strip()]
    raise ValueError("invalid key manifest format, expected JSON list or {'keys': [...]} ")


def _normalize_market_context(value: str | None) -> str:
    ctx = (value or "").strip().upper()
    if not ctx:
        return "TRADING_DESK"
    safe = []
    for ch in ctx:
        if ch.isalnum() or ch in ("_", "-"):
            safe.append(ch)
        else:
            safe.append("_")
    return "".join(safe) or "TRADING_DESK"


def _maybe_publish_graph_queue_to_s3(
    output_jsonl: Path,
    run_id: str,
    publish_to_s3: bool,
    s3_bucket: str | None,
    market_context: str | None = None,
) -> Dict[str, Any]:
    if not publish_to_s3:
        return {"published": False, "reason": "publish_to_s3_disabled"}
    bucket = (s3_bucket or os.getenv("S3_BUCKET") or "").strip()
    if not bucket:
        raise ValueError("S3_BUCKET is required when --publish-to-s3 is enabled")
    market = _normalize_market_context(market_context or os.getenv("MARKET_CONTEXT"))
    gz_path = _gzip_jsonl(output_jsonl)
    key = f"results/{market}/{run_id}/graph_write_queue.jsonl.gz"
    _upload_to_s3(gz_path, bucket, key)
    return {
        "published": True,
        "bucket": bucket,
        "market_context": market,
        "key": key,
        "local_gzip_path": str(gz_path),
    }


def cmd_ingest(args: argparse.Namespace) -> int:
    cmd = [
        sys.executable,
        "scripts/run_streaming_ingestion.py",
        "--source",
        *args.source,
        "--checkpoint-db",
        args.checkpoint_db,
        "--glob",
        args.glob,
        "--log-level",
        args.log_level,
    ]
    if args.resume:
        cmd.append("--resume")
    if args.dry_run:
        cmd.append("--dry-run")
    if args.no_summary:
        cmd.append("--no-summary")
    if args.no_graph:
        cmd.append("--no-graph")
    return _run_subprocess(cmd)


def cmd_ingest_s3(args: argparse.Namespace) -> int:
    bucket = (args.s3_bucket or os.getenv("S3_BUCKET") or "").strip()
    if not bucket:
        raise ValueError("S3 bucket is required. Set --s3-bucket or S3_BUCKET")
    input_prefix = (args.input_prefix or "").strip()
    if not input_prefix:
        raise ValueError("--input-prefix is required")

    market_context = _normalize_market_context(args.market_context or os.getenv("MARKET_CONTEXT"))
    run_id = (args.run_id or "").strip()
    if not run_id:
        raise ValueError("--run-id is required")

    with tempfile.TemporaryDirectory(prefix="ingest_s3_") as tmpdir:
        tmp = Path(tmpdir)
        local_input = tmp / "input"
        local_output = tmp / "output"
        local_input.mkdir(parents=True, exist_ok=True)
        local_output.mkdir(parents=True, exist_ok=True)

        if (args.key_manifest_key or "").strip():
            manifest_key = str(args.key_manifest_key).strip().lstrip("/")
            keys = _load_key_manifest(bucket=bucket, manifest_key=manifest_key)
            downloaded_keys = _download_s3_keys_to_dir(bucket=bucket, keys=keys, local_dir=local_input)
        else:
            downloaded_keys = _download_s3_prefix_to_dir(bucket=bucket, prefix=input_prefix, local_dir=local_input)
        if not downloaded_keys:
            raise ValueError(f"no markdown files found at s3://{bucket}/{input_prefix}")

        ingest_args = argparse.Namespace(
            source=[str(local_input)],
            checkpoint_db=str(local_output / ".pipeline_checkpoint.db"),
            glob=args.glob,
            resume=bool(args.resume),
            dry_run=bool(args.dry_run),
            no_summary=bool(args.no_summary),
            no_graph=bool(args.no_graph),
            log_level=args.log_level,
        )
        rc = cmd_ingest(ingest_args)
        if rc != 0:
            return rc

        dead_letters_src = PROJECT_ROOT / ".pipeline_dead_letters.json"
        if dead_letters_src.exists():
            shutil.copy2(dead_letters_src, local_output / ".pipeline_dead_letters.json")

        summary = {
            "run_id": run_id,
            "market_context": market_context,
            "input_bucket": bucket,
            "input_prefix": input_prefix.strip("/"),
            "key_manifest_key": (args.key_manifest_key or "").strip() or None,
            "downloaded_md_files": len(downloaded_keys),
            "downloaded_sample": downloaded_keys[:20],
            "glob": args.glob,
            "resume": bool(args.resume),
            "dry_run": bool(args.dry_run),
            "no_summary": bool(args.no_summary),
            "no_graph": bool(args.no_graph),
        }
        summary_path = local_output / "chunk_embed_summary.json"
        summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

        output_prefix = (args.output_prefix or f"ingestion/results/{market_context}/{run_id}").strip().strip("/")
        uploaded_keys = _upload_directory_to_s3(local_output, bucket, output_prefix)
        print(
            json.dumps(
                {
                    "published": True,
                    "bucket": bucket,
                    "market_context": market_context,
                    "run_id": run_id,
                    "input_prefix": input_prefix.strip("/"),
                    "output_prefix": output_prefix,
                    "downloaded_md_files": len(downloaded_keys),
                    "uploaded_count": len(uploaded_keys),
                    "uploaded_keys": uploaded_keys,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0


def cmd_score(args: argparse.Namespace) -> int:
    cmd = [
        sys.executable,
        "scripts/Windows/score_eval_bundle.py",
        "--bundle",
        args.bundle,
        "--output-dir",
        args.output_dir,
        "--batch-size",
        str(args.batch_size),
        "--run-id",
        args.run_id,
    ]
    if args.batch_id is not None:
        cmd.extend(["--batch-id", str(args.batch_id)])
    if args.resume:
        cmd.append("--resume")
    if args.merge_only:
        cmd.append("--merge-only")
    if args.publish_to_oss:
        cmd.append("--publish-to-oss")
    if args.bucket:
        cmd.extend(["--bucket", args.bucket])
    if getattr(args, "weight_profile", None):
        cmd.extend(["--weight-profile", args.weight_profile])
    if getattr(args, "bundle_version", None):
        cmd.extend(["--bundle-version", args.bundle_version])
    rc = _run_subprocess(cmd)
    if rc != 0:
        return rc
    if bool(getattr(args, "publish_to_s3", False)):
        bucket = (args.s3_bucket or os.getenv("S3_BUCKET") or "").strip()
        if not bucket:
            raise ValueError("S3_BUCKET is required when --publish-to-s3 is enabled for score")
        run_root = Path(args.output_dir) / "eval_batches" / args.run_id
        publish_result = _upload_eval_artifacts_to_s3(
            run_root=run_root,
            run_id=args.run_id,
            bucket=bucket,
            market_context=args.market_context,
        )
        print(json.dumps({"score_publish_to_s3": True, **publish_result}, ensure_ascii=False, indent=2))
    return 0


def cmd_score_s3(args: argparse.Namespace) -> int:
    bucket = (args.s3_bucket or os.getenv("S3_BUCKET") or "").strip()
    if not bucket:
        raise ValueError("S3 bucket is required. Set --s3-bucket or S3_BUCKET")

    market_context = _normalize_market_context(args.market_context or os.getenv("MARKET_CONTEXT"))
    with tempfile.TemporaryDirectory(prefix="ragas_score_") as tmpdir:
        tmp = Path(tmpdir)
        local_bundle = tmp / "bundle.json"
        local_output_dir = tmp / "windows_eval"
        _download_from_s3(bucket, args.bundle_key, local_bundle)

        score_args = argparse.Namespace(
            bundle=str(local_bundle),
            output_dir=str(local_output_dir),
            batch_size=int(args.batch_size),
            batch_id=args.batch_id,
            run_id=args.run_id,
            resume=bool(args.resume),
            merge_only=bool(args.merge_only),
            publish_to_oss=False,
            bucket=None,
            weight_profile=getattr(args, "weight_profile", "finance_v1"),
            bundle_version=getattr(args, "bundle_version", None),
        )
        rc = cmd_score(score_args)
        if rc != 0:
            return rc

        output_prefix = args.output_prefix or f"ragas/results/{market_context}/{args.run_id}"
        uploaded_keys = _upload_directory_to_s3(local_output_dir, bucket, output_prefix)
        print(
            json.dumps(
                {
                    "published": True,
                    "bucket": bucket,
                    "market_context": market_context,
                    "bundle_key": args.bundle_key,
                    "output_prefix": output_prefix.strip("/"),
                    "uploaded_count": len(uploaded_keys),
                    "uploaded_keys": uploaded_keys,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0


def cmd_export_bundle(args: argparse.Namespace) -> int:
    cmd = [
        sys.executable,
        "scripts/Windows/export_eval_bundle.py",
        "--input",
        args.input,
        "--output",
        args.output,
        "--run-id",
        args.run_id,
        "--artifact-kind",
        args.artifact_kind,
    ]
    if args.keep_scores:
        cmd.append("--keep-scores")
    if args.upload_to_oss:
        cmd.append("--upload-to-oss")
    if args.bucket:
        cmd.extend(["--bucket", args.bucket])
    return _run_subprocess(cmd)


def cmd_extract_hyperedges(args: argparse.Namespace) -> int:
    from rag.hyperedge_extractor import HyperEdgeExtractor
    from rag.llm_factory import build_primary_llm

    records = _load_json_or_jsonl(Path(args.input))
    llm = build_primary_llm(
        temperature=0.1,
        deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
    )
    extractor = HyperEdgeExtractor(llm=llm)

    out_records: List[Dict[str, Any]] = []
    for record in records:
        text = str(record.get("text") or record.get("content") or "")
        entities = record.get("entities") or []
        source_file = str(record.get("source_file") or record.get("source") or "")
        if not text or not entities:
            continue
        facts = extractor.extract_from_text(text=text, entities=entities, source_file=source_file)
        if not facts:
            continue
        out_records.append(
            {
                "record_type": "hyperedge_record",
                "run_id": args.run_id,
                "source_file": source_file,
                "hyperedge_facts": facts,
                "entities": entities,
                "source_text_hash": record.get("source_text_hash"),
            }
        )

    output_path = Path(args.output)
    _write_jsonl(output_path, out_records)
    publish_result = _maybe_publish_graph_queue_to_s3(
        output_jsonl=output_path,
        run_id=args.run_id,
        publish_to_s3=bool(args.publish_to_s3),
        s3_bucket=args.s3_bucket,
        market_context=args.market_context,
    )
    print(json.dumps({"output": str(output_path), **publish_result}, ensure_ascii=False, indent=2))
    return 0


def cmd_normalize_graph_queue(args: argparse.Namespace) -> int:
    records = _load_json_or_jsonl(Path(args.input))
    out_records: List[Dict[str, Any]] = []
    for record in records:
        if not isinstance(record, dict):
            continue
        if "hyperedge_facts" in record:
            out_records.append(
                {
                    "record_type": "hyperedge_record",
                    "run_id": args.run_id or record.get("run_id"),
                    "source_file": record.get("source_file"),
                    "hyperedge_facts": record.get("hyperedge_facts") or [],
                    "entities": record.get("entities") or [],
                }
            )
            continue
        out_records.append(
            {
                "record_type": "graph_record",
                "run_id": args.run_id or record.get("run_id"),
                "source_file": record.get("source_file") or record.get("source"),
                "entities": record.get("entities") or [],
                "relations": record.get("relations") or [],
                "metadata": record.get("metadata") or {},
            }
        )
    output_path = Path(args.output)
    _write_jsonl(output_path, out_records)
    run_id = args.run_id or "graph_queue"
    publish_result = _maybe_publish_graph_queue_to_s3(
        output_jsonl=output_path,
        run_id=run_id,
        publish_to_s3=bool(args.publish_to_s3),
        s3_bucket=args.s3_bucket,
        market_context=args.market_context,
    )
    print(json.dumps({"output": str(output_path), **publish_result}, ensure_ascii=False, indent=2))
    return 0


def cmd_fetch_graph_queue(args: argparse.Namespace) -> int:
    cmd = [
        sys.executable,
        "scripts/fetch_graph_write_queue_from_oss.py",
        "--run-id",
        args.run_id,
        "--artifact-kind",
        args.artifact_kind,
        "--side",
        args.side,
        "--output",
        args.output,
    ]
    if args.bucket:
        cmd.extend(["--bucket", args.bucket])
    return _run_subprocess(cmd)


def cmd_apply_graph_writes(args: argparse.Namespace) -> int:
    cmd = [
        sys.executable,
        "scripts/apply_graph_writes.py",
        "--queue",
        args.queue,
        "--neo4j-uri",
        args.neo4j_uri,
        "--neo4j-user",
        args.neo4j_user,
        "--neo4j-password",
        args.neo4j_password,
        "--audit-output",
        args.audit_output,
        "--deadletter-output",
        args.deadletter_output,
    ]
    if args.neo4j_database:
        cmd.extend(["--neo4j-database", args.neo4j_database])
    if args.limit is not None:
        cmd.extend(["--limit", str(args.limit)])
    if args.dry_run:
        cmd.append("--dry-run")
    if args.stop_on_error:
        cmd.append("--stop-on-error")
    return _run_subprocess(cmd)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Cloud worker for RAG batch jobs")
    sub = parser.add_subparsers(dest="command", required=True)

    ingest = sub.add_parser("ingest", help="Run streaming ingestion in the container")
    ingest.add_argument("--source", nargs="+", required=True)
    ingest.add_argument("--checkpoint-db", default="/workspace/.pipeline_checkpoint.db")
    ingest.add_argument("--glob", default="**/*.md")
    ingest.add_argument("--resume", action="store_true")
    ingest.add_argument("--dry-run", action="store_true")
    ingest.add_argument("--no-summary", action="store_true")
    ingest.add_argument("--no-graph", action="store_true")
    ingest.add_argument("--log-level", default="INFO")
    ingest.set_defaults(func=cmd_ingest)

    ingest_s3 = sub.add_parser("ingest-s3", help="Download markdown from S3 and run cloud chunk+embed ingestion")
    ingest_s3.add_argument("--s3-bucket", default=None, help="S3 bucket. Defaults to S3_BUCKET env")
    ingest_s3.add_argument("--input-prefix", required=True, help="S3 prefix containing markdown files")
    ingest_s3.add_argument("--key-manifest-key", default=None, help="Optional S3 key of JSON manifest listing object keys; avoids ListBucket permission requirement")
    ingest_s3.add_argument("--run-id", required=True)
    ingest_s3.add_argument("--output-prefix", default=None, help="S3 prefix for outputs. Defaults to ingestion/results/<MARKET_CONTEXT>/<RUN_ID>")
    ingest_s3.add_argument("--market-context", default=os.getenv("MARKET_CONTEXT") or None)
    ingest_s3.add_argument("--glob", default="**/*.md")
    ingest_s3.add_argument("--resume", action="store_true")
    ingest_s3.add_argument("--dry-run", action="store_true")
    ingest_s3.add_argument("--no-summary", action="store_true")
    ingest_s3.add_argument("--no-graph", action="store_true")
    ingest_s3.add_argument("--log-level", default="INFO")
    ingest_s3.set_defaults(func=cmd_ingest_s3)

    score = sub.add_parser("score", help="Run bundle-only RAGAS scoring")
    score.add_argument("--bundle", required=True)
    score.add_argument("--output-dir", default="/workspace/test_outputs/windows_eval")
    score.add_argument("--batch-size", type=int, default=5)
    score.add_argument("--batch-id", type=int, default=None)
    score.add_argument("--run-id", required=True)
    score.add_argument("--resume", action="store_true")
    score.add_argument("--merge-only", action="store_true")
    score.add_argument("--publish-to-oss", action="store_true")
    score.add_argument("--bucket", default=None)
    score.add_argument("--publish-to-s3", action="store_true")
    score.add_argument("--s3-bucket", default=None)
    score.add_argument("--market-context", default=os.getenv("MARKET_CONTEXT") or None)
    score.add_argument(
        "--weight-profile",
        default="finance_v1",
        choices=["finance_v1", "ragas_only"],
        help="Composite score weight profile",
    )
    score.add_argument(
        "--bundle-version",
        default=None,
        choices=["v1", "v2"],
        help="Explicit bundle schema version hint",
    )
    score.set_defaults(func=cmd_score)

    score_s3 = sub.add_parser("score-s3", help="Run bundle-only RAGAS scoring with S3 input/output")
    score_s3.add_argument("--s3-bucket", default=None, help="S3 bucket. Defaults to S3_BUCKET env")
    score_s3.add_argument("--bundle-key", required=True, help="S3 object key for input bundle")
    score_s3.add_argument("--run-id", required=True)
    score_s3.add_argument("--batch-size", type=int, default=5)
    score_s3.add_argument("--batch-id", type=int, default=None)
    score_s3.add_argument("--resume", action="store_true")
    score_s3.add_argument("--merge-only", action="store_true")
    score_s3.add_argument("--market-context", default=os.getenv("MARKET_CONTEXT") or None)
    score_s3.add_argument(
        "--output-prefix",
        default=None,
        help="S3 prefix for scored artifacts. Defaults to ragas/results/<MARKET_CONTEXT>/<RUN_ID>",
    )
    score_s3.set_defaults(func=cmd_score_s3)

    export_bundle = sub.add_parser("export-bundle", help="Export a lean bundle for Windows scoring")
    export_bundle.add_argument("--input", required=True)
    export_bundle.add_argument("--output", required=True)
    export_bundle.add_argument("--run-id", required=True)
    export_bundle.add_argument("--artifact-kind", default="bundle")
    export_bundle.add_argument("--keep-scores", action="store_true")
    export_bundle.add_argument("--upload-to-oss", action="store_true")
    export_bundle.add_argument("--bucket", default=None)
    export_bundle.set_defaults(func=cmd_export_bundle)

    rel = sub.add_parser("extract-hyperedges", help="Extract hyperedges from docs into a queue")
    rel.add_argument("--input", required=True, help="JSON/JSONL input with text + entities + source_file")
    rel.add_argument("--output", required=True, help="JSONL output queue")
    rel.add_argument("--run-id", required=True)
    rel.add_argument("--publish-to-s3", action="store_true")
    rel.add_argument("--s3-bucket", default=None)
    rel.add_argument("--market-context", default=os.getenv("MARKET_CONTEXT") or None)
    rel.set_defaults(func=cmd_extract_hyperedges)

    norm = sub.add_parser("normalize-graph-queue", help="Normalize relation records to a queue JSONL")
    norm.add_argument("--input", required=True)
    norm.add_argument("--output", required=True)
    norm.add_argument("--run-id", default=None)
    norm.add_argument("--publish-to-s3", action="store_true")
    norm.add_argument("--s3-bucket", default=None)
    norm.add_argument("--market-context", default=os.getenv("MARKET_CONTEXT") or None)
    norm.set_defaults(func=cmd_normalize_graph_queue)

    fetch_q = sub.add_parser("fetch-graph-queue", help="Fetch graph write queue from OSS")
    fetch_q.add_argument("--run-id", required=True)
    fetch_q.add_argument("--artifact-kind", default="graph_write_queue")
    fetch_q.add_argument("--bucket", default=None)
    fetch_q.add_argument("--output", required=True)
    fetch_q.add_argument("--side", default="mac")
    fetch_q.set_defaults(func=cmd_fetch_graph_queue)

    apply_q = sub.add_parser("apply-graph-writes", help="Apply graph write queue to local Neo4j")
    apply_q.add_argument("--queue", required=True)
    apply_q.add_argument("--neo4j-uri", default=os.getenv("NEO4J_URI", "bolt://localhost:7687"))
    apply_q.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    apply_q.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    apply_q.add_argument("--neo4j-database", default=os.getenv("NEO4J_DATABASE") or None)
    apply_q.add_argument("--limit", type=int, default=None)
    apply_q.add_argument("--dry-run", action="store_true")
    apply_q.add_argument("--stop-on-error", action="store_true")
    apply_q.add_argument("--audit-output", default="/workspace/test_outputs/graph_queue/apply_graph_writes_audit.json")
    apply_q.add_argument("--deadletter-output", default="/workspace/test_outputs/graph_queue/apply_graph_writes_deadletter.jsonl")
    apply_q.set_defaults(func=cmd_apply_graph_writes)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
