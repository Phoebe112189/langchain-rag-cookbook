# Eval Fix Log (2026-03-04)

## User-requested follow-ups

### 1) Can Supabase MCP + .env APIs solve unfinished DB checks?
Yes for DB-side checks: completed via Supabase MCP SQL.

MCP results from `langchain_pg_embedding`:
- total rows: 12546
- vector dimension: 1024
- source coverage: 12546/12546
- load_time coverage: 11455/12546
- source_path coverage: 12546/12546
- entities coverage: 12053/12546
- relations coverage: 12053/12546
- ticker coverage: 62/12546
- publish_date_iso coverage: 0/12546
- observation_time coverage: 0/12546
- knowledge_depth coverage: 0/12546

Conclusion: MCP can replace local psycopg2 checks when local network cannot reach Supabase host.

### 2) Issue #2/#3 script fixes
Applied fixes:
- `scripts/quick_test_eval.py`
  - made `ragas/datasets` optional (no hard fail)
  - DeepSeek model now uses `.env` key `DEEPSEEK_MODEL` (default `deepseek-chat`)
- `scripts/auto_eval_system.py`
  - removed import-time hard exit when `ragas` missing
  - added runtime fallback mode without RAGAS (entity metric + baseline placeholders)
  - moved vector store/embedding to runtime init (no import-time DB hard crash)
  - removed unused imports requiring missing top-level `langchain`
  - DeepSeek model now uses `.env` key `DEEPSEEK_MODEL`

Current blockers still external:
- local shell DNS/network cannot reach Supabase host and DeepSeek endpoint consistently
- cannot pip install `ragas` due package index network failure

### 3) LLM connectivity via .env DeepSeek
Code path now explicitly reads:
- `DEEPSEEK_API_KEY`
- `DEEPSEEK_BASE_URL`
- `DEEPSEEK_MODEL`

### 4) "Can you start service?"
- Added `langgraph.json` to enable LangGraph CLI startup.
- Service can start via `./venv/bin/langgraph dev --port 2024 --no-browser`.
- Current high-difficulty test script still reports connection failure in this execution environment due localhost/process context isolation; server logs confirm requests can run and complete when submitted in server context.
