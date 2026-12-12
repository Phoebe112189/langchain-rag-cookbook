```mermaid
flowchart LR
  %% =========================
  %% 在线：Agentic RAG（rag/agentic_rag_us_stock.py）
  %% =========================
  subgraph ONLINE["在线问答链路（Active）"]
    UI["app.py (Streamlit UI)"] -->|import graph & stream| AG["rag/agentic_rag_us_stock.py (LangGraph graph)"]

    AG --> IE["rag/intent_engine.py (IntentEngine + user_memory.json)"]
    AG -->|ToolNode| HT["rag/retrievers.py (HybridRetriever 单例/Tool)"]
    AG --> LLM["ChatOpenAI (DeepSeek/OpenAI)"]
    AG --> ENT["config/master_entities.json (entity_lookup/regex)"]

    HT --> EMB["NVIDIAEmbeddings (nv-embedqa-e5-v5)"]
    HT --> PGV["PGVector (langchain_postgres 或 community)"]
    HT --> SQLA["SQLAlchemy engine + psycopg/psycopg2"]
    HT --> RER["FlashRank / LLM Rerank（备选）"]

    PGV --> PG["PostgreSQL (langchain_pg_embedding + cmetadata)"]
    SQLA --> PG
  end

  %% =========================
  %% 离线：MinerU 产物 → 双库同步（scripts/unified_data_harvester.py）
  %% =========================
  subgraph OFFLINE_HARV["离线数据收割（Active）"]
    MINERU["MinerU 输出\n(推定产物)"] --> MD["documents/original_md/*.md"]
    MINERU --> JN["documents/processed_metadata/*.json\n(entities/relations/status)"]

    JN -->|按文件名模糊匹配| HARV["scripts/unified_data_harvester.py"]
    MD -->|按文件名模糊匹配| HARV

    HARV -->|UnstructuredMarkdownLoader + Splitter| VECINGEST["PGVector.add_documents(chunks)"]
    VECINGEST --> PG

    HARV -->|UPDATE langchain_pg_embedding.cmetadata\nentities/relations/source_path| PG

    HARV -->|MERGE Entity(name,type)\nMERGE (s)-[REL]->(t)| NEO["Neo4j (GraphDatabase)"]

    %% 重要：该脚本不写入 SQLite 身份库
    HARV -. "不涉及/不写入" .-> SQLITE["SQLite entity_identity.db (RecordManager)\n【未被 unified_data_harvester 使用】"]
  end

  %% =========================
  %% 离线：身份库 + 增量同步到 Neo4j（Active，补全 SQLite 归属）
  %% =========================
  subgraph OFFLINE_ID["离线身份与图谱增量（Active）"]
    REVIEW["entity_review_list.md"] --> INC["incremental_sync.py (IncrementalSyncScheduler)"]
    INC --> RM["record_manager.py (RecordManager: EID 仲裁 + LLM JSON Mode)"]
    RM --> SQLITE
    INC --> TOPO["dynamic_topology.py (TopologyEngine: core_templates + 增量写图)"]
    TOPO --> NEO
  end
```

