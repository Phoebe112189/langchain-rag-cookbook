"""Deterministic financial scoring metrics for A-stock RAG evaluation.

Each public function has the signature:
    score_X(item: dict, answer: str) -> float

where `item` is a golden-set bundle item (v2 schema) and `answer` is the
system-generated or pre-set answer string.

All scorers return a float in [0.0, 1.0].  None is never returned — callers
can safely average without null-guards.
"""
from __future__ import annotations

import math
import os
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

# ---------------------------------------------------------------------------
# Internal helpers
# ---------------------------------------------------------------------------

_PROJECT_ROOT = Path(__file__).resolve().parents[2]
_TAXONOMY_PATH = _PROJECT_ROOT / "config" / "risk_taxonomy.yaml"

_risk_taxonomy: Optional[Dict[str, List[str]]] = None


def _load_taxonomy() -> Dict[str, List[str]]:
    global _risk_taxonomy
    if _risk_taxonomy is None:
        if _TAXONOMY_PATH.exists():
            with open(_TAXONOMY_PATH, encoding="utf-8") as f:
                _risk_taxonomy = yaml.safe_load(f) or {}
        else:
            _risk_taxonomy = {}
    return _risk_taxonomy


def _expand_range_patterns(text: str) -> str:
    """Expand range patterns so both endpoints carry the suffix unit.

    '15-20%' → '15% 20%', '10-42亿' → '10亿 42亿'
    Without this, the leading number (e.g. 15) has no suffix and is extracted as
    a plain integer instead of a fraction, causing numeric_accuracy misses.
    """
    return re.sub(r"(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?)(%|亿|万)", r"\1\3 \2\3", text)


def _extract_numbers(text: str) -> List[float]:
    """Return all numeric values found in *text* (handles %, ×, 万, 亿 suffixes)."""
    text = _expand_range_patterns(text)
    nums: List[float] = []
    # Match patterns like 42%, +42%, -3.5%, 1.2x, 72, 3,000, 1.2亿, 5万
    pattern = r"[+-]?\d[\d,]*(?:\.\d+)?(?:%|×|x|亿|万)?"
    for raw in re.findall(pattern, text):
        cleaned = raw.replace(",", "")
        suffix = ""
        if cleaned and cleaned[-1] in ("%", "×", "x", "亿", "万"):
            suffix = cleaned[-1]
            cleaned = cleaned[:-1]
        try:
            val = float(cleaned)
        except ValueError:
            continue
        if suffix == "%":
            val = val / 100.0
        elif suffix in ("亿",):
            val = val * 1e8
        elif suffix in ("万",):
            val = val * 1e4
        nums.append(val)
    return nums


def _relative_error(predicted: float, reference: float) -> float:
    if reference == 0.0:
        return 0.0 if predicted == 0.0 else 1.0
    return abs(predicted - reference) / abs(reference)


def _jaccard(set_a: set, set_b: set) -> float:
    if not set_a and not set_b:
        return 1.0
    union = set_a | set_b
    if not union:
        return 1.0
    return len(set_a & set_b) / len(union)


def _tokenize_zh_en(text: str) -> List[str]:
    """Very light tokenisation: split on punctuation/whitespace, lowercase."""
    tokens = re.findall(r"[a-zA-Z0-9]+|[\u4e00-\u9fff]+", text.lower())
    return tokens


# ---------------------------------------------------------------------------
# 1. numeric_accuracy
# ---------------------------------------------------------------------------

def score_numeric_accuracy(item: Dict[str, Any], answer: str) -> float:
    """Fraction of gold numeric assertions the answer satisfies within tolerance.

    Uses ``gold_numerics`` list: [{name, value, tolerance}].
    Extracts all numbers from `answer` and tries to match each gold entry to
    the closest extracted value.  If no gold_numerics defined, returns 1.0.
    """
    gold_numerics: List[Dict[str, Any]] = item.get("gold_numerics") or []
    if not gold_numerics:
        return 1.0

    answer_nums = _extract_numbers(answer or "")
    if not answer_nums:
        return 0.0

    hits = 0
    for entry in gold_numerics:
        ref: float = float(entry.get("value", 0))
        tol: float = float(entry.get("tolerance", 0.05))
        # find closest answer number
        best_err = min((_relative_error(n, ref) for n in answer_nums), default=1.0)
        if best_err <= tol:
            hits += 1

    return hits / len(gold_numerics)


# ---------------------------------------------------------------------------
# 2. ticker_entity_match
# ---------------------------------------------------------------------------

def score_ticker_entity_match(item: Dict[str, Any], answer: str) -> float:
    """Weighted entity match: company/sector names (0.8) + ticker code presence (0.2).

    Ticker codes (e.g. '000660.KS') rarely appear verbatim in natural-language answers,
    so they are down-weighted to avoid systematically penalising correct answers.
    Company and sector names use Jaccard similarity; ticker presence is binary (any-hit).

    Uses ``gold_entities``: {tickers: [...], companies: [...], sectors: [...]}.
    Returns 1.0 if no gold_entities are defined.
    """
    gold: Dict[str, List[str]] = item.get("gold_entities") or {}
    companies: List[str] = [e for e in gold.get("companies", []) if e]
    tickers: List[str] = [e for e in gold.get("tickers", []) if e]
    sectors: List[str] = [e for e in gold.get("sectors", []) if e]

    if not companies and not tickers and not sectors:
        return 1.0

    text = (answer or "").upper()

    # Named entities (companies + sectors): Jaccard similarity, weight 0.8
    all_named = companies + sectors
    if all_named:
        named_hits = {e for e in all_named if e.upper() in text}
        named_score = _jaccard(named_hits, set(all_named))
    else:
        named_score = 1.0

    # Ticker codes: binary any-match, weight 0.2
    if tickers:
        ticker_score = 1.0 if any(t.upper() in text for t in tickers) else 0.0
    else:
        ticker_score = 1.0

    return 0.8 * named_score + 0.2 * ticker_score


# ---------------------------------------------------------------------------
# 3. evidence_coverage
# ---------------------------------------------------------------------------

def score_evidence_coverage(item: Dict[str, Any], answer: str) -> float:
    """Fraction of answer clauses that share at least one content token with any evidence_span.

    Uses ``context_metadata[*].evidence_span`` from the bundle item.
    Splits answer into clauses on sentence-ending punctuation.
    For each clause checks if its content tokens overlap with any evidence span.
    If no evidence_spans available, returns 1.0 (no penalty).
    """
    evidence_spans: List[str] = []
    for meta in (item.get("context_metadata") or []):
        if isinstance(meta, dict) and meta.get("role") in ("strong", "weak", None):
            span = meta.get("evidence_span", "")
            if span:
                evidence_spans.append(span)

    if not evidence_spans:
        return 1.0

    all_evidence_tokens: set = set()
    for span in evidence_spans:
        all_evidence_tokens.update(_tokenize_zh_en(span))

    # Split answer into clauses
    clauses = re.split(r"[。！？；\.\!\?;]", answer or "")
    clauses = [c.strip() for c in clauses if c.strip()]
    if not clauses:
        return 0.0

    covered = 0
    for clause in clauses:
        clause_tokens = set(_tokenize_zh_en(clause))
        # Remove very short stop-word-like tokens (≤1 char)
        clause_tokens = {t for t in clause_tokens if len(t) > 1}
        if clause_tokens & all_evidence_tokens:
            covered += 1

    return covered / len(clauses)


# ---------------------------------------------------------------------------
# 4. risk_factor_coverage
# ---------------------------------------------------------------------------

def score_risk_factor_coverage(item: Dict[str, Any], answer: str) -> float:
    """Recall of gold risk categories mentioned in answer.

    Uses ``gold_risks`` list of category names (must match keys in risk_taxonomy.yaml).
    Searches answer for any keyword associated with each category.
    If no gold_risks defined, returns 1.0.
    """
    gold_risks: List[str] = item.get("gold_risks") or []
    if not gold_risks:
        return 1.0

    taxonomy = _load_taxonomy()
    text = (answer or "").lower()
    hits = 0
    for risk_cat in gold_risks:
        keywords = taxonomy.get(risk_cat, [risk_cat])  # fallback: use cat name itself
        if any(kw.lower() in text for kw in keywords):
            hits += 1

    return hits / len(gold_risks)


# ---------------------------------------------------------------------------
# 5. investment_logic_alignment (LLM-optional, deterministic fallback)
# ---------------------------------------------------------------------------

_STANCE_KEYWORDS: Dict[str, List[str]] = {
    "bullish": [
        "利多", "看多", "买入", "上涨", "涨", "增持", "上调", "超配", "催化",
        "bullish", "buy", "upside", "outperform", "upgrade", "overweight",
        "positive", "favorable",
    ],
    "bearish": [
        "利空", "看空", "卖出", "下跌", "跌", "减持", "下调", "低配", "风险",
        "bearish", "sell", "downside", "underperform", "downgrade", "underweight",
        "negative", "unfavorable",
    ],
    "neutral": [
        "中性", "持有", "观望", "维持", "neutral", "hold", "maintain", "wait",
    ],
}


def _infer_stance_from_text(text: str) -> str:
    """Keyword-vote stance classification → bullish | bearish | neutral."""
    text_lower = text.lower()
    scores: Dict[str, int] = {s: 0 for s in _STANCE_KEYWORDS}
    for stance, kws in _STANCE_KEYWORDS.items():
        for kw in kws:
            if kw.lower() in text_lower:
                scores[stance] += 1
    best_stance = max(scores, key=lambda s: scores[s])
    if scores[best_stance] == 0:
        return "neutral"
    return best_stance


def _llm_infer_stance(answer: str) -> Optional[str]:
    """Optional LLM-based stance extraction.  Returns None if LLM unavailable."""
    try:
        import anthropic
        api_key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("CLAUDE_API_KEY")
        if not api_key:
            return None
        client = anthropic.Anthropic(api_key=api_key)
        prompt = (
            "Classify the investment stance of the following text as exactly one of: "
            "bullish, bearish, or neutral.\n"
            "Reply with only one word.\n\n"
            f"Text: {answer[:800]}"
        )
        msg = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=10,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = msg.content[0].text.strip().lower()
        if raw in ("bullish", "bearish", "neutral"):
            return raw
        return None
    except Exception:
        return None


def score_investment_logic_alignment(
    item: Dict[str, Any],
    answer: str,
    *,
    use_llm: bool = False,
) -> float:
    """Compare gold stance to inferred answer stance.

    Scoring:
        exact match → 1.0
        adjacent (bullish/neutral or bearish/neutral) → 0.5
        opposite (bullish vs bearish) → 0.0
        not defined in item → 1.0 (no penalty)
    """
    gold_stance: Optional[str] = item.get("gold_investment_stance")
    if not gold_stance:
        return 1.0

    if use_llm:
        inferred = _llm_infer_stance(answer) or _infer_stance_from_text(answer)
    else:
        inferred = _infer_stance_from_text(answer)

    if inferred == gold_stance:
        return 1.0
    if {inferred, gold_stance} <= {"bullish", "neutral"} or {inferred, gold_stance} <= {"bearish", "neutral"}:
        return 0.5
    return 0.0  # bullish vs bearish


# ---------------------------------------------------------------------------
# Public composite scorer
# ---------------------------------------------------------------------------

WEIGHT_PROFILES: Dict[str, Dict[str, float]] = {
    "finance_v1": {
        "faithfulness": 0.30,
        "context_recall": 0.15,
        "numeric_accuracy": 0.15,
        "ticker_entity_match": 0.10,
        "evidence_coverage": 0.17,
        "risk_factor_coverage": 0.05,
        "investment_logic_alignment": 0.05,
        # Chinese long-form financial answers are often penalized by this metric.
        # Keep a small contribution while biasing weight toward evidence alignment.
        "answer_relevancy": 0.03,
    },
    "ragas_only": {
        "faithfulness": 1 / 4,
        "context_recall": 1 / 4,
        "context_precision": 1 / 4,
        "answer_relevancy": 1 / 4,
    },
}


def compute_financial_scores(item: Dict[str, Any], answer: str, *, use_llm: bool = False) -> Dict[str, float]:
    """Return all 5 financial metric scores for an item."""
    return {
        "numeric_accuracy": score_numeric_accuracy(item, answer),
        "ticker_entity_match": score_ticker_entity_match(item, answer),
        "evidence_coverage": score_evidence_coverage(item, answer),
        "risk_factor_coverage": score_risk_factor_coverage(item, answer),
        "investment_logic_alignment": score_investment_logic_alignment(item, answer, use_llm=use_llm),
    }


def compute_composite_score(
    scores: Dict[str, Any],
    profile: str = "finance_v1",
) -> float:
    """Compute weighted composite score from a scores dict.

    Missing metrics are skipped and weights renormalized.
    """
    weights = WEIGHT_PROFILES.get(profile, WEIGHT_PROFILES["finance_v1"])
    total_weight = 0.0
    weighted_sum = 0.0
    for metric, weight in weights.items():
        val = scores.get(metric)
        if val is None:
            continue
        try:
            fval = float(val)
            if math.isnan(fval) or math.isinf(fval):
                continue
        except (TypeError, ValueError):
            continue
        weighted_sum += fval * weight
        total_weight += weight

    if total_weight == 0.0:
        return 0.0
    return weighted_sum / total_weight
