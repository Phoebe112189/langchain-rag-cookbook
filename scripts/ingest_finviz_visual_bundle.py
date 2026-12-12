"""
Validate and ingest a full 5-profile Finviz bundle.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag.quant_data_adapter import QuantDataAdapter


def _required_profiles(adapter: QuantDataAdapter) -> List[str]:
    cfg = adapter.load_finviz_profiles()
    return [p["profile_id"] for p in cfg.get("profiles", [])]


def _load_signals_manifest(path: str) -> Dict[str, List[dict]]:
    if not path:
        return {}
    p = Path(path)
    if not p.exists():
        raise SystemExit(f"signals manifest not found: {path}")
    with p.open("r", encoding="utf-8") as f:
        payload = json.load(f)
    if not isinstance(payload, dict):
        raise SystemExit("signals manifest must be object: {profile_id: [signals...]}")
    out: Dict[str, List[dict]] = {}
    for k, v in payload.items():
        if isinstance(v, list):
            out[k] = v
    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest full Finviz 5-chart bundle with validation.")
    parser.add_argument("--bundle-id", required=True)
    parser.add_argument("--captured-at", required=True, help="Bundle capture timestamp")
    parser.add_argument(
        "--image-map-json",
        required=True,
        help="JSON object path: {profile_id: '/abs/path/image.png'}",
    )
    parser.add_argument(
        "--signals-manifest-json",
        default="",
        help="Optional JSON object path: {profile_id: [{signal_key,...}]}",
    )
    parser.add_argument("--db-path", default=None)
    args = parser.parse_args()

    adapter = QuantDataAdapter(db_path=args.db_path)
    adapter.ensure_schema()
    required = _required_profiles(adapter)
    with open(args.image_map_json, "r", encoding="utf-8") as f:
        image_map = json.load(f)
    if not isinstance(image_map, dict):
        raise SystemExit("image map must be object: {profile_id: image_path}")

    missing_profiles = [p for p in required if p not in image_map]
    if missing_profiles:
        raise SystemExit(f"missing profiles in image map: {missing_profiles}")

    missing_files: List[str] = []
    for profile_id in required:
        img = str(image_map[profile_id]).strip()
        if not img or not Path(img).exists():
            missing_files.append(profile_id)
    if missing_files:
        raise SystemExit(f"image files missing for profiles: {missing_files}")

    signal_map = _load_signals_manifest(args.signals_manifest_json)

    for profile_id in required:
        adapter.upsert_visual_snapshot(
            snapshot_bundle_id=args.bundle_id,
            profile_id=profile_id,
            captured_at=args.captured_at,
            image_path=str(image_map[profile_id]),
            parse_status="parsed",
            parse_version="v1",
            signals=signal_map.get(profile_id, []),
        )

    adapter.upsert_snapshot_bundle_status(
        snapshot_bundle_id=args.bundle_id,
        captured_at=args.captured_at,
        expected_profile_count=len(required),
        actual_profile_count=len(required),
        bundle_status="complete",
    )

    print("✅ visual bundle ingested")
    print(f"   bundle_id={args.bundle_id}")
    print(f"   expected_profiles={len(required)}")
    print(f"   status=complete")


if __name__ == "__main__":
    main()

