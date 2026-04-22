#!/usr/bin/env python3
"""
Backfill document-level metadata and optionally patch embedding cmetadata.

Primary key strategy:
- Prefer doc_id_v2 (path-based stable hash) for mapping/join.
- Keep legacy doc_id for backward compatibility.
"""

from __future__ import annotations

import argparse
import glob
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

try:
    from rag.utils.id_generator import canonicalize_source_path, generate_doc_id_v2
except Exception:
    canonicalize_source_path = None  # type: ignore
    generate_doc_id_v2 = None  # type: ignore


def load_env(path: Path) -> Dict[str, str]:
    raw = path.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n").replace("\r", "\n")
    out: Dict[str, str] = {}
    for ln in raw.split("\n"):
        s = ln.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def run_sql(project_ref: str, token: str, sql: str) -> str:
    url = f"https://api.supabase.com/v1/projects/{project_ref}/database/query"
    payload = json.dumps({"query": sql}, ensure_ascii=False)
    res = subprocess.run(
        [
            "curl",
            "-sS",
            "-X",
            "POST",
            url,
            "-H",
            f"Authorization: Bearer {token}",
            "-H",
            "Content-Type: application/json",
            "-d",
            payload,
        ],
        capture_output=True,
        text=True,
    )
    if res.returncode != 0:
        raise RuntimeError(f"curl failed: {res.stderr[:400]}")
    body = res.stdout.strip()
    if body.startswith("{") and ("error" in body.lower() or "message" in body.lower()):
        raise RuntimeError(f"sql api error: {body[:500]}")
    return body


def sql_quote(v: Any) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(v)
    s = str(v).replace("'", "''")
    return f"'{s}'"


def iter_rows(path: Path, project_root: str) -> Iterable[Dict[str, Any]]:
    try:
        obj = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []
    if not isinstance(obj, list):
        return []
    rows: List[Dict[str, Any]] = []
    for x in obj:
        if not isinstance(x, dict):
            continue
        source_files = x.get("source_files") if isinstance(x.get("source_files"), dict) else {}
        md = str(source_files.get("md", "")).strip()
        if (x.get("status") not in (None, "ok")) or (not str(x.get("doc_id", "")).strip() and not md):
            continue

        r = dict(x)
        if md and callable(canonicalize_source_path):
            r["source_path_canonical"] = canonicalize_source_path(md, project_root=project_root)
        if md and callable(generate_doc_id_v2):
            try:
                r["doc_id_v2"] = generate_doc_id_v2(md, project_root=project_root, length=20)
            except Exception:
                pass
        rows.append(r)
    return rows


def choose_best(existing: Dict[str, Any], incoming: Dict[str, Any]) -> Dict[str, Any]:
    # Prefer rows that have publish_date_iso/observation_time; otherwise keep first.
    if not existing:
        return incoming
    ex_score = (
        int(bool(existing.get("publish_date_iso")))
        + int(bool(existing.get("observation_time")))
        + int(bool(existing.get("doc_id_v2")))
        + int(bool(existing.get("source_path_canonical")))
    )
    in_score = (
        int(bool(incoming.get("publish_date_iso")))
        + int(bool(incoming.get("observation_time")))
        + int(bool(incoming.get("doc_id_v2")))
        + int(bool(incoming.get("source_path_canonical")))
    )
    if in_score > ex_score:
        return incoming
    return existing


def patch_embedding_row_sql(r: Dict[str, Any]) -> str:
    source_files = r.get("source_files") if isinstance(r.get("source_files"), dict) else {}
    md = str(source_files.get("md", "")).strip()
    source_md_basename = os.path.basename(md) if md else None

    where_clauses: List[str] = []
    doc_id_v2 = str(r.get("doc_id_v2", "")).strip()
    doc_id = str(r.get("doc_id", "")).strip()
    source_path_canonical = str(r.get("source_path_canonical", "")).strip()
    if doc_id_v2:
        where_clauses.append(f"coalesce(e.cmetadata->>'doc_id_v2','') = {sql_quote(doc_id_v2)}")
    if doc_id:
        where_clauses.append(f"coalesce(e.cmetadata->>'doc_id','') = {sql_quote(doc_id)}")
    if source_path_canonical:
        where_clauses.append(f"coalesce(e.cmetadata->>'source_path_canonical','') = {sql_quote(source_path_canonical)}")
    if source_md_basename:
        where_clauses.append(
            f"regexp_replace(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source',''), '^.*/', '') = {sql_quote(source_md_basename)}"
        )
    if not where_clauses:
        return ""

    tickers = r.get("tickers") if isinstance(r.get("tickers"), list) else []
    publish = r.get("publish_date_iso")
    obs = r.get("observation_time")
    doc_type = r.get("doc_type")
    source = r.get("source")
    knowledge_depth = r.get("knowledge_depth")
    primary_ticker = r.get("primary_ticker")

    return f"""
    update public.langchain_pg_embedding e
    set cmetadata =
      jsonb_set(
        jsonb_set(
          jsonb_set(
            jsonb_set(
              jsonb_set(
                jsonb_set(
                  jsonb_set(coalesce(e.cmetadata, '{{}}'::jsonb), '{{doc_id_v2}}', to_jsonb(coalesce(nullif(e.cmetadata->>'doc_id_v2',''), {sql_quote(doc_id_v2)})), true),
                  '{{publish_date_iso}}', to_jsonb(coalesce(nullif(e.cmetadata->>'publish_date_iso',''), {sql_quote(publish)})), true
                ),
                '{{observation_time}}', to_jsonb(coalesce(nullif(e.cmetadata->>'observation_time','')::bigint, {sql_quote(obs)}::bigint)), true
              ),
              '{{doc_type}}', to_jsonb(coalesce(nullif(e.cmetadata->>'doc_type',''), {sql_quote(doc_type)})), true
            ),
            '{{source}}', to_jsonb(coalesce(nullif(e.cmetadata->>'source',''), {sql_quote(source)})), true
          ),
          '{{knowledge_depth}}', to_jsonb(coalesce(nullif(e.cmetadata->>'knowledge_depth',''), {sql_quote(knowledge_depth)})), true
        ),
        '{{primary_ticker}}', to_jsonb(coalesce(nullif(e.cmetadata->>'primary_ticker',''), {sql_quote(primary_ticker)})), true
      )
      || jsonb_build_object('tickers', case when jsonb_typeof(e.cmetadata->'tickers')='array' and jsonb_array_length(e.cmetadata->'tickers')>0 then e.cmetadata->'tickers' else {sql_quote(json.dumps(tickers, ensure_ascii=False))}::jsonb end)
    where {" or ".join(where_clauses)};
    """


def main() -> int:
    p = argparse.ArgumentParser(description="Backfill public.doc_metadata from metadata JSON outputs")
    p.add_argument("--env-file", default=".env")
    p.add_argument(
        "--inputs-glob",
        default="output/*.json",
        help="Glob for metadata JSON files (only list-of-dict with doc_id will be consumed).",
    )
    p.add_argument(
        "--graph-json-glob",
        default="",
        help="Optional glob for graph/rule-layer JSON outputs (same metadata shape) to include for backfill.",
    )
    p.add_argument("--project-root", default=str(ROOT))
    p.add_argument("--apply-embedding-backfill", action="store_true", help="Also patch cmetadata in public.langchain_pg_embedding.")
    p.add_argument("--batch-size", type=int, default=200)
    args = p.parse_args()

    env = load_env(Path(args.env_file))
    project_ref = env.get("SUPABASE_PROJECT_REF", "").strip()
    token = env.get("SUPABASE_MANAGEMENT_TOKEN", "").strip()
    if not project_ref or not token:
        raise SystemExit("Missing SUPABASE_PROJECT_REF or SUPABASE_MANAGEMENT_TOKEN in env.")

    paths = [Path(x) for x in sorted(glob.glob(args.inputs_glob))]
    if args.graph_json_glob:
        paths += [Path(x) for x in sorted(glob.glob(args.graph_json_glob))]
    merged: Dict[str, Dict[str, Any]] = {}
    merged_by_v2: Dict[str, Dict[str, Any]] = {}
    files_used = 0
    for path in paths:
        rows = list(iter_rows(path, project_root=args.project_root))
        if not rows:
            continue
        files_used += 1
        for row in rows:
            doc_id = str(row.get("doc_id")).strip()
            doc_id_v2 = str(row.get("doc_id_v2", "")).strip()
            if doc_id:
                merged[doc_id] = choose_best(merged.get(doc_id, {}), row)
            if doc_id_v2:
                merged_by_v2[doc_id_v2] = choose_best(merged_by_v2.get(doc_id_v2, {}), row)

    docs = list(merged.values())
    if not docs:
        print("No metadata rows found from input glob.")
        return 0

    setup_sql = [
        """
        create table if not exists public.doc_metadata (
          doc_id text primary key,
          publish_date_iso text,
          observation_time bigint,
          doc_type text,
          source text,
          knowledge_depth text,
          primary_ticker text,
          tickers jsonb,
          source_md_basename text,
          metadata_layer jsonb,
          updated_at timestamptz default now()
        );
        """,
        "alter table public.doc_metadata add column if not exists doc_id_v2 text;",
        "alter table public.doc_metadata add column if not exists source_path_canonical text;",
        "create index if not exists idx_doc_metadata_doc_id_v2 on public.doc_metadata(doc_id_v2);",
        "create index if not exists idx_doc_metadata_source_path_canonical on public.doc_metadata(source_path_canonical);",
        "create index if not exists idx_doc_metadata_source_md_basename on public.doc_metadata(source_md_basename);",
        """
        create table if not exists public.doc_metadata_v2 (
          doc_id_v2 text primary key,
          publish_date_iso text,
          observation_time bigint,
          doc_type text,
          source text,
          knowledge_depth text,
          primary_ticker text,
          tickers jsonb,
          metadata_layer jsonb,
          updated_at timestamptz default now()
        );
        """,
        "alter table public.doc_metadata_v2 add column if not exists source_path_canonical text;",
        "alter table public.doc_metadata_v2 add column if not exists metadata_layer jsonb;",
        "create index if not exists idx_doc_metadata_v2_source_path_canonical on public.doc_metadata_v2(source_path_canonical);",
        "create index if not exists idx_doc_metadata_v2_observation_time on public.doc_metadata_v2(observation_time);",
    ]
    for sql in setup_sql:
        run_sql(project_ref, token, sql)

    bs = max(20, args.batch_size)
    for i in range(0, len(docs), bs):
        batch = docs[i : i + bs]
        vals: List[str] = []
        for r in batch:
            tickers = r.get("tickers") if isinstance(r.get("tickers"), list) else []
            metadata_layer = r.get("metadata_layer") if isinstance(r.get("metadata_layer"), dict) else {}
            source_md_basename = None
            source_files = r.get("source_files")
            if isinstance(source_files, dict):
                md = str(source_files.get("md", "")).strip()
                if md:
                    source_md_basename = os.path.basename(md)
            vals.append(
                "("
                + ",".join(
                    [
                        sql_quote(r.get("doc_id")),
                        sql_quote(r.get("doc_id_v2")),
                        sql_quote(r.get("source_path_canonical")),
                        sql_quote(r.get("publish_date_iso")),
                        sql_quote(r.get("observation_time")),
                        sql_quote(r.get("doc_type")),
                        sql_quote(r.get("source")),
                        sql_quote(r.get("knowledge_depth")),
                        sql_quote(r.get("primary_ticker")),
                        sql_quote(json.dumps(tickers, ensure_ascii=False)) + "::jsonb",
                        sql_quote(source_md_basename),
                        sql_quote(json.dumps(metadata_layer, ensure_ascii=False)) + "::jsonb",
                    ]
                )
                + ")"
            )
        sql = f"""
        insert into public.doc_metadata
        (doc_id, doc_id_v2, source_path_canonical, publish_date_iso, observation_time, doc_type, source, knowledge_depth, primary_ticker, tickers, source_md_basename, metadata_layer)
        values {", ".join(vals)}
        on conflict (doc_id) do update set
          doc_id_v2 = coalesce(excluded.doc_id_v2, public.doc_metadata.doc_id_v2),
          source_path_canonical = coalesce(excluded.source_path_canonical, public.doc_metadata.source_path_canonical),
          publish_date_iso = coalesce(excluded.publish_date_iso, public.doc_metadata.publish_date_iso),
          observation_time = coalesce(excluded.observation_time, public.doc_metadata.observation_time),
          doc_type = coalesce(excluded.doc_type, public.doc_metadata.doc_type),
          source = coalesce(excluded.source, public.doc_metadata.source),
          knowledge_depth = coalesce(excluded.knowledge_depth, public.doc_metadata.knowledge_depth),
          primary_ticker = coalesce(excluded.primary_ticker, public.doc_metadata.primary_ticker),
          tickers = case when jsonb_array_length(excluded.tickers)=0 then public.doc_metadata.tickers else excluded.tickers end,
          source_md_basename = coalesce(excluded.source_md_basename, public.doc_metadata.source_md_basename),
          metadata_layer = case when excluded.metadata_layer='{{}}'::jsonb then public.doc_metadata.metadata_layer else excluded.metadata_layer end,
          updated_at = now();
        """
        run_sql(project_ref, token, sql)

    docs_v2 = [r for r in merged_by_v2.values() if str(r.get("doc_id_v2", "")).strip()]
    for i in range(0, len(docs_v2), bs):
        batch = docs_v2[i : i + bs]
        vals: List[str] = []
        for r in batch:
            tickers = r.get("tickers") if isinstance(r.get("tickers"), list) else []
            metadata_layer = r.get("metadata_layer") if isinstance(r.get("metadata_layer"), dict) else {}
            vals.append(
                "("
                + ",".join(
                    [
                        sql_quote(r.get("doc_id_v2")),
                        sql_quote(r.get("source_path_canonical")),
                        sql_quote(r.get("publish_date_iso")),
                        sql_quote(r.get("observation_time")),
                        sql_quote(r.get("doc_type")),
                        sql_quote(r.get("source")),
                        sql_quote(r.get("knowledge_depth")),
                        sql_quote(r.get("primary_ticker")),
                        sql_quote(json.dumps(tickers, ensure_ascii=False)) + "::jsonb",
                        sql_quote(json.dumps(metadata_layer, ensure_ascii=False)) + "::jsonb",
                    ]
                )
                + ")"
            )
        sql = f"""
        insert into public.doc_metadata_v2
        (doc_id_v2, source_path_canonical, publish_date_iso, observation_time, doc_type, source, knowledge_depth, primary_ticker, tickers, metadata_layer)
        values {", ".join(vals)}
        on conflict (doc_id_v2) do update set
          source_path_canonical = coalesce(excluded.source_path_canonical, public.doc_metadata_v2.source_path_canonical),
          publish_date_iso = coalesce(excluded.publish_date_iso, public.doc_metadata_v2.publish_date_iso),
          observation_time = coalesce(excluded.observation_time, public.doc_metadata_v2.observation_time),
          doc_type = coalesce(excluded.doc_type, public.doc_metadata_v2.doc_type),
          source = coalesce(excluded.source, public.doc_metadata_v2.source),
          knowledge_depth = coalesce(excluded.knowledge_depth, public.doc_metadata_v2.knowledge_depth),
          primary_ticker = coalesce(excluded.primary_ticker, public.doc_metadata_v2.primary_ticker),
          tickers = case when jsonb_array_length(excluded.tickers)=0 then public.doc_metadata_v2.tickers else excluded.tickers end,
          metadata_layer = case when excluded.metadata_layer='{{}}'::jsonb then public.doc_metadata_v2.metadata_layer else excluded.metadata_layer end,
          updated_at = now();
        """
        run_sql(project_ref, token, sql)

    embedding_updates = 0
    if args.apply_embedding_backfill:
        candidates = docs_v2 if docs_v2 else docs
        run_sql(
            project_ref,
            token,
            """
            create table if not exists public.doc_backfill_stage (
              doc_id_v2 text,
              doc_id text,
              source_path_canonical text,
              source_md_basename text,
              publish_date_iso text,
              observation_time bigint,
              doc_type text,
              source text,
              knowledge_depth text,
              primary_ticker text,
              tickers jsonb
            );
            """,
        )
        run_sql(project_ref, token, "truncate table public.doc_backfill_stage;")

        for i in range(0, len(candidates), bs):
            batch = candidates[i : i + bs]
            vals: List[str] = []
            for r in batch:
                source_files = r.get("source_files") if isinstance(r.get("source_files"), dict) else {}
                md = str(source_files.get("md", "")).strip()
                source_md_basename = os.path.basename(md) if md else None
                tickers = r.get("tickers") if isinstance(r.get("tickers"), list) else []
                vals.append(
                    "("
                    + ",".join(
                        [
                            sql_quote(r.get("doc_id_v2")),
                            sql_quote(r.get("doc_id")),
                            sql_quote(r.get("source_path_canonical")),
                            sql_quote(source_md_basename),
                            sql_quote(r.get("publish_date_iso")),
                            sql_quote(r.get("observation_time")),
                            sql_quote(r.get("doc_type")),
                            sql_quote(r.get("source")),
                            sql_quote(r.get("knowledge_depth")),
                            sql_quote(r.get("primary_ticker")),
                            sql_quote(json.dumps(tickers, ensure_ascii=False)) + "::jsonb",
                        ]
                    )
                    + ")"
                )
            run_sql(
                project_ref,
                token,
                """
                insert into public.doc_backfill_stage
                (doc_id_v2, doc_id, source_path_canonical, source_md_basename, publish_date_iso, observation_time, doc_type, source, knowledge_depth, primary_ticker, tickers)
                values
                """
                + ", ".join(vals)
                + ";",
            )

        patch_expr = """
        jsonb_set(
          jsonb_set(
            jsonb_set(
              jsonb_set(
                jsonb_set(
                  jsonb_set(
                    jsonb_set(coalesce(e.cmetadata, '{}'::jsonb), '{doc_id_v2}', to_jsonb(coalesce(nullif(e.cmetadata->>'doc_id_v2',''), s.doc_id_v2)), true),
                    '{publish_date_iso}', to_jsonb(coalesce(nullif(e.cmetadata->>'publish_date_iso',''), s.publish_date_iso)), true
                  ),
                  '{observation_time}', to_jsonb(coalesce(nullif(e.cmetadata->>'observation_time','')::bigint, s.observation_time)), true
                ),
                '{doc_type}', to_jsonb(coalesce(nullif(e.cmetadata->>'doc_type',''), s.doc_type)), true
              ),
              '{source}', to_jsonb(coalesce(nullif(e.cmetadata->>'source',''), s.source)), true
            ),
            '{knowledge_depth}', to_jsonb(coalesce(nullif(e.cmetadata->>'knowledge_depth',''), s.knowledge_depth)), true
          ),
          '{primary_ticker}', to_jsonb(coalesce(nullif(e.cmetadata->>'primary_ticker',''), s.primary_ticker)), true
        ) || jsonb_build_object('tickers', case when jsonb_typeof(e.cmetadata->'tickers')='array' and jsonb_array_length(e.cmetadata->'tickers')>0 then e.cmetadata->'tickers' else s.tickers end)
        """

        for cond in [
            "s.doc_id_v2 is not null and s.doc_id_v2<>'' and coalesce(e.cmetadata->>'doc_id_v2','') = s.doc_id_v2",
            "s.source_path_canonical is not null and s.source_path_canonical<>'' and coalesce(e.cmetadata->>'source_path_canonical','') = s.source_path_canonical",
            "s.source_md_basename is not null and s.source_md_basename<>'' and regexp_replace(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source',''), '^.*/', '') = s.source_md_basename",
        ]:
            run_sql(
                project_ref,
                token,
                f"""
                update public.langchain_pg_embedding e
                set cmetadata = {patch_expr}
                from public.doc_backfill_stage s
                where {cond};
                """,
            )
            embedding_updates += 1

    check = run_sql(
        project_ref,
        token,
        """
        select
          (select count(*) from public.doc_metadata) as doc_metadata_rows,
          (select count(*) from public.doc_metadata where coalesce(doc_id_v2,'')<>'') as doc_metadata_with_doc_id_v2,
          (select count(*) from public.doc_metadata where coalesce(publish_date_iso,'')<>'') as doc_with_publish_date,
          (select count(*) from public.doc_metadata where observation_time is not null) as doc_with_observation_time,
          (select count(*) from public.doc_metadata_v2) as doc_metadata_v2_rows,
          (select count(*) from public.doc_metadata_v2 where coalesce(publish_date_iso,'')<>'') as doc_metadata_v2_with_publish_date,
          (select count(*) from public.doc_metadata_v2 where observation_time is not null) as doc_metadata_v2_with_observation_time,
          (select count(distinct cmetadata->>'doc_id') from public.langchain_pg_embedding where coalesce(cmetadata->>'doc_id','')<>'') as embedding_distinct_doc_id,
          (select count(distinct cmetadata->>'doc_id_v2') from public.langchain_pg_embedding where coalesce(cmetadata->>'doc_id_v2','')<>'') as embedding_distinct_doc_id_v2,
          (select count(*) from public.langchain_pg_embedding where coalesce(cmetadata->>'publish_date_iso','')<>'') as embedding_rows_with_publish_date,
          (select count(*) from public.langchain_pg_embedding where coalesce(cmetadata->>'observation_time','')<>'') as embedding_rows_with_observation_time;
        """,
    )
    print(
        json.dumps(
            {
                "files_scanned": len(paths),
                "files_used": files_used,
                "doc_rows_merged": len(docs),
                "doc_rows_merged_v2": len(docs_v2),
                "embedding_update_statements_executed": embedding_updates,
                "check": json.loads(check),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
