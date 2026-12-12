# User
在运用项目既有的开发基础上，但数据库至少保证不做混淆。思考如何设计一个专门面向交易台的rag。这是gemini的初步plan，你在审阅既有项目工具、/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报中的“TMTB EOD Wrap”、“TMT 交易台”、“美股：开始出现投降260327周报”、“(1) TMTB 早盘综述 - TMT 突破 --- (1) TMTB Morning Wrap - TMT Breakout260327”、“美银：The Flow Show-Long Detroit, short Davos”、“盛警告称，“过度持仓”和“极度看涨情绪”为“头条冲击”临界点铺平了道路”中的文件基础上更新plan。

## Gemini Draft Plan

Project: Trading Desk RAG System (Optimized for Sell-Side Dailies & Market Wraps)

Context: Build a high-precision RAG system for a Trading Desk. Primary sources are sell-side morning wraps, post-market notes, and fund manager surveys. These differ from long-form research and require strict entity isolation during parsing.

Core Constraints:
1. Zero Entity Hallucination.
2. Metadata heavy chunks.
3. Graph-enhanced retrieval.

Execution Plan:
1. Phase 1: Database & schema design.
2. Phase 2: Structural & entity-aware ingestion pipeline.
3. Phase 3: High-precision retrieval strategy.
4. Phase 4: Trading-specific agent workflow.

## Assistant
我先审阅现有代码里的 ingestion、向量库、图谱和检索链路，再抽样阅读你指定的几份交易台/Wrap 文档，基于这些实际约束把 Gemini 的初版方案改成一个能落地到当前项目里的 plan。

## Assistant
现有 chunking 是“按 Markdown header 分 parent，再做语义子块”，检索是三路混合并且已经支持 metadata SQL 过滤。这说明设计重点不该放在“再造一个通用 RAG”，而是要把交易台文档的 section 边界、实体边界、时间边界变成一等公民。

## Assistant
现有项目里已经有一条更接近你目标的资产：`report-metadata-agent` 不只是抽 title/date/ticker，它已经在做 `observation_time`、`doc_type`、`facts_v2/observations_v2`、`section_path` 和规则层关系候选。交易台 RAG 的正确方向应该是复用这条“结构化 truth layer”，而不是只在向量库上补几个字段。

## Assistant
我审阅后的关键发现：
- 现有 chunking 已经支持 header-aware parent/child/sumary。
- 现有混合检索已支持 PGVector + FTS5 + Neo4j。
- 现有 metadata agent 已经能抽 `doc_type / observation_time / tickers / facts_v2 / observations_v2 / section_path`。
- 但它在交易台样本上暴露出两个严重问题：
  - 缺 `*_model.json` 的目录直接失败。
  - 宏观/flow 文档会误打 ticker。
- 多实体 Wrap 也会被强行指定单一主体。
- 有些文档 Markdown 本体已经坏了，不能直接入库。

## Assistant
更新后的设计原则：
1. `langchain_pg_embedding` 继续做检索索引层，不做 source of truth。
2. 新增一层“规范化交易语义层”。
3. 禁止在 multi-entity / macro 文档上写死 `primary_ticker`。
4. 一个 embedding chunk 只能对应一个明确 scope。
5. 低质量文档先 quarantine，不入主检索库。

## Assistant
建议替换后的实施 Plan：

### Phase 0: 先定义“不混淆”的数据库契约
新增 4 组表：
- `trading_documents`
- `trading_sections`
- `trading_events`
- `trading_chunks`

强约束：
- `scope_type=single_ticker` 时，`anchor_tickers` 必须恰好 1 个。
- `source_type in (flow_report, macro_note)` 时，`primary_ticker` 必须为空。
- `multi_ticker_table` 默认不作为生成式回答主证据。
- `ingestion_quality < threshold` 的文档不得进入主 collection。

### Phase 1: 文档分型，不再一刀切
按样本分 4 类：
- `TMTB Morning/EOD Wrap`
- `TMT 交易台 quick hits`
- `Flow Show / 高盛 flow / positioning`
- `抽取损坏文档`

### Phase 2: Ingestion 重构，规则优先，LLM 只补缺
三层：
- Layer A: `folder QA`
- Layer B: `deterministic structural parse`
- Layer C: `fact/event extraction`

### Phase 3: Chunking 改成“scope-safe chunking”
- `ticker note`：一个 `# TICKER:` section 只生成该 ticker 的 chunks
- `market snapshot/table`：单独作为 `table chunk`
- `macro/flow`：按主题 chunk，不绑定 ticker
- `desk quick hits`：按 bullet/list item chunk

### Phase 4: 检索链路改成“query-class first”
问题先路由：
- `Why is WIX down?`
- `Show all BofA / JPM upgrades this week`
- `What changed in memory today?`
- `What are flows saying?`

### Phase 5: 图谱不要只连 Ticker 和 Firm
Neo4j 节点：
- `Document`
- `Section`
- `Event`
- `Ticker`
- `Firm`
- `Theme`
- `MacroFactor`

关系：
- `(Document)-[:HAS_SECTION]->(Section)`
- `(Section)-[:HAS_EVENT]->(Event)`
- `(Event)-[:ABOUT]->(Ticker)`
- `(Event)-[:ISSUED_BY]->(Firm)`
- `(Section)-[:TAGGED_THEME]->(Theme)`
- `(Ticker)-[:IMPACTED_BY]->(MacroFactor)`

### Phase 6: 交易台 agent
先做两个 agent：
- `Catalyst Screener`
- `Desk Recall Agent`

## Assistant
入库前我验证了 UCB bridge 的实现和 session hook 行为。当前 `start` 会写 bootstrap/state，`end` 会发布 single_turn、触发 watcher 并 compact。对本 session 来说，最可靠的做法是把这份 plan 作为独立 markdown transcript 再导入 UCB。

## Assistant
本 session 按 UCB_RUNBOOK_LATEST.md 执行了 UCB bridge 流程，确认应使用 scripts/ucb_session_bridge.py start/end 而不是旧路径。随后审阅了 runbook、sidecar 和 session bridge 实现，定位到本次更新要求是将主线对话历史写入 UCB。接着盘点了仓库内 UCB 相关实现（rag/harness/ucb、scripts/ucb_migrate_legacy.py、scripts/ucb_chat_sidecar.py、scripts/UCB_MIGRATION_GUIDE.md、scripts/UCB_SIDECAR_GUIDE.md），确认 start 会写 bootstrap/state，end 会发布 single_turn、触发 watcher 并 compact。最后把本次主线结论发布到 UCB：本轮任务是按最新 runbook 把该 session 的主线对话历史入库。
