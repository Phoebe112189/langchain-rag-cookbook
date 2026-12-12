#!/usr/bin/env python3
"""
Train a Cross-Encoder reranker on JSONL datasets.

Input schema (JSONL):
  {"query": "...", "passage": "...", "label": 0|1|2}

Outputs:
  - model directory (CrossEncoder.save)
  - training_report.json with dataset stats and args
"""
from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path
from typing import Dict, List
import random

PROJECT_ROOT = Path(__file__).resolve().parents[1]

VALID_LABELS = {0, 1, 2}


def _read_jsonl(path: Path) -> List[Dict]:
    rows: List[Dict] = []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            rows.append(json.loads(line))
    return rows


def _scale_label(label: float, max_label: float) -> float:
    if max_label <= 0:
        return float(label)
    return float(label) / max_label


def main() -> int:
    parser = argparse.ArgumentParser(description="Train Cross-Encoder reranker")
    parser.add_argument(
        "--train",
        default="artifacts/rerank_dataset/rerank_train.jsonl",
        help="Training JSONL",
    )
    parser.add_argument(
        "--valid",
        default="artifacts/rerank_dataset/rerank_valid.jsonl",
        help="Validation JSONL (optional)",
    )
    parser.add_argument(
        "--output-dir",
        default="artifacts/reranker_model",
        help="Output model directory",
    )
    parser.add_argument(
        "--model-name",
        default="cross-encoder/ms-marco-MiniLM-L-6-v2",
        help="Base CrossEncoder model",
    )
    parser.add_argument("--epochs", type=int, default=1)
    parser.add_argument("--batch-size", type=int, default=8)
    parser.add_argument("--max-length", type=int, default=512)
    parser.add_argument("--lr", type=float, default=2e-5)
    parser.add_argument(
        "--num-labels",
        type=int,
        default=1,
        help="1 for regression, >1 for classification",
    )
    parser.add_argument(
        "--label-max",
        type=float,
        default=2.0,
        help="Max label value used for regression scaling",
    )
    # Quality gate
    parser.add_argument("--min-unique-query-ratio", type=float, default=0.6)
    parser.add_argument("--min-label-coverage", type=int, default=2)
    parser.add_argument("--min-rows", type=int, default=50)
    parser.add_argument("--max-dup-rate", type=float, default=0.5)
    parser.add_argument("--dry-run", action="store_true", help="Only validate dataset, do not train")
    parser.add_argument("--quality-report", default="", help="Quality report output path")
    parser.add_argument("--sample-n", type=int, default=20, help="Sample size for manual audit")
    parser.add_argument("--sample-out", default="", help="Sample output JSONL path")
    args = parser.parse_args()

    train_path = Path(args.train)
    if not train_path.exists():
        print(f"ERROR: train file not found: {train_path}")
        return 1
    valid_path = Path(args.valid)
    has_valid = valid_path.exists()

    train_rows = _read_jsonl(train_path)
    valid_rows = _read_jsonl(valid_path) if has_valid else []

    # -------- Quality Gate --------
    queries = [str(r.get("query", "")).strip() for r in train_rows]
    passages = [str(r.get("passage", "")).strip() for r in train_rows]
    labels = [r.get("label", None) for r in train_rows]
    label_counts = Counter(labels)
    unique_queries = len(set(queries))
    total_rows = len(train_rows)
    dup_rate = 1.0 - (unique_queries / total_rows if total_rows else 0.0)
    label_coverage = len([k for k in label_counts if k in VALID_LABELS])

    quality = {
        "train_rows": total_rows,
        "unique_queries": unique_queries,
        "unique_query_ratio": (unique_queries / total_rows) if total_rows else 0.0,
        "dup_rate": dup_rate,
        "label_counts": dict(label_counts),
        "label_coverage": label_coverage,
        "min_rows_target": args.min_rows,
        "min_unique_query_ratio_target": args.min_unique_query_ratio,
        "max_dup_rate_target": args.max_dup_rate,
        "min_label_coverage_target": args.min_label_coverage,
    }

    quality["pass"] = (
        total_rows >= args.min_rows
        and quality["unique_query_ratio"] >= args.min_unique_query_ratio
        and dup_rate <= args.max_dup_rate
        and label_coverage >= args.min_label_coverage
    )

    report_path = Path(args.quality_report) if args.quality_report else Path(args.output_dir) / "quality_report.json"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(quality, ensure_ascii=False, indent=2), encoding="utf-8")

    # Sample for manual audit
    if total_rows and args.sample_n > 0:
        rng = random.Random(42)
        sample_n = min(args.sample_n, total_rows)
        sample_rows = rng.sample(train_rows, sample_n)
        sample_path = Path(args.sample_out) if args.sample_out else Path(args.output_dir) / "quality_sample.jsonl"
        with sample_path.open("w", encoding="utf-8") as f:
            for row in sample_rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")

    if args.dry_run:
        print(f"Dry run only. Quality report: {report_path}")
        return 0

    if not quality["pass"]:
        print("ERROR: Quality gate failed. See report:", report_path)
        return 1

    try:
        from sentence_transformers import CrossEncoder, InputExample
        from torch.utils.data import DataLoader
        from sentence_transformers.evaluation import RerankingEvaluator
    except Exception as exc:
        print("ERROR: sentence-transformers not installed.")
        print("Install with: pip install sentence-transformers")
        print(f"Details: {exc}")
        return 1

    print(f"Train rows: {len(train_rows)} | Label dist: {label_counts}")
    if has_valid:
        print(f"Valid rows: {len(valid_rows)}")

    def _to_examples(rows: List[Dict], is_regression: bool) -> List[InputExample]:
        examples: List[InputExample] = []
        for r in rows:
            query = str(r.get("query", ""))
            passage = str(r.get("passage", ""))
            label = r.get("label", 0)
            if is_regression:
                label = _scale_label(label, args.label_max)
            examples.append(InputExample(texts=[query, passage], label=float(label)))
        return examples

    def _to_rerank_samples(rows: List[Dict]) -> List[Dict]:
        """Convert to RerankingEvaluator format."""
        samples = []
        for r in rows:
            query = str(r.get("query", ""))
            passage = str(r.get("passage", ""))
            label = int(r.get("label", 0))
            # For reranking, we treat relevant (label > 0) as positive
            is_relevant = label > 0
            samples.append({
                "query": query,
                "positive": [passage] if is_relevant else [],
                "negative": [passage] if not is_relevant else []
            })
        return samples

    is_regression = args.num_labels == 1
    train_samples = _to_examples(train_rows, is_regression)
    valid_rerank_samples = _to_rerank_samples(valid_rows) if has_valid else []

    model = CrossEncoder(
        args.model_name,
        num_labels=args.num_labels,
        max_length=args.max_length,
    )

    train_dataloader = DataLoader(train_samples, shuffle=True, batch_size=args.batch_size)
    evaluator = None
    if valid_rerank_samples:
        evaluator = RerankingEvaluator(
            valid_rerank_samples,
            name="valid",
            at_k=10
        )

    model.fit(
        train_dataloader=train_dataloader,
        evaluator=evaluator,
        epochs=args.epochs,
        warmup_steps=int(0.1 * len(train_dataloader)),
        optimizer_params={"lr": args.lr},
    )

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    model.save(str(out_dir))

    report = {
        "train_path": str(train_path),
        "valid_path": str(valid_path) if has_valid else None,
        "train_rows": len(train_rows),
        "valid_rows": len(valid_rows),
        "label_distribution": dict(label_counts),
        "model_name": args.model_name,
        "num_labels": args.num_labels,
        "max_length": args.max_length,
        "epochs": args.epochs,
        "batch_size": args.batch_size,
        "lr": args.lr,
        "label_max": args.label_max,
        "output_dir": str(out_dir),
    }
    (out_dir / "training_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"Model saved: {out_dir}")
    print(f"Report: {out_dir / 'training_report.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
