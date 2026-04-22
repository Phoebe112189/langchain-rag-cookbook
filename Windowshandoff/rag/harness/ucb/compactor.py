from __future__ import annotations

from typing import Dict, List

from .contracts import ContextEnvelope, ContextEventType, ContextScope, RetentionClass
from .store import ContextBusStore


class ContextCompactor:
    """Generates compact session briefs and performs size-based cleanup."""

    def __init__(self, store: ContextBusStore):
        self.store = store

    def compact_session(self, workspace_id: str, session_id: str) -> str:
        events = self.store.list_recent_events(workspace_id=workspace_id, session_id=session_id, limit=25)
        if not events:
            return ""

        recent_answers = []
        recent_cmds = []
        failures = []
        artifacts = []
        for event in events:
            event_type = event["event_type"]
            excerpt = str(event.get("excerpt") or "").strip()
            summary = str(event.get("summary") or "").strip()
            payload = event.get("meta_json") or "{}"
            if event_type == ContextEventType.CHAT_TURN.value and (summary or excerpt):
                recent_answers.append(summary or excerpt[:200])
            elif event_type == ContextEventType.TERMINAL_COMMAND.value:
                cmd = (summary or excerpt).splitlines()[0] if (summary or excerpt) else ""
                if cmd:
                    recent_cmds.append(cmd)
            elif "failed" in (summary or excerpt).lower() or "error" in (summary or excerpt).lower():
                failures.append(summary or excerpt[:200])
            elif event_type == ContextEventType.ARTIFACT_REF.value:
                artifacts.append(summary or excerpt[:200])

        lines = ["Session Brief"]
        if recent_answers:
            lines.append("Recent Conclusions:")
            lines.extend(f"- {item}" for item in recent_answers[:5])
        if recent_cmds:
            lines.append("Recent Commands:")
            lines.extend(f"- {item}" for item in recent_cmds[:5])
        if failures:
            lines.append("Failures / Blockers:")
            lines.extend(f"- {item}" for item in failures[:5])
        if artifacts:
            lines.append("Artifacts:")
            lines.extend(f"- {item}" for item in artifacts[:5])
        lines.append("Suggested Continue Point:")
        lines.append(f"- Resume from the most recent incomplete step in session `{session_id}`.")
        summary_text = "\n".join(lines)

        envelope = ContextEnvelope(
            scope=ContextScope(workspace_id=workspace_id, session_id=session_id, source_app="harness"),
            ts=events[0]["ts"],
            event_type=ContextEventType.BRIEF_SNAPSHOT,
            retention_class=RetentionClass.LONG,
            topic_tags=["brief", "session"],
            excerpt=summary_text[:2000],
            summary=summary_text[:4000],
            payload={"input_event_count": len(events)},
        )
        event_id = self.store.ingest_event(envelope)
        self.store.store_compaction(
            workspace_id=workspace_id,
            session_id=session_id,
            input_event_ids=[event["event_id"] for event in events],
            summary_text=summary_text,
            output_event_id=event_id,
        )
        return event_id
