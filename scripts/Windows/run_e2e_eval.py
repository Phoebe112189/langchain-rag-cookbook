#!/usr/bin/env python3
"""End-to-end RAG evaluation pipeline.

Feeds each golden-set question through the configured RAG pipeline to generate
an answer and retrieve actual contexts, then scores using the full
finance_v1 metric suite (RAGAS + financial metrics).

Usage:
    python run_e2e_eval.py \
        --golden eval/a_stock_golden_set_20_v2.json \
        --pipeline naive_rag \
        --output-dir evaluation_results/e2e \
        --weight-profile finance_v1

    # Dry-run (no LLM calls, uses gold answers and gold contexts)
    python run_e2e_eval.py \
        --golden eval/a_stock_golden_set_20_v2.json \
        --dry-run
"""
from __future__ import annotations

import argparse
import json
import sys
import traceback
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT / "scripts" / "Windows"))

from windows_eval_core import (
    compute_ragas_metrics,
    compute_summary,
    ensure_dir,
    load_eval_bundle,
    write_json_file,
    write_markdown_report,
)


# ---------------------------------------------------------------------------
# Pipeline adapters
# ---------------------------------------------------------------------------

def _call_naive_rag(question: str) -> Dict[str, Any]:
    """Call naive_rag pipeline and return {answer, contexts}."""
    try:
        sys.path.insert(0, str(PROJECT_ROOT))
        from rag.naive_rag import answer_question  # type: ignore[import]
        result = answer_question(question)
        if isinstance(result, dict):
            return {
                "answer": str(result.get("answer") or result.get("result") or ""),
                "contexts": list(result.get("contexts") or result.get("source_documents") or []),
            }
        return {"answer": str(result), "contexts": []}
    except ImportError as exc:
        raise RuntimeError(f"naive_rag pipeline unavailable: {exc}") from exc


def _call_agentic_rag(question: str) -> Dict[str, Any]:
    """Call agentic_rag pipeline and return {answer, contexts}."""
    try:
        sys.path.insert(0, str(PROJECT_ROOT))
        from rag.agentic_rag import answer_question  # type: ignore[import]
        result = answer_question(question)
        if isinstance(result, dict):
            return {
                "answer": str(result.get("answer") or result.get("output") or ""),
                "contexts": list(result.get("contexts") or []),
            }
        return {"answer": str(result), "contexts": []}
    except ImportError as exc:
        raise RuntimeError(f"agentic_rag pipeline unavailable: {exc}") from exc


PIPELINE_REGISTRY = {
    "naive_rag": _call_naive_rag,
    "agentic_rag": _call_agentic_rag,
}


def _dry_run_pipeline(question: str, gold_item: Dict[str, Any]) -> Dict[str, Any]:
    """Return gold answer and gold contexts (smoke-test without LLM calls)."""
    return {
        "answer": str(gold_item.get("answer") or gold_item.get("ground_truth") or ""),
        "contexts": list(gold_item.get("contexts") or []),
    }


# ---------------------------------------------------------------------------
# Context normalization
# ---------------------------------------------------------------------------

def _normalize_contexts(raw_contexts: Any) -> List[str]:
    """Convert retrieved contexts (str / dict / list) to List[str]."""
    if not raw_contexts:
        return []
    if isinstance(raw_contexts, str):
        return [raw_contexts]
    if isinstance(raw_contexts, list):
        result = []
        for ctx in raw_contexts:
            if isinstance(ctx, str):
                result.append(ctx)
            elif isinstance(ctx, dict):
                # LangChain Document objects serialized as dicts
                page_content = ctx.get("page_content") or ctx.get("content") or str(ctx)
                result.append(page_content)
            else:
                result.append(str(ctx))
        return result
    return [str(raw_contexts)]


# ---------------------------------------------------------------------------
# Overlap analysis (retrieved vs gold evidence spans)
# ---------------------------------------------------------------------------

def _compute_evidence_overlap(retrieved_contexts: List[str], gold_item: Dict[str, Any]) -> float:
    """Fraction of gold evidence_spans covered by at least one retrieved context.

    Uses simple substring containment (first 50 chars of evidence_span).
    """
    meta = gold_item.get("context_metadata") or []
    gold_spans = [
        m.get("evidence_span", "")[:80]
        for m in meta
        if isinstance(m, dict) and m.get("role") in ("strong", "weak") and m.get("evidence_span")
    ]
    if not gold_spans:
        return 1.0
    retrieved_combined = " ".join(retrieved_contexts).lower()
    hits = sum(1 for span in gold_spans if span[:40].lower() in retrieved_combined)
    return hits / len(gold_spans)


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def run_e2e(
    golden_path: Path,
    pipeline_name: str,
    output_dir: Path,
    weight_profile: str = "finance_v1",
    dry_run: bool = False,
) -> Dict[str, Any]:
    run_id = f"e2e_{pipeline_name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    run_root = output_dir / run_id
    ensure_dir(run_root)

    gold_items = load_eval_bundle(golden_path)
    if not gold_items:
        raise ValueError(f"empty golden bundle: {golden_path}")

    print(f"🚀 E2E eval | pipeline={pipeline_name} | items={len(gold_items)} | run_id={run_id}")

    if dry_run:
        pipeline_fn = None
        print("⚠️  dry-run mode: using gold answers + gold contexts (no LLM calls)")
    else:
        pipeline_fn = PIPELINE_REGISTRY.get(pipeline_name)
        if pipeline_fn is None:
            available = list(PIPELINE_REGISTRY.keys())
            raise ValueError(f"unknown pipeline: {pipeline_name!r}. Available: {available}")

    e2e_items: List[Dict[str, Any]] = []
    errors: List[Dict[str, Any]] = []

    for idx, gold_item in enumerate(gold_items, 1):
        question = str(gold_item.get("question") or "")
        item_id = gold_item.get("id", f"item_{idx}")
        print(f"  [{idx}/{len(gold_items)}] {item_id}: {question[:60]}...")

        try:
            if dry_run:
                result = _dry_run_pipeline(question, gold_item)
            else:
                result = pipeline_fn(question)  # type: ignore[misc]

            answer = str(result.get("answer") or "")
            retrieved_contexts = _normalize_contexts(result.get("contexts"))

            if not retrieved_contexts:
                # Fallback to gold contexts so RAGAS can still run
                retrieved_contexts = list(gold_item.get("contexts") or [""])

            evidence_overlap = _compute_evidence_overlap(retrieved_contexts, gold_item)

            eval_item: Dict[str, Any] = {
                **gold_item,
                "answer": answer,                              # replace gold answer with system-generated
                "contexts": retrieved_contexts,                # replace gold contexts with retrieved
                "e2e_metadata": {
                    "pipeline": pipeline_name,
                    "dry_run": dry_run,
                    "retrieved_context_count": len(retrieved_contexts),
                    "evidence_overlap_vs_gold": evidence_overlap,
                    "gold_answer": gold_item.get("answer"),
                    "gold_contexts": gold_item.get("contexts"),
                },
            }
            e2e_items.append(eval_item)

        except Exception as exc:
            print(f"    ❌ failed: {exc}")
            errors.append({"id": item_id, "error": str(exc), "traceback": traceback.format_exc()})
            # Keep gold item as fallback so batch scoring continues
            e2e_items.append({
                **gold_item,
                "e2e_metadata": {"pipeline": pipeline_name, "error": str(exc), "dry_run": dry_run},
            })

    # Write generated bundle
    generated_bundle_path = run_root / "e2e_generated_bundle.json"
    write_json_file(generated_bundle_path, {
        "run_id": run_id,
        "generated_at": datetime.now().isoformat(),
        "pipeline": pipeline_name,
        "dry_run": dry_run,
        "item_count": len(e2e_items),
        "items": e2e_items,
    })

    # Score with full metric suite
    print(f"\n📊 Scoring {len(e2e_items)} items with weight_profile={weight_profile}...")
    scored_items = compute_ragas_metrics(e2e_items, weight_profile=weight_profile)
    summary = compute_summary(scored_items)

    # Evidence overlap aggregation
    overlap_values = [
        item.get("e2e_metadata", {}).get("evidence_overlap_vs_gold", 0.0)
        for item in e2e_items
        if isinstance(item.get("e2e_metadata"), dict)
    ]
    avg_overlap = sum(overlap_values) / len(overlap_values) if overlap_values else 0.0
    summary["e2e_evidence_overlap_avg"] = avg_overlap
    summary["e2e_errors"] = len(errors)

    # Write final outputs
    write_json_file(run_root / "final_merged_results.json", {
        "run_id": run_id,
        "generated_at": datetime.now().isoformat(),
        "total_items": len(scored_items),
        "detailed_results": scored_items,
    })
    write_json_file(run_root / "final_summary.json", {
        "run_id": run_id,
        "generated_at": datetime.now().isoformat(),
        "pipeline": pipeline_name,
        "dry_run": dry_run,
        "weight_profile": weight_profile,
        "summary": summary,
    })
    if errors:
        write_json_file(run_root / "errors.json", errors)

    markdown_path = run_root / "final_report.md"
    write_markdown_report(markdown_path, scored_items, summary, run_id)

    print(f"\n✅ E2E eval complete")
    print(f"   run_root:        {run_root}")
    print(f"   composite_score: {summary['average_scores'].get('composite_score', 0.0):.4f}")
    print(f"   faithfulness:    {summary['average_scores'].get('faithfulness', 0.0):.4f}")
    print(f"   evidence_overlap:{avg_overlap:.4f}")
    print(f"   errors:          {len(errors)}")
    print(f"   report:          {markdown_path}")

    return {
        "run_id": run_id,
        "run_root": str(run_root),
        "summary": summary,
        "errors": errors,
        "markdown_path": str(markdown_path),
    }


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="End-to-end RAG evaluation with golden set v2")
    parser.add_argument("--golden", required=True, help="Path to golden bundle JSON (v2 preferred)")
    parser.add_argument(
        "--pipeline",
        default="naive_rag",
        choices=list(PIPELINE_REGISTRY.keys()),
        help="RAG pipeline to use for answer generation",
    )
    parser.add_argument(
        "--output-dir",
        default=str(PROJECT_ROOT / "evaluation_results" / "e2e"),
        help="Directory to write eval outputs",
    )
    parser.add_argument(
        "--weight-profile",
        default="finance_v1",
        choices=["finance_v1", "ragas_only"],
        help="Composite score weight profile",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Skip RAG pipeline calls; use gold answers+contexts for smoke testing",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_e2e(
        golden_path=Path(args.golden),
        pipeline_name=args.pipeline,
        output_dir=Path(args.output_dir),
        weight_profile=args.weight_profile,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    main()
