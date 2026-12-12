from __future__ import annotations

import pytest
from pydantic import ValidationError

from research_agent.schemas.models import (
    DailyBrief,
    FeedbackRecord,
    GraphDelta,
    RawSignal,
    ResearchObservation,
    VALID_STATUSES,
)


class TestRawSignal:
    def test_create_minimal(self):
        sig = RawSignal(
            source_doc_id="doc1",
            ticker="600519",
            event_type="earnings",
            theme="营收增长",
            summary="test",
            confidence=0.8,
            publish_date="2024-01-01",
        )
        assert sig.ticker == "600519"
        assert sig.signal_id  # auto-generated

    def test_confidence_out_of_range(self):
        with pytest.raises(ValidationError):
            RawSignal(
                source_doc_id="d",
                ticker="X",
                event_type="e",
                theme="t",
                summary="s",
                confidence=1.5,
                publish_date="2024-01-01",
            )

    def test_confidence_negative(self):
        with pytest.raises(ValidationError):
            RawSignal(
                source_doc_id="d",
                ticker="X",
                event_type="e",
                theme="t",
                summary="s",
                confidence=-0.1,
                publish_date="2024-01-01",
            )

    def test_metadata_has_namespace(self):
        sig = RawSignal(
            source_doc_id="d",
            ticker="X",
            event_type="e",
            theme="t",
            summary="s",
            confidence=0.5,
            publish_date="2024-01-01",
        )
        assert sig.metadata["namespace"] == "research_agent"


class TestResearchObservation:
    def test_default_status_born(self):
        obs = ResearchObservation(ticker="600519", theme="营收增长")
        assert obs.status == "born"

    def test_invalid_status(self):
        with pytest.raises(ValidationError):
            ResearchObservation(ticker="X", theme="t", status="invalid_status")

    def test_valid_statuses_set(self):
        assert "born" in VALID_STATUSES
        assert "archived" in VALID_STATUSES
        assert "promotion_candidate" in VALID_STATUSES

    def test_all_statuses_valid(self):
        for status in VALID_STATUSES:
            obs = ResearchObservation(ticker="X", theme="t", status=status)
            assert obs.status == status


class TestFeedbackRecord:
    def test_valid_labels(self):
        for label in ("important", "needs_investigation", "noise", "archived"):
            f = FeedbackRecord(observation_id="oid", label=label)
            assert f.label == label

    def test_invalid_label(self):
        with pytest.raises(ValidationError):
            FeedbackRecord(observation_id="oid", label="bad_label")


class TestDailyBrief:
    def test_create(self):
        b = DailyBrief(date="2024-01-01", ticker="600519")
        assert b.ticker == "600519"
        assert b.top_observations == []


class TestGraphDelta:
    def test_create(self):
        g = GraphDelta(ticker="600519", delta_score=0.5)
        assert g.delta_score == 0.5
