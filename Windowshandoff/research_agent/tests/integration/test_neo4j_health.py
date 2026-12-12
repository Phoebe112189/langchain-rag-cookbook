from __future__ import annotations

import pytest

from research_agent.graph.delta import fetch_graph_delta


@pytest.mark.skip(reason="Requires live Neo4j instance")
def test_neo4j_live_connection():
    delta = fetch_graph_delta("600519")
    assert delta.ticker == "600519"
    assert 0.0 <= delta.delta_score <= 1.0
