from __future__ import annotations

import hashlib
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Dict, List, Optional

from ..store import DEFAULT_DB_PATH
from .compactor import ContextCompactor
from .contracts import ContextEnvelope
from .inbox import ContextInbox
from .store import ContextBusStore


class ContextBus:
    """Facade for publishing, compacting, bootstrapping, and garbage collection."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH, root_dir: str | None = None):
        self.db_path = db_path
        self.root_dir = root_dir or str((Path(db_path).resolve().parent / "artifacts" / "context_bus").resolve())
        self.inbox = ContextInbox(self.root_dir)
        self.store = ContextBusStore(db_path)
        self.compactor = ContextCompactor(self.store)

    def publish(self, envelope: ContextEnvelope) -> str:
        return self.inbox.publish(envelope)

    def ingest_envelope_dict(self, data: Dict[str, object]) -> str:
        envelope = ContextEnvelope.from_dict(dict(data))
        blob_ref = str(data.get("blob_ref") or "") or None
        blob_size_bytes = int(data.get("blob_size_bytes") or 0)
        return self.store.ingest_event(envelope, blob_ref=blob_ref, blob_size_bytes=blob_size_bytes)

    def compact(self, session_id: str, workspace_id: str | None = None) -> str:
        if not workspace_id:
            session = self.store.get_session(session_id)
            if not session:
                return ""
            workspace_id = str(session["workspace_id"])
        return self.compactor.compact_session(workspace_id=workspace_id, session_id=session_id)

    def bootstrap(
        self,
        workspace_id: str,
        task_id: str | None = None,
        query: str | None = None,
        source_app: str | None = None,
        need_raw: bool = False,
    ) -> str:
        cache_key = hashlib.sha256(
            json.dumps(
                {
                    "workspace_id": workspace_id,
                    "task_id": task_id,
                    "query": query,
                    "source_app": source_app,
                    "need_raw": need_raw,
                },
                ensure_ascii=False,
                sort_keys=True,
            ).encode("utf-8")
        ).hexdigest()
        cached = self.store.get_bootstrap_cache(cache_key)
        if cached:
            return cached

        lines: List[str] = ["Bootstrap Brief"]
        full_write_events = self.store.list_recent_events(workspace_id=workspace_id, task_id=task_id, limit=30)
        prioritized: List[Dict[str, object]] = []
        for event in full_write_events:
            meta = str(event.get("meta_json") or "")
            tags = str(event.get("topic_tags_json") or "")
            if "must_full_write" in meta or "must_full_write" in tags:
                prioritized.append(event)
        if prioritized:
            lines.append("Must-Full-Write Context:")
            for event in prioritized[:5]:
                summary = str(event.get("summary") or event.get("excerpt") or "").strip()
                lines.append(f"- [{event['event_type']}] {summary[:260]}")

        briefs = self.store.list_recent_briefs(workspace_id=workspace_id, task_id=task_id, limit=3)
        if briefs:
            lines.append("Recent Briefs:")
            for event in briefs:
                lines.append(f"- {str(event.get('summary') or event.get('excerpt') or '').strip()[:300]}")

        if task_id:
            task_events = self.store.list_recent_events(workspace_id=workspace_id, task_id=task_id, limit=8)
            if task_events:
                lines.append("Task-Scoped Events:")
                for event in task_events[:5]:
                    text = str(event.get("summary") or event.get("excerpt") or "").strip()
                    if text:
                        lines.append(f"- [{event['event_type']}] {text[:220]}")

        sessions = self.store.recent_sessions(workspace_id=workspace_id, limit=5)
        if sessions:
            lines.append("Recent Sessions:")
            for session in sessions[:3]:
                lines.append(
                    f"- {session['session_id']} ({session['source_app']}): "
                    f"{str(session.get('latest_summary') or '').strip()[:180]}"
                )

        if query:
            query_tokens = [token.lower() for token in query.split() if len(token) > 1][:6]
            related = self.store.list_recent_events(workspace_id=workspace_id, limit=20)
            matched = []
            for event in related:
                hay = f"{event.get('excerpt') or ''} {event.get('summary') or ''} {event.get('topic_tags_json') or ''}".lower()
                if any(token in hay for token in query_tokens):
                    matched.append(event)
            if matched:
                lines.append("Query-Relevant Context:")
                for event in matched[:5]:
                    lines.append(f"- [{event['event_type']}] {str(event.get('summary') or event.get('excerpt') or '').strip()[:220]}")

        project_brief = self._project_memory_brief()
        if project_brief:
            lines.append("Project Memory:")
            lines.append(project_brief[:1200])

        lines.append("Suggested Continue Point:")
        lines.append("- Start from the most recent task-scoped event or session brief before replaying raw context.")
        brief = "\n".join(lines)
        self.store.attach_bootstrap_cache(
            cache_key=cache_key,
            workspace_id=workspace_id,
            bootstrap_text=brief,
            task_id=task_id,
            source_app=source_app,
            query=query,
        )
        return brief

    def gc(self, workspace_id: str | None = None) -> Dict[str, int]:
        deleted_events = 0
        deleted_blobs = 0
        for row in self.store.harness_store.expired_event_rows():
            event_id = row["event_id"]
            blob_ref = row.get("blob_ref")
            if blob_ref:
                path = Path(blob_ref)
                if path.exists():
                    path.unlink()
                    deleted_blobs += 1
            deleted_events += self.store.harness_store.delete_events([event_id])

        if workspace_id:
            while self.store.harness_store.workspace_size_bytes(workspace_id) > 512 * 1024 * 1024:
                oldest = self.store.harness_store.compact_oldest_raw_events(workspace_id, limit=10)
                if not oldest:
                    break
                ids = []
                for row in oldest:
                    blob_ref = row.get("blob_ref")
                    if blob_ref:
                        path = Path(blob_ref)
                        if path.exists():
                            path.unlink()
                            deleted_blobs += 1
                    ids.append(row["event_id"])
                deleted_events += self.store.harness_store.delete_events(ids)

        deleted_cache = self.store.harness_store.cleanup_bootstrap_cache()
        return {
            "deleted_events": int(deleted_events),
            "deleted_blobs": int(deleted_blobs),
            "deleted_bootstrap_cache": int(deleted_cache),
        }

    def _project_memory_brief(self) -> str:
        try:
            from rag.agent_memory import AgentMemoryStore

            memory = AgentMemoryStore()
            try:
                return memory.generate_briefing()
            finally:
                memory._conn.close()
        except Exception:
            return ""
