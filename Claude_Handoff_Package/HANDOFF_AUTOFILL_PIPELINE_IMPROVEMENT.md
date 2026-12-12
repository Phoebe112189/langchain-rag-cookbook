# 自动补全流水线改进 — Handoff

**更新时间**: 2026-03-13  
**目标**: 改进 `complete_annotation_pipeline.py` 的自动补全能力，提升 query 多样性与标注质量，确保后续 rerank 数据集通过质量闸门。

---

## 1. 背景与现状

当前自动补全流程生成的 query 过度模板化，导致：
- **查询重复率极高**（`unique_query_ratio` ≈ 0.17）
- rerank 训练数据质量闸门失败（即使样本数 > 50）

现有自动补全逻辑主要为：
- 启发式模板：`NVDA 相关研报中提到的 {关键词} 有什么影响?`
- 导致 query 结构单一，重复率高

---

## 2. 目标与需求

### 2.1 目标
- **显著提升 query 多样性**
- **降低重复率**（目标 `unique_query_ratio ≥ 0.6`）
- **构建可训练 rerank 数据集**，通过质量闸门

### 2.2 需求（必须）
1. **多模板生成**（不少于 8–12 类不同问法）
2. **多意图覆盖**（single_stock / compare / macro / event 等）
3. **多路由覆盖**（vector / hybrid / graph / fts5）
4. **可配置的 prompt**，支持 LLM + 规则混合生成

---

## 3. 受影响的文件与数据位置

### 3.1 自动补全流水线主脚本
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/complete_annotation_pipeline.py`

### 3.2 NVDA 模板输入
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/nvda_scope_annotation_seed.jsonl`

### 3.3 自动补全产物（当前待修正）
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/annotations_ready.jsonl`

### 3.4 质量闸门与 rerank 数据集
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/train_cross_encoder.py`
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/reranker_model/quality_report.json`

---

## 4. 当前问题定位（质量闸门输出）

质量报告显示：
- `train_rows`: 199 ✅
- `unique_query_ratio`: **0.17** ❌
- `dup_rate`: **0.83** ❌
- `label_coverage`: 2 ✅

核心失败原因：**query 结构单一导致重复率极高**。

---

## 5. 建议改进方向（供 Claude 参考）

### 5.1 多模板策略
- 增加多问法、多语气、多任务类型
- 例如：
  - 事实型："研报中提到 NVDA 的 XX 指标是多少？"
  - 影响型："XX 变化对 NVDA 估值的影响？"
  - 对比型："NVDA 与 AMD 在 XX 上的差异？"
  - 宏观型："AI 投资周期对 NVDA 的结构性影响？"

### 5.2 多意图、多路由覆盖
- 为同一 passage 生成 **不同意图** query
- 为 rerank 训练引入 label=0/1/2 混合样本

### 5.3 引入 LLM 多样化控制
- prompt 明确要求：
  - 句式不能重复
  - 必须覆盖不同任务类型
  - query 不得以同一模板开头

---

## 6. 交付预期

### 必须交付
- 改进后的 `complete_annotation_pipeline.py`
- 新一轮产出：`annotations_ready.jsonl`
- rerank 数据质量闸门通过（`quality_report.json` pass=true）

---

## 7. 当前工作状态

- **已完成**：流水线框架、LLM补全、抽检、回写
- **待完成**：query 多样性改造与质量闸门通过

---

## 8. 执行建议（给 Claude）

执行顺序建议：
1. 修改 `complete_annotation_pipeline.py`（核心）
2. 重新生成 `annotations_ready.jsonl`
3. 运行 `build_rerank_dataset.py` + `train_cross_encoder.py --dry-run`
4. 通过质量闸门后再继续训练

