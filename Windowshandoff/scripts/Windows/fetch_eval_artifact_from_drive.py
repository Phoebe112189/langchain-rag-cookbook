#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from aliyun_oss_bridge import AliyunOSSBridge


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch an eval artifact from Aliyun OSS via CLI")
    parser.add_argument("--run-id", required=True, help="Run identifier used in the remote file name")
    parser.add_argument("--artifact-kind", required=True, help="Artifact kind used in the remote file name")
    parser.add_argument("--output", required=True, help="Local download path")
    parser.add_argument("--suffix", default=".json", help="Remote file suffix, e.g. .json or .md")
    parser.add_argument("--bucket", default=None, help="OSS bucket override")
    parser.add_argument("--side", default="mac", help="Sync side label recorded in the transfer index")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_path = Path(args.output)
    bridge = AliyunOSSBridge.from_env(side=args.side)
    record = bridge.download_file(
        run_id=args.run_id,
        artifact_kind=args.artifact_kind,
        output_path=output_path,
        bucket=args.bucket,
        suffix=args.suffix,
    )
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
