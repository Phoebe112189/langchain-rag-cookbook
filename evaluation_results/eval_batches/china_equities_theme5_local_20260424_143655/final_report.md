# A-Stock RAG Eval Report

- run_id: `china_equities_theme5_local_20260424_143655`
- generated_at: `2026-04-24T14:40:11.574159`
- total_tests: `5`
- timeout_rate: `0.0000`

## Average Scores

| metric | score |
|---|---|
| faithfulness | 🟡 0.671 |
| context_recall | 🟢 0.800 |
| context_precision | 🟢 0.883 |
| context_entities_recall | 🔴 0.080 |
| answer_relevancy | 🔴 0.417 |
| entity_match | 🟢 1.000 |
| numeric_accuracy | 🟢 1.000 |
| ticker_entity_match | 🟢 1.000 |
| evidence_coverage | 🟡 0.683 |
| risk_factor_coverage | 🟢 0.833 |
| investment_logic_alignment | 🟡 0.600 |
| composite_score | 🟢 0.772 |

## Bucket-Level Heatmap

| bucket | composite_score | answer_relevancy | context_entities_recall | context_precision | context_recall | entity_match | evidence_coverage | faithfulness | investment_logic_alignment | numeric_accuracy | risk_factor_coverage | ticker_entity_match |
|---|---| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| company_relation | 🟢 0.870 | 🔴 0.436 | 🔴 0.200 | 🟢 1.000 | 🟢 1.000 | 🟢 1.000 | 🟢 1.000 | 🟢 0.706 | 🟡 0.500 | 🟢 1.000 | 🟢 1.000 | 🟢 1.000 |
| industry_trend | 🟡 0.672 | 🔴 0.427 | 🔴 0.000 | 🟢 0.708 | 🟡 0.500 | 🟢 1.000 | 🟡 0.583 | 🟡 0.533 | 🟢 0.750 | 🟢 1.000 | 🟢 0.750 | 🟢 1.000 |
| trading_desk | 🟢 0.774 | 🔴 0.356 | 🔴 0.000 | 🟢 1.000 | 🟢 1.000 | 🟢 1.000 | 🔴 0.250 | 🟢 0.875 | 🟡 0.500 | 🟢 1.000 | 🟡 0.667 | 🟢 1.000 |

## Low-Score Items (composite < 0.5) — 0 found

_None._

## Per-Metric Top-3 Worst Questions

### faithfulness

- 🔴 0.400 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟡 0.556 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？
- 🟡 0.667 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？

### context_recall

- 🔴 0.000 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🟢 1.000 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟢 1.000 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？

### context_precision

- 🟡 0.500 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟢 0.917 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🟢 1.000 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？

### context_entities_recall

- 🔴 0.000 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🔴 0.000 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🔴 0.000 — 互联网行业投资者对中国AI应用的四大担忧是什么？研报如何逐一反驳？

### answer_relevancy

- 🔴 0.356 — 互联网行业投资者对中国AI应用的四大担忧是什么？研报如何逐一反驳？
- 🔴 0.398 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🔴 0.431 — 中国互联网行业AI竞争中，腾讯和网易在AI游戏内容方面的受益逻辑是什么？

### entity_match

- 🟢 1.000 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟢 1.000 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🟢 1.000 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？

### numeric_accuracy

- 🟢 1.000 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟢 1.000 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🟢 1.000 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？

### ticker_entity_match

- 🟢 1.000 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟢 1.000 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🟢 1.000 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？

### evidence_coverage

- 🔴 0.250 — 互联网行业投资者对中国AI应用的四大担忧是什么？研报如何逐一反驳？
- 🟡 0.500 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？
- 🟡 0.667 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？

### risk_factor_coverage

- 🟡 0.500 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟡 0.667 — 互联网行业投资者对中国AI应用的四大担忧是什么？研报如何逐一反驳？
- 🟢 1.000 — 非GPU服务器（CPU服务器、存储服务器）的需求是否也在2026年形成独立上行驱动？

### investment_logic_alignment

- 🟡 0.500 — 在当前AI推理需求快速增长的背景下，国产算力服务器公司的核心受益逻辑是什么？
- 🟡 0.500 — 阿里云在国内AI基础设施市场的竞争优势体现在哪些方面？
- 🟡 0.500 — 中国互联网行业AI竞争中，腾讯和网易在AI游戏内容方面的受益逻辑是什么？

