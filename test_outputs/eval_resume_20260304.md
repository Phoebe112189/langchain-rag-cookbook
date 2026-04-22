# Evaluation Resume Report (2026-03-04)

## Scope
Resume staged evaluations that were previously blocked due to missing data.

## Executed

### 1) Query Router offline evaluation
- Command: `python3 scripts/evaluate_query_router.py --output test_outputs/query_router_eval_report_20260304.json`
- Result:
  - Primary Accuracy: 100.0% (12/12)
  - Entity Recall: 100.0% (8/8)
  - Pass Primary >= 90%: True
  - Pass Entity Recall >= 85%: True

### 2) Query Router unit tests
- Command: `python3 scripts/run_query_router_unit_tests.py`
- Result: 24 passed, 0 failed

### 3) Local metadata quality profiling (offline)
- Command: local python profiling on `documents/processed_metadata/**/metadata.json`
- Dataset snapshot:
  - processed_metadata json files: 1192
  - shard metadata files: 756
- Coverage:
  - status/doc_id/content_hash/doc_type/knowledge_depth/quality_score/quality_action: 100%
  - primary_ticker: 92.6%
  - publish_date_iso: 85.6%
  - observation_time: 85.6%
  - source: 60.8%
- quality_action distribution:
  - pass: 659
  - block: 94
  - trash: 3
- Top quality flags:
  - missing_source: 296
  - missing_observation_time: 109
  - missing_tickers: 56

## Blocked (environment, not data)

### A) RAG quality check against PGVector
- Command: `python3 scripts/rag_quality_check.py`
- Blocker: DB host resolution failed for Supabase endpoint.

### B) Auto-eval pipeline (RAGAS)
- Command: `python3 scripts/auto_eval_system.py`
- Blocker: missing dependency `ragas` + `datasets`.

### C) Quick eval smoke test
- Command: `python3 scripts/quick_test_eval.py`
- Blockers:
  - missing dependency `ragas`
  - DB host resolution failed
  - LLM endpoint connection error

### D) High difficulty end-to-end queries
- Command: `python3 scripts/test_high_difficulty_queries.py`
- Blocker: LangGraph service not running at `http://127.0.0.1:2024`.

## Conclusion
- Data-side offline checks and router-layer evaluations are completed successfully.
- Remaining blocked items require runtime connectivity/dependencies/services, not additional data ingestion.
