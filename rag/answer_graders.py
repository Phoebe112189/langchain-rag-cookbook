"""
运行期独立 Answer Graders

三个独立的回答级别评分器：
1. Answer Relevance Grader - 回答是否真正解决问题
2. Faithfulness Grader - 回答是否由检索证据支持（无幻觉）
3. Completeness Grader - 回答是否覆盖关键要点

每个 grader 返回 0.0-1.0 的分数与简短理由，
统一输出 GraderResult 供 Agent 节点消费。
"""
from __future__ import annotations

import json
import logging
import re
import time
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional

from langchain_core.messages import HumanMessage

logger = logging.getLogger(__name__)

# ── 默认阈值 ────────────────────────────────────────────────
DEFAULT_THRESHOLDS = {
    "relevance": 0.5,
    "faithfulness": 0.7,
    "completeness": 0.6,
}


@dataclass
class SingleGradeResult:
    """单项评分结果"""
    dimension: str
    score: float
    passed: bool
    reasoning: str = ""


@dataclass
class GraderResult:
    """三项评分的聚合结果"""
    relevance: SingleGradeResult
    faithfulness: SingleGradeResult
    completeness: SingleGradeResult
    overall_passed: bool = True
    failed_dimensions: List[str] = field(default_factory=list)
    latency_ms: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "grader_scores": {
                "relevance": self.relevance.score,
                "faithfulness": self.faithfulness.score,
                "completeness": self.completeness.score,
            },
            "grader_verdict": {
                "overall_passed": self.overall_passed,
                "failed_dimensions": self.failed_dimensions,
            },
            "grader_reasoning": {
                "relevance": self.relevance.reasoning,
                "faithfulness": self.faithfulness.reasoning,
                "completeness": self.completeness.reasoning,
            },
            "grader_latency_ms": self.latency_ms,
        }


# ── 解析工具 ─────────────────────────────────────────────────

def _parse_score_from_response(text: str) -> float:
    """
    从 LLM 返回中提取 0-1 的浮点数分数。
    多层 fallback：JSON key → 完整 JSON 解析 → 显式浮点数模式。
    """
    if not text:
        return 0.0

    # 1) 优先找 JSON key "score": 0.x
    m = re.search(r'"score"\s*:\s*([\d.]+)', text)
    if m:
        return _clamp(float(m.group(1)))

    # 2) 尝试完整 JSON 解析（兜底 LLM 返回合法 JSON 但 key 格式略异）
    json_match = re.search(r'\{[^{}]*\}', text, re.DOTALL)
    if json_match:
        try:
            parsed = json.loads(json_match.group(0))
            if "score" in parsed:
                return _clamp(float(parsed["score"]))
        except (json.JSONDecodeError, TypeError, ValueError):
            pass

    # 3) 找显式的 0.xx 浮点数（排除纯整数 0/1 以减少误匹配）
    m = re.search(r'(?<!\w)(0\.\d+|1\.0)(?!\w)', text)
    if m:
        return _clamp(float(m.group(1)))

    # 4) 最后 fallback：找 0 或 1（保守）
    m = re.search(r'(?<!\w)([01])(?!\w|\.\d)', text)
    if m:
        return _clamp(float(m.group(1)))

    return 0.0


def _parse_reasoning_from_response(text: str) -> str:
    if not text:
        return ""
    m = re.search(r'"reasoning"\s*:\s*"([^"]*)"', text, re.DOTALL)
    if m:
        return m.group(1).strip()[:300]
    # fallback: 取最后一行非空
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    return (lines[-1] if lines else "")[:300]


def _clamp(v: float) -> float:
    return max(0.0, min(1.0, v))


# ── 单项 Grader 函数 ─────────────────────────────────────────

def _grade_relevance(
    llm: Any,
    question: str,
    answer: str,
) -> SingleGradeResult:
    prompt = f"""You are a strict answer-relevance evaluator.

Task: Rate how well the ANSWER addresses the QUESTION on a 0.0-1.0 scale.
- 1.0 = perfectly addresses the question
- 0.0 = completely irrelevant

Return JSON ONLY:
{{"score": <float>, "reasoning": "<one sentence>"}}

QUESTION:
{question}

ANSWER:
{answer[:2000]}
"""
    try:
        resp = llm.invoke([HumanMessage(content=prompt)])
        text = (resp.content or "").strip()
        score = _parse_score_from_response(text)
        reasoning = _parse_reasoning_from_response(text)
        return SingleGradeResult(
            dimension="relevance", score=score,
            passed=True, reasoning=reasoning,
        )
    except Exception as exc:
        logger.warning("[Grader:relevance] LLM call failed: %s", exc)
        return SingleGradeResult(
            dimension="relevance", score=0.5,
            passed=True, reasoning=f"grader_error:{exc}",
        )


def _grade_faithfulness(
    llm: Any,
    context: str,
    answer: str,
) -> SingleGradeResult:
    prompt = f"""You are a strict faithfulness evaluator.

Task: Rate whether every claim in the ANSWER is supported by the CONTEXT on a 0.0-1.0 scale.
- 1.0 = every claim is fully supported by context
- 0.0 = answer fabricates information not in context

Return JSON ONLY:
{{"score": <float>, "reasoning": "<one sentence>"}}

CONTEXT (retrieved documents):
{context[:3000]}

ANSWER:
{answer[:2000]}
"""
    try:
        resp = llm.invoke([HumanMessage(content=prompt)])
        text = (resp.content or "").strip()
        score = _parse_score_from_response(text)
        reasoning = _parse_reasoning_from_response(text)
        return SingleGradeResult(
            dimension="faithfulness", score=score,
            passed=True, reasoning=reasoning,
        )
    except Exception as exc:
        logger.warning("[Grader:faithfulness] LLM call failed: %s", exc)
        return SingleGradeResult(
            dimension="faithfulness", score=0.5,
            passed=True, reasoning=f"grader_error:{exc}",
        )


def _grade_completeness(
    llm: Any,
    question: str,
    answer: str,
    context: str,
) -> SingleGradeResult:
    prompt = f"""You are a strict completeness evaluator.

Task: Rate whether the ANSWER covers all key aspects of the QUESTION given the available CONTEXT on a 0.0-1.0 scale.
- 1.0 = all key aspects are addressed with sufficient detail
- 0.0 = major aspects are missing

Return JSON ONLY:
{{"score": <float>, "reasoning": "<one sentence>"}}

QUESTION:
{question}

CONTEXT (retrieved documents):
{context[:3000]}

ANSWER:
{answer[:2000]}
"""
    try:
        resp = llm.invoke([HumanMessage(content=prompt)])
        text = (resp.content or "").strip()
        score = _parse_score_from_response(text)
        reasoning = _parse_reasoning_from_response(text)
        return SingleGradeResult(
            dimension="completeness", score=score,
            passed=True, reasoning=reasoning,
        )
    except Exception as exc:
        logger.warning("[Grader:completeness] LLM call failed: %s", exc)
        return SingleGradeResult(
            dimension="completeness", score=0.5,
            passed=True, reasoning=f"grader_error:{exc}",
        )


# ── 统一入口 ──────────────────────────────────────────────────

def grade_answer(
    llm: Any,
    question: str,
    answer: str,
    context: str,
    thresholds: Optional[Dict[str, float]] = None,
) -> GraderResult:
    """
    运行三个独立 grader 并聚合结果。

    Args:
        llm: 用于评分的 LLM 实例
        question: 用户原始问题
        answer: 生成的回答
        context: 检索到的上下文（拼接文本）
        thresholds: 各维度阈值 (relevance/faithfulness/completeness)

    Returns:
        GraderResult 包含三项分数、是否通过、失败维度列表
    """
    t0 = time.perf_counter()
    thresholds = {**DEFAULT_THRESHOLDS, **(thresholds or {})}

    relevance = _grade_relevance(llm, question, answer)
    faithfulness = _grade_faithfulness(llm, context, answer)
    completeness = _grade_completeness(llm, question, answer, context)

    # 根据阈值判定 pass/fail
    relevance.passed = relevance.score >= thresholds["relevance"]
    faithfulness.passed = faithfulness.score >= thresholds["faithfulness"]
    completeness.passed = completeness.score >= thresholds["completeness"]

    failed = []
    if not relevance.passed:
        failed.append("relevance")
    if not faithfulness.passed:
        failed.append("faithfulness")
    if not completeness.passed:
        failed.append("completeness")

    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    result = GraderResult(
        relevance=relevance,
        faithfulness=faithfulness,
        completeness=completeness,
        overall_passed=len(failed) == 0,
        failed_dimensions=failed,
        latency_ms=elapsed_ms,
    )
    logger.info(
        "[AnswerGrader] relevance=%.2f faith=%.2f complete=%.2f passed=%s failed=%s (%dms)",
        relevance.score, faithfulness.score, completeness.score,
        result.overall_passed, failed, elapsed_ms,
    )
    return result


async def grade_answer_async(
    llm: Any,
    question: str,
    answer: str,
    context: str,
    thresholds: Optional[Dict[str, float]] = None,
) -> GraderResult:
    """
    Async variant: runs 3 graders in parallel via asyncio.gather.
    Reduces grading latency from ~3x to ~1x LLM call time.
    """
    import asyncio

    t0 = time.perf_counter()
    thresholds = {**DEFAULT_THRESHOLDS, **(thresholds or {})}

    relevance, faithfulness, completeness = await asyncio.gather(
        asyncio.to_thread(_grade_relevance, llm, question, answer),
        asyncio.to_thread(_grade_faithfulness, llm, context, answer),
        asyncio.to_thread(_grade_completeness, llm, question, answer, context),
    )

    relevance.passed = relevance.score >= thresholds["relevance"]
    faithfulness.passed = faithfulness.score >= thresholds["faithfulness"]
    completeness.passed = completeness.score >= thresholds["completeness"]

    failed = []
    if not relevance.passed:
        failed.append("relevance")
    if not faithfulness.passed:
        failed.append("faithfulness")
    if not completeness.passed:
        failed.append("completeness")

    elapsed_ms = int((time.perf_counter() - t0) * 1000)

    result = GraderResult(
        relevance=relevance,
        faithfulness=faithfulness,
        completeness=completeness,
        overall_passed=len(failed) == 0,
        failed_dimensions=failed,
        latency_ms=elapsed_ms,
    )
    logger.info(
        "[AnswerGrader:async] relevance=%.2f faith=%.2f complete=%.2f passed=%s failed=%s (%dms)",
        relevance.score, faithfulness.score, completeness.score,
        result.overall_passed, failed, elapsed_ms,
    )
    return result
