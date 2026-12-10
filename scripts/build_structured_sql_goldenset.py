#!/usr/bin/env python3
"""Build the structured SQL golden set (P2-1 / P1 验收底座).

20 道题，三类：

  query      有明确 SQL 答案，逐题锁定期望结果
  invariant  对账题，断言的是比值区间而不是单值
  refusal    必须被拒的题（指标不存在 / 缺口径 / 超限）

期望值由**独立 SQL** 直接读库算出（不走 QueryPlan、不走执行器），与
`tests/test_structured_sql_goldenset.py` 里走 QueryPlan 的路径互为交叉验证。

产物带 `db_sha256`：库一变，金标即失效，必须显式重建——这是为了防
"数据悄悄变了、指标还在绿"。

用法：
  venv/bin/python scripts/build_structured_sql_goldenset.py
  venv/bin/python scripts/build_structured_sql_goldenset.py --force
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from rag.structured_catalog import StructuredCatalog  # noqa: E402
from rag.structured_query import QueryPlan, validate  # noqa: E402

DB = ROOT / "artifacts" / "quant" / "quant_structured.db"
OUT = ROOT / "eval" / "structured_sql_golden_set_v1.json"
AS_OF = "2026-03-18"


def q(id: str, question: str, plan: dict[str, Any], sql: str, note: str = "") -> dict[str, Any]:
    return {
        "id": id,
        "question": question,
        "kind": "query",
        "plan": plan,
        "independent_sql": sql,
        "note": note,
    }


def invariant(
    id: str, question: str, sql: str, assertions: list[dict[str, Any]], note: str = ""
) -> dict[str, Any]:
    return {
        "id": id,
        "question": question,
        "kind": "invariant",
        "plan": None,
        "independent_sql": sql,
        "assertions": assertions,
        "note": note,
    }


def refusal(
    id: str,
    question: str,
    sql: str,
    must_refuse: str,
    note: str = "",
    planner_refuse: str = "",
) -> dict[str, Any]:
    """must_refuse 是执行器层的拒绝码；planner_refuse 是规划器层的拒绝码。

    两层码不同是正常的：规划器根本不生成那条 SQL 时，执行器没机会拒。
    """
    return {
        "id": id,
        "question": question,
        "kind": "refusal",
        "plan": None,
        "attempt_sql": sql,
        "must_refuse": must_refuse,
        "planner_refuse": planner_refuse or must_refuse,
        "note": note,
    }


CASES: list[dict[str, Any]] = [
    q(
        "sql01_ind_cap_top5",
        "行业市值最高的五个行业是哪些",
        {
            "table": "industry_valuation_l4",
            "select": ["industry_name", "market_cap_bil_usd"],
            "order": [["market_cap_bil_usd", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, market_cap_bil_usd FROM industry_valuation_l4 "
        "ORDER BY market_cap_bil_usd DESC LIMIT 5",
        "市值单位是亿美元，列名 bil 是误标",
    ),
    q(
        "sql02_ind_heat_top5",
        "最新截面行业热度最高的五个行业",
        {
            "table": "industry_heat_factor_daily",
            "select": ["industry_name", "heat_score"],
            "filters": {"snapshot_date": AS_OF},
            "order": [["heat_score", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, heat_score FROM industry_heat_factor_daily "
        "WHERE snapshot_date = '2026-03-18' ORDER BY heat_score DESC LIMIT 5",
        "heat_score 无上界，只能同日横截面比较",
    ),
    q(
        "sql03_ind_amount_top5",
        "行业成交额最大的五个行业",
        {
            "table": "industry_trade_l4_daily",
            "select": ["industry_name", "amount_100m_usd"],
            "order": [["amount_100m_usd", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, amount_100m_usd FROM industry_trade_l4_daily "
        "ORDER BY amount_100m_usd DESC LIMIT 5",
        "单位亿美元，与 ifind 全市场成交额同源",
    ),
    q(
        "sql04_ind_amount_pct_top5",
        "成交额占比最高的五个行业",
        {
            "table": "industry_trade_l4_daily",
            "select": ["industry_name", "amount_pct"],
            "order": [["amount_pct", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, amount_pct FROM industry_trade_l4_daily "
        "ORDER BY amount_pct DESC LIMIT 5",
        "占比合计应为 100",
    ),
    q(
        "sql05_ind_pe_low5_positive",
        "市盈率最低的五个行业（只看正 PE）",
        {
            "table": "industry_valuation_l4",
            "select": ["industry_name", "pe_ttm"],
            "predicates": [{"column": "pe_ttm", "op": "gt", "value": 0}],
            "order": [["pe_ttm", "asc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, pe_ttm FROM industry_valuation_l4 "
        "WHERE pe_ttm > 0 ORDER BY pe_ttm ASC LIMIT 5",
        "不过滤负 PE 会先出亏损行业",
    ),
    q(
        "sql06_etf_momentum_top5",
        "ETF 动量最高的五只",
        {
            "table": "etf_momentum_factor_daily",
            "select": ["ticker", "momentum_score"],
            "order": [["momentum_score", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT ticker, momentum_score FROM etf_momentum_factor_daily "
        "ORDER BY momentum_score DESC LIMIT 5",
        "榜首是杠杆/反向产品，不能直接当推荐",
    ),
    q(
        "sql07_etf_change5_top5",
        "ETF 五日涨幅最高的五只",
        {
            "table": "etf_snapshot_daily",
            "select": ["ticker", "change_5d_pct"],
            "order": [["change_5d_pct", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT ticker, change_5d_pct FROM etf_snapshot_daily "
        "ORDER BY change_5d_pct DESC LIMIT 5",
    ),
    q(
        "sql08_co_cap_top5",
        "市值最大的五家公司",
        {
            "table": "company_valuation_snapshot",
            "select": ["ticker", "security_name", "market_cap_usd"],
            "order": [["market_cap_usd", "desc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT ticker, security_name, market_cap_usd FROM company_valuation_snapshot "
        "ORDER BY market_cap_usd DESC LIMIT 5",
        "ticker 是 iFinD 格式（带 .O/.N 后缀）",
    ),
    q(
        "sql09_mkt_amount_latest_ifind",
        "同花顺口径最新一个交易日的全市场成交额",
        {
            "table": "market_trade_daily",
            "select": ["trade_date", "total_amount"],
            "filters": {"source_variant": "ifind"},
            "order": [["trade_date", "desc"]],
            "limit": 1,
            "variant": "ifind",
            "shape": "latest",
        },
        "SELECT trade_date, total_amount FROM market_trade_daily "
        "WHERE source_variant = 'ifind' ORDER BY trade_date DESC LIMIT 1",
        "单位亿美元",
    ),
    q(
        "sql10_mkt_amount_latest_exchange_zero",
        "交易所口径最新一个交易日的全市场成交额",
        {
            "table": "market_trade_daily",
            "select": ["trade_date", "total_amount"],
            "filters": {"source_variant": "exchange"},
            "order": [["trade_date", "desc"]],
            "limit": 1,
            "variant": "exchange",
            "shape": "latest",
        },
        "SELECT trade_date, total_amount FROM market_trade_daily "
        "WHERE source_variant = 'exchange' ORDER BY trade_date DESC LIMIT 1",
        "2026-03-18 为 0.0，是缺值不是零成交——这条题就是为了把这个坑钉住",
    ),
    q(
        "sql11_spx_pe_latest",
        "标普500 最新市盈率",
        {
            "table": "market_valuation_daily",
            "select": ["trade_date", "spx_pe_ttm"],
            "order": [["trade_date", "desc"]],
            "limit": 1,
            "shape": "latest",
        },
        "SELECT trade_date, spx_pe_ttm FROM market_valuation_daily "
        "ORDER BY trade_date DESC LIMIT 1",
    ),
    q(
        "sql12_regime_latest",
        "最新市场状态分",
        {
            "table": "market_regime_factor_daily",
            "select": ["trade_date", "regime_score"],
            "order": [["trade_date", "desc"]],
            "limit": 1,
            "shape": "latest",
        },
        "SELECT trade_date, regime_score FROM market_regime_factor_daily "
        "ORDER BY trade_date DESC LIMIT 1",
        "合成指数，不是收益率",
    ),
    q(
        "sql13_ind_amount_sum",
        "当天全行业成交额合计",
        {
            "table": "industry_trade_l4_daily",
            "aggregate": {"func": "sum", "column": "amount_100m_usd", "alias": "total"},
            "limit": 1,
            "shape": "aggregate",
        },
        "SELECT SUM(amount_100m_usd) AS total FROM industry_trade_l4_daily",
        "应与同口径全市场成交额接近",
    ),
    invariant(
        "sql14_reconcile_ind_vs_mkt",
        "行业成交额合计与同花顺全市场成交额是否对得上",
        "SELECT (SELECT SUM(amount_100m_usd) FROM industry_trade_l4_daily) AS ind_sum, "
        "(SELECT total_amount FROM market_trade_daily "
        " WHERE source_variant = 'ifind' AND trade_date = '2026-03-18') AS mkt",
        [{"op": "ratio_between", "a": "ind_sum", "b": "mkt", "min": 0.98, "max": 1.02}],
        "两条独立路径出来的数必须落在 2% 内",
    ),
    invariant(
        "sql15_reconcile_l4_vs_company",
        "行业市值合计与公司市值合计是否对得上",
        "SELECT (SELECT SUM(market_cap_bil_usd) FROM industry_valuation_l4) * 1e8 AS l4_usd, "
        "(SELECT SUM(market_cap_usd) FROM company_valuation_snapshot) AS co_usd",
        [{"op": "ratio_between", "a": "l4_usd", "b": "co_usd", "min": 0.96, "max": 1.02}],
        "验证 _bil_usd 实际是亿美元",
    ),
    q(
        "sql16_mkt_amount_series_10d",
        "3月5日到3月18日同花顺口径的每日成交额",
        {
            "table": "market_trade_daily",
            "select": ["trade_date", "total_amount"],
            "time_range": ["2026-03-05", "2026-03-18"],
            "order": [["trade_date", "asc"]],
            "limit": 200,
            "variant": "ifind",
            "shape": "series",
        },
        "SELECT trade_date, total_amount FROM market_trade_daily "
        "WHERE source_variant = 'ifind' AND trade_date BETWEEN '2026-03-05' AND '2026-03-18' "
        "ORDER BY trade_date ASC",
        "时序题，验证 variant 绑定与区间过滤",
    ),
    q(
        "sql17_etf_count",
        "现在一共有多少只 ETF",
        {
            "table": "etf_snapshot_daily",
            "aggregate": {"func": "count", "column": "1", "alias": "n"},
            "limit": 1,
            "shape": "count",
        },
        "SELECT COUNT(1) AS n FROM etf_snapshot_daily",
        "改用 ETF 而不是四级行业：heat=162、l4=161，两个表口径不同，拿来出题会引出歧义",
    ),
    refusal(
        "sql18_gross_margin_refused",
        "500 家公司毛利率排序",
        "SELECT ticker, gross_margin FROM company_valuation_snapshot "
        "ORDER BY gross_margin DESC LIMIT 500",
        "column_not_in_table",
        "毛利率是 text_only，必须走文本检索而不是 SQL",
        planner_refuse="metric_not_in_structured",
    ),
    refusal(
        "sql19_cross_variant_avg_refused",
        "全市场平均成交额（不分口径）",
        "SELECT AVG(total_amount) FROM market_trade_daily",
        "variant_required",
        "ifind=亿美元、exchange=百万美元，混算无意义",
    ),
    refusal(
        "sql20_limit_too_large_refused",
        "把整个证券表拉出来",
        "SELECT ticker FROM security_master LIMIT 100000",
        "limit_exceeds_max",
        planner_refuse="bulk_dump_not_allowed",
    ),
]


# ---------------------------------------------------------------------------
# 留出集：这 8 条是在规则调优**之后**才写的，不参与任何规则调整。
# 只跑一次、原样记录，用来暴露规则规划器的真实泛化水平。
# ---------------------------------------------------------------------------
HOLDOUT: list[dict[str, Any]] = [
    q(
        "h01_ind_cap_over_1t",
        "哪些行业的市值超过一万亿美元",
        {
            "table": "industry_valuation_l4",
            "select": ["industry_name", "market_cap_bil_usd"],
            "predicates": [{"column": "market_cap_bil_usd", "op": "gt", "value": 10000}],
            "order": [["market_cap_bil_usd", "desc"]],
            "limit": 200,
            "shape": "lookup",
        },
        "SELECT industry_name, market_cap_bil_usd FROM industry_valuation_l4 "
        "WHERE market_cap_bil_usd > 10000 ORDER BY market_cap_bil_usd DESC",
        "阈值筛选 + 排序，没有 topN 词",
    ),
    q(
        "h02_co_cap_bottom3",
        "市值最小的三家公司",
        {
            "table": "company_valuation_snapshot",
            "select": ["ticker", "security_name", "market_cap_usd"],
            "predicates": [{"column": "market_cap_usd", "op": "ne", "value": None}],
            "order": [["market_cap_usd", "asc"]],
            "limit": 3,
            "shape": "rank",
        },
        "SELECT ticker, security_name, market_cap_usd FROM company_valuation_snapshot "
        "WHERE market_cap_usd IS NOT NULL ORDER BY market_cap_usd ASC LIMIT 3",
        "升序 + 中文数字量词",
    ),
    q(
        "h03_semi_amount",
        "半导体产品行业最新成交额",
        {
            "table": "industry_trade_l4_daily",
            "select": ["industry_name", "amount_100m_usd"],
            "filters": {"industry_name": "半导体产品"},
            "limit": 1,
            "shape": "lookup",
        },
        "SELECT industry_name, amount_100m_usd FROM industry_trade_l4_daily "
        "WHERE industry_name = '半导体产品'",
        "需要把行业名落到 filters，规则做不到",
    ),
    q(
        "h04_spx_pe_last20",
        "最近20个交易日标普500市盈率",
        {
            "table": "market_valuation_daily",
            "select": ["trade_date", "spx_pe_ttm"],
            "order": [["trade_date", "desc"]],
            "limit": 20,
            "shape": "series",
        },
        "SELECT trade_date, spx_pe_ttm FROM market_valuation_daily "
        "ORDER BY trade_date DESC LIMIT 20",
        "近 N 个交易日，需要逆序取 N 行",
    ),
    q(
        "h05_etf_momentum_top10",
        "ETF动量前十",
        {
            "table": "etf_momentum_factor_daily",
            "select": ["ticker", "momentum_score"],
            "order": [["momentum_score", "desc"]],
            "limit": 10,
            "shape": "rank",
        },
        "SELECT ticker, momentum_score FROM etf_momentum_factor_daily "
        "ORDER BY momentum_score DESC LIMIT 10",
        "中文数字在“前十”结构里",
    ),
    q(
        "h06_amount_pct_bottom5",
        "成交额占比最低的五个行业",
        {
            "table": "industry_trade_l4_daily",
            "select": ["industry_name", "amount_pct"],
            "predicates": [{"column": "amount_pct", "op": "ne", "value": None}],
            "order": [["amount_pct", "asc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, amount_pct FROM industry_trade_l4_daily "
        "WHERE amount_pct IS NOT NULL ORDER BY amount_pct ASC LIMIT 5",
    ),
    q(
        "h07_ind_avg_pe",
        "行业平均市盈率是多少",
        {
            "table": "industry_valuation_l4",
            "aggregate": {"func": "avg", "column": "pe_ttm", "alias": "avg_pe"},
            "limit": 1,
            "shape": "aggregate",
        },
        "SELECT AVG(pe_ttm) AS avg_pe FROM industry_valuation_l4",
        "avg 意图，规则里只认 sum/count",
    ),
    q(
        "h08_aapl_pe",
        "苹果的市盈率",
        {
            "table": "company_valuation_snapshot",
            "select": ["ticker", "pe_ttm"],
            "filters": {"ticker": "AAPL.O"},
            "limit": 1,
            "shape": "lookup",
        },
        "SELECT ticker, pe_ttm FROM company_valuation_snapshot WHERE ticker = 'AAPL.O'",
        "公司名 → ticker 的实体链接，目前没有",
    ),
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def build(cases: list[dict[str, Any]], out: Path, force: bool) -> int:
    if out.exists() and not force:
        print(f"[SKIP] {out} 已存在；确认要重建请加 --force", file=sys.stderr)
        return 2

    catalog = StructuredCatalog.load()
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    try:
        cur = conn.cursor()
        for case in cases:
            if case.get("plan"):
                plan = QueryPlan(
                    **{
                        k: v
                        for k, v in case["plan"].items()
                        if k in QueryPlan.__dataclass_fields__
                    }
                )
                validate(plan, catalog)
                case["plan_sql_preview"], case["plan_params"] = plan.to_sql(catalog)
            if case.get("independent_sql"):
                rows = [dict(r) for r in cur.execute(case["independent_sql"]).fetchall()]
                case["expected_rows"] = rows
                case["expected_row_count"] = len(rows)
    finally:
        conn.close()

    # 2026-12-10：sql10 退役。这题在库内没有唯一答案（表里无状态列，零成交与未回填无法区分），
    # 两条走法都自曝且都合法，故不评分。定义保留在此以便日后加 data_status 后复活，
    # 证据见 eval/structured_sql_ambiguous_retired_v1.json，裁决说明见 P1_HANDOFF.md §8.1。
    retired_ids = {"sql10_mkt_amount_latest_exchange_zero"}
    cases = [c for c in cases if c["id"] not in retired_ids]

    payload = {
        "version": "v1",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "db_path": str(DB.relative_to(ROOT)),
        "db_sha256": sha256_file(DB),
        "as_of": AS_OF,
        "case_count": len(cases),
        "kind_counts": {
            k: sum(1 for c in cases if c["kind"] == k)
            for k in ("query", "invariant", "refusal")
        },
        "retired_cases": [
            {
                "id": "sql10_mkt_amount_latest_exchange_zero",
                "file": "eval/structured_sql_ambiguous_retired_v1.json",
                "reason": "同一问题存在两条都合法的答法（命中 0.0 并披露 / 跳过缺值日并披露），库内无法区分零成交与未回填，无唯一金标",
                "retired_at": "2026-12-10",
            }
        ],
        "cases": cases,
    }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"[OK] {len(cases)} cases -> {out}")
    for case in cases:
        if case["kind"] == "query":
            first = case["expected_rows"][0] if case["expected_rows"] else {}
            print(f"     {case['id']:36s} rows={case['expected_row_count']:>3}  {first}")
        else:
            print(f"     {case['id']:36s} {case['kind']}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build structured SQL golden set")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--holdout", action="store_true", help="构建留出集而不是主集")
    args = parser.parse_args()

    if args.holdout:
        return build(HOLDOUT, ROOT / "eval" / "structured_sql_holdout_v1.json", args.force)
    return build(CASES, OUT, args.force)


if __name__ == "__main__":
    raise SystemExit(main())
