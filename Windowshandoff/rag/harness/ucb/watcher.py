from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Dict

from ..store import DEFAULT_DB_PATH
from .inbox import ContextInbox
from .retriever import ContextBus


class ContextWatcher:
    """Polling watcher for local filesystem inbox ingestion."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH, root_dir: str | None = None):
        self.bus = ContextBus(db_path=db_path, root_dir=root_dir)
        self.inbox = self.bus.inbox

    def process_file(self, path: Path) -> str:
        data = json.loads(path.read_text(encoding="utf-8"))
        event_id = self.bus.ingest_envelope_dict(data)
        self.inbox.mark_processed(path)
        workspace_id = str(data["workspace_id"])
        session_id = str(data["session_id"])
        if data.get("event_type") != "brief_snapshot":
            self.bus.compact(session_id=session_id, workspace_id=workspace_id)
        return event_id

    def poll_once(self) -> Dict[str, int]:
        ingested = 0
        failed = 0
        for path in list(self.inbox.iter_pending_files()):
            try:
                self.process_file(path)
                ingested += 1
            except Exception:
                failed += 1
        return {"ingested": ingested, "failed": failed}

    def run_forever(self, interval_sec: float = 2.0) -> None:
        while True:
            self.poll_once()
            time.sleep(interval_sec)
