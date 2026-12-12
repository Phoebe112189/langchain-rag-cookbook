"""P0-4 回归：QueryPlan 改造后必须与冻结基线逐字段一致。

基线来自 `artifacts/quant/baseline_20261209/baseline_answers.json`，
是改造**前**的硬编码 SQL 实跑结果。这里只做比对，不重算基线。

跑法：
    PYTHONPATH=. venv/bin/python -m unittest tests.test_quant_agent_structured_regression -v
"""
from __future__ import annotations

import inspect
import json
import unittest
from pathlib import Path

from rag import quant_agent_assistant as qaa

BASELINE = (
    Path(__file__).resolve().parent.parent
    / "artifacts"
    / "quant"
    / "baseline_20261209"
    / "baseline_answers.json"
)


def by_id(baseline: dict, query_id: str) -> dict:
    for q in baseline["queries"]:
        if q["id"] == query_id:
            return q
    raise KeyError(query_id)


class QuantAgentRegressionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.baseline = json.loads(BASELINE.read_text(encoding="utf-8"))
        cls.trade_date = cls.baseline["resolved_params"]["trade_date"]
        cls.bundle_id = cls.baseline["resolved_params"]["bundle_id"]

    def assertRowsEqual(self, actual: list[dict], expected: list[dict], keys: list[str]) -> None:
        self.assertEqual(len(actual), len(expected))
        for got, want in zip(actual, expected):
            for key in keys:
                with self.subTest(key=key, expected=want[key]):
                    if isinstance(want[key], float):
                        self.assertAlmostEqual(got[key], want[key], places=10)
                    else:
                        self.assertEqual(got[key], want[key])

    # ------------------------------------------------------------ 单点查询
    def test_latest_trade_date(self) -> None:
        expected = by_id(self.baseline, "q1_latest_trade_date")["rows"][0]["latest"]
        self.assertEqual(qaa._fetch_latest_trade_date(), expected)

    def test_latest_bundle(self) -> None:
        expected = by_id(self.baseline, "q5_latest_bundle")["rows"][0]["snapshot_bundle_id"]
        self.assertEqual(qaa._fetch_latest_bundle(), expected)

    # ------------------------------------------------------------ 结构化摘要
    def test_structured_summary_matches_baseline(self) -> None:
        summary = qaa.load_structured_data({})["structured_summary"]
        self.assertEqual(summary["status"], "ok")
        self.assertEqual(summary["trade_date"], self.trade_date)

        regime_expected = by_id(self.baseline, "q2_market_regime")["rows"][0]
        for key, want in regime_expected.items():
            with self.subTest(field=key):
                self.assertAlmostEqual(summary["market_regime"][key], want, places=10)

        heat_expected = by_id(self.baseline, "q3_top_industry_heat")["rows"]
        heat_actual = [
            {"industry": r["industry"], "heat": r["heat"]} for r in summary["top_industry_heat"]
        ]
        self.assertRowsEqual(
            heat_actual,
            [{"industry": r["industry_name"], "heat": r["heat_score"]} for r in heat_expected],
            ["industry", "heat"],
        )

        etf_expected = by_id(self.baseline, "q4_top_etf_momentum")["rows"]
        etf_actual = [
            {"ticker": r["ticker"], "momentum": r["momentum"]}
            for r in summary["top_etf_momentum"]
        ]
        self.assertRowsEqual(
            etf_actual,
            [{"ticker": r["ticker"], "momentum": r["momentum_score"]} for r in etf_expected],
            ["ticker", "momentum"],
        )

    def test_explicit_trade_date_respected(self) -> None:
        summary = qaa.load_structured_data({"trade_date": "2026-03-17"})["structured_summary"]
        self.assertEqual(summary["trade_date"], "2026-03-17")
        self.assertEqual(summary["status"], "ok")

    # ------------------------------------------------------------ 视觉摘要
    def test_visual_overlay_matches_baseline(self) -> None:
        overlay = qaa.load_visual_overlay({})["visual_summary"]
        self.assertEqual(overlay["status"], "ok")
        self.assertEqual(overlay["bundle_id"], self.bundle_id)

        profiles_expected = by_id(self.baseline, "q6_visual_profiles")["rows"]
        self.assertRowsEqual(
            overlay["profiles"],
            [{"profile_id": r["profile_id"], "rows": r["n"]} for r in profiles_expected],
            ["profile_id", "rows"],
        )
        # q7 基线里 visual_signal_summary 就是 0 行，改造后必须还是 0 行
        self.assertEqual(len(overlay["signals"]), by_id(self.baseline, "q7_visual_signals")["row_count"])

    # ------------------------------------------------------------ 结构约束
    def test_no_raw_sql_left_in_agent(self) -> None:
        source = inspect.getsource(qaa)
        self.assertNotIn("sqlite3", source, "助手模块不应再直接建连接")
        self.assertNotIn("SELECT ", source, "助手模块不应再内联 SQL")
        self.assertIn("run_plan", source)

    def test_all_queries_are_audited(self) -> None:
        before = qaa._executor().audit_path
        self.assertIsNotNone(before)
        size_before = before.stat().st_size if before.exists() else 0
        qaa.load_structured_data({})
        size_after = before.stat().st_size
        self.assertGreater(size_after, size_before, "结构化查询应写入审计日志")


if __name__ == "__main__":
    unittest.main()
