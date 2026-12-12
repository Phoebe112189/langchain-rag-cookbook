#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import traceback
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from aliyun_oss_bridge import AliyunOSSBridge
from windows_eval_core import (
    compute_ragas_metrics,
    compute_summary,
    ensure_dir,
    load_eval_bundle,
    load_json_file,
    strip_for_bundle,
    write_json_file,
    write_markdown_report,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Windows bundle-only RAGAS scorer")
    parser.add_argument("--bundle", required=False, help="Input bundle JSON/JSONL")
    parser.add_argument("--output-dir", default=str(Path(__file__).resolve().parents[2] / "test_outputs" / "windows_eval"))
    parser.add_argument("--batch-size", type=int, default=5)
    parser.add_argument("--batch-id", type=int, default=None)
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--merge-only", action="store_true")
    parser.add_argument("--publish-to-oss", action="store_true", help="Upload scored artifacts using the configured Aliyun OSS CLI")
    parser.add_argument("--bucket", default=None, help="OSS bucket override for uploads")
    parser.add_argument("--side", default="windows", help="Sync side label recorded in the transfer index")
    parser.add_argument(
        "--weight-profile",
        default="finance_v1",
        choices=["finance_v1", "ragas_only"],
        help="Composite score weight profile (default: finance_v1)",
    )
    parser.add_argument(
        "--bundle-version",
        default=None,
        choices=["v1", "v2"],
        help="Explicit bundle schema version hint (auto-detected if omitted)",
    )
    return parser.parse_args()


def chunk_items(items: List[Dict[str, Any]], batch_size: int):
    size = max(1, int(batch_size))
    batches = []
    for start in range(0, len(items), size):
        end = min(start + size, len(items))
        batch_id = len(batches) + 1
        batch_items = []
        for idx in range(start, end):
            item = dict(items[idx])
            item["_eval_idx"] = idx
            batch_items.append(item)
        batches.append((batch_id, start, end, batch_items))
    return batches


def init_manifest(run_root: Path, run_id: str, total_batches: int, args: argparse.Namespace, bundle_path: Path) -> Dict[str, Any]:
    manifest_path = run_root / "run_manifest.json"
    if manifest_path.exists():
        return load_json_file(manifest_path)
    manifest = {
        "run_id": run_id,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
        "source_bundle": str(bundle_path),
        "args_snapshot": {
            "bundle": str(bundle_path),
            "output_dir": args.output_dir,
            "batch_size": args.batch_size,
            "batch_id": args.batch_id,
            "resume": args.resume,
            "merge_only": args.merge_only,
            "weight_profile": args.weight_profile,
            "bundle_version": args.bundle_version,
        },
        "total_batches": total_batches,
        "batches": [
            {
                "batch_id": batch_id,
                "status": "pending",
                "started_at": None,
                "ended_at": None,
                "error": None,
                "results_path": f"batch_{batch_id}/batch_results.json",
                "summary_path": f"batch_{batch_id}/batch_summary.json",
            }
            for batch_id in range(1, total_batches + 1)
        ],
    }
    write_json_file(manifest_path, manifest)
    return manifest


def save_manifest(run_root: Path, manifest: Dict[str, Any]) -> None:
    manifest["updated_at"] = datetime.now().isoformat()
    write_json_file(run_root / "run_manifest.json", manifest)


def merge_batch_results(run_root: Path) -> Dict[str, Any]:
    manifest = load_json_file(run_root / "run_manifest.json")
    merged_items: List[Dict[str, Any]] = []
    batch_summaries: List[Dict[str, Any]] = []
    for batch in sorted(manifest.get("batches", []), key=lambda x: int(x.get("batch_id", 0))):
        if batch.get("status") != "completed":
            continue
        batch_dir = run_root / f"batch_{batch['batch_id']}"
        result_path = batch_dir / "batch_results.json"
        summary_path = batch_dir / "batch_summary.json"
        if result_path.exists():
            payload = load_json_file(result_path)
            merged_items.extend(payload.get("detailed_results", []))
        if summary_path.exists():
            batch_summaries.append(load_json_file(summary_path))
    merged_items.sort(key=lambda x: int(x.get("_eval_idx", 10**9)))
    for item in merged_items:
        item.pop("_eval_idx", None)
    batch_timeout_rates = {str(s.get("batch_id")): float(s.get("timeout_rate", 0.0)) for s in batch_summaries}
    summary = compute_summary(merged_items, batch_timeout_rates=batch_timeout_rates)
    write_json_file(run_root / "final_merged_results.json", {
        "run_id": run_root.name,
        "generated_at": datetime.now().isoformat(),
        "total_items": len(merged_items),
        "detailed_results": merged_items,
    })
    write_json_file(run_root / "final_summary.json", {
        "run_id": run_root.name,
        "generated_at": datetime.now().isoformat(),
        "summary": summary,
        "batch_summaries": batch_summaries,
    })
    markdown_path = run_root / "final_report.md"
    write_markdown_report(markdown_path, merged_items, summary, run_root.name)
    return {
        "summary": summary,
        "batch_summaries": batch_summaries,
        "merged_count": len(merged_items),
        "markdown": str(markdown_path),
        "markdown_path": markdown_path,
    }


def _publish_run_root_to_oss(run_root: Path, run_id: str, *, side: str, bucket: Optional[str] = None) -> List[Dict[str, Any]]:
    bridge = AliyunOSSBridge.from_env(side=side)
    if not bridge.enabled:
        return []
    artifacts = [
        (run_root / "final_merged_results.json", "final_merged_results"),
        (run_root / "final_summary.json", "final_summary"),
        (run_root / "final_report.md", "final_report"),
        (run_root / "run_manifest.json", "run_manifest"),
    ]
    uploaded: List[Dict[str, Any]] = []
    for path, artifact_kind in artifacts:
        if not path.exists():
            continue
        uploaded.append(
            bridge.upload_file(
                path,
                run_id=run_id,
                artifact_kind=artifact_kind,
                bucket=bucket,
            )
        )
    return uploaded


def main() -> None:
    args = parse_args()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    run_id = args.run_id or datetime.now().strftime("%Y%m%d_%H%M%S")
    run_root = output_dir / "eval_batches" / run_id
    run_root.mkdir(parents=True, exist_ok=True)

    if args.merge_only:
        manifest_path = run_root / "run_manifest.json"
        if not manifest_path.exists():
            raise FileNotFoundError(
                f"merge-only 需要先存在批次运行结果: {manifest_path}. "
                "请先运行非 merge-only 模式生成 batch 结果，或指定正确的 --run-id。"
            )
        merged = merge_batch_results(run_root)
        print("\n✅ merge-only completed")
        print(f"merged_count={merged['merged_count']}")
        print(f"markdown={merged['markdown']}")
        bridge = AliyunOSSBridge.from_env(side=args.side)
        if args.publish_to_oss or bridge.enabled:
            uploaded = _publish_run_root_to_oss(run_root, run_id, side=args.side, bucket=args.bucket)
            if uploaded:
                print(f"☁️ uploaded {len(uploaded)} artifacts to OSS")
        return

    if not args.bundle:
        raise ValueError("--bundle is required unless --merge-only is set")

    bundle_path = Path(args.bundle)

    items = load_eval_bundle(bundle_path)
    write_json_file(run_root / "bundle_snapshot.json", {
        "run_id": run_id,
        "source_bundle": str(bundle_path),
        "generated_at": datetime.now().isoformat(),
        "item_count": len(items),
        "items": [strip_for_bundle(x, keep_scores=False) for x in items],
    })

    batches = chunk_items(items, args.batch_size)
    if args.batch_id is not None and (args.batch_id < 1 or args.batch_id > len(batches)):
        raise ValueError(f"--batch-id out of range: 1..{len(batches)}")

    manifest = init_manifest(run_root, run_id, len(batches), args, bundle_path)
    selected = []
    for batch_id, start, end, batch_items in batches:
        if args.batch_id is not None and batch_id != args.batch_id:
            continue
        state = next((b for b in manifest.get("batches", []) if int(b.get("batch_id", 0)) == batch_id), None)
        if args.resume and state and state.get("status") == "completed":
            print(f"⏭️  skipping completed batch_{batch_id}")
            continue
        selected.append((batch_id, start, end, batch_items))

    if not selected:
        print("ℹ️ no batches selected; nothing to do")
        return

    for batch_id, start, end, batch_items in selected:
        batch_dir = run_root / f"batch_{batch_id}"
        ensure_dir(batch_dir)
        state = next((b for b in manifest.get("batches", []) if int(b.get("batch_id", 0)) == batch_id), None)
        if state is None:
            continue
        print(f"\n🚚 batch_{batch_id} ({start + 1}-{end}/{len(items)})")
        state["status"] = "running"
        state["started_at"] = datetime.now().isoformat()
        save_manifest(run_root, manifest)
        try:
            scored = compute_ragas_metrics(batch_items, weight_profile=args.weight_profile)
            batch_summary = compute_summary(scored)
            write_json_file(batch_dir / "batch_results.json", {
                "run_id": run_id,
                "batch_id": batch_id,
                "generated_at": datetime.now().isoformat(),
                "detailed_results": scored,
            })
            write_json_file(batch_dir / "batch_summary.json", {
                "run_id": run_id,
                "batch_id": batch_id,
                "status": "completed",
                "range_start": start,
                "range_end": end,
                **batch_summary,
            })
            state["status"] = "completed"
            state["ended_at"] = datetime.now().isoformat()
            state["error"] = None
            save_manifest(run_root, manifest)
            print(f"✅ batch_{batch_id} completed, timeout_rate={batch_summary.get('timeout_rate', 0.0):.3f}")
        except Exception as exc:
            state["status"] = "failed"
            state["ended_at"] = datetime.now().isoformat()
            state["error"] = {"message": str(exc), "traceback": traceback.format_exc()}
            save_manifest(run_root, manifest)
            print(f"❌ batch_{batch_id} failed: {exc}")

    merged = merge_batch_results(run_root)
    print("\n📦 merge complete")
    print(f"merged_count={merged['merged_count']}")
    print(f"markdown={merged['markdown']}")

    bridge = AliyunOSSBridge.from_env(side=args.side)
    if args.publish_to_oss or bridge.enabled:
        uploaded = _publish_run_root_to_oss(run_root, run_id, side=args.side, bucket=args.bucket)
        if uploaded:
            print(f"☁️ uploaded {len(uploaded)} artifacts to OSS")


if __name__ == "__main__":
    main()
