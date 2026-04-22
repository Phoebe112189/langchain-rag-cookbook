#!/usr/bin/env python3
"""
NVDA scope 专项修复：
1) 关系证据抽取/补齐（Neo4j Entity-Entity 关系）
2) 图命中 -> PGVector 回表对齐（cmetadata.eid/entities/entity_eids 标准化）
"""

from __future__ import annotations

import argparse
import difflib
import json
import os
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Tuple

import psycopg2
from dotenv import load_dotenv
from neo4j import GraphDatabase
from psycopg2.extras import RealDictCursor

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config.master_entities2 import get_eid_by_text


NVDA_EID = "NVDA"
NVDA_ALIASES = {"nvda", "nvidia", "英伟达", "英偉達"}


@dataclass
class RelationFix:
    source_eid: str
    source_name: str
    target_eid: str
    target_name: str
    rel_type: str
    raw_rel_type: str
    evidence: str
    confidence: float
    source_file: str
    year: str
    value: str
    logic: str


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Repair NVDA scope graph evidence and PG metadata alignment")
    p.add_argument("--json-dir", default="documents/processed_metadata")
    p.add_argument("--md-dir", default="documents/original_md")
    p.add_argument("--neo4j-uri", default=None)
    p.add_argument("--neo4j-user", default=None)
    p.add_argument("--neo4j-password", default=None)
    p.add_argument("--neo4j-database", default=None)
    p.add_argument("--database-url", default=None)
    p.add_argument("--report-json", default="artifacts/nvda_scope_repair_report.json")
    return p.parse_args()


def normalize_database_url(url: str) -> str:
    if url.startswith("postgresql+psycopg://"):
        return url.replace("postgresql+psycopg://", "postgresql://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    return url


def canonicalize_eid(text: str) -> str:
    raw = str(text or "").strip()
    if not raw:
        return ""
    mapped = get_eid_by_text(raw)
    if mapped:
        return mapped
    token = raw.upper().split("_ALT", 1)[0]
    if token.endswith("_US") and len(token) > 3:
        token = token[:-3]
    return token


def sanitize_rel_type(text: str) -> str:
    t = re.sub(r"[^A-Z0-9_]+", "_", str(text or "RELATED_TO").upper())
    t = re.sub(r"_+", "_", t).strip("_")
    if not t:
        t = "RELATED_TO"
    if t[0].isdigit():
        t = f"REL_{t}"
    return t


def safe_float(v: object, default: float = 0.0) -> float:
    try:
        if v in (None, ""):
            return default
        return float(v)
    except Exception:
        return default


def normalize_stem(name: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fa5]+", "", Path(name).stem.lower())


def iter_json_files(root: Path) -> Iterable[Path]:
    for p in sorted(root.rglob("*.json")):
        if p.is_file():
            yield p


def build_md_index(md_dir: Path) -> Dict[str, List[Path]]:
    out: Dict[str, List[Path]] = {}
    for p in sorted(md_dir.rglob("*.md")):
        if p.is_file():
            out.setdefault(normalize_stem(p.name), []).append(p)
    return out


def find_best_md(json_file: Path, md_index: Dict[str, List[Path]]) -> Optional[Path]:
    key = normalize_stem(json_file.name)
    if key in md_index and md_index[key]:
        return md_index[key][0]
    best: Optional[Path] = None
    best_score = 0.0
    for stem, paths in md_index.items():
        score = difflib.SequenceMatcher(None, key, stem).ratio()
        if score > best_score:
            best_score = score
            best = paths[0]
    return best if best_score >= 0.6 else None


def is_nvda_related(entities: List[dict], relations: List[dict]) -> bool:
    for ent in entities:
        name = str(ent.get("name", "")).strip()
        if canonicalize_eid(name) == NVDA_EID or name.lower() in NVDA_ALIASES:
            return True
    for rel in relations:
        if canonicalize_eid(str(rel.get("source", ""))) == NVDA_EID:
            return True
        if canonicalize_eid(str(rel.get("target", ""))) == NVDA_EID:
            return True
    return False


def build_name_to_eid(entities: List[dict]) -> Dict[str, str]:
    out: Dict[str, str] = {}
    for ent in entities:
        if not isinstance(ent, dict):
            continue
        name = str(ent.get("name", "")).strip()
        if not name:
            continue
        eid = canonicalize_eid(name)
        if not eid:
            continue
        out[name] = eid
        for alias in ent.get("aliases", []) or []:
            a = str(alias).strip()
            if a:
                out[a] = eid
    return out


def extract_evidence(rel: dict, md_text: str) -> str:
    props = rel.get("properties", {}) or {}
    ev = rel.get("evidence") or props.get("evidence") or props.get("evidence_text")
    if str(ev or "").strip():
        return str(ev).strip()[:500]

    src = str(rel.get("source", "")).strip()
    tgt = str(rel.get("target", "")).strip()
    if md_text and src and tgt:
        src_l = src.lower()
        tgt_l = tgt.lower()
        sentences = [x.strip() for x in re.split(r"[\n。！？!?]", md_text) if x.strip()]
        for sent in sentences:
            low = sent.lower()
            if src_l in low and tgt_l in low:
                return sent[:500]

    logic = str(props.get("logic", "")).strip()
    value = str(props.get("value", "")).strip()
    if logic and value:
        return f"{logic} {value}"[:500]
    if logic:
        return logic[:500]

    rel_t = sanitize_rel_type(str(rel.get("type", "RELATED_TO")))
    return f"{src} {rel_t} {tgt}".strip()[:500]


def parse_json_payload(json_path: Path, md_text: str) -> Tuple[List[str], List[RelationFix]]:
    try:
        payload = json.loads(json_path.read_text(encoding="utf-8"))
    except Exception:
        return [], []

    if isinstance(payload, dict):
        entities = payload.get("entities", []) or []
        relations = payload.get("relations", []) or []
    elif isinstance(payload, list):
        entities, relations = [], []
        for item in payload:
            if isinstance(item, dict):
                entities.extend(item.get("entities", []) or [])
                relations.extend(item.get("relations", []) or [])
    else:
        return [], []

    if not is_nvda_related(entities, relations):
        return [], []

    name_to_eid = build_name_to_eid(entities)
    eids = sorted({eid for eid in name_to_eid.values() if eid})

    rels: List[RelationFix] = []
    for rel in relations:
        src_name = str(rel.get("source", "")).strip()
        tgt_name = str(rel.get("target", "")).strip()
        if not src_name or not tgt_name:
            continue
        src_eid = name_to_eid.get(src_name) or canonicalize_eid(src_name)
        tgt_eid = name_to_eid.get(tgt_name) or canonicalize_eid(tgt_name)
        if not src_eid or not tgt_eid:
            continue
        props = rel.get("properties", {}) or {}
        rels.append(
            RelationFix(
                source_eid=src_eid,
                source_name=src_name,
                target_eid=tgt_eid,
                target_name=tgt_name,
                rel_type=sanitize_rel_type(str(rel.get("type", "RELATED_TO"))),
                raw_rel_type=str(rel.get("type", "RELATED_TO")),
                evidence=extract_evidence(rel, md_text),
                confidence=safe_float(
                    rel.get("confidence")
                    or rel.get("confidence_rule")
                    or props.get("confidence")
                    or props.get("confidence_rule")
                    or 0.0
                ),
                source_file=json_path.name,
                year=str(props.get("year", "")),
                value=str(props.get("value", "")),
                logic=str(props.get("logic", "")),
            )
        )
    return eids, rels


def upsert_graph(driver, database: str, fixes: List[RelationFix]) -> int:
    written = 0
    with driver.session(database=database) as session:
        for f in fixes:
            session.run(
                """
                MERGE (s:Entity {eid: $source_eid})
                ON CREATE SET s.canonical_name = $source_name, s.created_at = timestamp()
                ON MATCH SET s.canonical_name = coalesce(s.canonical_name, $source_name), s.updated_at = timestamp()
                MERGE (t:Entity {eid: $target_eid})
                ON CREATE SET t.canonical_name = $target_name, t.created_at = timestamp()
                ON MATCH SET t.canonical_name = coalesce(t.canonical_name, $target_name), t.updated_at = timestamp()
                """,
                source_eid=f.source_eid,
                source_name=f.source_name,
                target_eid=f.target_eid,
                target_name=f.target_name,
            )
            session.run(
                f"""
                MATCH (s:Entity {{eid: $source_eid}}), (t:Entity {{eid: $target_eid}})
                MERGE (s)-[r:{f.rel_type}]->(t)
                ON CREATE SET r.created_at = timestamp()
                ON MATCH SET r.updated_at = timestamp()
                SET r.evidence = $evidence,
                    r.confidence = $confidence,
                    r.source_file = $source_file,
                    r.raw_rel_type = $raw_rel_type,
                    r.year = $year,
                    r.value = $value,
                    r.logic = $logic
                """,
                source_eid=f.source_eid,
                target_eid=f.target_eid,
                evidence=f.evidence,
                confidence=f.confidence,
                source_file=f.source_file,
                raw_rel_type=f.raw_rel_type,
                year=f.year,
                value=f.value,
                logic=f.logic,
            )
            written += 1
    return written


def backfill_pg(cur, conn, md_filename: str, json_filename: str, eids: List[str]) -> int:
    if not eids:
        return 0
    primary = NVDA_EID if NVDA_EID in eids else eids[0]
    payload = {
        "eid": primary,
        "primary_eid": primary,
        "entity_eids": eids,
        "entities": ",".join(eids),
        "source_file": json_filename,
    }
    cur.execute(
        """
        UPDATE langchain_pg_embedding
        SET cmetadata = cmetadata || %s::jsonb
        WHERE cmetadata->>'source' LIKE %s
        """,
        (json.dumps(payload, ensure_ascii=False), f"%{md_filename}%"),
    )
    conn.commit()
    return cur.rowcount


def verify_graph_schema(driver, database: str) -> dict:
    with driver.session(database=database) as session:
        missing = session.run(
            """
            MATCH (:Entity)-[r]->(:Entity)
            WHERE NOT ('evidence' IN keys(r) AND 'confidence' IN keys(r) AND 'source_file' IN keys(r))
            RETURN type(r) AS rel_type, count(r) AS cnt
            ORDER BY cnt DESC
            """
        ).data()
        empty_ev = session.run(
            """
            MATCH (:Entity)-[r]->(:Entity)
            WHERE trim(coalesce(r.evidence, '')) = ''
            RETURN count(r) AS cnt
            """
        ).single()["cnt"]
        nvda_rel = session.run(
            """
            MATCH (:Entity {eid:'NVDA'})-[r]-(:Entity)
            RETURN count(r) AS cnt
            """
        ).single()["cnt"]
    return {
        "missing_required_keys": missing,
        "empty_evidence_count": empty_ev,
        "nvda_relation_count": nvda_rel,
    }


def main() -> int:
    load_dotenv()
    args = parse_args()

    args.neo4j_uri = args.neo4j_uri or os.getenv("NEO4J_URI", "neo4j://127.0.0.1:7687")
    args.neo4j_user = args.neo4j_user or os.getenv("NEO4J_USER", "neo4j")
    args.neo4j_password = args.neo4j_password or os.getenv("NEO4J_PASSWORD", "")
    args.neo4j_database = args.neo4j_database or os.getenv("NEO4J_DATABASE", "nvda")
    args.database_url = args.database_url or os.getenv("DATABASE_URL", "")

    if not args.database_url:
        raise SystemExit("DATABASE_URL is empty")
    if not args.neo4j_password:
        raise SystemExit("NEO4J_PASSWORD is empty")

    pg_conn = psycopg2.connect(normalize_database_url(args.database_url))
    pg_cur = pg_conn.cursor(cursor_factory=RealDictCursor)

    neo_driver = GraphDatabase.driver(
        args.neo4j_uri,
        auth=(args.neo4j_user, args.neo4j_password),
    )

    json_dir = Path(args.json_dir)
    md_index = build_md_index(Path(args.md_dir))

    files_scanned = 0
    nvda_files = 0
    relations_written = 0
    pg_rows_updated = 0
    samples = []

    for json_path in iter_json_files(json_dir):
        files_scanned += 1
        md_path = find_best_md(json_path, md_index)
        md_text = ""
        if md_path and md_path.exists():
            md_text = md_path.read_text(encoding="utf-8", errors="ignore")

        eids, fixes = parse_json_payload(json_path, md_text)
        if not fixes:
            continue
        nvda_files += 1

        relations_written += upsert_graph(neo_driver, args.neo4j_database, fixes)

        md_filename = md_path.name if md_path else json_path.name.replace(".json", ".md")
        pg_rows_updated += backfill_pg(pg_cur, pg_conn, md_filename, json_path.name, eids)

        if len(samples) < 20:
            samples.append(
                {
                    "json": json_path.name,
                    "md": md_filename,
                    "entity_eids": eids,
                    "relation_count": len(fixes),
                }
            )

    schema = verify_graph_schema(neo_driver, args.neo4j_database)

    report = {
        "json_dir": str(json_dir),
        "md_dir": str(args.md_dir),
        "neo4j_uri": args.neo4j_uri,
        "neo4j_database": args.neo4j_database,
        "files_scanned": files_scanned,
        "nvda_files": nvda_files,
        "relations_written": relations_written,
        "pg_rows_updated": pg_rows_updated,
        "schema_check": schema,
        "samples": samples,
    }

    out = Path(args.report_json)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    pg_cur.close()
    pg_conn.close()
    neo_driver.close()

    print(json.dumps(report, ensure_ascii=False, indent=2))
    print(f"report: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
