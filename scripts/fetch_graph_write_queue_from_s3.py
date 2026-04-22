#!/usr/bin/env python3
from __future__ import annotations

import argparse
import gzip
import json
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch graph write queue from S3 and decompress to JSONL")
    parser.add_argument("--s3-bucket", required=True, help="S3 bucket name")
    parser.add_argument("--s3-key", required=True, help="S3 object key, usually results/<run_id>__graph_write_queue.jsonl.gz")
    parser.add_argument("--local-dir", required=True, help="Local directory for download/decompression")
    return parser.parse_args()


def _download_from_s3(bucket: str, key: str, local_path: Path) -> None:
    import boto3

    local_path.parent.mkdir(parents=True, exist_ok=True)
    client = boto3.client("s3")
    client.download_file(bucket, key, str(local_path))


def _decompress_gzip(input_gz: Path, output_jsonl: Path) -> None:
    output_jsonl.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(input_gz, "rb") as src, open(output_jsonl, "wb") as dst:
        while True:
            chunk = src.read(1024 * 1024)
            if not chunk:
                break
            dst.write(chunk)


def main() -> None:
    args = parse_args()
    local_dir = Path(args.local_dir).expanduser().resolve()
    local_dir.mkdir(parents=True, exist_ok=True)

    file_name = Path(args.s3_key).name or "graph_write_queue.jsonl.gz"
    local_gz = local_dir / file_name
    if file_name.endswith(".jsonl.gz"):
        local_jsonl = local_dir / file_name[: -len(".gz")]
    elif file_name.endswith(".gz"):
        local_jsonl = local_dir / file_name[: -len(".gz")]
    else:
        local_jsonl = local_dir / f"{file_name}.jsonl"

    _download_from_s3(args.s3_bucket, args.s3_key, local_gz)
    _decompress_gzip(local_gz, local_jsonl)

    print(
        json.dumps(
            {
                "s3_bucket": args.s3_bucket,
                "s3_key": args.s3_key,
                "downloaded_gzip_path": str(local_gz),
                "decompressed_jsonl_path": str(local_jsonl),
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
