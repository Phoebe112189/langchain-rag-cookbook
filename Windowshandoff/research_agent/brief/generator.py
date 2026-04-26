from __future__ import annotations

from typing import List

from research_agent.schemas.models import DailyBrief, ResearchObservation
from research_agent.storage import list_all_observations
from research_agent.utils import now_iso8601

_TOP_N = 5
_MIN_SALIENCY = 0.3


def generate_daily_brief(ticker: str, date: str) -> DailyBrief:
    all_obs = list_all_observations()
    candidates = [
        o for o in all_obs
        if o.ticker == ticker
        and o.status not in ("archived",)
        and o.saliency_score >= _MIN_SALIENCY
    ]
    # Quality over quantity: rank by saliency, take top N
    ranked = sorted(candidates, key=lambda o: o.saliency_score, reverse=True)[:_TOP_N]
    top_ids = [o.observation_id for o in ranked]
    summary = _build_summary(ranked)
    total_signals = sum(len(o.signal_ids) for o in ranked)

    return DailyBrief(
        date=date,
        ticker=ticker,
        top_observations=top_ids,
        summary=summary,
        signal_count=total_signals,
        generated_at=now_iso8601(),
    )


def _build_summary(observations: List[ResearchObservation]) -> str:
    if not observations:
        return "暂无高显著度观测。"
    parts = []
    for obs in observations:
        parts.append(f"[{obs.theme}] 显著度={obs.saliency_score:.2f} 状态={obs.status}")
    return "；".join(parts)
