#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

DOC_TYPE_BASELINE_DEFAULT = {
    "macro research": 0.58,
    "strategy outlook": 0.58,
    "conference notes": 0.58,
    "equity research": 0.68,
    "earnings preview": 0.70,
    "rating change": 0.68,
}

VERDICT_SCORE = {"supported": 0.85, "weak": 0.50, "unsupported": 0.15}


def _safe_float(x: Any, default: float = 0.0) -> float:
    try:
        return float(x)
    except Exception:
        return default


def _normalize_doc_type(doc_type: Optional[str]) -> str:
    return str(doc_type or "").strip().lower()


def _resolve_doc_type_key(doc_type: Optional[str], baselines: Dict[str, float]) -> str:
    dt = _normalize_doc_type(doc_type)
    for k in baselines.keys():
        if k in dt:
            return k
    return "equity research"


def _clip(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def _shannon_norm(dist: Dict[str, int]) -> float:
    if not dist:
        return 0.0
    total = sum(int(v) for v in dist.values() if int(v) > 0)
    if total <= 0:
        return 0.0
    probs = [v / total for v in dist.values() if v > 0]
    h = -sum(p * math.log(p + 1e-12) for p in probs)
    max_h = math.log(max(len(probs), 2))
    if max_h <= 0:
        return 0.0
    return _clip(h / max_h, 0.0, 1.0)


def _required_structural_score(r: Dict[str, Any]) -> float:
    checks = [
        bool(str(r.get("title", "")).strip()),
        bool(str(r.get("source", "")).strip()),
        bool(str(r.get("publish_date_iso", "")).strip() or r.get("observation_time")),
        isinstance(r.get("metadata_validation"), dict),
    ]
    return sum(1.0 for x in checks if x) / len(checks)


def _fact_has_industry_slot_match(fact: Dict[str, Any]) -> bool:
    ctx = fact.get("industry_context")
    if not isinstance(ctx, dict):
        return False
    matched_slots = ctx.get("matched_slots")
    return isinstance(matched_slots, list) and len(matched_slots) > 0


def _grounding_components(facts: List[Dict[str, Any]], doc_type: str) -> Dict[str, float]:
    if not facts:
        return {
            "raw_grounding_rate": 0.0,
            "adjusted_grounding_rate": 0.0,
            "context_resolved_rate": 0.0,
            "industry_slot_match_rate": 0.0,
        }
    macro_mode = any(x in doc_type for x in ["macro", "strategy", "conference"])
    raw_pts = 0.0
    adjusted_pts = 0.0
    context_resolved_pts = 0.0
    industry_slot_pts = 0.0
    for f in facts:
        if not isinstance(f, dict):
            continue
        subject = str(f.get("subject", "")).strip().upper()
        text = str(f.get("evidence_text", "")).upper()
        literal_match = bool(subject and subject in text)
        context_resolved = bool(f.get("context_resolved"))
        industry_slot_matched = _fact_has_industry_slot_match(f)
        raw_pass = literal_match
        if (not raw_pass) and (not subject) and macro_mode:
            # Keep v3 backward-compatible behavior for raw metric in macro docs.
            raw_pass = True
            raw_pts += 0.4
        elif raw_pass:
            raw_pts += 1.0
        adjusted_pass = literal_match or context_resolved or industry_slot_matched
        if adjusted_pass:
            adjusted_pts += 1.0
        if context_resolved:
            context_resolved_pts += 1.0
        if industry_slot_matched:
            industry_slot_pts += 1.0
    n = max(len(facts), 1)
    return {
        "raw_grounding_rate": _clip(raw_pts / n, 0.0, 1.0),
        "adjusted_grounding_rate": _clip(adjusted_pts / n, 0.0, 1.0),
        "context_resolved_rate": _clip(context_resolved_pts / n, 0.0, 1.0),
        "industry_slot_match_rate": _clip(industry_slot_pts / n, 0.0, 1.0),
    }


def _avg_llm_gap(facts: List[Dict[str, Any]]) -> float:
    gaps: List[float] = []
    for f in facts:
        if not isinstance(f, dict):
            continue
        llm = f.get("llm_review", {})
        if not isinstance(llm, dict):
            continue
        verdict = str(llm.get("verdict", "")).strip().lower()
        if verdict not in VERDICT_SCORE:
            continue
        cal = _safe_float((f.get("confidence") or {}).get("calibrated"), 0.5)
        gaps.append(abs(cal - VERDICT_SCORE[verdict]))
    if not gaps:
        return 0.0
    return float(sum(gaps) / len(gaps))


def _percentile(values: List[float], q: float) -> float:
    if not values:
        return 0.0
    vv = sorted(float(x) for x in values)
    if len(vv) == 1:
        return vv[0]
    qq = _clip(float(q), 0.0, 1.0)
    pos = qq * (len(vv) - 1)
    lo = int(math.floor(pos))
    hi = int(math.ceil(pos))
    if lo == hi:
        return vv[lo]
    frac = pos - lo
    return vv[lo] * (1.0 - frac) + vv[hi] * frac


def _collect_shadow_scores(rows: List[Dict[str, Any]]) -> List[float]:
    vals: List[float] = []
    for r in rows:
        facts = r.get("facts_v2", [])
        if not isinstance(facts, list):
            continue
        for f in facts:
            if not isinstance(f, dict):
                continue
            ss = f.get("shadow_semantic")
            if not isinstance(ss, dict):
                continue
            sc = _safe_float(ss.get("best_score"), default=-1.0)
            if sc >= 0:
                vals.append(float(sc))
    return vals


def _row_shadow_hits(facts: List[Dict[str, Any]], p85: float, p95: float) -> Dict[str, int]:
    hit85 = 0
    hit95 = 0
    for f in facts:
        if not isinstance(f, dict):
            continue
        ss = f.get("shadow_semantic")
        if not isinstance(ss, dict):
            continue
        sc = _safe_float(ss.get("best_score"), default=-1.0)
        if sc < 0:
            continue
        if sc >= p85:
            hit85 += 1
        if sc >= p95:
            hit95 += 1
    return {"p85_hits": hit85, "p95_hits": hit95}


def _stable_low_delta_runs(history_dir: Optional[Path], threshold: float = 0.05, need_runs: int = 3) -> int:
    if not history_dir or (not history_dir.exists()):
        return 0
    candidates = sorted(history_dir.glob("*eval*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    ok = 0
    for p in candidates[:30]:
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        s = obj.get("summary", {}) if isinstance(obj, dict) else {}
        if not isinstance(s, dict):
            continue
        d = _safe_float(s.get("macro_equity_conf_delta"), default=999.0)
        if d <= threshold:
            ok += 1
            if ok >= need_runs:
                return ok
        else:
            break
    return ok


def load_rows(path: Path) -> List[Dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return [x for x in data if isinstance(x, dict) and x.get("status") == "ok"]
    return []


def maybe_load_baselines(path: Optional[Path], rows: List[Dict[str, Any]]) -> Dict[str, float]:
    baseline = dict(DOC_TYPE_BASELINE_DEFAULT)
    if path and path.exists():
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(obj, dict) and isinstance(obj.get("rolling_baseline"), dict):
                for k, v in obj["rolling_baseline"].items():
                    baseline[str(k).strip().lower()] = _safe_float(v, baseline.get(str(k).strip().lower(), 0.65))
        except Exception:
            pass

    # update from current rows with capped step size
    by_type: Dict[str, List[float]] = defaultdict(list)
    for r in rows:
        dt = _resolve_doc_type_key(r.get("doc_type"), baseline)
        fs = r.get("fact_stats", {})
        by_type[dt].append(_safe_float((fs or {}).get("avg_fact_confidence"), 0.0))
    for dt, vals in by_type.items():
        if not vals:
            continue
        obs = sum(vals) / len(vals)
        old = baseline.get(dt, obs)
        delta = _clip(obs - old, -0.03, 0.03)
        baseline[dt] = _clip(old + delta, 0.45, 0.85)
    return baseline


def maybe_load_baseline_raw_grounding(path: Optional[Path]) -> Optional[float]:
    if not path or (not path.exists()):
        return None
    try:
        obj = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None
    if not isinstance(obj, dict):
        return None
    summary = obj.get("summary", {})
    if not isinstance(summary, dict):
        return None
    raw = _safe_float(summary.get("raw_grounding_rate"), default=-1.0)
    if raw < 0:
        return None
    return _clip(raw, 0.0, 1.0)


def evaluate_v3(
    rows: List[Dict[str, Any]],
    baselines: Dict[str, float],
    baseline_raw_grounding: Optional[float] = None,
    raw_grounding_floor_ratio: float = 0.9,
    comparability_delta_threshold: float = 0.12,
    auto_tighten_applied: bool = False,
    stable_low_delta_runs: int = 0,
) -> Dict[str, Any]:
    out_rows: List[Dict[str, Any]] = []
    macro_scores: List[float] = []
    equity_scores: List[float] = []
    raw_entity_rates: List[float] = []
    adjusted_entity_rates: List[float] = []
    context_resolved_rates: List[float] = []
    industry_slot_match_rates: List[float] = []
    shadow_scores = _collect_shadow_scores(rows)
    shadow_p85 = _percentile(shadow_scores, 0.85) if shadow_scores else 0.0
    shadow_p95 = _percentile(shadow_scores, 0.95) if shadow_scores else 0.0

    for r in rows:
        facts = r.get("facts_v2", []) if isinstance(r.get("facts_v2"), list) else []
        fs = r.get("fact_stats", {}) if isinstance(r.get("fact_stats"), dict) else {}
        dt_key = _resolve_doc_type_key(r.get("doc_type"), baselines)
        baseline = _safe_float(baselines.get(dt_key), 0.65)
        eps = _clip(0.3 * baseline, 0.05, 0.25)

        structural = _required_structural_score(r)

        avg_fact = _safe_float(fs.get("avg_fact_confidence"), 0.0)
        low_rate = _safe_float(fs.get("low_confidence_count"), 0.0) / max(_safe_float(fs.get("fact_count"), 0.0), 1.0)
        type_div = _shannon_norm(fs.get("fact_type_distribution", {}))
        fact_quality_base = _clip((avg_fact / max(baseline, 1e-6)) * (1.0 - low_rate) * max(type_div, 0.3), 0.0, 1.0)
        shadow_hits = _row_shadow_hits(facts, shadow_p85, shadow_p95)
        shadow_bonus = 0.05 if shadow_hits["p85_hits"] > 0 else 0.0
        fact_quality = _clip(fact_quality_base + shadow_bonus, 0.0, 1.0)

        dt = _normalize_doc_type(r.get("doc_type"))
        grounding = _grounding_components(facts, dt)
        raw_entity_rate = grounding["raw_grounding_rate"]
        adjusted_entity_rate = grounding["adjusted_grounding_rate"]
        context_resolved_rate = grounding["context_resolved_rate"]
        industry_slot_match_rate = grounding["industry_slot_match_rate"]
        cand_cnt = max(1.0, _safe_float(fs.get("fact_candidate_count"), 0.0))
        sent_block = _safe_float(fs.get("sentinel_block_count"), 0.0) / cand_cnt
        llm_gap = _avg_llm_gap(facts)
        logic_integrity_raw = _clip(raw_entity_rate * (1.0 - sent_block) * (1.0 - _clip(llm_gap, 0.0, 1.0)), 0.0, 1.0)
        logic_integrity_adjusted = _clip(
            adjusted_entity_rate * (1.0 - sent_block) * (1.0 - _clip(llm_gap, 0.0, 1.0)),
            0.0,
            1.0,
        )

        # comparability placeholder; applied cohort-wise later
        comparability = 1.0

        weights = {
            "metadata": 0.20,
            "fact_quality": 0.30,
            "logic_integrity": 0.30,
            "comparability": 0.20,
        }
        comps = {
            "metadata": _clip(structural, eps, 1.0),
            "fact_quality": _clip(fact_quality, eps, 1.0),
            # Keep score_v3 on raw track; adjusted track is reported in parallel.
            "logic_integrity": _clip(logic_integrity_raw, eps, 1.0),
            "comparability": _clip(comparability, eps, 1.0),
        }
        score_no_comp = math.exp(sum(weights[k] * math.log(comps[k]) for k in comps))

        row_eval = {
            "doc_id": r.get("doc_id"),
            "source_folder": r.get("source_folder"),
            "doc_type": r.get("doc_type"),
            "doc_type_key": dt_key,
            "baseline": round(baseline, 4),
            "epsilon": round(eps, 4),
            "structural": round(structural, 4),
            "fact_quality": round(fact_quality, 4),
            "fact_quality_base": round(fact_quality_base, 4),
            "shadow_bonus": round(shadow_bonus, 4),
            "shadow_p85_hits": int(shadow_hits["p85_hits"]),
            "shadow_p95_hits": int(shadow_hits["p95_hits"]),
            "high_value_observation_count": int(_safe_float(fs.get("high_value_observation_count"), 0.0)),
            "raw_grounding_rate": round(raw_entity_rate, 4),
            "adjusted_grounding_rate": round(adjusted_entity_rate, 4),
            "grounding_lift": round(_clip(adjusted_entity_rate - raw_entity_rate, 0.0, 1.0), 4),
            "context_resolved_rate": round(context_resolved_rate, 4),
            "industry_slot_match_rate": round(industry_slot_match_rate, 4),
            "logic_integrity": round(logic_integrity_raw, 4),
            "logic_integrity_raw": round(logic_integrity_raw, 4),
            "logic_integrity_adjusted": round(logic_integrity_adjusted, 4),
            "comparability": 1.0,
            "score_v3_pre_comparability": round(score_no_comp, 4),
        }
        out_rows.append(row_eval)
        raw_entity_rates.append(raw_entity_rate)
        adjusted_entity_rates.append(adjusted_entity_rate)
        context_resolved_rates.append(context_resolved_rate)
        industry_slot_match_rates.append(industry_slot_match_rate)

        if "macro" in dt_key or "strategy" in dt_key or "conference" in dt_key:
            macro_scores.append(avg_fact)
        elif "equity" in dt_key or "earnings" in dt_key or "rating" in dt_key:
            equity_scores.append(avg_fact)

    macro_avg = sum(macro_scores) / len(macro_scores) if macro_scores else 0.0
    equity_avg = sum(equity_scores) / len(equity_scores) if equity_scores else 0.0
    delta = abs(macro_avg - equity_avg) if macro_scores and equity_scores else 0.0
    comparability = 1.0 - max(0.0, (delta - comparability_delta_threshold) / 0.20)
    comparability = _clip(comparability, 0.0, 1.0)

    final_scores: List[float] = []
    for row_eval in out_rows:
        eps = row_eval["epsilon"]
        weights = {
            "metadata": 0.20,
            "fact_quality": 0.30,
            "logic_integrity": 0.30,
            "comparability": 0.20,
        }
        comps = {
            "metadata": _clip(float(row_eval["structural"]), eps, 1.0),
            "fact_quality": _clip(float(row_eval["fact_quality"]), eps, 1.0),
            "logic_integrity": _clip(float(row_eval["logic_integrity"]), eps, 1.0),
            "comparability": _clip(float(comparability), eps, 1.0),
        }
        score = math.exp(sum(weights[k] * math.log(comps[k]) for k in comps))
        row_eval["comparability"] = round(comparability, 4)
        row_eval["score_v3"] = round(score, 4)
        final_scores.append(score)

    summary = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "doc_count": len(out_rows),
        "rolling_baseline": {k: round(v, 4) for k, v in baselines.items()},
        "macro_avg_fact_conf": round(macro_avg, 4),
        "equity_avg_fact_conf": round(equity_avg, 4),
        "macro_equity_conf_delta": round(delta, 4),
        "comparability_component": round(comparability, 4),
        "comparability_delta_threshold": round(float(comparability_delta_threshold), 4),
        "auto_tighten_comparability": bool(auto_tighten_applied),
        "stable_low_delta_runs": int(stable_low_delta_runs),
        "shadow_p85": round(float(shadow_p85), 4),
        "shadow_p95": round(float(shadow_p95), 4),
        "raw_grounding_rate": round(sum(raw_entity_rates) / len(raw_entity_rates), 4) if raw_entity_rates else 0.0,
        "adjusted_grounding_rate": round(sum(adjusted_entity_rates) / len(adjusted_entity_rates), 4)
        if adjusted_entity_rates
        else 0.0,
        "grounding_lift": round(
            (sum(adjusted_entity_rates) / len(adjusted_entity_rates)) - (sum(raw_entity_rates) / len(raw_entity_rates)),
            4,
        )
        if raw_entity_rates and adjusted_entity_rates
        else 0.0,
        "context_resolved_rate": round(sum(context_resolved_rates) / len(context_resolved_rates), 4)
        if context_resolved_rates
        else 0.0,
        "industry_slot_match_rate": round(sum(industry_slot_match_rates) / len(industry_slot_match_rates), 4)
        if industry_slot_match_rates
        else 0.0,
        "avg_v3_score": round(sum(final_scores) / len(final_scores), 4) if final_scores else 0.0,
    }
    avg_raw_grounding = (sum(raw_entity_rates) / len(raw_entity_rates)) if raw_entity_rates else 0.0
    floor_ratio = _clip(_safe_float(raw_grounding_floor_ratio, 0.9), 0.0, 1.0)
    if baseline_raw_grounding is not None:
        floor_value = _clip(float(baseline_raw_grounding) * floor_ratio, 0.0, 1.0)
        pass_floor = avg_raw_grounding >= floor_value
        penalty_factor = 1.0 if pass_floor else _clip(avg_raw_grounding / max(floor_value, 1e-6), 0.70, 1.0)
        breach_docs = [
            str(r.get("doc_id", ""))
            for r in out_rows
            if _safe_float(r.get("raw_grounding_rate"), 1.0) < floor_value
        ]
        summary["raw_grounding_floor"] = round(floor_value, 4)
        summary["raw_grounding_floor_pass"] = bool(pass_floor)
        summary["raw_grounding_floor_penalty_factor"] = round(penalty_factor, 4)
        summary["avg_v3_score_guarded"] = round(_safe_float(summary.get("avg_v3_score"), 0.0) * penalty_factor, 4)
        summary["raw_floor_breach_docs"] = breach_docs
    else:
        summary["raw_grounding_floor"] = None
        summary["raw_grounding_floor_pass"] = None
        summary["raw_grounding_floor_penalty_factor"] = 1.0
        summary["avg_v3_score_guarded"] = _safe_float(summary.get("avg_v3_score"), 0.0)
        summary["raw_floor_breach_docs"] = []
    return {"summary": summary, "rows": out_rows}


def render_markdown(result: Dict[str, Any], input_path: Path) -> str:
    s = result.get("summary", {})
    rows = result.get("rows", [])
    lines = []
    lines.append("# v3 Evaluation Report")
    lines.append("")
    lines.append(f"- Input: {input_path}")
    lines.append(f"- Generated: {s.get('generated_at')}")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append(f"- doc_count: {s.get('doc_count')}")
    lines.append(f"- avg_v3_score: {s.get('avg_v3_score')}")
    lines.append(f"- avg_v3_score_guarded: {s.get('avg_v3_score_guarded')}")
    lines.append(f"- raw_grounding_rate: {s.get('raw_grounding_rate')}")
    lines.append(f"- adjusted_grounding_rate: {s.get('adjusted_grounding_rate')}")
    lines.append(f"- grounding_lift: {s.get('grounding_lift')}")
    lines.append(f"- context_resolved_rate: {s.get('context_resolved_rate')}")
    lines.append(f"- industry_slot_match_rate: {s.get('industry_slot_match_rate')}")
    lines.append(f"- macro_equity_conf_delta: {s.get('macro_equity_conf_delta')}")
    lines.append(f"- comparability_component: {s.get('comparability_component')}")
    lines.append(f"- raw_grounding_floor: {s.get('raw_grounding_floor')}")
    lines.append(f"- raw_grounding_floor_pass: {s.get('raw_grounding_floor_pass')}")
    lines.append(f"- raw_grounding_floor_penalty_factor: {s.get('raw_grounding_floor_penalty_factor')}")
    lines.append(f"- raw_floor_breach_docs: {len(s.get('raw_floor_breach_docs') or [])}")
    lines.append(f"- comparability_delta_threshold: {s.get('comparability_delta_threshold')}")
    lines.append(f"- shadow_p85: {s.get('shadow_p85')}")
    lines.append(f"- shadow_p95: {s.get('shadow_p95')}")
    lines.append("")
    lines.append("## Rows")
    lines.append("")
    lines.append(
        "| Doc ID | Doc Type | Baseline | Epsilon | Structural | FactQ | Raw Ground | Adj Ground | Ground Lift | Logic(raw) | Logic(adj) | Comparability | v3 Score |"
    )
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in rows:
        hvo = "[HVO] " if int(_safe_float(r.get("high_value_observation_count"), 0.0)) > 0 else ""
        lines.append(
            f"| {hvo}{r.get('doc_id','')} | {r.get('doc_type','')} | {r.get('baseline',0):.4f} | "
            f"{r.get('epsilon',0):.4f} | {r.get('structural',0):.4f} | {r.get('fact_quality',0):.4f} | "
            f"{r.get('raw_grounding_rate',0):.4f} | {r.get('adjusted_grounding_rate',0):.4f} | {r.get('grounding_lift',0):.4f} | "
            f"{r.get('logic_integrity_raw',0):.4f} | {r.get('logic_integrity_adjusted',0):.4f} | "
            f"{r.get('comparability',0):.4f} | {r.get('score_v3',0):.4f} |"
        )
    lines.append("")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Evaluate v3 scoring for extracted metadata/facts JSON.")
    p.add_argument("--input-json", type=str, required=True, help="Path to extraction output JSON.")
    p.add_argument("--baseline-json", type=str, default="", help="Optional baseline JSON with rolling_baseline.")
    p.add_argument(
        "--raw-grounding-floor-ratio",
        type=float,
        default=0.9,
        help="Guardrail ratio for raw grounding floor vs baseline summary raw_grounding_rate.",
    )
    p.add_argument(
        "--comparability-delta-threshold",
        type=float,
        default=0.12,
        help="Comparability penalty starts when |macro-equity delta| exceeds this threshold.",
    )
    p.add_argument(
        "--auto-tighten-comparability",
        action="store_true",
        help="If recent evals are stable (<=0.05 for 3 runs), tighten comparability threshold to 0.08.",
    )
    p.add_argument(
        "--eval-history-dir",
        type=str,
        default="output",
        help="Directory for recent eval JSON files used by auto-tighten logic.",
    )
    p.add_argument("--output-json", type=str, required=True, help="Output JSON path.")
    p.add_argument("--output-md", type=str, required=True, help="Output markdown path.")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    input_path = Path(args.input_json)
    rows = load_rows(input_path)
    baseline_path = Path(args.baseline_json) if args.baseline_json else None
    baselines = maybe_load_baselines(baseline_path, rows)
    baseline_raw = maybe_load_baseline_raw_grounding(baseline_path)
    comp_threshold = float(args.comparability_delta_threshold)
    auto_tighten = False
    stable_runs = 0
    if args.auto_tighten_comparability:
        stable_runs = _stable_low_delta_runs(Path(args.eval_history_dir), threshold=0.05, need_runs=3)
        if stable_runs >= 3 and comp_threshold > 0.08:
            comp_threshold = 0.08
            auto_tighten = True
    result = evaluate_v3(
        rows,
        baselines,
        baseline_raw_grounding=baseline_raw,
        raw_grounding_floor_ratio=args.raw_grounding_floor_ratio,
        comparability_delta_threshold=comp_threshold,
        auto_tighten_applied=auto_tighten,
        stable_low_delta_runs=stable_runs,
    )

    out_json = Path(args.output_json)
    out_md = Path(args.output_md)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_md.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    out_md.write_text(render_markdown(result, input_path), encoding="utf-8")

    print(f"Saved JSON: {out_json}")
    print(f"Saved MD: {out_md}")
    print(f"avg_v3_score={result.get('summary', {}).get('avg_v3_score', 0)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
