# RAG 评估系统评估报告
生成时间: 2026-04-05 20:31:57
总测试数: 3

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.181 ❌ |
| context_recall | 0.000 ❌ |
| context_precision | 0.000 ❌ |
| context_entities_recall | N/A |
| answer_relevancy | 0.259 ❌ |
| entity_match | 1.000 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相... | 根据上下文：  1. **2026年1月初**：美银牛熊指标（BofA Bull & Bear Indicator）水平为 **9.0**，发出“卖出”信号（Sell）。 2. **2026年3月下旬... | 1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结... | ❌ 差异较大 | 0.44 |
| 2 | BofA私人客户（$4.2万亿AUM）的资产配置在3月底有什么变化？股票占比降至多少？ | 根据上下文，截至2026年3月27日（late March），美国银行私人客户（GWIM，管理资产规模为4.2万亿美元）的资产配置情况如下： - **股票配置（equity allocation）为6... | 3月底 BofA 私人客户（$4.2万亿AUM）配置：股票 63.4%（2025年5月以来最低），债券 18.4%（2025年6月以来最高），现金 10.9%（2025年5月以来最高）。整体显示客户在... | ❌ 差异较大 | 0.39 |
| 3 | 最近市场发生了什么大事？交易台情绪怎么样？ | 错误: Connection error. | 近期市场主要动态：NDX 先涨70bps（3/25）后期货跌55bps（3/27），成交量低于均值10%。BofA 牛熊指标从8.4降至7.4，资金大规模流出美股（$23.6bn）和黄金（$6.3bn... | ❌ 差异较大 | 0.20 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 最近市场发生了什么大事？交易台情绪怎么样？

**实际回答**:
错误: Connection error.

**参考答案**:
近期市场主要动态：NDX 先涨70bps（3/25）后期货跌55bps（3/27），成交量低于均值10%。BofA 牛熊指标从8.4降至7.4，资金大规模流出美股（$23.6bn）和黄金（$6.3bn），转入短久期债券。标普500中67%个股跌超10%。地缘方面，特朗普伊朗截止日期延期，油价飙升。安全软件板块承压。整体情绪转向谨慎防守。

**平均分数**: 0.200

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 2

**问题**: BofA私人客户（$4.2万亿AUM）的资产配置在3月底有什么变化？股票占比降至多少？

**实际回答**:
根据上下文，截至2026年3月27日（late March），美国银行私人客户（GWIM，管理资产规模为4.2万亿美元）的资产配置情况如下：
- **股票配置（equity allocation）为63%**。
- 债务配置为18%。
- 现金配置为11%。
- 在ETF持仓中，股票ETF占AUM的21%，债务ETF占18%。

与2026年1月8日的数据（股票配置64%）相比，股票配置略有下降（从64%降至63%），债务和现金配置保持稳定。

来源 + 时间锚点：美银：The Flow Show-The Lame Buck (publish_date_iso: 2026-03-27 / observation_time: 1774569600)

引用锚点: /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08 ; /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_093116__8l_5a2o/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08

**参考答案**:
3月底 BofA 私人客户（$4.2万亿AUM）配置：股票 63.4%（2025年5月以来最低），债券 18.4%（2025年6月以来最高），现金 10.9%（2025年5月以来最高）。整体显示客户在减配权益、加配固收和现金。

**平均分数**: 0.389

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.278 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.277 |
| entity_match | 1.000 |

### 失败案例 3

**问题**: 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相比变化了多少？这对市场定位意味着什么？

**实际回答**:
根据上下文：

1. **2026年1月初**：美银牛熊指标（BofA Bull & Bear Indicator）水平为 **9.0**，发出“卖出”信号（Sell）。
2. **2026年3月下旬**：该指标水平为 **7.4**，发出“中性”信号（Neutral）。报告明确指出其从8.4下降至7.4。
3. **变化与含义**：指标从1月初的9.0下降至3月下旬的7.4，意味着极端看涨的投资者情绪有所缓解，从“卖出”区间回落至“中性”区间。这通常暗示市场情绪不再处于极端乐观状态，根据该指标的逆向投资原则，可能预示着短期市场风险有所降低，但并未进入逆向“买入”区间（买入阈值通常低于2.0）。

来源 + 时间锚点：
- 2026年1月初水平：/var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-Long Boom, short Bubble.md | publish_date_iso: 2026-01-08
- 2026年3月下旬水平：documents/研报/美银：The Flow Show-The Lame Buck/美银：The Flow Show-The Lame Buck.md | publish_date_iso: 2026-03-27

引用锚点: /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08 ; /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_093116__8l_5a2o/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08

**参考答案**:
1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结束。这意味着市场在不到3个月内从极度乐观转向谨慎防御，定位从满仓做多转为减仓避险。

**平均分数**: 0.442

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.267 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.500 |
| entity_match | 1.000 |

