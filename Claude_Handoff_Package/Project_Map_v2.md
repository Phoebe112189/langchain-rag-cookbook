# Project Map v2 — Phase 4 升级后项目核心快照

> 生成于 Phase 4 完成之后，供 Claude Project / LangSmith 评估 作为上下文。  
> 原快照保留为 `Project_Map.md` 作回滚参考。排除：venv、`__pycache__`、.git。

---

## 1. 项目概览

本仓库为「投研 RAG + PGVector + Neo4j 知识图谱 + 全局检索」综合项目，内含独立子项目 `docetl/`（DocETL）。

### 核心数据存储

| 存储 | 用途 |
|------|------|
| **PostgreSQL + pgvector** | 向量检索（`PGVector` / `langchain_postgres`） |
| **Neo4j** | 知识图谱：Entity、TopicCluster、REPRESENTS、COST_BENEFIT 等 |
| **SQLite** | 实体身份仲裁 / 全局 EID（`entity_identity.db`，`RecordManager`） |

### 主要入口（Phase 4 后）

| 入口 | 路径 | 说明 |
|------|------|------|
| **全局检索演示** | `demo_global_search.py` | GlobalRetriever 演示，TopicCluster 级报告 |
| **在线交互 UI** | `app.py` | Streamlit → `rag/agentic_rag_us_stock.py` 的 graph |
| **离线同步 CLI** | `main.py` | migrate → apply topology → incremental sync → verify |
| **Phase 4 验证** | `verify_phase4.py` | 社区检测 + TopicCluster + GlobalRetriever 三步验证 |

---

## 2. 目录结构（关键路径）

```
langchain-rag-cookbook/
  app.py                    # Streamlit UI，调用 Agentic RAG 图
  main.py                   # CLI：迁移/拓扑/增量同步/验证
  demo_global_search.py     # 【Phase 4】全局检索演示入口
  verify_phase4.py          # 【Phase 4】三步验证脚本
  align.cypher               # 黄金映射与核心关系模板
  config/master_entities.json
  record_manager.py          # EID 仲裁（SQLite + LLM）
  migrate_align_to_db.py
  incremental_sync.py
  dynamic_topology.py        # TopologyEngine：RelationType / KnowledgeDepth / 关系抽取

  rag/                       # 【核心】RAG 与检索逻辑
    global_retriever.py      # 【Phase 4】全局检索器（TopicCluster 匹配 + 报告合成）
    hybrid_retriever_v3.py   # 【Phase 3】三路混合：Vector + FTS5 + Graph Hop + 时间衰减
    retrievers.py            # HybridRetriever（Vector+BM25+RRF+Rerank），供 agentic 使用
    intent_engine.py         # Intent Engine：意图识别、改写、缓存、指代解析（DeepSeek JSON）
    intent_engine_integration_example.py  # Intent 与 graph 集成示例
    agentic_rag_us_stock.py  # LangGraph：intent → retriever(tool) → respond
    naive_rag.py             # 简化示例（PGVector + LangGraph）
    ingestion_financial.py   # 向量入库（本地 documents）
    ingestion_graph.py       # 图入库示例
    备份/                    # 旧版 agentic_rag / ingestion 等

  scripts/                   # 离线脚本与评估
    graph_community_detection.py   # 【Phase 4 Step 1】社区检测（Leiden），回填 community_id
    generate_topic_clusters.py     # 【Phase 4 Step 2】TopicCluster 摘要 + REPRESENTS
    temp_fix_deduplicate_clusters_once.py  # TopicCluster 去重维护
    auto_eval_system.py      # 自动评测（RAGAS + DeepSeek）
    rag_quality_check.py     # RAG 质量检查
    quick_test_eval.py
    run_regression_test.py
    test_rag_logic.py
    test_high_difficulty_queries.py
    sync_to_graph.py
    init_neo4j.py
    create_neo4j_constraints.cypher
    NEO4J_SETUP_GUIDE.md
    README_AUTO_EVAL.md
    README_QUALITY_CHECK.md
    阶段4最终执行.md
    阶段4第二部分执行.md

  docetl/                    # 子项目 DocETL（略）
  documents/                  # 研报 md/json
  techniques/                  # 研究 Notebook
  tests/ & test_*.py          # 测试
```

---

## 3. rag/ 下最新逻辑摘要

| 模块 | 文件 | 职责 |
|------|------|------|
| **全局检索** | `global_retriever.py` | TopicCluster 向量匹配 → 社区摘要 → 时效性穿透（HybridRetrieverV3）→ LLM 报告合成 |
| **本地混合检索** | `hybrid_retriever_v3.py` | Vector + FTS5 NEAR + Graph Hop COST_BENEFIT → RRF → 时间衰减 → FlashRank |
| **Agent 检索** | `retrievers.py` | HybridRetriever / multi_query，供 `agentic_rag_us_stock.py` 的 tool 调用 |
| **意图与改写** | `intent_engine.py` | contextual_rewrite → vague/complex/specific → multi_query / decomposition / step_back |

---

## 4. scripts/ 下评估与 Phase 4 脚本摘要

| 类型 | 脚本 | 说明 |
|------|------|------|
| **Phase 4 流水线** | `graph_community_detection.py` | Neo4j GDS Leiden → Entity.community_id |
| | `generate_topic_clusters.py` | 大社区 → Top 关系 → LLM 摘要 → TopicCluster 节点 + REPRESENTS |
| **评估** | `auto_eval_system.py` | RAGAS + DeepSeek 评估员 |
| | `rag_quality_check.py` | RAG 质量检查 |
| | `quick_test_eval.py` | 快速评测 |
| | `run_regression_test.py` | 回归测试 |
| **运维** | `temp_fix_deduplicate_clusters_once.py` | TopicCluster 重复节点去重 |
| | `sync_to_graph.py` | 元数据/关系同步到 Neo4j |

---

## 5. 文档与报告（Phase 4）

- `PHASE4_COMPLETION_REPORT.md` — Phase 4 完成报告  
- `global_report_basic.md` / `global_report_time_sensitive.md` — 演示生成的报告  
- `community_detection_report.json` / `topic_clusters_report.json` — 社区与主题摘要数据  

---

*本快照仅读自代码库与目录，未修改任何 .py。*
