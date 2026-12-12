from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Dict, Optional


class RunMode(str, Enum):
    INTERACTIVE = "interactive"
    SCHEDULED = "scheduled"


class RunStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class RunSpec:
    """Minimal run contract for the local-first harness."""

    kind: str
    mode: RunMode = RunMode.INTERACTIVE
    entrypoint: str = ""
    input_payload: Dict[str, Any] = field(default_factory=dict)
    budget_policy: Dict[str, Any] = field(default_factory=dict)
    quality_policy: Dict[str, Any] = field(default_factory=dict)
    artifact_policy: Dict[str, Any] = field(default_factory=dict)
    resume_policy: Dict[str, Any] = field(default_factory=dict)
    workspace_id: str = ""
    task_id: Optional[str] = None
    priority: int = 100

    def to_record(self) -> Dict[str, Any]:
        return {
            "kind": self.kind,
            "mode": self.mode.value,
            "entrypoint": self.entrypoint or self.kind,
            "input_payload": json.dumps(self.input_payload, ensure_ascii=False),
            "budget_policy": json.dumps(self.budget_policy, ensure_ascii=False),
            "quality_policy": json.dumps(self.quality_policy, ensure_ascii=False),
            "artifact_policy": json.dumps(self.artifact_policy, ensure_ascii=False),
            "resume_policy": json.dumps(self.resume_policy, ensure_ascii=False),
            "workspace_id": self.workspace_id,
            "task_id": self.task_id,
            "priority": int(self.priority),
        }
