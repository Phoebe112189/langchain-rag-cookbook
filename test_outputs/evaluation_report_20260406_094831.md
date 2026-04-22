# RAG 评估系统评估报告
生成时间: 2026-04-06 09:48:31
总测试数: 2

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.383 ❌ |
| context_recall | 0.000 ❌ |
| context_precision | 0.500 ❌ |
| context_entities_recall | N/A |
| answer_relevancy | 0.416 ❌ |
| entity_match | 1.000 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相... | 根据上下文：  1.  **2026年1月初**：美银牛熊指标（BofA Bull & Bear Indicator）水平为 **9.0**，发出“卖出”信号。 2.  **与3月底相比的变化**：到... | 1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结... | ❌ 差异较大 | 0.33 |
| 2 | BofA私人客户（$4.2万亿AUM）的资产配置在3月底发生了什么变化？股票占比是多少？ | 根据上下文，截至2026年3月27日（late March），美国银行私人客户（GWIM，管理资产规模为4.2万亿美元）的资产配置情况如下： - **股票配置（equity allocation）为6... | 3月底 BofA 私人客户（$4.2万亿AUM）配置：股票 63.4%（2025年5月以来最低），债券 18.4%（2025年6月以来最高），现金 10.9%（2025年5月以来最高）。整体显示客户在... | ⚠️ 部分匹配 | 0.59 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相比变化了多少？这对市场定位意味着什么？

**实际回答**:
根据上下文：

1.  **2026年1月初**：美银牛熊指标（BofA Bull & Bear Indicator）水平为 **9.0**，发出“卖出”信号。
2.  **与3月底相比的变化**：到2026年3月27日，该指标水平降至 **7.4**，信号变为“中性”。具体描述为“从8.4降至7.4”。（注：上下文未直接提供1月初至3月底的精确变化路径，但提供了3月底报告时点与更早的8.4水平的对比，以及1月初为9.0的明确读数。）
3.  **对仓位布局的启示**：根据美银的规则，该指标读数高于8.0时发出“卖出”信号，低于2.0时发出“买入”信号。1月初读数9.0处于“卖出”区间，暗示市场情绪极度乐观，从逆向投资（Contrarian）角度应保持谨慎或减少风险暴露。至3月底读数降至7.4，落入“中性”区间（2.0-8.0），表明极端乐观情绪有所缓解，但尚未达到逆向“买入”的悲观水平，对仓位布局的警示信号减弱。

来源 + 时间锚点：
- 2026年1月初水平为9.0（卖出信号）：来源：美银：The Flow Show-Long Boom, short Bubble.md / publish_date_iso: 2026-01-08
- 2026年3月底水平为7.4（中性信号），并从8.4下降：来源：美银：The Flow Show-The Lame Buck.md / publish_date_iso: 2026-03-27

引用锚点: /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08 ; /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_093116__8l_5a2o/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08

**参考答案**:
1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结束。这意味着市场在不到3个月内从极度乐观转向谨慎防御，定位从满仓做多转为减仓避险。

**平均分数**: 0.330

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.100 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.550 |
| entity_match | 1.000 |

### 失败案例 2

**问题**: BofA私人客户（$4.2万亿AUM）的资产配置在3月底发生了什么变化？股票占比是多少？

**实际回答**:
根据上下文，截至2026年3月27日（late March），美国银行私人客户（GWIM，管理资产规模为4.2万亿美元）的资产配置情况如下：
- **股票配置（equity allocation）为63%**。
- 债务配置为18%。
- 现金配置为11%。
- 在ETF持仓中，股票ETF占AUM的21%，债务ETF占18%。

与更早的数据点（2026年1月8日显示股票配置为64%）相比，股票配置略有下降（从64%降至63%），债务和现金配置保持稳定。

来源 + 时间锚点：美银：The Flow Show-The Lame Buck.md / 2026-03-27 (publish_date_iso)

引用锚点: /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08 ; /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_093116__8l_5a2o/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08

**参考答案**:
3月底 BofA 私人客户（$4.2万亿AUM）配置：股票 63.4%（2025年5月以来最低），债券 18.4%（2025年6月以来最高），现金 10.9%（2025年5月以来最高）。整体显示客户在减配权益、加配固收和现金。

**平均分数**: 0.590

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.667 |
| context_recall | 0.000 |
| context_precision | 1.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.283 |
| entity_match | 1.000 |

