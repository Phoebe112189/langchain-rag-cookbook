#!/usr/bin/env python3
"""
Build reranker dataset (no training).

Accepted input formats:
1) JSON/JSONL with {"query": str, "passages": [{"text": str, "label": int}]}
2) RAGAS-style dataset with {"question": str, "contexts": [str], "ground_truth": str}
   - Each context treated as positive (label=2).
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


def _from_passages(rows: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    for row in rows:
        query = normalize_text(row["query"])
        passages = row.get("passages", [])
        for p in passages:
            out.append(
                {
                    "query": query,
                    "passage": normalize_text(p.get("text", "")),
                    "label": int(p.get("label", 0)),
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
            out.append({"query": query, "passage": ctx, "label": 2})
        # create lightweight negatives by sampling other contexts in the set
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


_QUERY_TEMPLATES = [
    "{q}",
    "请基于研报回答：{q}",
    "结合研报内容解释：{q}",
    "请引用研报证据说明：{q}",
    "围绕研报结论分析：{q}",
    "根据研报要点，{q}",
    "基于研报事实，{q}",
    "请在研报上下文中回答：{q}",
]


def _augment_query(query: str, salt: str) -> str:
    idx = abs(hash(salt)) % len(_QUERY_TEMPLATES)
    return _QUERY_TEMPLATES[idx].format(q=query)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build rerank dataset (no training)")
    parser.add_argument("--input", required=True, help="Input JSON/JSONL")
    parser.add_argument("--output-dir", default="artifacts/rerank_dataset")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--split", default="0.8,0.1,0.1")
    parser.add_argument("--sample-neg", type=int, default=2, help="Negatives per query (ragas format)")
    parser.add_argument("--sample-soft", type=int, default=1, help="Soft negatives (label=1) per query")
    parser.add_argument("--augment-queries", action="store_true", help="Augment query variants for diversity")
    args = parser.parse_args()

    rows = read_json_or_jsonl(Path(args.input))
    if rows and "passages" in rows[0]:
        items = _from_passages(rows)
    elif rows and "passage" in rows[0] and "query" in rows[0]:
        # annotations_ready style: build positives and inject negatives by shuffling passages
        rng = random.Random(args.seed)
        passages_pool = [
            normalize_text(r.get("passage", "")) for r in rows if r.get("passage")
        ]
        items = []
        for row in rows:
            q_base = normalize_text(row.get("query", ""))
            p = normalize_text(row.get("passage", ""))
            if not q_base or not p:
                continue
            q_pos = _augment_query(q_base, p) if args.augment_queries else q_base
            # positive
            items.append({"query": q_pos, "passage": p, "label": 2})
            # soft negatives (label=1)
            if args.sample_soft > 0:
                candidates = passages_pool[:]
                rng.shuffle(candidates)
                soft_added = 0
                for neg in candidates:
                    if neg and neg != p:
                        q_soft = _augment_query(q_base, neg) if args.augment_queries else q_base
                        items.append({"query": q_soft, "passage": neg, "label": 1})
                        soft_added += 1
                    if soft_added >= args.sample_soft:
                        break
            # hard negatives (label=0)
            if args.sample_neg > 0:
                candidates = passages_pool[:]
                rng.shuffle(candidates)
                neg_added = 0
                for neg in candidates:
                    if neg and neg != p:
                        q_neg = _augment_query(q_base, neg) if args.augment_queries else q_base
                        items.append({"query": q_neg, "passage": neg, "label": 0})
                        neg_added += 1
                    if neg_added >= args.sample_neg:
                        break
    else:
        items = _from_ragas(rows, args.sample_neg, args.seed)

    ratios = tuple(float(x) for x in args.split.split(","))
    train_idx, valid_idx, test_idx = split_indices(len(items), ratios, args.seed)
    out_dir = Path(args.output_dir)
    write_jsonl(out_dir / "rerank_train.jsonl", [items[i] for i in train_idx])
    write_jsonl(out_dir / "rerank_valid.jsonl", [items[i] for i in valid_idx])
    write_jsonl(out_dir / "rerank_test.jsonl", [items[i] for i in test_idx])

    stats = {
        "total": len(items),
        "train": len(train_idx),
        "valid": len(valid_idx),
        "test": len(test_idx),
        "split": args.split,
        "seed": args.seed,
        "output_dir": str(out_dir),
    }
    save_stats(out_dir / "rerank_split_stats.json", stats)
    print(f"Rerank dataset built: {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
