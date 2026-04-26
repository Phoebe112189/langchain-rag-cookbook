from __future__ import annotations

import math

from research_agent.scoring.rarity import compute_signal_rarity


def test_unseen_signal_rarity_is_one():
    rarity = compute_signal_rarity("earnings", "营收增长", {})
    assert abs(rarity - 1.0) < 1e-6


def test_rarity_decreases_with_count():
    counts = {"earnings::营收增长": 10}
    r = compute_signal_rarity("earnings", "营收增长", counts)
    assert r < 1.0
    assert r > 0.0


def test_rarity_formula():
    counts = {"earnings::营收增长": 5}
    r = compute_signal_rarity("earnings", "营收增长", counts)
    expected = 1.0 / (1.0 + math.log1p(5))
    assert abs(r - expected) < 1e-9


def test_different_types_independent():
    counts = {"earnings::主题": 100}
    r = compute_signal_rarity("analyst", "主题", counts)
    assert abs(r - 1.0) < 1e-6


def test_rarity_never_zero():
    counts = {"earnings::t": 10**9}
    r = compute_signal_rarity("earnings", "t", counts)
    assert r > 0.0


def test_rarity_at_count_one():
    counts = {"e::t": 1}
    r = compute_signal_rarity("e", "t", counts)
    assert abs(r - 1.0 / (1.0 + math.log1p(1))) < 1e-9
