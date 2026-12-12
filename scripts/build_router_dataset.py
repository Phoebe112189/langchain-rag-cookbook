#!/usr/bin/env python3
"""
Build router training dataset (no model training).
Input can be JSON (list) or JSONL with fields:
  - query (str)
  - expected_primary (graph|vector|fts5|hybrid)
  - expected_entities (list[str])
  - category (str)
  - hard_cases (bool) [optional]

Output: router_train.jsonl / router_valid.jsonl / router_test.jsonl
"""
from __future__ import annotations

import argparse
import re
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


_RE_MACRO = re.compile(r"(宏观|行业|趋势|影响|供应链|共识|分歧|机会|格局)", re.IGNORECASE)
_RE_FACT = re.compile(r"(营收|评级|目标价|财报|Q[1-4]|季度|多少|参数|EPS|PE)", re.IGNORECASE)
_RE_COMPARE = re.compile(r"(对比|比较|差异|vs|versus|相比|跑赢)", re.IGNORECASE)
_RE_VAGUE = re.compile(r"(最近|有什么|大事|怎么看|发生了什么)", re.IGNORECASE)
_RE_DOC = re.compile(r"(PDF|公告|年报|季报|10-K|10-Q|招股书)", re.IGNORECASE)


def _validate_row(row: Dict[str, Any]) -> None:
    required = {"query", "expected_primary", "expected_entities", "category"}
    missing = [k for k in required if k not in row]
    if missing:
        raise ValueError(f"Missing fields: {missing} in {row}")


def _featurize(query: str) -> Dict[str, Any]:
    q = normalize_text(query)
    return {
        "q_len": len(q),
        "has_macro_kw": bool(_RE_MACRO.search(q)),
        "has_fact_kw": bool(_RE_FACT.search(q)),
        "has_compare_kw": bool(_RE_COMPARE.search(q)),
        "has_vague_kw": bool(_RE_VAGUE.search(q)),
        "has_doc_kw": bool(_RE_DOC.search(q)),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build router dataset (no training)")
    parser.add_argument(
        "--input",
        default="tests/router_golden_set.json",
        help="Input JSON/JSONL annotated set",
    )
    parser.add_argument(
        "--output-dir",
        default="artifacts/router_dataset",
        help="Output directory",
    )
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--split", default="0.8,0.1,0.1")
    parser.add_argument("--stats-out", default="")
    args = parser.parse_args()

    input_path = Path(args.input)
    rows = read_json_or_jsonl(input_path)
    cleaned: List[Dict[str, Any]] = []
    for row in rows:
        _validate_row(row)
        query = normalize_text(str(row["query"]))
        cleaned.append(
            {
                "query": query,
                "expected_primary": row["expected_primary"],
                "expected_entities": row.get("expected_entities", []),
                "category": row.get("category", "uncategorized"),
                "hard_cases": bool(row.get("hard_cases", False)),
                "features": _featurize(query),
            }
        )

    ratios = tuple(float(x) for x in args.split.split(","))
    train_idx, valid_idx, test_idx = split_indices(len(cleaned), ratios, args.seed)
    out_dir = Path(args.output_dir)
    train_path = out_dir / "router_train.jsonl"
    valid_path = out_dir / "router_valid.jsonl"
    test_path = out_dir / "router_test.jsonl"
    write_jsonl(train_path, [cleaned[i] for i in train_idx])
    write_jsonl(valid_path, [cleaned[i] for i in valid_idx])
    write_jsonl(test_path, [cleaned[i] for i in test_idx])

    stats = {
        "total": len(cleaned),
        "train": len(train_idx),
        "valid": len(valid_idx),
        "test": len(test_idx),
        "split": args.split,
        "seed": args.seed,
        "output_dir": str(out_dir),
    }
    stats_path = Path(args.stats_out) if args.stats_out else out_dir / "router_split_stats.json"
    save_stats(stats_path, stats)
    print(f"Router dataset built: {out_dir}")
    print(f"Stats: {stats_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
