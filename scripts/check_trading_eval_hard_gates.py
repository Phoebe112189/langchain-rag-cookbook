#!/usr/bin/env python3
"""
Hard-gate checks for trading desk eval outputs.

Checks:
1) Compare questions: contexts_n > 0
2) Critical field questions (Bull & Bear / AUM allocation): answer_relevancy > 0.5
3) Broad market questions: faithfulness > 0.6
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List


def load_rows(path: Path) -> List[Dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    rows = data.get("detailed_results") or data.get("results") or []
    return rows if isinstance(rows, list) else []


def contexts_n(row: Dict[str, Any]) -> int:
    if row.get("contexts_n") is not None:
        try:
            return int(row.get("contexts_n"))
        except (TypeError, ValueError):
            pass
    ctx = row.get("contexts") or row.get("retrieved_contexts") or []
    if isinstance(ctx, list):
        return len(ctx)
    return 0


def is_compare_question(q: str) -> bool:
    ql = (q or "").lower()
    markers = ("对比", "比较", "vs", "versus", "compared", "comparing")
    return any(m in ql for m in markers)


def is_critical_field_question(q: str) -> bool:
    ql = (q or "").lower()
    return (
        ("bull & bear" in ql)
        or ("bofa私人客户" in ql)
        or ("aum" in ql and "资产配置" in q)
        or ("private client" in ql and "allocation" in ql)
    )


def is_broad_market_question(q: str) -> bool:
    ql = (q or "").lower()
    return ("最近市场发生了什么大事" in q) or ("交易台情绪" in q) or ("market" in ql and "sentiment" in ql)


def _has_flowshow_dual_window(row: Dict[str, Any]) -> bool:
    q = str(row.get("question") or "")
    ql = q.lower()
    is_flowshow_compare = ("flow show" in ql) and (("1月" in q and "3月" in q) or ("january" in ql and "march" in ql))
    if not is_flowshow_compare:
        return True
    dates = row.get("context_dates") or []
    if not isinstance(dates, list):
        return False
    months = set()
    for d in dates:
        if not isinstance(d, str):
            continue
        parts = d.split("-")
        if len(parts) >= 2 and parts[0].isdigit() and parts[1].isdigit():
            months.add(f"{parts[0]}-{parts[1]}")
    return (any(m.endswith("-01") for m in months) and any(m.endswith("-03") for m in months))


def main() -> None:
    parser = argparse.ArgumentParser(description="Check hard gates for trading desk eval")
    parser.add_argument("--result-json", required=True, help="Path to evaluation_results_*.json")
    args = parser.parse_args()

    p = Path(args.result_json).resolve()
    if not p.exists():
        raise SystemExit(f"Result file not found: {p}")

    rows = load_rows(p)
    failed: List[str] = []

    for row in rows:
        q = str(row.get("question") or "")
        if not q:
            continue
        gt_mode = str(row.get("ground_truth_mode") or "").strip().lower()
        score_usable = gt_mode != "question_echo"

        if is_compare_question(q):
            n = contexts_n(row)
            if n <= 0:
                failed.append(f"[compare_contexts] contexts_n={n} | {q}")
            elif not _has_flowshow_dual_window(row):
                failed.append(f"[compare_dual_window_missing] context_dates={row.get('context_dates')} | {q}")

        if is_critical_field_question(q) and score_usable:
            ar = float(row.get("answer_relevancy") or 0.0)
            if ar <= 0.5:
                failed.append(f"[critical_answer_relevancy] answer_relevancy={ar:.3f} | {q}")

        if is_broad_market_question(q) and score_usable:
            fa = float(row.get("faithfulness") or 0.0)
            if fa <= 0.6:
                failed.append(f"[broad_market_faithfulness] faithfulness={fa:.3f} | {q}")

    print("=== Trading Eval Hard Gates ===")
    print(f"file={p}")
    print(f"rows={len(rows)}")
    print(f"failed={len(failed)}")
    for item in failed[:30]:
        print("-", item)

    if failed:
        raise SystemExit("❌ Hard gates failed")
    print("✅ Hard gates passed")


if __name__ == "__main__":
    main()
