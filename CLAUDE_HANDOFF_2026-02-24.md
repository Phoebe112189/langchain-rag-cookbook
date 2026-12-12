# LangChain RAG Cookbook Handoff (for Claude)

## 0) Context
- Project: `langchain-rag-cookbook`
- Handoff date: 2026-02-24
- Stage: Core build completed, entering training/tuning stage
- Domain: US equity research RAG (Chinese + English mixed corpora)

## 1) What is already implemented

### 1.1 Data and ingestion pipeline
- MinerU-converted Markdown + manual/auto metadata JSON are used as source assets.
- Incremental metadata sync to PGVector is implemented in `scripts/sync_manual_metadata.py`.
- Full data orchestrator exists in `scripts/unified_data_harvester.py`:
  - Markdown chunking + embedding
  - metadata sync to PGVector (`cmetadata` JSONB)
  - Neo4j entity/relation sync with identity closure (`RecordManager`)
  - optional HyperEdge extraction path

### 1.2 Retrieval stack
- Local retrieval:
  - `rag/retrievers.py`: Vector + BM25 + RRF + rerank (FlashRank/LLM fallback)
  - `rag/hybrid_retriever_v3.py`: Vector + FTS5 causal near-search + Neo4j graph-hop + adaptive temporal decay
- Global retrieval:
  - `rag/global_retriever.py`: TopicCluster-level retrieval from Neo4j, optional time-sensitive refresh through HybridRetrieverV3

### 1.3 Agentic orchestration
- Main graph flow in `rag/agentic_rag_us_stock.py`.
- Query Router decoupled into independent decision layer in `rag/query_router.py`:
  - contract: `primary_path`, `weights`, `path_params`, `fallback_plan`, `confidence`, `trace_id`
  - compatibility route target: `global | local | cache`
  - canary/shadow-friendly fields included
- Cascading probes in `rag/router_probes.py`:
  - Layer1 `AtomicProbe` (entities, IDs, hard hints)
  - Layer2 `SemanticProbe` (FastText optional)
  - Layer3 `CognitiveProbe` (LLM decomposition, conditional)

### 1.4 Intent engine and memory
- `rag/intent_engine.py` supports:
  - intent classification
  - query rewrite (multi-query / decomposition / step-back)
  - pronoun/context rewrite
  - user memory cache (`user_memory.json`) with freshness/confidence gating

### 1.5 Graph evolution (Phase 4.5)
- HyperEdge architecture implemented (docs + scripts):
  - `config/master_entities2.py`
  - `scripts/hyperedge_extractor.py`
- Goal is to fold multi-evidence facts by `(eid, slot, period)` and preserve evidence traceability.

### 1.6 UI and operational scripts
- Streamlit app in `app.py` using `graph.stream(...)`.
- Router eval scripts:
  - `scripts/run_query_router_unit_tests.py`
  - `scripts/evaluate_query_router.py`
- Intent classifier training script:
  - `scripts/train_intent_classifier.py`

## 2) Current architecture (as-is)

```text
Documents/JSON
  -> unified_data_harvester / sync_manual_metadata
  -> PGVector (langchain_pg_embedding + cmetadata)
  -> Neo4j (Entity/Relation/TopicCluster/HyperEdge)

User Query
  -> IntentEngine (rewrite/cache/intent)
  -> QueryRouter (rules + classifier + probes + weight fusion)
     -> Global path: GlobalRetriever (TopicCluster synthesis + optional freshness drill-down)
     -> Local path: HybridRetriever / HybridRetrieverV3
  -> LLM synthesis response
  -> Streamlit display + context trace
```

## 3) Verified status and acceptance signals
- Query Router acceptance doc exists: `QUERY_ROUTER_ACCEPTANCE.md`.
- Latest eval artifact (`test_outputs/query_router_eval_report.json`) shows:
  - Primary Accuracy: 100.0% (12/12)
  - Entity Recall: 100.0% (8/8)
- Older snapshots (`step2/step3`) still show Entity Recall 87.5%, so report history is non-uniform.

## 4) Important gaps / risks to address next
1. Documentation drift:
   - Root `README.md` still reflects notebook-cookbook era and references outdated files.
2. Evaluation scope is still narrow:
   - Router golden set is small (12 queries), easy to overfit.
   - End-to-end answer quality/groundedness benchmarks are not yet robustly tracked.
3. Data quality bottleneck:
   - metadata JSON quality and entity/relation consistency remain primary noise source.
4. Freshness/time-grounding:
   - time-sensitive retrieval exists, but temporal truth and citation discipline need stronger gates.
5. HyperEdge production hardening:
   - architecture implemented, but requires stronger quality gates + schema/versioning discipline.

## 5) Recommended next phase (training-focused roadmap)

### P0 (first)
1. Build a real evaluation/training set (not only router routing labels):
   - ~150-300 domain queries, tagged by intent and difficulty
   - include expected evidence snippets and answer rubric
2. Add offline regression harness for end-to-end quality:
   - factuality, groundedness, citation coverage, temporal correctness
3. Freeze a baseline config and run weekly comparable benchmarks.

### P1
1. Train/tune semantic intent classifier with richer data and hard negatives.
2. Add confidence calibration and abstention thresholds in router decisions.
3. Expand entity alias normalization (CN/EN ticker/name variants).

### P2
1. Strengthen retrieval quality controls:
   - dedup, diversity constraints, source freshness filters, metadata validity checks
2. Introduce answer-side guardrails:
   - require evidence-backed claims for numeric/forecast statements
   - force explicit uncertainty when evidence is weak

### P3
1. HyperEdge quality pipeline:
   - extraction precision audit
   - slot-level schema validation
   - evidence conflict resolution policy
2. Build observability dashboards (hit rates, fallback rates, stale-source rates).

## 6) Suggested immediate tasks for Claude
1. Create a `docs/CURRENT_ARCHITECTURE.md` and replace stale README pointers.
2. Design and implement an end-to-end `rag_eval_v2` pipeline (dataset + scorer + report JSON).
3. Expand router/e2e golden sets and add CI-friendly regression entrypoints.
4. Propose calibrated thresholds for routing and answer abstention.

## 7) Key files to start from
- `rag/agentic_rag_us_stock.py`
- `rag/query_router.py`
- `rag/router_probes.py`
- `rag/retrievers.py`
- `rag/hybrid_retriever_v3.py`
- `rag/global_retriever.py`
- `rag/intent_engine.py`
- `scripts/evaluate_query_router.py`
- `scripts/train_intent_classifier.py`
- `scripts/unified_data_harvester.py`
- `scripts/sync_manual_metadata.py`

