# RAG Evaluation Inventory

## Current Evaluations by Pipeline Stage

| Stage | Existing Script/Test | Metrics / Signals | Output Location | Coverage | Gaps |
|---|---|---|---|---|---|
| Data quality & metadata integrity | `scripts/rag_quality_check.py` | record count, vector dim, metadata coverage, chunk length stats, noise ratio, recall probes | console summary | data integrity + chunk/noise | no standardized JSON output; no historical trending |
| Data quality (NVDA scope) | `scripts/nvda_scope_backfill_eval.py` | metadata coverage for NVDA scope, embedding profile coverage | `artifacts/nvda_scope_backfill_eval.json/.md` | NVDA scope only | not general; requires DB; no cross-scope view |
| Routing decision | `scripts/evaluate_query_router.py` | primary path accuracy, entity recall | `test_outputs/query_router_eval_report.json` | routing logic (offline) | no real telemetry alignment |
| Retrieval & fusion unit tests | `tests/test_parent_child_retrieval_v2.py`, `tests/test_graph_feature_injector_v2.py` | parent/summary/child boosts, graph boost | test outputs | unit-level | no end-to-end relevance scores |
| Graph 2-hop retrieval | `scripts/evaluate_nvda_2hop.py` | graph hit counts, 2-hop rel/target hit, evidence coverage | `artifacts/nvda_2hop_eval_report.json/.md` | NVDA graph path | no answer quality evaluation |
| End-to-end RAGAS eval | `scripts/auto_eval_system.py` | Faithfulness, Context Recall, Answer Relevancy, Entity Match | `evaluation_results/` | vector retrieval + generation | requires LLM/API; limited to doc subset |
| Online telemetry | `config/rag_telemetry.jsonl` | latency, token usage, cost, retrieval stats | jsonl log | runtime observability | no offline aggregation or SLAs |

## RAGAS Metric Alignment (What We Have vs. What We Need)

| RAGAS Metric | Current Coverage | Existing Source | Notes |
|---|---|---|---|
| Faithfulness | Covered | `scripts/auto_eval_system.py` | Direct metric via RAGAS |
| Context Recall | Covered | `scripts/auto_eval_system.py` | Direct metric via RAGAS |
| Context Precision | Missing | — | Needs eval of retrieved context specificity |
| Response Relevancy | Covered (Answer Relevancy) | `scripts/auto_eval_system.py` | RAGAS Answer Relevancy |
| Context Entities Recall | Partial | `scripts/auto_eval_system.py` (entity_match) | Custom entity match is narrower |
| Noise Sensitivity | Missing | — | Could be added via perturbation tests |

## Unified Agent Modules (Recommended)

| Module | Scope | Reused Assets | Output |
|---|---|---|---|
| `data_quality` | metadata coverage, chunk/noise stats | `scripts/rag_quality_check.py`, `scripts/nvda_scope_backfill_eval.py` | summary + raw logs |
| `routing` | path decision accuracy, entity recall | `scripts/evaluate_query_router.py` | JSON report + summary |
| `retrieval` | retrieval relevance & context quality | `scripts/auto_eval_system.py` (retrieval outputs) | per-question outputs + summary |
| `generation` | faithfulness & answer relevance | `scripts/auto_eval_system.py` (RAGAS) | per-question RAGAS metrics |
| `graph` | multi-hop path hit & evidence | `scripts/evaluate_nvda_2hop.py` | JSON/MD report |
| `telemetry` | latency, token, cost, cache hit | `config/rag_telemetry.jsonl` | aggregated stats |

## Graph RAG Advanced Evaluation Candidates

| Method | Focus | Fit for Graph RAG | Suggested Use |
|---|---|---|---|
| ARES | context relevance + faithfulness + answer relevance | High | LLM judge on graph evidence + answer |
| TruLens RAG Triad | context relevance, groundedness, answer relevance | High | triad scoring for graph outputs |
| open-rag-eval / TREC-RAG | retrieval-focused benchmark | Medium | large-scale retrieval comparison |
| UAEval4RAG | unanswerable detection | High | graph coverage gaps / refusal |
| RGB benchmark | robustness & refusal | High | stress graph retrieval and reasoning |
| QAFactEval | factual consistency | Medium | answer-vs-evidence alignment |
| LettuceDetect | hallucination detection | Medium | detect unsupported claims |

## Graph-Specific Metrics to Add

| Metric | Description |
|---|---|
| Path hit rate (2-hop/3-hop) | whether expected target path appears |
| Relation type hit rate | whether expected relation types appear |
| Evidence coverage | % of graph edges with `source_file` or evidence |
| Node/edge attribution | whether cited entities/relations are supported by graph evidence |
