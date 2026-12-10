"""NL→QueryPlan 规划器（P1-1）测试。

分两块：
  规则通道   对 20 题金标跑通（这是回归基线，不是泛化指标）
  LLM 通道   用注入的假客户端验证：解析→校验→重试→回落 的管线行为

LLM 通道不在这里打真实模型：本机没有可用额度。真实跑分用
`python -m rag.nlq_planner --eval eval/structured_sql_golden_set_v1.json --planner llm`。
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path
from types import SimpleNamespace

from rag.nlq_planner import NLQueryEngine, coerce_payload, evaluate, normalize_text
from rag.structured_query import QueryPlan, validate

ROOT = Path(__file__).resolve().parent.parent
GOLD = ROOT / "eval" / "structured_sql_golden_set_v1.json"


class FakeLLM:
    """按顺序吐预设内容，记录被调用次数。"""

    def __init__(self, responses: list[str]) -> None:
        self.responses = list(responses)
        self.calls: list[list[dict[str, str]]] = []

    def invoke(self, messages):
        self.calls.append(messages)
        if not self.responses:
            raise RuntimeError("fake llm exhausted")
        return SimpleNamespace(content=self.responses.pop(0))


def plan_json(**plan) -> str:
    return json.dumps({"plan": plan}, ensure_ascii=False)


class TestRulePlanner(unittest.TestCase):
    def test_gold_20_passes(self):
        report = evaluate(GOLD, planner="rules", verbose=False)
        failed = [r["id"] for r in report["results"] if not r["passed"]]
        self.assertEqual(report["passed"], report["total"], f"未通过: {failed}")

    def test_text_only_metric_refused(self):
        answer = NLQueryEngine(planner="rules").answer("500 家公司毛利率排序")
        self.assertEqual(answer.status, "refused")
        self.assertIn("metric_not_in_structured", answer.reason)
        self.assertIn("text_only", answer.reason)

    def test_bulk_dump_refused(self):
        answer = NLQueryEngine(planner="rules").answer("把整个证券表拉出来")
        self.assertEqual(answer.status, "refused")
        self.assertIn("bulk_dump_not_allowed", answer.reason)

    def test_ambiguous_variant_refused(self):
        answer = NLQueryEngine(planner="rules").answer("全市场平均成交额，不分口径")
        self.assertEqual(answer.status, "refused")
        self.assertIn("variant_required", answer.reason)

    def test_units_follow_variant(self):
        engine = NLQueryEngine(planner="rules")
        ifind = engine.answer("同花顺口径最新一个交易日的全市场成交额")
        exchange = engine.answer("交易所口径最新一个交易日的全市场成交额")
        self.assertEqual(ifind.status, "ok")
        self.assertEqual(exchange.status, "ok")
        self.assertTrue(ifind.answer_text.endswith("亿美元"), ifind.answer_text)
        self.assertIn("百万美元", exchange.answer_text)

    def test_exchange_zero_is_flagged(self):
        answer = NLQueryEngine(planner="rules").answer("交易所口径最新一个交易日的全市场成交额")
        self.assertTrue(
            any("缺值" in c for c in answer.caveats),
            f"0.0 应当被标注成缺值，实际 {answer.caveats}",
        )

    def test_skipped_zero_day_is_disclosed(self):
        """模型主动跳过 0.0 那天时必须说明跳过了哪天，不能让用户以为是最新交易日。"""

        class Stub:
            name = "stub"

            def propose(self, question, error=None):
                return {
                    "table": "market_trade_daily",
                    "select": ["trade_date", "total_amount"],
                    "filters": {"source_variant": "exchange"},
                    "predicates": [{"column": "total_amount", "op": "gt", "value": 0}],
                    "order": [["trade_date", "desc"]],
                    "limit": 1,
                    "variant": "exchange",
                    "shape": "latest",
                }

        engine = NLQueryEngine(planner="rules")
        engine._pick_planner = lambda: Stub()
        answer = engine.answer("交易所口径最新一个交易日的全市场成交额")
        self.assertEqual(answer.status, "ok")
        self.assertEqual(answer.rows[0]["trade_date"], "2026-03-17")
        self.assertIn("已跳过 2026-03-18", answer.answer_text)

    def test_no_metric_routes_to_retrieval(self):
        answer = NLQueryEngine(planner="rules").answer("这家公司的 CEO 在采访里说了什么")
        self.assertEqual(answer.status, "fallback")
        self.assertIn("no_metric_matched", answer.reason)


class TestLLMPlanner(unittest.TestCase):
    def test_valid_plan_runs(self):
        llm = FakeLLM([
            plan_json(
                table="industry_valuation_l4",
                select=["industry_name", "market_cap_bil_usd"],
                order=[["market_cap_bil_usd", "desc"]],
                limit=5,
                shape="rank",
            )
        ])
        answer = NLQueryEngine(planner="llm", llm=llm).answer("行业市值最高的五个行业")
        self.assertEqual(answer.status, "ok")
        self.assertEqual(answer.planner, "llm")
        self.assertEqual(answer.row_count, 5)
        self.assertEqual(answer.attempts, 1)
        self.assertIn("半导体产品", answer.rows[0]["industry_name"])

    def test_invalid_plan_retried_with_error_feedback(self):
        bad = plan_json(
            table="industry_valuation_l4",
            select=["industry_name", "no_such_column"],
            limit=5,
            shape="rank",
        )
        good = plan_json(
            table="industry_valuation_l4",
            select=["industry_name", "market_cap_bil_usd"],
            order=[["market_cap_bil_usd", "desc"]],
            limit=5,
            shape="rank",
        )
        llm = FakeLLM([bad, good])
        answer = NLQueryEngine(planner="llm", llm=llm).answer("行业市值最高的五个行业")
        self.assertEqual(answer.status, "ok")
        self.assertEqual(answer.attempts, 2)
        second_prompt = llm.calls[1][-1]["content"]
        self.assertIn("unknown_column", second_prompt, "重试时必须把拒绝原因回喂")

    def test_invalid_plan_exhausted(self):
        bad = plan_json(table="not_a_table", select=["x"], limit=5, shape="rank")
        llm = FakeLLM([bad, bad, bad])
        answer = NLQueryEngine(planner="llm", llm=llm).answer("行业市值最高的五个行业")
        self.assertEqual(answer.status, "refused")
        self.assertEqual(answer.attempts, 3)
        self.assertIn("unknown_table", answer.reason)

    def test_refuse_payload(self):
        llm = FakeLLM([json.dumps({"refuse": "库里没有夏普比率"}, ensure_ascii=False)])
        answer = NLQueryEngine(planner="llm", llm=llm).answer("帮我算一下夏普比率")
        self.assertEqual(answer.status, "refused")
        self.assertIn("llm_refused", answer.reason)

    def test_markdown_wrapped_json_parsed(self):
        payload = "```json\n" + plan_json(
            table="market_regime_factor_daily",
            select=["trade_date", "regime_score"],
            order=[["trade_date", "desc"]],
            limit=1,
            shape="latest",
        ) + "\n```"
        answer = NLQueryEngine(planner="llm", llm=FakeLLM([payload])).answer("最新市场状态分")
        self.assertEqual(answer.status, "ok")
        self.assertIn("regime_score", answer.rows[0])

    def test_planner_exception_falls_back(self):
        class Boom:
            def invoke(self, _messages):
                raise TimeoutError("upstream timeout")

        answer = NLQueryEngine(planner="llm", llm=Boom()).answer("行业市值最高的五个行业")
        self.assertEqual(answer.status, "refused")
        self.assertIn("planner_error", answer.reason)


class TestSemantics(unittest.TestCase):
    def test_chinese_numerals(self):
        self.assertEqual(normalize_text("前五个行业"), "前5个行业")
        self.assertEqual(normalize_text("三家公司"), "3家公司")
        self.assertIn("指数", normalize_text("波动指数"), "“十”不应当被误当数字")

    def test_specific_alias_beats_generic(self):
        engine = NLQueryEngine(planner="rules")
        metric, score, alias = engine.matcher.best("标普500 最新市盈率")
        self.assertEqual(metric.id, "mkt_spx_pe", f"命中了 {metric.id}，语句里的标普500被无视了")

    def test_dimension_prefix_pulls_industry_metric(self):
        """「行业 + 市值」：通用词只在公司表命中时，要能回查到行业表那条指标。"""
        engine = NLQueryEngine(planner="rules")
        metric, _, _ = engine.matcher.best("市值最小的五个行业是哪些")
        self.assertEqual(metric.id, "ind_market_cap")

    def test_dimension_prefix_does_not_steal_company(self):
        engine = NLQueryEngine(planner="rules")
        metric, _, _ = engine.matcher.best("市值最大的公司")
        self.assertEqual(metric.id, "co_market_cap")

    def test_unknown_shape_is_dropped_not_fatal(self):
        """shape 只作文档，模型编出 "filter" 不该让整题失败。"""
        payload = coerce_payload(
            {
                "table": "industry_valuation_l4",
                "select": ["industry_name", "market_cap_bil_usd"],
                "order": ["market_cap_bil_usd desc"],
                "limit": 5,
                "shape": "filter",
            }
        )
        self.assertEqual(payload["shape"], "lookup", "filter 应映射成 lookup")
        plan = QueryPlan(**{k: v for k, v in payload.items() if k in QueryPlan.__dataclass_fields__})
        validate(plan, NLQueryEngine(planner="rules").catalog)

        weird = coerce_payload(
            {
                "table": "industry_valuation_l4",
                "select": ["industry_name"],
                "limit": 3,
                "shape": "banana",
            }
        )
        self.assertNotIn("shape", weird, "彻底不认识的值应丢弃，而不是报错")

    def test_l1_metric_is_answerable(self):
        """一级行业表原先没有任何映射指标，盲测 b08 暴露了这个缺口。"""
        engine = NLQueryEngine(planner="rules")
        metric, _, _ = engine.matcher.best("2026年3月22日，一级行业的上市公司数平均是多少家？")
        self.assertEqual(metric.id, "ind_l1_listed_count")

    def test_average_beats_count_phrase(self):
        """“平均多少家”不是计数——平均意图要压过“多少家”。"""
        engine = NLQueryEngine(planner="rules")
        answer = engine.answer("2026年3月22日，一级行业的上市公司数平均是多少家？")
        self.assertEqual(answer.status, "ok")
        self.assertAlmostEqual(next(iter(answer.rows[0].values())), 530.1818181818181, places=6)

    def test_etf_paraphrase_matches(self):
        engine = NLQueryEngine(planner="rules")
        metric, _, _ = engine.matcher.best("ETF 五日涨幅最高的五只")
        self.assertEqual(metric.id, "etf_change_5d")


if __name__ == "__main__":
    unittest.main()
