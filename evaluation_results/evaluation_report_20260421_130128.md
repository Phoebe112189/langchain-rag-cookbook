# RAG 评估系统评估报告
生成时间: 2026-04-21 13:01:28
总测试数: 20

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.595 ⚠️ |
| context_recall | 0.576 ⚠️ |
| context_precision | 0.435 ❌ |
| context_entities_recall | N/A |
| answer_relevancy | 0.295 ❌ |
| entity_match | 0.925 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | TMTB早盘综述中，2026年3月27日美股期货跌了多少？亚洲隔夜表现中哪些市场走强？ | 根据上下文，在2026年3月27日的TMTB Morning Wrap中，美国期货下跌了55个基点（-55bps）。隔夜表现优异的亚洲市场包括：TPX（东京价格指数）上涨0.19%，恒生指数上涨0.3... | 2026年3月27日美股期货下跌55个基点（S&P -0.38%, Nasdaq -0.59%, Russell -0.57%）。亚洲隔夜中，深圳综指 +1.29% 涨幅最大，上证 +0.63%、HS... | ✅ 匹配良好 | 0.80 |
| 2 | TMTB Wrap 里盘前涨幅最大的5只股票是什么？跌幅最大的呢？ | 根据上下文，无法确定“TMTB Wrap”具体指哪一天的早报，因为提供的多个文档都包含“TMT Pre-mkt Movers/Shakers”表格，且日期相同。问题未指定具体日期，因此无法给出单一、明... | 盘前涨幅前5：U +13.3%、NTES +1.9%、TER +1.4%、AMC +1.2%、LITE +1.0%。跌幅前5：CRWD -6.5%、PANW -5.0%、ZS -4.1%、OKTA -... | ❌ 差异较大 | 0.25 |
| 3 | Unity (U) 在TMTB早盘综述中的业绩表现如何？Vector增长和EBITDA利润率分别是多... | 根据上下文，在TMTB Morning Wrap中提到的Unity关键业绩指标如下：  1. **营收**：中点值为5.065亿美元，同比增长16.4%（上一季度同比增长10.1%），超出华尔街预期的... | Unity 的 Vector 业务环比增长 +41%；收入 $506.5M，同比 +16.4%；EBITDA $123.25M，同比 +57.9%，利润率 26.2%。公司同时宣布剥离 ironSou... | ⚠️ 部分匹配 | 0.62 |
| 4 | TMT交易台3月25日对半导体板块的情绪如何？MU的相对表现有什么异常？ | 根据上下文，无法确定TMT交易台在3月25日对半导体板块的具体情绪，也无法确定MU（美光科技）在该日的相对表现有何异常。  1. 关于“3月25日TMT交易台对半导体板块的情绪”：提供的上下文中，唯一... | 交易台指出半导体+硬件板块内部分化加剧（dispersion elevated）。MU 5日相对 SOX 指数跑输约20个点，是2011年以来最大的5日相对弱势。内存板块整体疲软（SNDK, MU 均... | ⚠️ 部分匹配 | 0.61 |
| 5 | TMT交易台提到了哪些'令人沮丧'的股票？GOOG近期走势如何？ | 根据上下文，TMT交易台将DASH和SPOT描述为“令人沮丧的股票”（"really frustrating stocks"）。关于GOOG的表现，上下文指出其在报告发布前一天（即2026年3月25日... | 交易台用'really frustrating'形容 DASH 和 SPOT。GOOG 被描述为'continues to leak lower'（持续阴跌）。与此同时 MRVL 表现相对强势，HPE... | ✅ 匹配良好 | 0.89 |
| 6 | 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么... | 证据不足  来源: 每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md / publis... | 高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功... | ❌ 差异较大 | 0.00 |
| 7 | BofA Flow Show 3月27日当周，美股资金净流出了多少？黄金和短久期债券分别有什么异常流... | 根据上下文，在美银（BofA）截至2026年3月27日当周的《Flow Show》中： 1. **美国股市净流出**为 **236亿美元**，并指出这是“13周以来最大的流出”。 2. **黄金的异常... | 当周美股资金净流出 $23.6bn（13周最大）。黄金流出 $6.3bn（2025年10月以来最大）。短久期债券（<4年）流入 $13.3bn（史上第3大）。长久期债券（>6年）流出 $4.7bn（2... | ⚠️ 部分匹配 | 0.79 |
| 8 | BofA Bull & Bear指标从多少降至多少？这个信号变化意味着什么？历史上类似信号后3个月平... | 基于上下文：  1. **BofA Bull & Bear Indicator 的变化**：该指标从 8.4 下降至 7.4（“Down to 7.4 from 8.4”），这是自 2025 年 7 ... | BofA Bull & Bear 指标从 8.4 骤降至 7.4，为2025年7月以来最低。此前的逆向'卖出信号'结束（自12月17日以来 SPX -5%，峰谷跌幅 -7%）。历史上类似信号结束后3个... | ✅ 匹配良好 | 0.83 |
| 9 | 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相... | 根据上下文：  1. **2026年1月初**：美银牛熊指标（BofA Bull & Bear Indicator）为 **9.0**（或另一处提及的8.9），信号为“卖出”（Sell）。   2. ... | 1月初 Bull & Bear 指标为 9.0，并触发卖出信号；全球 98% 国家指数在200日均线上方，基金经理现金仓位为 3.3%。至3月底指标降至 7.4，较1月初下降 1.6 个点，逆向卖出信... | ⚠️ 部分匹配 | 0.72 |
| 10 | BofA私人客户（$4.2万亿AUM）的资产配置在3月底有什么变化？股票占比降至多少？ | 根据上下文，截至2026年3月27日（late March），美国银行私人客户（GWIM）的资产配置情况如下： - **股票配置（equity allocation）为63%**。 - 债务配置为18... | 3月底 BofA 私人客户（$4.2万亿AUM）配置为：股票 63.4%，债券 18.4%，现金 10.9%。其中股票占比降至 2025 年 5 月以来最低，债券占比升至 2025 年 6 月以来最高... | ⚠️ 部分匹配 | 0.54 |
| 11 | TMTB早盘综述中关于Anthropic有哪些重要新闻？包括估值、IPO计划和法律事件。 | 根据上下文，TMTB Morning Wrap 中关于 Anthropic 的主要新闻报道如下：  1.  **IPO计划**：据彭博社报道，Anthropic 正在考虑最早于2026年10月进行首次... | TMTB 报道 Anthropic 三条重要新闻：1) 发布新模型 'Claude Mythos'，被描述为性能上的'step change'，但有3000个未发布资产被泄露；2) 考虑最早10月IP... | ⚠️ 部分匹配 | 0.70 |
| 12 | OpenAI的ChatGPT广告业务在TMTB报告中表现如何？SoftBank对OpenAI的总投资... | 根据上下文：  1) 关于OpenAI的ChatGPT广告业务表现：其广告试点在六周内已实现**超过1亿美元的年化收入**，并已获得**超过600家广告主**，计划在四月推出自助广告平台并探索国际扩张... | ChatGPT 广告试点6周内年化收入超过 $1亿（仅向不到20%的美国免费用户展示），已获600+广告商，计划4月推出自助广告平台。SoftBank 为 OpenAI 股权提供 $400亿过桥贷款（... | ⚠️ 部分匹配 | 0.80 |
| 13 | 3月底和1月初的Flow Show对比，各大资产类别的YTD表现发生了什么逆转？原油和美股的排名变化... | 证据不足。   提供的上下文中，仅包含一份2026年1月8日《The Flow Show》报告中的YTD资产类别表现数据（截至该日），以及2026年3月16日多份周度报告中的当周或短期表现数据。**缺... | 最大逆转：原油从1月初 YTD 最差（-1.7%）跃升至3月底 YTD 最佳（+63.4%）；美股从正收益（+1.5%）转为深度负收益（-5.4%）；比特币从1月最佳（+4.1%）降至3月最差（-21... | ❌ 差异较大 | 0.23 |
| 14 | 最近交易台和研报中，NVIDIA的竞争格局怎么看？护城河是否在缩小？ASIC和AMD份额分别是多少？ | 基于上下文：  **NVIDIA的竞争格局看法**：   - 护城河略有侵蚀（"moats have eroded a little bit"），主要因前沿模型开发商采取架构不可知的计算方式，同时使用... | NVIDIA 收入份额约 85%，ASIC 略高于 10%，AMD 略低于 5%。护城河确实有所削弱，主要因前沿模型开发商规模增大并采取架构无关策略。但调研显示客户仍偏好 NVIDIA，最大的两家 A... | ✅ 匹配良好 | 0.82 |
| 15 | CRWD盘前为什么大跌？交易台和TMTB Wrap分别提供了什么信息？ | 根据提供的上下文，没有证据表明CRWD（CrowdStrike）在盘前出现大幅下跌，也未提及交易台（trading desk）或TMTB Wrap对CRWD的具体评论。上下文主要讨论了整体市场表现、板... | CRWD 盘前跌 -6.5%，是 TMT 板块最大跌幅。背景是安全软件板块整体承压（PANW -5.0%, ZS -4.1%, OKTA -4.0%, NET -3.6%）。交易台前两天提到 RSA ... | ❌ 差异较大 | 0.20 |
| 16 | 最近市场发生了什么大事？交易台情绪怎么样？ | 证据不足，暂不输出总结性结论。缺失字段：来源、时间锚点、关键数值。 | 近期市场主要动态：NDX 先涨70bps（3/25）后期货跌55bps（3/27），成交量低于均值10%。BofA 牛熊指标从8.4降至7.4，资金大规模流出美股（$23.6bn）和黄金（$6.3bn... | ❌ 差异较大 | 0.20 |
| 17 | 外资交易台对2026年GDP增速和消费者前景的共识是什么？哪些领域存在分歧？ | 根据上下文，关于外资交易台对2026年GDP增长和消费者前景的共识与分歧，证据如下：  1. **2026年GDP增长共识**：上下文明确指出，对于2026年美国GDP增长的共识预期为 **2.1%*... | 外资交易台以Q&A形式集合宏观、消费、地产、政策、债券等多团队观点。讨论覆盖 GDP 增速路径、美国消费者前景、房地产市场、政策变化、联邦赤字、债市、估值、AI 盈利加速和投资者仓位。核心特点是多视角... | ⚠️ 部分匹配 | 0.51 |
| 18 | 台积电的CoWoS产能扩张对AI GPU收入有什么指示意义？非台积电的产能来自谁？ | 基于上下文：  1. 台积电（TSMC）的CoWoS产能扩张和分配已成为全球AI GPU和AI ASIC营收的关键领先指标。公司计划到2026年底将CoWoS产能再扩大80%，达到约120kwpm，这... | 台积电 CoWoS 产能扩张被视为全球 AI GPU 和 ASIC 收入的关键前瞻指标。计划2026年底将 CoWoS 产能再扩80%至约12万片/月，2027年进一步扩至16-17万片/月。CoWo... | ✅ 匹配良好 | 0.81 |
| 19 | 对比1月和3月的Flow Show数据，BofA私人客户的资产配置发生了哪些变化？这反映了什么风险偏... | 基于上下文，可以比较2026年1月和3月两份Flow Show报告中BofA Private Client的配置变化：  **配置变化：** - **股票配置：** 从1月的64.2% (或图表显示的... | 1月：AUM $4.3万亿，股票64.2%，债券17.6%，现金11%，Mag 7 占17%。3月：AUM 降至 $4.2万亿（缩水 $1000亿），股票降至63.4%（2025年5月以来最低），债券... | ⚠️ 部分匹配 | 0.52 |
| 20 | GS Cyclicals/Defensives配对交易最近的连胜记录是什么？交易台对此的解读和市场成... | 证据不足。上下文中未提供关于“GS Cyclicals/Defensives pair trade”近期连胜的具体细节，也未包含交易台结合市场成交量对该连胜的解读。  来源: 2026-03-26 (... | GS Cyclicals/Defensives 配对连涨7天，是12月初以来最长连胜。但交易台同时指出成交量仅17bn股，低于YTD均值10%，暗示上涨缺乏量能支撑。板块内部分化加剧尤其是半导体和硬件... | ❌ 差异较大 | 0.46 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么？

**实际回答**:
证据不足

来源: 每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md / publish_date_iso: 2073-08-28
来源: TMTB 早间简报 - TMT 突破 --- TMTB Morning Wrap - TMT Breakout_260306214731.md / publish_date_iso: 2026-03-16

引用锚点: output/testset_tradingdesk_weekly_20260316/每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md | 2073-08-28 ; output/testset_tradingdesk_weekly_20260316/每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md | 2073-08-28

**参考答案**:
高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功能设备转型。

**平均分数**: 0.000

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.000 |

### 失败案例 2

**问题**: CRWD盘前为什么大跌？交易台和TMTB Wrap分别提供了什么信息？

**实际回答**:
根据提供的上下文，没有证据表明CRWD（CrowdStrike）在盘前出现大幅下跌，也未提及交易台（trading desk）或TMTB Wrap对CRWD的具体评论。上下文主要讨论了整体市场表现、板块动向及其他个股（如AMZN、MOH）的情况。

证据不足

来源: output/testset_tradingdesk_weekly_20260316/昨夜美股：丑陋.md | publish_date_iso: 2026-03-16/observation_time: 1773619200

引用锚点: output/testset_tradingdesk_weekly_20260316/昨夜美股：丑陋.md | 2026-03-16 ; output/testset_tradingdesk_weekly_20260316/昨夜美股_260303073724.md | 2026-03-16

**参考答案**:
CRWD 盘前跌 -6.5%，是 TMT 板块最大跌幅。背景是安全软件板块整体承压（PANW -5.0%, ZS -4.1%, OKTA -4.0%, NET -3.6%）。交易台前两天提到 RSA 安全软件大会即将举行且 CRWD 有主题演讲，但软件板块多个子领域（MDB, INTU, NOW, WDAY）普遍疲软。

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

### 失败案例 4

**问题**: 3月底和1月初的Flow Show对比，各大资产类别的YTD表现发生了什么逆转？原油和美股的排名变化最突出吗？

**实际回答**:
证据不足。  
提供的上下文中，仅包含一份2026年1月8日《The Flow Show》报告中的YTD资产类别表现数据（截至该日），以及2026年3月16日多份周度报告中的当周或短期表现数据。**缺少2026年3月下旬（late March）的《The Flow Show》报告或任何直接汇总并对比“late March vs. early January”YTD排名的证据**。因此，无法基于上下文比较这两个时点的YTD排名变化，也无法判断石油和美国股票是否发生了最剧烈的逆转。

来源: 美银：The Flow Show-Long Boom, short Bubble.md / publish_date_iso: 2026-01-08

引用锚点: documents/研报/外资交易台：市场宏观-2026 年的重大课题。 --- markets _ macro __ the big questions of 2026_/外资交易台：市场宏观-2026 年的重大课题。 --- markets _ macro __ the big questions of 2026_.md | 2026-01-08 ; /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报/UBS-NVIDIA Corp（NVDA.US）Takeaways From Semis Bus Tour-260302/UBS-NVIDIA Corp（NVDA.US）Takeaways From Semis Bus Tour-260302.md | 2026-01-08

**参考答案**:
最大逆转：原油从1月初 YTD 最差（-1.7%）跃升至3月底 YTD 最佳（+63.4%）；美股从正收益（+1.5%）转为深度负收益（-5.4%）；比特币从1月最佳（+4.1%）降至3月最差（-21.6%）。黄金两期都为正但从 +2.9% 降至 +1.0%。大宗商品 YTD +44.7% 成为仅次于原油的强势品种。

**平均分数**: 0.231

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.154 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 5

**问题**: TMTB Wrap 里盘前涨幅最大的5只股票是什么？跌幅最大的呢？

**实际回答**:
根据上下文，无法确定“TMTB Wrap”具体指哪一天的早报，因为提供的多个文档都包含“TMT Pre-mkt Movers/Shakers”表格，且日期相同。问题未指定具体日期，因此无法给出单一、明确的Top 5榜单。

证据不足

来源: output/testset_tradingdesk_weekly_20260316/TMTB 早间简报 - TMT 突破 --- TMTB Morning Wrap - TMT Breakout_260306214731.md / publish_date_iso: 2026-03-16

引用锚点: output/testset_tradingdesk_weekly_20260316/TMTB 早间简报 - TMT 突破 --- TMTB Morning Wrap - TMT Breakout_260306214731.md | 2026-03-16 ; output/testset_tradingdesk_weekly_20260316/TMTB 早报 - TMT Breakout --- TMTB Morning Wrap - TMT Breakout_260130211519.md | 2026-03-16

**参考答案**:
盘前涨幅前5：U +13.3%、NTES +1.9%、TER +1.4%、AMC +1.2%、LITE +1.0%。跌幅前5：CRWD -6.5%、PANW -5.0%、ZS -4.1%、OKTA -4.0%、NET -3.6%。

**平均分数**: 0.250

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.250 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

