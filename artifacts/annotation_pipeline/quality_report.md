# 标注数据质量报告（自动生成）

**来源文件**: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/artifacts/annotation_pipeline/annotations_ready.jsonl
**样本数**: 83

## 核心指标
- 唯一查询数: 12
- 重复查询数: 71
- 重复率: 85.54%

## Intent 分布
{
  "single_stock": 83
}

## Route 分布
{
  "vector": 83
}

## 结论
- 查询多样性极低，重复率过高（>80%）。
- 意图与路由分布单一（single_stock / vector 100%）。
- 不建议直接用于训练，会导致模型过拟合模板句式。

## 建议修复（P0）
1. LLM 生成时加入多样化指令：句式改写 + 多意图 + 多路由覆盖。
2. 设计多模板生成（至少 8-12 个 query 结构）。
3. 引入硬负例与非 NVDA 主题 query，避免单一类别。
4. 设定质量闸门：
   - Unique query ratio ≥ 60%
   - Intent 多样性（至少 3 类占比各 ≥ 10%）
   - Route 多样性（至少 2 类占比各 ≥ 10%）
