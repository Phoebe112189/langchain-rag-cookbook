#!/usr/bin/env python3
"""Interactive helper to build or extend an a_stock_golden_set v2 bundle.

Usage:
    # Add a new item interactively
    python build_golden_set_v2.py --output eval/a_stock_golden_set_20_v2.json

    # Validate an existing v2 bundle
    python build_golden_set_v2.py --validate eval/a_stock_golden_set_20_v2.json

    # Extract context spans from a real markdown document
    python build_golden_set_v2.py --extract-spans documents/一体化Markdown/xxx.md --query "HBM收入占比"

    # Print a summary of bucket distribution
    python build_golden_set_v2.py --summary eval/a_stock_golden_set_20_v2.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[2]
VALID_BUCKETS = ["financial_extraction", "industry_trend", "company_relation", "trading_desk"]
VALID_STANCES = ["bullish", "bearish", "neutral"]
VALID_ROLES = ["strong", "weak", "distractor"]


# ---------------------------------------------------------------------------
# Span extraction from markdown
# ---------------------------------------------------------------------------

def extract_candidate_spans(md_path: Path, query: str, context_chars: int = 200) -> List[Dict[str, Any]]:
    """Find paragraphs in a markdown file that mention query keywords.

    Returns list of {span, start_char, paragraph_index} dicts.
    """
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    paragraphs = [p.strip() for p in re.split(r"\n{2,}", text) if p.strip()]
    keywords = re.findall(r"[\w\u4e00-\u9fff]+", query.lower())

    results = []
    for idx, para in enumerate(paragraphs):
        para_lower = para.lower()
        if any(kw in para_lower for kw in keywords):
            span = para[:context_chars]
            results.append({
                "paragraph_index": idx,
                "span": span,
                "full_paragraph": para,
            })
    return results


# ---------------------------------------------------------------------------
# Bundle I/O
# ---------------------------------------------------------------------------

def load_bundle(path: Path) -> Dict[str, Any]:
    if not path.exists():
        return {
            "bundle_version": "2.0",
            "generated_at": date.today().isoformat(),
            "schema_notes": "v2 golden set: real-doc-grounded, 4-bucket taxonomy, mixed strong/weak/distractor contexts",
            "item_count": 0,
            "items": [],
        }
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_bundle(path: Path, bundle: Dict[str, Any]) -> None:
    bundle["item_count"] = len(bundle.get("items", []))
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(bundle, f, ensure_ascii=False, indent=2)
    print(f"✅ saved {bundle['item_count']} items → {path}")


# ---------------------------------------------------------------------------
# Interactive item builder
# ---------------------------------------------------------------------------

def _prompt(label: str, default: str = "") -> str:
    suffix = f" [{default}]" if default else ""
    val = input(f"  {label}{suffix}: ").strip()
    return val or default


def _prompt_list(label: str) -> List[str]:
    raw = _prompt(label, "")
    return [x.strip() for x in raw.split(",") if x.strip()]


def _prompt_numerics() -> List[Dict[str, Any]]:
    items = []
    print("  gold_numerics (leave name blank to stop):")
    while True:
        name = input("    name: ").strip()
        if not name:
            break
        value = float(input("    value: ").strip())
        tolerance = float(input("    tolerance [0.05]: ").strip() or "0.05")
        items.append({"name": name, "value": value, "tolerance": tolerance})
    return items


def _prompt_context_metadata() -> List[Dict[str, Any]]:
    metas = []
    print("  context_metadata (leave source_file blank to stop):")
    while True:
        src = input("    source_file: ").strip()
        if not src:
            break
        span = input("    evidence_span: ").strip()
        pub_date = input("    publish_date_iso [today]: ").strip() or date.today().isoformat()
        doc_type = input("    doc_type: ").strip()
        ticker = input("    ticker (or blank): ").strip() or None
        sector = input("    sector: ").strip()
        role = _prompt("    role", "strong")
        if role not in VALID_ROLES:
            role = "strong"
        metas.append({
            "source_file": src,
            "evidence_span": span,
            "publish_date_iso": pub_date,
            "doc_type": doc_type,
            "ticker": ticker,
            "sector": sector,
            "role": role,
        })
    return metas


def build_item_interactively(existing_ids: set) -> Optional[Dict[str, Any]]:
    print("\n--- Add new golden set item ---")
    item_id = _prompt("id (e.g. v2_fe_006)")
    if not item_id:
        return None
    if item_id in existing_ids:
        print(f"  ⚠️  id '{item_id}' already exists, skipping")
        return None

    bucket = _prompt("bucket", "financial_extraction")
    if bucket not in VALID_BUCKETS:
        print(f"  ⚠️  invalid bucket; choose from {VALID_BUCKETS}")
        return None

    qdate = _prompt("question_as_of_date (YYYY-MM-DD)", date.today().isoformat())
    question = _prompt("question")
    answer = _prompt("answer")
    ground_truth = _prompt("ground_truth")
    ground_truth_en = _prompt("ground_truth_en")

    print("  contexts (one per line, blank to stop):")
    contexts = []
    while True:
        ctx = input("    context: ").strip()
        if not ctx:
            break
        contexts.append(ctx)

    context_metadata = _prompt_context_metadata()
    gold_numerics = _prompt_numerics()

    tickers = _prompt_list("gold_entities.tickers (comma-sep)")
    companies = _prompt_list("gold_entities.companies (comma-sep)")
    sectors = _prompt_list("gold_entities.sectors (comma-sep)")
    gold_risks = _prompt_list("gold_risks (comma-sep, use taxonomy category names)")
    stance = _prompt("gold_investment_stance", "bullish")
    if stance not in VALID_STANCES:
        stance = "bullish"

    return {
        "id": item_id,
        "bucket": bucket,
        "question_as_of_date": qdate,
        "question": question,
        "answer": answer,
        "ground_truth": ground_truth,
        "ground_truth_en": ground_truth_en,
        "contexts": contexts,
        "context_metadata": context_metadata,
        "gold_numerics": gold_numerics,
        "gold_entities": {"tickers": tickers, "companies": companies, "sectors": sectors},
        "gold_risks": gold_risks,
        "gold_investment_stance": stance,
    }


# ---------------------------------------------------------------------------
# Summary / validate
# ---------------------------------------------------------------------------

def print_summary(bundle: Dict[str, Any]) -> None:
    items = bundle.get("items", [])
    print(f"\n=== Bundle Summary (v{bundle.get('bundle_version', '?')}) ===")
    print(f"total items: {len(items)}")
    from collections import Counter
    bucket_counts = Counter(item.get("bucket", "unknown") for item in items)
    print("bucket distribution:")
    for bucket in VALID_BUCKETS:
        print(f"  {bucket}: {bucket_counts.get(bucket, 0)}")
    stance_counts = Counter(item.get("gold_investment_stance") for item in items)
    print(f"stance distribution: {dict(stance_counts)}")
    ctx_lengths = [len(item.get("contexts", [])) for item in items]
    avg_ctx = sum(ctx_lengths) / len(ctx_lengths) if ctx_lengths else 0
    print(f"avg contexts per item: {avg_ctx:.1f}")
    items_with_distractor = sum(
        1 for item in items
        if any(m.get("role") == "distractor" for m in (item.get("context_metadata") or []))
    )
    print(f"items with distractor context: {items_with_distractor}/{len(items)}")
    items_with_numerics = sum(1 for item in items if item.get("gold_numerics"))
    print(f"items with gold_numerics: {items_with_numerics}/{len(items)}")


def validate_bundle(bundle: Dict[str, Any]) -> bool:
    items = bundle.get("items", [])
    errors = []
    for idx, item in enumerate(items, 1):
        iid = item.get("id", f"item#{idx}")
        if item.get("bucket") not in VALID_BUCKETS:
            errors.append(f"{iid}: invalid bucket={item.get('bucket')!r}")
        if not item.get("question"):
            errors.append(f"{iid}: missing question")
        if not item.get("answer"):
            errors.append(f"{iid}: missing answer")
        if not item.get("ground_truth_en"):
            errors.append(f"{iid}: missing ground_truth_en")
        ctx = item.get("contexts") or []
        if len(ctx) < 3:
            errors.append(f"{iid}: only {len(ctx)} contexts (v2 requires ≥3)")
        meta = item.get("context_metadata") or []
        roles = {m.get("role") for m in meta if isinstance(m, dict)}
        if "strong" not in roles:
            errors.append(f"{iid}: no 'strong' context_metadata")
        if "distractor" not in roles:
            errors.append(f"{iid}: no 'distractor' context_metadata")

    if errors:
        print(f"\n❌ validation failed ({len(errors)} errors):")
        for e in errors[:20]:
            print(f"  - {e}")
        return False
    print(f"\n✅ all {len(items)} items pass v2 validation")
    return True


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build or inspect a v2 golden eval bundle")
    parser.add_argument("--output", help="Bundle JSON path to add items to")
    parser.add_argument("--validate", metavar="BUNDLE", help="Validate an existing bundle")
    parser.add_argument("--summary", metavar="BUNDLE", help="Print bundle summary")
    parser.add_argument("--extract-spans", metavar="MD_FILE", help="Extract candidate spans from a markdown file")
    parser.add_argument("--query", default="", help="Keyword query for --extract-spans")
    parser.add_argument("--n", type=int, default=5, help="Number of spans to show (default: 5)")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.extract_spans:
        md_path = Path(args.extract_spans)
        if not md_path.exists():
            sys.exit(f"file not found: {md_path}")
        spans = extract_candidate_spans(md_path, args.query)
        print(f"\n=== Candidate spans from {md_path.name} (query='{args.query}') ===")
        for i, s in enumerate(spans[: args.n], 1):
            print(f"\n[{i}] paragraph #{s['paragraph_index']}")
            print(f"  {s['span'][:300]}")
        return

    if args.summary:
        bundle = load_bundle(Path(args.summary))
        print_summary(bundle)
        return

    if args.validate:
        bundle = load_bundle(Path(args.validate))
        validate_bundle(bundle)
        return

    if args.output:
        output_path = Path(args.output)
        bundle = load_bundle(output_path)
        existing_ids = {item.get("id") for item in bundle.get("items", [])}
        print(f"Loaded {len(bundle['items'])} existing items from {output_path}")
        while True:
            item = build_item_interactively(existing_ids)
            if item is None:
                break
            bundle["items"].append(item)
            existing_ids.add(item["id"])
            save_bundle(output_path, bundle)
            cont = input("\nAdd another item? [y/N]: ").strip().lower()
            if cont != "y":
                break
        print_summary(bundle)
        return

    print("Use --output, --validate, --summary, or --extract-spans. See --help.")


if __name__ == "__main__":
    main()
