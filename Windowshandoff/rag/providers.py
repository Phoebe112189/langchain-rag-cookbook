#!/usr/bin/env python3
"""
Provider registry for Embedding / Rerank / LLM.
Unified env-based selection.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Optional


def _env(name: str, default: str = "") -> str:
    raw = os.getenv(name)
    return str(raw).strip() if raw is not None else default


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return str(raw).strip().lower() in {"1", "true", "yes", "on"}


@dataclass(frozen=True)
class ProviderConfig:
    embedding_provider: str
    rerank_provider: str
    llm_provider: str

    @classmethod
    def from_env(cls) -> "ProviderConfig":
        return cls(
            embedding_provider=_env("EMBEDDING_PROVIDER", "nvidia").lower(),
            rerank_provider=_env("RERANK_PROVIDER", "flashrank").lower(),
            llm_provider=_env("LLM_PROVIDER", "deepseek").lower(),
        )


def get_embedding_provider_name() -> str:
    return _env("EMBEDDING_PROVIDER", "nvidia").lower()


def get_rerank_provider_name() -> str:
    return _env("RERANK_PROVIDER", "flashrank").lower()


def get_llm_provider_name() -> str:
    return _env("LLM_PROVIDER", "deepseek").lower()


def is_provider_disabled(name: str) -> bool:
    return name in {"none", "off", "disable", "disabled"}


__all__ = [
    "ProviderConfig",
    "get_embedding_provider_name",
    "get_rerank_provider_name",
    "get_llm_provider_name",
    "is_provider_disabled",
]
