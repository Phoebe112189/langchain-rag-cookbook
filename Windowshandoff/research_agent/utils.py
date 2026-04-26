from __future__ import annotations

import uuid
from datetime import datetime, timezone


PHASE1_METADATA = {
    "namespace": "research_agent",
    "schema_version": "phase1_v0_1",
}


def now_iso8601() -> str:
    return datetime.now(tz=timezone.utc).isoformat()


def generate_uuid() -> str:
    return str(uuid.uuid4())
