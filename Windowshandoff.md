# Windows Handoff for A-Share RAG

This repository currently contains a Mac-oriented RAG stack with a LangGraph entrypoint, a three-way retrieval core, graph-based enrichment, and a large amount of evaluation and research artifacts.

The goal of the Windows copy is not to port the whole repository verbatim. The goal is to preserve the core retrieval and routing logic, then rewrite the OS-specific parts so the A-share version can run cleanly on Windows.

## What this handoff is for

- Keep the core RAG behavior.
- Reuse as much domain-agnostic logic as possible.
- Replace Mac-specific shell and path assumptions.
- Rebuild only the pieces that depend on local storage, database connectivity, or Windows execution behavior.

## Core files to keep

These are the files and folders that matter most for the Windows A-share copy.

- [`rag/agentic_rag_us_stock.py`](./rag/agentic_rag_us_stock.py): main LangGraph agent and primary orchestration entrypoint.
- [`rag/hybrid_retriever_v3.py`](./rag/hybrid_retriever_v3.py): the three-way retrieval core, including vector, FTS/BM25, graph hop, fusion, and rerank flow.
- [`rag/query_router.py`](./rag/query_router.py): query routing and intent-to-path decision layer.
- [`rag/intent_engine.py`](./rag/intent_engine.py): query intent detection and rewrite layer.
- [`rag/global_retriever.py`](./rag/global_retriever.py): topic-level global retrieval path.
- [`rag/embedding_engine.py`](./rag/embedding_engine.py): embedding provider wrapper and embedding cache logic.
- [`rag/llm_factory.py`](./rag/llm_factory.py): primary LLM construction helper.
- [`rag/providers.py`](./rag/providers.py): provider selection and runtime switch layer.
- [`rag/retrievers.py`](./rag/retrievers.py): helper entrypoint for hybrid retriever initialization and wrappers.
- [`rag/graph_feature_injector.py`](./rag/graph_feature_injector.py): graph-based feature enrichment layer.
- [`dynamic_topology.py`](./dynamic_topology.py): dynamic entity/relationship expansion logic.
- [`langgraph.json`](./langgraph.json): LangGraph graph registration file.
- [`config/`](./config): business configuration, entity registry, intent training data, classifier artifacts, and routing rules.
- [`documents/`](./documents): source corpus, but only the A-share corpus should be copied into the Windows version.
- [`scripts/`](./scripts): ingestion, training, sync, and validation helpers.
- [`scripts/Windows/`](./scripts/Windows): Windows-side evaluation bundle workflow if you want to keep offline scoring on Windows.
- [`requirements.txt`](./requirements.txt): baseline dependency list.
- [`requirements_nvidia.txt`](./requirements_nvidia.txt): optional NVIDIA provider dependencies if the Windows stack uses them.
- [`.env.example`](./.env.example) and [`.env.template`](./.env.template): environment variable template sources.

## Tech Stack

- Python 3.11+.
- LangGraph for graph orchestration.
- LangChain for prompt, tool, document, and embedding abstractions.
- PostgreSQL / PGVector for primary vector storage.
- SQLite / FTS5 for local text retrieval support.
- Neo4j for graph traversal, entity relation expansion, and topic/community retrieval.
- FlashRank or LLM-based reranking.
- DeepSeek via `langchain_openai` as the default chat model path.
- NVIDIA embeddings as the default embedding provider, with a custom provider fallback path.
- RAGAS for evaluation workflows.
- `requests`, `SQLAlchemy`, `python-dotenv`, `rich`, and `numpy` as supporting runtime libraries.

## Key Dependencies

The exact dependency list lives in [`requirements.txt`](./requirements.txt). The main runtime groups are:

- Graph and LLM stack: `langgraph`, `langchain`, `langchain-core`, `langchain-openai`, `langchain-postgres`, `langchain-community`.
- Retrieval and ranking: `FlashRank`, `nltk`-style text tooling, `rank-bm25` or equivalent BM25 support, `sentence-transformers` when used for scoring.
- Database and storage: `SQLAlchemy`, `psycopg`, `asyncpg`, `sqlite3` from the standard library, and `neo4j`.
- Embeddings: `langchain-nvidia-ai-endpoints` when using the NVIDIA provider.
- Evaluation and reporting: `ragas`, `datasets`, `rich`.
- Parsing and utilities: `python-dotenv`, `requests`, `numpy`, `pandas`-style data handling where needed.

## Core Workflow

1. Load environment variables from `.env`.
2. Build the LLM and embedding providers.
3. Initialize the hybrid retriever and optional global retriever.
4. Use the intent engine and query router to classify the question.
5. Route to the local factual path, graph path, or global thematic path.
6. Retrieve and fuse candidates from vector, BM25/FTS, and graph sources.
7. Apply reranking and answer grading.
8. Emit the final answer and telemetry.
9. For ingestion, run the document loaders, metadata extraction, graph sync, and embedding/index rebuild scripts before query time.

## Files that should be rewritten for Windows

These are not just copied. They need Windows-specific treatment, path cleanup, or replacement of shell behavior.

- [`scripts/start_langgraph_and_test.sh`](./scripts/start_langgraph_and_test.sh): shell startup script, Mac-oriented, should be rewritten as PowerShell or batch.
- Anything in [`scripts/Windows/`](./scripts/Windows) that shells out to Mac assumptions or uses Unix-only path handling.
- Any script that hardcodes `/Users/phoebewong/...`, `bash`, `chmod`, `pkill`, `sed`, `awk`, or similar Unix tools.
- Any ingestion script that assumes macOS file paths or local directory layout from this repo.
- Any code that expects a local SQLite/PG/Neo4j instance at Mac-specific paths or service names without Windows configuration.
- Any notebook or script that uses file paths with forward-slash assumptions but is tied to local execution, especially around document ingestion and evaluation.

## Files that are likely reusable with minimal change

These usually do not need a Windows rewrite unless they contain hardcoded paths.

- [`rag/llm_factory.py`](./rag/llm_factory.py): provider logic is OS-neutral.
- [`rag/embedding_engine.py`](./rag/embedding_engine.py): mostly reusable unless the backend itself changes.
- [`rag/query_router.py`](./rag/query_router.py): logic should be portable.
- [`rag/intent_engine.py`](./rag/intent_engine.py): logic should be portable.
- [`rag/global_retriever.py`](./rag/global_retriever.py): portable if Neo4j and embedding setup are available on Windows.
- [`rag/hybrid_retriever_v3.py`](./rag/hybrid_retriever_v3.py): portable in logic, but its DB and local-index assumptions need validation on Windows.
- [`config/`](./config): the structure is reusable, but the A-share content will need replacement.

## Files and folders that are not useful for the Windows A-share copy

These are safe to ignore for the first Windows port unless you explicitly need them for regression comparison or documentation.

- `test_outputs/`: historical evaluation outputs, not required to run the Windows system.
- `agent_harness.db`: local runtime artifact, not a source dependency.
- `sync_state.json`: runtime state artifact, not a source dependency.
- `user_memory.json`: runtime state artifact, not a source dependency.
- Most phase summary and handoff documents such as `PHASE*.md`, `HANDOFF_*.md`, `DEVELOPMENT_LOG.md`, and similar narrative notes.
- Most notebook files in `techniques/` unless you are reproducing a specific preprocessing or retrieval experiment.
- Most one-off debugging and repair scripts in `scripts/` that exist only for a specific historical repair run.

## What the Windows copy must own itself

The Windows version should not depend on the Mac working tree for these responsibilities.

- Local corpus location and corpus ingestion.
- Windows-safe environment bootstrap.
- Database connection strings and service hostnames for Windows deployment.
- Evaluation bundle export, validation, and scoring.
- Any path conversion or file discovery logic.
- Any startup workflow currently implemented as a Unix shell script.

## What must be rebuilt for A-share

The current stock-specific code is US-stock oriented. The A-share copy should replace the business domain layer, not only the document corpus.

- Ticker/entity registry for A-share names and aliases.
- Intent training data for A-share language patterns.
- Query routing rules for A-share research language.
- Graph/entity expansion rules for A-share companies, industries, and supply chains.
- Retrieval tuning data for A-share terminology, abbreviations, and report styles.
- Test questions and acceptance cases for A-share analysts.

## Practical migration order

1. Copy the core `rag/` modules.
2. Copy `config/` and replace the US-stock business data with A-share data.
3. Copy the LangGraph registration and point it at a new A-share graph entry.
4. Copy only the ingestion and evaluation scripts that are still useful.
5. Replace shell-based startup scripts with Windows-native launch scripts.
6. Replace all hardcoded Mac paths and any Unix-only command usage.
7. Populate `documents/` with A-share source material.
8. Re-run classification, routing, and retrieval validation on the Windows stack.

## Recommended first edits after the copy

- Rename the main graph entry from the US-stock specific name to an A-share name.
- Replace any remaining US-stock labels, comments, and prompt text.
- Search the new tree for `/Users/phoebewong`, `bash`, `chmod`, `pkill`, and other Unix-only assumptions.
- Verify that the Windows machine can resolve all required providers and services.
- Replace any local data directory assumptions with Windows-safe config values.

## Short conclusion

For the Windows A-share version, the minimum valuable copy is `rag/`, `config/`, `langgraph.json`, the relevant ingestion and validation scripts, and the A-share corpus itself. The startup scripts and any shell-based workflow must be rewritten. Historical reports, old tests, and phase notes are mostly optional and can be left behind unless you need them for comparison.
