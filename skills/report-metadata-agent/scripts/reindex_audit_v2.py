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
        k, v = ln.split('=', 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def run_sql(ref: str, token: str, sql: str):
    url = f"https://api.supabase.com/v1/projects/{ref}/database/query"
    payload = json.dumps({'query': sql}, ensure_ascii=False)
    r = subprocess.run([
        'curl', '-sS', '-X', 'POST', url,
        '-H', f'Authorization: Bearer {token}',
        '-H', 'Content-Type: application/json',
        '-d', payload,
    ], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[:300])
    return json.loads(r.stdout)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--env-file', default='.env')
    ap.add_argument('--table', default='public.langchain_pg_embedding_v2_shadow')
    ap.add_argument('--output', default='output/reindex_audit_v2.json')
    args = ap.parse_args()

    env = load_env(Path(args.env_file))
    ref = env.get('SUPABASE_PROJECT_REF', '').strip()
    token = env.get('SUPABASE_MANAGEMENT_TOKEN', '').strip()

    sql = f"""
    select
      count(*) as total,
      count(*) filter (where coalesce(cmetadata->>'doc_id_v2','')<>'') as doc_id_v2_rows,
      count(*) filter (where coalesce(cmetadata->>'observation_time','')<>'') as observation_time_rows,
      count(*) filter (where coalesce(cmetadata->>'publish_date_iso','')<>'') as publish_date_rows,
      count(*) filter (where coalesce(cmetadata->>'chunk_id','')<>'') as chunk_id_rows,
      count(*) filter (where coalesce(cmetadata->>'chunk_type','')<>'') as chunk_type_rows,
      count(*) filter (where coalesce(cmetadata->>'content_hash','')<>'') as content_hash_rows,
      count(*) filter (where coalesce(cmetadata->>'parent_doc_id','')<>'') as parent_doc_id_rows
    from {args.table};
    """
    base = run_sql(ref, token, sql)[0]
    total = int(base['total']) or 1
    audit = {
        'table': args.table,
        'coverage': {
            'doc_id_v2_rate': round(int(base['doc_id_v2_rows']) / total, 4),
            'observation_time_rate': round(int(base['observation_time_rows']) / total, 4),
            'publish_date_rate': round(int(base['publish_date_rows']) / total, 4),
            'chunk_id_rate': round(int(base['chunk_id_rows']) / total, 4),
            'chunk_type_rate': round(int(base['chunk_type_rows']) / total, 4),
            'content_hash_rate': round(int(base['content_hash_rows']) / total, 4),
            'parent_doc_id_rate': round(int(base['parent_doc_id_rows']) / total, 4),
        },
        'raw': base,
    }
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(audit, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(audit, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
