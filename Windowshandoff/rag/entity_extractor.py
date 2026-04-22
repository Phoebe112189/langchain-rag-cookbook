"""
Lightweight entity extractor for ingestion pipeline.
Uses master_entities.json to detect company mentions.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Any, Dict, List


_CN_ALIAS_FALLBACK = {
    "NVDA": ["英伟达", "英偉達"],
    "AAPL": ["苹果", "蘋果"],
    "TSM": ["台积电", "台積電"],
    "MSFT": ["微软", "微軟"],
    "AMZN": ["亚马逊", "亞馬遜"],
    "META": ["脸书", "臉書"],
    "AMD": ["超威", "超微"],
}


def _load_master_entities() -> Dict[str, Any]:
    root = Path(__file__).parent.parent
    path = root / "config" / "master_entities.json"
    if not path.exists():
        return {"companies": []}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {"companies": []}


def _build_entity_regexes(master_entities: Dict[str, Any]) -> List[Dict[str, Any]]:
    entities = []
    for comp in master_entities.get("companies", []) or []:
        ticker = str(comp.get("ticker", "")).upper().strip()
        if not ticker:
            continue
        name = comp.get("name") or ticker
        aliases = set([ticker])
        for key in ("name", "full_name"):
            v = comp.get(key)
            if v:
                aliases.add(str(v))
        for a in comp.get("aliases", []) or []:
            if a:
                aliases.add(str(a))
        for a in _CN_ALIAS_FALLBACK.get(ticker, []):
            aliases.add(a)
        # lookaround boundary to avoid CJK/Latin adjacency issues
        pattern = r"(?<![A-Za-z0-9])(" + "|".join([re.escape(a) for a in aliases]) + r")(?![A-Za-z0-9])"
        entities.append(
            {
                "ticker": ticker,
                "name": name,
                "regex": re.compile(pattern, re.IGNORECASE),
            }
        )
    return entities


_MASTER = _load_master_entities()
_REGEX_ENTITIES = _build_entity_regexes(_MASTER)


def extract_entities(text: str, max_entities: int = 50) -> List[Dict[str, Any]]:
    if not text:
        return []
    found: Dict[str, Dict[str, Any]] = {}
    for ent in _REGEX_ENTITIES:
        if ent["regex"].search(text):
            name = ent["name"]
            if name not in found:
                found[name] = {
                    "name": name,
                    "type": "Company",
                    "ticker": ent["ticker"],
                }
            if len(found) >= max_entities:
                break
    return list(found.values())


def extract_entities_for_doc(
    file_path: str,
    content: str,
    max_chars: int | None = None,
    max_entities: int = 50,
) -> List[Dict[str, Any]]:
    max_chars = max_chars or int(os.getenv("PIPELINE_ENTITY_EXTRACT_MAX_CHARS", "8000"))
    snippet = (content or "")[:max_chars]
    mixed = f"{file_path}\n{snippet}"
    return extract_entities(mixed, max_entities=max_entities)
