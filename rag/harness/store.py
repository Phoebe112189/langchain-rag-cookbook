from __future__ import annotations

import json
import os
import sqlite3
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from .contracts import RunSpec, RunStatus

_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _THIS_DIR.parents[1]
DEFAULT_DB_PATH = str(_PROJECT_ROOT / "agent_harness.db")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def parse_iso(value: str | None) -> Optional[datetime]:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except ValueError:
        return None


class HarnessStore:
    """SQLite control plane for runs + Unified Context Bus metadata."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self.db_path = db_path
        self._conn = sqlite3.connect(db_path)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                task_id TEXT,
                kind TEXT NOT NULL,
                mode TEXT NOT NULL,
                entrypoint TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                workspace_id TEXT NOT NULL,
                input_payload TEXT,
                budget_policy TEXT,
                quality_policy TEXT,
                artifact_policy TEXT,
                resume_policy TEXT,
                priority INTEGER NOT NULL DEFAULT 100,
                lease_owner TEXT,
                started_at TEXT,
                heartbeat_at TEXT,
                finished_at TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                error TEXT
            );

            CREATE TABLE IF NOT EXISTS run_steps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                run_id TEXT NOT NULL,
                step_name TEXT NOT NULL,
                attempt INTEGER NOT NULL DEFAULT 1,
                status TEXT NOT NULL,
                input_ref TEXT,
                output_ref TEXT,
                checkpoint_json TEXT,
                error TEXT,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(run_id, step_name, attempt),
                FOREIGN KEY (run_id) REFERENCES runs(run_id)
            );

            CREATE TABLE IF NOT EXISTS context_sessions (
                session_id TEXT PRIMARY KEY,
                workspace_id TEXT NOT NULL,
                thread_id TEXT,
                task_id TEXT,
                source_app TEXT NOT NULL,
                latest_summary TEXT,
                total_bytes INTEGER NOT NULL DEFAULT 0,
                event_count INTEGER NOT NULL DEFAULT 0,
                last_active_at TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS context_events (
                event_id TEXT PRIMARY KEY,
                workspace_id TEXT NOT NULL,
                session_id TEXT NOT NULL,
                thread_id TEXT,
                task_id TEXT,
                run_id TEXT,
                source_app TEXT NOT NULL,
                event_type TEXT NOT NULL,
                retention_class TEXT NOT NULL,
                ts TEXT NOT NULL,
                content_hash TEXT NOT NULL,
                excerpt TEXT,
                summary TEXT,
                blob_ref TEXT,
                blob_size_bytes INTEGER DEFAULT 0,
                importance INTEGER DEFAULT 0,
                need_raw INTEGER DEFAULT 0,
                meta_json TEXT,
                topic_tags_json TEXT,
                ttl_at TEXT,
                duplicate_count INTEGER NOT NULL DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(content_hash)
            );

            CREATE TABLE IF NOT EXISTS context_links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_id TEXT NOT NULL,
                link_type TEXT NOT NULL,
                link_value TEXT NOT NULL,
                created_at TEXT NOT NULL,
                UNIQUE(event_id, link_type, link_value),
                FOREIGN KEY (event_id) REFERENCES context_events(event_id)
            );

            CREATE TABLE IF NOT EXISTS context_compactions (
                compaction_id TEXT PRIMARY KEY,
                workspace_id TEXT NOT NULL,
                session_id TEXT NOT NULL,
                input_event_ids_json TEXT NOT NULL,
                output_event_id TEXT,
                summary_text TEXT NOT NULL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS context_bootstrap_cache (
                cache_key TEXT PRIMARY KEY,
                workspace_id TEXT NOT NULL,
                task_id TEXT,
                source_app TEXT,
                query TEXT,
                bootstrap_text TEXT NOT NULL,
                created_at TEXT NOT NULL,
                ttl_at TEXT
            );

            CREATE INDEX IF NOT EXISTS idx_runs_status_priority
                ON runs(status, priority, created_at);
            CREATE INDEX IF NOT EXISTS idx_context_events_session_ts
                ON context_events(session_id, ts DESC);
            CREATE INDEX IF NOT EXISTS idx_context_events_workspace_ttl
                ON context_events(workspace_id, ttl_at);
            CREATE INDEX IF NOT EXISTS idx_context_events_type
                ON context_events(event_type, ts DESC);
            CREATE INDEX IF NOT EXISTS idx_context_sessions_workspace
                ON context_sessions(workspace_id, last_active_at DESC);
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def submit_run(self, spec: RunSpec) -> str:
        run_id = uuid.uuid4().hex[:12]
        now = utc_now()
        record = spec.to_record()
        self._conn.execute(
            """
            INSERT INTO runs (
                run_id, task_id, kind, mode, entrypoint, status, workspace_id,
                input_payload, budget_policy, quality_policy, artifact_policy,
                resume_policy, priority, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                run_id,
                record["task_id"],
                record["kind"],
                record["mode"],
                record["entrypoint"],
                RunStatus.PENDING.value,
                record["workspace_id"],
                record["input_payload"],
                record["budget_policy"],
                record["quality_policy"],
                record["artifact_policy"],
                record["resume_policy"],
                record["priority"],
                now,
                now,
            ),
        )
        self._conn.commit()
        return run_id

    def claim_next_run(self, lease_owner: str) -> Optional[Dict[str, Any]]:
        row = self._conn.execute(
            """
            SELECT * FROM runs
            WHERE status IN ('pending', 'paused')
            ORDER BY priority ASC, created_at ASC
            LIMIT 1
            """
        ).fetchone()
        if row is None:
            return None
        now = utc_now()
        self._conn.execute(
            """
            UPDATE runs
            SET status=?, lease_owner=?, started_at=COALESCE(started_at, ?),
                heartbeat_at=?, updated_at=?
            WHERE run_id=?
            """,
            (RunStatus.RUNNING.value, lease_owner, now, now, now, row["run_id"]),
        )
        self._conn.commit()
        return self.get_run(row["run_id"])

    def heartbeat(self, run_id: str) -> None:
        now = utc_now()
        self._conn.execute(
            "UPDATE runs SET heartbeat_at=?, updated_at=? WHERE run_id=?",
            (now, now, run_id),
        )
        self._conn.commit()

    def update_run_status(self, run_id: str, status: RunStatus, error: str | None = None) -> None:
        now = utc_now()
        finished_at = now if status in {RunStatus.COMPLETED, RunStatus.FAILED} else None
        self._conn.execute(
            """
            UPDATE runs
            SET status=?, error=?, finished_at=COALESCE(?, finished_at), updated_at=?
            WHERE run_id=?
            """,
            (status.value, error, finished_at, now, run_id),
        )
        self._conn.commit()

    def record_step(
        self,
        run_id: str,
        step_name: str,
        status: str,
        attempt: int = 1,
        input_ref: str | None = None,
        output_ref: str | None = None,
        checkpoint: Dict[str, Any] | None = None,
        error: str | None = None,
    ) -> None:
        now = utc_now()
        self._conn.execute(
            """
            INSERT INTO run_steps (
                run_id, step_name, attempt, status, input_ref, output_ref,
                checkpoint_json, error, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(run_id, step_name, attempt) DO UPDATE SET
                status=excluded.status,
                input_ref=excluded.input_ref,
                output_ref=excluded.output_ref,
                checkpoint_json=excluded.checkpoint_json,
                error=excluded.error,
                updated_at=excluded.updated_at
            """,
            (
                run_id,
                step_name,
                attempt,
                status,
                input_ref,
                output_ref,
                json.dumps(checkpoint, ensure_ascii=False) if checkpoint else None,
                error,
                now,
                now,
            ),
        )
        self._conn.commit()

    def get_run(self, run_id: str) -> Optional[Dict[str, Any]]:
        row = self._conn.execute("SELECT * FROM runs WHERE run_id=?", (run_id,)).fetchone()
        return dict(row) if row else None

    def list_runs(self, status: str | None = None, limit: int = 50) -> List[Dict[str, Any]]:
        if status:
            rows = self._conn.execute(
                "SELECT * FROM runs WHERE status=? ORDER BY created_at DESC LIMIT ?",
                (status, limit),
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT * FROM runs ORDER BY created_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [dict(row) for row in rows]

    def store_bootstrap_cache(
        self,
        cache_key: str,
        workspace_id: str,
        bootstrap_text: str,
        task_id: str | None = None,
        source_app: str | None = None,
        query: str | None = None,
        ttl_days: int = 7,
    ) -> None:
        now = utc_now()
        ttl_at = (datetime.now(timezone.utc) + timedelta(days=ttl_days)).isoformat()
        self._conn.execute(
            """
            INSERT INTO context_bootstrap_cache (
                cache_key, workspace_id, task_id, source_app, query,
                bootstrap_text, created_at, ttl_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(cache_key) DO UPDATE SET
                bootstrap_text=excluded.bootstrap_text,
                created_at=excluded.created_at,
                ttl_at=excluded.ttl_at
            """,
            (cache_key, workspace_id, task_id, source_app, query, bootstrap_text, now, ttl_at),
        )
        self._conn.commit()

    def get_bootstrap_cache(self, cache_key: str) -> Optional[str]:
        row = self._conn.execute(
            """
            SELECT bootstrap_text, ttl_at
            FROM context_bootstrap_cache
            WHERE cache_key=?
            """,
            (cache_key,),
        ).fetchone()
        if not row:
            return None
        ttl_at = parse_iso(row["ttl_at"])
        if ttl_at and ttl_at < datetime.now(timezone.utc):
            return None
        return str(row["bootstrap_text"])

    def cleanup_bootstrap_cache(self) -> int:
        now = utc_now()
        cur = self._conn.execute(
            "DELETE FROM context_bootstrap_cache WHERE ttl_at IS NOT NULL AND ttl_at < ?",
            (now,),
        )
        self._conn.commit()
        return int(cur.rowcount or 0)

    def workspace_size_bytes(self, workspace_id: str) -> int:
        row = self._conn.execute(
            """
            SELECT COALESCE(SUM(LENGTH(COALESCE(excerpt, ''))), 0) +
                   COALESCE(SUM(blob_size_bytes), 0) +
                   COALESCE(SUM(LENGTH(COALESCE(summary, ''))), 0) AS total
            FROM context_events
            WHERE workspace_id=?
            """,
            (workspace_id,),
        ).fetchone()
        return int(row["total"] or 0) if row else 0

    def expired_event_rows(self) -> List[Dict[str, Any]]:
        now = utc_now()
        rows = self._conn.execute(
            """
            SELECT event_id, blob_ref
            FROM context_events
            WHERE ttl_at IS NOT NULL AND ttl_at < ?
            ORDER BY ttl_at ASC
            """,
            (now,),
        ).fetchall()
        return [dict(row) for row in rows]

    def delete_events(self, event_ids: Iterable[str]) -> int:
        ids = [str(event_id) for event_id in event_ids if str(event_id).strip()]
        if not ids:
            return 0
        placeholders = ",".join(["?"] * len(ids))
        self._conn.execute(f"DELETE FROM context_links WHERE event_id IN ({placeholders})", ids)
        cur = self._conn.execute(f"DELETE FROM context_events WHERE event_id IN ({placeholders})", ids)
        self._conn.commit()
        return int(cur.rowcount or 0)

    def compact_oldest_raw_events(self, workspace_id: str, limit: int = 25) -> List[Dict[str, Any]]:
        rows = self._conn.execute(
            """
            SELECT event_id, blob_ref
            FROM context_events
            WHERE workspace_id=? AND blob_ref IS NOT NULL
            ORDER BY ts ASC
            LIMIT ?
            """,
            (workspace_id, limit),
        ).fetchall()
        return [dict(row) for row in rows]
