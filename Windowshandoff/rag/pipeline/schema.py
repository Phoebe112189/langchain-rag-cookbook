"""
Canonical contracts for Chunking + Embedding pipeline V2.

This module freezes metadata keys and record shapes so that:
1) ingestion, indexing, retrieval, and evaluation share one contract
2) we can backfill old rows safely
3) feature flags can switch between V1/V2 without key drift
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import hashlib
from typing import Any, Dict, Iterable, Literal, Optional


class ChunkType(str, Enum):
    PARENT = "parent"
    CHILD = "child"
    SUMMARY = "summary"
    LEAF = "leaf"


class EmbeddingMode(str, Enum):
    PASSAGE = "passage"
    QUERY = "query"


class EmbeddingProfile(str, Enum):
    FULL = "full"
    COMPACT = "compact"


PIPELINE_VERSION_V2 = "v2"

REQUIRED_CHUNK_METADATA_FIELDS = (
    "doc_id",
    "chunk_id",
    "chunk_type",
    "section_path",
    "content_hash",
    "pipeline_version",
)

OPTIONAL_CHUNK_METADATA_FIELDS = (
    "parent_doc_id",
    "parent_chunk_id",
    "parent_content_hash",
    "start",
    "end",
    "source",
    "source_path",
    "publish_date_iso",
    "observation_time",
    "knowledge_depth",
    "ticker",
    "chunk_index",
    "embedding_model",
    "embedding_dim",
    "embedding_profile",
    "doc_type",
    "chunk_scope",
    "scope_entities",
    "chunk_lang",
)


def compute_content_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def stable_chunk_id(
    *,
    doc_id: str,
    content_hash: str,
    section_path: str,
    chunk_index: int,
) -> str:
    seed = f"{doc_id}|{content_hash}|{section_path}|{chunk_index}"
    return hashlib.sha256(seed.encode("utf-8")).hexdigest()


def _require_non_empty(value: str, field_name: str) -> None:
    if not value or not value.strip():
        raise ValueError(f"{field_name} must be non-empty")


@dataclass(frozen=True)
class ChunkRecord:
    doc_id: str
    chunk_id: str
    chunk_type: ChunkType
    text_for_embedding: str
    text_for_display: str
    content_hash: str
    section_path: str = "root"
    chunk_index: int = 0
    parent_doc_id: Optional[str] = None
    parent_chunk_id: Optional[str] = None
    parent_content_hash: Optional[str] = None
    start: Optional[int] = None
    end: Optional[int] = None
    source: Optional[str] = None
    source_path: Optional[str] = None
    publish_date_iso: Optional[str] = None
    observation_time: Optional[str] = None
    knowledge_depth: Optional[str] = None
    ticker: Optional[str] = None
    pipeline_version: str = PIPELINE_VERSION_V2
    extra_metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        _require_non_empty(self.doc_id, "doc_id")
        _require_non_empty(self.chunk_id, "chunk_id")
        _require_non_empty(self.text_for_embedding, "text_for_embedding")
        _require_non_empty(self.text_for_display, "text_for_display")
        _require_non_empty(self.content_hash, "content_hash")
        if len(self.content_hash) != 64:
            raise ValueError("content_hash must be SHA256 hex (64 chars)")
        if self.start is not None and self.start < 0:
            raise ValueError("start must be >= 0")
        if self.end is not None and self.end < 0:
            raise ValueError("end must be >= 0")
        if self.start is not None and self.end is not None and self.end < self.start:
            raise ValueError("end must be >= start")

    def to_metadata(self) -> Dict[str, Any]:
        base = {
            "doc_id": self.doc_id,
            "chunk_id": self.chunk_id,
            "chunk_type": self.chunk_type.value,
            "section_path": self.section_path,
            "content_hash": self.content_hash,
            "pipeline_version": self.pipeline_version,
            "chunk_index": self.chunk_index,
            "parent_doc_id": self.parent_doc_id,
            "parent_chunk_id": self.parent_chunk_id,
            "parent_content_hash": self.parent_content_hash,
            "start": self.start,
            "end": self.end,
            "source": self.source,
            "source_path": self.source_path,
            "publish_date_iso": self.publish_date_iso,
            "observation_time": self.observation_time,
            "knowledge_depth": self.knowledge_depth,
            "ticker": self.ticker,
        }
        meta = {k: v for k, v in base.items() if v is not None}
        meta.update(self.extra_metadata)
        return meta


@dataclass(frozen=True)
class EmbeddingRecord:
    content_hash: str
    mode: EmbeddingMode
    model: str
    dim: int
    profile: EmbeddingProfile
    pipeline_version: str = PIPELINE_VERSION_V2

    def __post_init__(self) -> None:
        _require_non_empty(self.content_hash, "content_hash")
        _require_non_empty(self.model, "model")
        if len(self.content_hash) != 64:
            raise ValueError("content_hash must be SHA256 hex (64 chars)")
        if self.dim <= 0:
            raise ValueError("dim must be > 0")

    def to_metadata(self) -> Dict[str, Any]:
        return {
            "content_hash": self.content_hash,
            "embedding_mode": self.mode.value,
            "embedding_model": self.model,
            "embedding_dim": self.dim,
            "embedding_profile": self.profile.value,
            "pipeline_version": self.pipeline_version,
        }


def validate_chunk_metadata_keys(metadata: Dict[str, Any]) -> None:
    missing = [k for k in REQUIRED_CHUNK_METADATA_FIELDS if k not in metadata]
    if missing:
        raise ValueError(f"missing required chunk metadata keys: {missing}")


def normalize_chunk_metadata(
    metadata: Dict[str, Any],
    *,
    default_pipeline_version: str = PIPELINE_VERSION_V2,
) -> Dict[str, Any]:
    normalized = dict(metadata)
    normalized.setdefault("pipeline_version", default_pipeline_version)
    normalized.setdefault("section_path", "root")
    normalized.setdefault("chunk_type", ChunkType.LEAF.value)
    validate_chunk_metadata_keys(normalized)
    return normalized


def allowed_chunk_metadata_keys() -> Iterable[str]:
    return REQUIRED_CHUNK_METADATA_FIELDS + OPTIONAL_CHUNK_METADATA_FIELDS
