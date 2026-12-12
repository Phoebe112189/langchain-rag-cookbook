#!/usr/bin/env python3
from __future__ import annotations

import re
from typing import Iterable, Literal, Optional, Tuple

SentinelStatus = Literal["pass", "warn", "block"]

CAUSAL_ENTITY_TYPES = {
    "CAUSAL_CLAIM_FACT",
    "RISK_SCENARIO_FACT",
    "MACRO_POLICY_FACT",
    "RATING_RECOMMENDATION_FACT",
}

NUMERIC_REQUIRED_TYPES = {
    "FORECAST_FACT",
    "OBSERVED_METRIC_FACT",
    "VALUATION_FACT",
}

EVENT_MARKERS = [
    "launch", "release", "approval", "conference", "catalyst", "guide", "guidance",
    "发布", "上市", "获批", "会议", "催化", "指引", "落地",
]

PROPOSITION_MARKERS = [
    "pivot", "upside risk", "downside risk", "repricing", "soft landing", "hard landing",
    "policy easing", "policy tightening", "liquidity", "inflation expectation",
    "拐点", "上行风险", "下行风险", "再定价", "软着陆", "硬着陆", "流动性", "通胀预期", "超配", "低配",
]

PERIOD_PATTERNS = [
    re.compile(r"\b20\d{2}\b"),
    re.compile(r"\bQ[1-4]\b", re.IGNORECASE),
    re.compile(r"\bH[12]\b", re.IGNORECASE),
    re.compile(r"(?:年|季度|月)"),
]

VISUAL_PLACEHOLDER_PATTERNS = [
    re.compile(r"^\s*!\[[^\]]*\]\([^)]+\)\s*$"),
    re.compile(r"^\s*\[\]\([^)]+\)\s*$"),
    re.compile(r"^\s*<img[^>]*>\s*$", re.IGNORECASE),
]

RATING_TEMPLATE_MARKERS = [
    "reiterate rating", "rating:", "po:", "price:",
    "target price", "price target", "outperform", "overweight", "underweight", "buy", "sell", "hold",
]


def _contains_subject(sentence: str, subject: Optional[str], subject_aliases: Optional[Iterable[str]] = None) -> bool:
    s = (sentence or "").upper()
    sub = str(subject or "").strip().upper()
    if sub and sub in s:
        return True
    for a in subject_aliases or []:
        aa = str(a or "").strip().upper()
        if aa and aa in s:
            return True
    return False


def _doc_type_is_macro(doc_type: Optional[str]) -> bool:
    dt = str(doc_type or "").strip().lower()
    return any(x in dt for x in ["macro", "strategy", "conference"])


def _has_time_anchor(sentence: str, period: Optional[str]) -> bool:
    if str(period or "").strip():
        return True
    s = sentence or ""
    return any(p.search(s) for p in PERIOD_PATTERNS)


def _has_event_anchor(sentence: str) -> bool:
    low = (sentence or "").lower()
    return any(m in low for m in EVENT_MARKERS)


def _has_proposition_signal(sentence: str) -> bool:
    low = (sentence or "").lower()
    return any(m in low for m in PROPOSITION_MARKERS)


def _is_visual_element(sentence: str) -> bool:
    s = str(sentence or "").strip()
    if not s:
        return False
    return any(p.search(s) for p in VISUAL_PLACEHOLDER_PATTERNS)


def _is_rating_template(sentence: str) -> bool:
    low = str(sentence or "").lower()
    return any(m in low for m in RATING_TEMPLATE_MARKERS)


def apply_logic_sentinel(
    *,
    sentence: str,
    fact_type: str,
    subject: Optional[str],
    doc_type: Optional[str],
    has_numeric: bool,
    has_period: bool,
    keyword_hits: int,
    context_subject_available: bool = False,
    subject_aliases: Optional[Iterable[str]] = None,
) -> Tuple[SentinelStatus, str]:
    ftype = str(fact_type or "").strip().upper()
    is_macro = _doc_type_is_macro(doc_type)

    if _is_visual_element(sentence):
        return "pass", "visual_element_exempt"

    if ftype == "EVIDENCE_ONLY_FACT":
        has_structured_triplet = bool(subject and has_numeric and has_period)
        has_event = bool(subject and _has_event_anchor(sentence) and _has_time_anchor(sentence, None))
        if not has_structured_triplet and not has_event:
            if is_macro and _has_proposition_signal(sentence):
                return "warn", "evidence_only_proposition_macro"
            if is_macro:
                return "warn", "evidence_only_no_structure_macro"
            return "block", "evidence_only_no_structure"

    if ftype in CAUSAL_ENTITY_TYPES and subject:
        subject_present = _contains_subject(sentence, subject, subject_aliases=subject_aliases)
        if not subject_present:
            if ftype == "RATING_RECOMMENDATION_FACT" and _is_rating_template(sentence):
                return "pass", "rating_template_exempt"
            if context_subject_available:
                return "warn", "entity_grounding_context_resolved"
            if is_macro:
                return "warn", "entity_grounding_weak_macro"
            return "block", "entity_grounding_fail"

    if ftype in NUMERIC_REQUIRED_TYPES and (not has_numeric) and keyword_hits <= 1:
        if is_macro and _has_proposition_signal(sentence):
            return "warn", "numeric_missing_but_macro_proposition"
        return "warn", "numeric_required_missing"

    return "pass", "sentinel_pass"
