# Metadata + Graph Layer Handoff (for Claude)

## 1. 背景与目标
本项目已经完成 metadata/fact 层的 v3/v3.2 迭代，并完成向量库生产表的 `doc_id_v2` 影子重建与切换。当前主要问题不在 metadata 主链，而在 **rule/graph 层与检索 Graph Hop 查询口径不一致**，导致：
- Neo4j 告警：`relationship type does not exist: COST_BENEFIT`
- Neo4j 告警：`property key does not exist: r.evidence`
- Hybrid 检索日志中 `Graph=0`（三路中的图谱召回实际未生效）

目标是让 Claude 在不破坏 metadata 主链稳定性的前提下，修复 graph relation schema 与消费查询之间的断层。

---

## 2. 当前多 Agent 架构（简版）

### A. Metadata/Facts Agent（已稳定）
- 主脚本：`skills/report-metadata-agent/scripts/extract_report_metadata.py`
- 职责：文档级 metadata、facts_v2/observations_v2、置信度、sentinel、reflow、section_path
- 不直接写 Neo4j

### B. Rule Layer Candidate Agent（关系候选）
- 主脚本：`skills/report-metadata-agent/scripts/extract_rule_layer_candidates.py`
- 职责：从文本/表格提取关系候选（`relation_type_candidate`, `mapped_enum_type`, `evidence`）
- 已包含 `COST_BENEFIT` 候选生成逻辑

### C. Graph Sync / Graph Projection Layer
- 写入：`scripts/unified_data_harvester.py`, `scripts/sync_to_graph.py`
- 图算法/投影：`scripts/graph_community_detection.py`
- 检索消费（Graph Hop）：`rag/hybrid_retriever_v3.py`

### D. Retrieval/Agent 层
- 检索：`rag/hybrid_retriever_v3.py`
- Agent 主流程：`rag/agentic_rag_us_stock.py`
- 验收脚本：`test_hybrid_retrieval.py`

---

## 3. 目前进度（截至 2026-03-08）

### 已完成
1. 向量库重构：`doc_id_v2` 已全覆盖
- 生产表：`public.langchain_pg_embedding`
- 覆盖：`doc_id_v2_rate=100%`，`chunk_id/chunk_type/content_hash/parent_doc_id=100%`

2. 文档级 metadata 关联链路已落地
- 表：`public.doc_metadata`, `public.doc_metadata_v2`
- 视图：`public.langchain_pg_embedding_enriched`

3. 回归脚本通过（Phase 3）
- `test_hybrid_retrieval.py` 总体通过
- 但日志显示 Graph Hop 路径告警并回退（Graph=0）

### 未闭环
1. Neo4j 关系类型 `COST_BENEFIT` 在查询时不存在
2. 关系属性 `r.evidence` 在查询时不存在
3. FlashRank 有 `index` 字段解析兼容问题（降级运行）

---

## 4. rule/graph 层需求定义（本次重点）

### 4.1 关系类型需求
必须保证图谱侧与检索侧在同一套枚举上对齐，至少包含：
- `COST_BENEFIT`
- `COMPETES_WITH`
- `SUPPLIES`
- `MANUFACTURES`
- `USES_TECHNOLOGY`
- `FORECAST_METRIC`
- `RATING_ACTION`

### 4.2 关系属性需求
检索侧 Graph Hop 目前读取：
- `r.evidence`
- `r.confidence`

写入侧至少要保证（二选一方案，选一并全链一致）：
1. 继续用 `evidence/confidence` 作为关系属性标准字段；或
2. 改查询兼容 `evidence_text` / `confidence_rule` / `properties.*` 的 fallback。

### 4.3 兼容策略
短期建议：消费层先做 **多字段 fallback**，避免因为历史图谱字段不统一导致 Graph=0。
长期建议：图谱写入 schema 固化后再收敛到单一字段名。

---

## 5. 已有 vs 未实现（针对图谱关系层）

### 已有
- Rule candidate 已能产生 `COST_BENEFIT` 候选：
  - 文件：`skills/report-metadata-agent/scripts/extract_rule_layer_candidates.py`
- Graph context 辅助可读取 candidate relation/evidence：
  - 文件：`skills/report-metadata-agent/scripts/graph_context.py`

### 未实现/不一致
- Neo4j 中未必存在 `:COST_BENEFIT` 关系类型（或命名不一致）
- Neo4j 关系上未必存在 `evidence` 属性（可能叫 `evidence_text` 或在 `properties`）
- 检索查询是硬编码字段，缺少 schema-aware fallback

---

## 6. Claude 需要修改/检查的文件清单（按优先级）

### P0（必须）
1. `rag/hybrid_retriever_v3.py`
- 修改 Graph Hop Cypher：
  - 不只查 `:COST_BENEFIT`
  - 先探测可用关系类型，或改为参数化候选列表
  - 属性读取兼容：`coalesce(r.evidence, r.evidence_text, r.properties.evidence, '')`
  - 置信度兼容：`coalesce(r.confidence, r.confidence_rule, r.properties.confidence, 0.0)`

2. `scripts/sync_to_graph.py`
- 确认关系写入时 type 与属性统一
- 若当前写的是 `properties` 嵌套，需同步到消费层 fallback

3. `scripts/unified_data_harvester.py`
- 同步检查 Neo4j 写入字段，确保 `COST_BENEFIT` 可被写入（若规则命中）

### P1（强烈建议）
4. `scripts/init_neo4j.py`
- 增加关系属性/索引初始化（如 evidence/confidence）

5. `scripts/create_neo4j_constraints.cypher`
- 补充关系类型相关约束/索引策略（按 Neo4j 能力）

6. `scripts/graph_community_detection.py`
- 检查投影 relationship 列表是否与当前写入一致，避免 GDS 投影异常

### P2（测试与防回归）
7. `test_hybrid_retrieval.py`
- 新增断言：Graph 路径不应长期为 0（给阈值或告警）
- 增加 schema 探测输出（当前 DB 可用关系类型 + 属性）

---

## 7. 建议执行顺序
1. 先改 `hybrid_retriever_v3.py` 做消费侧 fallback（最快消除 Graph=0）
2. 再统一 `sync_to_graph.py` / `unified_data_harvester.py` 写入 schema
3. 最后补 init/constraints + test 验收

---

## 8. 验收标准（给 Claude）

### 必须通过
1. `test_hybrid_retrieval.py` 中三条查询至少有一条出现 `Graph>0`
2. 不再出现以下 warning：
- `relationship type does not exist: COST_BENEFIT`
- `property key does not exist: evidence`

3. Graph Hop 返回结果中可见非空 `evidence`（或 fallback 字段）

### 可选增强
4. FlashRank `'index'` 兼容修复，避免重排序降级

---

## 9. 与 metadata agent 的边界（请勿混改）
- `extract_report_metadata.py` 不应承担图关系 schema 兼容改造
- `COST_BENEFIT`/`r.evidence` 问题归属 rule/graph 层，不应把关系属性硬塞回 metadata 主链

---

## 10. 备注
当前生产向量表已切换到 doc_id_v2 版本，并保留备份表：
- 生产：`public.langchain_pg_embedding`
- 备份：`public.langchain_pg_embedding_v1_backup_20260308`

Claude 修改 graph 层时无需重做向量重灌，优先修复图谱写入/消费一致性。
