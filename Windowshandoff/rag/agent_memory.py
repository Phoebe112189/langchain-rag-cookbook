"""
Agent Memory Store

SQLite-based persistent memory for cross-session agent context.
Stores decision journals, evaluation run summaries, task checkpoints,
and project key-value facts. Enables session briefings that eliminate
the need to re-paste context across Claude/Codex sessions.

Pattern: follows rag/pipeline/checkpoint_store.py (WAL mode, _init_schema, typed methods).
"""
from __future__ import annotations

import json
import logging
import os
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)

VALID_CATEGORIES = {
    "architecture",
    "eval",
    "bug_fix",
    "experiment",
    "config",
    "observation",
}
VALID_OUTCOMES = {"success", "failure", "partial", "pending", None}
VALID_TASK_STATUSES = {"in_progress", "completed", "blocked", "abandoned"}

# Project root detection: walk up from this file to find langgraph.json
_THIS_DIR = Path(__file__).resolve().parent
_PROJECT_ROOT = _THIS_DIR.parent
DEFAULT_DB_PATH = str(_PROJECT_ROOT / "agent_memory.db")


class AgentMemoryStore:
    """Cross-session agent memory backed by SQLite."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH):
        self._db_path = db_path
        self._conn = sqlite3.connect(db_path)
        self._conn.execute("PRAGMA journal_mode=WAL")
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self) -> None:
        self._conn.executescript("""
            CREATE TABLE IF NOT EXISTS decision_journal (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp   TEXT NOT NULL,
                session_id  TEXT NOT NULL,
                category    TEXT NOT NULL,
                title       TEXT NOT NULL,
                body        TEXT NOT NULL,
                outcome     TEXT,
                tags        TEXT,
                refs        TEXT,
                parent_id   INTEGER,
                FOREIGN KEY (parent_id) REFERENCES decision_journal(id)
            );

            CREATE TABLE IF NOT EXISTS eval_runs (
                id                    INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp             TEXT NOT NULL,
                run_label             TEXT,
                source_file           TEXT,
                total_tests           INTEGER NOT NULL,
                avg_faithfulness      REAL,
                avg_context_recall    REAL,
                avg_context_precision REAL,
                avg_answer_relevancy  REAL,
                avg_entity_match      REAL,
                config_snapshot       TEXT,
                notes                 TEXT,
                UNIQUE(source_file)
            );

            CREATE TABLE IF NOT EXISTS task_checkpoints (
                task_id           TEXT PRIMARY KEY,
                status            TEXT NOT NULL DEFAULT 'in_progress',
                created_at        TEXT NOT NULL,
                updated_at        TEXT NOT NULL,
                description       TEXT NOT NULL,
                current_step      TEXT,
                next_actions      TEXT,
                blockers          TEXT,
                related_decisions TEXT,
                context_snapshot  TEXT
            );

            CREATE TABLE IF NOT EXISTS project_kv (
                key         TEXT PRIMARY KEY,
                value       TEXT NOT NULL,
                updated_at  TEXT NOT NULL,
                category    TEXT DEFAULT 'general'
            );

            CREATE INDEX IF NOT EXISTS idx_dj_category
                ON decision_journal(category);
            CREATE INDEX IF NOT EXISTS idx_dj_timestamp
                ON decision_journal(timestamp);
            CREATE INDEX IF NOT EXISTS idx_eval_timestamp
                ON eval_runs(timestamp);
            CREATE INDEX IF NOT EXISTS idx_task_status
                ON task_checkpoints(status);
        """)
        self._conn.commit()

    # ── Helpers ─────────────────────────────────────────────

    @staticmethod
    def _now() -> str:
        return datetime.now(timezone.utc).isoformat()

    @staticmethod
    def _session_id() -> str:
        return os.environ.get("CLAUDE_SESSION_ID", uuid.uuid4().hex[:12])

    # ── Decision Journal ───────────────────────────────────

    def log_decision(
        self,
        category: str,
        title: str,
        body: str,
        outcome: Optional[str] = None,
        tags: Optional[List[str]] = None,
        refs: Optional[List[str]] = None,
        parent_id: Optional[int] = None,
    ) -> int:
        """Append a decision to the journal. Returns the new row id."""
        if category not in VALID_CATEGORIES:
            raise ValueError(f"category must be one of {VALID_CATEGORIES}")
        if outcome not in VALID_OUTCOMES:
            raise ValueError(f"outcome must be one of {VALID_OUTCOMES}")

        cur = self._conn.execute(
            "INSERT INTO decision_journal "
            "(timestamp, session_id, category, title, body, outcome, tags, refs, parent_id) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                self._now(),
                self._session_id(),
                category,
                title,
                body,
                outcome,
                json.dumps(tags) if tags else None,
                json.dumps(refs) if refs else None,
                parent_id,
            ),
        )
        self._conn.commit()
        return cur.lastrowid

    def get_recent_decisions(self, n: int = 10) -> List[Dict[str, Any]]:
        """Return the most recent N decisions."""
        rows = self._conn.execute(
            "SELECT * FROM decision_journal ORDER BY id DESC LIMIT ?", (n,)
        ).fetchall()
        return [dict(r) for r in rows]

    def search_decisions(self, query: str) -> List[Dict[str, Any]]:
        """Search decisions by title/body substring (case-insensitive)."""
        pattern = f"%{query}%"
        rows = self._conn.execute(
            "SELECT * FROM decision_journal "
            "WHERE title LIKE ? OR body LIKE ? "
            "ORDER BY id DESC LIMIT 20",
            (pattern, pattern),
        ).fetchall()
        return [dict(r) for r in rows]

    # ── Eval Runs ──────────────────────────────────────────

    def ingest_eval_result(
        self,
        json_path: str,
        run_label: Optional[str] = None,
        notes: Optional[str] = None,
    ) -> Optional[int]:
        """Parse an evaluation_results_*.json and store summary metrics.

        Returns the row id, or None if the file was already ingested.
        """
        path = Path(json_path)
        with open(path) as f:
            data = json.load(f)

        ts = data.get("timestamp", path.stem.replace("evaluation_results_", ""))
        summary = data.get("summary", {})
        scores = summary.get("average_scores", {})
        total = summary.get("total_tests", 0)

        # Extract config info if available
        config = {}
        if "config" in data:
            config = data["config"]
        elif "evaluation_config" in data:
            config = data["evaluation_config"]

        try:
            cur = self._conn.execute(
                "INSERT INTO eval_runs "
                "(timestamp, run_label, source_file, total_tests, "
                "avg_faithfulness, avg_context_recall, avg_context_precision, "
                "avg_answer_relevancy, avg_entity_match, config_snapshot, notes) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    ts,
                    run_label,
                    str(path),
                    total,
                    scores.get("faithfulness"),
                    scores.get("context_recall"),
                    scores.get("context_precision"),
                    scores.get("answer_relevancy"),
                    scores.get("entity_match"),
                    json.dumps(config) if config else None,
                    notes,
                ),
            )
            self._conn.commit()
            return cur.lastrowid
        except sqlite3.IntegrityError:
            # Already ingested (UNIQUE on source_file)
            logger.debug("Eval result already ingested: %s", json_path)
            return None

    def get_latest_eval(self) -> Optional[Dict[str, Any]]:
        """Return the most recent eval run."""
        row = self._conn.execute(
            "SELECT * FROM eval_runs ORDER BY timestamp DESC LIMIT 1"
        ).fetchone()
        return dict(row) if row else None

    def get_eval_trend(
        self, metric: str, last_n: int = 10
    ) -> List[Tuple[str, Optional[float]]]:
        """Return (timestamp, score) tuples for a metric, ordered chronologically.

        Valid metrics: faithfulness, context_recall, context_precision,
                       answer_relevancy, entity_match
        """
        col = f"avg_{metric}"
        # Validate column name to prevent SQL injection
        valid_cols = {
            "avg_faithfulness",
            "avg_context_recall",
            "avg_context_precision",
            "avg_answer_relevancy",
            "avg_entity_match",
        }
        if col not in valid_cols:
            raise ValueError(f"metric must be one of: {[c[4:] for c in valid_cols]}")

        rows = self._conn.execute(
            f"SELECT timestamp, {col} FROM eval_runs "  # noqa: S608
            "ORDER BY timestamp DESC LIMIT ?",
            (last_n,),
        ).fetchall()
        # Return in chronological order
        return [(r[0], r[1]) for r in reversed(rows)]

    def get_all_eval_runs(self) -> List[Dict[str, Any]]:
        """Return all eval runs ordered by timestamp."""
        rows = self._conn.execute(
            "SELECT * FROM eval_runs ORDER BY timestamp"
        ).fetchall()
        return [dict(r) for r in rows]

    # ── Task Checkpoints ───────────────────────────────────

    def upsert_task(
        self,
        task_id: str,
        description: str,
        status: str = "in_progress",
        current_step: Optional[str] = None,
        next_actions: Optional[List[str]] = None,
        blockers: Optional[List[str]] = None,
        related_decisions: Optional[List[int]] = None,
        context_snapshot: Optional[Dict] = None,
    ) -> None:
        """Create or update a task checkpoint."""
        if status not in VALID_TASK_STATUSES:
            raise ValueError(f"status must be one of {VALID_TASK_STATUSES}")

        now = self._now()
        self._conn.execute(
            "INSERT INTO task_checkpoints "
            "(task_id, status, created_at, updated_at, description, "
            "current_step, next_actions, blockers, related_decisions, context_snapshot) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?) "
            "ON CONFLICT(task_id) DO UPDATE SET "
            "status=excluded.status, updated_at=excluded.updated_at, "
            "description=excluded.description, current_step=excluded.current_step, "
            "next_actions=excluded.next_actions, blockers=excluded.blockers, "
            "related_decisions=excluded.related_decisions, "
            "context_snapshot=excluded.context_snapshot",
            (
                task_id,
                status,
                now,
                now,
                description,
                current_step,
                json.dumps(next_actions) if next_actions else None,
                json.dumps(blockers) if blockers else None,
                json.dumps(related_decisions) if related_decisions else None,
                json.dumps(context_snapshot) if context_snapshot else None,
            ),
        )
        self._conn.commit()

    def complete_task(self, task_id: str) -> None:
        """Mark a task as completed."""
        now = self._now()
        self._conn.execute(
            "UPDATE task_checkpoints SET status='completed', updated_at=? "
            "WHERE task_id=?",
            (now, task_id),
        )
        self._conn.commit()

    def get_active_tasks(self) -> List[Dict[str, Any]]:
        """Return all non-completed tasks."""
        rows = self._conn.execute(
            "SELECT * FROM task_checkpoints "
            "WHERE status IN ('in_progress', 'blocked') "
            "ORDER BY updated_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

    def get_task(self, task_id: str) -> Optional[Dict[str, Any]]:
        """Return a specific task."""
        row = self._conn.execute(
            "SELECT * FROM task_checkpoints WHERE task_id=?", (task_id,)
        ).fetchone()
        return dict(row) if row else None

    # ── Project KV ─────────────────────────────────────────

    def set_kv(
        self, key: str, value: Any, category: str = "general"
    ) -> None:
        """Set a project key-value pair."""
        self._conn.execute(
            "INSERT INTO project_kv (key, value, updated_at, category) "
            "VALUES (?, ?, ?, ?) "
            "ON CONFLICT(key) DO UPDATE SET "
            "value=excluded.value, updated_at=excluded.updated_at, "
            "category=excluded.category",
            (key, json.dumps(value), self._now(), category),
        )
        self._conn.commit()

    def get_kv(self, key: str) -> Optional[Any]:
        """Get a project value by key. Returns the deserialized value or None."""
        row = self._conn.execute(
            "SELECT value FROM project_kv WHERE key=?", (key,)
        ).fetchone()
        return json.loads(row[0]) if row else None

    def get_all_kv(self, category: Optional[str] = None) -> Dict[str, Any]:
        """Get all KV pairs, optionally filtered by category."""
        if category:
            rows = self._conn.execute(
                "SELECT key, value FROM project_kv WHERE category=?", (category,)
            ).fetchall()
        else:
            rows = self._conn.execute(
                "SELECT key, value FROM project_kv"
            ).fetchall()
        return {r[0]: json.loads(r[1]) for r in rows}

    # ── Session Briefing ───────────────────────────────────

    def generate_briefing(self) -> str:
        """Generate a structured session briefing from all memory stores."""
        lines = []
        lines.append("=== RAG PROJECT SESSION BRIEFING ===")
        lines.append(f"Generated: {self._now()}")
        lines.append("")

        # Current phase
        phase = self.get_kv("current_phase")
        if phase:
            lines.append(f"## Current Phase\n{phase}")
            lines.append("")

        # Active tasks
        tasks = self.get_active_tasks()
        if tasks:
            lines.append("## Active Tasks")
            for t in tasks:
                step_info = f" | Step: {t['current_step']}" if t["current_step"] else ""
                lines.append(f"- [{t['status']}] {t['task_id']}: {t['description']}{step_info}")
                if t["next_actions"]:
                    actions = json.loads(t["next_actions"])
                    for a in actions[:3]:
                        lines.append(f"  Next: {a}")
                if t["blockers"]:
                    blockers = json.loads(t["blockers"])
                    for b in blockers:
                        lines.append(f"  BLOCKED: {b}")
            lines.append("")

        # Latest eval + trend
        latest = self.get_latest_eval()
        if latest:
            lines.append(f"## Latest Eval ({latest['timestamp']})")
            metrics = [
                ("faithfulness", latest["avg_faithfulness"]),
                ("context_recall", latest["avg_context_recall"]),
                ("context_precision", latest["avg_context_precision"]),
                ("answer_relevancy", latest["avg_answer_relevancy"]),
            ]
            for name, val in metrics:
                if val is None:
                    continue
                # Get trend
                trend = self.get_eval_trend(name, last_n=3)
                direction = ""
                if len(trend) >= 2 and trend[-2][1] is not None:
                    diff = val - trend[-2][1]
                    if diff > 0.01:
                        direction = " (UP)"
                    elif diff < -0.01:
                        direction = " (DOWN)"
                    else:
                        direction = " (stable)"
                lines.append(f"  {name}: {val:.3f}{direction}")
            lines.append(f"  total_tests: {latest['total_tests']}")
            if latest.get("notes"):
                lines.append(f"  notes: {latest['notes']}")
            lines.append("")

        # Recent decisions
        decisions = self.get_recent_decisions(5)
        if decisions:
            lines.append("## Recent Decisions")
            for d in decisions:
                ts_short = d["timestamp"][:10] if d["timestamp"] else "?"
                outcome_tag = f" [{d['outcome']}]" if d["outcome"] else ""
                lines.append(f"- [{ts_short}] {d['title']}{outcome_tag}")
                if d["tags"]:
                    tags = json.loads(d["tags"])
                    lines.append(f"  tags: {', '.join(tags)}")
            lines.append("")

        # System health: read external state files
        lines.append("## System Health")
        lines.extend(self._collect_health_stats())
        lines.append("")

        # Known issues from KV
        issues = self.get_kv("known_issues")
        if issues:
            lines.append("## Known Issues")
            if isinstance(issues, list):
                for issue in issues:
                    lines.append(f"- {issue}")
            else:
                lines.append(f"- {issues}")
            lines.append("")

        return "\n".join(lines)

    def _collect_health_stats(self) -> List[str]:
        """Read external state files for system health summary."""
        stats = []

        # Sync state
        sync_path = _PROJECT_ROOT / "sync_state.json"
        if sync_path.exists():
            try:
                with open(sync_path) as f:
                    sync = json.load(f)
                doc_count = len(sync.get("processed_hashes", []))
                last_sync = sync.get("last_sync_timestamp", "unknown")
                stats.append(f"- Documents synced: {doc_count} (last: {last_sync})")
            except Exception:
                pass

        # User memory cache
        mem_path = _PROJECT_ROOT / "user_memory.json"
        if mem_path.exists():
            try:
                with open(mem_path) as f:
                    mem = json.load(f)
                stats.append(f"- Cached Q&A pairs: {len(mem)}")
            except Exception:
                pass

        # Dead letters
        dl_path = _PROJECT_ROOT / ".pipeline_dead_letters.json"
        if dl_path.exists():
            try:
                with open(dl_path) as f:
                    dl = json.load(f)
                count = len(dl) if isinstance(dl, list) else 0
                stats.append(f"- Dead letters: {count}")
            except Exception:
                pass

        # Telemetry summary
        telem_path = _PROJECT_ROOT / "config" / "rag_telemetry.jsonl"
        if telem_path.exists():
            try:
                telem_lines = []
                with open(telem_path) as f:
                    for line in f:
                        line = line.strip()
                        if line:
                            telem_lines.append(line)
                total_queries = len(telem_lines)
                cache_hits = 0
                for line in telem_lines[-200:]:
                    try:
                        rec = json.loads(line)
                        if rec.get("cache_hit"):
                            cache_hits += 1
                    except json.JSONDecodeError:
                        pass
                sample = min(200, total_queries)
                hit_rate = (cache_hits / sample * 100) if sample > 0 else 0
                stats.append(
                    f"- Telemetry: {total_queries} queries logged, "
                    f"{hit_rate:.0f}% cache hit rate (last {sample})"
                )
            except Exception:
                pass

        # Eval run count
        eval_count = self._conn.execute(
            "SELECT COUNT(*) FROM eval_runs"
        ).fetchone()[0]
        stats.append(f"- Eval runs tracked: {eval_count}")

        if not stats:
            stats.append("- No external state files found")

        return stats

    # ── Lifecycle ──────────────────────────────────────────

    def close(self) -> None:
        self._conn.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()
