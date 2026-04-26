from __future__ import annotations

from research_agent.schemas.models import ResearchObservation
from research_agent.scoring.saliency import WEIGHTS, compute_saliency_score


def test_weights_sum_to_one():
    assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9


def test_weights_keys():
    assert set(WEIGHTS.keys()) == {"novelty", "rarity", "authority", "graph"}


def test_all_high_inputs():
    obs = ResearchObservation(ticker="X", theme="t", graph_delta_available=True)
    score = compute_saliency_score(obs, novelty=1.0, rarity=1.0, authority=1.0)
    assert abs(score - 1.0) < 1e-6


def test_all_zero_inputs():
    obs = ResearchObservation(ticker="X", theme="t", graph_delta_available=False)
    score = compute_saliency_score(obs, novelty=0.0, rarity=0.0, authority=0.0)
    assert score == 0.0


def test_no_graph_delta():
    obs = ResearchObservation(ticker="X", theme="t", graph_delta_available=False)
    score_no_graph = compute_saliency_score(obs, novelty=1.0, rarity=1.0, authority=1.0)
    obs2 = ResearchObservation(ticker="X", theme="t", graph_delta_available=True)
    score_with_graph = compute_saliency_score(obs2, novelty=1.0, rarity=1.0, authority=1.0)
    assert score_with_graph > score_no_graph


def test_score_clipped_to_unit_interval():
    obs = ResearchObservation(ticker="X", theme="t", graph_delta_available=True)
    score = compute_saliency_score(obs, novelty=2.0, rarity=2.0, authority=2.0)
    assert score <= 1.0


def test_score_not_negative():
    obs = ResearchObservation(ticker="X", theme="t", graph_delta_available=False)
    score = compute_saliency_score(obs, novelty=-1.0, rarity=-1.0, authority=-1.0)
    assert score >= 0.0


def test_weighted_formula():
    obs = ResearchObservation(ticker="X", theme="t", graph_delta_available=False)
    score = compute_saliency_score(obs, novelty=0.5, rarity=0.5, authority=0.5)
    expected = 0.35 * 0.5 + 0.30 * 0.5 + 0.20 * 0.5 + 0.15 * 0.0
    assert abs(score - expected) < 1e-6
