#!/usr/bin/env python3
"""
验证 NVDA 新实例构建结果（硬性校验 + 报告输出）。
"""

from __future__ import annotations

import argparse
import json
import logging
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

from dotenv import load_dotenv
from neo4j import GraphDatabase

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Verify NVDA graph instance")
    parser.add_argument("--neo4j-uri", default="bolt://127.0.0.1:7688")
    parser.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    parser.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    parser.add_argument("--neo4j-database", default="neo4j")
    parser.add_argument("--expected-groups", type=int, default=100)

    parser.add_argument("--ref-uri", default="bolt://127.0.0.1:7687")
    parser.add_argument("--ref-user", default=os.getenv("NEO4J_USER", "neo4j"))
    parser.add_argument("--ref-password", default=os.getenv("NEO4J_PASSWORD", ""))
    parser.add_argument("--ref-database", default="neo4j")
    parser.add_argument("--snapshot-in", default="artifacts/neo4j_7687_snapshot.json")

    parser.add_argument("--report-out", default="artifacts/nvda_instance_verify_report.json")
    parser.add_argument("--checklist-out", default="artifacts/nvda_instance_checklist.md")
    return parser.parse_args()


def connect(uri: str, user: str, password: str, database: str):
    driver = GraphDatabase.driver(uri, auth=(user, password))
    with driver.session(database=database) as session:
        session.run("RETURN 1")
    return driver


def query_rows(driver, database: str, query: str, params: Optional[Dict] = None) -> List[Dict]:
    with driver.session(database=database) as session:
        result = session.run(query, **(params or {}))
        return [dict(r) for r in result]


def query_scalar(driver, database: str, query: str, key: str, params: Optional[Dict] = None) -> int:
    rows = query_rows(driver, database, query, params)
    if not rows:
        return 0
    return int(rows[0].get(key, 0))


def write_json(path: Path, payload: Dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def write_checklist(path: Path, report: Dict) -> None:
    checks = report["checks"]
    lines = [
        "# NVDA Instance 验收清单",
        "",
        f"- 时间: {report['verified_at']}",
        f"- 目标实例: `{report['neo4j_uri']}` / DB `{report['neo4j_database']}`",
        "",
        "## 结果",
        f"- 实例隔离前后快照: {'✅' if checks['instance_isolation_snapshot']['pass'] else '❌'}",
        f"- 100组达成: {'✅' if checks['group_count']['pass'] else '❌'}",
        f"- Schema (Entity关系) evidence/confidence: {'✅' if checks['schema_evidence_confidence']['pass'] else '❌'}",
        f"- Schema (Entity关系) source_file: {'✅' if checks['schema_source_file']['pass'] else '❌'}",
        f"- HyperEdge 挂接: {'✅' if checks['hyperedge_link']['pass'] else '❌'}",
        f"- Evidence 溯源: {'✅' if checks['evidence_traceability']['pass'] else '❌'}",
        "",
        "## 指标",
        f"- NVDA group: {checks['group_count']['actual']} / {checks['group_count']['expected']}",
        f"- Entity->Entity 关系总数: {checks['schema_evidence_confidence']['entity_rel_total']}",
        f"- 缺 evidence/confidence: {checks['schema_evidence_confidence']['missing_count']}",
        f"- 缺 source_file: {checks['schema_source_file']['missing_count']}",
        f"- NVDA HAS_HYPEREDGE: {checks['hyperedge_link']['linked_count']}",
        f"- NVDA HyperEdge 下缺 source_file 的 Evidence: {checks['evidence_traceability']['missing_count']}",
        "",
    ]
    if report.get("failed_samples"):
        lines += [
            "## 失败样例",
            "```json",
            json.dumps(report["failed_samples"], ensure_ascii=False, indent=2),
            "```",
        ]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def load_snapshot(snapshot_path: Path) -> Dict:
    if not snapshot_path.exists():
        return {"exists": False, "pass": False, "reason": "snapshot_not_found"}
    try:
        snap = json.loads(snapshot_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {"exists": True, "pass": False, "reason": f"snapshot_invalid:{exc}"}

    before = (snap or {}).get("before") or {}
    after = (snap or {}).get("after") or {}
    unchanged = bool((snap or {}).get("unchanged"))
    return {
        "exists": True,
        "pass": unchanged and bool(before) and bool(after),
        "snapshot": snap,
        "reason": None if unchanged else "snapshot_changed_or_incomplete",
    }


def main() -> int:
    load_dotenv()
    args = parse_args()
    if not args.neo4j_password:
        logging.error("NEO4J 密码为空")
        return 1

    driver = connect(args.neo4j_uri, args.neo4j_user, args.neo4j_password, args.neo4j_database)

    entity_rel_total = query_scalar(driver, args.neo4j_database, "MATCH (:Entity)-[r]->(:Entity) RETURN count(r) AS c", "c")
    group_count = query_scalar(driver, args.neo4j_database, "MATCH (e:Entity {nvda_group:true}) RETURN count(e) AS c", "c")
    missing_ev_conf_rows = query_rows(
        driver,
        args.neo4j_database,
        """
        MATCH (:Entity)-[r]->(:Entity)
        WHERE NOT ('evidence' IN keys(r) AND 'confidence' IN keys(r))
        RETURN type(r) AS rel_type, count(r) AS cnt
        ORDER BY cnt DESC LIMIT 20
        """,
    )
    missing_source_rows = query_rows(
        driver,
        args.neo4j_database,
        """
        MATCH (:Entity)-[r]->(:Entity)
        WHERE NOT 'source_file' IN keys(r)
        RETURN type(r) AS rel_type, count(r) AS cnt
        ORDER BY cnt DESC LIMIT 20
        """,
    )
    missing_ev_conf_count = sum(int(r["cnt"]) for r in missing_ev_conf_rows)
    missing_source_count = sum(int(r["cnt"]) for r in missing_source_rows)

    linked_hyperedges = query_scalar(
        driver, args.neo4j_database,
        "MATCH (:Entity {eid:'NVDA'})-[:HAS_HYPEREDGE]->(he:HyperEdge) RETURN count(he) AS c", "c"
    )
    missing_ev_source_count = query_scalar(
        driver,
        args.neo4j_database,
        """
        MATCH (:Entity {eid:'NVDA'})-[:HAS_HYPEREDGE]->(:HyperEdge)-[:HAS_EVIDENCE]->(ev:Evidence)
        WHERE ev.source_file IS NULL OR trim(ev.source_file) = ''
        RETURN count(ev) AS c
        """,
        "c",
    )

    snapshot_check = load_snapshot(Path(args.snapshot_in))

    checks = {
        "instance_isolation_snapshot": snapshot_check,
        "group_count": {
            "pass": group_count >= args.expected_groups,
            "expected": args.expected_groups,
            "actual": group_count,
        },
        "schema_evidence_confidence": {
            "pass": missing_ev_conf_count == 0,
            "scope": "(:Entity)-[r]->(:Entity)",
            "entity_rel_total": entity_rel_total,
            "missing_count": missing_ev_conf_count,
        },
        "schema_source_file": {
            "pass": missing_source_count == 0,
            "scope": "(:Entity)-[r]->(:Entity)",
            "entity_rel_total": entity_rel_total,
            "missing_count": missing_source_count,
        },
        "hyperedge_link": {"pass": linked_hyperedges > 0, "linked_count": linked_hyperedges},
        "evidence_traceability": {"pass": missing_ev_source_count == 0, "missing_count": missing_ev_source_count},
    }

    report = {
        "verified_at": datetime.now().isoformat(),
        "neo4j_uri": args.neo4j_uri,
        "neo4j_database": args.neo4j_database,
        "checks": checks,
        "failed_samples": {
            "missing_evidence_confidence": missing_ev_conf_rows,
            "missing_source_file": missing_source_rows,
        },
        "all_passed": all(v.get("pass") for v in checks.values()),
    }

    write_json(Path(args.report_out), report)
    write_checklist(Path(args.checklist_out), report)
    driver.close()

    if report["all_passed"]:
        logging.info("验收通过")
        return 0
    logging.error("验收失败，请查看报告: %s", args.report_out)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
