"""P0-4 QueryPlan 模板层测试。

跑法：
    PYTHONPATH=. venv/bin/python -m unittest tests.test_structured_query -v
"""
from __future__ import annotations

import unittest

from rag.sql_executor import SqlExecutor
from rag.structured_catalog import StructuredCatalog
from rag.structured_query import (
    PlanError,
    QueryPlan,
    grouped_count,
    latest_value,
    run_plan,
    rows_by,
    series,
    validate,
)


class QueryPlanRenderTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cat = StructuredCatalog.load()
        cls.ex = SqlExecutor(catalog=cls.cat, audit_path=None)

    # ------------------------------------------------------------ 渲染
    def test_filters_become_placeholders(self) -> None:
        plan = rows_by(
            "industry_heat_factor_daily",
            ["industry_name", "heat_score"],
            {"snapshot_date": "2026-03-18"},
            [("heat_score", "desc")],
            limit=5,
        )
        sql, params = plan.to_sql(self.cat)
        self.assertIn("WHERE snapshot_date = ?", sql)
        self.assertIn("ORDER BY heat_score DESC", sql)
        self.assertIn("LIMIT 5", sql)
        self.assertEqual(params, ["2026-03-18"])

    def test_variant_is_inlined(self) -> None:
        plan = series(
            "market_trade_daily",
            ["trade_date", "total_amount"],
            "2026-01-01",
            "2026-03-18",
            order=[("trade_date", "asc")],
            variant="ifind",
        )
        sql, params = plan.to_sql(self.cat)
        self.assertIn("source_variant = 'ifind'", sql)
        self.assertEqual(params, ["2026-01-01", "2026-03-18"])

    def test_filters_sorted_for_determinism(self) -> None:
        a = QueryPlan(table="security_master", select=["ticker"], filters={"ticker": "A.N", "exchange_name": "x"})
        b = QueryPlan(table="security_master", select=["ticker"], filters={"exchange_name": "x", "ticker": "A.N"})
        self.assertEqual(a.to_sql(self.cat), b.to_sql(self.cat))

    def test_invalid_order_direction(self) -> None:
        plan = QueryPlan(table="security_master", select=["ticker"], order=[("ticker", "sideways")])
        with self.assertRaises(PlanError):
            plan.to_sql(self.cat)

    def test_empty_projection(self) -> None:
        with self.assertRaises(PlanError):
            QueryPlan(table="security_master").to_sql(self.cat)

    # ------------------------------------------------------------ 校验
    def test_time_range_on_cross_section_rejected(self) -> None:
        plan = series(
            "industry_heat_factor_daily",
            ["industry_name", "heat_score"],
            "2026-01-01",
            "2026-03-18",
        )
        with self.assertRaises(PlanError) as ctx:
            run_plan(plan, self.ex, self.cat)
        self.assertTrue(any("time_series_on_cross_section" in e for e in ctx.exception.errors))

    def test_variant_required_for_market_trade(self) -> None:
        plan = QueryPlan(
            table="market_trade_daily",
            select=["trade_date", "total_amount"],
            order=[("trade_date", "desc")],
            limit=3,
        )
        with self.assertRaises(PlanError) as ctx:
            run_plan(plan, self.ex, self.cat)
        self.assertTrue(any("variant_required" in e for e in ctx.exception.errors))

    def test_sum_on_ratio_rejected(self) -> None:
        plan = QueryPlan(
            table="company_valuation_snapshot",
            aggregate={"func": "sum", "column": "pe_ttm", "alias": "s"},
            limit=1,
        )
        result = run_plan(plan, self.ex, self.cat)
        self.assertFalse(result.ok)
        self.assertEqual(result.rejected_reason, "aggregation_not_allowed")

    def test_limit_over_max_rejected(self) -> None:
        plan = QueryPlan(table="security_master", select=["ticker"], limit=9999)
        with self.assertRaises(PlanError) as ctx:
            run_plan(plan, self.ex, self.cat)
        self.assertTrue(any("limit_exceeds_max" in e for e in ctx.exception.errors))

    # ------------------------------------------------------------ 实跑
    def test_latest_value(self) -> None:
        r = run_plan(latest_value("market_regime_factor_daily", "trade_date"), self.ex, self.cat)
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertEqual(r.rows[0]["latest"], "2026-03-18")

    def test_rank_returns_five(self) -> None:
        plan = rows_by(
            "industry_heat_factor_daily",
            ["industry_name", "heat_score"],
            {"snapshot_date": "2026-03-18"},
            [("heat_score", "desc")],
            limit=5,
        )
        r = run_plan(plan, self.ex, self.cat)
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertEqual(r.row_count, 5)
        self.assertEqual(r.rows[0]["industry_name"], "半导体产品")

    def test_grouped_count(self) -> None:
        r = run_plan(
            grouped_count(
                "visual_snapshot_registry",
                ["profile_id"],
                {"snapshot_bundle_id": "finviz_260320_auto"},
            ),
            self.ex,
            self.cat,
        )
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertEqual(r.row_count, 5)
        self.assertTrue(all(row["n"] == 4 for row in r.rows))

    def test_series_with_variant(self) -> None:
        plan = series(
            "market_trade_daily",
            ["trade_date", "total_amount"],
            "2026-03-01",
            "2026-03-18",
            order=[("trade_date", "asc")],
            variant="ifind",
        )
        r = run_plan(plan, self.ex, self.cat)
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertGreater(r.row_count, 5)
        self.assertEqual(r.variant, "ifind")


class TestAggregateShapeGuard(unittest.TestCase):
    """聚合 + 维度列 + 没有 group_by：必须判错，不能带着随意一行执行。"""

    def setUp(self) -> None:
        self.cat = StructuredCatalog.load()

    def test_dimension_without_group_by_rejected(self) -> None:
        plan = QueryPlan(
            table="industry_valuation_l4",
            select=["industry_name"],
            aggregate={"func": "count", "column": "industry_name", "alias": "n"},
            predicates=[{"column": "pe_ttm", "op": "gt", "value": 50}],
            limit=1,
            shape="count",
        )
        with self.assertRaises(PlanError) as ctx:
            validate(plan, self.cat)
        self.assertTrue(any("dimension_without_group_by" in e for e in ctx.exception.errors))

    def test_group_by_makes_it_valid(self) -> None:
        plan = QueryPlan(
            table="industry_valuation_l4",
            select=["industry_name"],
            aggregate={"func": "count", "column": "industry_name", "alias": "n"},
            group_by=["industry_name"],
            limit=5,
            shape="aggregate",
        )
        validate(plan, self.cat)  # 不抛即通过

    def test_pure_aggregate_still_valid(self) -> None:
        plan = QueryPlan(
            table="industry_valuation_l4",
            select=[],
            aggregate={"func": "count", "column": "industry_name", "alias": "n"},
            limit=1,
            shape="count",
        )
        validate(plan, self.cat)


if __name__ == "__main__":
    unittest.main()
