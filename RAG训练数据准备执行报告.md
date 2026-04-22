# RAG 训练数据准备执行报告

**执行时间**: 2026-03-11  
**执行状态**: ✅ 全部完成

---

## 📊 执行结果汇总

| 模块 | 数据拆分 | 训练集 | 验证集 | 测试集 | 状态 |
|------|---------|--------|--------|--------|------|
| FastText 意图分类 | ✅ | 104 | 12 | 14 | 数据准备完成 |
| 路由分类器 | ✅ | 9 | 1 | 2 | 数据准备完成 |
| 领域 Reranker | ✅ | 24 | 3 | 3 | 数据准备完成 |
| 领域 Embedding | ✅ | 36 | 4 | 5 | 数据准备完成 |

---

## 📁 生成的文件路径

### FastText 意图分类
```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/
├── config/
│   ├── intent_training_data.txt    # 原始标注数据 (130 条)
│   ├── intent_train.txt            # 训练集 (104 条)
│   ├── intent_valid.txt            # 验证集 (12 条)
│   ├── intent_test.txt             # 测试集 (14 条)
│   ├── intent_split_stats.json     # 拆分统计
│   └── intent_classifier.bin       # 训练产物 (待训练)
```

### 学习型路由分类器
```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/
├── artifacts/router_dataset/
│   ├── router_train.jsonl          # 训练集 (9 条)
│   ├── router_valid.jsonl          # 验证集 (1 条)
│   ├── router_test.jsonl           # 测试集 (2 条)
│   └── router_split_stats.json     # 拆分统计
```

### 领域 Reranker
```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/
├── artifacts/rerank_dataset/
│   ├── rerank_train.jsonl          # 训练集 (24 条)
│   ├── rerank_valid.jsonl          # 验证集 (3 条)
│   ├── rerank_test.jsonl           # 测试集 (3 条)
│   └── rerank_split_stats.json     # 拆分统计
```

### 领域 Embedding
```
/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/
├── artifacts/embedding_pairs/
│   ├── embed_train.jsonl           # 训练集 (36 条)
│   ├── embed_valid.jsonl           # 验证集 (4 条)
│   ├── embed_test.jsonl            # 测试集 (5 条)
│   └── embed_split_stats.json      # 拆分统计
```

---

## 📋 数据格式说明

### FastText 意图分类
```
__label__<意图标签> <查询文本>
```
- 标签: `single_stock`, `macro`, `event`, `compare`, `vague`, `compound`, `doc_parse`

### 路由分类器 (JSONL)
```json
{
  "query": "查询文本",
  "expected_primary": "graph|vector|fts5|hybrid",
  "expected_entities": ["实体列表"],
  "category": "分类标签"
}
```

### Reranker (JSONL)
```json
{
  "query": "查询文本",
  "passage": "文档片段",
  "label": 0|1|2,
  "source": "数据来源"
}
```
- label: 0=不相关, 1=部分相关, 2=强相关

### Embedding (JSONL)
```json
{
  "query": "查询文本",
  "passage": "文档片段",
  "relevance": 0|1|2|3,
  "type": "positive|negative",
  "source": "数据来源"
}
```
- relevance: 0=不相关, 3=高度相关

---

## ⚠️ 注意事项

### 1. 数据量限制
当前使用的是**示例数据**，数据量较小：
- FastText: 130 条原始数据
- Router: 12 条 golden set
- Reranker: 15 条 RAGAS 样本 → 30 条训练数据
- Embedding: 15 条 RAGAS 样本 → 45 条配对数据

**建议**: 需要扩充到目标数据量才能获得有意义的训练结果。

### 2. 训练环境要求
- **FastText**: CPU 可训练，但需要安装 `fasttext` 库
- **Router 分类器**: CPU 可训练 (LightGBM/XGBoost)
- **Reranker**: 需要 GPU (Cross-Encoder 微调)
- **Embedding**: 需要 GPU (双塔对比学习)

### 3. 模型训练命令

```bash
# FastText 训练
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
python3 scripts/train_intent_fasttext.py

# Router 分类器训练
python3 router_training/model_training.py \
    --train artifacts/router_dataset/router_train.jsonl \
    --eval artifacts/router_dataset/router_test.jsonl

# Reranker 训练 (需要 GPU)
python3 rag/train_reranker.py \
    --train_data artifacts/rerank_dataset/rerank_train.jsonl \
    --output_dir output/reranker

# Embedding 训练 (需要 GPU)
python3 rag/training/train_embedding.py \
    --train_data artifacts/embedding_pairs/embed_train.jsonl \
    --output_dir output/embedding
```

---

## 🔧 生成的脚本文件

| 脚本 | 路径 | 功能 |
|------|------|------|
| `split_intent_data.py` | `scripts/` | FastText 数据拆分 |
| `train_intent_fasttext.py` | `scripts/` | FastText 训练 |
| `split_router_data.py` | `scripts/` | Router 数据转换与拆分 |
| `build_rerank_data.py` | `scripts/` | Reranker 数据构建 |
| `build_embedding_data.py` | `scripts/` | Embedding 数据构建 |

---

## ✅ 验收检查

- [x] FastText 数据拆分完成 (80/10/10)
- [x] Router 数据转换完成 (JSON → JSONL)
- [x] Reranker 数据构建完成 (正负样本)
- [x] Embedding 数据构建完成 (配对数据)
- [x] 所有统计文件生成

---

**下一步**: 
1. 扩充训练数据量至目标规模
2. 在 GPU 环境执行模型训练
3. 运行验收测试脚本
