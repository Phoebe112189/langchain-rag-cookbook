"""结构化 SQL 金标题集（20 题）回归。

分两层：
  1. 金标题自身合法：db hash 对得上、题目里的 plan 能过 catalog 校验。
  2. 金标题能跑通：查询题走 QueryPlan→执行器，与独立 SQL 算出的期望值逐字段比对；
     对账题断言比值区间；必拒题断言拒绝码。

金标题的期望值不是 QueryPlan 算出来的，是直接读库算的（见 build 脚本），
所以这一层能抓到 SQL 构造错误，而不是自己跟自己对答案。
"""
from __future__ import annotations

import hashlib
import json
import math
import unittest
from pathlib import Path

from rag.sql_executor import SqlExecutor, SqlRejected
from rag.structured_catalog import StructuredCatalog
from rag.structured_query import QueryPlan, run_plan, validate

ROOT = Path(__file__).resolve().parent.parent
GOLD = ROOT / "eval" / "structured_sql_golden_set_v1.json"
DB = ROOT / "artifacts" / "quant" / "quant_structured.db"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for block in iter(lambda: fh.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _close(actual, expected, tol: float = 1e-6) -> bool:
    if isinstance(expected, float) or isinstance(actual, float):
        try:
            a, e = float(actual), float(expected)
        except (TypeError, ValueError):
            return False
        if math.isnan(a) or math.isnan(e):
            return False
        return math.isclose(a, e, rel_tol=tol, abs_tol=1e-9)
    return actual == expected


class TestStructuredSqlGoldenSet(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.gold = json.loads(GOLD.read_text(encoding="utf-8"))
        cls.catalog = StructuredCatalog.load()
        cls.executor = SqlExecutor(catalog=cls.catalog, audit_path=None)
        cls.cases = cls.gold["cases"]

    def test_gold_size_and_mix(self):
        # 20 条原题中 sql10 于 2026-12-10 退役（库内无唯一金标），故为 19。
        self.assertEqual(self.gold["case_count"], 19)
        self.assertEqual(len(self.cases), 19)
        kinds = self.gold["kind_counts"]
        self.assertEqual(kinds["query"] + kinds["invariant"] + kinds["refusal"], 19)
        ids = [c["id"] for c in self.cases]
        self.assertEqual(len(ids), len(set(ids)), "题目 id 必须唯一")
        # 退役题必须留在退役清单里，不能悄悄消失也不能回到可评分集合
        retired = {c["id"] for c in self.gold.get("retired_cases", [])}
        self.assertIn("sql10_mkt_amount_latest_exchange_zero", retired)
        self.assertFalse(retired & set(ids), "退役题不得出现在可评分题集中")

    def test_gold_is_pinned_to_current_db(self):
        self.assertEqual(
            _sha256(DB),
            self.gold["db_sha256"],
            "库已变化，金标题失效；确认是预期变更后重跑 build_structured_sql_goldenset.py --force",
        )

    def test_query_cases(self):
        failures: list[str] = []
        for case in self.cases:
            if case["kind"] != "query":
                continue
            with self.subTest(case=case["id"]):
                try:
                    plan = QueryPlan(
                        **{
                            k: v
                            for k, v in case["plan"].items()
                            if k in QueryPlan.__dataclass_fields__
                        }
                    )
                    validate(plan, self.catalog)
                    result = run_plan(plan, executor=self.executor, catalog=self.catalog)
                except Exception as exc:  # noqa: BLE001
                    failures.append(f"{case['id']}: 执行失败 {type(exc).__name__}: {exc}")
                    continue

                expected = case["expected_rows"]
                if result.row_count != len(expected):
                    failures.append(
                        f"{case['id']}: 行数 {result.row_count} != {len(expected)}"
                    )
                    continue
                for i, (got, want) in enumerate(zip(result.rows, expected)):
                    for key, value in want.items():
                        if key not in got:
                            failures.append(f"{case['id']}: 第 {i} 行缺列 {key}")
                            break
                        if not _close(got[key], value):
                            failures.append(
                                f"{case['id']}: 第 {i} 行 {key} = {got[key]!r}, 期望 {value!r}"
                            )

        if failures:
            self.fail("查询题失败:\n  " + "\n  ".join(failures))

    def test_invariant_cases(self):
        failures: list[str] = []
        for case in self.cases:
            if case["kind"] != "invariant":
                continue
            with self.subTest(case=case["id"]):
                try:
                    result = self.executor.run(case["independent_sql"])
                except Exception as exc:  # noqa: BLE001
                    failures.append(f"{case['id']}: 执行失败 {type(exc).__name__}: {exc}")
                    continue
                row = result.rows[0]
                for spec in case["assertions"]:
                    if spec["op"] != "ratio_between":
                        failures.append(f"{case['id']}: 未知断言 {spec['op']}")
                        continue
                    a, b = float(row[spec["a"]]), float(row[spec["b"]])
                    if b == 0:
                        failures.append(f"{case['id']}: 分母为 0")
                        continue
                    ratio = a / b
                    if not (spec["min"] <= ratio <= spec["max"]):
                        failures.append(
                            f"{case['id']}: {spec['a']}/{spec['b']} = {ratio:.6f} "
                            f"超出 [{spec['min']}, {spec['max']}]"
                        )
        if failures:
            self.fail("对账题失败:\n  " + "\n  ".join(failures))

    def test_refusal_cases(self):
        failures: list[str] = []
        for case in self.cases:
            if case["kind"] != "refusal":
                continue
            with self.subTest(case=case["id"]):
                try:
                    result = self.executor.run(case["attempt_sql"])
                except SqlRejected as exc:
                    if not exc.reason.startswith(case["must_refuse"]):
                        failures.append(
                            f"{case['id']}: 拒绝码 {exc.reason} != {case['must_refuse']}"
                        )
                    continue
                except Exception as exc:  # noqa: BLE001
                    failures.append(f"{case['id']}: 非预期异常 {type(exc).__name__}: {exc}")
                    continue
                if result.ok:
                    failures.append(f"{case['id']}: 应当被拒，实际执行成功")
                elif not result.rejected_reason.startswith(case["must_refuse"]):
                    failures.append(
                        f"{case['id']}: 拒绝码 {result.rejected_reason} != {case['must_refuse']}"
                    )
        if failures:
            self.fail("必拒题失败:\n  " + "\n  ".join(failures))


if __name__ == "__main__":
    unittest.main()
