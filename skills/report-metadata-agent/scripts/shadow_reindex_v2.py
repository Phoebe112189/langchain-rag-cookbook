#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path


def load_env(path: Path) -> dict[str, str]:
    raw = path.read_text(encoding='utf-8', errors='ignore').replace('\r\n', '\n').replace('\r', '\n')
    out = {}
    for ln in raw.split('\n'):
        s = ln.strip()
        if not s or s.startswith('#') or '=' not in s:
            continue
        k, v = s.split('=', 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def run_sql(ref: str, token: str, sql: str):
    url = f"https://api.supabase.com/v1/projects/{ref}/database/query"
    payload = json.dumps({"query": sql}, ensure_ascii=False)
    r = subprocess.run([
        'curl', '-sS', '-X', 'POST', url,
        '-H', f'Authorization: Bearer {token}',
        '-H', 'Content-Type: application/json',
        '-d', payload,
    ], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[:400])
    body = r.stdout.strip()
    try:
        parsed = json.loads(body)
    except Exception:
        return body
    if isinstance(parsed, dict) and parsed.get("message"):
        raise RuntimeError(str(parsed.get("message")))
    return parsed


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--env-file', default='.env')
    ap.add_argument('--switch', action='store_true', help='Atomically switch shadow table to production name')
    ap.add_argument('--shadow-table', default='public.langchain_pg_embedding_v2_shadow')
    ap.add_argument('--prod-table', default='public.langchain_pg_embedding')
    ap.add_argument('--backup-table', default='public.langchain_pg_embedding_v1_backup_20260308')
    args = ap.parse_args()

    env = load_env(Path(args.env_file))
    ref = env.get('SUPABASE_PROJECT_REF', '').strip()
    token = env.get('SUPABASE_MANAGEMENT_TOKEN', '').strip()
    if not ref or not token:
        raise SystemExit('missing SUPABASE_PROJECT_REF or SUPABASE_MANAGEMENT_TOKEN')

    # 1) prepare helper table with doc_id_v2-level metadata from mapping
    sql1 = """
    create table if not exists public.doc_metadata_v2 (
      doc_id_v2 text primary key,
      publish_date_iso text,
      observation_time bigint,
      doc_type text,
      source text,
      knowledge_depth text,
      primary_ticker text,
      tickers jsonb,
      updated_at timestamptz default now()
    );

    -- Rebuild from mapping + doc_metadata (best available path today)
    truncate table public.doc_metadata_v2;

    insert into public.doc_metadata_v2 (
      doc_id_v2, publish_date_iso, observation_time, doc_type, source,
      knowledge_depth, primary_ticker, tickers
    )
    select distinct
      m.doc_id_v2,
      d.publish_date_iso,
      d.observation_time,
      d.doc_type,
      d.source,
      d.knowledge_depth,
      d.primary_ticker,
      d.tickers
    from public.doc_id_mapping_v2 m
    join public.doc_metadata d
      on d.doc_id = m.metadata_doc_id_legacy
    where m.doc_id_v2 is not null;

    create index if not exists idx_doc_metadata_v2_obs_time on public.doc_metadata_v2(observation_time);
    """
    run_sql(ref, token, sql1)

    # 2) build shadow table
    canonical_expr = """
    coalesce(
      substring(replace(lower(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','')), E'\\\\', '/') from 'documents/.*$'),
      replace(lower(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','')), E'\\\\', '/')
    )
    """.strip()
    doc_id_v2_expr = f"substring(encode(extensions.digest({canonical_expr}, 'sha256'), 'hex') from 1 for 20)"

    sql2 = f"""
    drop table if exists {args.shadow_table};
    create table {args.shadow_table} (like {args.prod_table} including all);

    insert into {args.shadow_table} (id, collection_id, embedding, document, cmetadata, custom_id, uuid)
    select
      e.id,
      e.collection_id,
      e.embedding,
      e.document,
      (
        jsonb_set(
          jsonb_set(
            jsonb_set(
              jsonb_set(
                coalesce(e.cmetadata, '{{}}'::jsonb),
                '{{doc_id_v2}}',
                to_jsonb({doc_id_v2_expr}),
                true
              ),
              '{{doc_id_version}}',
              to_jsonb('v2_path_sha256_20'::text),
              true
            ),
            '{{source_path_canonical}}',
            to_jsonb({canonical_expr}),
            true
          ),
          '{{publish_date_iso}}',
          coalesce(to_jsonb(dm.publish_date_iso), to_jsonb(dmb.publish_date_iso), 'null'::jsonb),
          true
        )
        || jsonb_build_object('observation_time', coalesce(dm.observation_time, dmb.observation_time))
      ) as cmetadata,
      e.custom_id,
      e.uuid
    from {args.prod_table} e
    left join public.doc_metadata_v2 dm
      on dm.doc_id_v2 = {doc_id_v2_expr}
    left join public.doc_metadata dmb
      on dmb.source_md_basename = regexp_replace(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source',''), '^.*/', '');

    create index if not exists idx_lpe_shadow_doc_id_v2 on {args.shadow_table} ((cmetadata->>'doc_id_v2'));
    create index if not exists idx_lpe_shadow_obs_time on {args.shadow_table} (((cmetadata->>'observation_time')::bigint));
    """
    run_sql(ref, token, sql2)

    # 3) quick stats
    stats = run_sql(ref, token, f"""
    select
      (select count(*) from {args.prod_table}) as prod_rows,
      (select count(*) from {args.shadow_table}) as shadow_rows,
      (select count(*) from {args.shadow_table} where coalesce(cmetadata->>'doc_id_v2','')<>'') as shadow_doc_id_v2_rows,
      (select count(*) from {args.shadow_table} where coalesce(cmetadata->>'publish_date_iso','')<>'') as shadow_publish_date_rows,
      (select count(*) from {args.shadow_table} where coalesce(cmetadata->>'observation_time','')<>'') as shadow_observation_time_rows;
    """)
    print(json.dumps({'phase': 'shadow_built', 'stats': stats}, ensure_ascii=False, indent=2))

    if args.switch:
        sw = f"""
        begin;
        alter table if exists {args.backup_table} rename to {args.backup_table.split('.')[-1]}_old;
        alter table {args.prod_table} rename to {args.backup_table.split('.')[-1]};
        alter table {args.shadow_table} rename to {args.prod_table.split('.')[-1]};
        commit;
        """
        run_sql(ref, token, sw)
        print(json.dumps({'phase': 'switched', 'prod_table': args.prod_table, 'backup_table': args.backup_table}, ensure_ascii=False, indent=2))

    return 0


if __name__ == '__main__':
    raise SystemExit(main())
