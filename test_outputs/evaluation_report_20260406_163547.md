# RAG 评估系统评估报告
生成时间: 2026-04-06 16:35:47
总测试数: 12

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.687 ⚠️ |
| context_recall | 0.469 ❌ |
| context_precision | 0.318 ❌ |
| context_entities_recall | N/A |
| answer_relevancy | 0.146 ❌ |
| entity_match | 0.875 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | TMTB早盘综述中，2026年3月27日美股期货跌了多少？亚洲隔夜表现中哪些市场走强？ | 根据上下文，在2026年3月27日的TMTB Morning Wrap中： 1. 美国期货下跌了55个基点（-55bps）。 2. 隔夜表现优异的亚洲市场包括：TPX（+0.19%）、恒生指数（+0.... | 2026年3月27日美股期货下跌55个基点（S&P -0.38%, Nasdaq -0.59%, Russell -0.57%）。亚洲隔夜中，深圳综指 +1.29% 涨幅最大，上证 +0.63%、HS... | ✅ 匹配良好 | 0.80 |
| 2 | TMTB Wrap 里盘前涨幅最大的5只股票是什么？跌幅最大的呢？ | 根据上下文，无法确定问题中“TMTB Wrap”的具体日期，因此无法提供该特定日期的盘前涨跌幅前五名。上下文提供了多个不同日期的TMTB早报数据，但问题未指明具体是哪一份报告。  证据不足  来源: ... | 盘前涨幅前5：U +13.3%、NTES +1.9%、TER +1.4%、AMC +1.2%、LITE +1.0%。跌幅前5：CRWD -6.5%、PANW -5.0%、ZS -4.1%、OKTA -... | ❌ 差异较大 | 0.22 |
| 3 | Unity (U) 在TMTB早盘综述中的业绩表现如何？Vector增长和EBITDA利润率分别是多... | 根据上下文，在TMTB Morning Wrap中提到的Unity关键绩效指标如下：  1. **营收**：中点值为5.065亿美元，同比增长16.4%（上一季度同比增长10.1%），高于华尔街预期的... | Unity 的 Vector 业务环比增长 +41%；收入 $506.5M，同比 +16.4%；EBITDA $123.25M，同比 +57.9%，利润率 26.2%。公司同时宣布剥离 ironSou... | ⚠️ 部分匹配 | 0.62 |
| 4 | TMT交易台3月25日对半导体板块的情绪如何？MU的相对表现有什么异常？ | 基于上下文，无法确定TMT交易台在3月25日对半导体板块的具体情绪，也无法确定MU（美光科技）当日相对表现有何异常。  **理由如下：** 1. 关于“3月25日半导体情绪”：上下文中唯一提及“半导体... | 交易台指出半导体+硬件板块内部分化加剧（dispersion elevated）。MU 5日相对 SOX 指数跑输约20个点，是2011年以来最大的5日相对弱势。内存板块整体疲软（SNDK, MU 均... | ⚠️ 部分匹配 | 0.60 |
| 5 | TMT交易台提到了哪些'令人沮丧'的股票？GOOG近期走势如何？ | 根据上下文，TMT交易台将DASH和SPOT描述为“令人沮丧的”股票。关于GOOG的表现，上下文指出其“继续走弱”，并且在报告日（2026年3月26日）前一天录得了“自六月以来最差单日表现”。  来源... | 交易台用'really frustrating'形容 DASH 和 SPOT。GOOG 被描述为'continues to leak lower'（持续阴跌）。与此同时 MRVL 表现相对强势，HPE... | ✅ 匹配良好 | 0.89 |
| 6 | 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么... | 证据不足  来源：Goldman Sachs Global Investment Research / 2026-03-16  引用锚点: output/testset_tradingdesk_wee... | 高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功... | ❌ 差异较大 | 0.09 |
| 7 | TMTB早盘综述中关于Anthropic有哪些重要新闻？包括估值、IPO计划和法律事件。 | 根据上下文，TMTB Morning Wrap 中关于 Anthropic 的主要新闻报道如下：  1. **IPO 计划**：Anthropic 被报道称正在考虑最早于10月进行首次公开募股（IPO... | TMTB 报道 Anthropic 三条重要新闻：1) 发布新模型 'Claude Mythos'，被描述为性能上的'step change'，但有3000个未发布资产被泄露；2) 考虑最早10月IP... | ❌ 差异较大 | 0.32 |
| 8 | OpenAI的ChatGPT广告业务在TMTB报告中表现如何？SoftBank对OpenAI的总投资... | 根据上下文：  1. **OpenAI的ChatGPT广告业务表现**：OpenAI的ChatAI广告试点在推出仅六周后，年化收入已超过1亿美元，且已获得超过600家广告主，并计划在四月推出自助广告平... | ChatGPT 广告试点6周内年化收入超过 $1亿（仅向不到20%的美国免费用户展示），已获600+广告商，计划4月推出自助广告平台。SoftBank 为 OpenAI 股权提供 $400亿过桥贷款（... | ⚠️ 部分匹配 | 0.79 |
| 9 | CRWD盘前为什么大跌？交易台和TMTB Wrap分别提供了什么信息？ | 根据提供的上下文，无法回答“Why did CRWD drop heavily pre-market?”这个问题。上下文中没有提及CRWD（CrowdStrike）在盘前大幅下跌的具体原因。  关于交... | CRWD 盘前跌 -6.5%，是 TMT 板块最大跌幅。背景是安全软件板块整体承压（PANW -5.0%, ZS -4.1%, OKTA -4.0%, NET -3.6%）。交易台前两天提到 RSA ... | ❌ 差异较大 | 0.32 |
| 10 | 最近市场发生了什么大事？交易台情绪怎么样？ | 基于上下文，近期市场动态和交易台情绪如下：  **市场动态：** - **指数表现与焦点转移：** 截至2026年3月26日，NDX（纳斯达克100指数）当日上涨70个基点，本周上涨约1%，市场出现从... | 近期市场主要动态：NDX 先涨70bps（3/25）后期货跌55bps（3/27），成交量低于均值10%。BofA 牛熊指标从8.4降至7.4，资金大规模流出美股（$23.6bn）和黄金（$6.3bn... | ❌ 差异较大 | 0.46 |
| 11 | 外资交易台对2026年GDP增速和消费者前景的共识是什么？哪些领域存在分歧？ | 根据提供的上下文，无法确定外资交易台对2026年GDP增长和消费者展望的共识具体是什么，也无法识别其内部的分歧点。上下文仅包含高盛（Goldman Sachs）一家机构的观点，提及其对2026年美国G... | 外资交易台以Q&A形式集合宏观、消费、地产、政策、债券等多团队观点。讨论覆盖 GDP 增速路径、美国消费者前景、房地产市场、政策变化、联邦赤字、债市、估值、AI 盈利加速和投资者仓位。核心特点是多视角... | ❌ 差异较大 | 0.38 |
| 12 | GS Cyclicals/Defensives配对交易最近的连胜记录是什么？交易台对此的解读和市场成... | 证据不足。上下文中未提供关于“GS Cyclicals/Defensives pair trade”近期连胜的具体细节，也未包含交易台结合市场成交量对此的解读。  来源: 2026-03-26 (pu... | GS Cyclicals/Defensives 配对连涨7天，是12月初以来最长连胜。但交易台同时指出成交量仅17bn股，低于YTD均值10%，暗示上涨缺乏量能支撑。板块内部分化加剧尤其是半导体和硬件... | ⚠️ 部分匹配 | 0.51 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 高盛对AI agent（如OpenClaw）在PC出货量中的影响怎么看？2026年PC市场预期是什么？

**实际回答**:
证据不足

来源：Goldman Sachs Global Investment Research / 2026-03-16

引用锚点: output/testset_tradingdesk_weekly_20260316/每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md | 2073-08-28 ; output/testset_tradingdesk_weekly_20260316/每周资金流向：流向中国内地的外资速度加快-Weekly Fund Flows_ Faster Foreign Flows to Mainland China.md | 2073-08-28

**参考答案**:
高盛认为 AI agent（如 OpenClaw）尚不足以改变 2026 年 PC 出货量的下降趋势，预计出货量将出现两位数百分比下滑。但新兴 AI 应用场景将推动产品组合向更高 ASP 的 AI 功能设备转型。

**平均分数**: 0.086

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.429 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 0.000 |

### 失败案例 2

**问题**: TMTB Wrap 里盘前涨幅最大的5只股票是什么？跌幅最大的呢？

**实际回答**:
根据上下文，无法确定问题中“TMTB Wrap”的具体日期，因此无法提供该特定日期的盘前涨跌幅前五名。上下文提供了多个不同日期的TMTB早报数据，但问题未指明具体是哪一份报告。

证据不足

来源: output/testset_tradingdesk_weekly_20260316/TMTB 早间简报 - TMT 突破 --- TMTB Morning Wrap - TMT Breakout_260306214731.md / publish_date_iso: 2026-03-16

引用锚点: output/testset_tradingdesk_weekly_20260316/TMTB 早间简报 - TMT 突破 --- TMTB Morning Wrap - TMT Breakout_260306214731.md | 2026-03-16 ; output/testset_tradingdesk_weekly_20260316/TMTB 早报 - TMT Breakout --- TMTB Morning Wrap - TMT Breakout_260130211519.md | 2026-03-16

**参考答案**:
盘前涨幅前5：U +13.3%、NTES +1.9%、TER +1.4%、AMC +1.2%、LITE +1.0%。跌幅前5：CRWD -6.5%、PANW -5.0%、ZS -4.1%、OKTA -4.0%、NET -3.6%。

**平均分数**: 0.215

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.077 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 3

**问题**: CRWD盘前为什么大跌？交易台和TMTB Wrap分别提供了什么信息？

**实际回答**:
根据提供的上下文，无法回答“Why did CRWD drop heavily pre-market?”这个问题。上下文中没有提及CRWD（CrowdStrike）在盘前大幅下跌的具体原因。

关于交易台（trading desk）和TMTB Wrap提供的背景：
1.  **交易台（trading desk）** 提供的背景（2026年3月16日发布的报告）主要描述了市场整体状况，包括：市场消化地缘政治风险、出现“逆向”走势、比特币波动带动相关股票、油价上涨但石油股反应平淡、利率上升的原因分析以及ISM制造业数据。这些是宏观市场背景，未具体指向CRWD。
2.  **上下文未提供TMTB Wrap的任何信息**。

因此，对于CRWD盘前重挫的原因，证据不足。上下文中未包含TMTB Wrap的观点。

来源: 昨夜美股_260303073724.md / publish_date_iso: 2026-03-16, observation_time: 1773619200；来源: 昨夜美股：丑陋.md / publish_date_iso: 2026-03-16, observation_time: 1773619200

引用锚点: output/testset_tradingdesk_weekly_20260316/昨夜美股_260303073724.md | 2026-03-16 ; output/testset_tradingdesk_weekly_20260316/昨夜美股：丑陋.md | 2026-03-16

**参考答案**:
CRWD 盘前跌 -6.5%，是 TMT 板块最大跌幅。背景是安全软件板块整体承压（PANW -5.0%, ZS -4.1%, OKTA -4.0%, NET -3.6%）。交易台前两天提到 RSA 安全软件大会即将举行且 CRWD 有主题演讲，但软件板块多个子领域（MDB, INTU, NOW, WDAY）普遍疲软。

**平均分数**: 0.315

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.577 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 4

**问题**: TMTB早盘综述中关于Anthropic有哪些重要新闻？包括估值、IPO计划和法律事件。

**实际回答**:
根据上下文，TMTB Morning Wrap 中关于 Anthropic 的主要新闻报道如下：

1. **IPO 计划**：Anthropic 被报道称正在考虑最早于10月进行首次公开募股（IPO）。
2. **法律事件**：Anthropic 与美国国防部（DoD）之间存在持续争议，国防部将 Anthropic 视为供应链风险，并且国防部表示目前没有与 Anthropic 进行积极谈判。

上下文中没有提及 Anthropic 的具体估值信息。

来源 + 时间锚点：
- TMTB Morning Wrap - TMT Breakout_260327 (publish_date_iso: 2026-03-27)
- TMTB Morning Wrap - TMT Breakout_260306214731 (publish_date_iso: 2026-03-16)

引用锚点: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/研报/InferenceX v2：NVIDIA Blackwell 对阵 AMD 对阵 Hopper —— 原名 InferenceMAX --- InferenceX v2_ NVIDIA Blackwell Vs AMD vs Hopper - Formerly InferenceMAX.pdf-72453165-22c6-4b00-b71d-3ea61a754bbf/InferenceX v2：NVIDIA Blackwell 对阵 AMD 对阵 Hopper —— 原名 InferenceMAX --- InferenceX v2_ NVIDIA Blackwell Vs AMD vs Hopper - Formerly InferenceMAX.md | 2026-03-16 ; output/testset_tradingdesk_weekly_20260316/TMTB 早报 - TMT Breakout --- TMTB Morning Wrap - TMT Breakout_260130211519.md | 2026-03-16

**参考答案**:
TMTB 报道 Anthropic 三条重要新闻：1) 发布新模型 'Claude Mythos'，被描述为性能上的'step change'，但有3000个未发布资产被泄露；2) 考虑最早10月IPO，估值 $3800亿，可能融资超 $600亿；3) 法院下令阻止五角大楼对 Anthropic 的国家安全威胁认定。

**平均分数**: 0.320

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.600 |
| context_recall | 0.000 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 5

**问题**: 外资交易台对2026年GDP增速和消费者前景的共识是什么？哪些领域存在分歧？

**实际回答**:
根据提供的上下文，无法确定外资交易台对2026年GDP增长和消费者展望的共识具体是什么，也无法识别其内部的分歧点。上下文仅包含高盛（Goldman Sachs）一家机构的观点，提及其对2026年美国GDP增长的预测（2.8%，高于2.1%的共识）及其宏观背景看法，但未提供其他交易台的对比观点或关于消费者展望的具体讨论。

证据不足

来源: 外资交易台：市场宏观-2026 年的重大课题 / 2026-03-16

引用锚点: output/testset_tradingdesk_weekly_20260316/外资交易台：市场宏观-2026 年的重大课题。 --- markets _ macro __ the big questions of 2026_.md | 2026-03-16 ; output/testset_tradingdesk_weekly_20260316/外资交易台：市场宏观-2026 年的重大课题。 --- markets _ macro __ the big questions of 2026_.md | 2026-03-16

**参考答案**:
外资交易台以Q&A形式集合宏观、消费、地产、政策、债券等多团队观点。讨论覆盖 GDP 增速路径、美国消费者前景、房地产市场、政策变化、联邦赤字、债市、估值、AI 盈利加速和投资者仓位。核心特点是多视角协作分析（'circled the wagons'），关注波动率指标和仓位数据。

**平均分数**: 0.379

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.562 |
| context_recall | 0.333 |
| context_precision | 0.000 |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

