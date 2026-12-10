"""实体链接测试：公司名/ETF 名/行业名 → ticker 或 industry_name。

原则：宁可拒答，不许猜。同名多票必须给出候选并拒绝。
"""
from __future__ import annotations

import unittest

from rag.entity_linker import EntityLinker
from rag.nlq_planner import NLQueryEngine


class TestEntityLinker(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.linker = EntityLinker().load()

    def test_index_loaded(self):
        stats = self.linker.stats()
        self.assertGreater(stats["company"], 1000)
        self.assertGreater(stats["etf"], 1000)
        self.assertGreater(stats["industry"], 100)

    def test_chinese_company_name(self):
        hit, tied = self.linker.link_best("苹果的市盈率", "company")
        self.assertFalse(tied)
        self.assertIsNotNone(hit)
        self.assertEqual(hit.key, "AAPL.O")

    def test_ticker_with_venue(self):
        hit, _ = self.linker.link_best("AAPL.O 的市净率", "company")
        self.assertEqual(hit.key, "AAPL.O")

    def test_bare_ticker(self):
        hit, _ = self.linker.link_best("NVDA 现在多少钱", "company")
        self.assertEqual(hit.key, "NVDA.O")

    def test_suffix_stripped(self):
        hit, _ = self.linker.link_best("苹果公司的市值", "company")
        self.assertEqual(hit.key, "AAPL.O")

    def test_industry_name(self):
        hit, _ = self.linker.link_best("半导体产品行业最新成交额", "industry")
        self.assertEqual(hit.key, "半导体产品")

    def test_no_false_positive_on_type_words(self):
        for question in ("行业市值最高的五个行业", "现在一共有多少只 ETF", "全市场成交额是多少"):
            hit, tied = self.linker.link_best(question, "industry")
            self.assertIsNone(hit, f"{question} 不应命中行业实体")
            self.assertFalse(tied)

    def test_ambiguous_name_refused(self):
        hit, tied = self.linker.link_best("加州银行的市值", "company")
        self.assertIsNone(hit)
        self.assertGreaterEqual(len(tied), 2)

    def test_google_class_never_silently_picked(self):
        """谷歌A/谷歌C 是两个主体：要么不命中，要么按歧义拒答，绝不能悄悄挑一个。"""
        hit, tied = self.linker.link_best("谷歌的市盈率", "company")
        self.assertTrue(hit is None or len(tied) >= 2, f"静默命中了 {hit}")
        single, _ = self.linker.link_best("谷歌A的市盈率", "company")
        self.assertEqual(single.key, "GOOGL.O")


class TestPlannerWithEntities(unittest.TestCase):
    def test_company_lookup(self):
        answer = NLQueryEngine(planner="rules").answer("苹果的市盈率")
        self.assertEqual(answer.status, "ok")
        self.assertEqual(answer.plan["filters"], {"ticker": "AAPL.O"})
        self.assertAlmostEqual(answer.rows[0]["pe_ttm"], 31.155523842516, places=9)

    def test_industry_filter(self):
        answer = NLQueryEngine(planner="rules").answer("半导体产品行业最新成交额")
        self.assertEqual(answer.status, "ok")
        self.assertEqual(answer.plan["filters"], {"industry_name": "半导体产品"})
        self.assertAlmostEqual(answer.rows[0]["amount_100m_usd"], 900.9490636162, places=6)

    def test_ambiguous_entity_refused(self):
        answer = NLQueryEngine(planner="rules").answer("加州银行的市值")
        self.assertEqual(answer.status, "refused")
        self.assertIn("ambiguous_entity", answer.reason)

    def test_rank_not_narrowed_by_entity(self):
        answer = NLQueryEngine(planner="rules").answer("行业市值最高的五个行业")
        self.assertEqual(answer.status, "ok")
        self.assertEqual(answer.row_count, 5)
        self.assertFalse(answer.plan["filters"], "跨行业排名不应加实体过滤")


if __name__ == "__main__":
    unittest.main()
