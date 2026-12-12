## Data Interface Audit（忽略 docetl/）

本审计聚焦以下文件（均为当前主项目活跃链路的一部分）：
- `dynamic_topology.py`
- `record_manager.py`
- `scripts/sync_to_graph.py`
- `scripts/unified_data_harvester.py`

---

## 1) `TopologyEngine.extract_relationships_from_text` 当前 Prompt（原文摘录）

来自 `dynamic_topology.py` 的 `extract_relationships_from_text()`（Prompt 为 f-string，包含 `text` 与 `known_eids`）：

```text
你是金融知识图谱关系抽取专家。请从以下文本中识别实体间的关系。

**文本**:
{text}

**已知实体 EID 列表**:
{', '.join(known_eids[:50])}  # 限制上下文长度

**任务**:
1. 识别文本中提到的实体对
2. 判断它们之间的关系类型
3. 提取支持该关系的证据文本

**支持的关系类型**:
- SUPPLIES: A 供应 B (如 "SK Hynix 为 NVIDIA 供应 HBM")
- MANUFACTURES: A 制造 B (如 "TSMC 制造 3nm 芯片")
- DEVELOPED: A 开发 B (如 "OpenAI 开发了 ChatGPT")
- USES_TECHNOLOGY: A 使用技术 B (如 "H200 采用 CoWoS 封装")
- INVESTS_IN: A 投资 B (如 "微软投资 OpenAI")
- REPLACES: A 替代 B (如 "Blackwell 将替代 Hopper")

**输出格式** (JSON 数组):
[
  {
    "source_eid": "NVDA_US",
    "target_eid": "PROD_H200",
    "rel_type": "DEVELOPED",
    "confidence": 0.95,
    "evidence": "NVIDIA 推出 H200 Tensor Core GPU",
    "temporal_tag": "2024-Q4"
  }
]

如果无法识别任何关系,返回空数组 []。
只返回 JSON,不要任何其他文字。
```

### 1.1 输出格式分析（该 Prompt “要求/约束”的 JSON 结构）

- **顶层结构**：JSON Array（列表）。
- **元素结构**：每个元素为一个 JSON Object，字段含义：
  - **`source_eid`**：字符串；要求为已知实体 EID（例如 `NVDA_US`）
  - **`target_eid`**：字符串；要求为已知实体 EID（例如 `PROD_H200`）
  - **`rel_type`**：字符串；被 Prompt 限定只能来自 6 个关系类型枚举值之一：
    - `SUPPLIES` / `MANUFACTURES` / `DEVELOPED` / `USES_TECHNOLOGY` / `INVESTS_IN` / `REPLACES`
  - **`confidence`**：数值；0~1（示例为 0.95）
  - **`evidence`**：字符串；证据片段
  - **`temporal_tag`**：字符串；可选（示例为 `2024-Q4`）

### 1.2 代码侧解析方式与潜在失败点

`dynamic_topology.py` 中的解析逻辑为：
- 对 LLM 返回 `response.content[0].text` 执行 `json.loads(...)`
- 逐条构造 `RelationshipCandidate(...)`
- 将 `rel_type` 通过 `RelationType(r["rel_type"])` 转成枚举

因此存在的**硬性约束**：
- LLM 必须返回**可被 `json.loads` 解析的纯 JSON 数组**（否则直接被捕获为 `JSONDecodeError`，并返回 `[]`）
- `rel_type` 必须是 `RelationType` 枚举中存在的 **value**（例如 `"DEVELOPED"`），否则会触发 `ValueError`（注意：当前代码只 catch `JSONDecodeError`，不 catch `ValueError`，因此**关系类型不合法会直接抛异常**）

补充观察：
- `RelationType` 枚举里实际还存在 `ENABLES` / `COMPETES_WITH` / `EVOLVED_FROM` 等，但 Prompt 并未允许模型输出这些类型；这会导致“模型能力被 Prompt 限制”，从而**抽取不到**这类关系（不是错误，但会降低覆盖率）。

---

## 2) RecordManager 的 SQLite 初始化与表结构（Columns）

来自 `record_manager.py` 的 `_init_schema()`：

### 2.1 数据库文件

- **SQLite DB**：`entity_identity.db`（默认路径；可通过 `RecordManager(db_path=...)` 改）

### 2.2 表：`entity_registry`（列结构）

| Column | Type | Constraints | 说明 |
|---|---|---|---|
| `source_id` | `TEXT` | `NOT NULL` | 来源标识（如 `review:42` / `report:2025Q1:88`） |
| `entity_hash` | `TEXT` | `NOT NULL` | 名称集合 hash（当前实现截断 sha256） |
| `eid` | `TEXT` | `NOT NULL`, `UNIQUE(eid)` | 全局实体 ID |
| `canonical_name` | `TEXT` | `NOT NULL` | 规范名（写入时当前实现用 `names[0]`） |
| `aliases` | `TEXT` |  | JSON 数组（字符串化） |
| `sync_timestamp` | `TEXT` |  | 同步时间戳字符串 |
| `confidence` | `REAL` |  | 置信度 |
| `metadata` | `TEXT` |  | 预留：额外 JSON（当前写入逻辑未使用该列） |

### 2.3 约束/索引

- **PRIMARY KEY**：`(source_id, entity_hash)`
- **UNIQUE**：`eid`
- **Index**：
  - `idx_hash ON entity_registry(entity_hash)`
  - `idx_eid ON entity_registry(eid)`

---

## 3) `scripts/sync_to_graph.py`：写 Neo4j 前是否存在实体归一化（Normalization）？

结论：**有“文件匹配层”的归一化，但没有“实体入图层”的归一化/ID 归一化。**

### 3.1 已存在的 Normalization（仅用于“文件/路径匹配”）

`sync_to_graph.py` 在将 JSON 元数据匹配到 PostgreSQL 的 `cmetadata->>'source'` 时，使用：
- `normalize_name(name)`：对**文件名**做清洗（去扩展名/去特殊字符/转小写）
- `extract_year(text)`：从文件名或字段里抽年份，用于过滤错配
- `find_match(json_name, json_year, db_sources)`：在 DB sources 列表中做 `SequenceMatcher` 相似度匹配

这部分是**文件级别**归一化/匹配，目的在于把“某个 JSON（元数据文件）”对齐到 PostgreSQL 的“某个 source 路径”。

### 3.2 Neo4j 入图前：无实体名称归一化 / 无 EID 映射

`sync_to_graph.py` 的 `sync_to_neo4j(entities, relations, driver)`：
- 节点创建使用 `MERGE (e:Entity {name: $name, type: $type})`：**直接使用 JSON 中的 `entity.name` 与 `entity.type`**
- 关系创建前会 `MERGE (source:Entity {name: $source_name})` / `MERGE (target:Entity {name: $target_name})`：**仅按 name MERGE（不含 type）**
- 不存在将 `name` 映射到统一 ID（如 `eid`）的逻辑
- 不存在对 name 做大小写/缩写/全称合并的逻辑

因此：**同义词/缩写/全称会形成多个节点**（例如你提到的 “HBM” vs “High Bandwidth Memory”）。

---

## 4) 三元组写入 Neo4j：字段映射关系（Field Mapping）

下面按三条“写图”路径分别给出映射（它们的 schema 并不一致，这是造成图谱不统一的根源之一）。

### 4.1 `dynamic_topology.py`（EID 驱动，偏“结构化知识图谱”）

#### (A) 核心拓扑写入：`apply_core_topology()`

- **节点定位键**：`MATCH (s {eid: $source})`, `MATCH (t {eid: $target})`
- **关系写入**：`MERGE (s)-[r:{rel_type.value}]->(t)`
- **关系属性**：
  - `r.core_topology = true`
  - `r.last_verified = datetime()`

#### (B) 增量写入：`incremental_update(candidates)`

输入对象：`RelationshipCandidate`
- `source_eid: str`
- `target_eid: str`
- `rel_type: RelationType`
- `confidence: float`
- `evidence: str`
- `temporal_tag: str`

写入方式：
- **节点定位键**：`MATCH (s {eid: $source})`, `MATCH (t {eid: $target})`
- **关系定位键**：`MERGE (s)-[r:{cand.rel_type.value}]->(t)`（或先 MATCH 检查存在）
- **关系属性**（存在则更新，不存在则创建）：
  - `r.confidence`
  - `r.evidence`
  - `r.temporal_tag`
  - `r.research_driven = true`
  - `r.status = verified/pending_review`
  - `r.created_at` / `r.last_updated`

> 关键：这条链路是 **EID 驱动** 的；如果上游实体没有统一 EID，就无法落到这条链路的同一图谱空间中。

### 4.2 `scripts/unified_data_harvester.py`（name 驱动，偏“文档元数据图”）

#### 节点写入（实体）

输入：MinerU/标注 JSON 的 `entities[]` 列表元素（dict）

- **MERGE 键**：`(e:Entity {name: $name, type: $type})`
  - `name ← entity.get("name")`
  - `type ← entity.get("type")`
- **节点属性**：
  - `e.created_at`（create）
  - `e.updated_at`（match）

#### 边写入（关系/三元组）

输入：JSON 的 `relations[]` 列表元素（dict）

- **关系类型**：`rel.get("type","RELATED_TO").upper().replace(" ","_")`
- **节点定位方式**：
  - `MATCH (s:Entity {name: $source}), (t:Entity {name: $target})`
  - 其中 `source ← rel.get("source")`，`target ← rel.get("target")`
- **关系写入**：`MERGE (s)-[r:RELTYPE]->(t)`
- **关系属性**：把 `rel["properties"]` 展平为：
  - `year ← str(raw_props.get("year",""))`
  - `value ← str(raw_props.get("value",""))`
  - `logic ← str(raw_props.get("logic",""))`
  - 写入方式：`ON CREATE SET r += $props` / `ON MATCH SET r += $props`
  - 并补充 `r.created_at` / `r.updated_at`

**重要副作用/风险**：
- 关系写入使用 `MATCH ...`（非 `MERGE`），因此如果 `relations[]` 引用的 `source/target` 名称并未出现在 `entities[]` 中、或 name 不一致，**该关系会静默写不进去**（匹配不到节点）。

### 4.3 `scripts/sync_to_graph.py`（name 驱动 + “确保节点存在”，偏“容错同步”）

#### 节点写入（实体）

- **MERGE 键**：`(e:Entity {name: $name, type: $type})`
- 属性：`created_at/updated_at`

#### 边写入（关系/三元组）

不同于 harvester，这里会先“确保 source/target 节点存在”：
- `MERGE (source:Entity {name: $source_name})`
- `MERGE (target:Entity {name: $target_name})`

然后：
- **关系类型**：同样动态 `rel_type = rel.get('type','RELATED_TO').upper().replace(' ','_')`
- **关系写入**：`MERGE (source)-[r:RELTYPE]->(target)`
- **关系属性**：`r.properties = $props`（直接存整个 `properties` dict）
- 并写 `created_at/updated_at`

**关键差异**：
- “确保节点存在”时只按 `name` MERGE（不含 `type`），会导致：
  - 同名不同 type 被合并到一个 `Entity{name}` 上
  - 或先前存在 `{name,type}` 的节点与 `{name}` 节点并存/属性缺失等不一致

---

## 5) 结论：`unified_data_harvester.py` 写 Neo4j 前是否做了“实体 ID 二次校验”？

结论：**没有。**

理由（从代码行为可见）：
- `unified_data_harvester.py` 的 `sync_to_neo4j()` 只使用 `entity.name/type`、`rel.source/target/type/properties`。
- 不调用 `RecordManager`，不读取 `entity_identity.db`，也不做 `eid` 映射/校验。
- 没有“缩写↔全称↔别名”的归并逻辑；因此在 Neo4j 中会天然产生冗余节点（HBM vs High Bandwidth Memory）。

---

## 6) 建议（最小闭环方向）

- **统一 Neo4j 节点主键**：建议以 `eid` 为主键（或至少新增 `eid` 属性并按其 MERGE），并在 `scripts/*` 的写图逻辑中统一为 `MERGE (e:Entity {eid: ...})`。
- **在写图前做实体归一化**：可复用 `RecordManager`（SQLite + LLM）或引入“别名表/黄金映射”（如 `align.cypher` 导出的 mappings），在 `unified_data_harvester.py`/`sync_to_graph.py` 写图前先将 `name → eid`。
- **补齐异常捕获**：`dynamic_topology.extract_relationships_from_text()` 当前仅捕获 `JSONDecodeError`，建议同时捕获 `ValueError`（关系类型不在枚举中）以避免运行时中断。

