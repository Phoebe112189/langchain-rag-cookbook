# RAG 评估系统评估报告
生成时间: 2026-04-02 16:37:39
总测试数: 20

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 ❌ |
| context_recall | 0.000 ❌ |
| context_precision | N/A |
| context_entities_recall | N/A |
| answer_relevancy | 0.000 ❌ |
| entity_match | 0.825 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | TMTB早盘综述中，2026年3月27日美股期货跌了多少？亚洲隔夜表现中哪些市场走强？ | 错误: (psycopg2.OperationalError) SSL SYSCALL error: EOF detected  [SQL: SELECT langchain_pg_embedding... | 2026年3月27日美股期货下跌55个基点（S&P -0.38%, Nasdaq -0.59%, Russell -0.57%）。亚洲隔夜中，深圳综指 +1.29% 涨幅最大，上证 +0.63%、HS... | ❌ 差异较大 | 0.25 |
| 2 | TMTB Wrap 里盘前涨幅最大的5只股票是什么？跌幅最大的呢？ |   Based on the TMTB Morning Wrap context provided, here are the top 5 pre-market winners and losers:... | 盘前涨幅前5：U +13.3%、NTES +1.9%、TER +1.4%、AMC +1.2%、LITE +1.0%。跌幅前5：CRWD -6.5%、PANW -5.0%、ZS -4.1%、OKTA -... | ❌ 差异较大 | 0.25 |
| 3 | Unity (U) 在TMTB早盘综述中的业绩表现如何？Vector增长和EBITDA利润率分别是多... |   Based on the provided context, I cannot answer your question. The context only contains informatio... | Unity 的 Vector 业务环比增长 +41%；收入 $506.5M，同比 +16.4%；EBITDA $123.25M，同比 +57.9%，利润率 26.2%。公司同时宣布剥离 ironSou... | ❌ 差异较大 | 0.00 |
| 4 | TMT交易台3月25日对半导体板块的情绪如何？MU的相对表现有什么异常？ |   基于提供的上下文，我无法准确回答您的问题。  **原因如下：**  1. **时间不匹配**：您询问的是2026年3月25日的情况，但上下文提供的是：    - 2026年3月26日的GS US ... | 交易台指出半导体+硬件板块内部分化加剧（dispersion elevated）。MU 5日相对 SOX 指数跑输约20个点，是2011年以来最大的5日相对弱势。内存板块整体疲软（SNDK, MU 均... | ❌ 差异较大 | 0.12 |
| 5 | TMT交易台提到了哪些'令人沮丧'的股票？GOOG近期走势如何？ |   根据上下文：  **令人沮丧的股票：** TMT交易台将 **DASH（DoorDash）** 和 **SPOT（Spotify）** 描述为"really frustrating stocks"... | 交易台用'really frustrating'形容 DASH 和 SPOT。GOOG 被描述为'continues to leak lower'（持续阴跌）。与此同时 MRVL 表现相对强势，HPE... | ❌ 差异较大 | 0.25 |
| 6 | 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么... |   ## 高盛对AI代理（如OpenClaw）及2026年PC市场的观点  根据高盛研究部门的观点：  ### 对AI代理（如OpenClaw）的看法  高盛认为，像OpenClaw这样的AI代理需求... | 高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功... | ❌ 差异较大 | 0.25 |
| 7 | BofA Flow Show 3月27日当周，美股资金净流出了多少？黄金和短久期债券分别有什么异常流... |   抱歉，所提供的上下文信息不足以回答该问题。 | 当周美股资金净流出 $23.6bn（13周最大）。黄金流出 $6.3bn（2025年10月以来最大）。短久期债券（<4年）流入 $13.3bn（史上第3大）。长久期债券（>6年）流出 $4.7bn（2... | ❌ 差异较大 | 0.00 |
| 8 | BofA Bull & Bear指标从多少降至多少？这个信号变化意味着什么？历史上类似信号后3个月平... |   ## 回答  ### 1. BofA Bull & Bear指标的变化  根据上下文，该指标从 **9.4 下降至 9.2**（"Dips to 9.2 from 9.4"）。  ### 2. 这... | BofA Bull & Bear 指标从 8.4 骤降至 7.4，为2025年7月以来最低。此前的逆向'卖出信号'结束（自12月17日以来 SPX -5%，峰谷跌幅 -7%）。历史上类似信号结束后3个... | ❌ 差异较大 | 0.25 |
| 9 | 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相... |   抱歉，您提供的上下文是空的，没有包含关于BofA Bull & Bear指标的任何信息。  由于缺乏必要的上下文，我无法回答以下问题： - 2026年1月初的BofA Bull & Bear指标水... | 1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结... | ❌ 差异较大 | 0.00 |
| 10 | BofA私人客户（$4.2万亿AUM）的资产配置在3月底有什么变化？股票占比降至多少？ |   抱歉，所提供的上下文信息不足以回答该问题。 | 3月底 BofA 私人客户（$4.2万亿AUM）配置：股票 63.4%（2025年5月以来最低），债券 18.4%（2025年6月以来最高），现金 10.9%（2025年5月以来最高）。整体显示客户在... | ❌ 差异较大 | 0.25 |
| 11 | TMTB早盘综述中关于Anthropic有哪些重要新闻？包括估值、IPO计划和法律事件。 |   ## 答案  **上下文不足以回答这个问题。**  提供的上下文没有包含关于"TMTB Morning Wrap"或任何涉及以下内容的信息：  1. **Anthropic的估值** - 上下文未... | TMTB 报道 Anthropic 三条重要新闻：1) 发布新模型 'Claude Mythos'，被描述为性能上的'step change'，但有3000个未发布资产被泄露；2) 考虑最早10月IP... | ❌ 差异较大 | 0.25 |
| 12 | OpenAI的ChatGPT广告业务在TMTB报告中表现如何？SoftBank对OpenAI的总投资... |   抱歉，所提供的上下文为空，未包含关于 OpenAI 的 ChatGPT 广告业务在 TMTB（The Marketing Technology Business）方面的表现，以及 SoftBank... | ChatGPT 广告试点6周内年化收入超过 $1亿（仅向不到20%的美国免费用户展示），已获600+广告商，计划4月推出自助广告平台。SoftBank 为 OpenAI 股权提供 $400亿过桥贷款（... | ❌ 差异较大 | 0.25 |
| 13 | 3月底和1月初的Flow Show对比，各大资产类别的YTD表现发生了什么逆转？原油和美股的排名变化... |   基于提供的上下文，我无法回答这个问题。  **原因：** 上下文只提供了截至2026年1月21日（week ended 01/21/2026）的数据，包括： - Table 2: Cumulati... | 最大逆转：原油从1月初 YTD 最差（-1.7%）跃升至3月底 YTD 最佳（+63.4%）；美股从正收益（+1.5%）转为深度负收益（-5.4%）；比特币从1月最佳（+4.1%）降至3月最差（-21... | ❌ 差异较大 | 0.25 |
| 14 | 最近交易台和研报中，NVIDIA的竞争格局怎么看？护城河是否在缩小？ASIC和AMD份额分别是多少？ |   ## NVIDIA 竞争格局分析  ### 竞争壁垒（Moats）是否缩小？  **是的，壁垒有所削弱。** 根据研究笔记：  > "We would say that the moats hav... | NVIDIA 收入份额约 85%，ASIC 略高于 10%，AMD 略低于 5%。护城河确实有所削弱，主要因前沿模型开发商规模增大并采取架构无关策略。但调研显示客户仍偏好 NVIDIA，最大的两家 A... | ❌ 差异较大 | 0.25 |
| 15 | CRWD盘前为什么大跌？交易台和TMTB Wrap分别提供了什么信息？ |   基于提供的上下文，我无法找到CRWD（CrowdStrike）盘前大幅下跌的具体原因。  **上下文提供的信息：**  1. **TMTB早报中的数据**：显示CRWD在盘前交易中下跌6.5%，是... | CRWD 盘前跌 -6.5%，是 TMT 板块最大跌幅。背景是安全软件板块整体承压（PANW -5.0%, ZS -4.1%, OKTA -4.0%, NET -3.6%）。交易台前两天提到 RSA ... | ❌ 差异较大 | 0.25 |
| 16 | 最近市场发生了什么大事？交易台情绪怎么样？ |   抱歉，上下文没有提供关于市场最近情况或交易台情绪的任何信息。  您的问题询问的是：  1. 市场最近发生了什么（What's been happening in the market lately... | 近期市场主要动态：NDX 先涨70bps（3/25）后期货跌55bps（3/27），成交量低于均值10%。BofA 牛熊指标从8.4降至7.4，资金大规模流出美股（$23.6bn）和黄金（$6.3bn... | ❌ 差异较大 | 0.25 |
| 17 | 外资交易台对2026年GDP增速和消费者前景的共识是什么？哪些领域存在分歧？ |   # 回答  根据提供的上下文，我无法找到关于“2026年GDP增长和消费者前景的外汇交易台共识”的信息。  上下文主要涵盖以下内容：  1. **Netflix (NFLX)** - 关于其价格调... | 外资交易台以Q&A形式集合宏观、消费、地产、政策、债券等多团队观点。讨论覆盖 GDP 增速路径、美国消费者前景、房地产市场、政策变化、联邦赤字、债市、估值、AI 盈利加速和投资者仓位。核心特点是多视角... | ❌ 差异较大 | 0.25 |
| 18 | 台积电的CoWoS产能扩张对AI GPU收入有什么指示意义？非台积电的产能来自谁？ |   Based on the provided context, I cannot answer this question. The context does not contain informa... | 台积电 CoWoS 产能扩张被视为全球 AI GPU 和 ASIC 收入的关键前瞻指标。计划2026年底将 CoWoS 产能再扩80%至约12万片/月，2027年进一步扩至16-17万片/月。CoWo... | ❌ 差异较大 | 0.25 |
| 19 | 对比1月和3月的Flow Show数据，BofA私人客户的资产配置发生了哪些变化？这反映了什么风险偏... |   基于提供的上下文，我无法完整回答这个问题，因为上下文没有提供足够的January和March Flow Show数据对比信息。  **上下文中的可用信息：**  从上下文中我可以看到：  1. *... | 1月：AUM $4.3万亿，股票64.2%，债券17.6%，现金11%，Mag 7 占17%。3月：AUM 降至 $4.2万亿（缩水 $1000亿），股票降至63.4%（2025年5月以来最低），债券... | ❌ 差异较大 | 0.25 |
| 20 | GS Cyclicals/Defensives配对交易最近的连胜记录是什么？交易台对此的解读和市场成... |   根据提供的信息，我可以回答您的问题：  ## GS Cyclicals/Defensives 对冲交易的近期连胜纪录  **连胜天数：7天**  这是自12月初以来最长的连胜纪录。  ## 市场成... | GS Cyclicals/Defensives 配对连涨7天，是12月初以来最长连胜。但交易台同时指出成交量仅17bn股，低于YTD均值10%，暗示上涨缺乏量能支撑。板块内部分化加剧尤其是半导体和硬件... | ❌ 差异较大 | 0.25 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: Unity (U) 在TMTB早盘综述中的业绩表现如何？Vector增长和EBITDA利润率分别是多少？

**实际回答**:


Based on the provided context, I cannot answer your question. The context only contains information about NVIDIA (NVDA), including trading data, key metrics, and financial statements. There is no information about Unity or Vector, nor is there any mention of "TMTB Morning Wrap" in the provided context.

The context shows NVIDIA's:
- Trading data (52-week range, market cap, shares outstanding, etc.)
- Income statement from 01/24 to 01/31E
- Profitability metrics like EBIT margin, ROIC, EV/EBITDA, and P/E ratios

However, there is no data regarding Unity's key performance metrics or Vector growth and EBITDA margin.

**参考答案**:
Unity 的 Vector 业务环比增长 +41%；收入 $506.5M，同比 +16.4%；EBITDA $123.25M，同比 +57.9%，利润率 26.2%。公司同时宣布剥离 ironSource 和 Supersonic。盘前股价涨 +13.3%。

**平均分数**: 0.000

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.000 |

### 失败案例 2

**问题**: BofA Flow Show 3月27日当周，美股资金净流出了多少？黄金和短久期债券分别有什么异常流动？

**实际回答**:


抱歉，所提供的上下文信息不足以回答该问题。

**参考答案**:
当周美股资金净流出 $23.6bn（13周最大）。黄金流出 $6.3bn（2025年10月以来最大）。短久期债券（<4年）流入 $13.3bn（史上第3大）。长久期债券（>6年）流出 $4.7bn（2020年3月以来最大）。现金流出 $35.0bn（10周以来首次且最大）。材料板块流出 $10.5bn（史上最大）。

**平均分数**: 0.000

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.000 |

### 失败案例 3

**问题**: 2026年1月初的BofA Flow Show中，Bull & Bear指标处于什么水平？与3月底相比变化了多少？这对市场定位意味着什么？

**实际回答**:


抱歉，您提供的上下文是空的，没有包含关于BofA Bull & Bear指标的任何信息。

由于缺乏必要的上下文，我无法回答以下问题：
- 2026年1月初的BofA Bull & Bear指标水平
- 与2026年3月底的变化情况
- 这对投资定位的暗示

如果您能提供相关的上下文信息（例如新闻文章、报告或数据），我将很乐意帮助您回答这个问题。

**参考答案**:
1月初 Bull & Bear 指标为 9.0（极度看多），全球 98% 国家指数在200日均线上方，基金经理现金仓位创纪录低点 3.3%。至3月底指标骤降至 7.4（降了1.6个点），逆向卖出信号结束。这意味着市场在不到3个月内从极度乐观转向谨慎防御，定位从满仓做多转为减仓避险。

**平均分数**: 0.000

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.000 |

### 失败案例 4

**问题**: TMT交易台3月25日对半导体板块的情绪如何？MU的相对表现有什么异常？

**实际回答**:


基于提供的上下文，我无法准确回答您的问题。

**原因如下：**

1. **时间不匹配**：您询问的是2026年3月25日的情况，但上下文提供的是：
   - 2026年3月26日的GS US TMT quick hits
   - 2026年3月9日的美国半导体报告

2. **缺乏具体信息**：上下文3月26日的部分确实提到了半导体板块（"elevated dispersion - esp in Semis + HW this week"）以及内存板块（"what's the feedback on Memory today (SNDK, MU)"），但**没有具体说明TMT Trading Desk在3月25日对半导体的情绪**，也**没有提及MU的相对表现有何不寻常之处**。

3. **上下文中的相关信息**：仅提到本周半导体和硬件板块分化加剧，以及内存板块（SNRK、MU）的反馈，但未详细说明。

**结论**：提供的上下文不足以回答您关于2026年3月25日TMT Trading Desk对半导体的具体情绪以及MU相对表现的问题。

**参考答案**:
交易台指出半导体+硬件板块内部分化加剧（dispersion elevated）。MU 5日相对 SOX 指数跑输约20个点，是2011年以来最大的5日相对弱势。内存板块整体疲软（SNDK, MU 均弱）。当日 NDX +70bps，成交量低于 YTD 均值 10%。

**平均分数**: 0.125

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.500 |

### 失败案例 5

**问题**: TMTB早盘综述中，2026年3月27日美股期货跌了多少？亚洲隔夜表现中哪些市场走强？

**实际回答**:
错误: (psycopg2.OperationalError) SSL SYSCALL error: EOF detected

[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID ORDER BY distance ASC 
 LIMIT %(param_1)s]
[parameters: {'embedding_1': '[0.02874755859375,0.0035457611083984375,0.041412353515625,-0.00875091552734375,0.05615234375,0.001888275146484375,0.00931549072265625,-0.067321777343 ... (19055 characters truncated) ... ,-0.001682281494140625,0.043212890625,-0.0191497802734375,0.032867431640625,-0.03131103515625,0.0250244140625,0.0360107421875,-0.0008473396301269531]', 'collection_id_1': UUID('360e31a7-4e65-4393-a5ad-804c1164ccfb'), 'param_1': 20}]
(Background on this error at: https://sqlalche.me/e/20/e3q8)

**参考答案**:
2026年3月27日美股期货下跌55个基点（S&P -0.38%, Nasdaq -0.59%, Russell -0.57%）。亚洲隔夜中，深圳综指 +1.29% 涨幅最大，上证 +0.63%、HSCEI +0.76%、恒指 +0.38% 也走强。日经 -0.43%、台湾 TAIEX -0.68%、韩国 KOSPI -0.4% 表现较弱。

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

