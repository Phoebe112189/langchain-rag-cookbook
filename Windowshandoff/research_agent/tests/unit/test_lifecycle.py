from __future__ import annotations

import pytest
from datetime import datetime, timezone, timedelta

from research_agent.schemas.models import ResearchObservation
from research_agent.observation.lifecycle import auto_archive_check, transition_status


class TestTransitionStatus:
    def test_born_to_reinforced(self):
        obs = ResearchObservation(ticker="X", theme="t")
        updated = transition_status(obs, "reinforced")
        assert updated.status == "reinforced"

    def test_born_to_weakened(self):
        obs = ResearchObservation(ticker="X", theme="t")
        updated = transition_status(obs, "weakened")
        assert updated.status == "weakened"

    def test_reinforcement_count_increments(self):
        obs = ResearchObservation(ticker="X", theme="t")
        updated = transition_status(obs, "reinforced")
        assert updated.reinforcement_count == 1

    def test_weakening_count_increments(self):
        obs = ResearchObservation(ticker="X", theme="t")
        updated = transition_status(obs, "weakened")
        assert updated.weakening_count == 1

    def test_invalid_transition_raises(self):
        obs = ResearchObservation(ticker="X", theme="t", status="archived")
        with pytest.raises(ValueError):
            transition_status(obs, "reinforced")

    def test_born_can_become_promotion_candidate_via_feedback(self):
        obs = ResearchObservation(ticker="X", theme="t")
        updated = transition_status(obs, "promotion_candidate")
        assert updated.status == "promotion_candidate"

    def test_last_reinforced_at_set_on_reinforce(self):
        obs = ResearchObservation(ticker="X", theme="t")
        updated = transition_status(obs, "reinforced")
        assert updated.last_reinforced_at is not None

    def test_original_not_mutated(self):
        obs = ResearchObservation(ticker="X", theme="t")
        original_status = obs.status
        transition_status(obs, "reinforced")
        assert obs.status == original_status


class TestAutoArchiveCheck:
    def _future(self, days: int) -> str:
        return (datetime.now(tz=timezone.utc) + timedelta(days=days)).isoformat()

    def test_not_archived_if_recent(self):
        obs = ResearchObservation(ticker="X", theme="t")
        result = auto_archive_check(obs)
        assert result.status != "archive_candidate"

    def test_archive_candidate_after_14_days(self):
        ref = (datetime.now(tz=timezone.utc) + timedelta(days=15)).isoformat()
        obs = ResearchObservation(ticker="X", theme="t")
        result = auto_archive_check(obs, reference_time=ref)
        assert result.status == "archive_candidate"

    def test_already_archived_unchanged(self):
        obs = ResearchObservation(ticker="X", theme="t", status="archived")
        result = auto_archive_check(obs)
        assert result.status == "archived"

    def test_promotion_candidate_protected_from_archive(self):
        ref = (datetime.now(tz=timezone.utc) + timedelta(days=20)).isoformat()
        obs = ResearchObservation(ticker="X", theme="t", status="promotion_candidate")
        result = auto_archive_check(obs, reference_time=ref)
        assert result.status == "promotion_candidate"
