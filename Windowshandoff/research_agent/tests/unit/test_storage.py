from __future__ import annotations

from research_agent.schemas.models import FeedbackRecord, RawSignal, ResearchObservation
from research_agent.storage import (
    clear_all,
    get_observation,
    get_observations_by_ticker,
    get_signal,
    list_all_observations,
    list_feedbacks_for_observation,
    save_feedback,
    save_observation,
    save_signal,
    storage_healthcheck,
)


def _make_obs(ticker: str = "600519", theme: str = "t") -> ResearchObservation:
    return ResearchObservation(ticker=ticker, theme=theme)


def _make_signal() -> RawSignal:
    return RawSignal(
        source_doc_id="d",
        ticker="600519",
        event_type="earnings",
        theme="t",
        summary="s",
        confidence=0.8,
        publish_date="2024-01-01",
    )


class TestObservations:
    def test_save_and_get(self):
        obs = _make_obs()
        save_observation(obs)
        result = get_observation(obs.observation_id)
        assert result is not None
        assert result.observation_id == obs.observation_id

    def test_get_nonexistent_returns_none(self):
        assert get_observation("does-not-exist") is None

    def test_get_by_ticker(self):
        obs1 = _make_obs(ticker="600519")
        obs2 = _make_obs(ticker="000858")
        save_observation(obs1)
        save_observation(obs2)
        results = get_observations_by_ticker("600519")
        assert len(results) == 1
        assert results[0].ticker == "600519"

    def test_list_all(self):
        obs1 = _make_obs(ticker="600519")
        obs2 = _make_obs(ticker="000858")
        save_observation(obs1)
        save_observation(obs2)
        all_obs = list_all_observations()
        assert len(all_obs) == 2

    def test_overwrite_on_same_id(self):
        obs = _make_obs()
        save_observation(obs)
        updated = obs.model_copy(update={"status": "reinforced", "reinforcement_count": 1})
        save_observation(updated)
        result = get_observation(obs.observation_id)
        assert result.status == "reinforced"


class TestSignals:
    def test_save_and_get(self):
        sig = _make_signal()
        save_signal(sig)
        result = get_signal(sig.signal_id)
        assert result is not None
        assert result.signal_id == sig.signal_id

    def test_get_nonexistent_returns_none(self):
        assert get_signal("does-not-exist") is None


class TestFeedbacks:
    def test_save_and_list(self):
        obs = _make_obs()
        save_observation(obs)
        fb = FeedbackRecord(observation_id=obs.observation_id, label="important")
        save_feedback(fb)
        feedbacks = list_feedbacks_for_observation(obs.observation_id)
        assert len(feedbacks) == 1
        assert feedbacks[0].label == "important"

    def test_no_feedbacks_returns_empty(self):
        feedbacks = list_feedbacks_for_observation("nonexistent")
        assert feedbacks == []


class TestClearAll:
    def test_clear_removes_everything(self):
        save_observation(_make_obs())
        save_signal(_make_signal())
        clear_all()
        assert list_all_observations() == []

    def test_healthcheck_returns_memory(self):
        result = storage_healthcheck()
        assert "ok" in result
