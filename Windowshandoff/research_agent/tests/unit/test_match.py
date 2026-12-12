from __future__ import annotations

from research_agent.schemas.models import RawSignal, ResearchObservation
from research_agent.storage import get_observations_by_ticker, save_observation
from research_agent.observation.match import match_or_create_observation


def _make_signal(ticker: str = "600519", theme: str = "营收增长") -> RawSignal:
    return RawSignal(
        source_doc_id="doc1",
        ticker=ticker,
        event_type="earnings",
        theme=theme,
        summary="test",
        confidence=0.8,
        publish_date="2024-01-01",
    )


class TestMatchOrCreate:
    def test_creates_new_observation(self):
        sig = _make_signal()
        obs = match_or_create_observation(sig)
        assert obs.ticker == "600519"
        assert obs.theme == "营收增长"
        assert obs.status == "born"

    def test_signal_in_observation(self):
        sig = _make_signal()
        obs = match_or_create_observation(sig)
        assert sig.signal_id in obs.signal_ids

    def test_reinforces_existing(self):
        sig1 = _make_signal()
        obs1 = match_or_create_observation(sig1)
        sig2 = _make_signal()
        obs2 = match_or_create_observation(sig2)
        assert obs2.observation_id == obs1.observation_id
        assert obs2.status == "reinforced"

    def test_different_theme_creates_new(self):
        sig1 = _make_signal(theme="theme_a")
        sig2 = _make_signal(theme="theme_b")
        obs1 = match_or_create_observation(sig1)
        obs2 = match_or_create_observation(sig2)
        assert obs1.observation_id != obs2.observation_id

    def test_source_count_increments(self):
        sig1 = _make_signal()
        match_or_create_observation(sig1)
        sig2 = _make_signal()
        obs2 = match_or_create_observation(sig2)
        assert obs2.source_count == 2

    def test_archived_obs_not_matched(self):
        obs = ResearchObservation(ticker="600519", theme="营收增长", status="archived")
        save_observation(obs)
        sig = _make_signal()
        new_obs = match_or_create_observation(sig)
        assert new_obs.observation_id != obs.observation_id
        assert new_obs.status == "born"
