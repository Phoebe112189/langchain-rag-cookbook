from __future__ import annotations

from datetime import datetime, timezone

from rag.pipeline.date_metadata import resolve_date_metadata


def _ts(y: int, m: int, d: int) -> int:
    return int(datetime(y, m, d, tzinfo=timezone.utc).timestamp())


def test_parse_filename_yymmdd():
    out = resolve_date_metadata("", "The Flow Show 260108")
    assert out["publish_date_iso"] == "2026-01-08"
    assert out["observation_time"] == _ts(2026, 1, 8)
    assert out["date_parse_source"] == "filename"
    assert out["date_conflict"] is False


def test_parse_filename_yyyymmdd():
    out = resolve_date_metadata("", "The Lame Buck 20260327")
    assert out["publish_date_iso"] == "2026-03-27"
    assert out["observation_time"] == _ts(2026, 3, 27)
    assert out["date_parse_source"] == "filename"


def test_parse_english_header_date():
    out = resolve_date_metadata("22 January 2026", "")
    assert out["publish_date_iso"] == "2026-01-22"
    assert out["observation_time"] == _ts(2026, 1, 22)
    assert out["date_parse_source"] == "header"


def test_year_mismatch_conflict():
    out = resolve_date_metadata("2025-11-09", "file_260108")
    assert out["publish_date_iso"] == "2025-11-09"
    assert out["date_parse_source"] == "header"
    assert out["date_conflict"] is True
    assert out["date_conflict_reason"] == "YEAR_MISMATCH_FROM_FILENAME"


def test_large_distance_conflict():
    out = resolve_date_metadata("2026-01-08", "file_260327")
    assert out["publish_date_iso"] == "2026-01-08"
    assert out["date_conflict"] is True
    assert out["date_conflict_reason"] == "DATE_DISTANCE_EXCEEDS_31D"
