#!/usr/bin/env python3
"""
NVDA scope backfill + evaluation (non-graph) for Supabase Postgres.
- Applies contract SQL (optional)
- Backfills chunk/embedding metadata for NVDA scope only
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


def require_psycopg2() -> None:
    try:
        import psycopg2  # noqa: F401
        import psycopg2.extras  # noqa: F401
    except Exception as exc:
        raise SystemExit(
            "psycopg2 is required. Install with: pip install psycopg2-binary\n"
            f"error: {exc}"
        )


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="NVDA scope backfill + eval (Supabase Postgres)")
    p.add_argument("--collection-name", default="financial-kb")
    p.add_argument("--apply-contract", action="store_true", help="Apply scripts/queries/001_chunk_embedding_schema.sql")
    p.add_argument("--no-backfill", action="store_true", help="Skip backfill update; only run metrics")
    p.add_argument("--fill-embedding", action="store_true", help="Fill missing embedding metadata fields")
    p.add_argument("--dry-run", action="store_true", help="Do not update; only show metrics")
    p.add_argument("--output-json", default="artifacts/nvda_scope_backfill_eval.json")
    p.add_argument("--output-md", default="artifacts/nvda_scope_backfill_eval.md")
    return p.parse_args()


def read_sql(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def get_conn():
    import psycopg2

    url = os.getenv("DATABASE_URL", "").strip()
    if not url:
        raise SystemExit("DATABASE_URL is empty. Set it in .env or environment.")
    return psycopg2.connect(url)


def fetch_all_dict(cur) -> List[Dict[str, Any]]:
    rows = cur.fetchall()
    return [dict(r) for r in rows]


def run_sql(cur, sql: str, params: Dict[str, Any] | None = None) -> None:
    cur.execute(sql, params or {})


NVDA_SCOPE_CTE = """
WITH col AS (
  SELECT uuid
  FROM public.langchain_pg_collection
  WHERE name = %(collection_name)s
  LIMIT 1
),
scope AS (
  SELECT e.id, e.cmetadata, e.document, e.embedding
  FROM public.langchain_pg_embedding e
  JOIN col ON e.collection_id = col.uuid
  WHERE
    upper(coalesce(e.cmetadata->>'primary_ticker','')) = 'NVDA'
    OR EXISTS (
      SELECT 1
      FROM jsonb_array_elements_text(coalesce(e.cmetadata->'tickers','[]'::jsonb)) t
      WHERE upper(t.value) = 'NVDA'
    )
    OR EXISTS (
      SELECT 1
      FROM jsonb_array_elements_text(coalesce(e.cmetadata->'ticker_candidates','[]'::jsonb)) t
      WHERE upper(t.value) = 'NVDA'
    )
    OR upper(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','')) LIKE '%%NVDA%%'
    OR upper(e.document) LIKE '%%NVDA%%'
    OR upper(e.document) LIKE '%%NVIDIA%%'
)
"""

BACKFILL_SQL = NVDA_SCOPE_CTE + """
,prepared AS (
  SELECT
    id,
    COALESCE(cmetadata, '{}'::jsonb) AS meta,
    COALESCE(document, '') AS doc_text
  FROM scope
),
candidates AS (
  SELECT
    id,
    meta,
    COALESCE(
      NULLIF(meta->>'doc_id', ''),
      NULLIF(meta->>'source_path', ''),
      NULLIF(meta->>'source', ''),
      'doc_' || encode(digest(doc_text, 'sha256'), 'hex')
    ) AS doc_id_v,
    COALESCE(
      NULLIF(meta->>'content_hash', ''),
      encode(digest(regexp_replace(doc_text, '\\s+', ' ', 'g'), 'sha256'), 'hex')
    ) AS content_hash_v,
    COALESCE(NULLIF(meta->>'chunk_type', ''), 'child') AS chunk_type_v,
    COALESCE(NULLIF(meta->>'section_path', ''), 'root') AS section_path_v,
    COALESCE(NULLIF(meta->>'chunk_index', ''), '0') AS chunk_index_v,
    COALESCE(NULLIF(meta->>'pipeline_version', ''), 'v2_nvda_backfill') AS pipeline_version_v
  FROM prepared
),
assembled AS (
  SELECT
    id,
    jsonb_strip_nulls(
      meta || jsonb_build_object(
        'doc_id', doc_id_v,
        'content_hash', content_hash_v,
        'chunk_type', chunk_type_v,
        'section_path', section_path_v,
        'chunk_index', chunk_index_v,
        'chunk_id', COALESCE(
          NULLIF(meta->>'chunk_id', ''),
          encode(
            digest(
              doc_id_v || '|' || content_hash_v || '|' || section_path_v || '|' || chunk_index_v,
              'sha256'
            ),
            'hex'
          )
        ),
        'parent_doc_id', COALESCE(
          NULLIF(meta->>'parent_doc_id', ''),
          CASE
            WHEN chunk_type_v IN ('child', 'summary') THEN doc_id_v
            ELSE NULL
          END
        ),
        'pipeline_version', pipeline_version_v
      )
    ) AS new_meta
  FROM candidates
)
UPDATE public.langchain_pg_embedding e
SET cmetadata = a.new_meta
FROM assembled a
WHERE e.id = a.id
  AND e.cmetadata IS DISTINCT FROM a.new_meta;
"""

METRICS_SQL = NVDA_SCOPE_CTE + """
SELECT
  COUNT(*) AS total,
  COUNT(*) FILTER (WHERE cmetadata ? 'doc_id') AS with_doc_id,
  COUNT(*) FILTER (WHERE cmetadata ? 'chunk_id') AS with_chunk_id,
  COUNT(*) FILTER (WHERE cmetadata ? 'chunk_type') AS with_chunk_type,
  COUNT(*) FILTER (WHERE cmetadata ? 'section_path') AS with_section_path,
  COUNT(*) FILTER (WHERE cmetadata ? 'content_hash') AS with_content_hash,
  COUNT(*) FILTER (WHERE cmetadata ? 'parent_doc_id') AS with_parent_doc_id,
  COUNT(*) FILTER (WHERE cmetadata ? 'pipeline_version') AS with_pipeline_version,
  COUNT(*) FILTER (WHERE cmetadata ? 'embedding_model') AS with_embedding_model,
  COUNT(*) FILTER (WHERE cmetadata ? 'embedding_dim') AS with_embedding_dim,
  COUNT(*) FILTER (WHERE cmetadata ? 'embedding_profile') AS with_embedding_profile,
  COUNT(DISTINCT cmetadata->>'doc_id') AS distinct_doc_id,
  COUNT(DISTINCT cmetadata->>'content_hash') AS distinct_content_hash
FROM scope;
"""

CHUNK_TYPE_SQL = NVDA_SCOPE_CTE + """
SELECT
  COALESCE(cmetadata->>'chunk_type', 'NULL') AS chunk_type,
  COUNT(*) AS count
FROM scope
GROUP BY 1
ORDER BY count DESC;
"""

DOMINANT_EMBEDDING_SQL = NVDA_SCOPE_CTE + """
SELECT
  cmetadata->>'embedding_model' AS embedding_model,
  cmetadata->>'embedding_dim' AS embedding_dim,
  cmetadata->>'embedding_profile' AS embedding_profile,
  COUNT(*) AS count
FROM scope
WHERE cmetadata ? 'embedding_model'
  AND cmetadata ? 'embedding_dim'
  AND cmetadata ? 'embedding_profile'
GROUP BY 1,2,3
ORDER BY count DESC
LIMIT 1;
"""

FILL_EMBEDDING_SQL = NVDA_SCOPE_CTE + """
,dominant AS (
  SELECT
    cmetadata->>'embedding_model' AS embedding_model,
    cmetadata->>'embedding_dim' AS embedding_dim,
    cmetadata->>'embedding_profile' AS embedding_profile
  FROM scope
  WHERE cmetadata ? 'embedding_model'
    AND cmetadata ? 'embedding_dim'
    AND cmetadata ? 'embedding_profile'
  GROUP BY 1,2,3
  ORDER BY COUNT(*) DESC
  LIMIT 1
),
assembled AS (
  SELECT
    s.id,
    jsonb_strip_nulls(
      COALESCE(s.cmetadata, '{}'::jsonb) ||
      jsonb_build_object(
        'embedding_model', COALESCE(s.cmetadata->>'embedding_model', (SELECT embedding_model FROM dominant)),
        'embedding_dim', COALESCE(
          s.cmetadata->>'embedding_dim',
          (SELECT embedding_dim FROM dominant),
          CASE
            WHEN s.embedding IS NOT NULL THEN vector_dims(s.embedding)::text
            ELSE NULL
          END
        ),
        'embedding_profile', COALESCE(s.cmetadata->>'embedding_profile', (SELECT embedding_profile FROM dominant)),
        'embedding_mode', COALESCE(s.cmetadata->>'embedding_mode', 'passage')
      )
    ) AS new_meta
  FROM scope s
)
UPDATE public.langchain_pg_embedding e
SET cmetadata = a.new_meta
FROM assembled a
WHERE e.id = a.id
  AND e.cmetadata IS DISTINCT FROM a.new_meta;
"""


def render_md(report: Dict[str, Any]) -> str:
    lines = [
        "# NVDA Scope Backfill + Eval (Non-Graph)",
        "",
        f"- Generated at: {report['generated_at']}",
        f"- Collection: {report['collection_name']}",
        "",
        "## Metrics",
    ]
    m = report.get("metrics", {})
    for k in [
        "total",
        "with_doc_id",
        "with_chunk_id",
        "with_chunk_type",
        "with_section_path",
        "with_content_hash",
        "with_parent_doc_id",
        "with_pipeline_version",
        "with_embedding_model",
        "with_embedding_dim",
        "with_embedding_profile",
        "distinct_doc_id",
        "distinct_content_hash",
    ]:
        if k in m:
            lines.append(f"- {k}: {m[k]}")
    lines += ["", "## Chunk Type Distribution"]
    for row in report.get("chunk_type_distribution", []):
        lines.append(f"- {row['chunk_type']}: {row['count']}")
    lines += ["", "## Backfill", f"- rows_updated: {report.get('rows_updated', 0)}"]
    fill = report.get("embedding_field_fill", {}) or {}
    if fill:
        lines += [
            "",
            "## Embedding Field Fill",
            f"- dominant_embedding_model: {fill.get('dominant_embedding_model')}",
            f"- dominant_embedding_dim: {fill.get('dominant_embedding_dim')}",
            f"- dominant_embedding_profile: {fill.get('dominant_embedding_profile')}",
            f"- source: {fill.get('source')}",
            f"- rows_updated: {fill.get('rows_updated', 0)}",
        ]
    return "\n".join(lines)


def main() -> int:
    require_psycopg2()
    load_dotenv()
    args = parse_args()

    report: Dict[str, Any] = {
        "generated_at": datetime.now().isoformat(),
        "collection_name": args.collection_name,
        "rows_updated": 0,
        "embedding_field_fill": {},
    }

    import psycopg2.extras
    conn = get_conn()
    conn.autocommit = True
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            # Ensure pgcrypto is available for digest()
            run_sql(cur, "CREATE EXTENSION IF NOT EXISTS pgcrypto;")

            if args.apply_contract:
                sql_path = Path("scripts/queries/001_chunk_embedding_schema.sql")
                if not sql_path.exists():
                    raise SystemExit("Missing scripts/queries/001_chunk_embedding_schema.sql")
                run_sql(cur, read_sql(sql_path))

            # Pre-metrics
            run_sql(cur, METRICS_SQL, {"collection_name": args.collection_name})
            report["metrics_before"] = fetch_all_dict(cur)[0]

            if not args.no_backfill and not args.dry_run:
                run_sql(cur, BACKFILL_SQL, {"collection_name": args.collection_name})
                report["rows_updated"] = cur.rowcount

            if args.fill_embedding:
                run_sql(cur, DOMINANT_EMBEDDING_SQL, {"collection_name": args.collection_name})
                dominant_rows = fetch_all_dict(cur)
                dominant = dominant_rows[0] if dominant_rows else {}
                report["embedding_field_fill"] = {
                    "dominant_embedding_model": dominant.get("embedding_model"),
                    "dominant_embedding_dim": dominant.get("embedding_dim"),
                    "dominant_embedding_profile": dominant.get("embedding_profile"),
                    "source": "dominant_in_scope",
                }
                if not args.dry_run:
                    run_sql(cur, FILL_EMBEDDING_SQL, {"collection_name": args.collection_name})
                    report["embedding_field_fill"]["rows_updated"] = cur.rowcount

            # Post-metrics
            run_sql(cur, METRICS_SQL, {"collection_name": args.collection_name})
            report["metrics"] = fetch_all_dict(cur)[0]

            run_sql(cur, CHUNK_TYPE_SQL, {"collection_name": args.collection_name})
            report["chunk_type_distribution"] = fetch_all_dict(cur)
    finally:
        conn.close()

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
