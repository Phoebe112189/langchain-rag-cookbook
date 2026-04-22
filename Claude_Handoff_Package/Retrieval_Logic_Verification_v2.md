# Retrieval Logic Verification v2 — Global / Local 切换与 Cypher 模板

> Phase 4 后：Global Search 与 Local Search 的切换逻辑（Intent Engine）、以及一段真实 Cypher 查询模板。  
> 原快照：`Retrieval_Logic_Verification.md`。非侵入式，仅文档。

---

## 1. Global Search vs Local Search 的切换逻辑

### 1.1 当前架构（无统一“全局/本地”路由）

- **Global Search**：仅由 **demo_global_search.py** 使用；用户运行该脚本并传入 query，直接调用 `GlobalRetriever.retrieve(query, top_k_clusters=...)`，走 TopicCluster 匹配 + 可选时效性穿透 + 报告合成。
- **Local Search**：由 **app.py**（Streamlit）使用的 **agentic_rag_us_stock.py** 提供；图中使用 `intent_engine.process_query()` 得到改写策略与 `rewritten_queries`，再通过 tools 调用 `hybrid_retriever` / `hybrid_multi_query_retriever`（来自 `rag/retrievers.py`），即 chunk 级 Vector+BM25+RRF+Rerank，不经过 GlobalRetriever。
- **结论**：  
  - 是否走 Global 还是 Local 由 **入口** 决定（demo_global_search vs app.py），而不是由 Intent Engine 的输出决定。  
  - Intent Engine 只做：意图分类（vague / complex / specific）→ 改写策略（multi_query / decomposition / step_back）→ 改写后的查询列表；这些只影响 **Local Search** 的检索方式（多查询/子问题/宏观查询），不触发 GlobalRetriever。

### 1.2 Intent Engine 的“切换”含义（仅限 Local）

- **vague** → `multi_query_rewrite` → 使用 `hybrid_multi_query_retriever`（多查询变体）。
- **complex** → `decomposition_rewrite` → 子问题列表，可由多步检索/工具调用处理。
- **specific** → `step_back_rewrite` + 原查询；若启用 memory 且命中缓存则直接返回缓存答案，否则走 retriever。

以上均在 `agentic_rag_us_stock.py` 的 graph 内与 `retrievers.py` 的 tool 配合完成，与 GlobalRetriever 无关。

### 1.3 若需“按意图走 Global vs Local”（未实现）

- 可在 Intent Engine 输出中增加一类意图（例如 `global_thematic`），当用户问“行业/宏观/主题综述”时返回该意图，再由 graph 选择调用 GlobalRetriever 而非 hybrid_retriever。当前代码中 **未实现** 该分支。

---

## 2. 真实 Cypher 查询模板（从代码中提取）

### 2.1 TopicCluster 列表（GlobalRetriever）

- **文件**：`rag/global_retriever.py`，`search_topic_clusters()`
```cypher
MATCH (tc:TopicCluster)
WHERE tc.member_count >= $min_member_count
RETURN
    tc.community_id AS community_id,
    tc.topic AS topic,
    tc.thesis AS thesis,
    tc.consensus AS consensus,
    tc.divergence AS divergence,
    tc.catalysts AS catalysts,
    tc.time_sensitivity AS time_sensitivity,
    tc.member_count AS member_count,
    tc.top_entities AS top_entities
```
- **参数**：`min_member_count`（如 5）。  
- **说明**：返回所有符合条件的 TopicCluster；向量相似度在 Python 侧用 NVIDIAEmbeddings 对 query 与 `topic + thesis` 做余弦相似度后排序取 top_k。

### 2.2 社区核心实体（GlobalRetriever 时效性穿透）

- **文件**：`rag/global_retriever.py`，`get_community_core_entities()`
```cypher
MATCH (tc:TopicCluster {community_id: $community_id})-[:REPRESENTS]->(e:Entity)
RETURN e.name AS name
LIMIT $limit
```
- **参数**：`community_id`，`limit`（如 10）。  
- **用途**：取该 TopicCluster 代表的实体名，用于拼成 `entity_query` 调用 HybridRetrieverV3。

### 2.3 COST_BENEFIT 1-hop（HybridRetrieverV3 Graph Hop）

- **文件**：`rag/hybrid_retriever_v3.py`，`_graph_hop_search()`
```cypher
MATCH (s:Entity {eid: $eid})-[r:COST_BENEFIT]-(t:Entity)
RETURN t.eid AS target_eid,
       r.evidence AS evidence,
       r.confidence AS confidence
LIMIT 5
```
- **参数**：`eid`（由 RecordManager 根据 query 中实体名解析得到）。  
- **用途**：找到与给定实体有 COST_BENEFIT 关系的目标实体 EID，再按 EID 从 PGVector 取文档。

### 2.4 社区内 Top 关系（TopicCluster 摘要生成）

- **文件**：`scripts/generate_topic_clusters.py`，`extract_top_relations()`
```cypher
MATCH (e1:Entity)-[r]->(e2:Entity)
WHERE e1.community_id = $community_id
  AND e2.community_id = $community_id
WITH e1, r, e2,
     CASE type(r)
        WHEN 'COST_BENEFIT' THEN 10
        WHEN 'COMPETITIVE_LANDSCAPE' THEN 9
        WHEN 'VALUATION' THEN 9
        WHEN 'EQUITY_VALUATION' THEN 8
        WHEN 'STOCK_RATING' THEN 8
        WHEN 'TARGET_PRICE_FORECAST' THEN 7
        WHEN 'MARGIN_FORECAST' THEN 7
        WHEN 'REVENUE_DRIVER' THEN 6
        WHEN 'DEMAND_DRIVER' THEN 6
        WHEN 'SUPPLY_CHAIN' THEN 5
        WHEN 'TECHNOLOGY_PARTNERSHIP' THEN 5
        WHEN 'MARKET_FORECAST' THEN 4
        WHEN 'GROWTH_FORECAST' THEN 4
        WHEN 'FINANCIAL_FORECAST' THEN 4
        ELSE 1
     END AS priority_score,
     coalesce(r.confidence, 0.5) AS confidence,
     coalesce(r.observation_time, 0) AS obs_time
RETURN
    e1.name AS source,
    type(r) AS relation_type,
    e2.name AS target,
    confidence,
    obs_time AS observation_time,
    r.evidence AS evidence,
    priority_score
ORDER BY priority_score DESC, confidence DESC, obs_time DESC
LIMIT $top_k
```
- **参数**：`community_id`，`top_k`（如 15）。  
- **用途**：为每个大社区抽取高优先级关系，供 LLM 生成 topic/thesis/consensus/divergence/catalysts，再写入 TopicCluster 节点。

---

## 3. 小结

| 场景 | 组件 | Cypher 作用 |
|------|------|-------------|
| Global：TopicCluster 列表 | GlobalRetriever | 取所有 TopicCluster 属性，Python 侧做向量排序 |
| Global：社区实体名 | GlobalRetriever | TopicCluster -[:REPRESENTS]-> Entity，取 name |
| Local：图扩展 | HybridRetrieverV3 | Entity -[:COST_BENEFIT]- Entity，取 target_eid/evidence/confidence |
| Phase 4 摘要生成 | generate_topic_clusters | 社区内 Entity-[r]->Entity，按 type 优先级排序取 top_k |

---

*仅从代码库提取，未修改任何 .py。*
