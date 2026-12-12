# RAG 训练数据与标注流水线 Handoff

**更新时间**: 2026-03-13  
**范围**: 仅逻辑/代码构建 + 数据获取/预处理 + 评估与验收标准（不执行训练/重计算）

---

## 1. 当前上下文概述

本项目已完成“RAG 训练体系的逻辑与数据构建层”，并新增 **“模板 → LLM 补全 → 质检 → 抽检 → 回写 → 拆分 → 训练输入”** 的完整流水线。

现有能力分为两类：
- **数据模板生成**：从研报 Markdown 中抽取主题相关段落，生成待标注模板。
- **标注流水线构建**：自动/LLM 补全 + 质检 + 切分 + 训练输入格式输出（不训练模型）。

---

## 2. 关键数据与文件位置

### 2.1 输入数据（研报/模板）
- NVDA scope 模板输入（已生成）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/nvda_scope_annotation_seed.jsonl`
- NVDA 模板生成数据源（脚本内硬编码）：  
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/processed_metadata_sandbox_v32/ingestion_state.json`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报`

### 2.2 新增流水线输出目录
- 标注流水线输出根目录：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/`

### 2.3 输出文件说明（流水线产物）
- 质检报告：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/qa_report.json`
- 自动补全结果（可用标注）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/annotations_ready.jsonl`
- 需人工复核标注：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/annotations_needs_review.jsonl`
- 自动抽检样本（可配置输出）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/audit_sample.jsonl`
- 回写标注输出（可配置输出）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/annotations_writeback.jsonl`
- FastText 训练输入（全量）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/intent_training_data.txt`
- Router 训练输入（全量）：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/router_dataset.jsonl`
- Train/Valid/Test 切分：  
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/train.jsonl`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/valid.jsonl`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/test.jsonl`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/intent_train.txt`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/intent_valid.txt`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/intent_test.txt`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/router_train.jsonl`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/router_valid.jsonl`
  - `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/splits/router_test.jsonl`

---

## 3. 关键脚本与职责

### 3.1 模板生成
- **NVDA 标注模板生成**  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/build_nvda_scope_annotation_template.py`

### 3.2 标注流水线（主入口）
- **完整流水线：模板 → LLM 补全 → 质检 → 抽检 → 回写 → 切分**  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/complete_annotation_pipeline.py`

### 3.3 数据集构建脚本（非标注）
- Router 训练集构建：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/build_router_dataset.py`
- Reranker 训练集构建：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/build_rerank_dataset.py`
- Embedding 训练集构建：  
  `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/build_embedding_pairs.py`

---

## 4. 标注流水线工作流程

### 4.1 生成 NVDA 模板
```bash
python3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/build_nvda_scope_annotation_template.py
```

### 4.2 LLM 补全 + 抽检 + 回写 + 切分
```bash
python3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/complete_annotation_pipeline.py \
  --input /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/nvda_scope_annotation_seed.jsonl \
  --output-dir /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline \
  --use-llm \
  --audit-sample 20 \
  --audit-out /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/audit_sample.jsonl \
  --write-back \
  --write-back-path /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/annotations_writeback.jsonl
```

**注意**：
- 需要环境变量 `DEEPSEEK_API_KEY`（若要使用 LLM）。
- 如果要覆盖原模板，可将 `--write-back-path` 指向原模板文件，会自动生成 `.bak` 备份。

### 4.3 不使用 LLM（仅启发式补全）
```bash
python3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/complete_annotation_pipeline.py \
  --input /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/nvda_scope_annotation_seed.jsonl \
  --output-dir /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline
```

---

## 5. 训练前必经质量闸门

1. **人工抽检**（建议 ≥10%）：特别是高歧义与 hard_cases。
2. **一致性校验**：
   - 必填字段完整
   - 标签合法
   - 实体在 query 中出现
3. **分布与覆盖**：避免单一意图或路由过度集中。
4. **严格隔离**：脚本已按 `doc_path` 分组切分，避免同文档泄露。

---

## 6. 训练与评估（不在本脚本执行）

### FastText 训练入口
```bash
python3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/train_intent_classifier.py \
  --input /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/intent_training_data.txt
```

### Router 训练入口
```bash
python3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/build_router_dataset.py \
  --input /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/router_dataset.jsonl \
  --output-dir /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/router_dataset

python3 /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/train_router_lightgbm.py
```

---

## 7. 关键注意事项

- `overview.md`（WorkBuddy 输出）**不在本项目目录**，仅作参考。  
- 当前 pipeline 只“补全标注 + 质检 + 切分”，**不执行训练**。  
- LLM 补全输出仍需人工抽检，避免系统性偏差。

---

## 8. 现有报告参考
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/训练执行评估报告.md`
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/RAG训练数据准备执行报告.md`
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/增量训练执行报告.md`

