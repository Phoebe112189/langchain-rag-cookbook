# RAG 评估系统评估报告
生成时间: 2026-03-17 16:55:50
总测试数: 20

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.791 ⚠️ |
| context_recall | 0.112 ❌ |
| context_precision | 0.000 ❌ |
| context_entities_recall | 0.000 ❌ |
| answer_relevancy | 0.051 ❌ |
| entity_match | 1.000 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | 在与CFO交流后，报告对哪些方面最乐观？公司如何解释超大规模云资本开支的可持续性、网络业务目标和毛利... | 根据提供的上下文，无法回答该问题。上下文虽然涉及了AI云服务毛利率、超大规模企业资本支出（capex）和网络路线图等话题，但没有具体说明一份“报告”在“会见CFO后”对哪些领域变得最为乐观，也没有阐述... | We met with NVDA CFO Colette Kress during our bus tour and came away bullish on NVDA's networking gr... | ❌ 差异较大 | 0.47 |
| 2 | NVDA如何描述Blackwell+Rubin的积压需求、2027年建设节奏与融资方式？对长期毛利率... | 根据提供的上下文，无法回答关于“Blackwell+Rubin backlog, the 2027 buildout pace, financing structures, and its long-... | - NVDA suggested it has seen upside to the \(500B backlog number for Blackwell +Rubin, but does not ... | ❌ 差异较大 | 0.49 |
| 3 | 管理层如何描述网络业务的规模地位与年内目标？数据中心收入结构如何分布且长期趋势是什么？ | 根据提供的上下文，无法回答该问题。    上下文主要涉及：   1. 美银对 Ciena 的评级上调，提到其受益于云数据中心建设带来的光学需求，以及收入增长指引和积压订单情况。   2. 微软数据中心... | - NVDA is seeing a strong momentum in networking - with the company suggesting at earnings it is alr... | ❌ 差异较大 | 0.46 |
| 4 | 为了应对供应链与HBM供给，NVDA采取了哪些做法，特别是围绕Vera Rubin？ | 根据提供的上下文，无法回答该问题。  上下文主要讨论了英伟达（NVDA）Vera Rubin平台的发布时间可能提前、与Meta的供应协议、以及台积电（TSMC）CoWoS产能的扩张计划。然而，文中没有... | - On the supply chain, NVDA highlighted the strong increase in purchase commitments, but noted that ... | ❌ 差异较大 | 0.46 |
| 5 | 报告中NVDA对现金流灵活性、竞争格局与人才/AI工具的态度是什么？ | 根据提供的上下文，报告没有直接提及英伟达（NVDA）自身对现金流灵活性、竞争以及人才/AI工具的具体看法。上下文主要聚焦于摩根士丹利对NVDA股票的分析和评级，以及一则关于美国可能对AI芯片出口实施新... | - NVDA wants to maintain FCF flexibility to ensure it can remain nimble with supporting the ecosyste... | ⚠️ 部分匹配 | 0.50 |
| 6 | InferenceXv2本次发布新增了哪些基准覆盖与测试能力？为何强调解耦推理与宽专家并行？ | 根据提供的上下文，无法回答该问题。上下文主要讨论了AI推理（Inference）与训练（Training）的区别、内存瓶颈（特别是KV Cache问题）、数据中心考虑因素以及Meta的网络架构创新（如... | With today’s release, InferenceXv2 is now the first suite to benchmark the Blackwell Ultra GB300 NVL... | ❌ 差异较大 | 0.42 |
| 7 | 报告如何论证2026年见顶的情景缺乏证据，并由此得出什么投资周期判断？ | 根据提供的上下文，无法回答该问题。    上下文主要讨论了利率策略交易、微软的AI投资周期、经济增长动量与资产回报的关系、市场估值以及2026年的市场展望和主题，但并未包含任何关于“报告如何论证202... | Further, the scenario that sees 2026 peaking is just not in evidence - very much the opposite - from... | ⚠️ 部分匹配 | 0.50 |
| 8 | 报告认为护城河为何有所侵蚀，但仍为何偏好NVIDIA？ | 根据提供的上下文，无法回答“Why does the report say the moats have eroded somewhat, yet still show preference for ... | We would say that the moats have eroded a little bit, mostly because of the scale of the frontier mo... | ⚠️ 部分匹配 | 0.58 |
| 9 | 作者如何看待AI处理器供给可能缓解的情景及其对NVIDIA市场份额的影响？ | 根据提供的上下文，无法直接回答作者对AI处理器供应限制可能缓解的看法，以及这对英伟达市场份额的影响。上下文主要讨论了AI服务器供应链的紧张与缓解周期、行业合作、组件市场动态以及技术趋势（如Agenti... | Supply constraints on AI processors may ease in the next few months, which may well favor NVIDIA. To... | ⚠️ 部分匹配 | 0.58 |
| 10 | Citi对各终端市场需求与板块节奏的判断是什么？哪些公司被视为核心AI持仓或相对受益？ | 根据提供的上下文，无法回答您的问题。  上下文虽然包含了一些与人工智能（AI）、行业周期和特定公司（如DELL、TSMC、Microsoft）相关的讨论片段，但它并未系统性地阐述花旗（Citi）对各个... | We recap 4Q25 earnings and update our coverage rankings (see Figure 1). Demand from the Data Center ... | ❌ 差异较大 | 0.41 |
| 11 | 供应链调研显示台积电在产能扩张与资本开支上有哪些关键上修依据？ | 根据上下文，支持台积电（TSMC）产能扩张和资本支出（capex）提升观点的供应链证据主要来自其客户和云服务提供商（CSPs）的直接验证，具体如下：  1. **客户与CSP的直接需求验证**：管理层... | Our TSMC "fab plan research" suggests more aggressive expansion: We recently spoke to TSMC's equipme... | ❌ 差异较大 | 0.33 |
| 12 | 报告如何解释台积电从资本开支到收入的转化加速？哪些环节的周期被缩短？ | 根据提供的上下文，报告并未直接解释台积电（TSMC）如何实现更快的资本支出到收入转化（faster capex-to-revenue conversion），也没有具体说明哪些步骤的周期时间缩短了。 ... | TSMC's "capex to revenue" conversion also accelerates: In sum, from first capex dollar to full reven... | ❌ 差异较大 | 0.48 |
| 13 | 为何报告认为先进制程利用率将持续紧张并推动价格上行？ | 根据提供的上下文，无法回答该问题。上下文主要讨论了智能手机市场对先进制程的稳定需求、ASML在中国市场的业务变化、TSMC的盈利能力展望以及摩根士丹利对博通（AVGO）的评级分析，但并未提及任何关于“... | As a result, we saw 5/4nm capacity already running at ≥ 120% utilization rate in 2025, driven by str... | ❌ 差异较大 | 0.46 |
| 14 | 在先进封装之外，SolC扩产路径与潜在客户结构是什么？ | 根据提供的上下文，无法回答关于“SolC扩展路径”及其“预期用户”的问题。上下文虽然多次提到“SolC”（可能指代“System on Integrated Chips”或类似技术）是先进封装技术的一... | Besides CoWoS, we also see SolC expansion being a key focus area for TSMC in coming years. By the en... | ❌ 差异较大 | 0.48 |
| 15 | 报告如何描述CoWoS扩产对行业的指示意义，以及非台积电产能的预期增长？ | 根据提供的上下文，报告对CoWoS扩产的信号意义和非台积电容量的预期增长描述如下：  **1. 关于CoWoS扩产的信号意义：** 报告将台积电的CoWoS产能扩张描述为**先进封装正成为另一个增长引... | TSMC's CoWoS capacity expansion and allocation has emerged as a key leading indicator for global AI ... | ⚠️ 部分匹配 | 0.60 |
| 16 | 该报告为何认为云与超大规模数据中心资本开支将长期高位？哪些云厂商的指引支持这一判断？ | 根据上下文，报告预期云和超大规模数据中心的资本支出（capex）将保持结构性高位，主要基于以下原因：  1. **持续强劲的数据中心市场需求**：UBS Evidence Lab的全球数据中心监测显示... | As anticipated, cloud and hyperscale datacenter infrastructure spending—across compute, networking, ... | ⚠️ 部分匹配 | 0.54 |
| 17 | 报告为何认为AMD推理生态的关键问题是“可组合性”，并给出什么改进建议？ | 根据提供的上下文，无法回答该问题。上下文主要讨论了AMD的MI450产品量产时间表（2027年Q2 vs. 2026年下半年）、股价表现、以及一些客户动态，但完全没有提及“composability”... | Turning to AMD, we find that the biggest issue with inference on their systems and using their softw... | ❌ 差异较大 | 0.47 |
| 18 | 推理流程中的prefill与decode各自承担什么计算特点？与TP/EP/DP并行方式的取舍有什么... | 根据提供的上下文，无法回答该问题。  上下文主要讨论了AI推理中内存的重要性、市场数据、供应链分析以及公司财务比较，但并未详细阐述“Prefill”（预填充）和“Decode”（解码）阶段具体的**计... | Inference contains two main phases: prefill and decode. Prefill occurs during the first forward pass... | ⚠️ 部分匹配 | 0.55 |
| 19 | 报告如何描述NVIDIA当前市场份额结构与2026年的份额变化预期？为何Rubin仍是竞争焦点？ | 根据提供的上下文，无法回答关于NVIDIA当前市场份额构成和2026年份额展望的问题。上下文主要讨论了Vera Rubin（Rubin）GPU的进展、与Meta的交易、财务业绩以及行业动态，但并未提及... | What about market share? NVIDIA's revenue share is about 85%, with ASIC just above 10% and AMD just ... | ⚠️ 部分匹配 | 0.54 |
| 20 | 报告如何看待GTC在市场情绪中的作用？作者为何认为‘耐久性’比短期业绩更关键？ | 根据提供的上下文，无法回答该问题。上下文主要讨论了市场波动恐慌指数与指数实际表现之间的差距、市场脆弱性、投资者对冲行为以及周期性板块表现等，但并未提及“GTC”或具体阐述“报告如何界定GTC在情绪中的... | GTC can't completely convince cynical investors about sustainability of capex, but should bring back... | ❌ 差异较大 | 0.44 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 供应链调研显示台积电在产能扩张与资本开支上有哪些关键上修依据？

**实际回答**:
根据上下文，支持台积电（TSMC）产能扩张和资本支出（capex）提升观点的供应链证据主要来自其客户和云服务提供商（CSPs）的直接验证，具体如下：

1. **客户与CSP的直接需求验证**：管理层强调，2026年520-560亿美元的资本支出计划并非基于推测性的AI热情，而是基于客户及其终端客户（CSPs）的直接验证。CSPs提供了实际证据，表明AI已在社交媒体平台等实际应用中提升了用户参与度、客户增长和财务回报，这证实了AI需求的结构性和可持续性。

2. **资本支出指引大幅上调**：台积电将2026年资本支出指引提升至520-560亿美元，显著高于2025年的约400亿美元，也超出市场预期（约500亿美元）。这反映了设备投资从2027年提前至2026年，且基础设施建设支出增加，以应对持续的客户需求。

3. **长期资本支出强度上升**：管理层指出，未来三年的资本支出将明显高于过去三年的1010亿美元，主要由于N2制程的资本密集度更高以及客户需求持续强劲。

4. **产能扩张具体计划**：上下文提到台积电计划在2025年将CoWoS和SoIC产能翻倍，并预计在2026年继续扩张。CoWoS产能到2026年可能提升至125kwpm（千片晶圆/月），以满足强劲的AI需求。

5. **财务目标上调**：管理层将长期毛利率目标从“53%及以上”上调至“56%及以上”，反映了对盈利能力的信心，这得益于AI需求不仅提升规模，也增强了利润韧性。

综上，供应链证据的核心在于客户（尤其是CSPs）对AI需求的实际验证、资本支出的具体上调计划以及产能扩张的明确路线图，共同支持了台积电产能扩张和资本支出提升的观点。

**参考答案**:
Our TSMC "fab plan research" suggests more aggressive expansion: We recently spoke to TSMC's equipment and chemical suppliers and found TSMC's infrastructure buildup (more clean rooms) more aggressive than we thought. From now to end-2027, TSMC will build 12 front-end fabs (including 3nm fabs in Arizona and Kumamoto) and four advanced packaging fabs; see Exhibit 1 and Exhibit 18 for our research. Equipment vendors we spoke to in general believe that TSMC's WFE capex will grow another \(20 - 30\%\) Y/Y in 2027. In Video | TMT Wrap-Up: US Semiconductor Equipment | Day 2 (4 Mar 2026), Lam Research, one of TSMC's major equipment vendors, said it is communicating closely with TSMC to ensure equipment delivery won't constrain TSMC's strong need. We therefore lift our estimates of TSMC's capex: 2027 to US\(65bn (from US\)59bn) and 2028 to US\)70bn (from US$60bn).

**平均分数**: 0.325

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.000 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.301 |
| entity_match | 1.000 |

### 失败案例 2

**问题**: Citi对各终端市场需求与板块节奏的判断是什么？哪些公司被视为核心AI持仓或相对受益？

**实际回答**:
根据提供的上下文，无法回答您的问题。

上下文虽然包含了一些与人工智能（AI）、行业周期和特定公司（如DELL、TSMC、Microsoft）相关的讨论片段，但它并未系统性地阐述花旗（Citi）对各个终端市场需求的全景观点，也没有明确说明其在各行业周期中的配置立场。上下文同样没有提供一份被花旗视为核心AI持仓或相对受益公司的明确名单。

上下文中的信息是零散的，例如提到了TSMC对AI的结构性趋势看法、Microsoft在AI周期中的领导地位，以及一张关于标普500各行业EPS增长的对比表格，但这些都不足以综合概括并直接回答您问题的所有部分。

因此，基于所给信息，无法确定花旗对终端市场需求、行业周期配置以及核心AI持仓的具体观点。

**参考答案**:
We recap 4Q25 earnings and update our coverage rankings (see Figure 1). Demand from the Data Center end market (34% of semi sales) remains solid due to AI and we view AVGO & NVDA as core AI holdings. The industrial end market (10% of sales) is slightly above seasonal while the Auto end market (11% of sales) is roughly seasonal. We believe analog semis group is in Phase 2 of our cyclical framework where stocks with self-help (TXN) and product cycles (MPWR) generally outperform the group. The PC, handset, and consumer end markets (42% of sales) are softening on lower units from rising memory costs, and we remain Neutral on QCOM/INTC.

**平均分数**: 0.411

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.643 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 3

**问题**: InferenceXv2本次发布新增了哪些基准覆盖与测试能力？为何强调解耦推理与宽专家并行？

**实际回答**:
根据提供的上下文，无法回答该问题。上下文主要讨论了AI推理（Inference）与训练（Training）的区别、内存瓶颈（特别是KV Cache问题）、数据中心考虑因素以及Meta的网络架构创新（如DSF）。然而，文中并未提及名为“InferenceXv2”的基准测试框架或工具，也没有涉及它所引入的新基准覆盖范围、测试能力，或其对“解耦服务与广泛专家并行”（disaggregated serving with wide expert parallelism）的强调。

因此，上下文缺乏回答问题所需的具体信息。

**参考答案**:
With today’s release, InferenceXv2 is now the first suite to benchmark the Blackwell Ultra GB300 NVL72 and B300 across the whole pareto frontier curve, and it is the first third party benchmark to test disagg+wideEP multi-node FP4 and FP8 MI355X performance. In future iterations of InferenceX, we will continue to focus heavily on disaggregated serving with wide expert parallelism as that is what is deployed in production at Frontier AI Labs like OpenAI, Anthropic, xAI, Google Deepmind, DeepSeek as well as advanced API providers like TogetherAI, Baseten, and Fireworks. In this article, we will also break down the system engineering principles and economics in play around the latest Claude Code Fast mode feature.

**平均分数**: 0.425

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.700 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 4

**问题**: 报告如何看待GTC在市场情绪中的作用？作者为何认为‘耐久性’比短期业绩更关键？

**实际回答**:
根据提供的上下文，无法回答该问题。上下文主要讨论了市场波动恐慌指数与指数实际表现之间的差距、市场脆弱性、投资者对冲行为以及周期性板块表现等，但并未提及“GTC”或具体阐述“报告如何界定GTC在情绪中的作用”，也没有讨论“为何持久性比近期结果更重要”的相关内容。因此，上下文信息不足以支持回答该问题。

**参考答案**:
GTC can't completely convince cynical investors about sustainability of capex, but should bring back confidence on the market share point. We're not sure exactly what to expect from GTC, but it should look very similar to 2024, when we got a full look into NVIDIA's 4 year roadmap and it became clear that this race is not just about the silicon, but also rack and ecosystem development. We expect the Groq IP to play a role in this roadmap as well.

But in each of the last 3 years, early in the year there was skepticism about the following year, and each time when visibility filled in and we realized the strength was durable, the stock had bursts of outperformance. Some year those concerns may be right, but our conviction is pretty high that this pattern will repeat.

**平均分数**: 0.444

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.778 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

### 失败案例 5

**问题**: 管理层如何描述网络业务的规模地位与年内目标？数据中心收入结构如何分布且长期趋势是什么？

**实际回答**:
根据提供的上下文，无法回答该问题。  

上下文主要涉及：  
1. 美银对 Ciena 的评级上调，提到其受益于云数据中心建设带来的光学需求，以及收入增长指引和积压订单情况。  
2. 微软数据中心租赁取消的战略调整说明，涉及推理与训练负载的侧重变化。  
3. AI 数据中心扩展计算集群的三种方式（scale-up, scale-out, scale-across）以及微软在数据中心设计上的灵活性策略。  

但上下文中没有明确说明管理层如何描述网络业务的规模与近期目标，也没有给出数据中心收入拆分与长期趋势的具体数据或表述。  

因此，**上下文不足以回答问题**。

**参考答案**:
- NVDA is seeing a strong momentum in networking - with the company suggesting at earnings it is already the largest networking company by revenue in the world. By the end of the year NVDA aspires to exceed combined revenues of all other networking semi suppliers. Management expects CPO / CPX to ramp at the end of the year.
- About half of NVDA data center revenues are with the 5 hyperscalers/CSPs. The remaining ~ 50% is coming from neo clouds, AI model makers, enterprises on-prem buildouts (particularly in regulated industries) and sovereign demand. Longer term, NVDA expects the non-CSP half to outgrow CSPs. Of note, the NVDA SEC filings' key customer disclosures are direct customers, system integrators, and don't necessarily reflect end demand.

**平均分数**: 0.458

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.833 |
| context_recall | 0.000 |
| context_precision | NA |
| context_entities_recall | NA |
| answer_relevancy | 0.000 |
| entity_match | 1.000 |

