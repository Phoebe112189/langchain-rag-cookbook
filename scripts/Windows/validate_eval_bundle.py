#!/usr/bin/env python3
"""Validate eval bundle schemas — supports both v1 and v2 golden-set formats."""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any, Dict, List, Optional

from windows_eval_core import load_eval_bundle

REQUIRED_FIELDS_V1 = {
    "question",
    "answer",
    "ground_truth_en",
    "contexts",
}

REQUIRED_FIELDS_V2 = REQUIRED_FIELDS_V1 | {
    "bucket",
    "question_as_of_date",
    "gold_numerics",
    "gold_entities",
    "gold_risks",
    "gold_investment_stance",
    "context_metadata",
}

VALID_BUCKETS = {"financial_extraction", "industry_trend", "company_relation", "trading_desk"}
VALID_STANCES = {"bullish", "bearish", "neutral", None}


def _detect_version(items: List[Dict[str, Any]]) -> str:
    """Infer bundle version from first item that has a 'bucket' field."""
    for item in items:
        if "bucket" in item:
            return "v2"
    return "v1"


def _validate_v2_item(item: Dict[str, Any], idx: int) -> List[str]:
    errors: List[str] = []

    # bucket
    bucket = item.get("bucket")
    if bucket not in VALID_BUCKETS:
        errors.append(f"invalid bucket={bucket!r} (must be one of {sorted(VALID_BUCKETS)})")

    # question_as_of_date format
    qdate = item.get("question_as_of_date", "")
    if qdate and not _is_iso_date(qdate):
        errors.append(f"question_as_of_date={qdate!r} not in YYYY-MM-DD format")

    # gold_numerics
    numerics = item.get("gold_numerics")
    if numerics is not None:
        if not isinstance(numerics, list):
            errors.append("gold_numerics must be a list")
        else:
            for i, entry in enumerate(numerics):
                if not isinstance(entry, dict):
                    errors.append(f"gold_numerics[{i}] must be a dict")
                    continue
                for field in ("name", "value", "tolerance"):
                    if field not in entry:
                        errors.append(f"gold_numerics[{i}] missing field '{field}'")

    # gold_entities
    entities = item.get("gold_entities")
    if entities is not None and not isinstance(entities, dict):
        errors.append("gold_entities must be a dict")

    # gold_risks
    risks = item.get("gold_risks")
    if risks is not None and not isinstance(risks, list):
        errors.append("gold_risks must be a list")

    # gold_investment_stance
    stance = item.get("gold_investment_stance")
    if stance not in VALID_STANCES:
        errors.append(f"gold_investment_stance={stance!r} must be one of {sorted(str(s) for s in VALID_STANCES if s)}")

    # context_metadata roles
    ctx_meta = item.get("context_metadata") or []
    if not isinstance(ctx_meta, list):
        errors.append("context_metadata must be a list")
    else:
        has_strong = any(m.get("role") == "strong" for m in ctx_meta if isinstance(m, dict))
        has_distractor = any(m.get("role") == "distractor" for m in ctx_meta if isinstance(m, dict))
        if not has_strong:
            errors.append("context_metadata has no 'strong' role entry (v2 requires ≥1 strong context)")
        if not has_distractor:
            errors.append("context_metadata has no 'distractor' role entry (v2 requires ≥1 distractor for meaningful context_precision)")
        for i, meta in enumerate(ctx_meta):
            if not isinstance(meta, dict):
                continue
            if not meta.get("evidence_span"):
                errors.append(f"context_metadata[{i}] missing 'evidence_span'")
            if not meta.get("source_file"):
                errors.append(f"context_metadata[{i}] missing 'source_file'")

    # contexts length ≥ 3 for v2
    contexts = item.get("contexts") or []
    if isinstance(contexts, list) and len(contexts) < 3:
        errors.append(f"contexts has {len(contexts)} entries; v2 requires ≥3 (strong + weak + distractor)")

    return errors


def _is_iso_date(s: str) -> bool:
    import re
    return bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", s))


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate a Windows eval bundle (v1 or v2 schema)")
    parser.add_argument("--bundle", required=False, help="Path to eval bundle JSON/JSONL")
    parser.add_argument("bundle_positional", nargs="?", help="Positional bundle path (alternative to --bundle)")
    parser.add_argument("--min-items", type=int, default=1)
    parser.add_argument(
        "--schema-version",
        default=None,
        choices=["v1", "v2"],
        help="Force a schema version (default: auto-detect from first item)",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero on any v2 warning (not just missing required fields)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    bundle_arg = args.bundle or args.bundle_positional
    if not bundle_arg:
        raise SystemExit("error: provide --bundle or a positional bundle path")

    bundle_path = Path(bundle_arg)
    items = load_eval_bundle(bundle_path)
    schema_version = args.schema_version or _detect_version(items)

    print("=== Bundle Validation ===")
    print(f"bundle={bundle_path}")
    print(f"items={len(items)}")
    print(f"schema_version={schema_version}")
    print(f"min_items={args.min_items}")

    # Required-field check (both versions)
    required = REQUIRED_FIELDS_V2 if schema_version == "v2" else REQUIRED_FIELDS_V1
    missing_required: List[tuple] = []
    # A field is "present" if it exists in the item (even as an empty list/dict)
    for idx, item in enumerate(items, 1):
        absent = sorted([f for f in required if f not in item])
        if absent:
            missing_required.append((idx, absent))

    has_error = False

    if missing_required:
        has_error = True
        print(f"\n❌ items_with_missing_required_fields={len(missing_required)}")
        for idx, absent in missing_required[:10]:
            print(f"  - item#{idx}: {', '.join(absent)}")

    # v2-specific deeper checks
    v2_warnings: List[tuple] = []
    if schema_version == "v2":
        for idx, item in enumerate(items, 1):
            errs = _validate_v2_item(item, idx)
            if errs:
                v2_warnings.append((idx, errs))

        if v2_warnings:
            print(f"\n⚠️  items_with_v2_warnings={len(v2_warnings)}")
            for idx, errs in v2_warnings[:10]:
                print(f"  - item#{idx}:")
                for e in errs:
                    print(f"      {e}")
            if args.strict:
                has_error = True

    if len(items) < args.min_items:
        has_error = True
        print(f"\n❌ item count below threshold: {len(items)} < {args.min_items}")

    if has_error:
        raise SystemExit(1)

    print("\n✅ bundle validation passed")
    if schema_version == "v2" and not v2_warnings:
        print("✅ v2 schema checks passed (all items have strong+distractor contexts, evidence_span, source_file)")


if __name__ == "__main__":
    main()
