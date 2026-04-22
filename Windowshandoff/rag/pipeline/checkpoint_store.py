"""
Pipeline Checkpoint Store

SQLite-based checkpoint for streaming pipeline resume capability.
Records completion status of each file at each pipeline stage,
enabling restart from the last successful stage after interruption.

Feature flag: STREAMING_PIPELINE_V3
"""
from __future__ import annotations

import logging
import sqlite3
import uuid
from datetime import datetime, timezone
from typing import Dict, List, Optional

logger = logging.getLogger(__name__)

STAGES_ORDER = [
    "file_scan",
    "metadata",
    "chunking",
    "embedding",
    "store",
    "graph_sync",
]


class CheckpointStore:
    """Lightweight SQLite checkpoint store for pipeline resume."""

    def __init__(self, db_path: str = ".pipeline_checkpoint.db"):
        self._db_path = db_path
        self._conn = sqlite3.connect(db_path)
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript("""
            CREATE TABLE IF NOT EXISTS checkpoints (
                file_hash   TEXT NOT NULL,
                stage       TEXT NOT NULL,
                status      TEXT NOT NULL DEFAULT 'pending',
                chunk_count INTEGER DEFAULT 0,
                completed_at TEXT,
                error_message TEXT,
                PRIMARY KEY (file_hash, stage)
            );

            CREATE TABLE IF NOT EXISTS pipeline_runs (
                run_id      TEXT PRIMARY KEY,
                started_at  TEXT NOT NULL,
                finished_at TEXT,
                status      TEXT NOT NULL DEFAULT 'running',
                total_files INTEGER DEFAULT 0,
                stats_json  TEXT
            );

            CREATE INDEX IF NOT EXISTS idx_cp_status
                ON checkpoints(status);
        """)
        self._conn.commit()

    # ── Run management ──────────────────────────────────────

    def start_run(self, total_files: int = 0) -> str:
        run_id = uuid.uuid4().hex[:12]
        now = datetime.now(timezone.utc).isoformat()
        self._conn.execute(
            "INSERT INTO pipeline_runs (run_id, started_at, status, total_files) "
            "VALUES (?, ?, 'running', ?)",
            (run_id, now, total_files),
        )
        self._conn.commit()
        return run_id

    def finish_run(self, run_id: str, stats_json: str = "{}") -> None:
        now = datetime.now(timezone.utc).isoformat()
        self._conn.execute(
            "UPDATE pipeline_runs SET finished_at=?, status='completed', stats_json=? "
            "WHERE run_id=?",
            (now, stats_json, run_id),
        )
        self._conn.commit()

    # ── Checkpoint CRUD ─────────────────────────────────────

    def is_completed(self, file_hash: str, stage: str) -> bool:
        row = self._conn.execute(
            "SELECT status FROM checkpoints WHERE file_hash=? AND stage=?",
            (file_hash, stage),
        ).fetchone()
        return row is not None and row[0] == "completed"

    def mark_completed(
        self, file_hash: str, stage: str, chunk_count: int = 0
    ) -> None:
        now = datetime.now(timezone.utc).isoformat()
        self._conn.execute(
            "INSERT INTO checkpoints (file_hash, stage, status, chunk_count, completed_at) "
            "VALUES (?, ?, 'completed', ?, ?) "
            "ON CONFLICT(file_hash, stage) DO UPDATE SET "
            "status='completed', chunk_count=?, completed_at=?",
            (file_hash, stage, chunk_count, now, chunk_count, now),
        )
        self._conn.commit()

    def mark_failed(
        self, file_hash: str, stage: str, error: str
    ) -> None:
        now = datetime.now(timezone.utc).isoformat()
        self._conn.execute(
            "INSERT INTO checkpoints (file_hash, stage, status, error_message, completed_at) "
            "VALUES (?, ?, 'failed', ?, ?) "
            "ON CONFLICT(file_hash, stage) DO UPDATE SET "
            "status='failed', error_message=?, completed_at=?",
            (file_hash, stage, error, now, error, now),
        )
        self._conn.commit()

    def get_resume_stage(self, file_hash: str) -> Optional[str]:
        """Return the next stage to resume from (first non-completed stage).

        Returns None if all stages are completed.
        """
        completed = set()
        rows = self._conn.execute(
            "SELECT stage FROM checkpoints WHERE file_hash=? AND status='completed'",
            (file_hash,),
        ).fetchall()
        for (stage,) in rows:
            completed.add(stage)

        for stage in STAGES_ORDER:
            if stage not in completed:
                return stage
        return None  # all done

    def get_pending_hashes(self, stage: str) -> List[str]:
        """Return file hashes that have not completed the given stage."""
        rows = self._conn.execute(
            "SELECT DISTINCT file_hash FROM checkpoints "
            "WHERE file_hash NOT IN ("
            "  SELECT file_hash FROM checkpoints WHERE stage=? AND status='completed'"
            ")",
            (stage,),
        ).fetchall()
        return [r[0] for r in rows]

    def get_stats(self) -> Dict[str, int]:
        """Summary counts by status across all stages."""
        rows = self._conn.execute(
            "SELECT status, COUNT(*) FROM checkpoints GROUP BY status"
        ).fetchall()
        return {status: count for status, count in rows}

    def close(self) -> None:
        self._conn.close()
