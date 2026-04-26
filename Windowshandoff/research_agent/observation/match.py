from __future__ import annotations

from typing import List, Optional

from research_agent.schemas.models import RawSignal, ResearchObservation
from research_agent.storage import get_observations_by_ticker, save_observation
from research_agent.observation.lifecycle import transition_status
from research_agent.utils import now_iso8601


def match_or_create_observation(signal: RawSignal) -> ResearchObservation:
    """
    Find an existing observation for (ticker, theme) or create a new one.
    Reinforces on match, creates on miss.
    """
    existing = _find_match(signal.ticker, signal.theme)
    if existing is not None:
        updated = existing.model_copy(update={
            "signal_ids": existing.signal_ids + [signal.signal_id],
            "source_count": existing.source_count + 1,
            "updated_at": now_iso8601(),
        })
        if updated.status not in ("archived", "promotion_candidate"):
            updated = transition_status(updated, "reinforced")
        save_observation(updated)
        return updated

    obs = ResearchObservation(
        ticker=signal.ticker,
        theme=signal.theme,
        status="born",
        signal_ids=[signal.signal_id],
        source_count=1,
    )
    save_observation(obs)
    return obs


def _find_match(ticker: str, theme: str) -> Optional[ResearchObservation]:
    observations = get_observations_by_ticker(ticker)
    for obs in observations:
        if obs.theme == theme and obs.status != "archived":
            return obs
    return None
