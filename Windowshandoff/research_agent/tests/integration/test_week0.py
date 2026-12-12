from __future__ import annotations

from unittest.mock import patch

from research_agent.week0.health_check import run_health_check
from research_agent.week0.sample_historical import run_historical_sample

_MOCK_EVENTS = [
    {
        "ticker": "600519",
        "event_type": "earnings",
        "theme": "营收增长",
        "summary": "test",
        "confidence": 0.85,
    }
]

_LONG_TEXT = "华为第一季度AI算力芯片业务营收同比增幅达45个百分点，远超市场普遍预期，多家机构随即上调年度预测目标。"


class TestHealthCheck:
    def test_returns_dict(self):
        result = run_health_check()
        assert isinstance(result, dict)

    def test_storage_key_present(self):
        result = run_health_check()
        assert "storage" in result

    def test_deepseek_key_checked(self):
        result = run_health_check()
        assert "deepseek" in result


class TestSampleHistorical:
    def test_empty_documents(self):
        result = run_historical_sample([])
        assert result["sample_size"] == 0
        assert result["signals_extracted"] == 0

    def test_below_success_threshold(self, mock_llm_empty):
        docs = [{"text": _LONG_TEXT, "source_doc_id": f"d{i}", "publish_date": "2024-01-01"} for i in range(5)]
        result = run_historical_sample(docs)
        assert not result["ready_to_scale"]

    def test_result_keys(self, mock_llm_empty):
        result = run_historical_sample([])
        for key in ("sample_size", "signals_extracted", "above_threshold", "success_rate", "ready_to_scale"):
            assert key in result

    def test_with_signals_produces_observations(self):
        with patch("research_agent.extraction.events.llm_extract_events", return_value=_MOCK_EVENTS):
            docs = [{"text": _LONG_TEXT, "source_doc_id": f"d{i}", "publish_date": "2024-01-01"} for i in range(3)]
            result = run_historical_sample(docs, sample_size=3)
        assert result["signals_extracted"] > 0
        assert result["observations_created"] > 0
