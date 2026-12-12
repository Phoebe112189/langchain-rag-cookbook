#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.Windows.aliyun_oss_bridge import AliyunOSSBridge


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Fetch graph_write_queue.jsonl from Aliyun OSS")
    parser.add_argument("--run-id", required=True, help="Run id used in remote object naming")
    parser.add_argument("--artifact-kind", default="graph_write_queue", help="Artifact kind in remote name")
    parser.add_argument("--bucket", default=None, help="OSS bucket override")
    parser.add_argument(
        "--output",
        default=None,
        help="Local output path. Default: test_outputs/graph_queue/<run_id>__<artifact-kind>.jsonl",
    )
    parser.add_argument("--side", default="mac", help="Bridge side label")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    default_output = Path("test_outputs/graph_queue") / f"{args.run_id}__{args.artifact_kind}.jsonl"
    output_path = Path(args.output) if args.output else default_output
    output_path.parent.mkdir(parents=True, exist_ok=True)

    bridge = AliyunOSSBridge.from_env(side=args.side)
    record = bridge.download_file(
        run_id=args.run_id,
        artifact_kind=args.artifact_kind,
        output_path=output_path,
        bucket=args.bucket,
        suffix=".jsonl",
    )
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
