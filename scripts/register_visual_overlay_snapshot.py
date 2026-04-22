"""
Register visual overlay snapshot observations into independent structured store.

Expected usage:
1) Capture Finviz screenshots externally.
2) Parse/annotate signals (manual or model) into a compact JSON.
3) Register bundle/profile-level results here for downstream quant agent usage.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag.quant_data_adapter import QuantDataAdapter


def load_signal_rows(signal_json_path: str) -> List[Dict[str, Any]]:
    if not signal_json_path:
        return []
    payload_path = Path(signal_json_path)
    if not payload_path.exists():
        raise SystemExit(f"Signal json does not exist: {payload_path}")
    with payload_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        rows = data.get("signals", [])
        if isinstance(rows, list):
            return rows
    raise SystemExit("Signal json must be a list or an object containing `signals` list")


def main() -> None:
    parser = argparse.ArgumentParser(description="Register one visual snapshot profile result.")
    parser.add_argument("--bundle-id", required=True, help="Logical bundle id for the 5-chart batch.")
    parser.add_argument("--profile-id", required=True, help="Profile id from finviz_visual_profiles_v1.json")
    parser.add_argument("--captured-at", required=True, help="ISO timestamp in UTC or local timezone.")
    parser.add_argument("--image-path", required=True, help="Absolute image path.")
    parser.add_argument("--parse-status", default="parsed", choices=["parsed", "pending", "failed"])
    parser.add_argument("--parse-version", default="v1")
    parser.add_argument(
        "--signals-json",
        default="",
        help="Optional json file path. list[{signal_key, signal_value, signal_label, details}]",
    )
    parser.add_argument("--db-path", default=None, help="Override sqlite path.")
    args = parser.parse_args()

    signal_rows = load_signal_rows(args.signals_json)
    adapter = QuantDataAdapter(db_path=args.db_path)
    adapter.ensure_schema()
    adapter.upsert_visual_snapshot(
        snapshot_bundle_id=args.bundle_id,
        profile_id=args.profile_id,
        captured_at=args.captured_at,
        image_path=args.image_path,
        parse_status=args.parse_status,
        parse_version=args.parse_version,
        signals=signal_rows,
    )
    print("✅ visual snapshot registered")
    print(f"   bundle_id={args.bundle_id}")
    print(f"   profile_id={args.profile_id}")
    print(f"   signal_rows={len(signal_rows)}")


if __name__ == "__main__":
    main()

