from __future__ import annotations

from unittest.mock import patch

from research_agent.agent.observer import observer_agent_run
from research_agent.feedback.apply import apply_feedback
from research_agent.storage import list_all_observations

_LONG_TEXT = "华为第一季度AI算力芯片业务营收同比增幅达45个百分点，远超市场普遍预期，多家机构随即上调年度预测目标。"

_MOCK_EVENTS = [
    {
        "ticker": "600519",
        "event_type": "earnings",
        "theme": "营收增长",
        "summary": "test",
        "confidence": 0.85,
    }
]


class TestFeedbackFlow:
    def _run_pipeline(self):
        docs = [{"text": _LONG_TEXT, "source_doc_id": "d", "publish_date": "2024-01-01"}]
        with patch("research_agent.extraction.events.llm_extract_events", return_value=_MOCK_EVENTS):
            observer_agent_run(docs)

    def test_end_to_end_promote(self):
        self._run_pipeline()
        obs_list = list_all_observations()
        assert len(obs_list) == 1
        obs_id = obs_list[0].observation_id
        updated = apply_feedback(obs_id, "important")
        assert updated.status == "promotion_candidate"

    def test_end_to_end_noise(self):
        self._run_pipeline()
        obs_list = list_all_observations()
        obs_id = obs_list[0].observation_id
        updated = apply_feedback(obs_id, "noise")
        assert updated.status == "weakened"

    def test_multiple_feedbacks_accumulate(self):
        from research_agent.storage import list_feedbacks_for_observation
        self._run_pipeline()
        obs_list = list_all_observations()
        obs_id = obs_list[0].observation_id
        apply_feedback(obs_id, "important", notes="first")
        apply_feedback(obs_id, "important", notes="second")
        feedbacks = list_feedbacks_for_observation(obs_id)
        assert len(feedbacks) == 2
