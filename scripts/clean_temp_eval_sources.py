#!/usr/bin/env python3
"""
Delete temporary evaluation/repair sources that were accidentally written into PGVector.

Targets:
- /var/folders/... and /private/var/folders/... sources
- /tmp/... sources
- p0_flowshow_* temp folders

Default mode is dry-run. Use --apply to execute deletions.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path

import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv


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


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean temporary eval sources from PGVector")
    parser.add_argument("--collection", default="research-kb", help="PGVector collection name")
    parser.add_argument("--sample", type=int, default=20, help="Preview sample rows")
    parser.add_argument("--apply", action="store_true", help="Execute deletion")
    args = parser.parse_args()

    load_env()
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        raise SystemExit("DATABASE_URL not set")
    database_url = normalize_database_url(database_url)

    conn = psycopg2.connect(database_url)
    cur = conn.cursor(cursor_factory=RealDictCursor)

    where_clause = """
        c.name = %s
        AND (
            e.cmetadata->>'source' ILIKE '/var/folders/%%'
            OR e.cmetadata->>'source' ILIKE '/private/var/folders/%%'
            OR e.cmetadata->>'source' ILIKE '/tmp/%%'
            OR e.cmetadata->>'source' ILIKE '%%/p0_flowshow_%%'
        )
    """

    cur.execute(
        f"""
        SELECT e.id, e.cmetadata->>'source' AS source, e.cmetadata->>'doc_id' AS doc_id
        FROM langchain_pg_embedding e
        JOIN langchain_pg_collection c ON e.collection_id = c.uuid
        WHERE {where_clause}
        ORDER BY e.id DESC
        """,
        (args.collection,),
    )
    rows = cur.fetchall()
    ids = [row["id"] for row in rows]

    print("=== Temporary Eval Source Cleanup ===")
    print(f"collection={args.collection}")
    print(f"candidate_rows={len(ids)}")
    print(f"mode={'APPLY' if args.apply else 'DRY_RUN'}")
    if args.sample > 0:
        print("\n-- sample rows --")
        for row in rows[: args.sample]:
            print(dict(row))

    if args.apply and ids:
        cur.execute(
            "DELETE FROM langchain_pg_embedding WHERE id = ANY(%s)",
            (ids,),
        )
        conn.commit()
        print(f"\n✅ deleted_rows={len(ids)}")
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
