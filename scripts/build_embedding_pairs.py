#!/usr/bin/env python3
"""
Build embedding contrastive pairs dataset (no training).

Accepted input formats:
1) JSON/JSONL with {"query": str, "passage": str, "label": int}
2) RAGAS-style dataset with {"question": str, "contexts": [str], "ground_truth": str}
   - Each context treated as positive (label=1)
"""
from __future__ import annotations

import argparse
import random
import sys
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.dataset_utils import (
    normalize_text,
    read_json_or_jsonl,
    save_stats,
    split_indices,
    write_jsonl,
)


def _from_pairs(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for row in rows:
        out.append(
            {
                "query": normalize_text(row.get("query", "")),
                "passage": normalize_text(row.get("passage", "")),
                "label": int(row.get("label", 0)),
            }
        )
    return out


def _from_ragas(rows: List[Dict[str, Any]], sample_neg: int, seed: int) -> List[Dict[str, Any]]:
    rng = random.Random(seed)
    out: List[Dict[str, Any]] = []
    for row in rows:
        query = normalize_text(row.get("question", ""))
        contexts = row.get("contexts") or []
        if not contexts and row.get("context"):
            contexts = [row.get("context")]
        positives = [normalize_text(c) for c in contexts if c]
        for ctx in positives:
            out.append({"query": query, "passage": ctx, "label": 1})
        if sample_neg > 0 and positives:
            candidates = []
            for r in rows:
                if r.get("contexts"):
                    candidates.extend([normalize_text(c) for c in r.get("contexts") or []])
                elif r.get("context"):
                    candidates.append(normalize_text(r.get("context", "")))
            rng.shuffle(candidates)
            for neg in candidates[:sample_neg]:
                if neg and neg not in positives:
                    out.append({"query": query, "passage": neg, "label": 0})
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Build embedding pairs dataset (no training)")
    parser.add_argument("--input", required=True, help="Input JSON/JSONL")
    parser.add_argument("--output-dir", default="artifacts/embedding_pairs")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--split", default="0.8,0.1,0.1")
    parser.add_argument("--sample-neg", type=int, default=2, help="Negatives per query (ragas format)")
    args = parser.parse_args()

    rows = read_json_or_jsonl(Path(args.input))
    if rows and "passage" in rows[0]:
        items = _from_pairs(rows)
    else:
        items = _from_ragas(rows, args.sample_neg, args.seed)

    ratios = tuple(float(x) for x in args.split.split(","))
    train_idx, valid_idx, test_idx = split_indices(len(items), ratios, args.seed)
    out_dir = Path(args.output_dir)
    write_jsonl(out_dir / "embed_train.jsonl", [items[i] for i in train_idx])
    write_jsonl(out_dir / "embed_valid.jsonl", [items[i] for i in valid_idx])
    write_jsonl(out_dir / "embed_test.jsonl", [items[i] for i in test_idx])

    stats = {
        "total": len(items),
        "train": len(train_idx),
        "valid": len(valid_idx),
        "test": len(test_idx),
        "split": args.split,
        "seed": args.seed,
        "output_dir": str(out_dir),
    }
    save_stats(out_dir / "embed_split_stats.json", stats)
    print(f"Embedding pairs dataset built: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
