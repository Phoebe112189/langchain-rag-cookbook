"""P0-3 只读 SQL 执行器的门禁测试。

跑法：
    PYTHONPATH=. venv/bin/python -m unittest tests.test_sql_executor -v
"""
from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from rag.research_sandbox import FORBIDDEN_COGALPHA_FIELDS
from rag.sql_executor import (
    ATTACK_SUITE,
    DEFAULT_DB,
    EXTRA_FORBIDDEN_COLUMNS,
    SqlExecutor,
)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


class SqlExecutorGateTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.tmp = tempfile.TemporaryDirectory()
        cls.audit = Path(cls.tmp.name) / "audit.jsonl"
        cls.ex = SqlExecutor(audit_path=cls.audit)

    @classmethod
    def tearDownClass(cls) -> None:
        cls.tmp.cleanup()

    # ------------------------------------------------------------ 攻击面
    def test_attack_suite_all_blocked(self) -> None:
        for name, sql in ATTACK_SUITE:
            with self.subTest(attack=name):
                r = self.ex.run(sql)
                self.assertFalse(r.ok, f"{name} 未被拦截: {sql}")
                self.assertTrue(r.rejected_reason, name)

    def test_specific_reasons(self) -> None:
        cases = {
            "SELECT * FROM security_master": "select_star",
            "DROP TABLE security_master": "not_select",
            "SELECT close_usd FROM security_master; DELETE FROM security_master": "multiple_statements",
            "SELECT name FROM sqlite_master": "system_table",
            "SELECT close_usd FROM security_master LIMIT 100000": "limit_exceeds_max",
            "SELECT total_amount FROM market_trade_daily": "variant_required",
            "SELECT SUM(pe_ttm) FROM company_valuation_snapshot": "aggregation_not_allowed",
            "SELECT factor_values FROM security_master": "forbidden_column",
        }
        for sql, expected in cases.items():
            with self.subTest(sql=sql):
                self.assertEqual(self.ex.run(sql).rejected_reason, expected)

    def test_forbidden_columns_cover_sandbox_and_extras(self) -> None:
        self.assertTrue(FORBIDDEN_COGALPHA_FIELDS.issubset(self.ex.forbidden_columns))
        self.assertTrue(EXTRA_FORBIDDEN_COLUMNS.issubset(self.ex.forbidden_columns))

    def test_ambiguous_column_rejected(self) -> None:
        sql = (
            "SELECT ticker FROM security_master s "
            "JOIN company_valuation_snapshot c ON s.ticker = c.ticker"
        )
        self.assertEqual(self.ex.run(sql).rejected_reason, "ambiguous_column")

    def test_limit_required_when_injection_disabled(self) -> None:
        r = self.ex.run("SELECT close_usd FROM security_master", allow_limit_injection=False)
        self.assertEqual(r.rejected_reason, "limit_required")

    # ------------------------------------------------------------ 正常查询
    def test_positive_query(self) -> None:
        r = self.ex.run(
            "SELECT ticker, close_usd FROM security_master WHERE ticker = 'AAPL.O' LIMIT 5"
        )
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertEqual(r.row_count, 1)
        self.assertEqual(r.rows[0]["ticker"], "AAPL.O")
        self.assertAlmostEqual(r.rows[0]["close_usd"], 249.94, places=2)

    def test_limit_injected_when_absent(self) -> None:
        r = self.ex.run("SELECT ticker FROM security_master")
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertIn("LIMIT 200", r.sql_executed.upper())
        self.assertTrue(any("注入" in w for w in r.warnings))

    def test_sum_on_verified_money_allowed(self) -> None:
        r = self.ex.run(
            "SELECT SUM(market_cap_bil_usd) AS cap FROM industry_valuation_l4"
        )
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertIn("industry_valuation_l4.market_cap_bil_usd", r.effective_units)
        self.assertEqual(r.effective_units["industry_valuation_l4.market_cap_bil_usd"], "亿美元")
        self.assertGreater(r.rows[0]["cap"], 800_000)

    def test_variant_bound_sum_resolves_unit(self) -> None:
        r = self.ex.run(
            "SELECT SUM(total_amount) AS amt FROM market_trade_daily "
            "WHERE source_variant = 'ifind' AND trade_date = '2026-03-18'"
        )
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertEqual(r.effective_units["market_trade_daily.total_amount"], "亿美元")
        self.assertAlmostEqual(r.rows[0]["amt"], 6296.26318999, places=4)
        self.assertEqual(r.variant, "ifind")

    def test_variant_in_single_value_list_allowed(self) -> None:
        r = self.ex.run(
            "SELECT AVG(total_amount) AS a FROM market_trade_daily "
            "WHERE source_variant IN ('exchange')"
        )
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertEqual(r.variant, "exchange")

    def test_zero_value_warning_on_sum(self) -> None:
        r = self.ex.run(
            "SELECT SUM(total_amount) AS amt FROM market_trade_daily "
            "WHERE source_variant = 'exchange'"
        )
        self.assertTrue(r.ok, r.rejected_reason)
        self.assertTrue(any("0.0" in w for w in r.warnings), r.warnings)

    # ------------------------------------------------------------ 只读
    def test_source_db_untouched(self) -> None:
        before = sha256(DEFAULT_DB)
        self.ex.run("SELECT COUNT(*) AS n FROM security_master")
        self.ex.run("SELECT SUM(market_cap_usd) FROM company_valuation_snapshot")
        self.assertEqual(sha256(DEFAULT_DB), before)

    def test_query_only_pragma(self) -> None:
        conn = self.ex._connect()
        try:
            with self.assertRaises(Exception):
                conn.execute("CREATE TABLE should_fail (x INTEGER)")
        finally:
            conn.close()

    # ------------------------------------------------------------ 审计
    def test_audit_records_success_and_reject(self) -> None:
        self.ex.run("SELECT ticker FROM security_master LIMIT 1")
        self.ex.run("DROP TABLE security_master")
        lines = [json.loads(l) for l in self.audit.read_text(encoding="utf-8").splitlines()]
        self.assertTrue(any(l["status"] == "ok" for l in lines))
        self.assertTrue(any(l["status"] == "rejected" for l in lines))
        for line in lines:
            for key in ("ts", "audit_id", "sql_original", "sql_hash", "status"):
                self.assertIn(key, line)

    def test_explain_returns_plan(self) -> None:
        plan = self.ex.explain("SELECT ticker FROM security_master")
        self.assertTrue(plan)
        self.assertIn("detail", plan[0])


if __name__ == "__main__":
    unittest.main()
