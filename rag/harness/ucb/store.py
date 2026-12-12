from __future__ import annotations

import json
import uuid
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Iterable, List, Optional

from ..store import HarnessStore, utc_now
from .contracts import ContextEnvelope, ContextEventType, RetentionClass

TTL_BY_CLASS_DAYS = {
    RetentionClass.SHORT.value: 14,
    RetentionClass.MEDIUM.value: 30,
    RetentionClass.LONG.value: 90,
}


class ContextBusStore:
    def __init__(self, db_path: str):
        self.harness_store = HarnessStore(db_path)
        self._conn = self.harness_store._conn

    def close(self) -> None:
        self.harness_store.close()

    def ingest_event(self, envelope: ContextEnvelope, blob_ref: str | None = None, blob_size_bytes: int = 0) -> str:
        event_id = uuid.uuid4().hex[:12]
        now = utc_now()
        ttl_days = TTL_BY_CLASS_DAYS.get(envelope.retention_class.value, 14)
        ttl_at = (
            datetime.now(timezone.utc) + timedelta(days=ttl_days)
        ).isoformat()
        content_hash = envelope.content_hash(blob_ref=blob_ref)
        existing = self._conn.execute(
            "SELECT event_id, duplicate_count FROM context_events WHERE content_hash=?",
            (content_hash,),
        ).fetchone()
        if existing:
            self._conn.execute(
                """
                UPDATE context_events
                SET duplicate_count=duplicate_count+1, updated_at=?
                WHERE event_id=?
                """,
                (now, existing["event_id"]),
            )
            self._conn.commit()
            return str(existing["event_id"])

        self._conn.execute(
            """
            INSERT INTO context_events (
                event_id, workspace_id, session_id, thread_id, task_id, run_id,
                source_app, event_type, retention_class, ts, content_hash,
                excerpt, summary, blob_ref, blob_size_bytes, importance,
                need_raw, meta_json, topic_tags_json, ttl_at, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                event_id,
                envelope.scope.workspace_id,
                envelope.scope.session_id,
                envelope.scope.thread_id,
                envelope.scope.task_id,
                envelope.scope.run_id,
                envelope.scope.source_app,
                envelope.event_type.value,
                envelope.retention_class.value,
                envelope.ts,
                content_hash,
                envelope.excerpt,
                envelope.summary,
                blob_ref,
                int(blob_size_bytes),
                int(envelope.importance),
                1 if envelope.need_raw else 0,
                json.dumps(envelope.payload, ensure_ascii=False),
                json.dumps(envelope.normalized_tags(), ensure_ascii=False),
                ttl_at,
                now,
                now,
            ),
        )
        self._upsert_session(
            workspace_id=envelope.scope.workspace_id,
            session_id=envelope.scope.session_id,
            thread_id=envelope.scope.thread_id,
            task_id=envelope.scope.task_id,
            source_app=envelope.scope.source_app,
            latest_summary=envelope.summary or envelope.excerpt[:200],
            event_size=len((envelope.excerpt or "").encode("utf-8")) + int(blob_size_bytes),
        )
        for link_type, link_value in (
            ("run_id", envelope.scope.run_id),
            ("task_id", envelope.scope.task_id),
            ("thread_id", envelope.scope.thread_id),
            ("event_type", envelope.event_type.value),
        ):
            if link_value:
                self._conn.execute(
                    """
                    INSERT OR IGNORE INTO context_links (event_id, link_type, link_value, created_at)
                    VALUES (?, ?, ?, ?)
                    """,
                    (event_id, link_type, str(link_value), now),
                )
        self._conn.commit()
        return event_id

    def _upsert_session(
        self,
        workspace_id: str,
        session_id: str,
        thread_id: str | None,
        task_id: str | None,
        source_app: str,
        latest_summary: str,
        event_size: int,
    ) -> None:
        now = utc_now()
        self._conn.execute(
            """
            INSERT INTO context_sessions (
                session_id, workspace_id, thread_id, task_id, source_app,
                latest_summary, total_bytes, event_count, last_active_at, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, 1, ?, ?, ?)
            ON CONFLICT(session_id) DO UPDATE SET
                latest_summary=excluded.latest_summary,
                total_bytes=context_sessions.total_bytes + excluded.total_bytes,
                event_count=context_sessions.event_count + 1,
                last_active_at=excluded.last_active_at,
                updated_at=excluded.updated_at
            """,
            (
                session_id,
                workspace_id,
                thread_id,
                task_id,
                source_app,
                latest_summary[:1000],
                int(event_size),
                now,
                now,
                now,
            ),
        )

    def list_recent_events(
        self,
        workspace_id: str,
        task_id: str | None = None,
        session_id: str | None = None,
        event_type: str | None = None,
        limit: int = 20,
    ) -> List[Dict[str, Any]]:
        clauses = ["workspace_id=?"]
        params: List[Any] = [workspace_id]
        if task_id:
            clauses.append("task_id=?")
            params.append(task_id)
        if session_id:
            clauses.append("session_id=?")
            params.append(session_id)
        if event_type:
            clauses.append("event_type=?")
            params.append(event_type)
        params.append(limit)
        rows = self._conn.execute(
            f"""
            SELECT *
            FROM context_events
            WHERE {' AND '.join(clauses)}
            ORDER BY ts DESC
            LIMIT ?
            """,
            params,
        ).fetchall()
        return [dict(row) for row in rows]

    def list_recent_briefs(self, workspace_id: str, task_id: str | None = None, limit: int = 5) -> List[Dict[str, Any]]:
        return self.list_recent_events(
            workspace_id=workspace_id,
            task_id=task_id,
            event_type=ContextEventType.BRIEF_SNAPSHOT.value,
            limit=limit,
        )

    def recent_sessions(self, workspace_id: str, limit: int = 10) -> List[Dict[str, Any]]:
        rows = self._conn.execute(
            """
            SELECT *
            FROM context_sessions
            WHERE workspace_id=?
            ORDER BY last_active_at DESC
            LIMIT ?
            """,
            (workspace_id, limit),
        ).fetchall()
        return [dict(row) for row in rows]

    def get_session(self, session_id: str) -> Optional[Dict[str, Any]]:
        row = self._conn.execute(
            "SELECT * FROM context_sessions WHERE session_id=?",
            (session_id,),
        ).fetchone()
        return dict(row) if row else None

    def store_compaction(self, workspace_id: str, session_id: str, input_event_ids: Iterable[str], summary_text: str, output_event_id: str | None = None) -> str:
        compaction_id = uuid.uuid4().hex[:12]
        self._conn.execute(
            """
            INSERT INTO context_compactions (
                compaction_id, workspace_id, session_id, input_event_ids_json,
                output_event_id, summary_text, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                compaction_id,
                workspace_id,
                session_id,
                json.dumps(list(input_event_ids), ensure_ascii=False),
                output_event_id,
                summary_text,
                utc_now(),
            ),
        )
        self._conn.commit()
        return compaction_id

    def attach_bootstrap_cache(
        self,
        cache_key: str,
        workspace_id: str,
        bootstrap_text: str,
        task_id: str | None = None,
        source_app: str | None = None,
        query: str | None = None,
    ) -> None:
        self.harness_store.store_bootstrap_cache(
            cache_key=cache_key,
            workspace_id=workspace_id,
            bootstrap_text=bootstrap_text,
            task_id=task_id,
            source_app=source_app,
            query=query,
        )

    def get_bootstrap_cache(self, cache_key: str) -> Optional[str]:
        return self.harness_store.get_bootstrap_cache(cache_key)
