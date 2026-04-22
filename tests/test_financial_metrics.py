"""Tests for scripts/Windows/financial_metrics.py"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Allow importing from scripts/Windows without installing as a package
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts" / "Windows"))

from financial_metrics import (  # noqa: E402
    WEIGHT_PROFILES,
    compute_composite_score,
    compute_financial_scores,
    score_evidence_coverage,
    score_investment_logic_alignment,
    score_numeric_accuracy,
    score_risk_factor_coverage,
    score_ticker_entity_match,
)


# ---------------------------------------------------------------------------
# numeric_accuracy
# ---------------------------------------------------------------------------

class TestNumericAccuracy:
    def test_no_gold_returns_one(self):
        assert score_numeric_accuracy({}, "any answer") == 1.0

    def test_exact_match(self):
        item = {"gold_numerics": [{"name": "rev_yoy", "value": 0.42, "tolerance": 0.02}]}
        assert score_numeric_accuracy(item, "营收同比增长42%") == 1.0

    def test_within_tolerance(self):
        item = {"gold_numerics": [{"name": "rev_yoy", "value": 0.42, "tolerance": 0.05}]}
        # 43% is within 5% relative tolerance of 42%
        assert score_numeric_accuracy(item, "营收同比增长43%") == 1.0

    def test_outside_tolerance(self):
        item = {"gold_numerics": [{"name": "rev_yoy", "value": 0.42, "tolerance": 0.01}]}
        assert score_numeric_accuracy(item, "营收同比增长50%") == 0.0

    def test_partial_match(self):
        item = {
            "gold_numerics": [
                {"name": "rev_yoy", "value": 0.42, "tolerance": 0.02},
                {"name": "np_yoy", "value": 0.31, "tolerance": 0.02},
            ]
        }
        # Only 42% present
        assert score_numeric_accuracy(item, "营收同比增长42%") == 0.5

    def test_no_numbers_in_answer(self):
        item = {"gold_numerics": [{"name": "rev_yoy", "value": 0.42, "tolerance": 0.02}]}
        assert score_numeric_accuracy(item, "没有数字") == 0.0

    def test_integer_match(self):
        item = {"gold_numerics": [{"name": "inv_days", "value": 68, "tolerance": 0.05}]}
        assert score_numeric_accuracy(item, "库存周转天数为68天") == 1.0

    def test_zero_reference(self):
        item = {"gold_numerics": [{"name": "growth", "value": 0.0, "tolerance": 0.01}]}
        # 0 in answer matches 0 reference exactly
        assert score_numeric_accuracy(item, "增长率为0%") == 1.0

    def test_range_pattern_expansion(self):
        # '15-20%' should expand to '15% 20%', extracting both 0.15 and 0.20
        item = {"gold_numerics": [
            {"name": "low", "value": 0.15, "tolerance": 0.01},
            {"name": "high", "value": 0.20, "tolerance": 0.01},
        ]}
        assert score_numeric_accuracy(item, "预计增长15-20%") == 1.0

    def test_yiyi_unit(self):
        # '600亿' should extract to 6e10
        item = {"gold_numerics": [{"name": "capex", "value": 6e10, "tolerance": 0.10}]}
        assert score_numeric_accuracy(item, "资本开支指引中值约为600亿美元") == 1.0


# ---------------------------------------------------------------------------
# ticker_entity_match
# ---------------------------------------------------------------------------

class TestTickerEntityMatch:
    def test_no_gold_returns_one(self):
        assert score_ticker_entity_match({}, "任何答案") == 1.0

    def test_exact_ticker_found(self):
        # ticker in answer → ticker_score=1.0, no companies → named_score=1.0
        item = {"gold_entities": {"tickers": ["600519"], "companies": [], "sectors": []}}
        assert score_ticker_entity_match(item, "贵州茅台(600519)") == pytest.approx(1.0)

    def test_company_name_found(self):
        # company found → named_score=1.0, no tickers → ticker_score=1.0
        item = {"gold_entities": {"tickers": [], "companies": ["海力士"], "sectors": []}}
        assert score_ticker_entity_match(item, "SK海力士本季度表现良好") == pytest.approx(1.0)

    def test_partial_company_jaccard(self):
        # Two companies, only one found → Jaccard = 1/2 → 0.8*(1/2) + 0.2*1.0 = 0.60
        item = {"gold_entities": {"tickers": [], "companies": ["英伟达", "AMD"], "sectors": []}}
        score = score_ticker_entity_match(item, "英伟达的算力持续领先")
        assert score == pytest.approx(0.8 * (1 / 2) + 0.2 * 1.0, rel=1e-3)

    def test_ticker_not_found_penalizes_minimally(self):
        # Ticker code absent but no companies/sectors → named_score=1.0, ticker_score=0.0
        # Score = 0.8 * 1.0 + 0.2 * 0.0 = 0.8 (not 0.0 like old Jaccard)
        item = {"gold_entities": {"tickers": ["TSMC"], "companies": [], "sectors": []}}
        assert score_ticker_entity_match(item, "与目标实体完全无关的答案") == pytest.approx(0.8)

    def test_company_miss_ticker_hit(self):
        # Ticker found (score=1.0), company not found → named=0.0
        # Score = 0.8 * 0.0 + 0.2 * 1.0 = 0.2
        item = {"gold_entities": {"tickers": ["NVDA"], "companies": ["英伟达"], "sectors": []}}
        score = score_ticker_entity_match(item, "NVDA posted strong results")
        assert score == pytest.approx(0.2)

    def test_sector_found(self):
        item = {"gold_entities": {"tickers": [], "companies": [], "sectors": ["先进封装"]}}
        assert score_ticker_entity_match(item, "先进封装产业链需求旺盛") == pytest.approx(1.0)


# ---------------------------------------------------------------------------
# evidence_coverage
# ---------------------------------------------------------------------------

class TestEvidenceCoverage:
    def test_no_evidence_returns_one(self):
        item = {"context_metadata": []}
        assert score_evidence_coverage(item, "any answer") == 1.0

    def test_full_coverage(self):
        item = {
            "context_metadata": [
                {"role": "strong", "evidence_span": "营收同比增长42%，净利润同比增长31%"}
            ]
        }
        answer = "营收增长了42%。净利润同比增长31%。"
        score = score_evidence_coverage(item, answer)
        assert score >= 0.5

    def test_zero_coverage(self):
        item = {
            "context_metadata": [
                {"role": "strong", "evidence_span": "特定技术参数xyz789"}
            ]
        }
        answer = "完全不相关的内容。毫无关联。"
        score = score_evidence_coverage(item, answer)
        assert score == 0.0

    def test_distractor_excluded(self):
        # distractor role should not contribute to evidence
        item = {
            "context_metadata": [
                {"role": "distractor", "evidence_span": "干扰信息完全不相关xyz"},
                {"role": "strong", "evidence_span": "营收同比增长42%"},
            ]
        }
        answer = "营收增长了42%。"
        score = score_evidence_coverage(item, answer)
        assert score > 0.0

    def test_empty_answer(self):
        item = {
            "context_metadata": [
                {"role": "strong", "evidence_span": "营收同比增长42%"}
            ]
        }
        assert score_evidence_coverage(item, "") == 0.0


# ---------------------------------------------------------------------------
# risk_factor_coverage
# ---------------------------------------------------------------------------

class TestRiskFactorCoverage:
    def test_no_gold_returns_one(self):
        assert score_risk_factor_coverage({}, "answer") == 1.0

    def test_full_coverage(self):
        item = {"gold_risks": ["fx_risk", "customer_concentration"]}
        answer = "主要风险包括汇率波动和客户集中度过高。"
        assert score_risk_factor_coverage(item, answer) == 1.0

    def test_partial_coverage(self):
        item = {"gold_risks": ["fx_risk", "inventory", "competition"]}
        answer = "汇率波动是主要风险，库存压力也需关注。"
        score = score_risk_factor_coverage(item, answer)
        # fx_risk and inventory matched, competition not
        assert abs(score - 2 / 3) < 0.01

    def test_no_coverage(self):
        item = {"gold_risks": ["fx_risk"]}
        answer = "公司基本面良好，无明显风险。"
        assert score_risk_factor_coverage(item, answer) == 0.0

    def test_english_keyword(self):
        item = {"gold_risks": ["fx_risk"]}
        answer = "The company faces significant FX exposure from overseas revenue."
        assert score_risk_factor_coverage(item, answer) == 1.0

    def test_unknown_category_fallback(self):
        # An unknown category falls back to using the category name as keyword
        item = {"gold_risks": ["unknown_cat_xyz"]}
        answer = "unknown_cat_xyz mentioned explicitly"
        assert score_risk_factor_coverage(item, answer) == 1.0


# ---------------------------------------------------------------------------
# investment_logic_alignment
# ---------------------------------------------------------------------------

class TestInvestmentLogicAlignment:
    def test_no_gold_returns_one(self):
        assert score_investment_logic_alignment({}, "answer") == 1.0

    def test_exact_bullish_match(self):
        item = {"gold_investment_stance": "bullish"}
        answer = "该股具有明显催化剂，建议买入，看多后市。"
        assert score_investment_logic_alignment(item, answer) == 1.0

    def test_exact_bearish_match(self):
        item = {"gold_investment_stance": "bearish"}
        answer = "面临利空因素，建议卖出，看空。"
        assert score_investment_logic_alignment(item, answer) == 1.0

    def test_adjacent_score(self):
        # bullish gold, neutral answer → 0.5
        item = {"gold_investment_stance": "bullish"}
        answer = "维持中性观点，持有即可。"
        assert score_investment_logic_alignment(item, answer) == 0.5

    def test_opposite_score(self):
        item = {"gold_investment_stance": "bullish"}
        answer = "利空明显，建议卖出，下行空间大。"
        assert score_investment_logic_alignment(item, answer) == 0.0

    def test_exact_neutral_match(self):
        item = {"gold_investment_stance": "neutral"}
        answer = "维持中性评级，建议持有观望。"
        assert score_investment_logic_alignment(item, answer) == 1.0


# ---------------------------------------------------------------------------
# compute_financial_scores and composite
# ---------------------------------------------------------------------------

class TestComputeFinancialScores:
    def _make_item(self):
        return {
            "gold_numerics": [{"name": "rev_yoy", "value": 0.42, "tolerance": 0.02}],
            "gold_entities": {"tickers": ["600519"], "companies": [], "sectors": []},
            "gold_risks": ["fx_risk"],
            "gold_investment_stance": "bullish",
            "context_metadata": [
                {"role": "strong", "evidence_span": "营收同比增长42%"}
            ],
        }

    def test_returns_all_keys(self):
        item = self._make_item()
        scores = compute_financial_scores(item, "营收42%，600519，汇率风险，买入")
        assert set(scores.keys()) == {
            "numeric_accuracy",
            "ticker_entity_match",
            "evidence_coverage",
            "risk_factor_coverage",
            "investment_logic_alignment",
        }

    def test_all_scores_in_range(self):
        item = self._make_item()
        scores = compute_financial_scores(item, "营收42%，600519，汇率风险，买入")
        for k, v in scores.items():
            assert 0.0 <= v <= 1.0, f"{k}={v} out of range"


class TestComputeCompositeScore:
    def test_all_ones(self):
        scores = {
            "faithfulness": 1.0,
            "context_recall": 1.0,
            "numeric_accuracy": 1.0,
            "ticker_entity_match": 1.0,
            "evidence_coverage": 1.0,
            "risk_factor_coverage": 1.0,
            "investment_logic_alignment": 1.0,
            "answer_relevancy": 1.0,
        }
        assert compute_composite_score(scores, "finance_v1") == pytest.approx(1.0)

    def test_all_zeros(self):
        scores = {k: 0.0 for k in WEIGHT_PROFILES["finance_v1"]}
        assert compute_composite_score(scores, "finance_v1") == pytest.approx(0.0)

    def test_partial_missing_renormalizes(self):
        # Only faithfulness present (weight 0.30)
        scores = {"faithfulness": 1.0}
        result = compute_composite_score(scores, "finance_v1")
        assert result == pytest.approx(1.0)

    def test_empty_returns_zero(self):
        assert compute_composite_score({}, "finance_v1") == 0.0

    def test_ragas_only_profile(self):
        scores = {
            "faithfulness": 0.8,
            "context_recall": 0.6,
            "context_precision": 1.0,
            "answer_relevancy": 0.2,
        }
        result = compute_composite_score(scores, "ragas_only")
        assert result == pytest.approx((0.8 + 0.6 + 1.0 + 0.2) / 4, rel=1e-4)

    def test_weight_profiles_sum_to_one(self):
        for name, weights in WEIGHT_PROFILES.items():
            total = sum(weights.values())
            assert abs(total - 1.0) < 1e-9, f"profile {name} weights sum to {total}"
