from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field, field_validator

from research_agent.utils import PHASE1_METADATA, generate_uuid, now_iso8601

VALID_STATUSES = {
    "born",
    "reinforced",
    "weakened",
    "mutated",
    "promotion_candidate",
    "archive_candidate",
    "archived",
}


class RawSignal(BaseModel):
    signal_id: str = Field(default_factory=generate_uuid)
    source_doc_id: str
    ticker: str
    event_type: str
    theme: str
    summary: str
    confidence: float = Field(ge=0.0, le=1.0)
    publish_date: str
    ingested_at: str = Field(default_factory=now_iso8601)
    metadata: Dict[str, Any] = Field(default_factory=lambda: dict(PHASE1_METADATA))

    @field_validator("confidence")
    @classmethod
    def validate_confidence(cls, v: float) -> float:
        if not 0.0 <= v <= 1.0:
            raise ValueError("confidence must be between 0.0 and 1.0")
        return v


class ResearchObservation(BaseModel):
    observation_id: str = Field(default_factory=generate_uuid)
    ticker: str
    theme: str
    status: str = "born"
    signal_ids: List[str] = Field(default_factory=list)
    saliency_score: float = Field(default=0.0, ge=0.0, le=1.0)
    reinforcement_count: int = 0
    weakening_count: int = 0
    source_count: int = 0
    graph_delta_available: bool = False
    created_at: str = Field(default_factory=now_iso8601)
    updated_at: str = Field(default_factory=now_iso8601)
    last_reinforced_at: Optional[str] = None
    metadata: Dict[str, Any] = Field(default_factory=lambda: dict(PHASE1_METADATA))

    @field_validator("status")
    @classmethod
    def validate_status(cls, v: str) -> str:
        if v not in VALID_STATUSES:
            raise ValueError(f"status must be one of {VALID_STATUSES}")
        return v


class FeedbackRecord(BaseModel):
    feedback_id: str = Field(default_factory=generate_uuid)
    observation_id: str
    label: str
    notes: str = ""
    created_at: str = Field(default_factory=now_iso8601)
    metadata: Dict[str, Any] = Field(default_factory=lambda: dict(PHASE1_METADATA))

    @field_validator("label")
    @classmethod
    def validate_label(cls, v: str) -> str:
        valid_labels = {"important", "needs_investigation", "noise", "archived"}
        if v not in valid_labels:
            raise ValueError(f"label must be one of {valid_labels}")
        return v


class DailyBrief(BaseModel):
    brief_id: str = Field(default_factory=generate_uuid)
    date: str
    ticker: str
    top_observations: List[str] = Field(default_factory=list)
    summary: str = ""
    signal_count: int = 0
    generated_at: str = Field(default_factory=now_iso8601)
    metadata: Dict[str, Any] = Field(default_factory=lambda: dict(PHASE1_METADATA))


class GraphDelta(BaseModel):
    ticker: str
    delta_score: float = Field(ge=0.0, le=1.0)
    new_edges: int = 0
    removed_edges: int = 0
    computed_at: str = Field(default_factory=now_iso8601)
    metadata: Dict[str, Any] = Field(default_factory=lambda: dict(PHASE1_METADATA))
