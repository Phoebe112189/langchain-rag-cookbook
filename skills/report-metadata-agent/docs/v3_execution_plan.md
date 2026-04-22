# Report Metadata Agent v3 Execution Plan

## Scope
- Keep dual-layer architecture:
  - `metadata_layer`: identity/time/author fields; independent validation only.
  - `logic_fact_layer` (`facts_v2`): logic facts only, confidence-scored.
- Remove noisy pseudo-facts from `facts_v2`.
- Improve cross-`doc_type` comparability with stabilized v3 scoring.

## Core Decisions
1. Causal integrity:
- Keep `grounding` as evidence-related signal.
- Add `logic_sentinel` gate (`pass|warn|block`) before facts are admitted.
- `Macro/Strategy/Conference`: prefer `warn` for weak entity grounding.
- `Equity/Earnings/Rating`: use `block` for weak entity grounding.

2. Graph signal usage:
- Rule-layer graph candidates are **soft evidence** only.
- Apply bounded confidence delta in `[-0.03, +0.03]`.
- Never block a fact only because graph is missing.

3. `EVIDENCE_ONLY_FACT` handling:
- Default move to `observations_v2`.
- White-list re-entry to facts only if:
  - structured triplet (`numeric + ticker + period`), or
  - event-anchored (`entity + event trigger + time anchor`).

4. Negative few-shot diversity:
- Keep max 1 case per `canonical_fact_type`.
- Keep max 1 case per `doc_type`.
- Keep max 1 case per `source`.
- Rank by `score_gap` descending.

5. v3 scoring stability:
- Use clipped geometric mean instead of pure multiplication.
- For `doc_type=t`, set:
  - `epsilon_t = 0.3 * RollingBaseline_t`
  - then clip each component: `x'_k = clip(x_k, epsilon_t, 1.0)`
- Final score:
  - `Score_v3 = exp(sum_k w_k * ln(x'_k))`
  - weights: Metadata 0.20, Fact Quality 0.30, Logic Integrity 0.30, Comparability 0.20.
- Stability guards:
  - `epsilon_t` clipped into `[0.05, 0.25]`.
  - rolling baseline step change capped at `+/-0.03` per update.

## New/Updated Modules
- `scripts/logic_sentinel.py`
  - Deterministic pre-ingest logic gate.
- `scripts/industry_primitives.py`
  - Sector/slot annotation from `config/master_entities2.py`.
- `scripts/graph_context.py`
  - Load rule-layer candidates, compute soft consistency delta, build prompt context block.
- `scripts/evaluate_v3.py`
  - Compute stabilized v3 score with clipped geometric mean + rolling baseline.
- `scripts/extract_report_metadata.py` (integration)
  - Sentinel gate, evidence-only migration, industry bonus, graph-context prompt, few-shot diversity constraints.

## Validation Plan
1. Unit tests (logic gate behavior, slot mapping, graph consistency).
2. 8-doc smoke run (5 fixed + 3 random).
3. 40-doc evaluation (fixed 20 + random 20), compare v2 vs v3:
- `entity_grounding_rate`
- `sentinel_block_rate`
- `avg_fact_confidence`
- `low_confidence_rate`
- `macro_equity_conf_delta`

## Acceptance Criteria
- Known low-confidence noise blocked/demoted by sentinel >= 70%.
- `entity_grounding_rate >= 0.90`.
- `macro_equity_conf_delta <= 0.12`.
- No regression in metadata completeness and source/date parse rates.
