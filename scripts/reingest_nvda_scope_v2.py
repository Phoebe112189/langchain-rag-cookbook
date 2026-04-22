#!/usr/bin/env python3
"""
Re-ingest NVDA scope with V2 chunking (parent/child/summary).
- Identify NVDA scope sources from DB
- Delete NVDA scope rows
- Re-chunk with ChunkingEngine V2
- Re-insert into PGVector
- Backfill chunk_id/parent_doc_id for NVDA scope
- Write JSON/MD report under artifacts/
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_community.document_loaders import UnstructuredMarkdownLoader

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rag.chunking_engine import ChunkingEngine
from rag.embedding_engine import get_embeddings
from rag.utils.id_generator import generate_doc_id_v2


def require_psycopg2() -> None:
    try:
        import psycopg2  # noqa: F401
        import psycopg2.extras  # noqa: F401
    except Exception as exc:
        raise SystemExit(
            "psycopg2 is required. Install with: pip install psycopg2-binary\n"
            f"error: {exc}"
        )


def require_pgvector() -> None:
    try:
        from langchain_postgres import PGVector  # noqa: F401
    except Exception as exc:
        raise SystemExit(
            "langchain-postgres is required. Install with: pip install langchain-postgres\n"
            f"error: {exc}"
        )


@dataclass
class SourceRef:
    source_path: Optional[str]
    source: Optional[str]
    sample_doc_id: Optional[str]


NVDA_SCOPE_CTE = """
WITH col AS (
  SELECT uuid
  FROM public.langchain_pg_collection
  WHERE name = %(collection_name)s
  LIMIT 1
),
scope AS (
  SELECT e.id, e.cmetadata, e.document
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

SOURCE_LIST_SQL = NVDA_SCOPE_CTE + """
SELECT
  NULLIF(cmetadata->>'source_path','') AS source_path,
  NULLIF(cmetadata->>'source','') AS source,
  NULLIF(cmetadata->>'doc_id','') AS doc_id,
  COUNT(*) AS row_count
FROM scope
GROUP BY 1,2,3
ORDER BY row_count DESC;
"""

AUTO_COLLECTION_SQL = """
SELECT collection_id, COUNT(*) AS cnt
FROM public.langchain_pg_embedding
WHERE
  upper(coalesce(cmetadata->>'primary_ticker','')) = 'NVDA'
  OR EXISTS (
    SELECT 1
    FROM jsonb_array_elements_text(coalesce(cmetadata->'tickers','[]'::jsonb)) t
    WHERE upper(t.value) = 'NVDA'
  )
  OR EXISTS (
    SELECT 1
    FROM jsonb_array_elements_text(coalesce(cmetadata->'ticker_candidates','[]'::jsonb)) t
    WHERE upper(t.value) = 'NVDA'
  )
  OR upper(coalesce(cmetadata->>'source_path', cmetadata->>'source','')) LIKE '%NVDA%'
  OR upper(document) LIKE '%NVDA%'
  OR upper(document) LIKE '%NVIDIA%'
GROUP BY collection_id
ORDER BY cnt DESC
LIMIT 1;
"""

COLLECTION_NAME_SQL = """
SELECT name
FROM public.langchain_pg_collection
WHERE uuid = %(collection_id)s
LIMIT 1;
"""

DELETE_SCOPE_SQL = NVDA_SCOPE_CTE + """
DELETE FROM public.langchain_pg_embedding e
USING scope s
WHERE e.id = s.id;
"""

BACKFILL_SCOPE_SQL = NVDA_SCOPE_CTE + """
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
    COALESCE(NULLIF(meta->>'pipeline_version', ''), 'v2_nvda_reingest') AS pipeline_version_v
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


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Re-ingest NVDA scope with V2 chunking")
    p.add_argument("--collection-name", default="financial-kb")
    p.add_argument("--delete-scope", action="store_true", help="Delete existing NVDA scope rows before reingest")
    p.add_argument("--dry-run", action="store_true", help="Do not mutate DB; just resolve sources")
    p.add_argument("--no-summary", action="store_true", help="Disable summary LLM")
    p.add_argument("--limit", type=int, default=0, help="Limit number of source files")
    p.add_argument("--no-auto-collection", action="store_true", help="Disable auto-detect collection if scope is empty")
    p.add_argument("--output-json", default="artifacts/nvda_scope_reingest_v2.json")
    p.add_argument("--output-md", default="artifacts/nvda_scope_reingest_v2.md")
    return p.parse_args()


def get_conn():
    import psycopg2

    url = os.getenv("DATABASE_URL", "").strip()
    if not url:
        raise SystemExit("DATABASE_URL is empty. Set it in .env or environment.")
    return psycopg2.connect(url)


def fetch_all_dict(cur) -> List[Dict[str, Any]]:
    rows = cur.fetchall()
    return [dict(r) for r in rows]


def run_sql(cur, sql: str, params: Dict[str, Any]) -> None:
    cur.execute(sql, params)


def resolve_path(source_path: Optional[str], source: Optional[str]) -> Optional[Path]:
    candidates: List[str] = []
    if source_path:
        candidates.append(source_path)
    if source:
        candidates.append(source)

    for raw in candidates:
        if not raw:
            continue
        p = Path(raw)
        if p.is_file():
            return p
        # Try resolving relative to repo root
        rel = raw.replace("\\", "/")
        marker = "documents/"
        idx = rel.lower().find(marker)
        if idx >= 0:
            rel = rel[idx:]
        p2 = (REPO_ROOT / rel).resolve()
        if p2.is_file():
            return p2
    return None


def load_markdown(path: Path) -> List[Document]:
    loader = UnstructuredMarkdownLoader(str(path))
    docs = loader.load()
    for doc in docs:
        doc.metadata["source_path"] = str(path)
        doc.metadata["source"] = str(path)
        doc.metadata["doc_id"] = generate_doc_id_v2(str(path), project_root=str(REPO_ROOT))
    return docs


def build_summary_llm(disable: bool):
    if disable:
        return None
    try:
        from rag.llm_factory import build_primary_llm

        return build_primary_llm(
            temperature=0.1,
            deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
            deepseek_api_key=os.getenv("DEEPSEEK_API_KEY"),
            deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        )
    except Exception:
        return None


def render_md(report: Dict[str, Any]) -> str:
    lines = [
        "# NVDA Scope V2 Re-ingest",
        "",
        f"- Generated at: {report['generated_at']}",
        f"- Collection: {report['collection_name']}",
        f"- Summary enabled: {report.get('summary_enabled')}",
        f"- Auto-detected collection: {report.get('auto_detected_collection_name')}",
        "",
        "## Sources",
        f"- total_sources: {report.get('total_sources', 0)}",
        f"- resolved_sources: {report.get('resolved_sources', 0)}",
        f"- missing_sources: {report.get('missing_sources', 0)}",
        "",
        "## DB Mutations",
        f"- rows_deleted: {report.get('rows_deleted', 0)}",
        f"- chunks_inserted: {report.get('chunks_inserted', 0)}",
        f"- backfill_rows_updated: {report.get('backfill_rows_updated', 0)}",
        "",
        "## Missing Files",
    ]
    for item in report.get("missing_files", [])[:40]:
        lines.append(f"- {item}")
    return "\n".join(lines)


def main() -> int:
    require_psycopg2()
    require_pgvector()
    load_dotenv()
    args = parse_args()

    report: Dict[str, Any] = {
        "generated_at": datetime.now().isoformat(),
        "collection_name": args.collection_name,
        "collection_id": None,
        "auto_detected_collection_id": None,
        "auto_detected_collection_name": None,
        "summary_enabled": False,
        "total_sources": 0,
        "resolved_sources": 0,
        "missing_sources": 0,
        "rows_deleted": 0,
        "chunks_inserted": 0,
        "backfill_rows_updated": 0,
        "missing_files": [],
    }

    import psycopg2.extras
    conn = get_conn()
    conn.autocommit = True
    try:
        with conn.cursor(cursor_factory=psycopg2.extras.RealDictCursor) as cur:
            run_sql(cur, SOURCE_LIST_SQL, {"collection_name": args.collection_name})
            rows = fetch_all_dict(cur)

            if not rows and not args.no_auto_collection:
                run_sql(cur, AUTO_COLLECTION_SQL, {})
                auto_rows = fetch_all_dict(cur)
                if auto_rows:
                    auto_id = auto_rows[0].get("collection_id")
                    report["auto_detected_collection_id"] = auto_id
                    if auto_id:
                        run_sql(cur, COLLECTION_NAME_SQL, {"collection_id": auto_id})
                        name_rows = fetch_all_dict(cur)
                        if name_rows:
                            auto_name = name_rows[0].get("name")
                            report["auto_detected_collection_name"] = auto_name
                            args.collection_name = auto_name or args.collection_name
                    run_sql(cur, SOURCE_LIST_SQL, {"collection_name": args.collection_name})
                    rows = fetch_all_dict(cur)

        sources: List[SourceRef] = [
            SourceRef(r.get("source_path"), r.get("source"), r.get("doc_id")) for r in rows
        ]
        if args.limit and args.limit > 0:
            sources = sources[: args.limit]

        report["total_sources"] = len(sources)

        resolved: List[Path] = []
        for s in sources:
            path = resolve_path(s.source_path, s.source)
            if path and path.is_file():
                resolved.append(path)
            else:
                report["missing_files"].append(s.source_path or s.source or "unknown")

        report["resolved_sources"] = len(resolved)
        report["missing_sources"] = len(report["missing_files"])

        if args.dry_run:
            _write_report(report, args.output_json, args.output_md)
            return 0

        # Delete scope
        if args.delete_scope:
            with conn.cursor() as cur:
                run_sql(cur, DELETE_SCOPE_SQL, {"collection_name": args.collection_name})
                report["rows_deleted"] = cur.rowcount

        # Setup embeddings + vector store
        from langchain_postgres import PGVector

        embeddings = get_embeddings()
        vector_store = PGVector(
            connection=os.getenv("DATABASE_URL"),
            collection_name=args.collection_name,
            embeddings=embeddings,
        )

        summary_llm = build_summary_llm(args.no_summary)
        if summary_llm is not None:
            report["summary_enabled"] = True

        engine = ChunkingEngine(summary_llm=summary_llm, enable_summaries=summary_llm is not None)

        total_chunks = 0
        for path in resolved:
            docs = load_markdown(path)
            for cr in engine.process_documents(docs):
                vector_store.add_documents([cr.to_langchain_document()])
                total_chunks += 1
        report["chunks_inserted"] = total_chunks

        # Backfill chunk_id/parent_doc_id for NVDA scope
        with conn.cursor() as cur:
            run_sql(cur, BACKFILL_SCOPE_SQL, {"collection_name": args.collection_name})
            report["backfill_rows_updated"] = cur.rowcount
    finally:
        conn.close()

    _write_report(report, args.output_json, args.output_md)
    return 0


def _write_report(report: Dict[str, Any], out_json: str, out_md: str) -> None:
    out_json_p = Path(out_json)
    out_md_p = Path(out_md)
    out_json_p.parent.mkdir(parents=True, exist_ok=True)
    out_json_p.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    out_md_p.write_text(render_md(report), encoding="utf-8")
    print(f"JSON report: {out_json_p}")
    print(f"MD report: {out_md_p}")


if __name__ == "__main__":
    raise SystemExit(main())
