from __future__ import annotations

import re
from dataclasses import dataclass
from enum import Enum
from typing import Iterable, List

from .contracts import ContextEventType, RetentionClass


class WriteClass(str, Enum):
    MUST_FULL_WRITE = "must_full_write"
    SUMMARY_ONLY = "summary_only"
    IGNORE = "ignore"
    AUTO = "auto"


@dataclass
class ClassificationResult:
    write_class: WriteClass
    reason: str
    retention_class: RetentionClass
    importance: int
    extra_tags: List[str]


_MUST_TAGS = {
    "must_full_write",
    "full_write",
    "decision_complete_plan",
    "adr",
    "architecture_decision",
    "review_findings",
    "failure_mode",
    "checklist",
    "acceptance_criteria",
    "migration",
    "runbook",
    "handoff",
    "transcript_full",
    "expensive_exploration",
}

_IGNORE_TAGS = {"ignore", "noise", "chitchat", "status_only", "heartbeat"}

_IGNORE_PATTERNS = [
    r"^\s*(ok|okay|thanks|thx|收到|好的|继续|嗯|明白)\s*$",
    r"^\s*(继续|继续吧|好的继续|已完成|done)\s*$",
]

_PLAN_PATTERNS = [
    r"\bdecision[-_\s]*complete\b",
    r"\bimplementation plan\b",
    r"\bacceptance criteria\b",
    r"\brunbook\b",
    r"\bmigration\b",
    r"\bphase[s]?\b",
    r"\btrade[- ]?off\b",
    r"\bconstraint[s]?\b",
    r"\b接口\b",
    r"\b约束\b",
    r"\b取舍\b",
    r"\b阶段\b",
]

_ADR_PATTERNS = [
    r"\badr\b",
    r"\barchitecture decision\b",
    r"\bwhy not\b",
    r"\b为什么不用\b",
    r"\bdata model\b",
    r"\bschema\b",
    r"\btrading_documents\b",
    r"\btrading_sections\b",
    r"\btrading_events\b",
    r"\btrading_chunks\b",
]

_FINDINGS_PATTERNS = [
    r"\bfailure mode\b",
    r"\b失效模式\b",
    r"\broot cause\b",
    r"\bblocker\b",
    r"\bmetadata agent\b",
    r"\bprimary_ticker\b",
    r"\bmarkdown\b",
]

_ARTIFACT_PATTERNS = [
    r"\btranscript\b",
    r"\bchecklist\b",
    r"\bacceptance criteria\b",
    r"\brunbook\b",
    r"\bmigration guide\b",
    r"\bhandoff\b",
]

_EXPLORE_PATTERNS = [
    r"\brepo truth\b",
    r"\bevidence chain\b",
    r"\b实跑\b",
    r"\b定位\b",
    r"\b探索\b",
    r"\bexpensive exploration\b",
]


def _normalize_tags(tags: Iterable[str] | None) -> List[str]:
    out: List[str] = []
    seen = set()
    for raw in tags or []:
        tag = str(raw or "").strip().lower()
        if not tag or tag in seen:
            continue
        seen.add(tag)
        out.append(tag)
    return out


def _matches_any(patterns: List[str], text: str) -> bool:
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)


def classify_chat_content(
    *,
    user_text: str,
    assistant_text: str,
    topic_tags: Iterable[str] | None = None,
    requested_write_class: str | None = None,
) -> ClassificationResult:
    requested = (requested_write_class or WriteClass.AUTO.value).strip().lower()
    if requested in {WriteClass.MUST_FULL_WRITE.value, WriteClass.SUMMARY_ONLY.value, WriteClass.IGNORE.value}:
        return _direct_choice(WriteClass(requested), reason=f"manual:{requested}")

    tags = _normalize_tags(topic_tags)
    tag_set = set(tags)
    text = f"{user_text}\n{assistant_text}".strip()
    text_lower = text.lower()

    if tag_set & _IGNORE_TAGS:
        return _direct_choice(WriteClass.IGNORE, reason="tag:ignore")
    if len(text.strip()) <= 120 and any(re.search(p, text_lower) for p in _IGNORE_PATTERNS):
        return _direct_choice(WriteClass.IGNORE, reason="low_density_chitchat")
    if tag_set & _MUST_TAGS:
        return _direct_choice(WriteClass.MUST_FULL_WRITE, reason="tag:must_full")

    bullets = len(re.findall(r"^\s*[-*]\s+", text, flags=re.MULTILINE))
    numbered = len(re.findall(r"^\s*\d+\.\s+", text, flags=re.MULTILINE))

    if _matches_any(_PLAN_PATTERNS, text_lower) and (bullets + numbered >= 3):
        return ClassificationResult(
            write_class=WriteClass.MUST_FULL_WRITE,
            reason="decision_complete_plan",
            retention_class=RetentionClass.LONG,
            importance=92,
            extra_tags=["decision_complete_plan"],
        )
    if _matches_any(_ADR_PATTERNS, text_lower):
        return ClassificationResult(
            write_class=WriteClass.MUST_FULL_WRITE,
            reason="architecture_decision",
            retention_class=RetentionClass.LONG,
            importance=90,
            extra_tags=["adr", "architecture_decision"],
        )
    if _matches_any(_FINDINGS_PATTERNS, text_lower) and (bullets + numbered >= 2):
        return ClassificationResult(
            write_class=WriteClass.MUST_FULL_WRITE,
            reason="high_density_findings",
            retention_class=RetentionClass.MEDIUM,
            importance=88,
            extra_tags=["review_findings", "failure_mode"],
        )
    if _matches_any(_ARTIFACT_PATTERNS, text_lower):
        return ClassificationResult(
            write_class=WriteClass.MUST_FULL_WRITE,
            reason="reusable_artifact",
            retention_class=RetentionClass.LONG,
            importance=86,
            extra_tags=["reusable_artifact"],
        )
    if _matches_any(_EXPLORE_PATTERNS, text_lower) and len(text) >= 500:
        return ClassificationResult(
            write_class=WriteClass.MUST_FULL_WRITE,
            reason="expensive_exploration",
            retention_class=RetentionClass.MEDIUM,
            importance=84,
            extra_tags=["expensive_exploration"],
        )
    return _direct_choice(WriteClass.SUMMARY_ONLY, reason="default_summary_only")


def classify_terminal_content(
    *,
    command_text: str,
    combined_output: str,
    exit_code: int,
    topic_tags: Iterable[str] | None = None,
    requested_write_class: str | None = None,
) -> ClassificationResult:
    requested = (requested_write_class or WriteClass.AUTO.value).strip().lower()
    if requested in {WriteClass.MUST_FULL_WRITE.value, WriteClass.SUMMARY_ONLY.value, WriteClass.IGNORE.value}:
        return _direct_choice(WriteClass(requested), reason=f"manual:{requested}")

    tags = _normalize_tags(topic_tags)
    if set(tags) & _IGNORE_TAGS:
        return _direct_choice(WriteClass.IGNORE, reason="tag:ignore")
    if set(tags) & _MUST_TAGS:
        return _direct_choice(WriteClass.MUST_FULL_WRITE, reason="tag:must_full")

    output_lower = combined_output.lower()
    has_error = (
        exit_code != 0
        or "traceback" in output_lower
        or "error" in output_lower
        or "failed" in output_lower
    )
    if has_error:
        return ClassificationResult(
            write_class=WriteClass.MUST_FULL_WRITE,
            reason="failure_evidence",
            retention_class=RetentionClass.MEDIUM,
            importance=82,
            extra_tags=["failure_evidence"],
        )
    if len(combined_output.strip()) < 80 and command_text.strip():
        return _direct_choice(WriteClass.SUMMARY_ONLY, reason="short_success_log")
    return _direct_choice(WriteClass.SUMMARY_ONLY, reason="default_summary_only")


def classify_event(
    *,
    event_type: ContextEventType,
    topic_tags: Iterable[str] | None = None,
    text_a: str = "",
    text_b: str = "",
    command_text: str = "",
    exit_code: int = 0,
    requested_write_class: str | None = None,
) -> ClassificationResult:
    if event_type == ContextEventType.CHAT_TURN:
        return classify_chat_content(
            user_text=text_a,
            assistant_text=text_b,
            topic_tags=topic_tags,
            requested_write_class=requested_write_class,
        )
    if event_type in {ContextEventType.TERMINAL_COMMAND, ContextEventType.TERMINAL_OUTPUT_CHUNK}:
        return classify_terminal_content(
            command_text=command_text,
            combined_output=text_a or text_b,
            exit_code=exit_code,
            topic_tags=topic_tags,
            requested_write_class=requested_write_class,
        )
    return _direct_choice(WriteClass.SUMMARY_ONLY, reason="non_chat_terminal_default")


def _direct_choice(choice: WriteClass, reason: str) -> ClassificationResult:
    if choice == WriteClass.MUST_FULL_WRITE:
        return ClassificationResult(
            write_class=choice,
            reason=reason,
            retention_class=RetentionClass.LONG,
            importance=90,
            extra_tags=[choice.value],
        )
    if choice == WriteClass.IGNORE:
        return ClassificationResult(
            write_class=choice,
            reason=reason,
            retention_class=RetentionClass.SHORT,
            importance=0,
            extra_tags=[choice.value],
        )
    return ClassificationResult(
        write_class=WriteClass.SUMMARY_ONLY,
        reason=reason,
        retention_class=RetentionClass.SHORT,
        importance=35,
        extra_tags=[WriteClass.SUMMARY_ONLY.value],
    )
