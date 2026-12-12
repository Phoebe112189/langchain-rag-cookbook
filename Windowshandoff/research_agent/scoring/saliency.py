from __future__ import annotations

from research_agent.schemas.models import ResearchObservation

WEIGHTS = {
    "novelty": 0.35,
    "rarity": 0.30,
    "authority": 0.20,
    "graph": 0.15,
}

assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9, "WEIGHTS must sum to 1.0"


def compute_saliency_score(
    observation: ResearchObservation,
    novelty: float,
    rarity: float,
    authority: float,
) -> float:
    graph = 1.0 if observation.graph_delta_available else 0.0
    raw = (
        WEIGHTS["novelty"] * novelty
        + WEIGHTS["rarity"] * rarity
        + WEIGHTS["authority"] * authority
        + WEIGHTS["graph"] * graph
    )
    return max(0.0, min(1.0, raw))
