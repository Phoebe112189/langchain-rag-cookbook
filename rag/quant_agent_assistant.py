"""
Independent quant assistant graph (phase-1).

Input:
  {"messages":[{"role":"user","content":"..."}]}

Output:
  Strategy draft with:
    - structured factors summary
    - visual overlay summary
    - confidence / constraints
"""

from __future__ import annotations

import os
import re
from typing import Dict, List, Optional, TypedDict

from langchain_core.messages import AIMessage
from langgraph.graph import END, START, StateGraph

from rag.harness.integrations import emit_run_summary_event
from rag.quant_data_adapter import QuantDataAdapter
from rag.sql_executor import SqlExecutor
from rag.structured_query import QueryPlan, grouped_count, latest_value, run_plan, rows_by, scalar


class QuantAgentState(TypedDict, total=False):
    messages: List[dict]
    user_query: str
    trade_date: str
    bundle_id: str
    structured_summary: Dict[str, object]
    visual_summary: Dict[str, object]
    strategy_draft: str
    summary_publish_path: str


def _extract_trade_date(query: str) -> Optional[str]:
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", query)
    return m.group(1) if m else None


def _db_path() -> str:
    env = os.getenv("QUANT_STRUCTURED_DB_PATH", "").strip()
    if env:
        return env
    return str(QuantDataAdapter().db_path)


_EXECUTORS: Dict[str, SqlExecutor] = {}


def _executor() -> SqlExecutor:
    """按库路径缓存执行器；所有结构化查询统一走只读门禁 + 审计。"""
    path = _db_path()
    executor = _EXECUTORS.get(path)
    if executor is None:
        executor = SqlExecutor(db_path=path)
        _EXECUTORS[path] = executor
    return executor


def _fetch_latest_trade_date() -> Optional[str]:
    plan = latest_value("market_regime_factor_daily", "trade_date")
    return scalar(plan, _executor())


def _fetch_latest_bundle() -> Optional[str]:
    plan = rows_by(
        "visual_snapshot_bundle",
        ["snapshot_bundle_id"],
        {"bundle_status": "complete"},
        [("captured_at", "desc")],
        limit=1,
    )
    result = run_plan(plan, _executor())
    if not result.ok or not result.rows:
        return None
    return result.rows[0]["snapshot_bundle_id"]


def parse_user_intent(state: QuantAgentState) -> QuantAgentState:
    messages = state.get("messages", [])
    query = ""
    if messages:
        last = messages[-1]
        query = str(last.get("content", ""))
    return {
        "user_query": query,
        "trade_date": _extract_trade_date(query) or "",
    }


def load_structured_data(state: QuantAgentState) -> QuantAgentState:
    executor = _executor()
    trade_date = state.get("trade_date") or _fetch_latest_trade_date()
    if not trade_date:
        return {"structured_summary": {"status": "missing", "reason": "no_factor_rows"}}

    regime = run_plan(
        rows_by(
            "market_regime_factor_daily",
            ["regime_score", "valuation_pressure", "liquidity_pressure"],
            {"trade_date": trade_date},
            limit=1,
        ),
        executor,
    )
    market = regime.rows[0] if regime.ok and regime.rows else None

    heat = run_plan(
        rows_by(
            "industry_heat_factor_daily",
            ["industry_name", "heat_score"],
            {"snapshot_date": trade_date},
            [("heat_score", "desc")],
            limit=5,
        ),
        executor,
    )
    top_heat = [
        {"industry": r["industry_name"], "heat": r["heat_score"]}
        for r in (heat.rows if heat.ok else [])
    ]

    momentum = run_plan(
        rows_by(
            "etf_momentum_factor_daily",
            ["ticker", "momentum_score"],
            {"snapshot_date": trade_date},
            [("momentum_score", "desc")],
            limit=5,
        ),
        executor,
    )
    top_etf = [
        {"ticker": r["ticker"], "momentum": r["momentum_score"]}
        for r in (momentum.rows if momentum.ok else [])
    ]

    summary = {
        "status": "ok",
        "trade_date": trade_date,
        "market_regime": market or {},
        "top_industry_heat": top_heat,
        "top_etf_momentum": top_etf,
    }
    return {"trade_date": trade_date, "structured_summary": summary}


def load_visual_overlay(state: QuantAgentState) -> QuantAgentState:
    executor = _executor()
    bundle_id = state.get("bundle_id") or _fetch_latest_bundle()
    if not bundle_id:
        return {"visual_summary": {"status": "missing", "reason": "no_complete_bundle"}}

    profiles_result = run_plan(
        grouped_count(
            "visual_snapshot_registry",
            ["profile_id"],
            {"snapshot_bundle_id": bundle_id},
            alias="n",
        ),
        executor,
    )
    profiles = [
        {"profile_id": r["profile_id"], "rows": r["n"]}
        for r in (profiles_result.rows if profiles_result.ok else [])
    ]

    signals_result = run_plan(
        rows_by(
            "visual_signal_summary",
            ["profile_id", "signal_key", "signal_value", "signal_label"],
            {"snapshot_bundle_id": bundle_id},
            [("profile_id", "asc"), ("signal_key", "asc")],
            limit=30,
        ),
        executor,
    )
    signals = [
        {
            "profile_id": r["profile_id"],
            "signal_key": r["signal_key"],
            "signal_value": r["signal_value"],
            "signal_label": r["signal_label"],
        }
        for r in (signals_result.rows if signals_result.ok else [])
    ]

    return {
        "bundle_id": bundle_id,
        "visual_summary": {
            "status": "ok",
            "bundle_id": bundle_id,
            "profiles": profiles,
            "signals": signals,
        },
    }


def compose_strategy(state: QuantAgentState) -> QuantAgentState:
    query = state.get("user_query", "")
    structured = state.get("structured_summary", {})
    visual = state.get("visual_summary", {})

    trade_date = structured.get("trade_date", "unknown")
    regime = structured.get("market_regime", {}) if isinstance(structured, dict) else {}
    regime_score = regime.get("regime_score", None)
    top_ind = structured.get("top_industry_heat", []) if isinstance(structured, dict) else []
    top_etf = structured.get("top_etf_momentum", []) if isinstance(structured, dict) else []

    has_visual = isinstance(visual, dict) and visual.get("status") == "ok"
    visual_bundle = visual.get("bundle_id", "none") if isinstance(visual, dict) else "none"
    visual_profiles = len(visual.get("profiles", [])) if isinstance(visual, dict) else 0

    direction = "mixed"
    if isinstance(regime_score, (int, float)):
        if regime_score > 0.1:
            direction = "risk_on_bias"
        elif regime_score < -0.1:
            direction = "risk_off_bias"

    confidence = "low"
    if isinstance(regime_score, (int, float)):
        if abs(regime_score) >= 0.35:
            confidence = "high" if has_visual and visual_profiles >= 5 else "medium"
        elif abs(regime_score) >= 0.15:
            confidence = "medium"

    text = (
        "Quant Strategy Draft (phase-1, non-execution)\n"
        f"- query: {query}\n"
        f"- as_of_date: {trade_date}\n"
        f"- direction: {direction}\n"
        f"- confidence: {confidence}\n"
        f"- visual_overlay_bundle: {visual_bundle}\n"
        f"- visual_profiles_count: {visual_profiles}\n"
        f"- top_industry_heat: {top_ind[:3]}\n"
        f"- top_etf_momentum: {top_etf[:3]}\n"
        "- constraints: visual overlay cannot override structured core; 2B-5B names are breadth context only.\n"
        "- output_type: strategy_hypothesis_and_signal_draft"
    )
    return {"strategy_draft": text}


def finalize_response(state: QuantAgentState) -> QuantAgentState:
    message = AIMessage(content=state.get("strategy_draft", "No strategy output"))
    messages = list(state.get("messages", []))
    messages.append({"role": "assistant", "content": message.content})
    return {"messages": messages}


def publish_summary(state: QuantAgentState) -> QuantAgentState:
    query = state.get("user_query", "")
    draft = state.get("strategy_draft", "")
    trade_date = state.get("trade_date", "")
    bundle_id = state.get("bundle_id", "")
    summary_path = emit_run_summary_event(
        session_id=f"quant_agent_assistant:{trade_date or 'latest'}",
        source_app="quant_agent_assistant",
        excerpt=draft[:1200],
        summary=(
            f"query={query}\n"
            f"trade_date={trade_date or 'unknown'}\n"
            f"bundle_id={bundle_id or 'none'}\n"
            f"{draft[:3000]}"
        ),
        payload={
            "query": query,
            "trade_date": trade_date,
            "bundle_id": bundle_id,
            "structured_status": (state.get("structured_summary") or {}).get("status"),
            "visual_status": (state.get("visual_summary") or {}).get("status"),
        },
        thread_id=bundle_id or trade_date or None,
        task_id="interactive_quant_research",
        topic_tags=["quant", "strategy_draft", trade_date or "latest"],
    )
    return {"summary_publish_path": summary_path or ""}


builder = StateGraph(QuantAgentState)
builder.add_node("parse_user_intent", parse_user_intent)
builder.add_node("load_structured_data", load_structured_data)
builder.add_node("load_visual_overlay", load_visual_overlay)
builder.add_node("compose_strategy", compose_strategy)
builder.add_node("finalize_response", finalize_response)
builder.add_node("publish_summary", publish_summary)

builder.add_edge(START, "parse_user_intent")
builder.add_edge("parse_user_intent", "load_structured_data")
builder.add_edge("load_structured_data", "load_visual_overlay")
builder.add_edge("load_visual_overlay", "compose_strategy")
builder.add_edge("compose_strategy", "finalize_response")
builder.add_edge("finalize_response", "publish_summary")
builder.add_edge("publish_summary", END)

graph = builder.compile()
