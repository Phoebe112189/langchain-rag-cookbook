from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, List, Optional


class ContextEventType(str, Enum):
    CHAT_TURN = "chat_turn"
    TERMINAL_COMMAND = "terminal_command"
    TERMINAL_OUTPUT_CHUNK = "terminal_output_chunk"
    RUN_SUMMARY = "run_summary"
    ARTIFACT_REF = "artifact_ref"
    BRIEF_SNAPSHOT = "brief_snapshot"


class RetentionClass(str, Enum):
    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"


@dataclass
class ContextScope:
    workspace_id: str
    session_id: str
    thread_id: Optional[str] = None
    task_id: Optional[str] = None
    run_id: Optional[str] = None
    source_app: str = "unknown"


@dataclass
class ContextEnvelope:
    scope: ContextScope
    ts: str
    event_type: ContextEventType
    retention_class: RetentionClass
    topic_tags: List[str] = field(default_factory=list)
    excerpt: str = ""
    summary: str = ""
    payload: Dict[str, Any] = field(default_factory=dict)
    need_raw: bool = False
    importance: int = 0
    raw_text: Optional[str] = None

    def normalized_tags(self) -> List[str]:
        tags = []
        seen = set()
        for raw in self.topic_tags:
            tag = str(raw or "").strip().lower()
            if not tag or tag in seen:
                continue
            seen.add(tag)
            tags.append(tag)
        return tags

    def content_hash(self, blob_ref: str | None = None) -> str:
        raw = {
            "workspace_id": self.scope.workspace_id,
            "task_id": self.scope.task_id,
            "run_id": self.scope.run_id,
            "source_app": self.scope.source_app,
            "event_type": self.event_type.value,
            "excerpt": self.excerpt,
            "summary": self.summary,
            "payload": self.payload,
            "blob_ref": blob_ref,
        }
        serialized = json.dumps(raw, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(serialized.encode("utf-8")).hexdigest()

    def to_jsonable(self) -> Dict[str, Any]:
        return {
            "workspace_id": self.scope.workspace_id,
            "session_id": self.scope.session_id,
            "thread_id": self.scope.thread_id,
            "task_id": self.scope.task_id,
            "run_id": self.scope.run_id,
            "source_app": self.scope.source_app,
            "ts": self.ts,
            "event_type": self.event_type.value,
            "retention_class": self.retention_class.value,
            "topic_tags": self.normalized_tags(),
            "excerpt": self.excerpt,
            "summary": self.summary,
            "payload": self.payload,
            "need_raw": bool(self.need_raw),
            "importance": int(self.importance),
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "ContextEnvelope":
        return cls(
            scope=ContextScope(
                workspace_id=str(data["workspace_id"]),
                session_id=str(data["session_id"]),
                thread_id=data.get("thread_id"),
                task_id=data.get("task_id"),
                run_id=data.get("run_id"),
                source_app=str(data.get("source_app", "unknown")),
            ),
            ts=str(data["ts"]),
            event_type=ContextEventType(str(data["event_type"])),
            retention_class=RetentionClass(str(data["retention_class"])),
            topic_tags=[str(x) for x in data.get("topic_tags", [])],
            excerpt=str(data.get("excerpt", "")),
            summary=str(data.get("summary", "")),
            payload=dict(data.get("payload", {}) or {}),
            need_raw=bool(data.get("need_raw", False)),
            importance=int(data.get("importance", 0) or 0),
            raw_text=data.get("raw_text"),
        )
