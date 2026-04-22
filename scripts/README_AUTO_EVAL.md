# 🧪 RAG 自动化评估系统使用指南

## 📋 概述

`auto_eval_system.py` 是一个基于 RAGAS 框架的自动化评估系统，用于量化 RAG 系统的质量。系统包含三个阶段：

1. **自动生成黄金测试集** - 从文档中生成问题-答案对
2. **批量检索测试** - 对每个问题运行检索并生成答案
3. **质量评分报告** - 使用 RAGAS 指标和自定义指标评估质量

## 🚀 快速开始

### 步骤 1：安装依赖

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

# 方法1：使用安装脚本
chmod +x scripts/install_eval_dependencies.sh
./scripts/install_eval_dependencies.sh

# 方法2：手动安装
pip install ragas>=0.1.0 datasets>=2.14.0
```

### 步骤 2：确保环境变量已配置

确保 `.env` 文件包含：
- `DATABASE_URL` - PostgreSQL 数据库连接
- `DEEPSEEK_API_KEY` - DeepSeek API 密钥
- `DEEPSEEK_BASE_URL` - DeepSeek API 地址（可选，默认 https://api.deepseek.com/v1）
- `NVIDIA_API_KEY` - NVIDIA API 密钥

### 步骤 3：运行评估系统

```bash
python3 scripts/auto_eval_system.py
```

## 📊 评估指标

### RAGAS 标准指标

1. **Faithfulness (忠实度)**
   - 评估答案是否完全基于检索到的文档
   - 范围：0.0 - 1.0

2. **Context Recall (上下文召回率)**
   - 评估是否找到了所有相关的文档片段
   - 范围：0.0 - 1.0

3. **Answer Relevancy (答案相关性)**
   - 评估答案是否解决了用户的问题
   - 范围：0.0 - 1.0

### 自定义指标

4. **Entity Match (实体准确性)** ⭐
   - **专门针对 SNDK 实体偏误问题**
   - 检测检索到的文档是否真的包含用户询问的 Ticker
   - 如果问题中包含股票代码（如 SNDK, MU, NVDA），检查检索结果中是否包含该代码
   - 范围：0.0（未匹配）或 1.0（匹配）

## 📁 输出文件

评估系统会在 `evaluation_results/` 目录下生成：

1. **测试集文件** - `testset_[TIMESTAMP].json`
   - 包含生成的所有测试问题、参考答案和原始上下文

2. **评估报告** - `evaluation_results_[TIMESTAMP].json`
   - 包含详细的评估结果、平均分数和 Top 3 失败案例

## 📋 报告结构

```json
{
  "timestamp": "20260108_123456",
  "summary": {
    "total_tests": 15,
    "average_scores": {
      "faithfulness": 0.85,
      "context_recall": 0.78,
      "answer_relevancy": 0.82,
      "entity_match": 0.93
    },
    "top_3_failed_cases": [...]
  },
  "detailed_results": [...]
}
```

## 🎯 使用场景

### 场景 1：检测实体偏误

如果发现系统经常检索到错误的公司文档（如询问 SNDK 却返回 MU 的文档），`entity_match` 指标会显示低分。

**示例：**
```python
问题: "根据最新的研报，分析SNDK在2026年的核心增长驱动力是什么？"
Ticker: SNDK

如果检索结果中不包含 SNDK，entity_match = 0.0
如果检索结果中包含 SNDK，entity_match = 1.0
```

### 场景 2：评估检索质量

通过 `context_recall` 和 `answer_relevancy` 评估检索系统是否找到了所有相关信息。

### 场景 3：评估答案质量

通过 `faithfulness` 评估答案是否基于文档内容，而不是模型的知识。

## ⚙️ 配置选项

在 `auto_eval_system.py` 中可以调整：

- `num_questions` - 生成测试问题的数量（默认 15）
- `k` - 检索返回的文档数量（默认 5）
- `COLLECTION_NAME` - 向量存储集合名称（默认 "my-documents"）

## 🔧 故障排除

### 问题 1：ModuleNotFoundError: No module named 'ragas'

**解决方案：**
```bash
pip install ragas datasets
```

### 问题 2：DATABASE_URL 未设置

**解决方案：**
确保 `.env` 文件包含正确的数据库连接字符串。

### 问题 3：RAGAS 评估失败

**可能原因：**
- LLM API 调用失败
- 数据集格式不正确
- 网络问题

**解决方案：**
- 检查 API 密钥是否正确
- 查看错误日志
- 系统会自动使用降级方案

### 问题 4：生成的测试集质量不高

**解决方案：**
- 增加文档数量
- 调整 prompt 模板
- 手动编辑生成的测试集文件

## 📈 优化建议

1. **定期运行评估** - 在每次更新文档或修改检索逻辑后运行评估
2. **关注失败案例** - 重点分析 Top 3 失败案例，针对性优化
3. **监控实体准确性** - 特别关注 `entity_match` 指标，确保不会出现实体偏误
4. **调整测试集** - 根据实际使用场景调整测试问题的类型和难度

## 🔗 相关文档

- [RAGAS 官方文档](https://docs.ragas.io/)
- [RAG_EVAL_PIPELINE.md](../RAG_EVAL_PIPELINE.md) - 工程蓝图
- [rag_quality_check.py](./rag_quality_check.py) - 数据质量检查脚本

