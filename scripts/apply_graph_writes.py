#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.graph_write_proxy import apply_queue

load_dotenv()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Apply graph write queue to local Neo4j")
    parser.add_argument("--queue", required=True, help="Path to graph_write_queue.jsonl")
    parser.add_argument("--neo4j-uri", default=os.getenv("NEO4J_URI", "bolt://localhost:7687"))
    parser.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    parser.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    parser.add_argument("--neo4j-database", default=os.getenv("NEO4J_DATABASE") or None)
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--stop-on-error", action="store_true")
    parser.add_argument(
        "--audit-output",
        default="test_outputs/graph_queue/apply_graph_writes_audit.json",
        help="JSON summary output path",
    )
    parser.add_argument(
        "--deadletter-output",
        default="test_outputs/graph_queue/apply_graph_writes_deadletter.jsonl",
        help="JSONL deadletter output path",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    summary = apply_queue(
        queue_path=Path(args.queue),
        neo4j_uri=args.neo4j_uri,
        neo4j_user=args.neo4j_user,
        neo4j_password=args.neo4j_password,
        neo4j_database=args.neo4j_database,
        limit=args.limit,
        dry_run=args.dry_run,
        stop_on_error=args.stop_on_error,
        audit_output=Path(args.audit_output) if args.audit_output else None,
        deadletter_output=Path(args.deadletter_output) if args.deadletter_output else None,
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
