from __future__ import annotations

from research_agent.training import (
    TrainingModeConfig,
    _DEFAULT_SALIENCY_THRESHOLD,
    _TRAINING_SALIENCY_THRESHOLD,
    get_saliency_threshold,
)


def test_default_threshold_without_config():
    threshold = get_saliency_threshold()
    assert threshold == _DEFAULT_SALIENCY_THRESHOLD


def test_training_mode_uses_lower_threshold():
    config = TrainingModeConfig(enabled=True)
    threshold = get_saliency_threshold(config)
    assert threshold == _TRAINING_SALIENCY_THRESHOLD
    assert threshold < _DEFAULT_SALIENCY_THRESHOLD


def test_training_mode_disabled_uses_default():
    config = TrainingModeConfig(enabled=False)
    threshold = get_saliency_threshold(config)
    assert threshold == _DEFAULT_SALIENCY_THRESHOLD


def test_override_threshold():
    config = TrainingModeConfig(enabled=True, saliency_threshold_override=0.1)
    threshold = get_saliency_threshold(config)
    assert threshold == 0.1


def test_none_config_uses_default():
    threshold = get_saliency_threshold(None)
    assert threshold == _DEFAULT_SALIENCY_THRESHOLD


def test_dataclass_defaults():
    config = TrainingModeConfig()
    assert config.enabled is False
    assert config.saliency_threshold_override is None
    assert config.max_observations_per_run == 100
