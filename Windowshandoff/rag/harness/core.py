from __future__ import annotations

import socket
from pathlib import Path
from typing import Any, Dict, Optional

from .contracts import RunSpec, RunStatus
from .store import DEFAULT_DB_PATH, HarnessStore


class LongRunHarness:
    """Local-first harness facade used by CLI and tests."""

    def __init__(self, db_path: str | None = None):
        self.store = HarnessStore(db_path or DEFAULT_DB_PATH)
        self.lease_owner = f"{socket.gethostname()}:{Path.cwd().name}"

    def submit(self, spec: RunSpec) -> str:
        return self.store.submit_run(spec)

    def claim_next(self) -> Optional[Dict[str, Any]]:
        return self.store.claim_next_run(self.lease_owner)

    def heartbeat(self, run_id: str) -> None:
        self.store.heartbeat(run_id)

    def complete(self, run_id: str) -> None:
        self.store.update_run_status(run_id, RunStatus.COMPLETED)

    def fail(self, run_id: str, error: str) -> None:
        self.store.update_run_status(run_id, RunStatus.FAILED, error=error)

    def pause(self, run_id: str) -> None:
        self.store.update_run_status(run_id, RunStatus.PAUSED)

    def record_step(
        self,
        run_id: str,
        step_name: str,
        status: str,
        attempt: int = 1,
        checkpoint: Dict[str, Any] | None = None,
        error: str | None = None,
    ) -> None:
        self.store.record_step(
            run_id=run_id,
            step_name=step_name,
            status=status,
            attempt=attempt,
            checkpoint=checkpoint,
            error=error,
        )

    def get_run(self, run_id: str) -> Optional[Dict[str, Any]]:
        return self.store.get_run(run_id)

    def list_runs(self, status: str | None = None, limit: int = 50):
        return self.store.list_runs(status=status, limit=limit)
