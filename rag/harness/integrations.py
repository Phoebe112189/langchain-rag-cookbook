from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional

from .store import DEFAULT_DB_PATH
from .ucb.contracts import ContextEnvelope, ContextEventType, ContextScope, RetentionClass
from .ucb.retriever import ContextBus

_PROJECT_ROOT = Path(__file__).resolve().parents[2]


def default_workspace_id() -> str:
    return str(_PROJECT_ROOT)


def _normalize_tags(tags: Iterable[str] | None) -> List[str]:
    seen = set()
    out: List[str] = []
    for raw in tags or []:
        tag = str(raw or "").strip().lower()
        if not tag or tag in seen:
            continue
        seen.add(tag)
        out.append(tag)
    return out


def emit_run_summary_event(
    *,
    session_id: str,
    source_app: str,
    excerpt: str,
    summary: str,
    payload: Dict[str, Any],
    workspace_id: str | None = None,
    thread_id: str | None = None,
    task_id: str | None = None,
    run_id: str | None = None,
    topic_tags: Iterable[str] | None = None,
    importance: int = 50,
    db_path: str = DEFAULT_DB_PATH,
) -> Optional[str]:
    """Best-effort run_summary publisher for graph/script integrations."""
    try:
        bus = ContextBus(db_path=db_path)
        envelope = ContextEnvelope(
            scope=ContextScope(
                workspace_id=workspace_id or default_workspace_id(),
                session_id=session_id,
                thread_id=thread_id,
                task_id=task_id,
                run_id=run_id,
                source_app=source_app,
            ),
            ts=datetime.now(timezone.utc).isoformat(),
            event_type=ContextEventType.RUN_SUMMARY,
            retention_class=RetentionClass.MEDIUM,
            topic_tags=_normalize_tags(topic_tags),
            excerpt=(excerpt or "")[:4000],
            summary=(summary or "")[:8000],
            payload=payload,
            importance=importance,
        )
        path = bus.publish(envelope)
        return path
    except Exception:
        return None
