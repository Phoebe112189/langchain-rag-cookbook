#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import traceback
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from dotenv import load_dotenv

load_dotenv()

try:
    from neo4j import GraphDatabase
except Exception as exc:  # pragma: no cover - optional dependency
    GraphDatabase = None
    _NEO4J_IMPORT_ERROR = exc
else:
    _NEO4J_IMPORT_ERROR = None


def _load_jsonl(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(f"queue not found: {path}")
    records: List[Dict[str, Any]] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            obj = json.loads(line)
            if isinstance(obj, dict):
                records.append(obj)
    return records


def _write_json(path: Path, payload: Dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)


def _write_jsonl(path: Path, records: List[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for rec in records:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def _normalize_rel_type(rel_type: str) -> str:
    rel_type = (rel_type or "RELATED_TO").upper().replace(" ", "_")
    rel_type = re.sub(r"[^A-Z0-9_]+", "_", rel_type)
    rel_type = re.sub(r"_+", "_", rel_type).strip("_")
    return rel_type or "RELATED_TO"


def _safe_label(label: str, default: str = "Entity") -> str:
    normalized = re.sub(r"[^A-Za-z0-9_]+", "_", str(label or "").strip())
    normalized = normalized.strip("_")
    if not normalized:
        return default
    if normalized[0].isdigit():
        normalized = f"_{normalized}"
    return normalized


def _write_entities_relations(session, entities: List[Dict[str, Any]], relations: List[Dict[str, Any]]) -> None:
    for entity in entities or []:
        if not isinstance(entity, dict):
            continue
        session.run(
            "MERGE (e:Entity {name: $name}) "
            "SET e.type = coalesce($type, e.type), e.updated_at = datetime()",
            name=entity.get("name", ""),
            type=entity.get("type", "unknown"),
        )
    for rel in relations or []:
        if not isinstance(rel, dict):
            continue
        source = rel.get("source")
        target = rel.get("target")
        if not source or not target:
            continue
        rel_type = _normalize_rel_type(str(rel.get("type") or "RELATED_TO"))
        props = rel.get("properties", {}) if isinstance(rel.get("properties", {}), dict) else {}
        session.run(
            f"""
            MATCH (s:Entity {{name: $source}}), (t:Entity {{name: $target}})
            MERGE (s)-[r:{rel_type}]->(t)
            SET r += $props
            """,
            source=source,
            target=target,
            props=props,
        )


def _write_operation_record(session, operations: List[Dict[str, Any]]) -> None:
    for op in operations or []:
        if not isinstance(op, dict):
            continue
        op_name = str(op.get("op") or "").strip().lower()
        if op_name == "upsert_node":
            label = _safe_label(str(op.get("label") or "Entity"))
            node_key = str(op.get("key") or "").strip()
            key_field = str(op.get("key_field") or "name").strip()
            properties = op.get("properties") if isinstance(op.get("properties"), dict) else {}
            if not node_key:
                continue
            session.run(
                f"""
                MERGE (n:{label} {{{key_field}: $node_key}})
                SET n += $properties,
                    n.updated_at = datetime()
                """,
                node_key=node_key,
                properties=properties,
            )
            continue

        if op_name == "upsert_edge":
            src = op.get("from") if isinstance(op.get("from"), dict) else {}
            dst = op.get("to") if isinstance(op.get("to"), dict) else {}
            rel_type = _normalize_rel_type(str(op.get("type") or "RELATED_TO"))
            src_label = _safe_label(str(src.get("label") or "Entity"))
            dst_label = _safe_label(str(dst.get("label") or "Entity"))
            src_key_field = str(src.get("key_field") or "name")
            dst_key_field = str(dst.get("key_field") or "name")
            src_key = str(src.get("key") or "").strip()
            dst_key = str(dst.get("key") or "").strip()
            props = op.get("properties") if isinstance(op.get("properties"), dict) else {}
            if not src_key or not dst_key:
                continue
            session.run(
                f"""
                MATCH (s:{src_label} {{{src_key_field}: $src_key}})
                MATCH (t:{dst_label} {{{dst_key_field}: $dst_key}})
                MERGE (s)-[r:{rel_type}]->(t)
                SET r += $props,
                    r.updated_at = datetime()
                """,
                src_key=src_key,
                dst_key=dst_key,
                props=props,
            )
            continue


def _write_hyperedges(session, hyperedge_facts: List[Dict[str, Any]]) -> None:
    if not hyperedge_facts:
        return
    for fact in hyperedge_facts:
        if not isinstance(fact, dict):
            continue
        eid = str(fact.get("eid") or "").strip()
        slot = str(fact.get("slot") or "").strip()
        period = str(fact.get("period") or "").strip()
        if not eid or not slot or not period:
            continue

        uid = str(fact.get("uid") or f"{eid}_{slot}_{period}")
        priority = fact.get("priority", 2)
        confidence = float(fact.get("confidence", 0.8) or 0.8)
        evidence_text = str(fact.get("evidence_text") or "")[:500]
        source_file = str(fact.get("source_file") or "")
        consensus_value = fact.get("consensus_value")
        whisper_value = fact.get("whisper_value")
        actual_value = fact.get("actual_value")
        gap_direction = fact.get("gap_direction")
        gap_magnitude = fact.get("gap_magnitude")
        market_reaction = fact.get("market_reaction")
        source = fact.get("source")
        source_label = fact.get("source_label")
        observation_time = fact.get("observation_time")

        session.run(
            """
            MERGE (he:HyperEdge {uid: $uid})
            SET he.eid = $eid,
                he.slot = $slot,
                he.period = $period,
                he.priority = $priority,
                he.confidence = $confidence,
                he.consensus_value = $consensus_value,
                he.whisper_value = $whisper_value,
                he.actual_value = $actual_value,
                he.gap_direction = $gap_direction,
                he.gap_magnitude = $gap_magnitude,
                he.market_reaction = $market_reaction,
                he.source_file = $source_file,
                he.source = $source,
                he.source_label = $source_label,
                he.observation_time = $observation_time,
                he.updated_at = datetime()
            """,
            uid=uid,
            eid=eid,
            slot=slot,
            period=period,
            priority=priority,
            confidence=confidence,
            consensus_value=consensus_value,
            whisper_value=whisper_value,
            actual_value=actual_value,
            gap_direction=gap_direction,
            gap_magnitude=gap_magnitude,
            market_reaction=market_reaction,
            source_file=source_file,
            source=source,
            source_label=source_label,
            observation_time=observation_time,
        )

        ev_id = str(fact.get("ev_id") or f"ev_{uid}")
        session.run(
            """
            MERGE (ev:Evidence {ev_id: $ev_id})
            SET ev.text = $text,
                ev.source_file = $source_file,
                ev.confidence = $confidence,
                ev.extraction_method = 'hyper_prompt',
                ev.observation_time = $observation_time,
                ev.updated_at = datetime()
            """,
            ev_id=ev_id,
            text=evidence_text,
            source_file=source_file,
            confidence=confidence,
            observation_time=observation_time,
        )

        session.run(
            """
            MATCH (he:HyperEdge {uid: $uid})
            MATCH (ev:Evidence {ev_id: $ev_id})
            MERGE (he)-[:HAS_EVIDENCE {added_at: datetime(), weight: 1.0}]->(ev)
            """,
            uid=uid,
            ev_id=ev_id,
        )


def _apply_single_record(session, record: Dict[str, Any]) -> None:
    record_type = str(record.get("record_type") or "graph_record").strip().lower()
    if record_type == "hyperedge_record":
        _write_hyperedges(session, record.get("hyperedge_facts") or [])
        return
    if record_type == "op_record":
        _write_operation_record(session, record.get("operations") or [])
        return
    _write_entities_relations(
        session,
        record.get("entities") or [],
        record.get("relations") or [],
    )


def apply_queue(
    *,
    queue_path: Path,
    neo4j_uri: str,
    neo4j_user: str,
    neo4j_password: str,
    neo4j_database: Optional[str] = None,
    limit: Optional[int] = None,
    dry_run: bool = False,
    stop_on_error: bool = False,
    audit_output: Optional[Path] = None,
    deadletter_output: Optional[Path] = None,
) -> Dict[str, Any]:
    if GraphDatabase is None:
        raise RuntimeError(f"neo4j driver unavailable: {_NEO4J_IMPORT_ERROR}")

    records = _load_jsonl(queue_path)
    if limit is not None:
        records = records[: max(0, limit)]

    if dry_run:
        summary = {"queue": str(queue_path), "records": len(records), "dry_run": True}
        if audit_output:
            _write_json(audit_output, summary)
        return summary

    auth = (neo4j_user, neo4j_password) if neo4j_password else None
    driver = GraphDatabase.driver(neo4j_uri, auth=auth)
    applied = 0
    failed = 0
    deadletters: List[Dict[str, Any]] = []
    try:
        with driver.session(database=neo4j_database or None) as session:
            for idx, record in enumerate(records, 1):
                try:
                    _apply_single_record(session, record)
                    applied += 1
                except Exception as exc:
                    failed += 1
                    deadletters.append(
                        {
                            "index": idx,
                            "record_type": record.get("record_type"),
                            "error": str(exc),
                            "traceback": traceback.format_exc(limit=2),
                            "record": record,
                        }
                    )
                    if stop_on_error:
                        raise
    finally:
        driver.close()

    summary = {
        "queue": str(queue_path),
        "records_total": len(records),
        "records_applied": applied,
        "records_failed": failed,
        "neo4j_uri": neo4j_uri,
        "neo4j_database": neo4j_database or "default",
    }
    if deadletter_output and deadletters:
        _write_jsonl(deadletter_output, deadletters)
        summary["deadletter_output"] = str(deadletter_output)
    if audit_output:
        _write_json(audit_output, summary)
    return summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Apply graph queue records to local Neo4j")
    parser.add_argument("--queue", required=True, help="JSONL queue with graph_record/hyperedge_record/op_record items")
    parser.add_argument("--neo4j-uri", default=os.getenv("NEO4J_URI", "bolt://localhost:7687"))
    parser.add_argument("--neo4j-user", default=os.getenv("NEO4J_USER", "neo4j"))
    parser.add_argument("--neo4j-password", default=os.getenv("NEO4J_PASSWORD", ""))
    parser.add_argument("--neo4j-database", default=os.getenv("NEO4J_DATABASE") or None)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--stop-on-error", action="store_true")
    parser.add_argument("--audit-output", default=None, help="Optional JSON summary output path")
    parser.add_argument("--deadletter-output", default=None, help="Optional JSONL for failed records")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    summary = apply_queue(
        queue_path=Path(args.queue),
        neo4j_uri=args.neo4j_uri,
        neo4j_user=args.neo4j_user,
        neo4j_password=args.neo4j_password,
        neo4j_database=args.neo4j_database,
        limit=args.limit,
        dry_run=args.dry_run,
        stop_on_error=args.stop_on_error,
        audit_output=Path(args.audit_output) if args.audit_output else None,
        deadletter_output=Path(args.deadletter_output) if args.deadletter_output else None,
    )
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
