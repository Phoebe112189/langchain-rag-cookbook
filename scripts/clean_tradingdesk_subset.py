#!/usr/bin/env python3
"""
Clean Trading Desk / Flow Show subset in PGVector collection.

Goals:
1) Remove low-quality duplicate rows in target subset
2) Remove rows with missing critical metadata (doc_type/observation_time)
3) Keep operation scoped to target sources in one collection

Default mode is dry-run. Use --apply to execute deletions.
"""
from __future__ import annotations

import argparse
import os
from dataclasses import dataclass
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


@dataclass
class CleanupStats:
    candidate_rows: int = 0
    duplicate_groups: int = 0
    duplicate_rows_to_delete: int = 0
    missing_meta_rows_to_delete: int = 0
    total_delete_rows: int = 0


def parse_patterns(raw: str) -> List[str]:
    if not raw.strip():
        return list(DEFAULT_PATTERNS)
    out = [x.strip() for x in raw.split(",") if x.strip()]
    return out or list(DEFAULT_PATTERNS)


def build_or_clause(patterns: Sequence[str], field_sql: str = "e.cmetadata->>'source'") -> str:
    conds = [f"{field_sql} ILIKE %s" for _ in patterns]
    return "(" + " OR ".join(conds) + ")"


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean trading desk subset in PGVector")
    parser.add_argument("--collection", default="research-kb", help="PGVector collection name")
    parser.add_argument(
        "--source-patterns",
        default="",
        help="Comma-separated ILIKE patterns; default includes Flow Show/交易台/TMTB",
    )
    parser.add_argument("--apply", action="store_true", help="Apply deletion changes")
    parser.add_argument("--sample", type=int, default=10, help="Sample rows to preview")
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

    # 1) Count candidate rows
    cur.execute(
        f"""
        SELECT COUNT(*) AS n
        FROM langchain_pg_embedding e
        JOIN langchain_pg_collection c ON e.collection_id = c.uuid
        WHERE c.name = %s
          AND {source_clause}
        """,
        (args.collection, *patterns),
    )
    candidate_rows = int(cur.fetchone()["n"])

    # 2) Duplicate detection by (source, content_hash)
    # Keep best row by:
    # - has observation_time
    # - has doc_type
    # - newest id as tie breaker
    cur.execute(
        f"""
        WITH candidates AS (
            SELECT
                e.id,
                e.cmetadata->>'source' AS source,
                NULLIF(e.cmetadata->>'content_hash', '') AS content_hash,
                CASE WHEN (e.cmetadata->>'observation_time') ~ '^[0-9]+$' THEN 1 ELSE 0 END AS has_obs,
                CASE WHEN NULLIF(e.cmetadata->>'doc_type', '') IS NOT NULL THEN 1 ELSE 0 END AS has_doc_type
            FROM langchain_pg_embedding e
            JOIN langchain_pg_collection c ON e.collection_id = c.uuid
            WHERE c.name = %s
              AND {source_clause}
        ),
        ranked AS (
            SELECT
                id,
                source,
                content_hash,
                ROW_NUMBER() OVER (
                    PARTITION BY source, content_hash
                    ORDER BY has_obs DESC, has_doc_type DESC, id DESC
                ) AS rn
            FROM candidates
            WHERE source IS NOT NULL
              AND content_hash IS NOT NULL
        )
        SELECT id, source, content_hash
        FROM ranked
        WHERE rn > 1
        """,
        (args.collection, *patterns),
    )
    dup_rows = cur.fetchall()
    duplicate_ids = [r["id"] for r in dup_rows]

    cur.execute(
        f"""
        WITH candidates AS (
            SELECT
                e.cmetadata->>'source' AS source,
                NULLIF(e.cmetadata->>'content_hash', '') AS content_hash
            FROM langchain_pg_embedding e
            JOIN langchain_pg_collection c ON e.collection_id = c.uuid
            WHERE c.name = %s
              AND {source_clause}
        )
        SELECT COUNT(*) AS n
        FROM (
            SELECT source, content_hash
            FROM candidates
            WHERE source IS NOT NULL AND content_hash IS NOT NULL
            GROUP BY source, content_hash
            HAVING COUNT(*) > 1
        ) t
        """,
        (args.collection, *patterns),
    )
    duplicate_groups = int(cur.fetchone()["n"])

    # 3) Missing-critical-metadata rows in subset
    cur.execute(
        f"""
        SELECT e.id, e.cmetadata->>'source' AS source
        FROM langchain_pg_embedding e
        JOIN langchain_pg_collection c ON e.collection_id = c.uuid
        WHERE c.name = %s
          AND {source_clause}
          AND (
              NULLIF(e.cmetadata->>'doc_type', '') IS NULL
              OR NULLIF(e.cmetadata->>'observation_time', '') IS NULL
              OR NOT ((e.cmetadata->>'observation_time') ~ '^[0-9]+$')
          )
        """,
        (args.collection, *patterns),
    )
    missing_rows = cur.fetchall()
    missing_ids = [r["id"] for r in missing_rows]

    # De-duplicate delete id list
    delete_ids = sorted(set(duplicate_ids + missing_ids))
    stats = CleanupStats(
        candidate_rows=candidate_rows,
        duplicate_groups=duplicate_groups,
        duplicate_rows_to_delete=len(duplicate_ids),
        missing_meta_rows_to_delete=len(missing_ids),
        total_delete_rows=len(delete_ids),
    )

    print("=== Trading Desk Subset Cleanup ===")
    print(f"collection={args.collection}")
    print(f"patterns={patterns}")
    print(f"candidate_rows={stats.candidate_rows}")
    print(f"duplicate_groups={stats.duplicate_groups}")
    print(f"duplicate_rows_to_delete={stats.duplicate_rows_to_delete}")
    print(f"missing_meta_rows_to_delete={stats.missing_meta_rows_to_delete}")
    print(f"total_delete_rows={stats.total_delete_rows}")
    print(f"mode={'APPLY' if args.apply else 'DRY_RUN'}")

    if args.sample > 0:
        print("\n-- sample duplicate rows --")
        for row in dup_rows[: args.sample]:
            print(dict(row))
        print("\n-- sample missing-metadata rows --")
        for row in missing_rows[: args.sample]:
            print(dict(row))

    if args.apply and delete_ids:
        cur.execute(
            """
            DELETE FROM langchain_pg_embedding
            WHERE id = ANY(%s)
            """,
            (delete_ids,),
        )
        conn.commit()
        print(f"\n✅ deleted_rows={len(delete_ids)}")
    else:
        conn.rollback()
        if not args.apply:
            print("\nℹ️ dry-run only, use --apply to execute deletions")
        else:
            print("\nℹ️ nothing to delete")

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()
