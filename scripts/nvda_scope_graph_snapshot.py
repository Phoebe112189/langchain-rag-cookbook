#!/usr/bin/env python3
"""
NVDA scope graph snapshot for Neo4j.
- Collects 1-hop/2-hop stats and relation type distributions
- Writes JSON + MD reports under artifacts/
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from dotenv import load_dotenv
from neo4j import GraphDatabase

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from config.master_entities2 import get_eid_by_text


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="NVDA scope graph snapshot (Neo4j)")
    p.add_argument("--neo4j-uri", default=os.getenv("NEO4J_URI", "neo4j://127.0.0.1:7687"))
    p.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    p.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    p.add_argument("--neo4j-database", default=os.getenv("NEO4J_DATABASE", "neo4j"))
    p.add_argument("--neo4j-no-auth", action="store_true")
    p.add_argument("--output-json", default="artifacts/nvda_graph_snapshot.json")
    p.add_argument("--output-md", default="artifacts/nvda_graph_snapshot.md")
    return p.parse_args()


def fetch_all(session, query: str, **params) -> List[Dict[str, Any]]:
    return [dict(r) for r in session.run(query, **params)]


def render_md(report: Dict[str, Any]) -> str:
    lines = [
        "# NVDA Graph Snapshot",
        "",
        f"- Generated at: {report['generated_at']}",
        f"- Neo4j: `{report['neo4j_uri']}` / DB `{report['neo4j_database']}`",
        f"- Seed EID: `{report['seed_eid']}`",
        "",
        "## 1-hop Relation Types",
    ]
    for row in report.get("rel_type_counts", []):
        lines.append(f"- {row['rel_type']}: {row['count']}")

    lines += ["", "## 1-hop Evidence Coverage"]
    cov = report.get("evidence_coverage", {})
    lines.append(f"- edges_total: {cov.get('edges_total', 0)}")
    lines.append(f"- with_evidence: {cov.get('with_evidence', 0)}")
    lines.append(f"- with_source_file: {cov.get('with_source_file', 0)}")

    lines += ["", "## 2-hop Stats"]
    two = report.get("two_hop_stats", {})
    for k, v in two.items():
        lines.append(f"- {k}: {v}")

    lines += ["", "## Sample Edges"]
    for row in report.get("edge_samples", []):
        lines.append(f"- {row.get('source_eid')} -[{row.get('rel_type')}]-> {row.get('target_eid')} | source_file={row.get('source_file','')}")

    return "\n".join(lines)


def main() -> int:
    load_dotenv()
    args = parse_args()

    seed_eid = get_eid_by_text("NVDA") or "NVDA"

    auth = None if args.neo4j_no_auth else (args.neo4j_user, args.neo4j_password)
    if auth is not None and not args.neo4j_password:
        raise SystemExit("NEO4J_PASSWORD is empty (or pass --neo4j-no-auth)")

    driver = GraphDatabase.driver(args.neo4j_uri, auth=auth)
    with driver.session(database=args.neo4j_database) as session:
        session.run("RETURN 1")

        rel_type_counts = fetch_all(
            session,
            """
            MATCH (n:Entity {eid: $eid})-[r]-()
            RETURN type(r) AS rel_type, COUNT(*) AS count
            ORDER BY count DESC
            """,
            eid=seed_eid,
        )

        evidence_coverage = fetch_all(
            session,
            """
            MATCH (n:Entity {eid: $eid})-[r]-()
            RETURN
              COUNT(r) AS edges_total,
              SUM(CASE WHEN coalesce(r.evidence, '') <> '' THEN 1 ELSE 0 END) AS with_evidence,
              SUM(CASE WHEN coalesce(r.source_file, '') <> '' THEN 1 ELSE 0 END) AS with_source_file
            """,
            eid=seed_eid,
        )[0]

        two_hop_stats = fetch_all(
            session,
            """
            MATCH (n:Entity {eid: $eid})-[r1]-(:Entity)-[r2]-(t:Entity)
            WHERE t.eid <> $eid
            RETURN
              COUNT(DISTINCT t) AS distinct_targets,
              COUNT(DISTINCT r1) + COUNT(DISTINCT r2) AS distinct_rels,
              COUNT(*) AS path_count
            """,
            eid=seed_eid,
        )[0]

        edge_samples = fetch_all(
            session,
            """
            MATCH (n:Entity {eid: $eid})-[r]->(m:Entity)
            RETURN n.eid AS source_eid, type(r) AS rel_type, m.eid AS target_eid,
                   coalesce(r.source_file, '') AS source_file
            LIMIT 30
            """,
            eid=seed_eid,
        )

    driver.close()

    report = {
        "generated_at": datetime.now().isoformat(),
        "neo4j_uri": args.neo4j_uri,
        "neo4j_database": args.neo4j_database,
        "seed_eid": seed_eid,
        "rel_type_counts": rel_type_counts,
        "evidence_coverage": evidence_coverage,
        "two_hop_stats": two_hop_stats,
        "edge_samples": edge_samples,
    }

    out_json = Path(args.output_json)
    out_md = Path(args.output_md)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    out_md.write_text(render_md(report), encoding="utf-8")

    print(f"JSON report: {out_json}")
    print(f"MD report: {out_md}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
