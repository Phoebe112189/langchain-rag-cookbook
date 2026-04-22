#!/usr/bin/env python3
"""
Run golden-set baseline evaluation for QueryRouter and emit a baseline report.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.evaluate_query_router import (
    IdentityIntentEngine,
    build_entity_lookup_probe,
    evaluate,
    heuristic_classifier,
    mock_graph_node_count_probe,
)
from rag.query_router import QueryRouter


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Run QueryRouter baseline eval")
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
        default="test_outputs/router_eval_baseline.json",
        help="Output baseline report path",
    )
    parser.add_argument(
        "--trace",
        action="store_true",
        help="Enable router trace during evaluation",
    )
    parser.add_argument(
        "--trace-path",
        default="artifacts/router_trace.jsonl",
        help="Router trace output path",
    )
    args = parser.parse_args()

    golden_path = Path(args.golden_set)
    entities_path = Path(args.master_entities)
    output_path = Path(args.output)

    if args.trace:
        os.environ["ROUTER_TRACE_ENABLED"] = "true"
        os.environ["ROUTER_TRACE_PATH"] = str(Path(args.trace_path))

    golden_set = json.loads(golden_path.read_text(encoding="utf-8"))
    master_entities = json.loads(entities_path.read_text(encoding="utf-8"))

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
    baseline: Dict[str, Any] = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "golden_set": str(golden_path),
        "golden_set_hash": _sha256(golden_path),
        "master_entities": str(entities_path),
        "master_entities_hash": _sha256(entities_path),
        "router_mode": "active",
        "trace_enabled": bool(args.trace),
        "trace_path": str(Path(args.trace_path)) if args.trace else None,
        "metrics": report,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(baseline, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Baseline saved: {output_path}")
    print(f"Primary Accuracy: {report['primary_accuracy']}%")
    print(f"Entity Recall: {report['entity_recall']}%")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
