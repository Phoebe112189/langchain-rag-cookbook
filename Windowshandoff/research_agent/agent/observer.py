from __future__ import annotations

from typing import Any, Dict, List

from research_agent.schemas.models import RawSignal, ResearchObservation
from research_agent.extraction.events import extract_events
from research_agent.observation.match import match_or_create_observation
from research_agent.observation.promotion import evaluate_promotion_candidate
from research_agent.observation.lifecycle import auto_archive_check
from research_agent.scoring.saliency import compute_saliency_score
from research_agent.scoring.rarity import compute_signal_rarity
from research_agent.storage import save_observation, list_all_observations
from research_agent.checks.language import check_forbidden_language
from research_agent.training import TrainingModeConfig, get_saliency_threshold
from research_agent.utils import now_iso8601


def observer_agent_run(
    documents: List[Dict[str, Any]],
    training_config: TrainingModeConfig | None = None,
) -> Dict[str, Any]:
    """
    Main pipeline: extract events → match/create observations → score → promote/archive.

    Each document dict needs: text, source_doc_id, publish_date.
    Returns a run summary dict.
    """
    threshold = get_saliency_threshold(training_config)
    all_signals: List[RawSignal] = []
    language_violations: List[str] = []

    for doc in documents:
        text = doc.get("text", "")
        check_result = check_forbidden_language(text)
        if not check_result.passed:
            language_violations.append(doc.get("source_doc_id", "unknown"))
            if check_result.is_hard:
                continue

        signals = extract_events(
            text=text,
            source_doc_id=doc.get("source_doc_id", "unknown"),
            publish_date=doc.get("publish_date", now_iso8601()[:10]),
        )
        all_signals.extend(signals)

    type_theme_counts: Dict[str, int] = {}
    processed_observations: List[ResearchObservation] = []

    for signal in all_signals:
        key = f"{signal.event_type}::{signal.theme}"
        type_theme_counts[key] = type_theme_counts.get(key, 0) + 1

    for signal in all_signals:
        obs = match_or_create_observation(signal)

        rarity = compute_signal_rarity(signal.event_type, signal.theme, type_theme_counts)
        novelty = 1.0 / (1.0 + obs.reinforcement_count * 0.5)
        authority = min(1.0, signal.confidence)

        score = compute_saliency_score(obs, novelty=novelty, rarity=rarity, authority=authority)
        obs = obs.model_copy(update={"saliency_score": score, "updated_at": now_iso8601()})
        obs = evaluate_promotion_candidate(obs)
        obs = auto_archive_check(obs)
        save_observation(obs)
        processed_observations.append(obs)

    promoted = [o for o in processed_observations if o.status == "promotion_candidate"]
    above_threshold = [o for o in processed_observations if o.saliency_score >= threshold]

    return {
        "signals_extracted": len(all_signals),
        "observations_processed": len(processed_observations),
        "promoted": len(promoted),
        "above_threshold": len(above_threshold),
        "language_violations": len(language_violations),
        "threshold": threshold,
    }
