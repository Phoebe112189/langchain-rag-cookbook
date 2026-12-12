from __future__ import annotations

import pytest

from research_agent.schemas.models import ResearchObservation
from research_agent.storage import save_observation
from research_agent.feedback.apply import apply_feedback


def _saved_obs(status: str = "born") -> ResearchObservation:
    obs = ResearchObservation(ticker="600519", theme="营收增长", status=status)
    save_observation(obs)
    return obs


class TestApplyFeedback:
    def test_important_promotes(self):
        obs = _saved_obs("reinforced")
        result = apply_feedback(obs.observation_id, "important")
        assert result.status == "promotion_candidate"

    def test_needs_investigation_promotes(self):
        obs = _saved_obs("reinforced")
        result = apply_feedback(obs.observation_id, "needs_investigation")
        assert result.status == "promotion_candidate"

    def test_noise_weakens(self):
        obs = _saved_obs("born")
        result = apply_feedback(obs.observation_id, "noise")
        assert result.status == "weakened"

    def test_archived_label_archives(self):
        obs = _saved_obs("reinforced")
        result = apply_feedback(obs.observation_id, "archived")
        assert result.status == "archived"

    def test_feedback_persisted(self):
        from research_agent.storage import list_feedbacks_for_observation
        obs = _saved_obs("reinforced")
        apply_feedback(obs.observation_id, "important")
        feedbacks = list_feedbacks_for_observation(obs.observation_id)
        assert len(feedbacks) == 1
        assert feedbacks[0].label == "important"

    def test_nonexistent_observation_raises(self):
        with pytest.raises(ValueError, match="not found"):
            apply_feedback("nonexistent-id", "important")

    def test_notes_stored(self):
        from research_agent.storage import list_feedbacks_for_observation
        obs = _saved_obs("reinforced")
        apply_feedback(obs.observation_id, "important", notes="key signal")
        feedbacks = list_feedbacks_for_observation(obs.observation_id)
        assert feedbacks[0].notes == "key signal"
