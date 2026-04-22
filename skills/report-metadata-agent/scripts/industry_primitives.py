#!/usr/bin/env python3
from __future__ import annotations

import importlib.util
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple

SLOT_FACT_TYPE_AFFINITY: Dict[str, Set[str]] = {
    "CAPEX_ALLOCATION": {"FORECAST_FACT", "OBSERVED_METRIC_FACT"},
    "AI_ROI": {"CAUSAL_CLAIM_FACT", "COMPARATIVE_FACT"},
    "CAPACITY_BOTTLENECK": {"SUPPLY_CHAIN_FACT", "RISK_SCENARIO_FACT"},
    "SUPPLY_CHAIN_CONSTRAINT": {"SUPPLY_CHAIN_FACT", "RISK_SCENARIO_FACT"},
    "RATE_PATH": {"MACRO_POLICY_FACT"},
    "INFLATION_EXPECTATION": {"MACRO_POLICY_FACT", "RISK_SCENARIO_FACT"},
    "EXPECTATION_GAP": {"RATING_RECOMMENDATION_FACT", "FORECAST_FACT"},
    "EARNINGS_EXPECTATION": {"FORECAST_FACT", "OBSERVED_METRIC_FACT"},
    "GUIDANCE_SURPRISE": {"FORECAST_FACT", "RATING_RECOMMENDATION_FACT"},
    "HBM_ROADMAP": {"SUPPLY_CHAIN_FACT", "EVENT_CATALYST_FACT"},
    "NODE_TRANSITION": {"SUPPLY_CHAIN_FACT", "EVENT_CATALYST_FACT"},
}

SLOT_BONUS: Dict[str, float] = {
    "CAPEX_ALLOCATION": 0.04,
    "AI_ROI": 0.03,
    "CAPACITY_BOTTLENECK": 0.04,
    "SUPPLY_CHAIN_CONSTRAINT": 0.04,
    "RATE_PATH": 0.03,
    "INFLATION_EXPECTATION": 0.03,
    "EXPECTATION_GAP": 0.03,
    "EARNINGS_EXPECTATION": 0.03,
    "GUIDANCE_SURPRISE": 0.03,
    "HBM_ROADMAP": 0.03,
    "NODE_TRANSITION": 0.03,
}


class PrimitiveRegistry:
    def __init__(self, entities: Dict[str, Dict[str, Any]], scenarios: Dict[str, str]):
        self.entities = entities
        self.scenarios = scenarios
        self.alias_to_eid: Dict[str, str] = {}
        for eid, ent in entities.items():
            self.alias_to_eid[eid.upper()] = eid
            for a in ent.get("aliases", []) or []:
                key = str(a or "").strip().upper()
                if key:
                    self.alias_to_eid[key] = eid

    def resolve_eid(self, ticker_or_alias: Optional[str]) -> Optional[str]:
        key = str(ticker_or_alias or "").strip().upper()
        if not key:
            return None
        return self.alias_to_eid.get(key)

    def resolve_sector(self, ticker_or_alias: Optional[str]) -> Optional[str]:
        eid = self.resolve_eid(ticker_or_alias)
        if not eid:
            return None
        ent = self.entities.get(eid, {})
        sec = str(ent.get("sector", "")).strip()
        return sec or None

    def get_slots(self, ticker_or_alias: Optional[str]) -> List[str]:
        eid = self.resolve_eid(ticker_or_alias)
        if not eid:
            return []
        ent = self.entities.get(eid, {})
        slots = ent.get("slots", [])
        return [str(s).strip() for s in slots if str(s).strip()]


def load_primitive_registry(repo_root: Path) -> PrimitiveRegistry:
    path = repo_root / "config" / "master_entities2.py"
    spec = importlib.util.spec_from_file_location("master_entities2", str(path))
    if not spec or not spec.loader:
        return PrimitiveRegistry({}, {})
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[attr-defined]
    entities = getattr(mod, "MASTER_ENTITIES2", {})
    scenarios = getattr(mod, "PRESET_SCENARIOS", {})
    if not isinstance(entities, dict):
        entities = {}
    if not isinstance(scenarios, dict):
        scenarios = {}
    return PrimitiveRegistry(entities, scenarios)


def compute_industry_bonus(
    *,
    fact_type: str,
    slots: List[str],
    bonus_cap: float = 0.08,
) -> Tuple[float, List[str]]:
    ftype = str(fact_type or "").strip().upper()
    total = 0.0
    matched: List[str] = []
    for slot in slots:
        s = str(slot).strip().upper()
        if not s:
            continue
        affinity = SLOT_FACT_TYPE_AFFINITY.get(s, set())
        if ftype in affinity:
            total += float(SLOT_BONUS.get(s, 0.02))
            matched.append(s)
    if total <= 0:
        return 0.0, []
    return min(total, bonus_cap), matched


def annotate_fact_with_industry_context(
    *,
    fact: Dict[str, Any],
    registry: PrimitiveRegistry,
    ticker_or_alias: Optional[str],
) -> Dict[str, Any]:
    slots = registry.get_slots(ticker_or_alias)
    sector = registry.resolve_sector(ticker_or_alias)
    bonus, matched_slots = compute_industry_bonus(
        fact_type=str(fact.get("canonical_fact_type", "")),
        slots=slots,
    )
    out = dict(fact)
    out["industry_context"] = {
        "ticker": ticker_or_alias,
        "sector": sector,
        "slots": slots,
        "matched_slots": matched_slots,
        "confidence_bonus": round(float(bonus), 4),
    }
    return out
