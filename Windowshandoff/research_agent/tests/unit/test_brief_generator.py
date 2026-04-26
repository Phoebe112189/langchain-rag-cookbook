from __future__ import annotations

from research_agent.schemas.models import ResearchObservation
from research_agent.storage import save_observation
from research_agent.brief.generator import generate_daily_brief


def _make_obs(ticker: str, theme: str, score: float, status: str = "reinforced") -> ResearchObservation:
    obs = ResearchObservation(ticker=ticker, theme=theme, status=status, saliency_score=score)
    save_observation(obs)
    return obs


class TestGenerateDailyBrief:
    def test_empty_store_returns_brief(self):
        brief = generate_daily_brief("600519", "2024-01-01")
        assert brief.ticker == "600519"
        assert brief.date == "2024-01-01"
        assert brief.top_observations == []
        assert "暂无" in brief.summary

    def test_top_n_by_saliency(self):
        for i in range(7):
            _make_obs("600519", f"theme_{i}", score=i * 0.1)
        brief = generate_daily_brief("600519", "2024-01-01")
        assert len(brief.top_observations) <= 5

    def test_archived_excluded(self):
        _make_obs("600519", "archived_theme", score=0.9, status="archived")
        brief = generate_daily_brief("600519", "2024-01-01")
        assert len(brief.top_observations) == 0

    def test_only_target_ticker(self):
        _make_obs("600519", "theme_a", score=0.8)
        _make_obs("000858", "theme_b", score=0.9)
        brief = generate_daily_brief("600519", "2024-01-01")
        assert len(brief.top_observations) == 1

    def test_below_min_saliency_excluded(self):
        _make_obs("600519", "low_score", score=0.1)
        brief = generate_daily_brief("600519", "2024-01-01")
        assert len(brief.top_observations) == 0

    def test_brief_has_metadata(self):
        brief = generate_daily_brief("600519", "2024-01-01")
        assert brief.metadata["namespace"] == "research_agent"
