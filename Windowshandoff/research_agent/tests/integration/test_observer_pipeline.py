from __future__ import annotations

from unittest.mock import patch

from research_agent.agent.observer import observer_agent_run
from research_agent.storage import list_all_observations
from research_agent.training import TrainingModeConfig

_LONG_TEXT = "华为第一季度AI算力芯片业务营收同比增幅达45个百分点，远超市场普遍预期，多家机构随即上调年度预测目标。"

_MOCK_EVENTS = [
    {
        "ticker": "600519",
        "event_type": "earnings",
        "theme": "营收增长",
        "summary": "贵州茅台一季度营收超预期",
        "confidence": 0.9,
    }
]


def _mock_doc(text: str = _LONG_TEXT) -> dict:
    return {"text": text, "source_doc_id": "doc1", "publish_date": "2024-01-01"}


class TestObserverPipeline:
    def test_empty_documents(self):
        result = observer_agent_run([])
        assert result["signals_extracted"] == 0
        assert result["observations_processed"] == 0

    def test_short_text_no_signals(self, mock_llm_empty):
        docs = [{"text": "短文本", "source_doc_id": "d", "publish_date": "2024-01-01"}]
        result = observer_agent_run(docs)
        assert result["signals_extracted"] == 0

    def test_pipeline_creates_observation(self):
        with patch("research_agent.extraction.events.llm_extract_events", return_value=_MOCK_EVENTS):
            result = observer_agent_run([_mock_doc()])
        assert result["signals_extracted"] == 1
        obs_list = list_all_observations()
        assert len(obs_list) == 1
        assert obs_list[0].ticker == "600519"

    def test_hard_ban_text_skipped(self):
        with patch("research_agent.extraction.events.llm_extract_events", return_value=_MOCK_EVENTS):
            docs = [{"text": "内部消息必涨，" + _LONG_TEXT, "source_doc_id": "d", "publish_date": "2024-01-01"}]
            result = observer_agent_run(docs)
        assert result["language_violations"] >= 1
        assert result["signals_extracted"] == 0

    def test_training_mode_uses_lower_threshold(self):
        with patch("research_agent.extraction.events.llm_extract_events", return_value=_MOCK_EVENTS):
            config = TrainingModeConfig(enabled=True)
            result = observer_agent_run([_mock_doc()], training_config=config)
        assert result["threshold"] < 0.45

    def test_multiple_docs_deduplicated(self):
        with patch("research_agent.extraction.events.llm_extract_events", return_value=_MOCK_EVENTS):
            docs = [_mock_doc(), _mock_doc()]
            observer_agent_run(docs)
        obs_list = list_all_observations()
        assert len(obs_list) == 1
        assert obs_list[0].status == "reinforced"

    def test_result_keys_present(self, mock_llm_empty):
        result = observer_agent_run([_mock_doc()])
        for key in ("signals_extracted", "observations_processed", "promoted", "above_threshold", "language_violations", "threshold"):
            assert key in result
