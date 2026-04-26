from __future__ import annotations

import random
from typing import Any, Dict, List

from research_agent.agent.observer import observer_agent_run
from research_agent.storage import clear_all, list_all_observations
from research_agent.training import TrainingModeConfig

_SAMPLE_SIZE = 500
_SUCCESS_THRESHOLD = 0.60


def run_historical_sample(
    documents: List[Dict[str, Any]],
    sample_size: int = _SAMPLE_SIZE,
    seed: int = 42,
) -> Dict[str, Any]:
    """
    Run a sample of historical documents through the observer pipeline.
    Returns success_rate and summary. success_rate >= 0.60 required before scaling.
    """
    clear_all()
    rng = random.Random(seed)
    sample = rng.sample(documents, min(sample_size, len(documents)))

    config = TrainingModeConfig(enabled=True)
    result = observer_agent_run(sample, training_config=config)

    total = result["signals_extracted"]
    above = result["above_threshold"]
    success_rate = above / total if total > 0 else 0.0

    observations = list_all_observations()
    promotion_rate = (
        result["promoted"] / len(observations) if observations else 0.0
    )

    return {
        "sample_size": len(sample),
        "signals_extracted": total,
        "above_threshold": above,
        "success_rate": round(success_rate, 3),
        "ready_to_scale": success_rate >= _SUCCESS_THRESHOLD,
        "promotion_rate": round(promotion_rate, 3),
        "observations_created": len(observations),
    }


if __name__ == "__main__":
    import json
    print("Pass a document list to run_historical_sample().")
    print(json.dumps({"status": "no_data"}, indent=2))
