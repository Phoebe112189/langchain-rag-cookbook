from __future__ import annotations

from research_agent.graph.delta import fetch_graph_delta


class TestFetchGraphDelta:
    def test_neo4j_down_returns_zero_delta(self, mock_neo4j_down):
        delta = fetch_graph_delta("600519")
        assert delta.ticker == "600519"
        assert delta.delta_score == 0.0
        assert delta.new_edges == 0

    def test_neo4j_empty_returns_zero_delta(self, mock_neo4j_empty):
        delta = fetch_graph_delta("600519")
        assert delta.delta_score == 0.0

    def test_returns_graph_delta_schema(self, mock_neo4j_down):
        from research_agent.schemas.models import GraphDelta
        delta = fetch_graph_delta("600519")
        assert isinstance(delta, GraphDelta)

    def test_ticker_preserved(self, mock_neo4j_down):
        delta = fetch_graph_delta("000858")
        assert delta.ticker == "000858"
