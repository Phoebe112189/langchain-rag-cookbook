from __future__ import annotations

from research_agent.schemas.models import ResearchObservation
from research_agent.observation.lifecycle import transition_status


_MIN_SOURCES = 3
_MIN_REINFORCEMENTS = 2


def evaluate_promotion_candidate(
    observation: ResearchObservation,
    user_label: str | None = None,
) -> ResearchObservation:
    """
    Path A: user labels as important or needs_investigation.
    Path B: system criteria — ≥3 sources, ≥2 reinforcements, graph delta available, not weakened.
    """
    if observation.status == "archived":
        return observation

    # Path A — user signal overrides
    if user_label in ("important", "needs_investigation"):
        if observation.status != "promotion_candidate":
            return transition_status(observation, "promotion_candidate")
        return observation

    # Path B — system criteria
    path_b = (
        observation.source_count >= _MIN_SOURCES
        and observation.reinforcement_count >= _MIN_REINFORCEMENTS
        and observation.graph_delta_available
        and observation.status != "weakened"
        and observation.weakening_count == 0
    )
    if path_b and observation.status != "promotion_candidate":
        return transition_status(observation, "promotion_candidate")

    return observation
