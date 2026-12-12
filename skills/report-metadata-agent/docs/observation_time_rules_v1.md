# Observation Time Rules V1 (Financial RAG)

## 1) Field Semantics

- `publish_date_iso`: document release/publication timestamp in ISO-8601 date (`YYYY-MM-DD`).
- `observation_start`: start of factual observation window.
- `observation_end`: end of factual observation window (primary time filter anchor).
- `observation_time`: unix timestamp derived from `observation_end` for backward compatibility.
- `valid_thru`: optional expiry for forecast/forward-looking claims.

## 2) Retrieval Contract

- Time-safe retrieval filter: `observation_end <= query_context_time`.
- Version conflict rule: if multiple records share same observation window, pick the latest `publish_date_iso`.
- Forecast expiry rule: if `query_time > valid_thru`, down-rank or exclude forecast chunks.

## 3) Evidence Levels

- `L1_exact_timestamp`: explicit timestamp exists in source (highest confidence).
- `L2_pattern_inferred`: deterministic mapping from strong temporal pattern.
- `L3_llm_inferred`: DeepSeek inference with evidence snippet and confidence.
- `L4_unknown`: unresolved; do not force-fill.

## 4) Document Type Identification (rule-based scoring)

- `EARNINGS_REPORT`: earnings/results/guidance + quarter/fiscal markers.
- `MACRO_DATA`: CPI/PPI/GDP/NFP/PMI/Fed/policy-rate markers.
- `NEWS_EVENT`: announced/reported/resignation/acquisition + event verbs.
- `FORECAST_RESEARCH`: target price/forecast/estimate/base case/202xE markers.
- `POLICY_REGULATION`: effective date + policy/regulation/tariff markers.
- `EXPERT_CALL`: channel check/expert call/meeting notes/transcript markers.
- `ALT_DATA`: satellite/scrape/high-frequency/traffic/geofence markers.
- `RESTATEMENT_REVISION`: revised/restated/correction/update markers.

## 5) L2 Deterministic Mapping Rules

1. `QTR_MAP_V1`: `2024Q1` / `Q1 2024` -> `[2024-01-01, 2024-03-31]`
2. `FY_YEAR_MAP_V1`: `FY2023` / `2023 full year` -> `[2023-01-01, 2023-12-31]`
3. `MONTH_MAP_V1`: `Jan 2026` / `2026-01` -> `[2026-01-01, 2026-01-31]`
4. `EVENT_DAY_V1`: explicit event day -> `[day, day]`
5. `POLICY_EFFECTIVE_V1`: `effective from <date>` -> `[effective_date, effective_date]`
6. `FORECAST_12M_V1`: `next 12 months` -> `[publish_date, publish_date+12M]`, `valid_thru=observation_end`
7. `FORECAST_YE_V1`: `2026E` -> `[2026-01-01, 2026-12-31]`, `valid_thru=observation_end`
8. `RESTATEMENT_V1`: keep original observation period, update only publish date

## 6) Hard Constraints

- `observation_end >= observation_start`
- `observation_time = unix(observation_end@00:00:00Z)` by default
- if rule confidence below threshold or temporal ambiguity unresolved -> `L4_unknown` (no forced fill)
- always persist: `time_rule_id`, `time_evidence_level`, `time_confidence`, `time_evidence_snippet`

## 7) NVDA Graph->Vector Backfill Scope

This V1 run targets vector chunks linked to NVDA graph context by one of:

- `primary_ticker = NVDA`
- `tickers/ticker_candidates contains NVDA`
- `document contains NVDA/NVIDIA`
- `source_path contains NVDA/NVIDIA`

Backfill writes the fields above without touching embedding vectors.
