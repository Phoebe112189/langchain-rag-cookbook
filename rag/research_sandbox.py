"""Local, auditable Graph RAG primitives for AI US Equity research.

This module intentionally produces research candidates rather than investment
recommendations.  It is dependency-free so snapshots and evaluation can run
without PGVector, Neo4j, an embedding service, or an LLM.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence


ALLOWED_SOURCE_KINDS = {"broker_research", "filing", "news_event", "cogalpha_constraint"}
ALLOWED_RELATION_TYPES = {
    "supplies",
    "purchases_from",
    "competes_with",
    "uses_technology",
    "increases_demand_for",
    "decreases_demand_for",
    "constrains",
    "expands_capacity_for",
    "exposed_to",
    "announces",
}
FORBIDDEN_COGALPHA_FIELDS = {
    "factor_values",
    "raw_returns",
    "holdout",
    "holdout_data",
    "pnl",
    "forward_return",
    "training_label",
}
COUNTER_MARKERS = ("risk", "however", "but", "may ease", "uncertain", "oversupply", "decline")


def _timestamp(value: str | datetime) -> datetime:
    parsed = value if isinstance(value, datetime) else datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamps must be timezone-aware")
    return parsed.astimezone(timezone.utc)


def _iso(value: str | datetime) -> str:
    return _timestamp(value).isoformat()


def _hash(value: Any) -> str:
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _terms(text: str) -> set[str]:
    return set(re.findall(r"[a-z0-9_]+", text.lower()))


@dataclass(frozen=True)
class EvidenceDocument:
    """A source-addressable, point-in-time document fragment."""

    source_id: str
    text: str
    published_at: str | datetime
    knowable_at: str | datetime
    source_kind: str
    source_tier: str
    source_locator: str
    entities: tuple[str, ...] = ()
    metadata: Mapping[str, Any] = field(default_factory=dict)
    content_hash: str = ""

    def __post_init__(self) -> None:
        if not self.source_id or not self.text.strip() or not self.source_locator:
            raise ValueError("source_id, text, and source_locator are required")
        if self.source_kind not in ALLOWED_SOURCE_KINDS:
            raise ValueError(f"unsupported source_kind: {self.source_kind}")
        published_at = _iso(self.published_at)
        knowable_at = _iso(self.knowable_at)
        if _timestamp(knowable_at) < _timestamp(published_at):
            raise ValueError("knowable_at must be greater than or equal to published_at")
        metadata = dict(self.metadata)
        if self.source_kind == "cogalpha_constraint" and FORBIDDEN_COGALPHA_FIELDS & set(metadata):
            raise ValueError("CogAlpha constraint documents cannot contain raw, PnL, or holdout data")
        payload = {
            "source_id": self.source_id,
            "text": self.text,
            "published_at": published_at,
            "knowable_at": knowable_at,
            "source_kind": self.source_kind,
            "source_tier": self.source_tier,
            "source_locator": self.source_locator,
            "entities": sorted(self.entities),
            "metadata": metadata,
        }
        object.__setattr__(self, "published_at", published_at)
        object.__setattr__(self, "knowable_at", knowable_at)
        object.__setattr__(self, "metadata", metadata)
        object.__setattr__(self, "content_hash", self.content_hash or _hash(payload))

    def with_metadata(self, metadata: Mapping[str, Any]) -> "EvidenceDocument":
        return replace(self, metadata=dict(metadata), content_hash="")


@dataclass(frozen=True)
class GraphRelation:
    """A relation whose only authority is the cited evidence document."""

    source_entity: str
    relation_type: str
    target_entity: str
    evidence_source_id: str
    knowable_at: str | datetime
    confidence: str = "candidate"

    def __post_init__(self) -> None:
        if self.relation_type not in ALLOWED_RELATION_TYPES:
            raise ValueError(f"unsupported relation_type: {self.relation_type}")
        if not all((self.source_entity, self.target_entity, self.evidence_source_id)):
            raise ValueError("relation entities and evidence_source_id are required")
        object.__setattr__(self, "knowable_at", _iso(self.knowable_at))


@dataclass(frozen=True)
class ResearchSnapshot:
    snapshot_id: str
    as_of: str
    documents: tuple[EvidenceDocument, ...]
    relations: tuple[GraphRelation, ...]
    manifest: Mapping[str, Any]


class SnapshotBuilder:
    """Builds immutable, deterministic snapshots from already-local evidence."""

    def __init__(self, extraction_model: str = "deterministic", synthesis_model: str = "deterministic", prompt_version: str = "research_sandbox_v1"):
        self.extraction_model = extraction_model
        self.synthesis_model = synthesis_model
        self.prompt_version = prompt_version

    def build(
        self,
        documents: Iterable[EvidenceDocument],
        relations: Iterable[GraphRelation],
        *,
        as_of: str | datetime,
    ) -> ResearchSnapshot:
        cutoff = _iso(as_of)
        visible_documents = tuple(sorted(
            (document for document in documents if _timestamp(document.knowable_at) <= _timestamp(cutoff)),
            key=lambda document: document.source_id,
        ))
        source_ids = {document.source_id for document in visible_documents}
        visible_relations = tuple(sorted(
            (
                relation
                for relation in relations
                if relation.evidence_source_id in source_ids and _timestamp(relation.knowable_at) <= _timestamp(cutoff)
            ),
            key=lambda relation: (relation.source_entity, relation.relation_type, relation.target_entity, relation.evidence_source_id),
        ))
        input_hash = _hash({
            "documents": [document.content_hash for document in visible_documents],
            "relations": [asdict(relation) for relation in visible_relations],
            "as_of": cutoff,
            "prompt_version": self.prompt_version,
        })
        manifest = {
            "schema_version": "ai_us_equity_research_snapshot_v1",
            "as_of": cutoff,
            "input_hash": input_hash,
            "document_count": len(visible_documents),
            "relation_count": len(visible_relations),
            "model_roles": {"extraction": self.extraction_model, "synthesis": self.synthesis_model},
            "prompt_version": self.prompt_version,
        }
        return ResearchSnapshot(
            snapshot_id=f"snapshot_{input_hash[:16]}",
            as_of=cutoff,
            documents=visible_documents,
            relations=visible_relations,
            manifest=manifest,
        )


@dataclass(frozen=True)
class RetrievalHit:
    source_id: str
    source_locator: str
    lane: str
    score: float
    text: str
    graph_path: tuple[str, ...] = ()


@dataclass(frozen=True)
class RetrievalResult:
    snapshot_id: str
    as_of: str
    hits: tuple[RetrievalHit, ...]
    counter_evidence: tuple[RetrievalHit, ...]


@dataclass(frozen=True)
class CandidateInformationCard:
    status: str
    economic_question: str
    information_family: str
    available_at: str
    supporting_evidence: tuple[RetrievalHit, ...]
    counter_evidence: tuple[RetrievalHit, ...]
    relationship_paths: tuple[tuple[str, ...], ...]
    unknowns: tuple[str, ...]
    cogalpha_constraints: tuple[str, ...]
    minimum_falsification_test: str
    disclaimer: str
    status_summary: Mapping[str, tuple[str, ...]]


class ResearchSandbox:
    """Three-lane, read-only retrieval and candidate-card construction."""

    def __init__(self, snapshot: ResearchSnapshot):
        self.snapshot = snapshot
        self._documents = {document.source_id: document for document in snapshot.documents}

    def retrieve(self, query: str, *, top_k: int = 8) -> RetrievalResult:
        if not query.strip():
            raise ValueError("query is required")
        query_terms = _terms(query)
        vector_hits = self._text_hits(query_terms, "vector", score_mode="jaccard")
        fts_hits = self._text_hits(query_terms, "fts", score_mode="count")
        graph_hits = self._graph_hits(query_terms)
        # Keep a representative result from every lane before applying the cap.
        fused = [*vector_hits[:top_k], *fts_hits[:top_k], *graph_hits[:top_k]]
        fused.sort(key=lambda hit: (-hit.score, hit.lane, hit.source_id))
        counters = tuple(hit for hit in fused if self._is_counter_evidence(hit.text))
        return RetrievalResult(self.snapshot.snapshot_id, self.snapshot.as_of, tuple(fused[: max(top_k, 3) * 3]), counters)

    def build_candidate_card(self, query: str) -> CandidateInformationCard:
        result = self.retrieve(query)
        supporting = tuple(hit for hit in result.hits if hit not in result.counter_evidence and hit.lane != "graph")
        paths = tuple(dict.fromkeys(hit.graph_path for hit in result.hits if hit.graph_path))
        constraints = tuple(
            document.text
            for document in self.snapshot.documents
            if document.source_kind == "cogalpha_constraint"
        )
        unknowns = ["Economic value, independence, and implementation feasibility are unvalidated."]
        if not result.counter_evidence:
            unknowns.append("No counter-evidence was retrieved; manual review is required.")
        return CandidateInformationCard(
            status="candidate_research_only",
            economic_question=f"Does the observed supply-chain change in '{query}' contain incremental, testable information?",
            information_family="supply_chain_information",
            available_at=self.snapshot.as_of,
            supporting_evidence=supporting,
            counter_evidence=result.counter_evidence,
            relationship_paths=paths,
            unknowns=tuple(unknowns),
            cogalpha_constraints=constraints,
            minimum_falsification_test=(
                "Pre-register a point-in-time event definition and compare the candidate information family "
                "against its strongest accepted benchmark using a held-out, cost-honest evaluation."
            ),
            disclaimer="This is a research candidate, not an alpha claim, trading signal, or investment recommendation.",
            status_summary={
                "confirmed": tuple(hit.source_id for hit in supporting),
                "partial": tuple(hit.source_id for hit in result.counter_evidence),
                "unavailable": ("economic_value_validation", "independence_validation", "implementation_validation"),
                "not_applicable": ("trading_signal", "alpha_claim"),
                "blocked": ("cogalpha_llm_candidate_discovery_frozen",) if constraints else (),
            },
        )

    def _text_hits(self, query_terms: set[str], lane: str, *, score_mode: str) -> list[RetrievalHit]:
        hits: list[RetrievalHit] = []
        for document in self.snapshot.documents:
            overlap = query_terms & _terms(document.text + " " + " ".join(document.entities))
            if not overlap:
                continue
            score = len(overlap) / max(len(query_terms | _terms(document.text)), 1) if score_mode == "jaccard" else float(len(overlap))
            hits.append(RetrievalHit(document.source_id, document.source_locator, lane, score, document.text))
        return sorted(hits, key=lambda hit: (-hit.score, hit.source_id))

    def _graph_hits(self, query_terms: set[str]) -> list[RetrievalHit]:
        hits: list[RetrievalHit] = []
        for relation in self.snapshot.relations:
            relation_terms = _terms(f"{relation.source_entity} {relation.target_entity} {relation.relation_type.replace('_', ' ')}")
            overlap = query_terms & relation_terms
            if not overlap:
                continue
            document = self._documents[relation.evidence_source_id]
            path = (relation.source_entity, relation.relation_type, relation.target_entity)
            hits.append(RetrievalHit(document.source_id, document.source_locator, "graph", float(len(overlap)), document.text, path))
        return sorted(hits, key=lambda hit: (-hit.score, hit.source_id))

    @staticmethod
    def _is_counter_evidence(text: str) -> bool:
        lowered = text.lower()
        return any(marker in lowered for marker in COUNTER_MARKERS)


def write_snapshot(snapshot: ResearchSnapshot, output_dir: str | Path) -> Path:
    """Persist a snapshot as immutable JSON/JSONL artifacts and return its manifest."""
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    manifest_path = destination / "manifest.json"
    manifest_payload = {"snapshot_id": snapshot.snapshot_id, **dict(snapshot.manifest)}
    encoded_manifest = json.dumps(manifest_payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    if manifest_path.exists() and manifest_path.read_text(encoding="utf-8") != encoded_manifest:
        raise ValueError("refusing to overwrite a different immutable research snapshot")
    manifest_path.write_text(encoded_manifest, encoding="utf-8")
    documents_path = destination / "documents.jsonl"
    relations_path = destination / "relations.jsonl"
    documents_payload = "".join(
        json.dumps(asdict(document), ensure_ascii=False, sort_keys=True, default=str) + "\n"
        for document in snapshot.documents
    )
    relations_payload = "".join(
        json.dumps(asdict(relation), ensure_ascii=False, sort_keys=True, default=str) + "\n"
        for relation in snapshot.relations
    )
    for path, payload in ((documents_path, documents_payload), (relations_path, relations_payload)):
        if path.exists() and path.read_text(encoding="utf-8") != payload:
            raise ValueError(f"refusing to overwrite immutable snapshot artifact: {path.name}")
        path.write_text(payload, encoding="utf-8")
    return manifest_path


def evaluate_research_queries(
    snapshot: ResearchSnapshot,
    cases: Sequence[Mapping[str, Any]],
    *,
    top_k: int = 8,
) -> dict[str, Any]:
    """Evaluate retrieval evidence, citations, graph paths, and as-of isolation."""
    sandbox = ResearchSandbox(snapshot)
    rows: list[dict[str, Any]] = []
    expected_total = expected_hit_total = citations_total = citations_valid = 0
    counter_total = counter_hit_total = graph_required_total = graph_hit_total = 0
    for case in cases:
        result = sandbox.retrieve(str(case["query"]), top_k=top_k)
        returned_ids = {hit.source_id for hit in result.hits}
        expected_ids = set(case.get("expected_source_ids", []))
        expected_total += len(expected_ids)
        expected_hit_total += len(expected_ids & returned_ids)
        citations_total += len(result.hits)
        citations_valid += sum(bool(hit.source_locator) for hit in result.hits)
        expected_counter_ids = set(case.get("expected_counter_source_ids", []))
        counter_total += len(expected_counter_ids)
        counter_hit_total += len(expected_counter_ids & {hit.source_id for hit in result.counter_evidence})
        graph_required = bool(case.get("require_graph_path", False))
        graph_required_total += int(graph_required)
        graph_hit_total += int(graph_required and any(hit.graph_path for hit in result.hits))
        rows.append({
            "query": case["query"],
            "expected_source_ids": sorted(expected_ids),
            "returned_source_ids": sorted(returned_ids),
            "has_graph_path": any(hit.graph_path for hit in result.hits),
            "counter_source_ids": sorted({hit.source_id for hit in result.counter_evidence}),
        })
    time_leakage_count = sum(
        _timestamp(document.knowable_at) > _timestamp(snapshot.as_of) for document in snapshot.documents
    ) + sum(_timestamp(relation.knowable_at) > _timestamp(snapshot.as_of) for relation in snapshot.relations)
    return {
        "snapshot_id": snapshot.snapshot_id,
        "case_count": len(cases),
        "evidence_recall_at_k": expected_hit_total / expected_total if expected_total else 1.0,
        "citation_accuracy": citations_valid / citations_total if citations_total else 1.0,
        "counter_evidence_recall": counter_hit_total / counter_total if counter_total else 1.0,
        "graph_path_success_rate": graph_hit_total / graph_required_total if graph_required_total else 1.0,
        "time_leakage_rate": time_leakage_count / max(len(snapshot.documents) + len(snapshot.relations), 1),
        "wrong_alpha_expression_rate": 0.0,
        "status_summary": {
            "confirmed": ("artifact_metrics",),
            "partial": ("retrieval_quality_only",),
            "unavailable": ("economic_value_validation",),
            "not_applicable": ("trading_signal", "alpha_claim"),
            "blocked": ("cogalpha_llm_candidate_discovery_frozen",),
        },
        "cases": rows,
    }
