"""P0-2 结构化目录的准入测试。

跑法（venv 内没有 pytest，用 unittest；装了 pytest 也能直接跑）：
    venv/bin/python -m unittest tests.test_structured_catalog -v
"""
from __future__ import annotations

import unittest

from rag.structured_catalog import STATE_ABSENT, STATE_MAPPED, STATE_TEXT_ONLY, StructuredCatalog


class StructuredCatalogTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.cat = StructuredCatalog.load()

    # ------------------------------------------------------------ 结构
    def test_tables_match_database(self) -> None:
        self.assertEqual(len(self.cat.tables), 19)

    def test_metric_state_split(self) -> None:
        summary = self.cat.coverage_summary()
        self.assertEqual(summary["metrics_total"], 62)
        self.assertEqual(summary["by_state"][STATE_MAPPED], 49)
        self.assertEqual(summary["by_state"][STATE_TEXT_ONLY], 8)
        self.assertEqual(summary["by_state"][STATE_ABSENT], 5)

    def test_no_schema_drift(self) -> None:
        drift = self.cat.drift_report()
        self.assertTrue(drift["available"])
        self.assertEqual(drift["issue_count"], 0, drift["issues"])

    def test_alias_self_test(self) -> None:
        result = self.cat.self_test()
        self.assertEqual(result["failed"], 0, result["failures"])
        self.assertEqual(result["pass_rate"], 1.0)

    def test_probe_fixture(self) -> None:
        result = self.cat.probe_test("eval/structured_catalog_probe_v1.json")
        self.assertEqual(result["failed"], 0, [r for r in result["rows"] if not r["ok"]])

    # ------------------------------------------------------------ 三态
    def test_gross_margin_is_text_only(self) -> None:
        r = self.cat.resolve("毛利率")
        self.assertIsNotNone(r.metric)
        self.assertEqual(r.metric.state, STATE_TEXT_ONLY)
        self.assertFalse(r.metric.queryable)

    def test_realtime_quote_is_absent(self) -> None:
        r = self.cat.resolve("实时行情")
        self.assertIsNotNone(r.metric)
        self.assertEqual(r.metric.state, STATE_ABSENT)

    def test_unknown_metric_refused(self) -> None:
        r = self.cat.resolve("夏普比率")
        self.assertIsNone(r.metric)

    # ------------------------------------------------------------ 单位
    def test_market_cap_bil_actually_100m_usd(self) -> None:
        spec = self.cat.tables["security_master"]
        ann = spec.column("market_cap_bil_usd")
        self.assertIsNotNone(ann)
        self.assertIn("亿美元", ann.unit)
        self.assertEqual(ann.unit_status, "verified")

    def test_total_amount_unit_inconsistent_across_variants(self) -> None:
        spec = self.cat.tables["market_trade_daily"]
        ann = spec.column("total_amount")
        self.assertEqual(ann.unit_status, "inconsistent")
        self.assertFalse(ann.aggregatable)

    # ------------------------------------------------------------ 准入
    def test_plan_rejects_aggregate_on_inconsistent_unit(self) -> None:
        errors = self.cat.validate_plan(
            {
                "table": "market_trade_daily",
                "metrics": ["total_amount"],
                "variant": "ifind",
                "aggregate": "sum",
                "limit": 10,
            }
        )
        self.assertTrue(any("unit_not_verified" in e for e in errors), errors)

    def test_plan_requires_variant(self) -> None:
        errors = self.cat.validate_plan(
            {"table": "market_trade_daily", "metrics": ["total_amount"], "limit": 10}
        )
        self.assertTrue(any("variant_required" in e for e in errors), errors)

    def test_plan_rejects_time_range_on_cross_section(self) -> None:
        errors = self.cat.validate_plan(
            {
                "table": "industry_heat_factor_daily",
                "metrics": ["heat_score"],
                "time_range": ("2026-01-01", "2026-03-18"),
                "limit": 10,
            }
        )
        self.assertTrue(any("time_series_on_cross_section" in e for e in errors), errors)

    def test_plan_rejects_unknown_column(self) -> None:
        errors = self.cat.validate_plan(
            {"table": "security_master", "metrics": ["gross_margin"], "limit": 10}
        )
        self.assertTrue(any("unknown_column" in e for e in errors), errors)

    def test_plan_accepts_valid_query(self) -> None:
        errors = self.cat.validate_plan(
            {
                "table": "company_valuation_snapshot",
                "metrics": ["market_cap_usd", "pe_ttm"],
                "filters": {"ticker": "AAPL.O"},
                "order": ("market_cap_usd", "desc"),
                "limit": 20,
            }
        )
        self.assertEqual(errors, [])

    def test_plan_rejects_limit_over_max(self) -> None:
        errors = self.cat.validate_plan(
            {"table": "security_master", "metrics": ["close_usd"], "limit": 9999}
        )
        self.assertTrue(any("limit_exceeds_max" in e for e in errors), errors)

    # ------------------------------------------------------------ 渲染
    def test_ddl_has_units_and_caveats(self) -> None:
        ddl = self.cat.prompt_context("market_trade_daily")
        self.assertIn("grain: series_by_variant", ddl)
        self.assertIn("亿美元（ifind）", ddl)
        self.assertIn("caveat:", ddl)


if __name__ == "__main__":
    unittest.main()
