"""
Unified LLM factory with DeepSeek as primary.
"""
from __future__ import annotations

import logging
import os
from typing import Any, Dict, Optional, List

from langchain_openai import ChatOpenAI

logger = logging.getLogger(__name__)


def _build_chat_openai(
    model: str,
    api_key: str,
    base_url: str,
    temperature: float,
    request_timeout_s: Optional[float],
    model_kwargs: Optional[Dict[str, Any]] = None,
) -> ChatOpenAI:
    kwargs: Dict[str, Any] = {
        "model": model,
        "api_key": api_key,
        "base_url": base_url,
        "temperature": temperature,
    }
    if request_timeout_s is not None:
        kwargs["request_timeout"] = request_timeout_s
    max_tokens = int(os.getenv("LLM_MAX_TOKENS", "0") or 0)
    if max_tokens > 0:
        kwargs["max_tokens"] = max_tokens
    if model_kwargs:
        kwargs["model_kwargs"] = model_kwargs
    return ChatOpenAI(**kwargs)


def build_primary_llm(
    *,
    temperature: float = 0.3,
    request_timeout_s: Optional[float] = None,
    json_mode_for_deepseek: bool = False,
    tools: Optional[List[Any]] = None,
    deepseek_model: Optional[str] = None,
    deepseek_base_url: Optional[str] = None,
    deepseek_api_key: Optional[str] = None,
) -> ChatOpenAI:
    """
    Build DeepSeek LLM (primary).
    """
    deepseek_api_key = deepseek_api_key or os.getenv("DEEPSEEK_API_KEY", "").strip()
    deepseek_base_url = deepseek_base_url or os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1").strip()
    deepseek_model = deepseek_model or os.getenv("DEEPSEEK_MODEL", "deepseek-chat").strip()

    if not deepseek_api_key:
        raise ValueError("DEEPSEEK_API_KEY is required.")

    deepseek_kwargs: Optional[Dict[str, Any]] = None
    if json_mode_for_deepseek and "deepseek" in deepseek_model.lower():
        deepseek_kwargs = {"response_format": {"type": "json_object"}}

    deepseek_llm: Any = _build_chat_openai(
        model=deepseek_model,
        api_key=deepseek_api_key,
        base_url=deepseek_base_url,
        temperature=temperature,
        request_timeout_s=request_timeout_s,
        model_kwargs=deepseek_kwargs,
    )
    if tools and hasattr(deepseek_llm, "bind_tools"):
        deepseek_llm = deepseek_llm.bind_tools(tools)
    return deepseek_llm
