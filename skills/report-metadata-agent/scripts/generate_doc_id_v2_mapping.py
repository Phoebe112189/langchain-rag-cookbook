#!/usr/bin/env python3
from __future__ import annotations

import argparse
import glob
import json
import os
import subprocess
import sys
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from rag.utils.id_generator import canonicalize_source_path, generate_doc_id_v2


@dataclass
class MapRow:
    embedding_doc_id_legacy: str
    embedding_source_raw: str
    embedding_source_canonical: str
    embedding_basename: str
    chunk_count: int
    metadata_doc_id_legacy: Optional[str]
    metadata_source_canonical: Optional[str]
    doc_id_v2: Optional[str]
    match_mode: str
    confidence: float
    is_ambiguous: bool
    notes: str


def load_env(path: Path) -> Dict[str, str]:
    raw = path.read_text(encoding="utf-8", errors="ignore").replace("\r\n", "\n").replace("\r", "\n")
    d: Dict[str, str] = {}
    for ln in raw.split("\n"):
        s = ln.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        d[k.strip()] = v.strip().strip('"').strip("'")
    return d


def run_sql(project_ref: str, token: str, sql: str) -> Any:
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
        raise RuntimeError(f"curl failed: {res.stderr[:300]}")
    body = res.stdout.strip()
    try:
        return json.loads(body)
    except Exception:
        raise RuntimeError(f"invalid sql response: {body[:300]}")


def sql_quote(v: Any) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def load_metadata_catalog(input_glob: str, project_root: str) -> List[Dict[str, Any]]:
    rows: List[Dict[str, Any]] = []
    for fp in sorted(glob.glob(input_glob)):
        p = Path(fp)
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(obj, list):
            continue
        for r in obj:
            if not isinstance(r, dict):
                continue
            doc_legacy = str(r.get("doc_id", "")).strip() or None
            source_files = r.get("source_files") if isinstance(r.get("source_files"), dict) else {}
            source_md = str(source_files.get("md", "")).strip()
            if not source_md:
                continue
            canonical = canonicalize_source_path(source_md, project_root=project_root)
            basename = os.path.basename(source_md)
            if not canonical:
                continue
            rows.append(
                {
                    "metadata_doc_id_legacy": doc_legacy,
                    "source_md": source_md,
                    "source_canonical": canonical,
                    "basename": basename,
                    "doc_id_v2": generate_doc_id_v2(source_md, project_root=project_root, length=20),
                }
            )
    # de-dup by canonical
    seen: Dict[str, Dict[str, Any]] = {}
    for r in rows:
        k = r["source_canonical"]
        if k not in seen:
            seen[k] = r
    return list(seen.values())


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate doc_id_v2 mapping between embedding metadata and metadata-agent outputs")
    ap.add_argument("--env-file", default=".env")
    ap.add_argument("--project-root", default=str(Path.cwd()))
    ap.add_argument("--metadata-glob", default="documents/processed_metadata/metadata_latest.json")
    ap.add_argument("--extra-metadata-glob", default="documents/processed_metadata_sandbox_v32/metadata_latest.json")
    ap.add_argument("--output-report", default="output/doc_id_v2_mapping_report.json")
    ap.add_argument("--apply", action="store_true", help="Persist mapping rows to public.doc_id_mapping_v2")
    ap.add_argument("--write-back", action="store_true", help="Write doc_id_v2 back to embedding cmetadata for high-confidence rows")
    ap.add_argument("--write-back-threshold", type=float, default=0.95)
    args = ap.parse_args()

    env = load_env(Path(args.env_file))
    project_ref = env.get("SUPABASE_PROJECT_REF", "").strip()
    token = env.get("SUPABASE_MANAGEMENT_TOKEN", "").strip()
    if not project_ref or not token:
        raise SystemExit("Missing SUPABASE_PROJECT_REF or SUPABASE_MANAGEMENT_TOKEN")

    md_rows = load_metadata_catalog(args.metadata_glob, project_root=args.project_root)
    if args.extra_metadata_glob:
        md_rows += load_metadata_catalog(args.extra_metadata_glob, project_root=args.project_root)

    # de-dup metadata by canonical path
    by_canonical: Dict[str, List[Dict[str, Any]]] = {}
    by_basename: Dict[str, List[Dict[str, Any]]] = {}
    by_legacy: Dict[str, List[Dict[str, Any]]] = {}
    for r in md_rows:
        by_canonical.setdefault(r["source_canonical"], []).append(r)
        by_basename.setdefault(r["basename"], []).append(r)
        legacy = str(r.get("metadata_doc_id_legacy") or "").strip()
        if legacy:
            by_legacy.setdefault(legacy, []).append(r)

    emb = run_sql(
        project_ref,
        token,
        """
        select
          coalesce(cmetadata->>'doc_id','') as doc_id_legacy,
          coalesce(cmetadata->>'source_path', cmetadata->>'source','') as source_raw,
          regexp_replace(coalesce(cmetadata->>'source_path', cmetadata->>'source',''), '^.*/', '') as basename,
          count(*) as chunk_count
        from public.langchain_pg_embedding
        group by 1,2,3
        order by chunk_count desc;
        """,
    )

    rows: List[MapRow] = []
    for e in emb:
        doc_legacy = str(e.get("doc_id_legacy") or "").strip()
        source_raw = str(e.get("source_raw") or "").strip()
        basename = str(e.get("basename") or "").strip()
        chunk_count = int(e.get("chunk_count") or 0)
        source_canonical = canonicalize_source_path(source_raw, project_root=args.project_root) if source_raw else ""

        match_mode = "unmatched"
        confidence = 0.0
        ambiguous = False
        notes = ""
        md: Optional[Dict[str, Any]] = None

        cands = by_canonical.get(source_canonical, []) if source_canonical else []
        if len(cands) == 1:
            md = cands[0]
            match_mode, confidence = "path_exact", 1.0
        elif len(cands) > 1:
            ambiguous = True
            match_mode = "path_ambiguous"
            notes = f"multiple metadata rows on canonical path: {len(cands)}"
        else:
            l_cands = by_legacy.get(doc_legacy, []) if doc_legacy else []
            if len(l_cands) == 1:
                md = l_cands[0]
                match_mode, confidence = "legacy_doc_id", 0.9
            elif len(l_cands) > 1:
                ambiguous = True
                match_mode = "legacy_ambiguous"
                notes = f"multiple metadata rows on legacy doc_id: {len(l_cands)}"
            else:
                b_cands = by_basename.get(basename, []) if basename else []
                if len(b_cands) == 1:
                    md = b_cands[0]
                    match_mode, confidence = "basename_unique", 0.75
                elif len(b_cands) > 1:
                    ambiguous = True
                    match_mode = "basename_ambiguous"
                    notes = f"multiple metadata rows on basename: {len(b_cands)}"

        rows.append(
            MapRow(
                embedding_doc_id_legacy=doc_legacy,
                embedding_source_raw=source_raw,
                embedding_source_canonical=source_canonical,
                embedding_basename=basename,
                chunk_count=chunk_count,
                metadata_doc_id_legacy=(md or {}).get("metadata_doc_id_legacy"),
                metadata_source_canonical=(md or {}).get("source_canonical"),
                doc_id_v2=(md or {}).get("doc_id_v2"),
                match_mode=match_mode,
                confidence=confidence,
                is_ambiguous=ambiguous,
                notes=notes,
            )
        )

    total_chunks = sum(r.chunk_count for r in rows)
    mapped_chunks = sum(r.chunk_count for r in rows if r.doc_id_v2)
    high_conf_chunks = sum(r.chunk_count for r in rows if r.doc_id_v2 and r.confidence >= args.write_back_threshold and not r.is_ambiguous)

    report = {
        "summary": {
            "embedding_source_groups": len(rows),
            "total_chunks": total_chunks,
            "mapped_chunks": mapped_chunks,
            "mapped_chunk_rate": round(mapped_chunks / max(total_chunks, 1), 4),
            "high_conf_mapped_chunks": high_conf_chunks,
            "high_conf_chunk_rate": round(high_conf_chunks / max(total_chunks, 1), 4),
            "ambiguous_groups": sum(1 for r in rows if r.is_ambiguous),
            "unmatched_groups": sum(1 for r in rows if not r.doc_id_v2),
        },
        "match_mode_distribution": {},
        "rows": [asdict(r) for r in rows],
    }
    dist: Dict[str, int] = {}
    for r in rows:
        dist[r.match_mode] = dist.get(r.match_mode, 0) + 1
    report["match_mode_distribution"] = dist

    out = Path(args.output_report)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.apply:
        run_sql(
            project_ref,
            token,
            """
            create table if not exists public.doc_id_mapping_v2 (
              id bigserial primary key,
              embedding_doc_id_legacy text,
              embedding_source_raw text,
              embedding_source_canonical text,
              embedding_basename text,
              chunk_count int,
              metadata_doc_id_legacy text,
              metadata_source_canonical text,
              doc_id_v2 text,
              match_mode text,
              confidence double precision,
              is_ambiguous boolean,
              notes text,
              created_at timestamptz default now()
            );
            create index if not exists idx_doc_id_map_v2_doc_id_v2 on public.doc_id_mapping_v2(doc_id_v2);
            create index if not exists idx_doc_id_map_v2_match_mode on public.doc_id_mapping_v2(match_mode);
            """,
        )
        run_sql(project_ref, token, "truncate table public.doc_id_mapping_v2;")

        bs = 200
        for i in range(0, len(rows), bs):
            batch = rows[i : i + bs]
            values = []
            for r in batch:
                values.append(
                    "("
                    + ",".join(
                        [
                            sql_quote(r.embedding_doc_id_legacy),
                            sql_quote(r.embedding_source_raw),
                            sql_quote(r.embedding_source_canonical),
                            sql_quote(r.embedding_basename),
                            sql_quote(r.chunk_count),
                            sql_quote(r.metadata_doc_id_legacy),
                            sql_quote(r.metadata_source_canonical),
                            sql_quote(r.doc_id_v2),
                            sql_quote(r.match_mode),
                            sql_quote(r.confidence),
                            sql_quote(r.is_ambiguous),
                            sql_quote(r.notes),
                        ]
                    )
                    + ")"
                )
            run_sql(
                project_ref,
                token,
                """
                insert into public.doc_id_mapping_v2
                (embedding_doc_id_legacy, embedding_source_raw, embedding_source_canonical, embedding_basename,
                 chunk_count, metadata_doc_id_legacy, metadata_source_canonical, doc_id_v2,
                 match_mode, confidence, is_ambiguous, notes)
                values
                """
                + ",\n".join(values)
                + ";",
            )

        if args.write_back:
            # conservative write-back: high confidence + not ambiguous
            wb = [r for r in rows if r.doc_id_v2 and (r.confidence >= args.write_back_threshold) and (not r.is_ambiguous)]
            for r in wb:
                src = sql_quote(r.embedding_source_raw)
                did = sql_quote(r.doc_id_v2)
                dc = sql_quote(r.embedding_source_canonical)
                run_sql(
                    project_ref,
                    token,
                    f"""
                    update public.langchain_pg_embedding e
                    set cmetadata =
                      jsonb_set(
                        jsonb_set(
                          jsonb_set(coalesce(e.cmetadata, '{{}}'::jsonb), '{{doc_id_v2}}', to_jsonb({did}::text), true),
                          '{{doc_id_version}}', to_jsonb('v2_path_sha256_20'::text), true
                        ),
                        '{{source_path_canonical}}', to_jsonb({dc}::text), true
                      )
                    where coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','') = {src};
                    """,
                )

    print(json.dumps(report["summary"], ensure_ascii=False, indent=2))
    print(json.dumps(report["match_mode_distribution"], ensure_ascii=False, indent=2))
    print(f"report: {args.output_report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
