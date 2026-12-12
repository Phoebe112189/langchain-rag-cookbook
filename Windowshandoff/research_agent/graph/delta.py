from __future__ import annotations

from typing import Any, Dict, Optional

from research_agent.schemas.models import GraphDelta
from research_agent.utils import now_iso8601


def _run_neo4j_query(query: str, params: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Execute a Neo4j query. Replaceable in tests via monkeypatching."""
    try:
        from neo4j import GraphDatabase  # type: ignore

        import os

        uri = os.environ.get("NEO4J_URI", "bolt://localhost:7687")
        user = os.environ.get("NEO4J_USER", "neo4j")
        password = os.environ.get("NEO4J_PASSWORD", "")
        driver = GraphDatabase.driver(uri, auth=(user, password))
        with driver.session() as session:
            result = session.run(query, params)
            return result.single()
    except Exception:
        return None


def fetch_graph_delta(ticker: str) -> GraphDelta:
    """Fetch graph topology delta for a ticker from Neo4j."""
    query = """
    MATCH (n:Company {ticker: $ticker})-[r]-()
    WITH count(r) AS edge_count
    RETURN edge_count
    """
    result = _run_neo4j_query(query, {"ticker": ticker})
    if result is None:
        return GraphDelta(
            ticker=ticker,
            delta_score=0.0,
            new_edges=0,
            removed_edges=0,
            computed_at=now_iso8601(),
        )
    edge_count = result.get("edge_count", 0) or 0
    delta_score = min(1.0, edge_count / 100.0)
    return GraphDelta(
        ticker=ticker,
        delta_score=delta_score,
        new_edges=int(edge_count),
        removed_edges=0,
        computed_at=now_iso8601(),
    )
