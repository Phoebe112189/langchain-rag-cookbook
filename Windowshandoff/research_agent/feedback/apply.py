from __future__ import annotations

from research_agent.schemas.models import FeedbackRecord, ResearchObservation
from research_agent.storage import (
    get_observation,
    save_feedback,
    save_observation,
)
from research_agent.observation.promotion import evaluate_promotion_candidate
from research_agent.utils import now_iso8601


def apply_feedback(
    observation_id: str,
    label: str,
    notes: str = "",
) -> ResearchObservation:
    """
    Record user feedback and update observation status accordingly.
    Raises ValueError if observation not found.
    """
    obs = get_observation(observation_id)
    if obs is None:
        raise ValueError(f"Observation '{observation_id}' not found")

    feedback = FeedbackRecord(
        observation_id=observation_id,
        label=label,
        notes=notes,
    )
    save_feedback(feedback)

    if label == "archived":
        updated = obs.model_copy(update={"status": "archived", "updated_at": now_iso8601()})
    elif label in ("important", "needs_investigation"):
        updated = evaluate_promotion_candidate(obs, user_label=label)
    elif label == "noise":
        from research_agent.observation.lifecycle import transition_status
        if obs.status not in ("archived",):
            updated = transition_status(obs, "weakened")
        else:
            updated = obs
    else:
        updated = obs

    save_observation(updated)
    return updated
