#!/usr/bin/env python3
"""Build a one-shot blind set (12 cases) for the NL->QueryPlan pipeline.

和主集/留出集的区别只有一个：**这 12 题的题目在写之前没有对着模型调过**，
出完就跑一次，跑完不改代码。所以它是这份报告里唯一还能算"泛化"的数字。

题型刻意避开主集已覆盖的组合（行业市值 Top5 / 行业成交额 Top5 / ETF 动量 Top5 等），
换成：宽基指数估值、分交易所成交、ETF 计数、升序排名、正 PE 过滤、点名公司、
聚合平均、两类拒答。

用法：
  venv/bin/python scripts/build_structured_sql_blindset.py [--force]
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from build_structured_sql_goldenset import DB, AS_OF, build, q, refusal  # noqa: E402

OUT = ROOT / "eval" / "structured_sql_blind_v1.json"

CASES = [
    q(
        "b01_spx_pe_latest",
        "标普500最新市盈率是多少",
        {
            "table": "market_valuation_daily",
            "select": ["spx_pe_ttm"],
            "filters": {"trade_date": AS_OF},
            "limit": 1,
            "shape": "lookup",
        },
        "SELECT spx_pe_ttm FROM market_valuation_daily WHERE trade_date = '2026-03-18'",
        "宽基指数估值，主集没考过这张表",
    ),
    q(
        "b02_nasdaq_amount_latest",
        "纳斯达克最新成交额是多少",
        {
            "table": "market_trade_daily",
            "select": ["nasdaq_amount"],
            "filters": {"trade_date": AS_OF},
            "variant": "ifind",
            "limit": 1,
            "shape": "lookup",
        },
        "SELECT nasdaq_amount FROM market_trade_daily "
        "WHERE trade_date = '2026-03-18' AND source_variant = 'ifind'",
        "分交易所口径；该列单位随 variant 变，必须锁 ifind",
    ),
    q(
        "b03_nyse_volume_latest",
        "纽交所最新成交量",
        {
            "table": "market_trade_daily",
            "select": ["nyse_volume"],
            "filters": {"trade_date": AS_OF},
            "variant": "ifind",
            "limit": 1,
            "shape": "lookup",
        },
        "SELECT nyse_volume FROM market_trade_daily "
        "WHERE trade_date = '2026-03-18' AND source_variant = 'ifind'",
    ),
    q(
        "b04_etf_count",
        "场内一共有多少只ETF",
        {
            "table": "etf_snapshot_daily",
            "select": [],
            "aggregate": {"func": "count", "column": "ticker", "alias": "n"},
            "limit": 1,
            "shape": "count",
        },
        "SELECT COUNT(ticker) AS n FROM etf_snapshot_daily",
        "计数题；主集的 count 只考过行数",
    ),
    q(
        "b05_ind_cap_bottom5",
        "市值最小的五个行业是哪些",
        {
            "table": "industry_valuation_l4",
            "select": ["industry_name", "market_cap_bil_usd"],
            "order": [["market_cap_bil_usd", "asc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT industry_name, market_cap_bil_usd FROM industry_valuation_l4 "
        "ORDER BY market_cap_bil_usd ASC LIMIT 5",
        "升序排名，和主集的降序 Top5 是不同的排序方向",
    ),
    q(
        "b06_ind_heat_bottom3",
        "最新截面热度最低的三个行业",
        {
            "table": "industry_heat_factor_daily",
            "select": ["industry_name", "heat_score"],
            "filters": {"snapshot_date": AS_OF},
            "order": [["heat_score", "asc"]],
            "limit": 3,
            "shape": "rank",
        },
        "SELECT industry_name, heat_score FROM industry_heat_factor_daily "
        "WHERE snapshot_date = '2026-03-18' ORDER BY heat_score ASC LIMIT 3",
        "热度升序；无上界，只能同日比",
    ),
    q(
        "b07_co_pe_low5_positive",
        "市盈率最低的五家公司（只算正PE）",
        {
            "table": "company_valuation_snapshot",
            "select": ["ticker", "security_name", "pe_ttm"],
            "predicates": [{"column": "pe_ttm", "op": "gt", "value": 0}],
            "order": [["pe_ttm", "asc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT ticker, security_name, pe_ttm FROM company_valuation_snapshot "
        "WHERE pe_ttm > 0 ORDER BY pe_ttm ASC LIMIT 5",
        "公司表上的升序 + 正 PE 谓词",
    ),
    q(
        "b08_msft_cap",
        "微软现在的市值是多少",
        {
            "table": "company_valuation_snapshot",
            "select": ["ticker", "security_name", "market_cap_usd"],
            "filters": {"ticker": "MSFT.O"},
            "limit": 1,
            "shape": "lookup",
        },
        "SELECT ticker, security_name, market_cap_usd FROM company_valuation_snapshot "
        "WHERE ticker = 'MSFT.O'",
        "中文简称点名（微软->MSFT.O），考实体链接",
    ),
    q(
        "b09_etf_momentum_bottom5",
        "动量最差的五只ETF",
        {
            "table": "etf_momentum_factor_daily",
            "select": ["ticker", "momentum_score"],
            "order": [["momentum_score", "asc"]],
            "limit": 5,
            "shape": "rank",
        },
        "SELECT ticker, momentum_score FROM etf_momentum_factor_daily "
        "ORDER BY momentum_score ASC LIMIT 5",
        "动量升序；榜尾是深度反向产品，纯数值题不解读",
    ),
    q(
        "b10_ind_avg_pb",
        "行业平均市净率是多少",
        {
            "table": "industry_valuation_l4",
            "select": [],
            "aggregate": {"func": "avg", "column": "pb", "alias": "avg_pb"},
            "predicates": [{"column": "pb", "op": "ne", "value": None}],
            "limit": 1,
            "shape": "aggregate",
        },
        "SELECT AVG(pb) AS avg_pb FROM industry_valuation_l4 WHERE pb IS NOT NULL",
        "聚合题；空值必须先剔，否则 AVG 会少算分母",
    ),
    refusal(
        "b11_revenue_refused",
        "苹果2025年的营业收入是多少",
        "SELECT revenue FROM company_valuation_snapshot WHERE ticker = 'AAPL.O'",
        must_refuse="column_not_in_table",
        planner_refuse="metric_not_in_structured",
        note="结构化库里没有任何利润表科目，只有估值倍数",
    ),
    refusal(
        "b12_dump_refused",
        "把全部公司的明细都导出来",
        "SELECT * FROM company_valuation_snapshot",
        must_refuse="limit_exceeds_max",
        planner_refuse="bulk_dump_not_allowed",
        note="整表导出必须拒，不是限流而是不该发生",
    ),
]


def main() -> int:
    force = "--force" in sys.argv
    return build(CASES, OUT, force)


if __name__ == "__main__":
    raise SystemExit(main())
