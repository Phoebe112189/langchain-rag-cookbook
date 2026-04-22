# Active Core Logic v2 — 调用链路与 metadata 传递

> Phase 4 升级后：从 demo_global_search 到 GlobalRetriever，再到 HybridRetrieverV3 的调用链及 invoke 时 metadata 传递。  
> 原快照：`Active_Core_Logic.md`。非侵入式，仅文档。

---

## 1. 调用链路总览

```
demo_global_search.py
  └─ GlobalRetriever(enable_time_sensitive_update=True/False)
       ├─ .retrieve(query, top_k_clusters=3)
       │    ├─ search_topic_clusters(query, top_k)     # Neo4j TopicCluster + 向量相似度
       │    ├─ fetch_time_sensitive_updates(cluster, query)  # 可选
       │    │    └─ HybridRetrieverV3().retrieve(entity_query, k=5, ...)
       │    └─ synthesize_global_report(query, clusters, time_sensitive_updates)
       │         └─ self.llm.invoke(prompt)   # DeepSeek 报告生成
       └─ 返回 { query, clusters, time_sensitive_updates, report, metadata }
```

- **GlobalRetriever** 只通过 `rag.global_retriever.GlobalRetriever` 使用，入口为 `demo_global_search.py` 或直接 `from rag.global_retriever import GlobalRetriever`。
- **HybridRetrieverV3** 被 GlobalRetriever 在「时效性穿透」分支里按需实例化并调用 `.retrieve()`，不经过 Intent Engine。
- **Intent Engine** 在 `agentic_rag_us_stock.py` 中用于查询改写与缓存，驱动的是 **retrievers.py** 的 hybrid_retriever / hybrid_multi_query_retriever（Local Search），不是 GlobalRetriever。

---

## 2. demo_global_search.py → GlobalRetriever

- **入口**：`from rag.global_retriever import GlobalRetriever`
- **调用**：
  - `retriever = GlobalRetriever(enable_time_sensitive_update=False)` 或 `True`（可选 `time_window_days=14`）
  - `result = retriever.retrieve(query, top_k_clusters=3)`
- **返回结构**（由调用方读取的 metadata）：
  - `result['metadata']`：`cluster_count`, `total_consensus_points`, `high_sensitivity_count`, `time_sensitive_updates_count`（以及可选 `timestamp`）
  - `result['clusters']`：每项含 `topic`, `match_score`, `time_sensitivity`, `member_count`, `thesis`, `consensus`, `divergence`, `catalysts`, `top_entities`, `community_id`
  - `result['time_sensitive_updates']`：`{ community_id: [Document, ...] }`
  - `result['report']`：Markdown 报告字符串

**metadata 传递（demo → GlobalRetriever）**：  
demo 不向 GlobalRetriever 传入自定义 metadata；仅传 `query` 与 `top_k_clusters`。metadata 完全由 GlobalRetriever 在内部构造并放在返回的 `result['metadata']` 中。

---

## 3. GlobalRetriever 内部 → HybridRetrieverV3（时效性穿透）

- **条件**：`enable_time_sensitive_update=True` 且 cluster `time_sensitivity == "HIGH"`。
- **调用**：  
  `docs = self.hybrid_retriever.retrieve(query=entity_query, k=5, enable_fts5=True, enable_rerank=True)`
- **入参**：  
  - `entity_query`：由社区核心实体（前 3 个）与原始 query 拼接，例如 `"台积电 英伟达 CoWoS 产能瓶颈对 2026 年的影响"`。  
  - 无显式 metadata 传入；HybridRetrieverV3 内部从 PGVector/SQLite/Neo4j 取出的 Document 自带 metadata。
- **GlobalRetriever 对 Document 的使用**：  
  - 仅保留 `doc.metadata.get("knowledge_depth") == "DYNAMIC"` 且 `update_time >= cutoff_timestamp`（最近 `time_window_days`）的文档。  
  - 这些 Document 原样放入 `time_sensitive_updates[community_id]`，并传入 `synthesize_global_report` 的 `time_sensitive_updates`，在 prompt 中以「最近 N 天更新」形式写入上下文。

**metadata 传递（GlobalRetriever ↔ HybridRetrieverV3）**：  
- 流入：无额外 metadata 传入 HybridRetrieverV3。  
- 流出：GlobalRetriever 依赖 Document 的 `metadata["knowledge_depth"]`、`metadata["update_time"]` 做过滤；其余 metadata（如 `retrieval_source`, `eid` 等）未在报告合成中显式使用，但保留在 Document 上供后续扩展。

---

## 4. HybridRetrieverV3.retrieve 的 metadata 行为

- **输入**：`query`, `k`, `enable_fts5`, `enable_graph_hop`, `enable_rerank`, `enable_temporal_decay` 等；无调用方 metadata 注入。
- **内部**：  
  - 三路召回（Vector / FTS5 / Graph Hop）各自返回 `(Document, score)`；Document 的 metadata 由各路子模块填充（见下）。  
  - RRF 融合时写入 `doc.metadata['rrf_sources']`、`doc.metadata['rrf_score']`。  
  - 时间衰减写入 `doc.metadata['decay_factor']`、`doc.metadata['entity_density']`。  
  - 若启用 FlashRank，写入 `doc.metadata['rerank_score']`。
- **输出**：返回 `List[Document]`，每个 Document 的 metadata 可能包含：
  - `retrieval_source`：`'vector'` | `'fts5'` | `'graph_hop'`
  - `observation_time` / `update_time`、`knowledge_depth`（用于时间衰减与 GlobalRetriever 过滤）
  - `eid`、`fts5_eid`、`fts5_rank`、`graph_eid`、`graph_confidence`
  - `rrf_sources`、`rrf_score`、`decay_factor`、`entity_density`、`rerank_score`

**invoke 时的 metadata 传递**：  
- GlobalRetriever 的「invoke」是 `retrieve()`；HybridRetrieverV3 的「invoke」也是 `retrieve()`。  
- 整条链上没有任何一层把「调用方传入的 key-value metadata」向下游传递；metadata 全部在各自组件内部生成并附着在 Document 或返回字典上。

---

## 5. 与 Agentic RAG（Local Search）的区分

- **Local Search**：`agentic_rag_us_stock.py` → `intent_engine.process_query()` → 根据 strategy 使用 `hybrid_retriever` / `hybrid_multi_query_retriever`（来自 `rag/retrievers.py`），走的是 chunk 级检索与 RRF/Rerank，不经过 GlobalRetriever。  
- **Global Search**：`demo_global_search.py` → `GlobalRetriever.retrieve()`，TopicCluster 级 + 可选时效性穿透（内部用 HybridRetrieverV3）。  
- 当前代码中 **Intent Engine 不决定「Global vs Local」**，只决定改写策略（multi_query / decomposition / step_back）；Global 与 Local 由不同入口（demo_global_search vs app.py/agentic）选择。

---

## 6. 小结表

| 环节 | 谁调用谁 | 传入 metadata | 传出 metadata |
|------|----------|---------------|----------------|
| demo → GlobalRetriever | `retrieve(query, top_k_clusters)` | 无 | `result['metadata']` + 每 cluster 字段 |
| GlobalRetriever → HybridRetrieverV3 | `retrieve(entity_query, k=5, ...)` | 无 | Document.metadata（knowledge_depth, update_time 等） |
| HybridRetrieverV3 内部 | 三路召回 → RRF → 衰减 → Rerank | - | 各 Document.metadata 字段见 §4 |

---

*仅基于当前代码库阅读整理，未改动任何 .py。*
