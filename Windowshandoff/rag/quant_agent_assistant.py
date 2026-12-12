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
import sqlite3
from typing import Dict, List, Optional, TypedDict

from langchain_core.messages import AIMessage
from langgraph.graph import END, START, StateGraph

from rag.harness.integrations import emit_run_summary_event
from rag.quant_data_adapter import QuantDataAdapter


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


def _fetch_latest_trade_date(conn: sqlite3.Connection) -> Optional[str]:
    cur = conn.cursor()
    cur.execute("SELECT MAX(trade_date) FROM market_regime_factor_daily")
    row = cur.fetchone()
    return row[0] if row and row[0] else None


def _fetch_latest_bundle(conn: sqlite3.Connection) -> Optional[str]:
    cur = conn.cursor()
    cur.execute(
        """
        SELECT snapshot_bundle_id
        FROM visual_snapshot_bundle
        WHERE bundle_status = 'complete'
        ORDER BY captured_at DESC
        LIMIT 1
        """
    )
    row = cur.fetchone()
    return row[0] if row else None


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
    db = _db_path()
    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    try:
        trade_date = state.get("trade_date") or _fetch_latest_trade_date(conn)
        if not trade_date:
            return {"structured_summary": {"status": "missing", "reason": "no_factor_rows"}}

        cur = conn.cursor()
        cur.execute(
            """
            SELECT regime_score, valuation_pressure, liquidity_pressure
            FROM market_regime_factor_daily
            WHERE trade_date = ?
            """,
            (trade_date,),
        )
        market = cur.fetchone()

        cur.execute(
            """
            SELECT industry_name, heat_score
            FROM industry_heat_factor_daily
            WHERE snapshot_date = ?
            ORDER BY heat_score DESC
            LIMIT 5
            """,
            (trade_date,),
        )
        top_heat = [{"industry": r["industry_name"], "heat": r["heat_score"]} for r in cur.fetchall()]

        cur.execute(
            """
            SELECT ticker, momentum_score
            FROM etf_momentum_factor_daily
            WHERE snapshot_date = ?
            ORDER BY momentum_score DESC
            LIMIT 5
            """,
            (trade_date,),
        )
        top_etf = [{"ticker": r["ticker"], "momentum": r["momentum_score"]} for r in cur.fetchall()]

        summary = {
            "status": "ok",
            "trade_date": trade_date,
            "market_regime": dict(market) if market else {},
            "top_industry_heat": top_heat,
            "top_etf_momentum": top_etf,
        }
        return {"trade_date": trade_date, "structured_summary": summary}
    finally:
        conn.close()


def load_visual_overlay(state: QuantAgentState) -> QuantAgentState:
    db = _db_path()
    conn = sqlite3.connect(db)
    conn.row_factory = sqlite3.Row
    try:
        bundle_id = state.get("bundle_id") or _fetch_latest_bundle(conn)
        if not bundle_id:
            return {"visual_summary": {"status": "missing", "reason": "no_complete_bundle"}}

        cur = conn.cursor()
        cur.execute(
            """
            SELECT profile_id, COUNT(1) AS n
            FROM visual_snapshot_registry
            WHERE snapshot_bundle_id = ?
            GROUP BY profile_id
            """,
            (bundle_id,),
        )
        profiles = [{"profile_id": r["profile_id"], "rows": r["n"]} for r in cur.fetchall()]

        cur.execute(
            """
            SELECT profile_id, signal_key, signal_value, signal_label
            FROM visual_signal_summary
            WHERE snapshot_bundle_id = ?
            ORDER BY profile_id, signal_key
            LIMIT 30
            """,
            (bundle_id,),
        )
        signals = [
            {
                "profile_id": r["profile_id"],
                "signal_key": r["signal_key"],
                "signal_value": r["signal_value"],
                "signal_label": r["signal_label"],
            }
            for r in cur.fetchall()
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
    finally:
        conn.close()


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
