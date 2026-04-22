# Data Interface Audit v2 — Neo4j 拓扑与 Pydantic/写入逻辑

> Phase 4 后：TopicCluster、KnowledgeDepth、COST_BENEFIT 的最新 Pydantic 定义与写入/查询逻辑。  
> 原快照：`Data_Interface_Audit.md`。非侵入式，仅文档。

---

## 1. Neo4j 拓扑概览

| 节点/关系 | 说明 | 主要来源 |
|-----------|------|----------|
| **Entity** | 实体，含 `eid`, `name`, `type`, `community_id` 等 | incremental_sync / sync_to_graph / 社区检测回填 |
| **TopicCluster** | 主题社区摘要，Phase 4 Step 2 生成 | `scripts/generate_topic_clusters.py` |
| **REPRESENTS** | TopicCluster → Entity | `generate_topic_clusters.py` |
| **COST_BENEFIT** 等 | Entity → Entity 关系（含 evidence, confidence 等） | dynamic_topology / incremental_sync / sync |

---

## 2. TopicCluster 节点

### 2.1 定义与属性（Neo4j 侧）

- **标签**：`TopicCluster`
- **属性**（来自 `scripts/generate_topic_clusters.py` 的 `create_topic_cluster_node`）：
  - `community_id` (int)
  - `topic` (str)
  - `thesis` (str)
  - `consensus` (str，存 JSON 数组字符串，如 `json.dumps(list)`)
  - `divergence` (str，同上)
  - `catalysts` (str，同上)
  - `time_sensitivity` (str)：`"HIGH"` | `"MEDIUM"` | `"LOW"`
  - `member_count` (int)
  - `top_entities` (str，JSON 数组字符串，前 10 个实体名)
  - `created_at` / `updated_at`（timestamp，Neo4j 函数）

### 2.2 写入逻辑（Create）

- **文件**：`scripts/generate_topic_clusters.py`，`TopicClusterGenerator.create_topic_cluster_node()`。
- **Cypher 片段**：
```cypher
CREATE (tc:TopicCluster {
    community_id: $community_id,
    topic: $topic,
    thesis: $thesis,
    consensus: $consensus,
    divergence: $divergence,
    catalysts: $catalysts,
    time_sensitivity: $time_sensitivity,
    member_count: $member_count,
    top_entities: $top_entities,
    created_at: timestamp(),
    updated_at: timestamp()
})
RETURN id(tc) AS cluster_id
```
- **Python 传参**：`consensus` / `divergence` / `catalysts` / `top_entities` 均以 `json.dumps(..., ensure_ascii=False)` 传入，故 Neo4j 中为字符串。

### 2.3 读取与解析（GlobalRetriever）

- **文件**：`rag/global_retriever.py`，`search_topic_clusters()`。
- **查询**：  
  `MATCH (tc:TopicCluster) WHERE tc.member_count >= $min_member_count RETURN tc.community_id, tc.topic, tc.thesis, tc.consensus, tc.divergence, tc.catalysts, tc.time_sensitivity, tc.member_count, tc.top_entities`
- **解析**：对 `consensus`、`divergence`、`catalysts`、`top_entities` 使用 `parse_json_field(value)`：若已是 list 则直接返回，否则 `json.loads(value)`，失败或空则返回 `[]`。

---

## 3. REPRESENTS 关系

- **类型**：`(TopicCluster)-[:REPRESENTS]->(Entity)`
- **写入**：`generate_topic_clusters.py` 中在 `create_topic_cluster_node` 内，用 `id(tc)` 与 `community_id` 匹配 Entity：
```cypher
MATCH (tc:TopicCluster) WHERE id(tc) = $cluster_id
MATCH (e:Entity) WHERE e.community_id = $community_id
MERGE (tc)-[:REPRESENTS]->(e)
RETURN count(e) AS connected_count
```
- **读取**：`global_retriever.py` 的 `get_community_core_entities(community_id)`：
```cypher
MATCH (tc:TopicCluster {community_id: $community_id})-[:REPRESENTS]->(e:Entity)
RETURN e.name AS name
LIMIT $limit
```

---

## 4. KnowledgeDepth（Pydantic/枚举）

- **文件**：`dynamic_topology.py`
- **定义**（Enum）：
```python
class KnowledgeDepth(Enum):
    STATIC = "static"   # 底层架构、物理参数、技术定义（衰减极慢）
    DYNAMIC = "dynamic" # 市场预测、良率、股价等（标准衰减）
```
- **使用**：
  - **RelationshipCandidate**（`dynamic_topology.py`）：`knowledge_depth: KnowledgeDepth = KnowledgeDepth.DYNAMIC`。
  - **写入 Neo4j/PG 的 metadata**：在动态拓扑/同步逻辑中，将 `knowledge_depth` 写入关系或文档 metadata（如 `observation_time` 等）；具体写入处见 `dynamic_topology.py` 中关系写入与 `incremental_sync`/同步脚本。
  - **HybridRetrieverV3**：从 Document `metadata.get('knowledge_depth', 'DYNAMIC')` 读取，用于自适应时间衰减（STATIC vs DYNAMIC 的 λ）。
  - **GlobalRetriever**：从时效性穿透得到的 Document 的 `metadata.get("knowledge_depth")` 过滤，只保留 `"DYNAMIC"` 且在时间窗口内的文档。

---

## 5. COST_BENEFIT 关系

### 5.1 类型定义（Pydantic/Enum）

- **文件**：`dynamic_topology.py`
```python
class RelationType(Enum):
    # ...
    COST_BENEFIT = "COST_BENEFIT"  # 成本效益对比 (A 在成本效益上优于/劣于 B)
```

### 5.2 在 Neo4j 中的使用

- **图模型**：`(Entity)-[r:COST_BENEFIT]-(Entity)`，属性常见为 `evidence`、`confidence` 等（依 sync/拓扑脚本而定）。
- **TopicCluster 摘要**：`generate_topic_clusters.py` 中 `extract_top_relations()` 对关系类型赋优先级，`COST_BENEFIT` 为最高（priority 10），用于选取社区内 Top-K 三元组并生成 thesis/consensus/divergence。
- **Cypher（提取社区内关系）**：
```cypher
MATCH (e1:Entity)-[r]->(e2:Entity)
WHERE e1.community_id = $community_id AND e2.community_id = $community_id
WITH e1, r, e2,
     CASE type(r)
        WHEN 'COST_BENEFIT' THEN 10
        WHEN 'COMPETITIVE_LANDSCAPE' THEN 9
        ...
     END AS priority_score,
     coalesce(r.confidence, 0.5) AS confidence,
     coalesce(r.observation_time, 0) AS obs_time
RETURN e1.name AS source, type(r) AS relation_type, e2.name AS target,
       confidence, obs_time AS observation_time, r.evidence AS evidence, priority_score
ORDER BY priority_score DESC, confidence DESC, obs_time DESC
LIMIT $top_k
```

### 5.3 HybridRetrieverV3 的 Graph Hop（COST_BENEFIT 1-hop）

- **文件**：`rag/hybrid_retriever_v3.py`，`_graph_hop_search()`
- **Cypher 模板**：
```cypher
MATCH (s:Entity {eid: $eid})-[r:COST_BENEFIT]-(t:Entity)
RETURN t.eid AS target_eid, r.evidence AS evidence, r.confidence AS confidence
LIMIT 5
```
- 通过 `RecordManager.get_eid_by_name()` 将 query 中实体名解析为 EID，再对每个 EID 执行上述查询，得到相关 `t.eid` 后从 PGVector 取对应文档。

---

## 6. 小结表

| 对象 | 类型 | 定义位置 | 写入/主要使用位置 |
|------|------|----------|-------------------|
| TopicCluster | Neo4j 节点 | generate_topic_clusters | create_topic_cluster_node；global_retriever.search_topic_clusters |
| REPRESENTS | Neo4j 关系 | generate_topic_clusters | create_topic_cluster_node；global_retriever.get_community_core_entities |
| KnowledgeDepth | Python Enum | dynamic_topology | RelationshipCandidate；时间衰减与过滤（HybridRetrieverV3 / GlobalRetriever） |
| COST_BENEFIT | RelationType 枚举 + Neo4j 关系类型 | dynamic_topology；Neo4j | generate_topic_clusters 优先级；hybrid_retriever_v3 _graph_hop_search |

---

*仅阅读代码与脚本，未修改任何 .py。*
