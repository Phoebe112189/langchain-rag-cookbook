# Eval Process Transcript (Session 019d39f1-06e8-7b92-9ef9-73b3d6d9e29e)

## Scope
本记录聚焦本 session 的“交易台 RAG 评估链路”执行过程与关键结果，包含：
1) Flow Show 定向/低质量子集评估；
2) 评测链路对齐后复跑；
3) P1.1 分批可恢复 20 题全量评估。

## Timeline (Key Runs)

### 2026-04-05 18:16:09
- 文件: `test_outputs/evaluation_results_20260405_181609.json`
- 规模: 2 题
- 指标: faithfulness=0.447, context_recall=0.000, answer_relevancy=0.000
- 结论: 早期定向评估，召回与相关性明显不足。

### 2026-04-05 18:41:08
- 文件: `test_outputs/evaluation_results_20260405_184108.json`
- 规模: 2 题
- 指标: faithfulness=0.797, context_recall=0.000, answer_relevancy=0.000
- 结论: 忠实度改善，但召回/相关性仍未恢复。

### 2026-04-05 19:21:24
- 文件: `test_outputs/evaluation_results_20260405_192124.json`
- 规模: 2 题
- 指标: faithfulness=0.955, context_recall=0.000, answer_relevancy=0.000
- 结论: 仍存在评测口径与上下文命中问题（非单纯生成质量问题）。

### 2026-04-05 19:40:38
- 文件: `test_outputs/evaluation_results_20260405_194038.json`
- 规模: 3 题（低质量子集）
- 指标: faithfulness=0.522, context_recall=0.000, answer_relevancy=0.093
- 结论: 检索/对齐链路依然不稳定。

### 2026-04-05 20:31:57
- 文件: `test_outputs/evaluation_results_20260405_203157.json`
- 规模: 3 题
- 指标: faithfulness=0.181, context_recall=0.000, answer_relevancy=0.259
- 结论: 波动较大，出现明显退化。

### 2026-04-05 20:50:04
- 文件: `test_outputs/evaluation_results_20260405_205004.json`
- 规模: 3 题
- 指标: faithfulness=0.104, context_recall=0.000, answer_relevancy=0.356
- 结论: 相关性略回升，但忠实度继续低位。

### 2026-04-05 21:22:09
- 文件: `test_outputs/evaluation_results_20260405_212209.json`
- 规模: 3 题（对齐链路后）
- 指标: faithfulness=0.104, context_recall=0.000, answer_relevancy=0.360
- 结论: 对齐字段已生效（审计字段可见），但分数层面仍受检索质量拖累。

## P1.1 Full Run (Batch + Resume)

### Run metadata
- run_id: `20260405_214155`
- 目录: `test_outputs/eval_batches/20260405_214155/`
- 机制: `batch_size=5`, 共 4 批；中途卡住后通过 `--resume --run-id 20260405_214155` 无损续跑完成。

### Batch artifacts
- `batch_1/batch_results.json`, `batch_1/batch_summary.json`
- `batch_2/batch_results.json`, `batch_2/batch_summary.json`
- `batch_3/batch_results.json`, `batch_3/batch_summary.json`
- `batch_4/batch_results.json`, `batch_4/batch_summary.json`
- `run_manifest.json`
- `final_merged_results.json`
- `final_summary.json`
- `final_report.md`

### Final full-eval output
- 兼容报告: `test_outputs/evaluation_results_20260406_010005.json`
- 规模: 20 题
- 指标:
  - faithfulness: 0.5143984000
  - context_recall: 0.1238095238
  - context_precision: 0.0303030303
  - answer_relevancy: 0.1507137230
  - entity_match: 0.9500000000
- timeout 统计（汇总口径）:
  - timeout_count: 0
  - timeout_rate: 0.0
  - batch_timeout_rates: {"1":0.0,"2":0.0,"3":0.0,"4":0.0}

## Notable Runtime Events
- 出现过 `ragas.executor TimeoutError/APIConnectionError`，流程通过 fallback/继续执行完成，不影响最终 20 题落盘。
- 出现过向量检索层 `psycopg2 OperationalError: Operation timed out` 与 NVIDIA DNS 失败，系统退化到 FTS5 后继续。
- 评估流程从“单次长跑”切换为“分批可恢复”，验证了 resume 能力与落盘完整性。

## Files of Record
- `test_outputs/eval_batches/20260405_214155/run_manifest.json`
- `test_outputs/eval_batches/20260405_214155/final_summary.json`
- `test_outputs/eval_batches/20260405_214155/final_merged_results.json`
- `test_outputs/evaluation_results_20260406_010005.json`

