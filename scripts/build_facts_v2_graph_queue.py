#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _load_json(path: Path) -> Any:
    if not path.exists():
        raise FileNotFoundError(f"path not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def _write_jsonl(path: Path, records: Iterable[Dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


def _load_snapshot_path(manifest: Optional[Path], snapshot: Optional[Path], run_id: Optional[str]) -> Tuple[Path, str]:
    if snapshot:
        return snapshot, run_id or snapshot.stem
    if not manifest:
        raise ValueError("either --manifest or --snapshot is required")
    obj = _load_json(manifest)
    if not isinstance(obj, dict):
        raise ValueError(f"manifest must be a JSON object: {manifest}")
    manifest_run_id = str(obj.get("run_id") or "").strip()
    if run_id and manifest_run_id and run_id != manifest_run_id:
        raise ValueError(f"run_id mismatch: args={run_id} manifest={manifest_run_id}")
    snapshot_path = obj.get("snapshot_path")
    if not snapshot_path:
        raise ValueError(f"manifest missing snapshot_path: {manifest}")
    return Path(snapshot_path), run_id or manifest_run_id


def _stable_hash(*parts: Any) -> str:
    raw = "|".join(str(p or "") for p in parts)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:16]


def _to_neo4j_value(value: Any) -> Any:
    if value is None or isinstance(value, (str, int, float, bool)):
        return value
    if isinstance(value, list):
        if all(x is None or isinstance(x, (str, int, float, bool)) for x in value):
            return [x for x in value if x is not None]
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def _clean_props(props: Dict[str, Any]) -> Dict[str, Any]:
    cleaned: Dict[str, Any] = {}
    for key, value in props.items():
        if value is None:
            continue
        cleaned[key] = _to_neo4j_value(value)
    return cleaned


def _op_node(label: str, key_field: str, key: str, properties: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "op": "upsert_node",
        "label": label,
        "key_field": key_field,
        "key": key,
        "properties": _clean_props(properties),
    }


def _op_edge(
    source_label: str,
    source_key_field: str,
    source_key: str,
    target_label: str,
    target_key_field: str,
    target_key: str,
    rel_type: str,
    properties: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return {
        "op": "upsert_edge",
        "from": {"label": source_label, "key_field": source_key_field, "key": source_key},
        "to": {"label": target_label, "key_field": target_key_field, "key": target_key},
        "type": rel_type,
        "properties": _clean_props(properties or {}),
    }


def _confidence_final(confidence: Any) -> Optional[float]:
    if isinstance(confidence, dict):
        for key in ("final", "calibrated", "raw"):
            value = confidence.get(key)
            if isinstance(value, (int, float)):
                return float(value)
            if isinstance(value, str):
                try:
                    return float(value)
                except ValueError:
                    pass
    if isinstance(confidence, (int, float)):
        return float(confidence)
    return None


def _tickers_from_row(row: Dict[str, Any]) -> Tuple[Optional[str], List[str]]:
    tickers: List[str] = []
    primary = row.get("primary_ticker")
    if isinstance(primary, str) and primary.strip():
        tickers.append(primary)
    raw_tickers = row.get("tickers")
    if isinstance(raw_tickers, list):
        for item in raw_tickers:
            if isinstance(item, str):
                tickers.append(item)
            elif isinstance(item, dict):
                for key in ("ticker", "symbol", "name"):
                    value = item.get(key)
                    if isinstance(value, str) and value.strip():
                        tickers.append(value)
                        break
    normalized: List[str] = []
    seen = set()
    for ticker in tickers:
        t = ticker.strip().upper()
        if not t or t in seen:
            continue
        seen.add(t)
        normalized.append(t)
    primary_norm = primary.strip().upper() if isinstance(primary, str) and primary.strip() else None
    return primary_norm, normalized


def _fact_id(row: Dict[str, Any], fact: Dict[str, Any]) -> str:
    explicit = fact.get("fact_id")
    if isinstance(explicit, str) and explicit.strip():
        return explicit.strip()
    return "fact_" + _stable_hash(
        row.get("doc_id"),
        fact.get("evidence_text") or fact.get("evidence_span"),
        fact.get("canonical_fact_type"),
    )


def _observation_id(row: Dict[str, Any], observation: Dict[str, Any]) -> str:
    explicit = observation.get("observation_id")
    if isinstance(explicit, str) and explicit.strip():
        return explicit.strip()
    return "obs_" + _stable_hash(
        row.get("doc_id"),
        observation.get("evidence_text") or observation.get("evidence_span"),
        observation.get("candidate_type") or observation.get("observation_type"),
    )


def _evidence_text(item: Dict[str, Any], row: Dict[str, Any]) -> str:
    for key in ("evidence_text", "evidence_span", "section_path", "section_heading"):
        value = item.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return str(row.get("title") or row.get("source") or "")


def _report_properties(row: Dict[str, Any], run_id: str) -> Dict[str, Any]:
    return {
        "doc_id": row.get("doc_id"),
        "content_hash": row.get("content_hash"),
        "title": row.get("title"),
        "source_path": row.get("source_path_canonical") or row.get("source"),
        "source": row.get("source"),
        "doc_type": row.get("doc_type"),
        "publish_date_iso": row.get("publish_date_iso"),
        "observation_time": row.get("observation_time"),
        "quality_score": row.get("quality_score"),
        "knowledge_depth": row.get("knowledge_depth"),
        "batch_run_id": run_id,
        "primary_ticker": row.get("primary_ticker"),
    }


def build_row_record(row: Dict[str, Any], run_id: str) -> Tuple[Optional[Dict[str, Any]], Dict[str, int]]:
    stats = {
        "reports": 0,
        "facts": 0,
        "observations": 0,
        "evidence_nodes": 0,
        "ticker_entities": 0,
        "skipped_facts_non_dict": 0,
        "skipped_observations_non_dict": 0,
        "skipped_missing_doc_id": 0,
        "low_confidence_facts": 0,
    }
    doc_id = row.get("doc_id")
    if not isinstance(doc_id, str) or not doc_id.strip():
        stats["skipped_missing_doc_id"] += 1
        return None, stats
    doc_id = doc_id.strip()
    source_path = row.get("source_path_canonical") or row.get("source")
    primary_ticker, trusted_tickers = _tickers_from_row(row)
    trusted_set = set(trusted_tickers)

    operations: List[Dict[str, Any]] = []
    operations.append(_op_node("Report", "doc_id", doc_id, _report_properties(row, run_id)))
    stats["reports"] += 1

    for ticker in trusted_tickers:
        operations.append(_op_node("Entity", "name", ticker, {"name": ticker, "type": "ticker"}))
        operations.append(
            _op_edge(
                "Report",
                "doc_id",
                doc_id,
                "Entity",
                "name",
                ticker,
                "MENTIONS_TICKER",
                {"batch_run_id": run_id},
            )
        )
        if primary_ticker and ticker == primary_ticker:
            operations.append(
                _op_edge(
                    "Report",
                    "doc_id",
                    doc_id,
                    "Entity",
                    "name",
                    ticker,
                    "PRIMARY_TICKER",
                    {"batch_run_id": run_id},
                )
            )
        stats["ticker_entities"] += 1

    facts = row.get("facts_v2") if isinstance(row.get("facts_v2"), list) else []
    for fact in facts:
        if not isinstance(fact, dict):
            stats["skipped_facts_non_dict"] += 1
            continue
        fid = _fact_id(row, fact)
        fact_uid = f"{run_id}:{doc_id}:{fid}"
        confidence = _confidence_final(fact.get("confidence"))
        if confidence is not None and confidence < 0.5:
            stats["low_confidence_facts"] += 1
        fact_props = {
            "fact_uid": fact_uid,
            "fact_id": fid,
            "doc_id": doc_id,
            "content_hash": row.get("content_hash"),
            "batch_run_id": run_id,
            "canonical_fact_type": fact.get("canonical_fact_type"),
            "raw_type": fact.get("raw_type"),
            "value": fact.get("value"),
            "numeric_value": fact.get("numeric_value"),
            "unit": fact.get("unit"),
            "currency": fact.get("currency"),
            "period": fact.get("period"),
            "is_forecast": fact.get("is_forecast"),
            "confidence_final": confidence,
            "section_path": fact.get("section_path"),
            "section_heading": fact.get("section_heading"),
            "subject_raw": fact.get("subject"),
            "object_raw": fact.get("object"),
        }
        evidence_uid = f"{fact_uid}:evidence"
        evidence_props = {
            "evidence_uid": evidence_uid,
            "evidence_text": _evidence_text(fact, row),
            "evidence_span": fact.get("evidence_span"),
            "source_path": source_path,
            "doc_id": doc_id,
            "content_hash": row.get("content_hash"),
            "batch_run_id": run_id,
        }
        operations.append(_op_node("Fact", "fact_uid", fact_uid, fact_props))
        operations.append(_op_node("Evidence", "evidence_uid", evidence_uid, evidence_props))
        operations.append(_op_edge("Report", "doc_id", doc_id, "Fact", "fact_uid", fact_uid, "HAS_FACT", {"batch_run_id": run_id}))
        operations.append(_op_edge("Fact", "fact_uid", fact_uid, "Evidence", "evidence_uid", evidence_uid, "HAS_EVIDENCE", {"batch_run_id": run_id}))
        subject = str(fact.get("subject") or "").strip().upper()
        if subject and subject in trusted_set:
            operations.append(_op_edge("Fact", "fact_uid", fact_uid, "Entity", "name", subject, "ABOUT_ENTITY", {"batch_run_id": run_id}))
        stats["facts"] += 1
        stats["evidence_nodes"] += 1

    observations = row.get("observations_v2") if isinstance(row.get("observations_v2"), list) else []
    for observation in observations:
        if not isinstance(observation, dict):
            stats["skipped_observations_non_dict"] += 1
            continue
        oid = _observation_id(row, observation)
        observation_uid = f"{run_id}:{doc_id}:{oid}"
        evidence_uid = f"{observation_uid}:evidence"
        observation_props = {
            "observation_uid": observation_uid,
            "observation_id": oid,
            "doc_id": doc_id,
            "content_hash": row.get("content_hash"),
            "batch_run_id": run_id,
            "candidate_type": observation.get("candidate_type"),
            "observation_type": observation.get("observation_type"),
            "reason": observation.get("reason"),
            "subject_hint": observation.get("subject_hint"),
            "section_path": observation.get("section_path"),
            "section_heading": observation.get("section_heading"),
        }
        evidence_props = {
            "evidence_uid": evidence_uid,
            "evidence_text": _evidence_text(observation, row),
            "evidence_span": observation.get("evidence_span"),
            "source_path": source_path,
            "doc_id": doc_id,
            "content_hash": row.get("content_hash"),
            "batch_run_id": run_id,
        }
        operations.append(_op_node("Observation", "observation_uid", observation_uid, observation_props))
        operations.append(_op_node("Evidence", "evidence_uid", evidence_uid, evidence_props))
        operations.append(_op_edge("Report", "doc_id", doc_id, "Observation", "observation_uid", observation_uid, "HAS_OBSERVATION", {"batch_run_id": run_id}))
        operations.append(_op_edge("Observation", "observation_uid", observation_uid, "Evidence", "evidence_uid", evidence_uid, "HAS_EVIDENCE", {"batch_run_id": run_id}))
        stats["observations"] += 1
        stats["evidence_nodes"] += 1

    return {
        "record_type": "op_record",
        "run_id": run_id,
        "source_file": source_path,
        "doc_id": doc_id,
        "operations": operations,
    }, stats


def _merge_stats(total: Dict[str, int], delta: Dict[str, int]) -> None:
    for key, value in delta.items():
        total[key] = total.get(key, 0) + int(value)


def build_queue(rows: List[Dict[str, Any]], run_id: str) -> Tuple[List[Dict[str, Any]], Dict[str, int]]:
    summary: Dict[str, int] = {
        "rows_total": len(rows),
        "rows_ok": 0,
        "records": 0,
        "reports": 0,
        "facts": 0,
        "observations": 0,
        "evidence_nodes": 0,
        "ticker_entities": 0,
        "skipped_rows_non_ok": 0,
        "skipped_facts_non_dict": 0,
        "skipped_observations_non_dict": 0,
        "skipped_missing_doc_id": 0,
        "low_confidence_facts": 0,
    }
    records: List[Dict[str, Any]] = []
    for row in rows:
        if not isinstance(row, dict) or row.get("status") != "ok":
            summary["skipped_rows_non_ok"] += 1
            continue
        summary["rows_ok"] += 1
        record, stats = build_row_record(row, run_id)
        _merge_stats(summary, stats)
        if record:
            records.append(record)
            summary["records"] += 1
    return records, summary


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Build graph op queue from facts_v2/observations_v2 metadata snapshots")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--manifest", type=Path, help="Metadata run manifest with snapshot_path")
    source.add_argument("--snapshot", type=Path, help="Metadata snapshot JSON")
    parser.add_argument("--run-id", required=False, help="Expected run id; defaults to manifest run_id or snapshot stem")
    parser.add_argument("--output", type=Path, default=Path("test_outputs/graph_queue/facts_v2_graph_queue.jsonl"))
    parser.add_argument("--summary-output", type=Path, default=None)
    parser.add_argument("--dry-run", action="store_true", help="Only print summary; do not write queue")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    snapshot_path, run_id = _load_snapshot_path(args.manifest, args.snapshot, args.run_id)
    if not run_id:
        raise ValueError("--run-id is required when it cannot be inferred")
    payload = _load_json(snapshot_path)
    if not isinstance(payload, list):
        raise ValueError(f"snapshot must be a JSON list: {snapshot_path}")
    records, summary = build_queue(payload, run_id)
    summary = {
        **summary,
        "run_id": run_id,
        "snapshot_path": str(snapshot_path),
        "output": str(args.output),
        "dry_run": bool(args.dry_run),
    }
    if not args.dry_run:
        _write_jsonl(args.output, records)
    if args.summary_output:
        args.summary_output.parent.mkdir(parents=True, exist_ok=True)
        args.summary_output.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
