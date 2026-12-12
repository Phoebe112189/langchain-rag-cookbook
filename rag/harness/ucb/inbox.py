from __future__ import annotations

import json
import os
import uuid
from pathlib import Path
from typing import Dict, Optional

import zstandard as zstd

from .contracts import ContextEnvelope
from .redactor import clip_text, summarize_terminal_output


class ContextInbox:
    """Filesystem transport for context envelopes and compressed raw blobs."""

    def __init__(self, root_dir: str):
        self.root_dir = Path(root_dir)
        self.inbox_dir = self.root_dir / "inbox"
        self.tmp_dir = self.inbox_dir / ".tmp"
        self.processed_dir = self.inbox_dir / "processed"
        self.blob_dir = self.root_dir / "blobs"
        self.export_dir = self.root_dir / "export"
        for path in (self.inbox_dir, self.tmp_dir, self.processed_dir, self.blob_dir, self.export_dir):
            path.mkdir(parents=True, exist_ok=True)

    def store_blob(self, raw_text: str, blob_name: Optional[str] = None) -> Dict[str, object]:
        safe_name = blob_name or uuid.uuid4().hex
        blob_path = self.blob_dir / f"{safe_name}.zst"
        compressor = zstd.ZstdCompressor(level=3)
        compressed = compressor.compress(raw_text.encode("utf-8"))
        blob_path.write_bytes(compressed)
        return {
            "blob_ref": str(blob_path),
            "blob_size_bytes": int(blob_path.stat().st_size),
        }

    def publish(self, envelope: ContextEnvelope) -> str:
        payload = envelope.to_jsonable()
        raw_text = envelope.raw_text or ""
        if raw_text:
            preview_limit = 8192 if envelope.event_type.value == "chat_turn" else 12288
            payload["excerpt"] = clip_text(payload.get("excerpt", "") or raw_text, head=preview_limit // 2, tail=preview_limit // 2)
            if envelope.event_type.value.startswith("terminal"):
                payload["excerpt"] = summarize_terminal_output(raw_text)
            if len(raw_text.encode("utf-8")) > 8192:
                blob_info = self.store_blob(raw_text)
                payload.update(blob_info)
        file_id = uuid.uuid4().hex
        tmp_path = self.tmp_dir / f"{file_id}.json.tmp"
        final_path = self.inbox_dir / f"{payload['ts'].replace(':', '-')}_{payload['source_app']}_{file_id}.json"
        tmp_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp_path, final_path)
        return str(final_path)

    def iter_pending_files(self):
        for path in sorted(self.inbox_dir.glob("*.json")):
            yield path

    def mark_processed(self, path: Path) -> Path:
        target = self.processed_dir / path.name
        os.replace(path, target)
        return target
