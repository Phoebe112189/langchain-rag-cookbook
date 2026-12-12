from __future__ import annotations

from research_agent.checks.language import check_forbidden_language, HARD_BAN, SOFT_BAN


class TestHardBan:
    def test_hard_ban_phrase_fails(self):
        result = check_forbidden_language("该股必涨，请立即买入")
        assert not result.passed
        assert result.is_hard

    def test_hard_ban_all_phrases(self):
        for phrase in HARD_BAN:
            result = check_forbidden_language(f"文本包含{phrase}内容")
            assert not result.passed, f"Expected hard ban for: {phrase}"

    def test_violation_list_populated(self):
        result = check_forbidden_language("内部消息显示必涨")
        assert len(result.violations) > 0


class TestSoftBan:
    def test_bare_soft_ban_fails(self):
        result = check_forbidden_language("分析师看涨，目标价上调至100")
        assert not result.passed
        assert not result.is_hard

    def test_negation_prefix_passes(self):
        result = check_forbidden_language("报告认为不应卖出，建议等待更多信号确认后再做决策")
        assert result.passed, f"Violations: {result.violations}"

    def test_bumai_with_negation_passes(self):
        result = check_forbidden_language("不建议买入，等待时机")
        assert result.passed, f"Violations: {result.violations}"

    def test_soft_ban_violation_not_hard(self):
        result = check_forbidden_language("市场看涨，投资者乐观")
        assert not result.is_hard

    def test_clean_text_passes(self):
        result = check_forbidden_language("公司一季度营收同比增长20%，毛利率稳定在45%左右。")
        assert result.passed


class TestEdgeCases:
    def test_empty_string(self):
        result = check_forbidden_language("")
        assert result.passed

    def test_no_financial_language(self):
        result = check_forbidden_language("今天天气很好，阳光明媚。")
        assert result.passed

    def test_hard_ban_takes_priority(self):
        result = check_forbidden_language("强烈推荐买入，看涨信号")
        assert result.is_hard
