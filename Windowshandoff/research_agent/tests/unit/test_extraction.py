from __future__ import annotations

from unittest.mock import patch

from research_agent.extraction.events import _parse_llm_response, extract_events


_LONG_TEXT = "华为第一季度AI算力芯片业务营收同比增幅达45个百分点，远超市场普遍预期，多家机构随即上调年度预测目标。"


class TestExtractEvents:
    def test_short_text_returns_empty(self):
        signals = extract_events("短文本", "doc1", "2024-01-01")
        assert signals == []

    def test_empty_text_returns_empty(self):
        signals = extract_events("", "doc1", "2024-01-01")
        assert signals == []

    def test_mock_llm_returns_signals(self, mock_llm_earnings):
        signals = extract_events(_LONG_TEXT, "doc1", "2024-01-01")
        assert len(signals) == 1
        assert signals[0].ticker == "600519"
        assert signals[0].event_type == "earnings"

    def test_mock_llm_empty_returns_no_signals(self, mock_llm_empty):
        signals = extract_events(_LONG_TEXT, "doc1", "2024-01-01")
        assert signals == []

    def test_signal_has_required_fields(self, mock_llm_earnings):
        signals = extract_events(_LONG_TEXT, "doc1", "2024-01-01")
        sig = signals[0]
        assert sig.source_doc_id == "doc1"
        assert sig.publish_date == "2024-01-01"
        assert 0.0 <= sig.confidence <= 1.0

    def test_bad_llm_output_skipped(self):
        with patch(
            "research_agent.extraction.events.llm_extract_events",
            return_value=[{"bad": "data"}],
        ):
            signals = extract_events(_LONG_TEXT, "doc1", "2024-01-01")
            assert isinstance(signals, list)


class TestParseLlmResponse:
    def test_valid_json_array(self):
        content = '[{"ticker":"600519","event_type":"earnings","theme":"营收","summary":"test","confidence":0.9}]'
        result = _parse_llm_response(content)
        assert len(result) == 1
        assert result[0]["ticker"] == "600519"

    def test_json_in_markdown_block(self):
        content = "```json\n[{\"ticker\": \"X\"}]\n```"
        result = _parse_llm_response(content)
        assert len(result) == 1

    def test_empty_response(self):
        result = _parse_llm_response("")
        assert result == []

    def test_non_json_returns_empty(self):
        result = _parse_llm_response("这不是JSON")
        assert result == []

    def test_array_embedded_in_text(self):
        content = 'Here are results: [{"ticker": "Y"}] done.'
        result = _parse_llm_response(content)
        assert len(result) == 1
