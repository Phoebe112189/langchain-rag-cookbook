#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, Optional

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _load_json(path: Path) -> Dict[str, Any]:
    if not path.exists():
        raise FileNotFoundError(f"missing JSON file: {path}")
    obj = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(obj, dict):
        raise ValueError(f"expected JSON object: {path}")
    return obj


def _deadletter_count(path: Path) -> int:
    if not path.exists():
        return 0
    if path.stat().st_size == 0:
        return 0
    with open(path, encoding="utf-8") as f:
        return sum(1 for line in f if line.strip())


def _fetch_graph_counts(run_id: str) -> Dict[str, int]:
    try:
        from neo4j import GraphDatabase
    except Exception as exc:
        raise RuntimeError(f"neo4j driver unavailable: {exc}")

    uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    pwd = os.getenv("NEO4J_PASSWORD", "")
    db = os.getenv("NEO4J_DATABASE") or None
    auth = (user, pwd) if pwd else None
    driver = GraphDatabase.driver(uri, auth=auth)

    query_map = {
        "Report": "MATCH (n:Report {batch_run_id: $rid}) RETURN count(n) AS c",
        "Fact": "MATCH (n:Fact {batch_run_id: $rid}) RETURN count(n) AS c",
        "Observation": "MATCH (n:Observation {batch_run_id: $rid}) RETURN count(n) AS c",
        "Evidence": "MATCH (n:Evidence {batch_run_id: $rid}) RETURN count(n) AS c",
        "HAS_FACT": "MATCH ()-[r:HAS_FACT {batch_run_id: $rid}]->() RETURN count(r) AS c",
        "HAS_OBSERVATION": "MATCH ()-[r:HAS_OBSERVATION {batch_run_id: $rid}]->() RETURN count(r) AS c",
        "HAS_EVIDENCE": "MATCH ()-[r:HAS_EVIDENCE {batch_run_id: $rid}]->() RETURN count(r) AS c",
    }

    try:
        with driver.session(database=db) as session:
            out: Dict[str, int] = {}
            for key, query in query_map.items():
                out[key] = int(session.run(query, rid=run_id).single()["c"])
            return out
    finally:
        driver.close()


def validate_quality(
    *,
    run_id: str,
    queue_summary: Dict[str, Any],
    apply_audit: Dict[str, Any],
    deadletter_lines: int,
    graph_counts: Dict[str, int],
    max_low_conf_ratio: float,
) -> Dict[str, Any]:
    facts_total = int(queue_summary.get("facts", 0))
    low_conf = int(queue_summary.get("low_confidence_facts", 0))
    low_conf_ratio = (low_conf / facts_total) if facts_total > 0 else 0.0

    checks = {
        "records_failed_is_zero": int(apply_audit.get("records_failed", -1)) == 0,
        "fact_non_zero": int(graph_counts.get("Fact", 0)) > 0,
        "observation_non_zero": int(graph_counts.get("Observation", 0)) > 0,
        "evidence_non_zero": int(graph_counts.get("Evidence", 0)) > 0,
        "low_conf_ratio_within_threshold": low_conf_ratio <= max_low_conf_ratio,
        "deadletter_empty": deadletter_lines == 0,
    }
    passed = all(checks.values())
    return {
        "run_id": run_id,
        "checks": checks,
        "passed": passed,
        "metrics": {
            "records_total": int(apply_audit.get("records_total", 0)),
            "records_applied": int(apply_audit.get("records_applied", 0)),
            "records_failed": int(apply_audit.get("records_failed", 0)),
            "facts_total": facts_total,
            "low_confidence_facts": low_conf,
            "low_confidence_ratio": round(low_conf_ratio, 6),
            "max_low_confidence_ratio": float(max_low_conf_ratio),
            "deadletter_lines": int(deadletter_lines),
            **graph_counts,
        },
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate facts_v2 graph pipeline quality gates")
    parser.add_argument("--run-id", required=True, help="batch run id")
    parser.add_argument("--queue-summary", type=Path, required=True, help="JSON summary from build_facts_v2_graph_queue.py")
    parser.add_argument("--apply-audit", type=Path, required=True, help="JSON audit from apply_graph_writes.py")
    parser.add_argument("--deadletter", type=Path, required=True, help="Deadletter JSONL path from apply_graph_writes.py")
    parser.add_argument("--max-low-confidence-ratio", type=float, default=0.2, help="Upper bound for low_confidence_facts / facts")
    parser.add_argument("--output", type=Path, default=None, help="Optional validation report JSON output path")
    return parser.parse_args()


def main() -> None:
    load_dotenv()
    args = parse_args()
    queue_summary = _load_json(args.queue_summary)
    apply_audit = _load_json(args.apply_audit)
    deadletter_lines = _deadletter_count(args.deadletter)
    graph_counts = _fetch_graph_counts(args.run_id)
    report = validate_quality(
        run_id=args.run_id,
        queue_summary=queue_summary,
        apply_audit=apply_audit,
        deadletter_lines=deadletter_lines,
        graph_counts=graph_counts,
        max_low_conf_ratio=args.max_low_confidence_ratio,
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    if not report["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

