from __future__ import annotations

import math
from typing import Dict


def compute_signal_rarity(event_type: str, theme: str, counts: Dict[str, int]) -> float:
    """Returns rarity in [0, 1]: 1.0 = never seen, approaches 0 as count grows."""
    key = f"{event_type}::{theme}"
    count = counts.get(key, 0)
    return 1.0 / (1.0 + math.log1p(count))
