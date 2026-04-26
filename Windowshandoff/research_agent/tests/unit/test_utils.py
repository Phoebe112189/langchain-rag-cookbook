from __future__ import annotations

import re
import uuid as _uuid_mod

from research_agent.utils import PHASE1_METADATA, generate_uuid, now_iso8601


def test_now_iso8601_format():
    ts = now_iso8601()
    assert re.match(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}", ts)


def test_now_iso8601_has_timezone():
    ts = now_iso8601()
    assert "+" in ts or ts.endswith("Z") or ts.endswith("+00:00")


def test_generate_uuid_is_valid():
    uid = generate_uuid()
    parsed = _uuid_mod.UUID(uid)
    assert str(parsed) == uid


def test_generate_uuid_unique():
    ids = {generate_uuid() for _ in range(100)}
    assert len(ids) == 100


def test_phase1_metadata_keys():
    assert PHASE1_METADATA["namespace"] == "research_agent"
    assert PHASE1_METADATA["schema_version"] == "phase1_v0_1"


def test_phase1_metadata_immutable_copy():
    copy1 = dict(PHASE1_METADATA)
    copy2 = dict(PHASE1_METADATA)
    copy1["extra"] = "x"
    assert "extra" not in copy2
