#!/usr/bin/env python3
"""
NVDA 特化 golden set 检索评测（目标 Neo4j DB: nvda）：
1) HybridRetrieverV3 检索效果
2) Graph 2-hop 覆盖/命中/溯源能力
3) 生成 JSON + Markdown 评估报告
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from statistics import mean
from typing import Any, Dict, List, Tuple

from dotenv import load_dotenv
from neo4j import GraphDatabase

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from config.master_entities2 import get_eid_by_text
from rag.hybrid_retriever_v3 import HybridRetrieverV3


GRAPH_REL_TYPES = []


class BoundDBDriver:
    """Force all neo4j sessions to a specific database."""

    def __init__(self, base_driver: Any, database: str):
        self._base_driver = base_driver
        self._database = database

    def session(self, **kwargs):
        kwargs.pop("database", None)
        return self._base_driver.session(database=self._database, **kwargs)

    def close(self):
        return self._base_driver.close()


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Evaluate NVDA 2-hop retrieval performance")
    p.add_argument("--neo4j-uri", default="neo4j://127.0.0.1:7687")
    p.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    p.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    p.add_argument("--neo4j-database", default="nvda")
    p.add_argument(
        "--neo4j-no-auth",
        action="store_true",
        help="Connect without authentication (for local dev instances with auth disabled)",
    )
    p.add_argument("--golden-set", default="tests/nvda_2hop_golden_set.json")
    p.add_argument("--report-json", default="artifacts/nvda_2hop_eval_report.json")
    p.add_argument("--report-md", default="artifacts/nvda_2hop_eval_report.md")
    p.add_argument("--top-k", type=int, default=6)
    return p.parse_args()


def map_query_seeds(query: str) -> List[str]:
    seeds = {"NVDA"}
    candidates = ["英伟达", "NVDA", "Nvidia", "台积电", "TSMC", "微软", "亚马逊", "谷歌", "AMD", "三星", "美光", "SK Hynix"]
    for c in candidates:
        if c.lower() in query.lower():
            eid = get_eid_by_text(c)
            if eid:
                seeds.add(eid)
    return sorted(seeds)


def run_2hop_query(
    driver: Any,
    seed_eids: List[str],
    rel_types: List[str],
    rel_prefixes: List[str],
    rel_suffixes: List[str],
) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    with driver.session() as session:
        for eid in seed_eids:
            result = session.run(
                """
                MATCH (s:Entity {eid: $eid})-[r1]-(m:Entity)-[r2]-(t:Entity)
                WHERE t.eid <> $eid
                  AND (
                    type(r1) IN $rel_types
                    OR any(p IN $rel_prefixes WHERE type(r1) STARTS WITH p)
                    OR any(s IN $rel_suffixes WHERE type(r1) ENDS WITH s)
                  )
                  AND (
                    type(r2) IN $rel_types
                    OR any(p IN $rel_prefixes WHERE type(r2) STARTS WITH p)
                    OR any(s IN $rel_suffixes WHERE type(r2) ENDS WITH s)
                  )
                RETURN DISTINCT
                  $eid AS seed_eid,
                  m.eid AS mid_eid,
                  t.eid AS target_eid,
                  type(r1) AS rel1,
                  type(r2) AS rel2,
                  coalesce(r1.evidence, '') AS evidence1,
                  coalesce(r2.evidence, '') AS evidence2,
                  coalesce(r1.source_file, '') AS source1,
                  coalesce(r2.source_file, '') AS source2
                LIMIT 80
                """,
                eid=eid,
                rel_types=rel_types,
                rel_prefixes=rel_prefixes,
                rel_suffixes=rel_suffixes,
            )
            rows.extend([dict(r) for r in result])
    return rows


def evaluate_case(
    retriever: HybridRetrieverV3,
    neo4j_driver: Any,
    case: Dict[str, Any],
    top_k: int,
    rel_types: List[str],
    rel_prefixes: List[str],
    rel_suffixes: List[str],
) -> Dict[str, Any]:
    query = case["query"]
    expected_rel_types = set(case.get("expected_rel_types", []))
    expected_targets = set(case.get("expected_targets", []))

    docs = retriever.retrieve(
        query=query,
        k=top_k,
        enable_fts5=True,
        enable_graph_hop=True,
        enable_rerank=False,
        enable_temporal_decay=False,
    )
    graph_docs = [d for d in docs if d.metadata.get("retrieval_source") == "graph_hop"]
    graph_source_ok = sum(1 for d in graph_docs if str(d.metadata.get("graph_evidence", "")).strip())

    seed_eids = map_query_seeds(query)
    hop2_rows = run_2hop_query(neo4j_driver, seed_eids, rel_types, rel_prefixes, rel_suffixes)
    hop2_rel_hit = any(
        (r.get("rel1") in expected_rel_types or r.get("rel2") in expected_rel_types)
        for r in hop2_rows
    ) if expected_rel_types else len(hop2_rows) > 0
    hop2_target_hit = any(r.get("target_eid") in expected_targets for r in hop2_rows) if expected_targets else len(hop2_rows) > 0
    hop2_source_cov = (
        sum(1 for r in hop2_rows if str(r.get("source1", "")).strip() and str(r.get("source2", "")).strip()) / len(hop2_rows)
        if hop2_rows else 0.0
    )

    return {
        "id": case["id"],
        "query": query,
        "seed_eids": seed_eids,
        "hybrid_topk": len(docs),
        "hybrid_graph_hits": len(graph_docs),
        "hybrid_graph_evidence_non_empty": graph_source_ok,
        "hop2_paths": len(hop2_rows),
        "hop2_rel_type_hit": bool(hop2_rel_hit),
        "hop2_target_hit": bool(hop2_target_hit),
        "hop2_source_coverage": round(hop2_source_cov, 4),
        "hop2_sample": hop2_rows[:8],
    }


def build_summary(case_results: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not case_results:
        return {}
    return {
        "case_count": len(case_results),
        "avg_hybrid_graph_hits": round(mean(r["hybrid_graph_hits"] for r in case_results), 4),
        "avg_hop2_paths": round(mean(r["hop2_paths"] for r in case_results), 4),
        "hop2_rel_hit_rate": round(sum(1 for r in case_results if r["hop2_rel_type_hit"]) / len(case_results), 4),
        "hop2_target_hit_rate": round(sum(1 for r in case_results if r["hop2_target_hit"]) / len(case_results), 4),
        "avg_hop2_source_coverage": round(mean(r["hop2_source_coverage"] for r in case_results), 4),
    }


def render_md(report: Dict[str, Any]) -> str:
    lines = [
        "# NVDA 2-hop 检索专项评估报告",
        "",
        f"- 生成时间: {report['generated_at']}",
        f"- Neo4j: `{report['neo4j_uri']}` / DB `{report['neo4j_database']}`",
        "",
        "## 汇总",
        f"- 用例数: {report['summary']['case_count']}",
        f"- 平均 Hybrid Graph 命中: {report['summary']['avg_hybrid_graph_hits']}",
        f"- 平均 2-hop 路径数: {report['summary']['avg_hop2_paths']}",
        f"- 2-hop 关系类型命中率: {report['summary']['hop2_rel_hit_rate']}",
        f"- 2-hop 目标命中率: {report['summary']['hop2_target_hit_rate']}",
        f"- 2-hop source_file 覆盖率: {report['summary']['avg_hop2_source_coverage']}",
        "",
        "## 明细",
    ]
    for r in report["cases"]:
        lines += [
            f"### {r['id']}",
            f"- Query: {r['query']}",
            f"- Seeds: {', '.join(r['seed_eids'])}",
            f"- Hybrid graph hits: {r['hybrid_graph_hits']} / topk={r['hybrid_topk']}",
            f"- 2-hop paths: {r['hop2_paths']}",
            f"- 2-hop rel hit: {r['hop2_rel_type_hit']}",
            f"- 2-hop target hit: {r['hop2_target_hit']}",
            f"- 2-hop source coverage: {r['hop2_source_coverage']}",
            "",
        ]
    return "\n".join(lines)


def main() -> int:
    load_dotenv()
    args = parse_args()
    golden_set = json.loads(Path(args.golden_set).read_text(encoding="utf-8"))

    auth = None if args.neo4j_no_auth else (args.neo4j_user, args.neo4j_password)
    if auth is not None and not args.neo4j_password:
        raise SystemExit("NEO4J_PASSWORD is empty (or pass --neo4j-no-auth)")

    base_driver = GraphDatabase.driver(args.neo4j_uri, auth=auth)
    with base_driver.session(database=args.neo4j_database) as s:
        s.run("RETURN 1")
    bound_driver = BoundDBDriver(base_driver, args.neo4j_database)

    retriever = HybridRetrieverV3(
        neo4j_driver=bound_driver,
        graph_hop_k=8,
        vector_k=8,
        fts5_k=8,
    )
    rel_types = list(retriever.graph_hop_relation_types)
    rel_prefixes = list(getattr(retriever, "graph_hop_prefix_allowlist", []))
    rel_suffixes = list(getattr(retriever, "graph_hop_suffix_allowlist", []))

    case_results = [
        evaluate_case(retriever, bound_driver, case, args.top_k, rel_types, rel_prefixes, rel_suffixes)
        for case in golden_set
    ]
    summary = build_summary(case_results)

    report = {
        "generated_at": datetime.now().isoformat(),
        "neo4j_uri": args.neo4j_uri,
        "neo4j_database": args.neo4j_database,
        "golden_set_path": args.golden_set,
        "summary": summary,
        "cases": case_results,
    }

    report_json = Path(args.report_json)
    report_md = Path(args.report_md)
    report_json.parent.mkdir(parents=True, exist_ok=True)
    report_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    report_md.write_text(render_md(report), encoding="utf-8")

    bound_driver.close()
    print(f"JSON report: {report_json}")
    print(f"MD report: {report_md}")
    print(f"Summary: {summary}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
