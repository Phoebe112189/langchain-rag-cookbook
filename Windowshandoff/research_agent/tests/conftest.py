from __future__ import annotations

import pytest
from unittest.mock import patch

import research_agent.storage as _storage
from research_agent.graph.delta import _run_neo4j_query


@pytest.fixture(autouse=True)
def clear_storage():
    _storage.clear_all()
    yield
    _storage.clear_all()


@pytest.fixture
def mock_neo4j_down():
    with patch("research_agent.graph.delta._run_neo4j_query", return_value=None):
        yield


@pytest.fixture
def mock_neo4j_empty():
    with patch("research_agent.graph.delta._run_neo4j_query", return_value={"edge_count": 0}):
        yield


@pytest.fixture
def mock_llm_earnings():
    events = [
        {
            "ticker": "600519",
            "event_type": "earnings",
            "theme": "营收增长",
            "summary": "贵州茅台一季度营收超预期",
            "confidence": 0.9,
        }
    ]
    with patch("research_agent.extraction.events.llm_extract_events", return_value=events):
        yield events


@pytest.fixture
def mock_llm_empty():
    with patch("research_agent.extraction.events.llm_extract_events", return_value=[]):
        yield
