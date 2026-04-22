"""
Graph Feature Injector (Phase 4A)

Computes and caches graph-structural features (degree centrality, PageRank,
community importance, HyperEdge density) for entities in Neo4j.

These features are used as score MULTIPLIERS during the retrieval fusion step,
NOT appended to embedding vectors (which would break cosine semantics).

Design rationale:
- Appending graph features to vectors would change the vector space
- Dimension mismatch with query vectors (which have no graph features)
- Instead: score multiplier applied after RRF fusion
- Formula: final_score = rrf_score * (1 + alpha * graph_boost)

Feature flag: ENABLE_GRAPH_BOOST (default: false)
"""
from __future__ import annotations

import logging
import os
import time
import json
from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple, Set

from langchain_core.documents import Document

logger = logging.getLogger(__name__)


@dataclass
class GraphFeatures:
    """Graph-structural features for an entity."""
    eid: str
    degree_centrality: float      # normalized [0, 1]
    pagerank: float               # approximate PageRank
    community_importance: float   # TopicCluster member_count / max
    fact_skeleton_density: float  # HyperEdge count / threshold


class GraphFeatureInjector:
    """
    Computes graph features from Neo4j and provides score multipliers.

    Usage in retrieval:
    1. After RRF fusion, for each document, look up entities mentioned
    2. Compute graph_boost = weighted_avg(degree, pagerank, community, hyperedge)
    3. final_score = rrf_score * (1 + alpha * graph_boost)

    The alpha parameter controls how much graph structure influences ranking.
    """

    def __init__(
        self,
        neo4j_driver: Any,
        alpha: float = 0.15,
        cache_ttl_seconds: int = 3600,
        degree_weight: float = 0.3,
        pagerank_weight: float = 0.3,
        community_weight: float = 0.2,
        hyperedge_weight: float = 0.2,
    ):
        self.driver = neo4j_driver
        self.alpha = alpha
        self.cache_ttl = cache_ttl_seconds
        self._cache: Dict[str, GraphFeatures] = {}
        self._cache_time: float = 0
        self.degree_weight = degree_weight
        self.pagerank_weight = pagerank_weight
        self.community_weight = community_weight
        self.hyperedge_weight = hyperedge_weight

    def precompute_all(self):
        """
        Batch compute graph features for all entities.
        Call after ingestion or periodically (respects cache TTL).
        """
        if self._cache and (time.time() - self._cache_time) < self.cache_ttl:
            logger.debug("Graph features cache still valid, skipping recompute")
            return

        logger.info("Computing graph features for all entities...")
        try:
            with self.driver.session() as session:
                degrees = self._compute_degrees(session)
                pageranks = self._compute_pagerank_approx(session)
                community_sizes = self._compute_community_importance(session)
                hyperedge_counts = self._compute_hyperedge_density(session)
        except Exception as e:
            logger.warning(f"Graph feature computation failed: {e}")
            return

        # Normalization denominators
        max_degree = max(degrees.values()) if degrees else 1
        max_community = max(community_sizes.values()) if community_sizes else 1
        hyperedge_threshold = 10.0

        all_eids = set(degrees) | set(pageranks) | set(community_sizes) | set(
            hyperedge_counts
        )

        for eid in all_eids:
            self._cache[eid] = GraphFeatures(
                eid=eid,
                degree_centrality=degrees.get(eid, 0) / max(max_degree, 1),
                pagerank=pageranks.get(eid, 0.0),
                community_importance=(
                    community_sizes.get(eid, 0) / max(max_community, 1)
                ),
                fact_skeleton_density=min(
                    1.0, hyperedge_counts.get(eid, 0) / hyperedge_threshold
                ),
            )

        self._cache_time = time.time()
        logger.info(f"Computed graph features for {len(self._cache)} entities")

    def get_boost(self, eid: str) -> float:
        """
        Return graph-structural boost for an entity.
        Returns 0.0 if entity not found (no boost applied).
        """
        features = self._cache.get(eid)
        if not features:
            return 0.0

        return (
            self.degree_weight * features.degree_centrality
            + self.pagerank_weight * features.pagerank
            + self.community_weight * features.community_importance
            + self.hyperedge_weight * features.fact_skeleton_density
        )

    def apply_to_documents(
        self,
        docs_with_scores: List[Tuple[Document, float]],
    ) -> List[Tuple[Document, float]]:
        """
        Apply graph boost to scored documents.
        Extracts entity EIDs from metadata, computes max boost,
        applies: final_score = score * (1 + alpha * max_boost)
        """
        if not self._cache:
            return docs_with_scores

        boosted = []
        for doc, score in docs_with_scores:
            eids = self._extract_eids(doc)
            max_boost = max((self.get_boost(eid) for eid in eids), default=0.0)
            final_score = score * (1.0 + self.alpha * max_boost)
            doc.metadata["graph_boost"] = round(max_boost, 4)
            if eids:
                doc.metadata["graph_boost_eids"] = sorted(eids)[:10]
            doc.metadata["graph_boost_eid_count"] = len(eids)
            boosted.append((doc, final_score))

        boosted.sort(key=lambda x: x[1], reverse=True)
        return boosted

    def _extract_eids(self, doc: Document) -> Set[str]:
        """Extract candidate entity identifiers from heterogeneous metadata."""
        eids: Set[str] = set()

        # Direct scalar keys
        for key in ("graph_eid", "fts5_eid", "eid"):
            raw = doc.metadata.get(key)
            if isinstance(raw, str) and raw.strip():
                eids.add(raw.strip())

        # entity_eids may be list, CSV string, or JSON string list
        entity_eids = doc.metadata.get("entity_eids")
        if isinstance(entity_eids, list):
            for item in entity_eids:
                if isinstance(item, str) and item.strip():
                    eids.add(item.strip())
        elif isinstance(entity_eids, str) and entity_eids.strip():
            parsed = self._parse_json_list(entity_eids)
            if parsed:
                for item in parsed:
                    if isinstance(item, str) and item.strip():
                        eids.add(item.strip())
            else:
                for item in entity_eids.split(","):
                    item = item.strip()
                    if item:
                        eids.add(item)

        # entities may be list[dict] or JSON string
        entities_raw = doc.metadata.get("entities", [])
        if isinstance(entities_raw, str):
            parsed_entities = self._parse_json_list(entities_raw)
            entities_raw = parsed_entities if parsed_entities is not None else []

        if isinstance(entities_raw, list):
            for e in entities_raw[:20]:  # cap for latency
                if isinstance(e, dict):
                    candidate = e.get("eid") or e.get("entity_id")
                    if isinstance(candidate, str) and candidate.strip():
                        eids.add(candidate.strip())

        # top_entities may be list or JSON
        top_entities = doc.metadata.get("top_entities")
        if isinstance(top_entities, str):
            parsed = self._parse_json_list(top_entities)
            top_entities = parsed if parsed is not None else []
        if isinstance(top_entities, list):
            for item in top_entities:
                if isinstance(item, str) and item.strip():
                    eids.add(item.strip())

        return eids

    @staticmethod
    def _parse_json_list(raw: str) -> Optional[List[Any]]:
        try:
            parsed = json.loads(raw)
            if isinstance(parsed, list):
                return parsed
            return None
        except Exception:
            return None

    # --- Cypher queries ---

    def _compute_degrees(self, session) -> Dict[str, int]:
        result = session.run(
            "MATCH (e:Entity) "
            "OPTIONAL MATCH (e)-[r]-() "
            "RETURN e.eid AS eid, COUNT(r) AS degree"
        )
        return {r["eid"]: r["degree"] for r in result if r["eid"]}

    def _compute_pagerank_approx(self, session) -> Dict[str, float]:
        """Approximate PageRank using in-degree (no GDS dependency)."""
        result = session.run(
            "MATCH (e:Entity) "
            "OPTIONAL MATCH (e)<-[r]-() "
            "RETURN e.eid AS eid, COUNT(r) AS in_degree"
        )
        data = [(r["eid"], r["in_degree"]) for r in result if r["eid"]]
        total = sum(d for _, d in data) or 1
        return {eid: in_deg / total for eid, in_deg in data}

    def _compute_community_importance(self, session) -> Dict[str, int]:
        result = session.run(
            "MATCH (tc:TopicCluster)-[:REPRESENTS]->(e:Entity) "
            "RETURN e.eid AS eid, MAX(tc.member_count) AS max_community_size"
        )
        return {
            r["eid"]: r["max_community_size"] or 0
            for r in result
            if r["eid"]
        }

    def _compute_hyperedge_density(self, session) -> Dict[str, int]:
        result = session.run(
            "MATCH (e:Entity)<-[:SUBJECT_OF]-(h:HyperEdge) "
            "RETURN e.eid AS eid, COUNT(h) AS hyperedge_count"
        )
        return {r["eid"]: r["hyperedge_count"] for r in result if r["eid"]}
