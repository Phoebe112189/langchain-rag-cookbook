#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path


# NOTE:
# Current 20-question v2 bundle is mixed-market.
# This curated subset keeps only China/A-share-theme questions and excludes
# explicit non-A-share targets such as US/KR equities and macro commodities.
PURE_A_SHARE_THEME_IDS = [
    "v2_it_001",  # 国产算力服务器受益逻辑
    "v2_it_005",  # 非GPU服务器独立上行驱动
    "v2_cr_003",  # 阿里云国内AI基础设施竞争优势（中国主题）
    "v2_cr_005",  # 腾讯/网易AI游戏受益逻辑（中国主题）
    "v2_td_005",  # 中国AI应用四大担忧与反驳（中国主题）
]


def main() -> None:
    parser = argparse.ArgumentParser(description="Create pure A-share theme eval bundle from mixed v2 bundle")
    parser.add_argument("--input", default="eval/a_stock_golden_set_20_v2.json")
    parser.add_argument("--output", default="eval/china_equities_theme_golden_set_5_v1.json")
    args = parser.parse_args()

    src_path = Path(args.input)
    dst_path = Path(args.output)

    payload = json.loads(src_path.read_text(encoding="utf-8"))
    items = payload.get("items") if isinstance(payload, dict) else payload
    if not isinstance(items, list):
        raise SystemExit("Input bundle must be a list or an object with 'items' list")

    keep = []
    keep_set = set(PURE_A_SHARE_THEME_IDS)
    for it in items:
        if isinstance(it, dict) and it.get("id") in keep_set:
            keep.append(it)

    found_ids = {it.get("id") for it in keep}
    missing = [qid for qid in PURE_A_SHARE_THEME_IDS if qid not in found_ids]
    if missing:
        raise SystemExit(f"Missing ids from source bundle: {missing}")

    out = {
        "bundle_name": "china_equities_theme_golden_set_5_v1",
        "bundle_scope": "CHINA_EQUITIES_THEME",
        "bundle_notes": [
            "Curated from a_stock_golden_set_20_v2",
            "Exclude explicit non-China targets (US/KR equities, commodities macro views)",
            "Scope = A-share + H-share + China ADR + China sector themes",
        ],
        "source_bundle": str(src_path),
        "item_count": len(keep),
        "items": keep,
    }
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    dst_path.write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({"output": str(dst_path), "item_count": len(keep), "ids": PURE_A_SHARE_THEME_IDS}, ensure_ascii=False))


if __name__ == "__main__":
    main()
