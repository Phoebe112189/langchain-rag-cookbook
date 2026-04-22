#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

from windows_eval_core import load_eval_bundle


REQUIRED_FIELDS = {
    "question",
    "answer",
    "ground_truth_en",
    "contexts",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a Windows eval bundle")
    parser.add_argument("--bundle", required=True, help="Path to eval bundle JSON/JSONL")
    parser.add_argument("--min-items", type=int, default=1)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bundle_path = Path(args.bundle)
    items = load_eval_bundle(bundle_path)

    missing = []
    for idx, item in enumerate(items, 1):
        absent = sorted([field for field in REQUIRED_FIELDS if not item.get(field)])
        if absent:
            missing.append((idx, absent))

    print("=== Bundle Validation ===")
    print(f"bundle={bundle_path}")
    print(f"items={len(items)}")
    print(f"min_items={args.min_items}")
    if missing:
        print(f"missing_items={len(missing)}")
        for idx, absent in missing[:10]:
            print(f"  - item#{idx}: {', '.join(absent)}")
        raise SystemExit(1)

    if len(items) < args.min_items:
        raise SystemExit(f"bundle item count below threshold: {len(items)} < {args.min_items}")

    print("✅ bundle validation passed")


if __name__ == "__main__":
    main()

