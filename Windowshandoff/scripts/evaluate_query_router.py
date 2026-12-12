#!/usr/bin/env python3
"""
Evaluate Query Router with golden set.

默认离线评估，不依赖外部 LLM。
支持 category 分桶统计（category 缺失时不报错，降级到全局统计）。

注意：heuristic_classifier 仅用于离线评估，不完全对齐 QueryRouter 内的
_global_force_regex。这是故意的——force regex 在 QueryRouter.classify_query
中先于 classifier 执行，因此 classifier 只在 force regex 未命中时被调用。
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from rag.query_router import QueryRouter
from rag.router_probes import build_entity_lookup_probe


class IdentityIntentEngine:
    def process_query(self, user_input, chat_history=None, enable_memory=True, enable_rerank=True):
        return {
            "use_cache": False,
            "clean_query": user_input,
            "rewritten_queries": [user_input],
            "strategy": "identity",
        }


def heuristic_classifier(query: str) -> Dict[str, Any]:
    q = query.lower()
    global_keywords = [
        "影响",
        "趋势",
        "格局",
        "机会",
        "供应链",
        "风险",
        "宏观",
        "比较",
        "对比",
    ]
    local_keywords = ["营收", "评级", "目标价", "财报", "q1", "q2", "q3", "q4", "季度", "多少"]
    if any(k in q for k in global_keywords):
        return {"query_type": "global", "reasoning": "global keyword", "confidence": 0.8}
    if any(k in q for k in local_keywords):
        return {"query_type": "local", "reasoning": "fact keyword", "confidence": 0.8}
    return {"query_type": "local", "reasoning": "default local", "confidence": 0.6}


def mock_graph_node_count_probe(tickers: List[str], window_days: int = 30) -> Dict[str, Any]:
    dense = {"AAPL", "MSFT", "NVDA", "AMZN", "META", "GOOGL", "AMD"}
    per_ticker = {}
    for ticker in tickers:
        per_ticker[ticker] = 30 if ticker in dense else 1
    return {
        "total_count": sum(per_ticker.values()),
        "per_ticker": per_ticker,
        "window_days": window_days,
        "time_filtered": False,
    }


def evaluate(router: QueryRouter, golden_set: List[Dict[str, Any]]) -> Dict[str, Any]:
    total = len(golden_set)
    primary_correct = 0
    expected_entity_total = 0
    expected_entity_hit = 0
    details = []

    # 分桶统计
    bucket_total: Dict[str, int] = defaultdict(int)
    bucket_correct: Dict[str, int] = defaultdict(int)

    for case in golden_set:
        query = case["query"]
        expected_primary = case["expected_primary"]
        expected_entities = [e.upper() for e in case.get("expected_entities", [])]
        category = case.get("category", "uncategorized")

        decision = router.decide(query)
        predicted_entities = [
            str(x.get("ticker", "")).upper()
            for x in decision.probe_signals.get("entities", [])
            if isinstance(x, dict)
        ]
        predicted_set = set(predicted_entities)

        is_correct = decision.primary_path == expected_primary
        if is_correct:
            primary_correct += 1

        bucket_total[category] += 1
        if is_correct:
            bucket_correct[category] += 1

        for expected in expected_entities:
            expected_entity_total += 1
            if expected in predicted_set:
                expected_entity_hit += 1

        details.append(
            {
                "query": query,
                "expected_primary": expected_primary,
                "actual_primary": decision.primary_path,
                "confidence": decision.confidence,
                "expected_entities": expected_entities,
                "predicted_entities": sorted(predicted_set),
                "category": category,
                "cascade_layer_hit": decision.cascade_layer_hit,
            }
        )

    primary_accuracy = (primary_correct / total) * 100 if total else 0.0
    entity_recall = (expected_entity_hit / expected_entity_total) * 100 if expected_entity_total else 100.0

    # 分桶准确率
    per_category: Dict[str, Dict[str, Any]] = {}
    for cat in sorted(bucket_total.keys()):
        cat_total = bucket_total[cat]
        cat_correct = bucket_correct[cat]
        cat_accuracy = (cat_correct / cat_total) * 100 if cat_total else 0.0
        per_category[cat] = {
            "total": cat_total,
            "correct": cat_correct,
            "accuracy": round(cat_accuracy, 2),
        }

    return {
        "total": total,
        "primary_correct": primary_correct,
        "primary_accuracy": round(primary_accuracy, 2),
        "expected_entity_total": expected_entity_total,
        "expected_entity_hit": expected_entity_hit,
        "entity_recall": round(entity_recall, 2),
        "pass_primary": primary_accuracy >= 90.0,
        "pass_entity_recall": entity_recall >= 85.0,
        "per_category": per_category,
        "details": details,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate Query Router with golden set")
    parser.add_argument(
        "--golden-set",
        default="tests/router_golden_set.json",
        help="Path to golden set JSON",
    )
    parser.add_argument(
        "--master-entities",
        default="config/master_entities.json",
        help="Path to master entities JSON",
    )
    parser.add_argument(
        "--output",
        default="test_outputs/query_router_eval_report.json",
        help="Output report path",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Only validate dataset schema and print stats (no router eval).",
    )
    args = parser.parse_args()

    golden_path = Path(args.golden_set)
    entities_path = Path(args.master_entities)
    output_path = Path(args.output)

    golden_set = json.loads(golden_path.read_text(encoding="utf-8"))
    # Schema check for extended fields
    required = {"query", "expected_primary", "expected_entities", "category"}
    for row in golden_set:
        missing = [k for k in required if k not in row]
        if missing:
            raise ValueError(f"Missing fields {missing} in row: {row}")
    master_entities = json.loads(entities_path.read_text(encoding="utf-8"))

    if args.dry_run:
        print(f"Dataset size: {len(golden_set)}")
        cats = {}
        for row in golden_set:
            cats[row.get("category", "uncategorized")] = cats.get(row.get("category", "uncategorized"), 0) + 1
        print("Category counts:")
        for k in sorted(cats.keys()):
            print(f"  {k}: {cats[k]}")
        return 0

    entity_probe = build_entity_lookup_probe(master_entities)
    router = QueryRouter(
        intent_engine=IdentityIntentEngine(),
        classifier=heuristic_classifier,
        entity_lookup_probe=entity_probe,
        graph_node_count_probe=mock_graph_node_count_probe,
        enable_probes=True,
        probe_timeout_ms=50,
        max_probe_budget_ms=120,
        mode="active",
    )

    report = evaluate(router, golden_set)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Primary Accuracy: {report['primary_accuracy']}% ({report['primary_correct']}/{report['total']})")
    print(
        f"Entity Recall: {report['entity_recall']}% "
        f"({report['expected_entity_hit']}/{report['expected_entity_total']})"
    )
    print(f"Pass Primary >= 90%: {report['pass_primary']}")
    print(f"Pass Entity Recall >= 85%: {report['pass_entity_recall']}")

    # 分桶输出
    per_cat = report.get("per_category", {})
    if per_cat:
        print("\nPer-category accuracy:")
        for cat, stats in sorted(per_cat.items()):
            print(f"  {cat:20s}  {stats['accuracy']:6.1f}%  ({stats['correct']}/{stats['total']})")

    print(f"\nReport saved: {output_path}")

    return 0 if (report["pass_primary"] and report["pass_entity_recall"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
