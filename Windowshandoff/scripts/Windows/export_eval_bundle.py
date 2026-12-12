#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from typing import Optional
from pathlib import Path

from aliyun_oss_bridge import AliyunOSSBridge, infer_run_id_from_path
from windows_eval_core import export_bundle, load_json_file, write_json_file, ensure_dir


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export a lean eval bundle for Windows scoring")
    parser.add_argument("--input", required=True, help="Path to a Mac-side evaluation result JSON")
    parser.add_argument("--output", required=True, help="Output bundle path (.json or .jsonl)")
    parser.add_argument("--keep-scores", action="store_true", help="Keep existing score fields in the exported bundle")
    parser.add_argument("--run-id", default=None, help="Run identifier used for OSS object naming")
    parser.add_argument("--artifact-kind", default="bundle", help="Artifact kind used for OSS object naming")
    parser.add_argument("--upload-to-oss", action="store_true", help="Upload the exported bundle using the configured Aliyun OSS CLI")
    parser.add_argument("--bucket", default=None, help="OSS bucket override for uploads")
    parser.add_argument("--side", default="mac", help="Sync side label recorded in the transfer index")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)
    payload = load_json_file(input_path)
    bundle = export_bundle(payload, keep_scores=args.keep_scores)
    run_id = args.run_id or infer_run_id_from_path(input_path)

    ensure_dir(output_path.parent)
    if output_path.suffix.lower() == ".jsonl":
        with open(output_path, "w", encoding="utf-8") as f:
            for item in bundle["items"]:
                f.write(json.dumps(item, ensure_ascii=False) + "\n")
    else:
        write_json_file(output_path, bundle)

    print(f"✅ exported bundle: {output_path}")
    print(f"   item_count: {bundle['item_count']}")

    bridge = AliyunOSSBridge.from_env(side=args.side)
    if args.upload_to_oss or bridge.enabled:
        record = bridge.upload_file(
            output_path,
            run_id=run_id,
            artifact_kind=args.artifact_kind,
            bucket=args.bucket,
        )
        if record.get("skipped"):
            print("ℹ️ Aliyun OSS sync skipped (disabled or not configured)")
        else:
            print(f"☁️ uploaded to OSS: {record.get('remote_name')}")
            if record.get("file_id"):
                print(f"   file_id: {record.get('file_id')}")


if __name__ == "__main__":
    main()
