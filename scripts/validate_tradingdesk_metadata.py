#!/usr/bin/env python3
"""
Validate metadata quality for trading-desk subset in a PGVector collection.

Gate:
- with_observation_time_ratio >= threshold (default 0.95)
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
from typing import List, Sequence

import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv


DEFAULT_PATTERNS: Sequence[str] = (
    "%Flow Show%",
    "%交易台%",
    "%TMTB%",
    "%Morning Wrap%",
    "%EOD Wrap%",
)


def load_env() -> None:
    root = Path(__file__).resolve().parent.parent
    load_dotenv(root / ".env", override=False)
    load_dotenv(override=False)


def normalize_database_url(url: str) -> str:
    if url.startswith("postgresql+psycopg://"):
        return url.replace("postgresql+psycopg://", "postgresql://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    return url


def parse_patterns(raw: str) -> List[str]:
    if not raw.strip():
        return list(DEFAULT_PATTERNS)
    out = [x.strip() for x in raw.split(",") if x.strip()]
    return out or list(DEFAULT_PATTERNS)


def build_or_clause(patterns: Sequence[str], field_sql: str = "e.cmetadata->>'source'") -> str:
    return "(" + " OR ".join([f"{field_sql} ILIKE %s" for _ in patterns]) + ")"


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate trading desk metadata coverage")
    parser.add_argument("--collection", default="research-kb", help="PGVector collection name")
    parser.add_argument(
        "--source-patterns",
        default="",
        help="Comma-separated ILIKE patterns; default includes Flow Show/交易台/TMTB",
    )
    parser.add_argument(
        "--obs-threshold",
        type=float,
        default=0.95,
        help="Required observation_time coverage ratio",
    )
    args = parser.parse_args()

    load_env()
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise SystemExit("DATABASE_URL not set")
    database_url = normalize_database_url(database_url)
    patterns = parse_patterns(args.source_patterns)
    source_clause = build_or_clause(patterns)

    conn = psycopg2.connect(database_url)
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute(
        f"""
        SELECT
            COUNT(*) AS total,
            SUM(CASE WHEN (e.cmetadata->>'observation_time') ~ '^[0-9]+$' THEN 1 ELSE 0 END) AS with_obs,
            SUM(CASE WHEN NULLIF(e.cmetadata->>'doc_type','') IS NOT NULL THEN 1 ELSE 0 END) AS with_doc_type,
            SUM(CASE WHEN NULLIF(e.cmetadata->>'content_hash','') IS NOT NULL THEN 1 ELSE 0 END) AS with_content_hash
        FROM langchain_pg_embedding e
        JOIN langchain_pg_collection c ON e.collection_id = c.uuid
        WHERE c.name = %s
          AND {source_clause}
        """,
        (args.collection, *patterns),
    )
    row = cur.fetchone() or {}
    total = int(row.get("total") or 0)
    with_obs = int(row.get("with_obs") or 0)
    with_doc_type = int(row.get("with_doc_type") or 0)
    with_content_hash = int(row.get("with_content_hash") or 0)
    obs_ratio = (with_obs / total) if total > 0 else 0.0

    print("=== Trading Desk Metadata Validation ===")
    print(f"collection={args.collection}")
    print(f"patterns={patterns}")
    print(f"total={total}")
    print(f"with_observation_time={with_obs}")
    print(f"with_doc_type={with_doc_type}")
    print(f"with_content_hash={with_content_hash}")
    print(f"with_observation_time_ratio={obs_ratio:.4f}")
    print(f"required_threshold={args.obs_threshold:.4f}")

    cur.close()
    conn.close()

    if total == 0:
        raise SystemExit("❌ Validation failed: subset has zero rows")
    if obs_ratio < args.obs_threshold:
        raise SystemExit(
            f"❌ Validation failed: observation_time ratio {obs_ratio:.4f} < {args.obs_threshold:.4f}"
        )
    print("✅ Validation passed")


if __name__ == "__main__":
    main()
