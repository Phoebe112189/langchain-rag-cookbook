# Query Router 验收说明

## 目标
- 将 Query Router 独立为可测试决策层
- 支持 agentic probe（entity lookup + graph node count）
- 提供离线可复现验收指标

## 关键实现
- 决策契约：`primary_path`、`weights`、`path_params`、`confidence`、`fallback_plan`、`trace_id`
- 兼容字段：`route_target`（`global|local|cache`）
- 决策流程：规则 -> 分类 -> probe -> 权重融合 -> 路由输出
- 护栏：probe 超时/异常自动降级，不阻塞主流程
- 可选 self-reflection：`evaluate_retrieval_feedback`

## 测试命令
1. 单元测试（不依赖 pytest）  
   `python scripts/run_query_router_unit_tests.py`
2. Golden set 回归评估  
   `python scripts/evaluate_query_router.py --golden-set tests/router_golden_set.json --master-entities config/master_entities.json --output test_outputs/query_router_eval_report.json`

## 通过标准
- `Primary Accuracy >= 90%`
- `Entity Recall >= 85%`

## 当前结果
- Primary Accuracy: `100.0%` (12/12)
- Entity Recall: `87.5%` (7/8)
- 评估报告：`test_outputs/query_router_eval_report.json`
