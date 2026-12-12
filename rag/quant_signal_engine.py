"""
Signal fusion rules for phase-1 quant assistant.

Design constraints:
1) Structured factors are primary.
2) Visual overlays can only adjust confidence / trigger review.
3) Sub-5B names should not independently drive directional calls.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List


@dataclass(frozen=True)
class StructuredSignal:
    key: str
    score: float
    label: str


@dataclass(frozen=True)
class VisualSignal:
    key: str
    score: float
    label: str
    market_cap_bucket: str = "unknown"


def fuse_signals(
    structured: Iterable[StructuredSignal],
    visual: Iterable[VisualSignal],
) -> Dict[str, object]:
    structured_list = list(structured)
    visual_list = list(visual)
    if not structured_list:
        return {
            "direction": "insufficient_structured_data",
            "confidence": 0.0,
            "reason": "visual_only_not_allowed",
        }

    base_score = sum(s.score for s in structured_list) / len(structured_list)
    visual_scores: List[float] = []
    for item in visual_list:
        if item.market_cap_bucket in {"2b_to_5b", "sub_5b"}:
            # Keep small-cap overlays for breadth context only.
            continue
        visual_scores.append(item.score)

    if visual_scores:
        overlay = sum(visual_scores) / len(visual_scores)
    else:
        overlay = 0.0

    # Visual overlay can adjust confidence but should not dominate direction.
    fused_score = (0.8 * base_score) + (0.2 * overlay)
    confidence = min(1.0, max(0.0, abs(fused_score)))

    if fused_score > 0.1:
        direction = "risk_on_bias"
    elif fused_score < -0.1:
        direction = "risk_off_bias"
    else:
        direction = "mixed_or_neutral"

    return {
        "direction": direction,
        "fused_score": round(fused_score, 4),
        "confidence": round(confidence, 4),
        "structured_count": len(structured_list),
        "visual_count": len(visual_list),
    }

