#!/usr/bin/env python3
"""
构建 NVDA 中心 100 组图谱到独立 Neo4j 实例（默认 7688）。
"""

from __future__ import annotations

import argparse
import difflib
import json
import logging
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime
from hashlib import md5
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple

from dotenv import load_dotenv
from neo4j import GraphDatabase

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from config.master_entities2 import get_eid_by_text
from scripts.hyperedge_extractor import HyperEdgeExtractor, HyperEdgeStorage

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

NVDA_EID = "NVDA"
NVDA_ALIASES = {"nvda", "nvidia", "英伟达", "英偉達"}


@dataclass
class Edge:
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
    parser = argparse.ArgumentParser(description="Build NVDA-focused graph instance")
    parser.add_argument("--neo4j-uri", default="bolt://127.0.0.1:7688")
    parser.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    parser.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    parser.add_argument("--neo4j-database", default="neo4j")
    parser.add_argument("--create-database-if-missing", action="store_true")

    parser.add_argument("--ref-uri", default="bolt://127.0.0.1:7687")
    parser.add_argument("--ref-user", default=os.getenv("NEO4J_USER", "neo4j"))
    parser.add_argument("--ref-password", default=os.getenv("NEO4J_PASSWORD", ""))
    parser.add_argument("--ref-database", default="neo4j")
    parser.add_argument("--snapshot-out", default="artifacts/neo4j_7687_snapshot.json")

    parser.add_argument("--json-dir", default="documents/processed_metadata")
    parser.add_argument("--md-dir", default="documents/original_md")
    parser.add_argument("--max-groups", type=int, default=100)
    parser.add_argument("--max-hyperedge-docs", type=int, default=20)
    parser.add_argument("--wipe-first", dest="wipe_first", action="store_true", default=True)
    parser.add_argument("--no-wipe-first", dest="wipe_first", action="store_false")
    parser.add_argument("--report-out", default="artifacts/nvda_instance_build_report.json")
    return parser.parse_args()


def normalize_stem(name: str) -> str:
    return re.sub(r"[^a-z0-9\u4e00-\u9fa5]+", "", Path(name).stem.lower())


def sanitize_rel_type(rel_type: str) -> str:
    rel = re.sub(r"[^A-Z0-9_]+", "_", (rel_type or "RELATED_TO").upper().strip())
    rel = re.sub(r"_+", "_", rel).strip("_")
    if not rel:
        rel = "RELATED_TO"
    if rel[0].isdigit():
        rel = f"REL_{rel}"
    return rel


def safe_float(value: object, default: float = 0.0) -> float:
    try:
        if value in (None, ""):
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def to_eid(name: str) -> str:
    mapped = get_eid_by_text(name or "")
    if mapped:
        return mapped
    n = normalize_stem(name or "")
    if not n:
        return "UNKNOWN"
    return f"N_{md5(n.encode('utf-8')).hexdigest()[:8].upper()}"


def is_nvda(text: str) -> bool:
    t = (text or "").strip()
    if not t:
        return False
    if t.upper() == NVDA_EID:
        return True
    mapped = get_eid_by_text(t)
    return mapped == NVDA_EID or t.lower() in NVDA_ALIASES


def iter_json_files(json_dir: Path) -> Iterable[Path]:
    for p in sorted(json_dir.rglob("*.json")):
        if p.is_file():
            yield p


def build_md_index(md_dir: Path) -> Dict[str, List[Path]]:
    out: Dict[str, List[Path]] = defaultdict(list)
    for p in sorted(md_dir.rglob("*.md")):
        if p.is_file():
            out[normalize_stem(p.name)].append(p)
    return out


def find_best_md(json_file: Path, md_index: Dict[str, List[Path]]) -> Optional[Path]:
    k = normalize_stem(json_file.name)
    if k in md_index and md_index[k]:
        return md_index[k][0]
    best: Optional[Path] = None
    score = 0.0
    for stem, paths in md_index.items():
        s = difflib.SequenceMatcher(None, k, stem).ratio()
        if s > score:
            score = s
            best = paths[0]
    return best if score >= 0.6 else None


def parse_edges_from_json(json_path: Path) -> Tuple[List[Dict], List[Edge], bool]:
    try:
        payload = json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        logging.warning("跳过坏 JSON %s: %s", json_path.name, exc)
        return [], [], False

    if isinstance(payload, dict):
        entities = payload.get("entities", []) or []
        relations = payload.get("relations", []) or []
    elif isinstance(payload, list):
        entities = []
        relations = []
        for item in payload:
            if isinstance(item, dict):
                entities.extend(item.get("entities", []) or [])
                relations.extend(item.get("relations", []) or [])
    else:
        return [], [], False
    name_to_eid: Dict[str, str] = {}
    for ent in entities:
        name = str(ent.get("name", "")).strip()
        if not name:
            continue
        eid = to_eid(name)
        name_to_eid[name] = eid
        for alias in ent.get("aliases", []) or []:
            a = str(alias).strip()
            if a:
                name_to_eid[a] = eid

    related = any(is_nvda(k) for k in name_to_eid.keys())
    edges: List[Edge] = []
    for rel in relations:
        s_name = str(rel.get("source", "")).strip()
        t_name = str(rel.get("target", "")).strip()
        if not s_name or not t_name:
            continue
        raw_props = rel.get("properties", {}) or {}
        edge = Edge(
            source_eid=name_to_eid.get(s_name) or to_eid(s_name),
            source_name=s_name,
            target_eid=name_to_eid.get(t_name) or to_eid(t_name),
            target_name=t_name,
            rel_type=sanitize_rel_type(str(rel.get("type", "RELATED_TO"))),
            raw_rel_type=str(rel.get("type", "RELATED_TO")),
            evidence=str(
                rel.get("evidence")
                or raw_props.get("evidence")
                or raw_props.get("evidence_text")
                or ""
            )[:500],
            confidence=safe_float(
                rel.get("confidence")
                or rel.get("confidence_rule")
                or raw_props.get("confidence")
                or raw_props.get("confidence_rule")
                or 0.0
            ),
            source_file=json_path.name,
            year=str(raw_props.get("year", "")),
            value=str(raw_props.get("value", "")),
            logic=str(raw_props.get("logic", "")),
        )
        edges.append(edge)
        if edge.source_eid == NVDA_EID or edge.target_eid == NVDA_EID:
            related = True
    return entities, edges, related


def score_targets(edges: List[Edge], seeds: Set[str]) -> Counter:
    score = Counter()
    rel_div: Dict[str, Set[str]] = defaultdict(set)
    has_ev = Counter()
    for e in edges:
        if e.source_eid in seeds and e.target_eid not in seeds:
            k = e.target_eid
        elif e.target_eid in seeds and e.source_eid not in seeds:
            k = e.source_eid
        else:
            continue
        score[k] += 1
        rel_div[k].add(e.rel_type)
        if e.evidence:
            has_ev[k] += 1
    for k in list(score.keys()):
        score[k] += len(rel_div[k]) * 0.5 + has_ev[k] * 0.2
    return score


def select_groups(all_edges: List[Edge], max_groups: int) -> Tuple[List[str], Dict[str, int]]:
    one = Counter()
    for e in all_edges:
        if e.source_eid == NVDA_EID and e.target_eid != NVDA_EID:
            one[e.target_eid] += 1
        elif e.target_eid == NVDA_EID and e.source_eid != NVDA_EID:
            one[e.source_eid] += 1
    selected: List[str] = []
    hop: Dict[str, int] = {}
    for eid, _ in one.most_common():
        if eid not in hop:
            selected.append(eid)
            hop[eid] = 1
        if len(selected) >= max_groups:
            return selected, hop
    seeds = set(selected) | {NVDA_EID}
    two = score_targets(all_edges, seeds)
    for eid, _ in two.most_common():
        if eid in hop or eid == NVDA_EID:
            continue
        selected.append(eid)
        hop[eid] = 2
        if len(selected) >= max_groups:
            break
    return selected[:max_groups], hop


def filter_edges_for_selected(all_edges: List[Edge], selected: Set[str]) -> List[Edge]:
    keep = selected | {NVDA_EID}
    return [e for e in all_edges if e.source_eid in keep and e.target_eid in keep]


def build_entity_map(entities_payload: List[Dict], selected: Set[str]) -> Dict[str, Dict]:
    out: Dict[str, Dict] = {}
    for ent in entities_payload:
        name = str(ent.get("name", "")).strip()
        if not name:
            continue
        eid = to_eid(name)
        if eid not in selected and eid != NVDA_EID:
            continue
        cur = out.get(eid, {})
        cur["eid"] = eid
        cur["canonical_name"] = cur.get("canonical_name") or name
        cur["type"] = ent.get("type", cur.get("type", "Unknown"))
        aliases = set(cur.get("aliases", []))
        aliases.add(name)
        for a in ent.get("aliases", []) or []:
            a = str(a).strip()
            if a:
                aliases.add(a)
        cur["aliases"] = sorted(aliases)
        out[eid] = cur
    if NVDA_EID not in out:
        out[NVDA_EID] = {
            "eid": NVDA_EID,
            "canonical_name": "英伟达",
            "type": "Company",
            "aliases": ["NVDA", "Nvidia", "英伟达"],
        }
    # 硬保证：所有入选组都必须落地为 Entity（即使源实体清单缺失）
    for eid in sorted(selected):
        if eid not in out:
            out[eid] = {
                "eid": eid,
                "canonical_name": eid,
                "type": "Unknown",
                "aliases": [eid],
            }
    return out


def collect_data(json_dir: Path, md_dir: Path, max_groups: int) -> Dict[str, object]:
    md_index = build_md_index(md_dir)
    entities_all: List[Dict] = []
    edges_all: List[Edge] = []
    related_json: List[Path] = []
    related_md: Set[Path] = set()

    for json_path in iter_json_files(json_dir):
        entities, edges, related = parse_edges_from_json(json_path)
        if not related:
            continue
        entities_all.extend(entities)
        edges_all.extend(edges)
        related_json.append(json_path)
        md_path = find_best_md(json_path, md_index)
        if md_path:
            related_md.add(md_path)

    selected, hop_map = select_groups(edges_all, max_groups=max_groups)
    selected_set = set(selected)
    return {
        "related_json": related_json,
        "related_md": sorted(list(related_md)),
        "selected_targets": selected,
        "hop_map": hop_map,
        "edges": filter_edges_for_selected(edges_all, selected_set),
        "entities": build_entity_map(entities_all, selected_set),
    }


def create_database_if_missing(driver, database: str) -> None:
    if database == "neo4j":
        return
    with driver.session(database="system") as session:
        rows = list(session.run("SHOW DATABASES YIELD name RETURN name"))
        existing = {r["name"] for r in rows}
        if database not in existing:
            session.run(f"CREATE DATABASE `{database}` IF NOT EXISTS")
            logging.info("已创建逻辑数据库: %s", database)


def init_schema(session) -> None:
    session.run("CREATE CONSTRAINT entity_eid_unique IF NOT EXISTS FOR (e:Entity) REQUIRE e.eid IS UNIQUE")
    session.run("CREATE CONSTRAINT hyperedge_uid_unique IF NOT EXISTS FOR (h:HyperEdge) REQUIRE h.uid IS UNIQUE")
    session.run("CREATE CONSTRAINT evidence_ev_id_unique IF NOT EXISTS FOR (ev:Evidence) REQUIRE ev.ev_id IS UNIQUE")
    session.run("CREATE INDEX entity_canonical_name IF NOT EXISTS FOR (e:Entity) ON (e.canonical_name)")
    session.run("CREATE INDEX entity_source_file IF NOT EXISTS FOR (e:Entity) ON (e.source_file)")


def write_graph(driver, database: str, entities: Dict[str, Dict], edges: List[Edge], hop_map: Dict[str, int], wipe_first: bool) -> None:
    with driver.session(database=database) as session:
        if wipe_first:
            session.run("MATCH (n) DETACH DELETE n")
        init_schema(session)
        for eid, ent in entities.items():
            session.run(
                """
                MERGE (e:Entity {eid: $eid})
                ON CREATE SET e.created_at = timestamp()
                SET e.canonical_name = $canonical_name,
                    e.type = $type,
                    e.aliases = $aliases,
                    e.nvda_group = CASE WHEN $nvda_group THEN true ELSE false END,
                    e.nvda_hop = $nvda_hop,
                    e.updated_at = timestamp()
                """,
                eid=eid,
                canonical_name=ent.get("canonical_name", eid),
                type=ent.get("type", "Unknown"),
                aliases=ent.get("aliases", []),
                nvda_group=eid in hop_map,
                nvda_hop=hop_map.get(eid, 0),
            )
        for e in edges:
            props = {
                "evidence": e.evidence or "",
                "confidence": safe_float(e.confidence, 0.0),
                "source_file": e.source_file or "",
                "year": e.year or "",
                "value": e.value or "",
                "logic": e.logic or "",
                "raw_rel_type": e.raw_rel_type or "",
            }
            query = f"""
                MATCH (s:Entity {{eid: $source_eid}})
                MATCH (t:Entity {{eid: $target_eid}})
                MERGE (s)-[r:{e.rel_type}]->(t)
                ON CREATE SET r += $props, r.created_at = timestamp()
                ON MATCH SET r += $props, r.updated_at = timestamp()
            """
            session.run(query, source_eid=e.source_eid, target_eid=e.target_eid, props=props)


def run_hyperedge_pipeline(driver, database: str, md_paths: List[Path], max_docs: int) -> Dict[str, int]:
    extractor = HyperEdgeExtractor(llm=None)
    class _BoundDBDriver:
        def __init__(self, base_driver, db_name: str):
            self._base_driver = base_driver
            self._db_name = db_name

        def session(self, **kwargs):
            kwargs.pop("database", None)
            return self._base_driver.session(database=self._db_name, **kwargs)

    storage = HyperEdgeStorage(driver=_BoundDBDriver(driver, database))
    facts_cnt = 0
    doc_cnt = 0
    for md in md_paths[:max_docs]:
        try:
            text = md.read_text(encoding="utf-8")
        except Exception as exc:
            logging.warning("读取 MD 失败 %s: %s", md.name, exc)
            continue
        facts = extractor.extract_from_text(text=text, entities=[{"name": "NVDA"}], source_file=md.name)
        if not facts:
            continue
        storage.store_hyperedges(facts)
        facts_cnt += len(facts)
        doc_cnt += 1
    with driver.session(database=database) as session:
        linked = session.run(
            """
            MATCH (n:Entity {eid:'NVDA'})
            MATCH (he:HyperEdge {eid:'NVDA'})
            MERGE (n)-[:HAS_HYPEREDGE]->(he)
            RETURN count(he) AS c
            """
        ).single()["c"]
    return {"facts": int(facts_cnt), "docs": int(doc_cnt), "linked_hyperedges": int(linked)}


def db_snapshot(driver, database: str) -> Dict[str, object]:
    with driver.session(database=database) as session:
        nodes = int(session.run("MATCH (n) RETURN count(n) AS c").single()["c"])
        rels = int(session.run("MATCH ()-[r]->() RETURN count(r) AS c").single()["c"])
        dist = [
            {"type": r["rel_type"], "count": int(r["cnt"])}
            for r in session.run(
                "MATCH ()-[r]->() RETURN type(r) AS rel_type, count(r) AS cnt ORDER BY rel_type"
            )
        ]
    payload = {"nodes": nodes, "rels": rels, "rel_type_dist": dist}
    payload["fingerprint"] = md5(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    return payload


def write_json(path: Path, payload: Dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def main() -> int:
    load_dotenv()
    args = parse_args()

    json_dir = Path(args.json_dir)
    md_dir = Path(args.md_dir)
    if not json_dir.exists():
        logging.error("JSON 目录不存在: %s", json_dir)
        return 1
    if not md_dir.exists():
        logging.error("MD 目录不存在: %s", md_dir)
        return 1
    if not args.neo4j_password:
        logging.error("NEO4J 密码为空")
        return 1

    ref_before = None
    ref_after = None
    snapshot_path = Path(args.snapshot_out)
    ref_driver = None
    if args.ref_password:
        try:
            ref_driver = GraphDatabase.driver(args.ref_uri, auth=(args.ref_user, args.ref_password))
            with ref_driver.session(database=args.ref_database) as s:
                s.run("RETURN 1")
            ref_before = db_snapshot(ref_driver, args.ref_database)
        except Exception as exc:
            logging.warning("参考实例快照采集失败: %s", exc)

    data = collect_data(json_dir, md_dir, max_groups=args.max_groups)
    selected = data["selected_targets"]  # type: ignore[assignment]
    if len(selected) < args.max_groups:
        logging.error("硬失败：仅选出 %s 组，低于目标 %s", len(selected), args.max_groups)
        return 1

    driver = GraphDatabase.driver(args.neo4j_uri, auth=(args.neo4j_user, args.neo4j_password))
    with driver.session() as s:
        s.run("RETURN 1")
    if args.create_database_if_missing:
        create_database_if_missing(driver, args.neo4j_database)

    write_graph(
        driver=driver,
        database=args.neo4j_database,
        entities=data["entities"],  # type: ignore[arg-type]
        edges=data["edges"],  # type: ignore[arg-type]
        hop_map=data["hop_map"],  # type: ignore[arg-type]
        wipe_first=args.wipe_first,
    )
    hyper = run_hyperedge_pipeline(
        driver=driver,
        database=args.neo4j_database,
        md_paths=data["related_md"],  # type: ignore[arg-type]
        max_docs=args.max_hyperedge_docs,
    )

    with driver.session(database=args.neo4j_database) as session:
        entity_total = int(session.run("MATCH (e:Entity) RETURN count(e) AS c").single()["c"])
        rel_total = int(session.run("MATCH (:Entity)-[r]->(:Entity) RETURN count(r) AS c").single()["c"])
        groups_total = int(session.run("MATCH (e:Entity {nvda_group:true}) RETURN count(e) AS c").single()["c"])
        missing_schema = int(
            session.run(
                """
                MATCH (:Entity)-[r]->(:Entity)
                WHERE NOT ('evidence' IN keys(r) AND 'confidence' IN keys(r))
                RETURN count(r) AS c
                """
            ).single()["c"]
        )
        missing_source = int(
            session.run(
                """
                MATCH (:Entity)-[r]->(:Entity)
                WHERE NOT 'source_file' IN keys(r)
                RETURN count(r) AS c
                """
            ).single()["c"]
        )

    if ref_driver:
        ref_after = db_snapshot(ref_driver, args.ref_database)
    isolation_unchanged = (
        ref_before is not None
        and ref_after is not None
        and ref_before.get("fingerprint") == ref_after.get("fingerprint")
    )
    snapshot_payload = {
        "captured_at": datetime.now().isoformat(),
        "ref_uri": args.ref_uri,
        "ref_database": args.ref_database,
        "before": ref_before,
        "after": ref_after,
        "unchanged": isolation_unchanged,
    }
    write_json(snapshot_path, snapshot_payload)

    report = {
        "built_at": datetime.now().isoformat(),
        "neo4j_uri": args.neo4j_uri,
        "neo4j_database": args.neo4j_database,
        "summary": {
            "entity_total": entity_total,
            "entity_relation_total": rel_total,
            "nvda_group_total": groups_total,
            "selected_target_total": len(selected),
        },
        "schema_checks": {
            "entity_relation_scope": "(:Entity)-[r]->(:Entity)",
            "missing_evidence_confidence_count": missing_schema,
            "missing_source_file_count": missing_source,
        },
        "hyperedge": hyper,
        "inputs": {
            "related_json_count": len(data["related_json"]),  # type: ignore[arg-type]
            "related_md_count": len(data["related_md"]),  # type: ignore[arg-type]
        },
        "instance_isolation": {
            "snapshot_file": str(snapshot_path),
            "unchanged": isolation_unchanged,
        },
        "sample_selected_targets": list(selected)[:20],
    }
    write_json(Path(args.report_out), report)

    driver.close()
    if ref_driver:
        ref_driver.close()

    if not isolation_unchanged:
        logging.error("硬失败：参考实例（7687）前后快照不一致")
        return 1
    if missing_schema > 0 or missing_source > 0:
        logging.error("硬失败：Entity 关系 schema/source_file 校验未通过")
        return 1
    logging.info("构建成功，报告: %s", args.report_out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
