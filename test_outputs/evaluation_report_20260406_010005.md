# RAG 评估系统评估报告
生成时间: 2026-04-06 01:00:05
总测试数: 20

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.514 ⚠️ |
| context_recall | 0.124 ❌ |
| context_precision | 0.030 ❌ |
| context_entities_recall | N/A |
| answer_relevancy | 0.151 ❌ |
| entity_match | 0.950 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | TMTB早盘综述中，2026年3月27日美股期货跌了多少？亚洲隔夜表现中哪些市场走强？ |   证据不足  理由：提供的上下文文件显示的是2026年3月6日的TMTB Morning Wrap（publish_date_iso: 2026-03-16，内容标注为MAR 06, 2026），其... | 2026年3月27日美股期货下跌55个基点（S&P -0.38%, Nasdaq -0.59%, Russell -0.57%）。亚洲隔夜中，深圳综指 +1.29% 涨幅最大，上证 +0.63%、HS... | ❌ 差异较大 | 0.27 |
| 2 | TMTB Wrap 里盘前涨幅最大的5只股票是什么？跌幅最大的呢？ | 根据上下文，在提供的TMTB Wrap文档中，仅有一份文档（来源：TMTB 早间简报 - TMT 突破 --- TMTB Morning Wrap - TMT Breakout_26030621473... | 盘前涨幅前5：U +13.3%、NTES +1.9%、TER +1.4%、AMC +1.2%、LITE +1.0%。跌幅前5：CRWD -6.5%、PANW -5.0%、ZS -4.1%、OKTA -... | ⚠️ 部分匹配 | 0.56 |
| 3 | Unity (U) 在TMTB早盘综述中的业绩表现如何？Vector增长和EBITDA利润率分别是多... | 根据提供的上下文，关于Unity的关键绩效指标，仅包含对其未来调整后EBITDA利润率的预测，未提及具体的收入增长、利润或其他关键绩效指标的具体数值，也未提及“Vector growth”这一指标。 ... | Unity 的 Vector 业务环比增长 +41%；收入 $506.5M，同比 +16.4%；EBITDA $123.25M，同比 +57.9%，利润率 26.2%。公司同时宣布剥离 ironSou... | ❌ 差异较大 | 0.44 |
| 4 | TMT交易台3月25日对半导体板块的情绪如何？MU的相对表现有什么异常？ |   证据不足  上下文中的文件日期均为2026年3月16日或更早（最新的是publish_date_iso: 2026-03-16），不包含2026年3月25日的任何信息。上下文中有一些关于半导体板块... | 交易台指出半导体+硬件板块内部分化加剧（dispersion elevated）。MU 5日相对 SOX 指数跑输约20个点，是2011年以来最大的5日相对弱势。内存板块整体疲软（SNDK, MU 均... | ❌ 差异较大 | 0.36 |
| 5 | TMT交易台提到了哪些'令人沮丧'的股票？GOOG近期走势如何？ |   根据提供的上下文，我需要分析两个问题：  1. **哪些股票被TMT Trading Desk描述为'frustrating'？**  在提供的上下文中，我没有找到任何地方使用"frustrati... | 交易台用'really frustrating'形容 DASH 和 SPOT。GOOG 被描述为'continues to leak lower'（持续阴跌）。与此同时 MRVL 表现相对强势，HPE... | ❌ 差异较大 | 0.41 |
| 6 | 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么... |   证据不足  提供的上下文未包含关于以下内容的信息： 1. Goldman Sachs 对 OpenClaw 等 AI 代理对 PC 出货量影响的观点 2. 2026 年 PC 市场展望  上下文主... | 高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功... | ❌ 差异较大 | 0.16 |
| 7 | BofA Flow Show 3月27日当周，美股资金净流出了多少？黄金和短久期债券分别有什么异常流... | 根据上下文，在2026年3月27日的美银资金流报告中： 1.  **美国股票净流出**为**236亿美元**，是13周以来最大的流出。 2.  **黄金的异常流动**：出现**63亿美元流出**，是自... | 当周美股资金净流出 $23.6bn（13周最大）。黄金流出 $6.3bn（2025年10月以来最大）。短久期债券（<4年）流入 $13.3bn（史上第3大）。长久期债券（>6年）流出 $4.7bn（2... | ❌ 差异较大 | 0.25 |
| 8 | BofA Bull & Bear指标从多少降至多少？这个信号变化意味着什么？历史上类似信号后3个月平... |   ## BofA Bull & Bear 指标变化分析  ### 1. 指标变化  根据提供的上下文，BofA Bull & Bear 指标发生了显著变化：  - **当前数值**：7.4（2026... | BofA Bull & Bear 指标从 8.4 骤降至 7.4，为2025年7月以来最低。此前的逆向'卖出信号'结束（自12月17日以来 SPX -5%，峰谷跌幅 -7%）。历史上类似信号结束后3个... | ❌ 差异较大 | 0.25 |
| 9 | 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相... |   Based on the provided context, here's the analysis:  **BofA Bull & Bear Indicator Levels:**  - **E... | 1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结... | ❌ 差异较大 | 0.25 |
| 10 | BofA私人客户（$4.2万亿AUM）的资产配置在3月底有什么变化？股票占比降至多少？ | 根据上下文，截至2026年3月27日（late March），美国银行私人客户（GWIM，管理资产规模为4.2万亿美元）的资产配置情况如下： - **股票配置（equity allocation）为6... | 3月底 BofA 私人客户（$4.2万亿AUM）配置：股票 63.4%（2025年5月以来最低），债券 18.4%（2025年6月以来最高），现金 10.9%（2025年5月以来最高）。整体显示客户在... | ❌ 差异较大 | 0.25 |
| 11 | TMTB早盘综述中关于Anthropic有哪些重要新闻？包括估值、IPO计划和法律事件。 |   证据不足  虽然上下文中的WSJ报道提到了Anthropic，但仅将其作为OpenAI的竞争对手背景信息（"competition with rival Anthropic intensifies... | TMTB 报道 Anthropic 三条重要新闻：1) 发布新模型 'Claude Mythos'，被描述为性能上的'step change'，但有3000个未发布资产被泄露；2) 考虑最早10月IP... | ❌ 差异较大 | 0.32 |
| 12 | OpenAI的ChatGPT广告业务在TMTB报告中表现如何？SoftBank对OpenAI的总投资... |   ## 答案  ### 1. OpenAI's ChatGPT Advertising Business Performance (per TMTB)  根据提供的TMTB早报上下文，关于OpenA... | ChatGPT 广告试点6周内年化收入超过 $1亿（仅向不到20%的美国免费用户展示），已获600+广告商，计划4月推出自助广告平台。SoftBank 为 OpenAI 股权提供 $400亿过桥贷款（... | ❌ 差异较大 | 0.29 |
| 13 | 3月底和1月初的Flow Show对比，各大资产类别的YTD表现发生了什么逆转？原油和美股的排名变化... |   基于提供的上下文，我需要比较2026年1月初和2026年3月中旬的YTD表现数据。  **1月初的Flow Show数据（2026年1月8日）：** - bitcoin 4.1% - gold 2... | 最大逆转：原油从1月初 YTD 最差（-1.7%）跃升至3月底 YTD 最佳（+63.4%）；美股从正收益（+1.5%）转为深度负收益（-5.4%）；比特币从1月最佳（+4.1%）降至3月最差（-21... | ❌ 差异较大 | 0.43 |
| 14 | 最近交易台和研报中，NVIDIA的竞争格局怎么看？护城河是否在缩小？ASIC和AMD份额分别是多少？ |   ## NVIDIA竞争格局分析  ### 护城河是否在缩小？  **是的，护城河略有缩小。** 根据Morgan Stanley的研究，主要原因包括：  1. **前沿模型开发商采取架构中立态度*... | NVIDIA 收入份额约 85%，ASIC 略高于 10%，AMD 略低于 5%。护城河确实有所削弱，主要因前沿模型开发商规模增大并采取架构无关策略。但调研显示客户仍偏好 NVIDIA，最大的两家 A... | ✅ 匹配良好 | 0.83 |
| 15 | CRWD盘前为什么大跌？交易台和TMTB Wrap分别提供了什么信息？ | 根据提供的上下文，无法回答“Why did CRWD drop heavily pre-market?”这个问题，因为上下文中没有提及CRWD（CrowdStrike）的盘前交易情况或具体原因。  关... | CRWD 盘前跌 -6.5%，是 TMT 板块最大跌幅。背景是安全软件板块整体承压（PANW -5.0%, ZS -4.1%, OKTA -4.0%, NET -3.6%）。交易台前两天提到 RSA ... | ❌ 差异较大 | 0.34 |
| 16 | 最近市场发生了什么大事？交易台情绪怎么样？ | 证据不足，暂不输出总结性结论。缺失字段：来源、时间锚点、关键数值。 | 近期市场主要动态：NDX 先涨70bps（3/25）后期货跌55bps（3/27），成交量低于均值10%。BofA 牛熊指标从8.4降至7.4，资金大规模流出美股（$23.6bn）和黄金（$6.3bn... | ❌ 差异较大 | 0.20 |
| 17 | 外资交易台对2026年GDP增速和消费者前景的共识是什么？哪些领域存在分歧？ |   根据提供的上下文，关于2026年GDP增长和消费者前景的共识与分歧如下：  **共识（Consensus）：** - 2026年美国GDP增长共识预期为**2.1%** - 整体宏观背景仍保持"金... | 外资交易台以Q&A形式集合宏观、消费、地产、政策、债券等多团队观点。讨论覆盖 GDP 增速路径、美国消费者前景、房地产市场、政策变化、联邦赤字、债市、估值、AI 盈利加速和投资者仓位。核心特点是多视角... | ⚠️ 部分匹配 | 0.51 |
| 18 | 台积电的CoWoS产能扩张对AI GPU收入有什么指示意义？非台积电的产能来自谁？ | 基于上下文：  1. 台积电（TSMC）的CoWoS产能扩张和分配已成为全球AI GPU和AI ASIC收入的关键领先指标。公司计划到2026年底将CoWoS产能再扩大80%，达到约120kwpm，并... | 台积电 CoWoS 产能扩张被视为全球 AI GPU 和 ASIC 收入的关键前瞻指标。计划2026年底将 CoWoS 产能再扩80%至约12万片/月，2027年进一步扩至16-17万片/月。CoWo... | ✅ 匹配良好 | 0.84 |
| 19 | 对比1月和3月的Flow Show数据，BofA私人客户的资产配置发生了哪些变化？这反映了什么风险偏... | 根据上下文，可以比较2026年1月和3月报告中BofA私人客户（GWIM）的资产配置变化：  **资产配置变化：** - **股票配置：** 从1月的64.2%（或64%）小幅下降至3月的63%。 -... | 1月：AUM $4.3万亿，股票64.2%，债券17.6%，现金11%，Mag 7 占17%。3月：AUM 降至 $4.2万亿（缩水 $1000亿），股票降至63.4%（2025年5月以来最低），债券... | ⚠️ 部分匹配 | 0.56 |
| 20 | GS Cyclicals/Defensives配对交易最近的连胜记录是什么？交易台对此的解读和市场成... |   证据不足  提供的上下文文件中未包含关于GS Cyclicals/Defensives配对交易（"GS周期性/防御性配对交易"）或该交易连胜记录（winning streak）的任何信息。上下文主... | GS Cyclicals/Defensives 配对连涨7天，是12月初以来最长连胜。但交易台同时指出成交量仅17bn股，低于YTD均值10%，暗示上涨缺乏量能支撑。板块内部分化加剧尤其是半导体和硬件... | ❌ 差异较大 | 0.31 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么？

**实际回答**:


证据不足

提供的上下文未包含关于以下内容的信息：
1. Goldman Sachs 对 OpenClaw 等 AI 代理对 PC 出货量影响的观点
2. 2026 年 PC 市场展望

上下文主要涵盖：
- NVIDIA 的投资评级和看好 AI 发展的观点（提及 GPU AI PC 可能有更广泛的客户端 TAM）
- Oracle 云业务的发展
- 2026 年全球宏观经济展望（"金发女孩"背景）
- 中国资金流向

但缺乏与问题直接相关的具体内容。

**来源**: 无相关证据

引用锚点: output/testset_tradingdesk_weekly_20260316/每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md | 2073-08-28 ; output/testset_tradingdesk_weekly_20260316/每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md | 2073-08-28

**参考答案**:
高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功能设备转型。

**平均分数**: 0.160

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.800 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.000 |

### 失败案例 2

**问题**: 最近市场发生了什么大事？交易台情绪怎么样？

**实际回答**:
证据不足，暂不输出总结性结论。缺失字段：来源、时间锚点、关键数值。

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

### 失败案例 3

**问题**: BofA Flow Show 3月27日当周，美股资金净流出了多少？黄金和短久期债券分别有什么异常流动？

**实际回答**:
根据上下文，在2026年3月27日的美银资金流报告中：
1.  **美国股票净流出**为**236亿美元**，是13周以来最大的流出。
2.  **黄金的异常流动**：出现**63亿美元流出**，是自2025年10月以来最大的流出。
3.  **短期债券的异常流动**：短期债券（政府/公司债，期限小于4年）出现**133亿美元流入**，为有记录以来**第三大**流入。

来源：美银：The Flow Show-The Lame Buck (publish_date_iso: 2026-03-27)

引用锚点: /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-The Lame Buck.md | 2026-03-27 ; documents/研报/美银：The Flow Show-The Lame Buck/美银：The Flow Show-The Lame Buck.md | 2026-03-27

**参考答案**:
当周美股资金净流出 $23.6bn（13周最大）。黄金流出 $6.3bn（2025年10月以来最大）。短久期债券（<4年）流入 $13.3bn（史上第3大）。长久期债券（>6年）流出 $4.7bn（2020年3月以来最大）。现金流出 $35.0bn（10周以来首次且最大）。材料板块流出 $10.5bn（史上最大）。

**平均分数**: 0.250

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 4

**问题**: BofA Bull & Bear指标从多少降至多少？这个信号变化意味着什么？历史上类似信号后3个月平均回报如何？

**实际回答**:


## BofA Bull & Bear 指标变化分析

### 1. 指标变化

根据提供的上下文，BofA Bull & Bear 指标发生了显著变化：

- **当前数值**：7.4（2026年3月27日）
- **前值**：8.4
- **变化幅度**：下降1.0点
- **信号状态**：从"Sell"转为"Neutral"（中性）
- **时间背景**：这是自2025年7月以来的最低水平

### 2. 信号变化的含义

这个信号转变具有重要意义：

- **卖出信号终结**：持续从2025年12月17日开始的卖出信号正式结束。在此期间，标普500指数下跌5%，从峰值到谷底下跌7%
- **市场情绪转变**：指标下降反映了多个负面因素：
  - 全球股票指数 breadth 恶化
  - 高收益债券（HY bonds）和新兴市场债务出现资金流出
  - 信用利差扩大（HY和AT1债券）
- **反向指标解读**：作为反向指标，7.4的数值表明市场情绪从极度乐观转向相对谨慎

### 3. 历史3个月平均回报

根据美银的分析历史数据：

- **统计范围**：自2002年以来的32次类似情况
- **平均回报**：标普500指数（SPX）和MSCI ACWI指数的3个月平均回报仅为**1%**
- **投资启示**：这表明在卖出信号结束后，市场往往呈现相对疲软的反弹态势

### 结论

BofA Bull & Bear指标从8.4降至7.4，信号从卖出转为中性，反映了市场情绪的显著转变。历史数据显示，在类似信号结束后，3个月平均回报仅为1%，暗示市场可能进入盘整或相对疲软期。

**来源**：
- documents/研报/美银：The Flow Show-The Lame Buck/美银：The Flow Show-The Lame Buck.md, publish_date_iso: 2026-03-27, observation_time: 17745
- /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-The Lame Buck.md, publish_date_iso: 2026-03-27, observation_time: 17745

引用锚点: documents/研报/美银：The Flow Show-The Lame Buck/美银：The Flow Show-The Lame Buck.md | 2026-03-27 ; documents/研报/美银：The Flow Show-The Lame Buck/美银：The Flow Show-The Lame Buck.md | 2026-03-27

**参考答案**:
BofA Bull & Bear 指标从 8.4 骤降至 7.4，为2025年7月以来最低。此前的逆向'卖出信号'结束（自12月17日以来 SPX -5%，峰谷跌幅 -7%）。历史上类似信号结束后3个月平均回报约 1%。同时标普500中 67%（336只）的股票较10月底跌超10%，28%（143只）跌超20%。

**平均分数**: 0.250

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 5

**问题**: 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相比变化了多少？这对市场定位意味着什么？

**实际回答**:


Based on the provided context, here's the analysis:

**BofA Bull & Bear Indicator Levels:**

- **Early January 2026:** 9.0 (Signal: Sell)
- **Late March 2026:** 7.4 (Signal: Neutral)

**Change:** The indicator declined by 1.6 points from 9.0 to 7.4, moving from a "Sell" signal to "Neutral."

**Implications for Positioning:**

The indicator's decline from the extreme bullish territory (9.0, above the 8.0 sell threshold) to 7.4 (neutral zone) suggests:

1. **Sentiment Cooling:** Investor sentiment has eased from excessive optimism. The January reading showed extremely bullish positioning across all components (most in the 76-97% percentile), while March shows more balanced readings with some components turning bearish (Bond Flow at 26%).

2. **Reduced Contrarian Risk:** The extreme crowd positioning that warranted a "Sell" signal in January has normalized, lowering the short-term contrarian risk.

3. **Current Positioning Guidance:** With the signal now "Neutral," BofA is no longer recommending aggressive selling. The indicator suggests a more balanced approach rather than strong directional exposure.

**Source:**
- 美银：The Flow Show-Long Boom, short Bubble, publish_date_iso: 2026-01-08
- 美银：The Flow Show-The Lame Buck, publish_date_iso: 2026-03-27

引用锚点: /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_095850_hh2h8jfa/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08 ; /var/folders/7h/ltgnsl4s2ds2thp_zyt2ths40000gn/T/p0_flowshow_20260405_093116__8l_5a2o/美银：The Flow Show-Long Boom, short Bubble.md | 2026-01-08

**参考答案**:
1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结束。这意味着市场在不到3个月内从极度乐观转向谨慎防御，定位从满仓做多转为减仓避险。

**平均分数**: 0.250

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

