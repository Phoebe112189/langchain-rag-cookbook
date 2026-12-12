# NVDA Scope 数据基线报告（锁定版）

**版本**: nvda_scope_20260315_0216  
**时间**: 2026-03-15 02:16 (Asia/Shanghai)  
**范围**: NVDA scope 全流程数据产物（训练前）  

---

## 1. 版本锁定说明

本版本为 NVDA scope 全流程产物的**冻结快照**，用于后续训练、回滚与审计。
所有文件均已复制到：

```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/snapshots/nvda_scope_20260315_0216/
```

---

## 2. 核心数据指标

### 2.1 自动标注产物（annotations_ready）
- 文件：
  - `annotation_pipeline/annotations_ready.jsonl`
  - `annotation_pipeline/qa_report.json`
  - `annotation_pipeline/audit_sample.jsonl`

**关键指标**（来自 qa_report.json）：
- ready: 259
- unique_query_ratio: 0.6486
- intent 分布：single_stock / compare / macro / event / compound
- primary 分布：vector / fts5 / hybrid / graph

### 2.2 Rerank 训练数据集
- 文件：
  - `rerank_dataset/rerank_train.jsonl`
  - `rerank_dataset/rerank_valid.jsonl`
  - `rerank_dataset/rerank_test.jsonl`
  - `rerank_dataset/rerank_split_stats.json`

### 2.3 质量闸门
- 文件：
  - `reranker_model/quality_report.json`

**结论**：PASS

---

## 3. 固化产物清单（完整路径）

```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/snapshots/nvda_scope_20260315_0216/
├── NVDA_SCOPE_BASELINE_REPORT.md
├── annotation_pipeline/
│   ├── annotations_ready.jsonl
│   ├── qa_report.json
│   ├── audit_sample.jsonl
│   └── NVDA_SCOPE_BASELINE_SUMMARY.json
├── rerank_dataset/
│   ├── rerank_train.jsonl
│   ├── rerank_valid.jsonl
│   ├── rerank_test.jsonl
│   └── rerank_split_stats.json
└── reranker_model/
    └── quality_report.json
```

---

## 4. 使用建议

- 训练时优先使用该快照目录，避免上游数据被覆盖。
- 后续若生成新版本，应新建 `artifacts/snapshots/nvda_scope_YYYYMMDD_HHMM/`。

