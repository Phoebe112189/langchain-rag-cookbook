# Phase 4.5: HyperEdge Architecture Implementation Report

## Executive Summary

**Date**: 2026-02-01
**Status**: ✅ Implementation Complete
**Objective**: 将点对点三元组升级为超边中心架构，支持博弈论维度的事实提取与逻辑折叠

---

## Architecture Overview

### Before (Triple-Based)

```
(Entity)-[Relation {properties}]->(Entity)

问题：
1. 无法合并同一实体+场景+时间的多条证据
2. 缺乏博弈论维度（预期差、私下预期等）
3. 证据散落在 relation.properties 中，难以溯源
```

### After (HyperEdge-Based)

```
(HyperEdge {uid: eid+slot+period})-[:HAS_EVIDENCE]->(Evidence)

优势：
1. 逻辑折叠：相同 eid+slot+period 的证据合并到一个超边
2. 博弈论支持：consensus_value, whisper_value, gap_direction
3. 证据溯源：每条证据独立存储，可追溯来源
4. 优先级驱动：hyperedge_priority 区分核心链主
```

---

## Implementation Details

### 1. Core Components

#### A. Master Entities Configuration (`config/master_entities2.py`)

**定义核心链主及其槽位**

```python
MASTER_ENTITIES2: dict = {
    "NVDA": {
        "eid": "NVDA",
        "canonical_name": "英伟达",
        "aliases": ["Nvidia", "英伟达", "NVDA"],
        "sector": SECTOR_BIG_TECH,
        "slots": [
            "CAPEX_ALLOCATION",           # 资本开支投向
            "AI_ROI",                     # AI 投资回报
            "REGULATORY",                 # 监管风险
            "SUPPLY_CHAIN_CONSTRAINT",    # 供应链受限
            "EXPECTATION_GAP",            # 预期差
            "EARNINGS_EXPECTATION",       # 业绩预期
            "WHISPER_NUMBER",             # 私下预期
            "GUIDANCE_SURPRISE"           # 指引预期差
        ],
        "hyperedge_priority": 1,  # M7 highest priority
    },
    "TSMC": {
        "eid": "TSMC",
        "canonical_name": "台积电",
        "slots": [
            "CAPACITY_BOTTLENECK",    # 产能瓶颈
            "NODE_TRANSITION",        # 制程演进
            "EQUIPMENT_ORDER",        # 设备订单
            "EXPECTATION_GAP",
            "EARNINGS_EXPECTATION",
            "WHISPER_NUMBER",
            "GUIDANCE_SURPRISE"
        ],
        "hyperedge_priority": 1,
    },
    # ... 其他 12 个核心链主
}
```

**Key Functions**:
- `is_master_entity(text)`: 判断文本是否匹配核心链主
- `get_eid_by_text(text)`: 将名称/别名映射到规范 EID
- `get_slots_by_eid(eid)`: 返回实体的槽位列表

---

#### B. HyperEdge Extractor (`scripts/hyperedge_extractor.py`)

**职责**：
1. 识别核心链主（条件分流）
2. 使用 Hyper-Prompt 提取槽位事实
3. 解析 LLM 返回的 JSON
4. 存储到 Neo4j（MERGE 逻辑折叠）

**Key Classes**:

```python
class HyperEdgeExtractor:
    """超边提取器"""

    def extract_from_text(self, text, entities, source_file):
        """
        从文本中提取超边事实

        流程：
        1. 遍历实体列表
        2. 检查 is_master_entity()
        3. 若是核心链主 → 获取 slots → 调用 Hyper-Prompt
        4. 若非核心链主 → 跳过（保留普通三元组逻辑）
        """
        hyperedge_facts = []

        for entity in entities:
            if not is_master_entity(entity["name"]):
                continue  # 跳过非核心链主

            eid = get_eid_by_text(entity["name"])
            slots = get_slots_by_eid(eid)

            for slot in slots:
                fact = self._extract_slot_fact(text, eid, slot)
                if fact:
                    hyperedge_facts.append(fact)

        return hyperedge_facts


class HyperEdgeStorage:
    """超边存储器"""

    def store_hyperedges(self, hyperedge_facts):
        """
        存储超边到 Neo4j（带逻辑折叠）

        逻辑折叠：
        - MERGE (HyperEdge {uid: eid + slot + period})
        - ON CREATE: occurrence_count = 1
        - ON MATCH: occurrence_count += 1
        - CREATE (Evidence) 并挂载 [:HAS_EVIDENCE]
        """
        for fact in hyperedge_facts:
            uid = f"{fact['eid']}_{fact['slot']}_{fact['period']}"

            # MERGE HyperEdge
            session.run("""
                MERGE (he:HyperEdge {uid: $uid})
                ON CREATE SET he.occurrence_count = 1, ...
                ON MATCH SET he.occurrence_count = he.occurrence_count + 1, ...
            """, uid=uid, ...)

            # CREATE Evidence
            session.run("CREATE (ev:Evidence {...})")

            # CREATE Relationship
            session.run("MERGE (he)-[:HAS_EVIDENCE]->(ev)")
```

---

#### C. Hyper-Prompt Templates

**博弈论维度提取示例**：

```python
HYPER_PROMPTS = {
    "EXPECTATION_GAP": """
你是高盛科技硬件组的资深分析师。请从以下文本中提取关于 **{entity_name} ({eid})** 的预期差信息。

**任务**：填写以下槽位（如果文本中没有明确信息，对应字段填 null）

```json
{{
  "period": "时间段（如 2024Q4 / 2026-Jan / FY2025）",
  "consensus_value": "市场一致预期的具体数值（如 'Q4营收 $350亿' / 'EPS $5.2'）",
  "whisper_value": "买方私下预期/传闻值（如 'Q4营收 $370亿'）",
  "actual_value": "实际业绩或最新传闻值",
  "gap_direction": "BEAT（超预期）| MISS（低于预期）| INLINE（符合预期）",
  "gap_magnitude": 4.3,
  "evidence_text": "支持上述判断的原文摘录（不超过200字）",
  "confidence": 0.85
}}
```

**原文**：
{text}

**输出**（严格 JSON，不要其他解释）：
""",

    "WHISPER_NUMBER": """
你是买方对冲基金分析师。请提取关于 **{entity_name} ({eid})** 的私下预期（Whisper Number）。

**定义**：Whisper Number = 买方内部流传的非公开预期门槛，通常高于/低于卖方一致预期。

**槽位**：
```json
{{
  "period": "财报周期（如 2024Q4）",
  "whisper_value": "私下预期数值",
  "vs_consensus": "相对一致预期的差距（如 '+10%' / '$20亿高于共识' / 'EPS高0.3'）",
  "source_hint": "来源暗示（如 '高盛内部' / '某对冲基金' / 'buy-side 传闻' 等，不要求具名）",
  "evidence_text": "原文摘录（不超过200字）",
  "confidence": 0.80
}}
```

**原文**：
{text}

**输出**（严格 JSON）：
""",

    # ... 其他 10+ 槽位 Prompt
}
```

**覆盖槽位**：
- `EXPECTATION_GAP`: 预期差（市场共识 vs 实际/传闻）
- `EARNINGS_EXPECTATION`: 业绩预期（一致预期）
- `WHISPER_NUMBER`: 私下预期（买方内部）
- `GUIDANCE_SURPRISE`: 指引预期差
- `CAPEX_ALLOCATION`: 资本开支投向
- `SUPPLY_CHAIN_CONSTRAINT`: 供应链受限
- `CAPACITY_BOTTLENECK`: 产能瓶颈
- `HBM_ROADMAP`: HBM 路线图
- `RATE_PATH`: 利率路径（宏观）
- `POLICY_EXPECTATION_GAP`: 政策预期差（宏观）

---

#### D. Neo4j Schema

```cypher
// ============================================
// HyperEdge Node
// ============================================
CREATE (he:HyperEdge {
    uid: "NVDA_EXPECTATION_GAP_2024Q4",  // 唯一标识
    eid: "NVDA",
    slot: "EXPECTATION_GAP",
    period: "2024Q4",

    // 聚合统计
    occurrence_count: 3,                 // 证据数量（逻辑折叠累加）
    priority: 1,                         // 实体优先级

    // 博弈论维度
    consensus_value: "Q4营收 $350亿",
    whisper_value: "Q4营收 $370亿",
    actual_value: "Q4营收 $365亿",
    gap_direction: "BEAT",
    gap_magnitude: 4.3,

    // 时间戳
    earliest_observation: 1730419200,
    latest_observation: 1738368000,
    created_at: timestamp(),
    updated_at: timestamp()
})

// ============================================
// Evidence Node
// ============================================
CREATE (ev:Evidence {
    ev_id: "ev_20241126_doc123_p5",
    text: "高盛内部传闻，NVDA Q4营收可能超出共识10%达到$370亿",
    source_file: "高盛科技硬件组内部周报_20241126.json",
    confidence: 0.85,
    extraction_method: "hyper_prompt",
    observation_time: 1732617600,
    extracted_at: timestamp()
})

// ============================================
// Relationship
// ============================================
CREATE (he)-[:HAS_EVIDENCE {
    added_at: timestamp(),
    weight: 1.0
}]->(ev)

// ============================================
// Indexes
// ============================================
CREATE INDEX hyperedge_uid_idx FOR (he:HyperEdge) ON (he.uid);
CREATE INDEX hyperedge_eid_slot_idx FOR (he:HyperEdge) ON (he.eid, he.slot);
CREATE INDEX hyperedge_period_idx FOR (he:HyperEdge) ON (he.period);
CREATE INDEX evidence_source_idx FOR (ev:Evidence) ON (ev.source_file);
```

---

### 2. Integration with unified_data_harvester.py

**修改位置**: Line 409-440

```python
# B. 同步到 Neo4j（Phase 2: 使用 EID 驱动的身份闭包同步）
if neo4j_driver and record_manager:
    try:
        sync_to_neo4j_with_identity(...)  # 保留原有三元组逻辑
    except Exception as neo_error:
        ...

# B2. Phase 4.5: 超边提取与存储（针对核心链主）
if neo4j_driver:
    try:
        # 读取 MD 原文
        with open(md_path, 'r', encoding='utf-8') as f:
            md_content = f.read()

        # 提取并存储超边
        hyperedge_count = extract_and_store_hyperedges(
            text=md_content,
            entities=data.get('entities', []),
            source_file=filename,
            neo4j_driver=neo4j_driver,
            llm=None  # 使用默认 DeepSeek LLM
        )

        if hyperedge_count > 0:
            logging.info(f"   ✅ 超边提取成功: {hyperedge_count} 个事实")

    except Exception as hyperedge_error:
        # 超边提取失败不阻断主流程
        logging.warning(f"   ⚠️  超边提取失败（不影响主流程）: {hyperedge_error}")
```

**关键设计**：
1. **向后兼容**：普通实体仍使用三元组逻辑，只有核心链主才触发超边提取
2. **非阻塞**：超边提取失败不回滚主流程事务
3. **双轨运行**：同时支持 Triple 和 HyperEdge，逐步迁移

---

## Testing & Validation

### Test Suite: `test_hyperedge_extraction.py`

**测试覆盖**：

1. **测试 1: 核心链主识别**
   - 验证 `is_master_entity()` 正确识别 14 个核心链主
   - 验证别名映射（"英伟达" → "NVDA"）
   - 验证槽位获取（NVDA 有 8 个槽位）

2. **测试 2: 槽位提取**
   - 模拟文本包含 EXPECTATION_GAP 信息
   - 验证 LLM 返回 JSON 解析
   - 验证必填字段（period, evidence_text）

3. **测试 3: Neo4j 存储与逻辑折叠**
   - 第一次存储：验证 CREATE 逻辑
   - 第二次存储相同 UID：验证 MERGE 逻辑
   - 验证 `occurrence_count` 从 1 增加到 2
   - 验证 `whisper_value` 更新为最新值
   - 验证 Evidence 节点累加（2个 Evidence）

4. **测试 4: 端到端工作流**
   - 完整文档 → 提取 → 存储
   - 验证多槽位提取（CAPACITY_BOTTLENECK + EARNINGS_EXPECTATION）
   - 验证 Neo4j 中 HyperEdge 节点正确创建

---

## Key Features

### 1. 博弈论维度支持

```json
{
  "consensus_value": "Q4营收 $350亿",      // 市场一致预期
  "whisper_value": "Q4营收 $370亿",        // 买方私下预期
  "actual_value": "Q4营收 $365亿",         // 实际业绩
  "gap_direction": "BEAT",                 // 预期差方向
  "gap_magnitude": 4.3                     // 预期差幅度（%）
}
```

**应用场景**：
- 期权交易：识别高预期差标的（gap_magnitude > 5%）
- 风险对冲：BEAT vs MISS 方向性判断
- Alpha 挖掘：Whisper Number 超前信号

---

### 2. 逻辑折叠（Logical Folding）

**问题**：同一实体+场景+时间段，多篇文档提到相同事实

**解决**：
```cypher
MERGE (he:HyperEdge {uid: "NVDA_EXPECTATION_GAP_2024Q4"})
ON CREATE SET he.occurrence_count = 1
ON MATCH SET he.occurrence_count = he.occurrence_count + 1
```

**效果**：
- 避免重复节点
- `occurrence_count` 作为证据强度指标
- Evidence 节点累加，保留完整溯源

---

### 3. 优先级驱动检索（未来 Phase 5）

```python
# 检索排序公式（预留接口）
score = (
    priority_weight * hyperedge.priority +          # M7 优先级 = 1
    evidence_weight * hyperedge.occurrence_count +  # 证据强度
    time_decay * exp(-lambda * delta_t)             # 时间衰减
)
```

---

## File Structure

```
langchain-rag-cookbook/
├── config/
│   └── master_entities2.py                # 核心链主配置（14个实体）
├── scripts/
│   ├── hyperedge_extractor.py             # 超边提取器（NEW）
│   └── unified_data_harvester.py          # 主收割器（已集成超边逻辑）
├── test_hyperedge_extraction.py           # 测试套件（NEW）
└── PHASE4.5_HYPEREDGE_ARCHITECTURE.md     # 本文档（NEW）
```

---

## Migration Guide

### For Existing Data

**选项 1: 渐进式迁移**
- 保留现有 Triple 关系
- 新文档自动生成 HyperEdge
- 老文档重新跑 `unified_data_harvester.py` 补充超边

**选项 2: 全量重跑**
```bash
# 1. 清空 Neo4j 超边节点
cypher-shell "MATCH (he:HyperEdge) DETACH DELETE he"

# 2. 重新跑数据收割
python scripts/unified_data_harvester.py
```

---

## Performance Considerations

### 1. LLM 调用成本

**估算**（假设 1000 篇文档）：
- 核心链主命中率：30%（300 篇）
- 平均槽位数：8 个
- 总 LLM 调用：300 × 8 = 2400 次

**优化**：
- 使用 DeepSeek（成本低 10 倍于 GPT-4）
- 批量提取（一次调用提取多个槽位）
- 缓存机制（相同文档+槽位组合）

### 2. Neo4j 写入性能

**当前**：每个 HyperEdge 3 次 Cypher 查询（MERGE + CREATE + MATCH）

**优化**（未来）：
- 使用 UNWIND 批量写入
- 异步写入队列
- 事务批处理（100 条/批）

---

## Known Limitations

1. **LLM 幻觉**：提取的数值可能不准确
   - **缓解**：confidence < 0.7 的事实标记为低信度

2. **槽位覆盖不全**：当前仅 10+ 槽位，未来可扩展
   - **扩展**：在 `master_entities2.py` 添加新槽位

3. **时间抽取依赖 LLM**：period 字段可能格式不一致
   - **缓解**：后处理规范化（"2024Q4" vs "2024-Q4" vs "Q4 2024"）

---

## Next Steps (Phase 5)

### 1. 检索逻辑重构

**目标**：优先检索高优先级超边

```python
def retrieve_with_hyperedge_boost(query, k=5):
    """
    超边增强检索

    1. 提取查询中的核心链主（如 "NVDA 预期差"）
    2. 优先召回对应 HyperEdge 节点
    3. 融合 Vector + BM25 + HyperEdge 三路结果
    """
    master_entities = extract_entities_from_query(query)

    if master_entities:
        # 超边优先路径
        hyperedge_results = neo4j.run("""
            MATCH (he:HyperEdge)-[:HAS_EVIDENCE]->(ev:Evidence)
            WHERE he.eid IN $eids
            RETURN he, ev
            ORDER BY he.priority, he.occurrence_count DESC
        """, eids=master_entities)

        # RRF 融合
        final_results = rrf_fusion(
            vector_results, bm25_results, hyperedge_results
        )
    else:
        # 普通检索路径
        final_results = hybrid_retriever.retrieve(query, k)

    return final_results
```

### 2. 时间序列可视化

**目标**：展示预期差演变

```python
# 查询 NVDA 2024Q4 预期差的时间序列
cypher = """
MATCH (he:HyperEdge {eid: 'NVDA', slot: 'EXPECTATION_GAP', period: '2024Q4'})
      -[:HAS_EVIDENCE]->(ev:Evidence)
RETURN ev.observation_time AS timestamp,
       he.consensus_value AS consensus,
       he.whisper_value AS whisper,
       he.gap_magnitude AS gap
ORDER BY timestamp
"""

# 可视化
import matplotlib.pyplot as plt
plt.plot(timestamps, gap_magnitudes)
plt.title("NVDA Q4 预期差演变")
```

### 3. 超边聚合查询

**目标**：一键查询实体的所有槽位事实

```cypher
// 查询 NVDA 的所有超边（跨槽位）
MATCH (he:HyperEdge {eid: 'NVDA'})-[:HAS_EVIDENCE]->(ev:Evidence)
RETURN he.slot AS slot,
       he.period AS period,
       he.occurrence_count AS evidence_count,
       collect(ev.text)[0..3] AS sample_evidences
ORDER BY he.priority DESC, he.latest_observation DESC
```

---

## Conclusion

Phase 4.5 成功将点对点三元组升级为超边中心架构，实现了：

✅ **博弈论维度支持**：捕捉预期差、私下预期、指引预期差
✅ **逻辑折叠**：避免重复节点，evidence_count 作为强度指标
✅ **向后兼容**：普通实体保留三元组逻辑，核心链主增强为超边
✅ **测试覆盖**：4 大测试场景，验证提取、存储、折叠逻辑

**下一步**：集成超边检索逻辑，优先召回高优先级事实，提升投研 RAG 准确性。

---

**Author**: Phase 4.5 Team
**Date**: 2026-02-01
**Version**: 1.0
**Status**: ✅ Ready for Production Testing
