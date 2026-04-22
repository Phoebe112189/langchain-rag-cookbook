#!/usr/bin/env python3
"""
Update graph relation candidates using Neo4j Top-N relation types for a given entity.
Keeps a base allowlist and adds only strong-inference relation types (allowlist).
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path
from typing import List

from neo4j import GraphDatabase

BASE_ALLOWLIST = [
    "COST_BENEFIT",
    "COMPETES_WITH",
    "SUPPLIES",
    "MANUFACTURES",
    "USES_TECHNOLOGY",
    "FORECAST_METRIC",
    "RATING_ACTION",
    "STOCK_RATING",
    "TARGET_PRICE_FORECAST",
    "DEMAND_DRIVER",
    "REVENUE_DRIVER",
    "SUPPLY_CHAIN",
]

FORCED_CANDIDATES = [
    "SUPPLY_CHAIN_DEPENDENCY",
    "SUPPLY_CHAIN_RELATION",
    "SUPPLY_CHAIN_CUSTOMER",
    "PRODUCT_DEVELOPMENT",
    "MARKET_SIZE_FORECAST",
    "METRIC_FORECAST",
    "PRICING_TREND",
]

STRONG_INFERENCE_ALLOWLIST = [
    "PRODUCT_REVENUE_DRIVER",
    "CUSTOMER_DEMAND",
    "TECHNOLOGY_PARTNERSHIP",
    "COMPETITIVE_LANDSCAPE",
    "PRODUCT_LAUNCH",
    "MARKET_LEADERSHIP",
    "STOCK_SENTIMENT",
    "FINANCIAL_FORECAST",
    "SHIPMENT_FORECAST",
    "SUPPLY_CHAIN_DEPENDENCY",
    "SUPPLY_CHAIN_RELATION",
    "SUPPLY_CHAIN_CUSTOMER",
    "PRODUCT_DEVELOPMENT",
    "MARKET_SIZE_FORECAST",
    "METRIC_FORECAST",
    "PRICING_TREND",
]

PREFIX_ALLOWLIST = [
    "SUPPLY_CHAIN_",
]

SUFFIX_ALLOWLIST = [
    "_FORECAST",
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Update graph relation candidates from Neo4j Top-N")
    p.add_argument("--neo4j-uri", default="neo4j://127.0.0.1:7687")
    p.add_argument("--neo4j-user", default="neo4j")
    p.add_argument("--neo4j-password", required=True)
    p.add_argument("--neo4j-database", default="nvda")
    p.add_argument("--entity-eid", default="NVDA")
    p.add_argument("--top-n", type=int, default=20)
    p.add_argument("--out", default="config/graph_relation_candidates.json")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    driver = GraphDatabase.driver(args.neo4j_uri, auth=(args.neo4j_user, args.neo4j_password))
    with driver.session(database=args.neo4j_database) as s:
        rows = s.run(
            """
            MATCH (:Entity {eid:$eid})-[r]-(:Entity)
            RETURN type(r) AS rel_type, count(r) AS cnt
            ORDER BY cnt DESC
            LIMIT $top_n
            """,
            eid=args.entity_eid,
            top_n=args.top_n,
        ).data()
    driver.close()

    top_rel_types = [r["rel_type"] for r in rows]
    allow_set = set(STRONG_INFERENCE_ALLOWLIST)
    dynamic = [t for t in top_rel_types if t in allow_set]

    stable = list(dict.fromkeys(BASE_ALLOWLIST + FORCED_CANDIDATES + dynamic))

    payload = {
        "generated_at": datetime.now().isoformat(),
        "entity_eid": args.entity_eid,
        "top_n": args.top_n,
        "top_rel_types": rows,
        "base_candidates": BASE_ALLOWLIST,
        "forced_candidates": FORCED_CANDIDATES,
        "dynamic_candidates": dynamic,
        "stable_candidates": stable,
        "strong_inference_allowlist": STRONG_INFERENCE_ALLOWLIST,
        "prefix_allowlist": PREFIX_ALLOWLIST,
        "suffix_allowlist": SUFFIX_ALLOWLIST,
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    print(f"written: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
