# A 股 RAG 交接上下文（给后续 AI）

更新时间：2026-04-21（Asia/Shanghai）

## 1) 项目定位与当前边界

- 当前会话对应的是 **A 股 RAG**（不是美股）。
- 代码基线来自三路并进 RAG（A 股 / 美股 / 交易台），底层大部分共享，评估与产物通过 `MARKET_CONTEXT` 做隔离。
- 近期重点是：`eval/a_stock_golden_set_20_v2.json` 的 20 题真实评测、Windows 评测链路、AWS Batch 云端评分链路。

## 2) 架构速览（最小可理解版）

- 检索与生成核心：`rag/`（检索、路由、embedding、agent 等）。
- 评测核心（Windows 友好）：`scripts/Windows/`
  - bundle 校验：`validate_eval_bundle.py`
  - 评分入口：`score_eval_bundle.py`
  - 评测内核：`windows_eval_core.py`
  - 确定性金融指标：`financial_metrics.py`
- 云端作业入口：`scripts/cloud/cloud_worker.py`
  - 支持 `score / score-s3 / normalize-graph-queue` 等子命令
  - S3 路径已按市场隔离：`results/<MARKET_CONTEXT>/<run_id>/...`
- AWS 提交脚本：`scripts/deploy/submit_batch_job.sh`
  - 支持 `--market`（`trading|a|us`）
  - 支持 `--input` / `--output`
  - 会透传 `--market-context`

## 3) AWS 相关核心配置与文件

- CloudFormation：`aws_batch_env.yaml`
  - `BatchJobDefinition`：默认 A 股上下文（`MARKET_CONTEXT=A_STOCKS`）
  - `BatchJobDefinitionUS`：美股专用（`MARKET_CONTEXT=US_STOCKS`，Memory=8192）
- 容器构建：`docker/cloud/Dockerfile`
- 依赖：`requirements.txt`、`scripts/Windows/requirements-windows-eval.txt`
- 云端 worker：`scripts/cloud/cloud_worker.py`
- 提交脚本：`scripts/deploy/submit_batch_job.sh`

## 4) 评测数据与结果（关键路径）

- A 股 20 题 v2 数据集：`eval/a_stock_golden_set_20_v2.json`
- China Equities & Theme 5 题集：`eval/china_equities_theme_golden_set_5_v1.json`
- 已废弃命名（仅兼容保留）：`eval/a_share_theme_golden_set_5_v1.json`
- 已有 AWS 跑分结果：
  - `evaluation_results/aws/a_stock_v2_20260420_145547/final_summary.json`（v2 初版）
  - `evaluation_results/aws/a_stock_v2_fix_20260420_165401/final_summary.json`（fix 后，composite≈0.762）
  - `evaluation_results/aws/china_equities_theme5_aws_fix3_20260424_144647/final_summary.json`（新口径 + 指标修复后）
- 历史 S3 修复样例：
  - `evaluation_results/aws/a_ragas_score_s3fix_20260420_061003/final_summary.json`

## 5) 当前开发进度（接手最关键）

- 已完成：
  - 多市场 AWS Job Definition（含 US 专用）
  - 提交脚本 market 动态切换与 input/output 参数化
  - cloud worker S3 按 `MARKET_CONTEXT` 隔离
  - A 股 20 题 v2 + 确定性指标体系落地（numeric/ticker/risk/evidence/investment logic）
- 本地已验证过的方向：
  - `finance_v1` 权重与金标准字段修正后，确定性指标可显著提升（用于下一次 AWS 重测）
- 待继续：
  - 用最新镜像重新提交 AWS 全量评分并产出新的 `final_summary.json`
  - 对比前次基线（`a_stock_v2_fix_20260420_165401`）确认提升是否达标

## 6) 常用执行命令（后续 AI 可直接复用）

```bash
# 1) 本地校验 bundle（v2）
python3 scripts/Windows/validate_eval_bundle.py \
  --bundle eval/a_stock_golden_set_20_v2.json \
  --schema-version v2

# 2) 本地评分（Windows链路同逻辑）
python3 scripts/Windows/score_eval_bundle.py \
  --bundle eval/a_stock_golden_set_20_v2.json \
  --run-id a_stock_local_smoke_$(date +%Y%m%d_%H%M%S) \
  --weight-profile finance_v1 \
  --bundle-version v2

# 3) 提交 AWS Batch（A股）
bash scripts/deploy/submit_batch_job.sh \
  --run-id a_stock_$(date +%Y%m%d_%H%M%S) \
  --market a \
  --input /app/eval/a_stock_golden_set_20_v2.json \
  --output /tmp/graph_write_queue.jsonl \
  --job-queue "$AWS_BATCH_JOB_QUEUE" \
  --job-definition "$AWS_BATCH_JOB_DEFINITION" \
  --s3-bucket "$S3_BUCKET"
```

### 持续评测运营（模型/索引每次变更自动回归）

```bash
# 0) 复制触发模板并填写本次变更信息（model/index/version）
cp eval/eval_trigger_template.json eval/eval_trigger.json

# 1) 一键触发回归：上传 bundle -> 提交 AWS -> 轮询 -> 下载 summary -> 生成对比报告
python3 scripts/deploy/run_regression_from_trigger.py \
  --trigger eval/eval_trigger.json

# 2) 手动比较两次结果（可选）
python3 scripts/deploy/compare_eval_summaries.py \
  --old evaluation_results/aws/<old_run>/final_summary.json \
  --new evaluation_results/regression_runs/<new_run>/final_summary.json \
  --output-md evaluation_results/regression_reports/<new_run>.md
```

## 7) 接手建议（优先级）

1. 先确认 Docker/ECR 与 AWS CLI 可用，再推最新镜像并重跑 A 股 20 题。
2. 跑完直接对比新旧 `final_summary.json` 的以下字段：`composite_score`、`ticker_entity_match`、`risk_factor_coverage`、`numeric_accuracy`。
3. 若 `answer_relevancy` 继续系统性偏低，不要先改答案文本，优先校准指标定义与权重。

## 8) 关键文件清单（最小闭环）

- `aws_batch_env.yaml`
- `docker/cloud/Dockerfile`
- `scripts/deploy/submit_batch_job.sh`
- `scripts/cloud/cloud_worker.py`
- `scripts/Windows/windows_eval_core.py`
- `scripts/Windows/financial_metrics.py`
- `scripts/Windows/score_eval_bundle.py`
- `scripts/Windows/validate_eval_bundle.py`
- `eval/a_stock_golden_set_20_v2.json`
- `evaluation_results/aws/a_stock_v2_fix_20260420_165401/final_summary.json`
