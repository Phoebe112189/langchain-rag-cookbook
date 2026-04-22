# RAG 自动化评估系统蓝图 (RAG Evaluation Pipeline)

## 1. 系统架构
本系统旨在消除手动测试，通过 "AI 评价 AI" 的方式量化 RAG 质量。

## 2. 核心组件
### A. 测试集生成器 (Testset Generator)
- **输入**: `documents/` 目录下的 MD 文件。
- **逻辑**: 使用 LLM 扫描文档，生成 10-20 个【问题-参考答案-原始上下文】三元组。
- **要求**: 问题必须涵盖“具体财务数据”、“行业趋势”和“公司关联”三个维度。

### B. 评估引擎 (Evaluation Engine)
- **框架**: RAGAS (Retrieval Augmented Generation Assessment)。
- **指标 (Metrics)**:
    - **Faithfulness (忠实度)**: 回答是否源自文档。
    - **Context Recall (召回率)**: 是否找到了 SNDK 或 MU 的正确原始切片。
    - **Answer Relevancy (相关性)**: 回答是否解决了用户的增长动力疑问。
- **自定义校验**: 检查检索结果的 `cmetadata` 是否与 Query 中的 Ticker 匹配。

### C. 报告生成 (Reporting)
- **输出**: `evaluation_results_[TIMESTAMP].json`
- **总结**: 自动计算总分，并列出 Top 3 失败案例（Bad Cases），供开发者针对性优化。

## 3. 环境依赖
- 环境变量: `DEEPSEEK_API_KEY`, `DATABASE_URL`, `NVIDIA_API_KEY`
- 库: `ragas`, `datasets`, `pandas`

## 4. 运行逻辑
1. 加载现有的 `vector_store` (Supabase)。
2. 生成/加载测试集。
3. 对每个问题运行 `agentic_rag_us_stock` 获取答案。
4. 调用 RAGAS 进行打分。