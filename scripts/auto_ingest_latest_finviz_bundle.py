"""
Auto-discover latest trading-day Finviz folder, generate image_map.json,
and ingest a complete 5-profile visual bundle.
"""

from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Dict, List, Tuple
from zoneinfo import ZoneInfo

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from rag.quant_data_adapter import QuantDataAdapter


ET_TZ = ZoneInfo("America/New_York")
CN_TZ = ZoneInfo("Asia/Shanghai")
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}


def _parse_yyMMdd(name: str) -> date | None:
    if not re.fullmatch(r"\d{6}", name):
        return None
    yy = int(name[0:2])
    mm = int(name[2:4])
    dd = int(name[4:6])
    try:
        return date(2000 + yy, mm, dd)
    except ValueError:
        return None


def _previous_business_day(d: date) -> date:
    cur = d
    while cur.weekday() >= 5:
        cur -= timedelta(days=1)
    return cur


def _latest_trading_folder(root: Path) -> Tuple[Path, date]:
    now_et = datetime.now(ET_TZ)
    reference = _previous_business_day(now_et.date())

    candidates: List[Tuple[date, Path]] = []
    for p in root.iterdir():
        if not p.is_dir():
            continue
        parsed = _parse_yyMMdd(p.name)
        if parsed is None:
            continue
        candidates.append((parsed, p))
    if not candidates:
        raise SystemExit(f"No YYMMDD folders under: {root}")

    valid = [(d, p) for d, p in candidates if d <= reference]
    chosen = max(valid, key=lambda x: x[0]) if valid else max(candidates, key=lambda x: x[0])
    return chosen[1], chosen[0]


def _required_profiles(adapter: QuantDataAdapter) -> List[str]:
    cfg = adapter.load_finviz_profiles()
    return [p["profile_id"] for p in cfg.get("profiles", [])]


def _load_images(folder: Path) -> List[Path]:
    images = [p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTS]
    images.sort(key=lambda p: p.stat().st_mtime)
    return images


def _build_image_map(required_profiles: List[str], images: List[Path]) -> Tuple[Dict[str, str], str]:
    if len(images) < len(required_profiles):
        raise SystemExit(f"Not enough images: have {len(images)}, need {len(required_profiles)}")

    pattern_map = {
        "ndx_last_change_cap2b": re.compile(r"^(qqq|ndx)change$", re.IGNORECASE),
        "spx_last_change_cap2b": re.compile(r"^(spy|spx|sp500)change$", re.IGNORECASE),
        "ndx_change_from_open_cap2b": re.compile(r"^(qqq|ndx)openchange$", re.IGNORECASE),
        "spx_change_from_open_cap2b": re.compile(r"^(spy|spx|sp500)openchange$", re.IGNORECASE),
        "spx_volume_usd_cap2b": re.compile(r"^(spy|spx|sp500)vol(ume)?$", re.IGNORECASE),
    }

    out: Dict[str, str] = {}
    used: set[str] = set()

    for profile_id, pattern in pattern_map.items():
        matches = [img for img in images if pattern.search(img.stem)]
        if len(matches) != 1:
            raise SystemExit(
                f"Regex match for {profile_id} returned {len(matches)} files. "
                f"Expected 1. Check filenames."
            )
        path = str(matches[0].resolve())
        out[profile_id] = path
        used.add(path)

    if len(out) == len(required_profiles):
        return out, "regex_match"

    missing = [p for p in required_profiles if p not in out]
    if missing:
        raise SystemExit(f"Regex match failed for profiles: {missing}. Check filenames.")

    return out, "regex_match"


def _load_signal_manifest(folder: Path) -> Dict[str, List[dict]]:
    path = folder / "signals_manifest.json"
    if not path.exists():
        return {}
    with path.open("r", encoding="utf-8") as f:
        payload = json.load(f)
    if not isinstance(payload, dict):
        return {}
    clean: Dict[str, List[dict]] = {}
    for k, v in payload.items():
        if isinstance(v, list):
            clean[k] = v
    return clean


def main() -> None:
    parser = argparse.ArgumentParser(description="Auto-ingest latest Finviz bundle.")
    parser.add_argument(
        "--root-dir",
        default="/Users/phoebewong/Downloads/finviz截图",
        help="Root directory containing YYMMDD subfolders.",
    )
    parser.add_argument(
        "--db-path",
        default=None,
        help="Override sqlite path.",
    )
    parser.add_argument(
        "--bundle-id",
        default="",
        help="Optional explicit bundle id. Default: finviz_<YYMMDD>_auto",
    )
    args = parser.parse_args()

    root = Path(args.root_dir)
    if not root.exists():
        raise SystemExit(f"Root dir does not exist: {root}")

    adapter = QuantDataAdapter(db_path=args.db_path)
    adapter.ensure_schema()
    required = _required_profiles(adapter)

    folder, trade_date = _latest_trading_folder(root)
    images = _load_images(folder)
    image_map, mode = _build_image_map(required, images)

    image_map_path = folder / "image_map.json"
    with image_map_path.open("w", encoding="utf-8") as f:
        json.dump(image_map, f, ensure_ascii=False, indent=2)

    mtimes = [Path(p).stat().st_mtime for p in image_map.values()]
    captured_et = datetime.fromtimestamp(max(mtimes), ET_TZ)
    bundle_id = args.bundle_id.strip() or f"finviz_{trade_date.strftime('%y%m%d')}_auto"
    signal_map = _load_signal_manifest(folder)

    for profile_id in required:
        adapter.upsert_visual_snapshot(
            snapshot_bundle_id=bundle_id,
            profile_id=profile_id,
            captured_at=captured_et.isoformat(),
            image_path=image_map[profile_id],
            parse_status="parsed_auto",
            parse_version=f"v1:{mode}",
            signals=signal_map.get(profile_id, []),
        )

    adapter.upsert_snapshot_bundle_status(
        snapshot_bundle_id=bundle_id,
        captured_at=captured_et.isoformat(),
        expected_profile_count=len(required),
        actual_profile_count=len(required),
        bundle_status="complete",
    )

    print("✅ latest finviz bundle auto-ingested")
    print(f"   folder={folder}")
    print(f"   trade_date={trade_date.isoformat()}")
    print(f"   bundle_id={bundle_id}")
    print(f"   mapping_mode={mode}")
    print(f"   image_map={image_map_path}")
    print(f"   captured_at_et={captured_et.isoformat()}")
    print(f"   captured_at_cn={captured_et.astimezone(CN_TZ).isoformat()}")


if __name__ == "__main__":
    main()
