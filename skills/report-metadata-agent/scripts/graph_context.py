#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List, Optional

FACT_TO_RULE_REL: Dict[str, List[str]] = {
    "RATING_RECOMMENDATION_FACT": ["RATING_ACTION"],
    "FORECAST_FACT": ["FORECAST_METRIC"],
    "SUPPLY_CHAIN_FACT": ["SUPPLIES", "MANUFACTURES"],
}

NEGATION_MARKERS = ["not", "no ", "without", "未", "并非", "不是", "无"]


def load_rule_candidates_for_doc(doc_id: str, rule_layer_path: Path) -> List[Dict[str, Any]]:
    if not doc_id or (not rule_layer_path.exists()):
        return []
    try:
        rows = json.loads(rule_layer_path.read_text(encoding="utf-8"))
    except Exception:
        return []
    if not isinstance(rows, list):
        return []

    for row in rows:
        if not isinstance(row, dict):
            continue
        if str(row.get("doc_id", "")).strip() != str(doc_id).strip():
            continue
        rl = row.get("rule_layer", {})
        if not isinstance(rl, dict):
            return []
        cands = rl.get("candidates", [])
        return cands if isinstance(cands, list) else []
    return []


def compute_graph_consistency(
    *,
    fact: Dict[str, Any],
    rule_candidates: List[Dict[str, Any]],
) -> Dict[str, Any]:
    if not isinstance(fact, dict):
        return {"consistency": "novel", "confidence_delta": 0.0, "matched_candidate": None}

    subject = str(fact.get("subject", "")).strip().upper()
    fact_type = str(fact.get("canonical_fact_type", "")).strip().upper()
    evidence = str(fact.get("evidence_text", "")).lower()
    wanted_rel = set(FACT_TO_RULE_REL.get(fact_type, []))

    if not subject or not rule_candidates or not wanted_rel:
        return {"consistency": "novel", "confidence_delta": 0.0, "matched_candidate": None}

    same_subject = [
        c for c in rule_candidates
        if isinstance(c, dict) and str(c.get("source_eid_candidate", "")).strip().upper() == subject
    ]
    if not same_subject:
        return {"consistency": "novel", "confidence_delta": 0.0, "matched_candidate": None}

    matches = [
        c for c in same_subject
        if str(c.get("relation_type_candidate", "")).strip().upper() in wanted_rel
        or str(c.get("mapped_enum_type", "")).strip().upper() in wanted_rel
    ]

    if matches:
        best = max(matches, key=lambda x: float(x.get("confidence_rule", 0) or 0))
        conf = float(best.get("confidence_rule", 0) or 0)
        delta = 0.03 if conf >= 0.85 else 0.02
        return {
            "consistency": "aligned",
            "confidence_delta": round(delta, 4),
            "matched_candidate": {
                "relation_type_candidate": best.get("relation_type_candidate"),
                "mapped_enum_type": best.get("mapped_enum_type"),
                "confidence_rule": best.get("confidence_rule"),
                "evidence": str(best.get("evidence", ""))[:220],
            },
        }

    # Soft conflict: subject has graph relations but fact likely negates mapped meaning.
    if any(m in evidence for m in NEGATION_MARKERS):
        return {"consistency": "conflicting", "confidence_delta": -0.03, "matched_candidate": None}

    return {"consistency": "novel", "confidence_delta": 0.0, "matched_candidate": None}


def build_graph_context_block(rule_candidates: List[Dict[str, Any]], max_items: int = 6) -> str:
    if not rule_candidates:
        return ""
    lines = ["图谱上下文（软证据）:"]
    kept = 0
    for c in rule_candidates:
        if not isinstance(c, dict):
            continue
        src = str(c.get("source_eid_candidate", "")).strip()
        rel = str(c.get("relation_type_candidate", "")).strip()
        mapped = str(c.get("mapped_enum_type", "")).strip()
        conf = float(c.get("confidence_rule", 0) or 0)
        evd = str(c.get("evidence", "")).strip().replace("\n", " ")[:120]
        if not src or not rel:
            continue
        lines.append(f"- {src} -> {rel} ({mapped}, conf={conf:.2f}) evidence={evd}")
        kept += 1
        if kept >= max_items:
            break
    lines.append("规则候选仅作辅助参考，不是真相来源；缺失匹配不应直接否定事实。")
    return "\n".join(lines) + "\n"
