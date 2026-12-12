from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TrainingModeConfig:
    enabled: bool = False
    saliency_threshold_override: float | None = None
    max_observations_per_run: int = 100


_DEFAULT_SALIENCY_THRESHOLD = 0.45
_TRAINING_SALIENCY_THRESHOLD = 0.30


def get_saliency_threshold(config: TrainingModeConfig | None = None) -> float:
    if config and config.enabled:
        if config.saliency_threshold_override is not None:
            return config.saliency_threshold_override
        return _TRAINING_SALIENCY_THRESHOLD
    return _DEFAULT_SALIENCY_THRESHOLD
