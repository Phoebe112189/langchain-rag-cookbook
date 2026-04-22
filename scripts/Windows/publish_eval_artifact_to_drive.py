#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from aliyun_oss_bridge import AliyunOSSBridge, infer_artifact_kind, infer_run_id_from_path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Publish an eval artifact to Aliyun OSS via CLI")
    parser.add_argument("--path", required=True, help="Local file to upload")
    parser.add_argument("--run-id", default=None, help="Run identifier used for the remote name")
    parser.add_argument("--artifact-kind", default=None, help="Artifact kind (defaults to inferred stem)")
    parser.add_argument("--bucket", default=None, help="OSS bucket override")
    parser.add_argument("--side", default="mac", help="Sync side label recorded in the transfer index")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    path = Path(args.path)
    if not path.exists():
        raise FileNotFoundError(f"artifact not found: {path}")

    run_id = args.run_id or infer_run_id_from_path(path)
    artifact_kind = args.artifact_kind or infer_artifact_kind(path)

    bridge = AliyunOSSBridge.from_env(side=args.side)
    record = bridge.upload_file(
        path,
        run_id=run_id,
        artifact_kind=artifact_kind,
        bucket=args.bucket,
    )
    print(json.dumps(record, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
