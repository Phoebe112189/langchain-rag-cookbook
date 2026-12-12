from __future__ import annotations

import json
import os
import re
import sqlite3
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import streamlit as st
from dotenv import load_dotenv

from rag.llm_factory import build_primary_llm
from rag.quant_data_adapter import QuantDataAdapter


load_dotenv()

ROOT_DIR = Path("/Users/phoebewong/Downloads/finviz截图")
PROFILE_ORDER = [
    "ndx_last_change_cap2b",
    "spx_last_change_cap2b",
    "ndx_change_from_open_cap2b",
    "spx_change_from_open_cap2b",
    "spx_volume_usd_cap2b",
]

PROFILE_LABEL = {
    "ndx_last_change_cap2b": "NDX Last Change",
    "spx_last_change_cap2b": "SPX Last Change",
    "ndx_change_from_open_cap2b": "NDX Change From Open",
    "spx_change_from_open_cap2b": "SPX Change From Open",
    "spx_volume_usd_cap2b": "SPX Volume USD",
}

ETF_WATCHLIST = [
    "XLK", "XLY", "UNG", "KORU", "GDXJ", "VGT", "XLP", "XLU", "VTI", "MAGS",
    "XLV", "XLC", "XLRE", "XLF", "XLI", "XLB", "DIA", "GLD", "SLV", "UVIX",
    "KWEB", "IBB", "KRE", "IWM", "IBIT", "XBI", "HYG", "USO",
]

LEADER_WATCHLIST = [
    "NVDA", "MSFT", "AAPL", "AMZN", "META", "GOOGL", "AVGO", "TSLA",
    "JPM", "XOM", "LLY", "UNH", "HD", "WMT", "COST",
]


def _parse_trade_date(folder_name: str) -> Optional[str]:
    if not re.fullmatch(r"\d{6}", folder_name):
        return None
    yy = int(folder_name[0:2])
    mm = int(folder_name[2:4])
    dd = int(folder_name[4:6])
    try:
        d = date(2000 + yy, mm, dd)
    except ValueError:
        return None
    return d.isoformat()


def _list_trade_folders(root: Path) -> List[Path]:
    if not root.exists():
        return []
    folders = [p for p in root.iterdir() if p.is_dir() and re.fullmatch(r"\d{6}", p.name)]
    folders.sort(key=lambda p: p.name, reverse=True)
    return folders


def _shift_trade_folder_name(folder_names_desc: List[str], current_name: str, shift: int) -> Optional[str]:
    if current_name not in folder_names_desc:
        return None
    idx = folder_names_desc.index(current_name)
    target_idx = idx + shift
    if target_idx < 0 or target_idx >= len(folder_names_desc):
        return None
    return folder_names_desc[target_idx]


def _regex_image_map(images: List[Path]) -> Dict[str, str]:
    pattern_map = {
        "ndx_last_change_cap2b": re.compile(r"^(qqq|ndx)change$", re.IGNORECASE),
        "spx_last_change_cap2b": re.compile(r"^(spy|spx|sp500)change$", re.IGNORECASE),
        "ndx_change_from_open_cap2b": re.compile(r"^(qqq|ndx)openchange$", re.IGNORECASE),
        "spx_change_from_open_cap2b": re.compile(r"^(spy|spx|sp500)openchange$", re.IGNORECASE),
        "spx_volume_usd_cap2b": re.compile(r"^(spy|spx|sp500)vol(ume)?$", re.IGNORECASE),
    }

    out: Dict[str, str] = {}
    for profile_id in PROFILE_ORDER:
        pattern = pattern_map[profile_id]
        matches = [p for p in images if pattern.search(p.stem)]
        if len(matches) != 1:
            raise ValueError(f"{profile_id} matched {len(matches)} files, expected 1.")
        out[profile_id] = str(matches[0].resolve())
    return out


def _load_or_build_image_map(folder: Path) -> Tuple[Dict[str, str], str]:
    image_map_path = folder / "image_map.json"
    if image_map_path.exists():
        data = json.loads(image_map_path.read_text(encoding="utf-8"))
        if all(k in data for k in PROFILE_ORDER):
            return data, "loaded_existing"

    images = [
        p for p in folder.iterdir()
        if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
    ]
    image_map = _regex_image_map(images)
    image_map_path.write_text(json.dumps(image_map, ensure_ascii=False, indent=2), encoding="utf-8")
    return image_map, "generated_by_regex"


def _connect_db() -> sqlite3.Connection:
    db_path = os.getenv(
        "QUANT_STRUCTURED_DB_PATH",
        str(QuantDataAdapter().db_path),
    )
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def _find_asof_date(conn: sqlite3.Connection, table: str, date_col: str, target_date: str) -> Optional[str]:
    cur = conn.cursor()
    cur.execute(
        f"""
        SELECT {date_col}
        FROM {table}
        WHERE {date_col} <= ?
        ORDER BY {date_col} DESC
        LIMIT 1
        """,
        (target_date,),
    )
    row = cur.fetchone()
    return row[0] if row and row[0] else None


def _fetch_etf_watchlist(
    conn: sqlite3.Connection,
    asof_etf: Optional[str],
    tickers: List[str],
) -> List[Dict[str, Any]]:
    if not asof_etf:
        return [{"ticker": t, "present": False, "reason": "no_asof_date"} for t in tickers]

    cur = conn.cursor()
    out: List[Dict[str, Any]] = []
    for ticker in tickers:
        cur.execute(
            """
            SELECT e.ticker, e.close_usd, e.change_5d_pct, e.change_10d_pct, e.avg_return_pct,
                   m.momentum_score, m.liquidity_score
            FROM etf_snapshot_daily e
            LEFT JOIN etf_momentum_factor_daily m
              ON e.snapshot_date = m.snapshot_date AND e.ticker = m.ticker
            WHERE e.snapshot_date = ? AND e.ticker = ?
            LIMIT 1
            """,
            (asof_etf, ticker),
        )
        row = cur.fetchone()
        if not row:
            out.append({"ticker": ticker, "present": False})
            continue
        out.append(
            {
                "ticker": row["ticker"],
                "present": True,
                "close_usd": row["close_usd"],
                "change_5d_pct": row["change_5d_pct"],
                "change_10d_pct": row["change_10d_pct"],
                "avg_return_pct": row["avg_return_pct"],
                "momentum_score": row["momentum_score"],
                "liquidity_score": row["liquidity_score"],
            }
        )
    return out


def _fetch_leader_watchlist(
    conn: sqlite3.Connection,
    asof_company: Optional[str],
    tickers: List[str],
) -> List[Dict[str, Any]]:
    if not asof_company:
        return [{"ticker": t, "present": False, "reason": "no_asof_date"} for t in tickers]

    cur = conn.cursor()
    out: List[Dict[str, Any]] = []
    for ticker in tickers:
        cur.execute(
            """
            SELECT c.ticker, c.security_name, c.sector_name, c.pe_ttm, c.pb_mrq, c.ps_ttm, c.ev_multiple,
                   s.market_cap_bil_usd, s.close_usd
            FROM company_valuation_snapshot c
            LEFT JOIN security_master s
              ON c.snapshot_date = s.snapshot_date AND c.ticker = s.ticker
            WHERE c.snapshot_date = ? AND c.ticker = ?
            LIMIT 1
            """,
            (asof_company, ticker),
        )
        row = cur.fetchone()
        if not row:
            out.append({"ticker": ticker, "present": False})
            continue
        out.append(
            {
                "ticker": row["ticker"],
                "present": True,
                "name": row["security_name"],
                "sector": row["sector_name"],
                "close_usd": row["close_usd"],
                "market_cap_bil_usd": row["market_cap_bil_usd"],
                "pe_ttm": row["pe_ttm"],
                "pb_mrq": row["pb_mrq"],
                "ps_ttm": row["ps_ttm"],
                "ev_multiple": row["ev_multiple"],
            }
        )
    return out


def _fetch_snapshot_payload(conn: sqlite3.Connection, trade_date: str) -> Dict[str, Any]:
    cur = conn.cursor()
    asof_dates: Dict[str, Optional[str]] = {}
    asof_dates["market_regime"] = _find_asof_date(conn, "market_regime_factor_daily", "trade_date", trade_date)
    asof_dates["industry_heat"] = _find_asof_date(conn, "industry_heat_factor_daily", "snapshot_date", trade_date)
    asof_dates["etf_momentum"] = _find_asof_date(conn, "etf_momentum_factor_daily", "snapshot_date", trade_date)
    asof_dates["company_relative"] = _find_asof_date(conn, "company_relative_valuation_factor", "snapshot_date", trade_date)
    asof_dates["company_valuation"] = _find_asof_date(conn, "company_valuation_snapshot", "snapshot_date", trade_date)

    regime = {}
    if asof_dates["market_regime"]:
        cur.execute(
            """
            SELECT trade_date, regime_score, valuation_pressure, liquidity_pressure
            FROM market_regime_factor_daily
            WHERE trade_date = ?
            """,
            (asof_dates["market_regime"],),
        )
        r = cur.fetchone()
        regime = dict(r) if r else {}

    top_industry: List[Dict[str, Any]] = []
    if asof_dates["industry_heat"]:
        cur.execute(
            """
            SELECT industry_name, heat_score, amount_pct
            FROM industry_heat_factor_daily
            WHERE snapshot_date = ?
            ORDER BY heat_score DESC
            LIMIT 10
            """,
            (asof_dates["industry_heat"],),
        )
        top_industry = [dict(x) for x in cur.fetchall()]

    top_etf: List[Dict[str, Any]] = []
    if asof_dates["etf_momentum"]:
        cur.execute(
            """
            SELECT ticker, momentum_score, liquidity_score
            FROM etf_momentum_factor_daily
            WHERE snapshot_date = ?
            ORDER BY momentum_score DESC
            LIMIT 10
            """,
            (asof_dates["etf_momentum"],),
        )
        top_etf = [dict(x) for x in cur.fetchall()]

    etf_watchlist_data = _fetch_etf_watchlist(conn, asof_dates["etf_momentum"], ETF_WATCHLIST)
    leader_watchlist_data = _fetch_leader_watchlist(conn, asof_dates["company_valuation"], LEADER_WATCHLIST)

    return {
        "trade_date_requested": trade_date,
        "asof_dates": asof_dates,
        "market_regime": regime,
        "top_industry_heat": top_industry,
        "top_etf_momentum": top_etf,
        "etf_watchlist_requested": ETF_WATCHLIST,
        "etf_watchlist_data": etf_watchlist_data,
        "leader_watchlist_requested": LEADER_WATCHLIST,
        "leader_watchlist_data": leader_watchlist_data,
    }


def _build_review_prompt(payload: Dict[str, Any], trade_date: str, folder_name: str) -> str:
    return (
        "你是美股量化研究员，做交易日复盘分析。"
        "请严格基于提供的数据，输出JSON，不要编造未给出的事实。\n\n"
        f"交易日: {trade_date}\n"
        f"图片日期文件夹: {folder_name}\n\n"
        "仅输出JSON，schema如下：\n"
        "{\n"
        "  \"market_state\": {\"label\": \"risk_on|risk_off|mixed\", \"evidence\": [\"...\"]},\n"
        "  \"sector_rotation\": {\"strong\": [\"...\"], \"weak\": [\"...\"]},\n"
        "  \"etf_observation\": [\"...\"],\n"
        "  \"etf_and_leader_observation\": {\n"
        "    \"sector_etf_focus\": [\"...\"],\n"
        "    \"leader_stock_focus\": [\"...\"]\n"
        "  },\n"
        "  \"next_day_watchlist\": [\"...\"],\n"
        "  \"risk_notes\": [\"...\"],\n"
        "  \"confidence\": {\"score\": 0.0, \"comment\": \"...\"}\n"
        "}\n\n"
        "数据:\n"
        f"{json.dumps(payload, ensure_ascii=False, indent=2)}"
    )


def _run_deepseek_review(payload: Dict[str, Any], trade_date: str, folder_name: str) -> Tuple[Optional[Dict[str, Any]], str]:
    llm = build_primary_llm(
        deepseek_model=os.getenv("DEEPSEEK_MODEL", "deepseek-chat"),
        deepseek_api_key=os.getenv("DEEPSEEK_API_KEY", "").strip(),
        deepseek_base_url=os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1"),
        temperature=0.2,
        json_mode_for_deepseek=True,
    )
    prompt = _build_review_prompt(payload, trade_date, folder_name)
    result = llm.invoke(prompt)
    raw = str(result.content or "").strip()
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, dict):
            return parsed, raw
    except Exception:
        pass
    return None, raw


def _build_comparison_view(
    conn: sqlite3.Connection,
    folder_names_desc: List[str],
    selected_name: str,
) -> Dict[str, Dict[str, Any]]:
    comp: Dict[str, Dict[str, Any]] = {}
    targets = {
        "T": selected_name,
        "T-1": _shift_trade_folder_name(folder_names_desc, selected_name, 1),
        "T-5": _shift_trade_folder_name(folder_names_desc, selected_name, 5),
    }
    for label, folder_name in targets.items():
        if not folder_name:
            comp[label] = {"error": "folder_not_found"}
            continue
        d = _parse_trade_date(folder_name)
        if not d:
            comp[label] = {"error": "invalid_folder_date", "folder": folder_name}
            continue
        try:
            payload = _fetch_snapshot_payload(conn, d)
            comp[label] = {"folder": folder_name, "trade_date": d, "payload": payload}
        except Exception as exc:
            comp[label] = {"error": str(exc), "folder": folder_name, "trade_date": d}
    return comp


def main() -> None:
    st.set_page_config(page_title="Quant Daily Review", page_icon="📊", layout="wide")
    st.title("Quant Daily Review (Image-Date Driven)")
    st.caption("按图片交易日文件夹驱动：展示五图 + 结构化因子 + DeepSeek 复盘")

    folders = _list_trade_folders(ROOT_DIR)
    if not folders:
        st.error(f"未找到交易日目录：{ROOT_DIR}")
        return

    folder_names_desc = [p.name for p in folders]
    selected_name = st.selectbox("选择交易日文件夹 (YYMMDD)", options=folder_names_desc, index=0)
    folder = ROOT_DIR / selected_name
    trade_date = _parse_trade_date(selected_name)
    if not trade_date:
        st.error("无法解析交易日，请确认目录名为 YYMMDD。")
        return

    col_a, col_b = st.columns([2, 1])
    with col_a:
        st.write(f"图片目录: `{folder}`")
    with col_b:
        st.write(f"交易日: `{trade_date}`")

    try:
        image_map, mode = _load_or_build_image_map(folder)
    except Exception as exc:
        st.error(f"image_map 生成失败: {exc}")
        return

    st.success(f"image_map 状态: {mode}")

    img_cols = st.columns(2)
    for idx, profile_id in enumerate(PROFILE_ORDER):
        c = img_cols[idx % 2]
        with c:
            st.markdown(f"**{PROFILE_LABEL[profile_id]}**")
            img_path = image_map.get(profile_id, "")
            if img_path and Path(img_path).exists():
                st.image(img_path, use_container_width=True)
            else:
                st.warning(f"缺失: {profile_id}")

    with _connect_db() as conn:
        payload = _fetch_snapshot_payload(conn, trade_date)
        comparison = _build_comparison_view(conn, folder_names_desc, selected_name)

    st.subheader("结构化快照")
    st.json(payload, expanded=False)

    st.subheader("ETF Watchlist (as-of)")
    st.dataframe(payload.get("etf_watchlist_data", []), use_container_width=True)

    st.subheader("Leader Watchlist (as-of)")
    st.dataframe(payload.get("leader_watchlist_data", []), use_container_width=True)

    st.subheader("历史对比 (T / T-1 / T-5)")
    comp_rows: List[Dict[str, Any]] = []
    for key in ["T", "T-1", "T-5"]:
        item = comparison.get(key, {})
        if "error" in item:
            comp_rows.append(
                {
                    "bucket": key,
                    "folder": item.get("folder", ""),
                    "trade_date": item.get("trade_date", ""),
                    "status": f"error:{item['error']}",
                    "regime_score": None,
                    "top_heat_industry": None,
                    "top_etf": None,
                }
            )
            continue
        p = item["payload"]
        regime = p.get("market_regime", {}) or {}
        top_ind = (p.get("top_industry_heat", []) or [{}])[0]
        top_etf = (p.get("top_etf_momentum", []) or [{}])[0]
        comp_rows.append(
            {
                "bucket": key,
                "folder": item.get("folder", ""),
                "trade_date": item.get("trade_date", ""),
                "status": "ok",
                "regime_score": regime.get("regime_score"),
                "top_heat_industry": top_ind.get("industry_name"),
                "top_etf": top_etf.get("ticker"),
            }
        )
    st.dataframe(comp_rows, use_container_width=True)

    deepseek_key = os.getenv("DEEPSEEK_API_KEY", "").strip()
    if not deepseek_key:
        st.warning("DEEPSEEK_API_KEY 未配置，无法生成 LLM 复盘。")
        return

    if st.button("生成 DeepSeek 复盘分析", type="primary"):
        with st.spinner("DeepSeek 正在生成复盘..."):
            try:
                review_json, raw_text = _run_deepseek_review(payload, trade_date, selected_name)
            except Exception as exc:
                st.error(f"DeepSeek 调用失败: {exc}")
                return
        st.subheader("复盘结论 (JSON)")
        if review_json is not None:
            st.json(review_json, expanded=True)
        else:
            st.warning("DeepSeek 未返回合法 JSON，显示原文回退。")
            st.code(raw_text)


if __name__ == "__main__":
    main()
