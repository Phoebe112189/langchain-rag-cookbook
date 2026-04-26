from __future__ import annotations

from datetime import datetime, timezone
from typing import Optional

from research_agent.schemas.models import ResearchObservation
from research_agent.utils import now_iso8601

_STALE_DAYS = 14

_ALLOWED_TRANSITIONS: dict[str, set[str]] = {
    "born": {"reinforced", "weakened", "promotion_candidate", "archive_candidate", "archived"},
    "reinforced": {"reinforced", "weakened", "promotion_candidate", "archive_candidate", "archived"},
    "weakened": {"reinforced", "weakened", "archive_candidate", "archived"},
    "mutated": {"reinforced", "weakened", "promotion_candidate", "archive_candidate", "archived"},
    "promotion_candidate": {"reinforced", "weakened", "archived"},
    "archive_candidate": {"archived", "reinforced"},
    "archived": set(),
}


def transition_status(
    observation: ResearchObservation,
    new_status: str,
) -> ResearchObservation:
    allowed = _ALLOWED_TRANSITIONS.get(observation.status, set())
    if new_status not in allowed:
        raise ValueError(
            f"Cannot transition from '{observation.status}' to '{new_status}'. "
            f"Allowed: {allowed}"
        )
    updates: dict = {"status": new_status, "updated_at": now_iso8601()}
    if new_status == "reinforced":
        updates["reinforcement_count"] = observation.reinforcement_count + 1
        updates["last_reinforced_at"] = now_iso8601()
    elif new_status == "weakened":
        updates["weakening_count"] = observation.weakening_count + 1
    return observation.model_copy(update=updates)


def auto_archive_check(
    observation: ResearchObservation,
    reference_time: Optional[str] = None,
) -> ResearchObservation:
    if observation.status == "archived":
        return observation
    ref = datetime.fromisoformat(reference_time) if reference_time else datetime.now(tz=timezone.utc)
    updated = datetime.fromisoformat(observation.updated_at)
    if updated.tzinfo is None:
        updated = updated.replace(tzinfo=timezone.utc)
    days_stale = (ref - updated).days
    if days_stale >= _STALE_DAYS and observation.status not in ("promotion_candidate",):
        return transition_status(observation, "archive_candidate")
    return observation
