from __future__ import annotations

from research_agent.schemas.models import ResearchObservation
from research_agent.observation.promotion import evaluate_promotion_candidate


class TestPathA:
    def test_important_label_promotes(self):
        obs = ResearchObservation(ticker="X", theme="t", status="reinforced")
        result = evaluate_promotion_candidate(obs, user_label="important")
        assert result.status == "promotion_candidate"

    def test_needs_investigation_promotes(self):
        obs = ResearchObservation(ticker="X", theme="t", status="reinforced")
        result = evaluate_promotion_candidate(obs, user_label="needs_investigation")
        assert result.status == "promotion_candidate"

    def test_already_candidate_stays(self):
        obs = ResearchObservation(ticker="X", theme="t", status="promotion_candidate")
        result = evaluate_promotion_candidate(obs, user_label="important")
        assert result.status == "promotion_candidate"

    def test_archived_not_promoted(self):
        obs = ResearchObservation(ticker="X", theme="t", status="archived")
        result = evaluate_promotion_candidate(obs, user_label="important")
        assert result.status == "archived"


class TestPathB:
    def _qualifying_obs(self) -> ResearchObservation:
        return ResearchObservation(
            ticker="X",
            theme="t",
            status="reinforced",
            source_count=3,
            reinforcement_count=2,
            graph_delta_available=True,
            weakening_count=0,
        )

    def test_path_b_promotes(self):
        obs = self._qualifying_obs()
        result = evaluate_promotion_candidate(obs)
        assert result.status == "promotion_candidate"

    def test_insufficient_sources(self):
        obs = self._qualifying_obs().model_copy(update={"source_count": 2})
        result = evaluate_promotion_candidate(obs)
        assert result.status != "promotion_candidate"

    def test_insufficient_reinforcements(self):
        obs = self._qualifying_obs().model_copy(update={"reinforcement_count": 1})
        result = evaluate_promotion_candidate(obs)
        assert result.status != "promotion_candidate"

    def test_no_graph_delta(self):
        obs = self._qualifying_obs().model_copy(update={"graph_delta_available": False})
        result = evaluate_promotion_candidate(obs)
        assert result.status != "promotion_candidate"

    def test_weakened_blocks_path_b(self):
        obs = self._qualifying_obs().model_copy(update={"status": "weakened", "weakening_count": 1})
        result = evaluate_promotion_candidate(obs)
        assert result.status != "promotion_candidate"
