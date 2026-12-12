#!/usr/bin/env python3
"""
Lightweight query expansion (rule-based, no LLM).
Used to diversify rewritten queries for retrieval recall.
Also provides cross-lingual translation for bilingual retrieval.
"""
from __future__ import annotations

import re
from typing import Dict, List, Optional

# ── Cross-lingual translation (Chinese → English) ──────────────────────

_translation_cache: Dict[str, str] = {}
_translate_llm = None


def translate_query_to_english(query: str, llm=None) -> str:
    """Translate a Chinese query to English for cross-lingual retrieval.

    Returns the original query unchanged if it contains no Chinese characters
    or if translation fails.
    """
    if not re.search(r'[\u4e00-\u9fff]', query):
        return query

    if query in _translation_cache:
        return _translation_cache[query]

    global _translate_llm
    try:
        if llm is not None:
            _llm = llm
        elif _translate_llm is not None:
            _llm = _translate_llm
        else:
            from rag.llm_factory import build_primary_llm
            _translate_llm = build_primary_llm(temperature=0)
            _llm = _translate_llm

        from langchain_core.messages import HumanMessage
        resp = _llm.invoke([HumanMessage(content=(
            "Translate this financial research question to English. "
            "Keep entity names, ticker symbols, and numbers precise. "
            "Output ONLY the English translation, nothing else.\n\n"
            f"Question: {query}"
        ))])
        en = (resp.content if hasattr(resp, 'content') else str(resp)).strip()
        # Basic sanity: must be non-empty and not identical to input
        if en and len(en) > 5 and en != query:
            _translation_cache[query] = en
            return en
    except Exception:
        pass
    return query


_TEMPLATES = [
    "{q}",
    "{q} 影响",
    "{q} 风险",
    "{q} 机会",
    "{q} 竞争格局",
    "{q} 增长驱动",
    "{q} 估值",
    "{q} 供需",
]


def expand_query(query: str, entities: List[str], max_variants: int = 5) -> List[str]:
    q = (query or "").strip()
    if not q:
        return []
    base = q
    if entities:
        # add entity-focused variants
        ent = entities[0]
        base = f"{ent} {q}" if ent not in q else q

    variants: List[str] = []
    for tpl in _TEMPLATES:
        candidate = tpl.format(q=base).strip()
        if candidate and candidate not in variants:
            variants.append(candidate)
        if len(variants) >= max_variants:
            break
    return variants
