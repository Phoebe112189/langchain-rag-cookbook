#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class DocSpec:
    key: str
    discover_contains: List[str]
    source_pattern: str
    expected_publish_date: str
    required_terms: List[str]


DOC_SPECS = [
    DocSpec(
        key="flow_show_long_boom_260108",
        discover_contains=["Flow Show-Long Boom, short Bubble"],
        source_pattern="%Flow Show-Long Boom, short Bubble%",
        expected_publish_date="2026-01-08",
        required_terms=["9.0", "3.3%", "4.3tn", "64.2%"],
    ),
    DocSpec(
        key="flow_show_lame_buck_260327",
        discover_contains=[
            "Flow Show-The Lame Buck 260327",
            "Flow Show - The Lame Buck 260327",
            "Flow Show-The Lame Buck",
            "Flow Show - The Lame Buck",
        ],
        source_pattern="%Lame Buck%",
        expected_publish_date="2026-03-27",
        required_terms=["4.2tn", "63.4%", "7.4", "8.4", "23.6bn"],
    ),
]

REASON_CODES = {
    "NOT_DISCOVERED",
    "PARSE_FAILED",
    "DEDUP_DROPPED",
    "METADATA_REJECTED",
    "EMBED_FAILED",
    "DB_WRITE_FAILED",
    "UNKNOWN_BLOCKER",
}


def load_env() -> None:
    load_dotenv(PROJECT_ROOT / ".env", override=False)
    load_dotenv(override=False)


def normalize_database_url(url: str) -> str:
    if url.startswith("postgresql+psycopg://"):
        return url.replace("postgresql+psycopg://", "postgresql://", 1)
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql://", 1)
    return url


def iso_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def compute_file_hash(path: Path) -> str:
    stat = path.stat()
    key = f"{path.resolve()}|{stat.st_mtime_ns}"
    return hashlib.sha256(key.encode()).hexdigest()[:20]


def discover_doc_path(root: Path, spec: DocSpec) -> Optional[Path]:
    if not root.exists():
        return None
    for p in root.rglob("*.md"):
        text = str(p)
        if any(s in text for s in spec.discover_contains):
            return p
    return None


def load_checkpoint_rows(db_path: Path, file_hash: str) -> List[Dict[str, Any]]:
    if not db_path.exists():
        return []
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        "SELECT stage, status, error_message, completed_at FROM checkpoints WHERE file_hash=?",
        (file_hash,),
    )
    rows = [
        {
            "stage": r[0],
            "status": r[1],
            "error_message": r[2],
            "completed_at": r[3],
        }
        for r in cur.fetchall()
    ]
    conn.close()
    return rows


def load_dead_letters(path: Path) -> List[Dict[str, Any]]:
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return []


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def append_event(fp, run_id: str, doc_key: str, stage: str, status: str, reason_code: str, detail: Dict[str, Any]) -> None:
    rec = {
        "run_id": run_id,
        "timestamp": iso_now(),
        "doc_key": doc_key,
        "stage": stage,
        "status": status,
        "reason_code": reason_code,
        "detail": detail,
    }
    fp.write(json.dumps(rec, ensure_ascii=False) + "\n")
    fp.flush()


def connect_pg(database_url: str):
    return psycopg2.connect(database_url)


def count_db_rows(conn, collection: str, source_pattern: str) -> int:
    with conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute(
            """
            SELECT COUNT(*) AS n
            FROM langchain_pg_embedding e
            JOIN langchain_pg_collection c ON e.collection_id = c.uuid
            WHERE c.name = %s
              AND (e.cmetadata->>'source') ILIKE %s
            """,
            (collection, source_pattern),
        )
        return int(cur.fetchone()["n"])


def fetch_presence_metrics(conn, collection: str, spec: DocSpec, chunk_threshold: int, fact_min_hits: int) -> Dict[str, Any]:
    with conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute(
            """
            SELECT
                COUNT(*) AS total_rows,
                SUM(CASE WHEN (e.cmetadata->>'observation_time') ~ '^[0-9]+$' THEN 1 ELSE 0 END) AS obs_rows,
                SUM(CASE WHEN e.cmetadata->>'publish_date_iso' = %s THEN 1 ELSE 0 END) AS date_match_rows,
                SUM(CASE WHEN COALESCE(e.cmetadata->>'doc_type','') IN ('flow_show','trading_desk','tmtb_wrap') THEN 1 ELSE 0 END) AS doc_type_rows
            FROM langchain_pg_embedding e
            JOIN langchain_pg_collection c ON e.collection_id = c.uuid
            WHERE c.name = %s
              AND (e.cmetadata->>'source') ILIKE %s
            """,
            (spec.expected_publish_date, collection, spec.source_pattern),
        )
        row = cur.fetchone() or {}

        cur.execute(
            """
            SELECT e.document
            FROM langchain_pg_embedding e
            JOIN langchain_pg_collection c ON e.collection_id = c.uuid
            WHERE c.name = %s
              AND (e.cmetadata->>'source') ILIKE %s
            LIMIT 500
            """,
            (collection, spec.source_pattern),
        )
        docs = [str(r["document"] or "") for r in cur.fetchall()]

    all_text = "\n".join(docs).lower()
    matched_terms = [t for t in spec.required_terms if t.lower() in all_text]

    total_rows = int(row.get("total_rows") or 0)
    obs_rows = int(row.get("obs_rows") or 0)
    date_match_rows = int(row.get("date_match_rows") or 0)
    doc_type_rows = int(row.get("doc_type_rows") or 0)
    obs_ratio = (obs_rows / total_rows) if total_rows > 0 else 0.0

    checks = {
        "doc_exists": total_rows > 0,
        "chunk_threshold": total_rows >= chunk_threshold,
        "observation_time_coverage_100": total_rows > 0 and obs_ratio >= 1.0,
        "publish_date_match": date_match_rows > 0,
        "doc_type_valid": doc_type_rows == total_rows and total_rows > 0,
        "required_terms_hits": len(matched_terms) >= fact_min_hits,
    }

    return {
        "doc_key": spec.key,
        "source_pattern": spec.source_pattern,
        "expected_publish_date": spec.expected_publish_date,
        "total_rows": total_rows,
        "obs_rows": obs_rows,
        "obs_ratio": round(obs_ratio, 4),
        "date_match_rows": date_match_rows,
        "doc_type_rows": doc_type_rows,
        "matched_terms": matched_terms,
        "checks": checks,
        "passed": all(checks.values()),
    }


def build_backtrace(
    spec: DocSpec,
    discovered_path: Optional[Path],
    historical_checkpoint_db: Path,
    dead_letters: List[Dict[str, Any]],
    db_rows: int,
) -> Dict[str, Any]:
    stages: List[Dict[str, Any]] = []
    reason_code = "UNKNOWN_BLOCKER"

    if discovered_path is None:
        stages.append({"stage": "source_discover", "status": "failed", "reason_code": "NOT_DISCOVERED"})
        reason_code = "NOT_DISCOVERED"
        return {
            "doc_key": spec.key,
            "discovered_path": None,
            "file_hash": None,
            "stages": stages,
            "reason_code": reason_code,
        }

    file_hash = compute_file_hash(discovered_path)
    stages.append({"stage": "source_discover", "status": "ok", "reason_code": "OK", "file_hash": file_hash})

    # Parse-stage shallow check: file readable/non-empty
    try:
        text = discovered_path.read_text(encoding="utf-8")
        if text.strip():
            stages.append({"stage": "parse", "status": "ok", "reason_code": "OK"})
        else:
            stages.append({"stage": "parse", "status": "failed", "reason_code": "PARSE_FAILED"})
            reason_code = "PARSE_FAILED"
    except Exception as exc:
        stages.append({"stage": "parse", "status": "failed", "reason_code": "PARSE_FAILED", "error": str(exc)})
        reason_code = "PARSE_FAILED"

    cp_rows = load_checkpoint_rows(historical_checkpoint_db, file_hash)
    cp_by_stage = {r["stage"]: r for r in cp_rows}

    # dedup stage is inferred from historical dead letters keywords
    dedup_hit = any("duplicate" in str(x.get("error", "")).lower() and str(x.get("file_hash")) == file_hash for x in dead_letters)
    if dedup_hit:
        stages.append({"stage": "dedup", "status": "failed", "reason_code": "DEDUP_DROPPED"})
        reason_code = "DEDUP_DROPPED"
    else:
        stages.append({"stage": "dedup", "status": "ok", "reason_code": "OK"})

    for stage_name in ["metadata", "embedding", "store"]:
        row = cp_by_stage.get(stage_name)
        if not row:
            stages.append({"stage": stage_name, "status": "unknown", "reason_code": "UNKNOWN_BLOCKER"})
            continue
        if row.get("status") == "completed":
            stages.append({"stage": stage_name, "status": "ok", "reason_code": "OK"})
        else:
            err = str(row.get("error_message") or "")
            if stage_name == "metadata":
                rc = "METADATA_REJECTED"
            elif stage_name == "embedding":
                rc = "EMBED_FAILED"
            elif stage_name == "store":
                rc = "DB_WRITE_FAILED"
            else:
                rc = "UNKNOWN_BLOCKER"
            stages.append({"stage": stage_name, "status": "failed", "reason_code": rc, "error": err})
            reason_code = rc

    if reason_code == "UNKNOWN_BLOCKER":
        if db_rows > 0:
            reason_code = "UNKNOWN_BLOCKER"
        else:
            for r in stages:
                if r["reason_code"] in REASON_CODES and r["reason_code"] != "OK":
                    reason_code = r["reason_code"]
                    break

    return {
        "doc_key": spec.key,
        "discovered_path": str(discovered_path),
        "file_hash": file_hash,
        "stages": stages,
        "reason_code": reason_code,
    }


def write_backtrace_md(path: Path, backtraces: List[Dict[str, Any]]) -> None:
    lines = ["# Flow Show Backtrace Report", ""]
    for b in backtraces:
        lines.append(f"## {b['doc_key']}")
        lines.append(f"- discovered_path: {b.get('discovered_path')}")
        lines.append(f"- file_hash: {b.get('file_hash')}")
        lines.append(f"- reason_code: {b.get('reason_code')}")
        lines.append("- stages:")
        for s in b.get("stages", []):
            lines.append(f"  - {s.get('stage')}: {s.get('status')} ({s.get('reason_code')})")
        lines.append("")
    path.write_text("\n".join(lines), encoding="utf-8")


def run_ingestion(run_id: str, out_dir: Path, checkpoint_db: Path, source_files: List[Path], collection: str) -> Dict[str, Any]:
    temp_source = Path(tempfile.mkdtemp(prefix=f"p0_flowshow_{run_id}_"))
    for f in source_files:
        target = temp_source / f.name
        try:
            target.symlink_to(f)
        except Exception:
            shutil.copy2(f, target)

    cmd = [
        sys.executable,
        "scripts/run_streaming_ingestion.py",
        "--source",
        str(temp_source),
        "--no-summary",
        "--no-graph",
        "--checkpoint-db",
        str(checkpoint_db),
    ]

    env = os.environ.copy()
    env["EMBEDDING_COLLECTION"] = collection

    log_path = out_dir / "ingestion_command.log"
    with log_path.open("w", encoding="utf-8") as lf:
        lf.write("CMD: " + " ".join(cmd) + "\n")
        proc = subprocess.run(
            cmd,
            cwd=str(PROJECT_ROOT),
            env=env,
            stdout=lf,
            stderr=subprocess.STDOUT,
            text=True,
        )

    return {
        "temp_source": str(temp_source),
        "checkpoint_db": str(checkpoint_db),
        "log_path": str(log_path),
        "returncode": proc.returncode,
        "success": proc.returncode == 0,
    }


def write_date_conflict_csv(conn, collection: str, out_path: Path) -> int:
    with conn.cursor(cursor_factory=RealDictCursor) as cur:
        cur.execute(
            """
            SELECT
                e.cmetadata->>'source' AS source,
                e.cmetadata->>'publish_date_iso' AS publish_date_iso,
                e.cmetadata->>'date_parse_source' AS date_parse_source,
                e.cmetadata->>'date_conflict_reason' AS date_conflict_reason
            FROM langchain_pg_embedding e
            JOIN langchain_pg_collection c ON e.collection_id = c.uuid
            WHERE c.name = %s
              AND (
                  (e.cmetadata->>'date_conflict') = 'true'
                  OR NULLIF(e.cmetadata->>'date_conflict_reason','') IS NOT NULL
              )
            """,
            (collection,),
        )
        rows = cur.fetchall()

    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["source", "publish_date_iso", "date_parse_source", "date_conflict_reason"],
        )
        writer.writeheader()
        for r in rows:
            writer.writerow(dict(r))

    return len(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="P0 Flow Show truth repair + auditable re-ingestion")
    parser.add_argument("--collection", default="research-kb")
    parser.add_argument("--documents-root", default="documents/研报")
    parser.add_argument("--audit-root", default="test_outputs/p0_audit")
    parser.add_argument("--historical-checkpoint-db", default=".pipeline_checkpoint.db")
    parser.add_argument("--historical-dead-letters", default=".pipeline_dead_letters.json")
    parser.add_argument("--checkpoint-db", default="/tmp/p0_flowshow_truth_repair_checkpoint.db")
    parser.add_argument("--chunk-threshold", type=int, default=5)
    parser.add_argument("--fact-min-hits", type=int, default=2)
    parser.add_argument("--skip-ingestion", action="store_true")
    args = parser.parse_args()

    load_env()
    database_url = os.getenv("DATABASE_URL", "").strip()
    if not database_url:
        raise SystemExit("DATABASE_URL not set")
    database_url = normalize_database_url(database_url)

    run_id = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    out_dir = PROJECT_ROOT / args.audit_root / run_id
    ensure_dir(out_dir)

    events_fp = (out_dir / "ingestion_audit.jsonl").open("w", encoding="utf-8")

    docs_root = PROJECT_ROOT / args.documents_root
    discovered: Dict[str, Optional[Path]] = {}

    append_event(events_fp, run_id, "_system", "start", "ok", "OK", {"collection": args.collection})

    # Discover + initial backtrace against historical artifacts
    conn = connect_pg(database_url)
    dead_letters = load_dead_letters(PROJECT_ROOT / args.historical_dead_letters)

    backtraces: List[Dict[str, Any]] = []
    source_files_for_ingest: List[Path] = []
    for spec in DOC_SPECS:
        path = discover_doc_path(docs_root, spec)
        discovered[spec.key] = path
        append_event(
            events_fp,
            run_id,
            spec.key,
            "source_discover",
            "ok" if path else "failed",
            "OK" if path else "NOT_DISCOVERED",
            {"path": str(path) if path else None},
        )

        db_rows = count_db_rows(conn, args.collection, spec.source_pattern)
        bt = build_backtrace(
            spec,
            path,
            PROJECT_ROOT / args.historical_checkpoint_db,
            dead_letters,
            db_rows,
        )
        backtraces.append(bt)

        if path is not None:
            source_files_for_ingest.append(path)

    (out_dir / "doc_backtrace_report.json").write_text(
        json.dumps(backtraces, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    write_backtrace_md(out_dir / "doc_backtrace_report.md", backtraces)

    # Force re-ingestion for discovered whitelist docs
    ingest_result = {
        "skipped": bool(args.skip_ingestion),
        "success": False,
        "returncode": None,
    }
    if not args.skip_ingestion and source_files_for_ingest:
        ingest_result = run_ingestion(
            run_id=run_id,
            out_dir=out_dir,
            checkpoint_db=Path(args.checkpoint_db),
            source_files=source_files_for_ingest,
            collection=args.collection,
        )
        append_event(
            events_fp,
            run_id,
            "_system",
            "ingestion",
            "ok" if ingest_result.get("success") else "failed",
            "OK" if ingest_result.get("success") else "UNKNOWN_BLOCKER",
            ingest_result,
        )

    # Presence check
    presence = {
        "run_id": run_id,
        "collection": args.collection,
        "items": [],
    }
    for spec in DOC_SPECS:
        item = fetch_presence_metrics(
            conn,
            args.collection,
            spec,
            chunk_threshold=args.chunk_threshold,
            fact_min_hits=args.fact_min_hits,
        )
        presence["items"].append(item)
        append_event(
            events_fp,
            run_id,
            spec.key,
            "presence_check",
            "ok" if item["passed"] else "failed",
            "OK" if item["passed"] else "UNKNOWN_BLOCKER",
            item,
        )

    presence["passed"] = all(i["passed"] for i in presence["items"])
    (out_dir / "presence_check_report.json").write_text(
        json.dumps(presence, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # Date conflict report
    date_conflict_count = write_date_conflict_csv(conn, args.collection, out_dir / "date_conflict_report.csv")

    failures: List[str] = []
    for bt in backtraces:
        if bt.get("reason_code") in REASON_CODES - {"UNKNOWN_BLOCKER"}:
            if bt.get("reason_code") != "OK":
                failures.append(f"{bt['doc_key']}: {bt['reason_code']}")
    if not presence["passed"]:
        failures.append("presence_check_failed")
    if not args.skip_ingestion and not ingest_result.get("success", False):
        failures.append("ingestion_failed")

    gate = {
        "run_id": run_id,
        "status": "PASS" if not failures else "FAIL",
        "failures": failures,
        "date_conflict_rows": date_conflict_count,
        "artifacts": {
            "ingestion_audit_jsonl": str(out_dir / "ingestion_audit.jsonl"),
            "date_conflict_report_csv": str(out_dir / "date_conflict_report.csv"),
            "doc_backtrace_report_json": str(out_dir / "doc_backtrace_report.json"),
            "doc_backtrace_report_md": str(out_dir / "doc_backtrace_report.md"),
            "presence_check_report_json": str(out_dir / "presence_check_report.json"),
        },
    }

    (out_dir / "p0_gate_result.json").write_text(
        json.dumps(gate, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    append_event(
        events_fp,
        run_id,
        "_system",
        "finish",
        "ok" if gate["status"] == "PASS" else "failed",
        "OK" if gate["status"] == "PASS" else "UNKNOWN_BLOCKER",
        gate,
    )
    events_fp.close()
    conn.close()

    print(json.dumps(gate, ensure_ascii=False, indent=2))
    if gate["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
