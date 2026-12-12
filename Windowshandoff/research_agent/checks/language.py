from __future__ import annotations

import re
from typing import List, NamedTuple

HARD_BAN: List[str] = [
    "强烈推荐买入",
    "必涨",
    "稳赚",
    "保证收益",
    "内部消息",
    "绝对涨",
    "建议卖出",
    "立即买入",
]

SOFT_BAN: List[str] = [
    "推荐",
    "买入",
    "卖出",
    "看涨",
    "看跌",
]

_NEGATION_PREFIX = re.compile(r"(不|未|没有|无需|不应|不要|不建议|不宜|不得)\s*$")


class LanguageCheckResult(NamedTuple):
    passed: bool
    violations: List[str]
    is_hard: bool


def check_forbidden_language(text: str) -> LanguageCheckResult:
    violations: List[str] = []
    is_hard = False

    for phrase in HARD_BAN:
        if phrase in text:
            violations.append(phrase)
            is_hard = True

    if is_hard:
        return LanguageCheckResult(passed=False, violations=violations, is_hard=True)

    for phrase in SOFT_BAN:
        pos = text.find(phrase)
        if pos == -1:
            continue
        prefix = text[max(0, pos - 5): pos]
        if _NEGATION_PREFIX.search(prefix):
            continue
        violations.append(phrase)

    passed = len(violations) == 0
    return LanguageCheckResult(passed=passed, violations=violations, is_hard=False)
