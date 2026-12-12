## 项目概览

本仓库是一个“投研 RAG + 向量库 + 知识图谱 + 增量同步”的综合项目，并内嵌了一个独立的 `docetl/` 子项目（DocETL：LLM 驱动的 ETL/低代码流水线 + Web UI + FastAPI 服务）。

### 核心数据存储

- **PostgreSQL + pgvector**：向量检索（`PGVector`/`langchain_postgres`）。
- **Neo4j**：知识图谱实体与关系（`GraphDatabase` 驱动）。
- **SQLite**：实体身份仲裁/全局 EID（`entity_identity.db`，由 `RecordManager` 管理）。

### 主要入口

- **在线交互（UI）**：`app.py`（Streamlit 前端）→ 调用 `rag/agentic_rag_us_stock.py` 的 `graph`。
- **离线同步（CLI）**：`main.py`（migrate → apply core topology → incremental sync → verify）。
- **离线数据管道（脚本）**：`scripts/unified_data_harvester.py`（MD 向量化 + JSON 元数据同步 + Neo4j 同步）。
- **DocETL（子项目）**：
  - 后端：`docetl/server/app/main.py`（FastAPI）
  - 前端：`docetl/website/`（Next.js）
  - 运行库：`docetl/docetl/`（DocETL Python 包）

---

## 目录结构（高层扫描）

> 说明：`documents/` 与 `docetl/` 子树文件数量很大，此处只列出关键路径与结构层级。

```text
langchain-rag-cookbook/
  app.py                         # Streamlit UI：调用 Agentic RAG 图
  main.py                        # CLI：迁移/应用核心拓扑/增量同步/验证
  align.cypher                   # “黄金映射”与核心关系模板来源
  config/master_entities.json    # 监控公司/别名等基础实体配置

  record_manager.py              # EID 仲裁层（SQLite + LLM 分配）
  migrate_align_to_db.py         # 从 align.cypher 导入黄金映射到 SQLite
  incremental_sync.py            # entity_review_list.md → RecordManager → Neo4j
  dynamic_topology.py            # TopologyEngine：核心模板 + 关系抽取/增量更新
  entity_review_list.md          # 待审查实体清单（Markdown 表格）

  rag/                           # 在线 RAG 逻辑
    agentic_rag_us_stock.py      # LangGraph：intent → retriever(tool) → respond
    retrievers.py                # HybridRetriever：Vector + BM25 + RRF + Rerank
    intent_engine.py             # IntentEngine：改写/缓存/指代解析（DeepSeek JSON mode）
    naive_rag.py                 # 简化版示例（PGVector + LangGraph）
    ingestion_financial.py       # 向量入库（本地 documents）示例
    ingestion_graph.py           # 图入库伪代码/示例

  scripts/                       # 离线脚本与运维工具
    unified_data_harvester.py    # MD → PGVector + JSON → Neo4j（双库同步）
    sync_to_graph.py             # 元数据/关系同步到 Neo4j
    extract_entities_for_review.py # 生成 entity_review_list.md
    auto_eval_system.py          # 自动评测/测试集生成
    rag_quality_check.py         # RAG 质量检查

  docetl/                        # 子项目：DocETL（Python + FastAPI + Next.js）
    docetl/                      # Python 包实现（operations/runner/optimizers/...）
    server/                      # FastAPI 服务
    website/                     # Next.js UI

  documents/                     # 文档与元数据（研报 md/json）
  techniques/                    # 研究/实验 Notebook（chunking/embedding/retriever/...）
  tests/ & test_*.py             # 测试与基准
```

---

## 核心模块（按职责划分）

> 下面用“模块名（你提到的 Retriever / Triple_Extractor / Database_Logic 等）”对齐本仓库实际文件。

### 1) Retriever（检索模块）

- **核心实现**：`rag/retrievers.py`
- **职责**：
  - 向量检索：`PGVector` + `NVIDIAEmbeddings`
  - 关键词检索：PostgreSQL FTS（优先）或本地 `rank_bm25`
  - 融合：RRF（Reciprocal Rank Fusion）
  - 精排：`FlashRank`（优先）或 LLM rerank（备选）
- **被调用方**：`rag/agentic_rag_us_stock.py`（LangGraph tool）、`rag/naive_rag.py`（简化版 tool）

### 2) Intent Engine（查询改写/缓存模块）

- **核心实现**：`rag/intent_engine.py`
- **职责**：
  - 识别意图类型（vague vs complex 等）并选择策略（multi-query / decomposition / step-back）
  - 记忆缓存：`user_memory.json`
  - DeepSeek JSON Mode 解析与容错（`response_format={"type":"json_object"}`）
- **被调用方**：`rag/agentic_rag_us_stock.py`

### 3) Triple_Extractor（关系/三元组抽取模块）

- **核心实现**：`dynamic_topology.py` 的 `TopologyEngine.extract_relationships_from_text()`
- **职责**：
  - 基于文本抽取关系候选（`RelationshipCandidate`：source_eid/target_eid/type/confidence/evidence）
  - 将候选增量写入 Neo4j（`incremental_update`）
  - 内置核心拓扑模板（`core_templates`）

### 4) Database_Logic（数据库逻辑：向量库/图数据库/身份库）

- **向量库（PostgreSQL + PGVector）**
  - 在线：`rag/retrievers.py`、`rag/agentic_rag_us_stock.py`、`rag/naive_rag.py`
  - 离线：`scripts/unified_data_harvester.py`、`rag/ingestion_financial.py`
- **图数据库（Neo4j）**
  - 核心拓扑：`dynamic_topology.py` 的 `apply_core_topology()`
  - 元数据同步：`scripts/unified_data_harvester.py` / `scripts/sync_to_graph.py`
- **身份库（SQLite）**
  - `record_manager.py`：实体注册、EID 分配、冲突处理
  - `migrate_align_to_db.py`：从 `align.cypher` 导入黄金映射

### 5) Incremental_Sync（增量同步模块）

- **核心实现**：`incremental_sync.py`
- **职责**：
  - 解析 `entity_review_list.md`（Markdown 表格）
  - 计算 hash 与保存 `sync_state.json`
  - 调用 `RecordManager` 注册实体
  - 生成并执行 Neo4j Cypher（含 `source_file` 标注）
  -（可选）实体去重：先查 Neo4j 相似实体，再用 DeepSeek 判断“是否同一金融实体”

### 6) Orchestration / Entry（编排入口）

- **CLI 编排**：`main.py`
  - `migrate_align_to_db.py` → `dynamic_topology.py.apply_core_topology()` → `incremental_sync.py.run_incremental_sync()` → `verify`
- **UI 编排**：`app.py`
  - 通过 LangGraph `graph.stream()` 运行 `rag/agentic_rag_us_stock.py` 的流程

### 7) DocETL（子项目模块）

- **Python 包**：`docetl/docetl/`（operations/optimizers/runner/dataset/...）
- **API 服务**：`docetl/server/app/main.py`（FastAPI；路由 `routes/convert.py`/`pipeline.py`/`filesystem.py`）
- **Web UI**：`docetl/website/`（Next.js + React；与后端 API 交互）

---

## 模块调用关系图（Mermaid）

### 1) 全局系统视图（在线 + 离线）

```mermaid
flowchart LR
  subgraph Online["在线问答（RAG）"]
    UI["app.py (Streamlit UI)"] -->|import graph| RAG["rag/agentic_rag_us_stock.py (LangGraph)"]
    RAG --> IE["rag/intent_engine.py (IntentEngine)"]
    RAG -->|ToolNode| RET["rag/retrievers.py (HybridRetriever)"]
    RAG --> LLM["ChatOpenAI: DeepSeek/OpenAI"]
    RET --> VEC["PostgreSQL + pgvector (PGVector)"]
    RET --> RERANK["FlashRank / LLM rerank"]
  end

  subgraph Offline["离线同步（身份库 + 图谱 + 向量库）"]
    CY["align.cypher"] --> MIG["migrate_align_to_db.py (AlignCypherMigrator)"]
    MIG --> RM["record_manager.py (SQLite entity_identity.db)"]

    REVIEW["entity_review_list.md"] --> INC["incremental_sync.py (IncrementalSyncScheduler)"]
    INC --> RM
    INC --> TOPO["dynamic_topology.py (TopologyEngine)"]
    TOPO --> NEO["Neo4j"]

    DOCS["documents/*.md"] --> HARV["scripts/unified_data_harvester.py"]
    META["documents/processed_metadata/*.json"] --> HARV
    HARV --> VEC
    HARV --> NEO
  end

  subgraph DocETL["DocETL 子项目"]
    WEB["docetl/website (Next.js)"] --> API["docetl/server (FastAPI)"]
    API --> CORE["docetl/docetl (Runner/Operations/Optimizers)"]
  end
```

### 2) Agentic RAG 细化（LangGraph 节点流）

```mermaid
flowchart TB
  START([START]) --> QG["query_gen() / intent_engine.process_query()"]
  QG -->|use_cache| RESP["respond(generate_answer)"]
  QG -->|tools_condition| TOOL["ToolNode(retriever)"]
  TOOL --> RESP
  RESP --> END([END])

  TOOL --> RET["hybrid_retriever / hybrid_multi_query_retriever"]
  RET --> VEC["PGVector.similarity_search"]
  RET --> BM25["Postgres FTS 或 rank_bm25"]
  RET --> FUSION["RRF Fusion"]
  RET --> RERANK["FlashRank / LLM Rerank"]
```

---

## 核心依赖库（版本与用途）

> 统计来源：`requirements.txt`、`requirements_nvidia.txt`、`docetl/pyproject.toml`（DocETL 子项目）。

### 1) Python（主项目）核心依赖（来自 `requirements.txt`）

| 依赖 | 版本 | 关键用途 | 主要出现位置 |
|---|---:|---|---|
| langchain | 0.3.26 | LangChain 核心抽象（Tool/Chain/Doc 等） | `rag/*`, `scripts/*` |
| langchain-openai | 0.3.27 | `ChatOpenAI`（用于 DeepSeek/OpenAI 兼容调用） | `rag/*`, `record_manager.py`, `incremental_sync.py` |
| langgraph | 0.5.1 | LangGraph 编排（StateGraph/ToolNode） | `rag/agentic_rag_us_stock.py`, `rag/naive_rag.py` |
| openai | 1.93.0 | OpenAI Python SDK（LangChain 依赖/兼容层） | 间接使用 |
| SQLAlchemy | 2.0.41 | PostgreSQL 连接池/查询 | `rag/retrievers.py`, `rag/agentic_rag_us_stock.py`, `app.py` |
| psycopg / psycopg-pool | 3.2.9 / 3.2.6 | PostgreSQL 驱动与连接池 | 多处（DB 访问/测试） |
| pgvector | 0.3.6 | pgvector 类型支持 | 向量库相关 |
| langchain-postgres | 0.0.15 | `PGVector`（新版实现） | `rag/agentic_rag_us_stock.py`, `rag/retrievers.py` |
| pydantic | 2.11.7 | 数据模型/校验（含 DocETL、部分工具） | DocETL 与部分脚本 |
| python-dotenv | 1.1.1 | `.env` 环境变量加载 | 全项目 |
| unstructured | 0.18.3 | 文档加载/解析（Markdown 等） | `scripts/unified_data_harvester.py`, ingestion 脚本 |
| langchain-text-splitters | 0.3.8 | 文本切分（chunking） | ingestion/harvester |
| FlashRank | 0.2.10 | 轻量精排 reranker | `rag/retrievers.py` |
| rank-bm25 | 0.2.2 | 本地 BM25 检索 | `rag/retrievers.py` |
| RapidFuzz | 3.13.0 | 模糊匹配/相似度（可用于去重/匹配） | 部分脚本/工具 |
| uvicorn | 0.35.0 | ASGI server（DocETL/服务类脚本） | DocETL/服务启动 |

### 2) NVIDIA Embeddings（来自 `requirements_nvidia.txt`）

| 依赖 | 版本 | 关键用途 | 主要出现位置 |
|---|---:|---|---|
| langchain-nvidia-ai-endpoints | >=0.3.0 | `NVIDIAEmbeddings`（向量化） | `rag/*`, `scripts/unified_data_harvester.py` |

### 3) DocETL 子项目依赖（来自 `docetl/pyproject.toml`）

- **docetl**：`0.2.6`
- **fastapi**：`>=0.115.4`（DocETL API 服务）
- **uvicorn**：`>=0.31.0`（DocETL 后端启动）
- **pydantic**：`>=2.9.2`（DocETL 模型/Schema）
- **litellm**：`>=1.75.4`（多模型路由/适配）
- **rapidfuzz / python-Levenshtein**：相似度计算
- **lancedb**（optional retrieval）：向量检索后端之一

---

## 依赖与工程风险提示（建议）

- **Neo4j Python Driver**：主项目代码大量使用 `neo4j`（例如 `dynamic_topology.py`、`scripts/unified_data_harvester.py`），但 `requirements.txt` 中未显式固定版本。建议补充 `neo4j==<version>` 以便可复现部署。
- **Streamlit**：`app.py` 依赖 `streamlit`，但 `requirements.txt` 中未显式包含。建议补充 `streamlit==<version>`。
- **NVIDIA Embeddings**：已单独放在 `requirements_nvidia.txt`，生产环境需确保该依赖与 `NVIDIA_API_KEY` 同步配置。

