#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import shlex
import subprocess
from pathlib import Path
from typing import Any, Dict, List, Tuple

try:
    import boto3  # type: ignore
except Exception:
    boto3 = None
try:
    from botocore.exceptions import ClientError  # type: ignore
except Exception:
    ClientError = Exception


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Upload eval bundles to S3 with dedup checks.")
    parser.add_argument("--manifest", required=True, help="JSON manifest with bundles list")
    parser.add_argument("--s3-bucket", required=True, help="Target S3 bucket")
    parser.add_argument("--region", default="ap-southeast-1", help="AWS region")
    parser.add_argument("--force", action="store_true", help="Upload even if hash matches")
    return parser.parse_args()


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(1024 * 1024)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _run_aws_cli(args: List[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, check=False, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)


def head_object(client: Any, bucket: str, key: str, region: str) -> Dict[str, Any] | None:
    if client is not None:
        try:
            return client.head_object(Bucket=bucket, Key=key)
        except ClientError as exc:
            code = (exc.response or {}).get("Error", {}).get("Code", "")
            if code in {"404", "NoSuchKey", "NotFound"}:
                return None
            raise
    proc = _run_aws_cli(
        ["aws", "s3api", "head-object", "--bucket", bucket, "--key", key, "--region", region]
    )
    if proc.returncode != 0:
        stderr = proc.stderr or ""
        if "Not Found" in stderr or "404" in stderr or "NoSuchKey" in stderr:
            return None
        raise RuntimeError(f"aws s3api head-object failed: {stderr.strip()}")
    return json.loads(proc.stdout or "{}")


def upload_one(
    client: Any,
    *,
    bucket: str,
    local_path: Path,
    key: str,
    metadata: Dict[str, str],
    force: bool,
    region: str,
) -> Tuple[str, Dict[str, Any]]:
    local_sha = sha256_file(local_path)
    local_size = local_path.stat().st_size
    remote = head_object(client, bucket, key, region)
    if remote and not force:
        remote_meta = remote.get("Metadata") or {}
        remote_sha = (remote_meta.get("sha256") or "").lower()
        remote_size = int(remote.get("ContentLength", -1))
        if remote_sha == local_sha and remote_size == local_size:
            return (
                "skipped",
                {
                    "key": key,
                    "reason": "hash_and_size_match",
                    "sha256": local_sha,
                    "size": local_size,
                },
            )

    upload_meta = dict(metadata)
    upload_meta["sha256"] = local_sha
    upload_meta["size"] = str(local_size)
    if client is not None:
        client.upload_file(
            str(local_path),
            bucket,
            key,
            ExtraArgs={"Metadata": upload_meta, "ContentType": "application/json"},
        )
    else:
        meta_pairs = [f"{k}={v}" for k, v in sorted(upload_meta.items())]
        metadata_arg = ",".join(meta_pairs)
        proc = _run_aws_cli(
            [
                "aws",
                "s3",
                "cp",
                str(local_path),
                f"s3://{bucket}/{key}",
                "--region",
                region,
                "--content-type",
                "application/json",
                "--metadata",
                metadata_arg,
            ]
        )
        if proc.returncode != 0:
            raise RuntimeError(
                "aws s3 cp failed: "
                + (proc.stderr or proc.stdout or "unknown error").strip()
            )
    return (
        "uploaded",
        {
            "key": key,
            "sha256": local_sha,
            "size": local_size,
        },
    )


def main() -> int:
    args = parse_args()
    manifest_path = Path(args.manifest).resolve()
    payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    bundles = payload.get("bundles")
    if not isinstance(bundles, list) or not bundles:
        raise ValueError("manifest must contain a non-empty 'bundles' list")

    client = boto3.client("s3", region_name=args.region) if boto3 is not None else None
    uploaded: List[Dict[str, Any]] = []
    skipped: List[Dict[str, Any]] = []

    for idx, item in enumerate(bundles, start=1):
        if not isinstance(item, dict):
            continue
        local_raw = item.get("local_path")
        key_raw = item.get("s3_key")
        if not local_raw or not key_raw:
            raise ValueError(f"bundle[{idx}] requires local_path and s3_key")
        local_path = Path(str(local_raw)).expanduser().resolve()
        if not local_path.exists():
            raise FileNotFoundError(f"bundle[{idx}] local_path not found: {local_path}")
        if not local_path.is_file():
            raise ValueError(f"bundle[{idx}] local_path must be a file: {local_path}")
        key = str(key_raw).lstrip("/")
        meta = {
            "project": str(item.get("project") or "UNKNOWN"),
            "dataset": str(item.get("dataset") or local_path.stem),
            "source": str(local_path),
        }
        status, info = upload_one(
            client,
            bucket=args.s3_bucket,
            local_path=local_path,
            key=key,
            metadata=meta,
            force=bool(args.force),
            region=args.region,
        )
        if status == "uploaded":
            uploaded.append(info)
        else:
            skipped.append(info)

    result = {
        "bucket": args.s3_bucket,
        "region": args.region,
        "manifest": str(manifest_path),
        "uploaded_count": len(uploaded),
        "skipped_count": len(skipped),
        "transport": "boto3" if client is not None else "aws_cli",
        "uploaded": uploaded,
        "skipped": skipped,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
