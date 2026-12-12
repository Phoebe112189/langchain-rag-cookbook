from __future__ import annotations

import json
import os
import re
import time
from typing import Any, Dict, List

from research_agent.schemas.models import RawSignal
from research_agent.utils import now_iso8601

_MIN_TEXT_LEN = 50
_LLM_TIMEOUT = 30
_LLM_RETRIES = 3


def extract_events(
    text: str,
    source_doc_id: str,
    publish_date: str,
) -> List[RawSignal]:
    if len(text.strip()) < _MIN_TEXT_LEN:
        return []

    raw = llm_extract_events(text, source_doc_id, publish_date)
    signals = []
    for item in raw:
        try:
            sig = RawSignal(
                source_doc_id=source_doc_id,
                ticker=item.get("ticker", "UNKNOWN"),
                event_type=item.get("event_type", "unknown"),
                theme=item.get("theme", ""),
                summary=item.get("summary", ""),
                confidence=float(item.get("confidence", 0.5)),
                publish_date=publish_date,
                ingested_at=now_iso8601(),
            )
            signals.append(sig)
        except Exception:
            continue
    return signals


def llm_extract_events(
    text: str,
    source_doc_id: str,
    publish_date: str,
) -> List[Dict[str, Any]]:
    """Call DeepSeek to extract structured events. Returns list of dicts."""
    api_key = os.environ.get("DEEPSEEK_API_KEY", "")
    base_url = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")
    model = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")

    if not api_key:
        return []

    prompt = _build_prompt(text)

    for attempt in range(_LLM_RETRIES):
        try:
            from openai import OpenAI

            client = OpenAI(api_key=api_key, base_url=base_url)
            response = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                timeout=_LLM_TIMEOUT,
                temperature=0.0,
            )
            content = response.choices[0].message.content or ""
            return _parse_llm_response(content)
        except Exception:
            if attempt < _LLM_RETRIES - 1:
                time.sleep(2 ** attempt)
            continue
    return []


def _build_prompt(text: str) -> str:
    return f"""从以下A股财经文本中提取关键事件，以JSON数组格式返回。

每个事件包含字段：
- ticker: 股票代码（如 "600519"，不含市场后缀，不确定则填 "UNKNOWN"）
- event_type: 事件类型（earnings/guidance/analyst/macro/industry/other）
- theme: 主题关键词（简短，如 "营收增长"/"毛利率下滑"/"分析师上调"）
- summary: 事件摘要（≤50字）
- confidence: 置信度 0.0-1.0

仅返回JSON数组，不要其他文字。

文本：
{text[:2000]}"""


def _parse_llm_response(content: str) -> List[Dict[str, Any]]:
    content = content.strip()
    # Try direct JSON parse
    try:
        data = json.loads(content)
        if isinstance(data, list):
            return data
    except json.JSONDecodeError:
        pass

    # Try extracting JSON array from markdown code block or mixed text
    match = re.search(r"\[.*\]", content, re.DOTALL)
    if match:
        try:
            data = json.loads(match.group())
            if isinstance(data, list):
                return data
        except json.JSONDecodeError:
            pass

    return []
