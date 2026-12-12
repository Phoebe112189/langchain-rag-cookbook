## User
Codex 出题 Brief
任务目标
为以下 RAG 检索管道生成一套高质量评测测试集（20题），用于替代当前 DeepSeek 自动生成的低质量测试集。

系统背景（3句话）
这是一个基于 HybridRetrieverV3（向量 + FTS5 + Graph 三路融合）+ parent-child 文档聚合的金融研报 RAG 系统。文档语料是英文分析师报告（JPMorgan、UBS、Goldman Sachs 等），主要覆盖 NVDA 及半导体行业。评测框架是 RAGAS（Faithfulness + ContextRecall + AnswerRelevancy），当前因测试集质量差导致 context_recall 仅 0.20。

必须阅读的源文档（出题素材）
documents/研报/UBS-NVIDIA Corp（NVDA.US）Takeaways From Semis Bus Tour-260302/
  └── UBS-NVIDIA Corp（NVDA.US）Takeaways From Semis Bus Tour-260302.md

documents/研报/InferenceX v2：NVIDIA Blackwell 对阵 AMD 对阵 Hopper —— 原名 InferenceMAX --- InferenceX v2_ NVIDIA Blackwell Vs AMD vs Hopper - Formerly InferenceMAX.pdf-*/
  └── *.md

documents/研报/英伟达-将英伟达重新列为半导体行业首选标的(1)/
  └── *.md

documents/研报/美国半导体 - 2025 年第四季度业绩回顾：博通（AVGO）、英伟达（NVDA）、德州仪器（TXN）与科磊（MPWR）为首选标的-US Semiconductors 4Q25 Earnings Recap AVGO NVDA TXN and MPWR Top Picks/
  └── *.md

documents/研报/半导体 - 晶圆厂产能规划：上调台积电 2027e 与 2028e 资本开支-Greater China Semiconductors-The Foundry Floorplan Raise TSMC's 2027e and 2028e Capex/
  └── *.md

documents/研报/数据中心资本开支解读_2025 年持续上行及 2026 年强劲势头支撑我们对人工智能加速芯片 GPU_XPU 超 50_ 复合年增长率的判断/
  └── *.md

所有文档根目录：/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/

要求的输出格式（JSON array）
[
  {
    "question": "中文问题",
    "question_en": "English translation of the question",
    "ground_truth": "中文参考答案，2–5句解释性文字，不能是单个孤立数字",
    "context": "直接从报告复制的英文原文段落（100–300字），包含充分信息回答问题",
    "ticker": "NVDA 或 TSMC 或 null"
  }
]

出题禁忌（避免过拟合 / 后视）
禁止答案是单一数字或百分比（如"增长率X%"、"覆盖Y天"）
禁止 ground_truth 包含英文精确短语作为核心答案
禁止 context 是图片说明或纯表格行
禁止问题主体和 context 来自不同主题文档（标注噪声）
禁止出题时参考当前已有测试集（evaluation_results/testset_*.json）——避免后视偏差
参考：当前坏测试集路径（仅供了解缺陷，禁止复用）
evaluation_results/testset_20260316_141849.json
evaluation_results/evaluation_results_20260316_143109.json

## User
为什么思考了这么久？

## Assistant
抱歉让你久等了。因为要从多份长篇研报里挑选合适段落、确保每条满足 100–300 词、同文档一致、答案 2–5 句且不含英文核心短语，还要生成严格 JSON 格式，所以整理和校对耗时较多。需要我继续调整或优化哪一部分？

## User
继续执行原进程

## Assistant
[
  {
    "question": "在与CFO交流后，报告对哪些方面最乐观？公司如何解释超大规模云资本开支的可持续性、网络业务目标和毛利率上限？",
    "question_en": "After meeting the CFO, which areas does the report turn most bullish on, and how does the company explain hyperscaler capex sustainability, networking ambitions, and the gross margin ceiling?",
    "ground_truth": "管理层认为超大规模云厂商的资产负债表与现金流很强，因此可以在收入兑现前继续投入；融资方式会从传统资本开支拓展到租赁等结构化工具。公司对网络业务扩张非常乐观，目标是在年内把规模推到行业最前。毛利率方面强调性能优势能支撑，但不会追求显著高于中-70%区间。",
    "context": "We met with NVDA CFO Colette Kress during our bus tour and came away bullish on NVDA's networking growth and LT margins trajectory. NVDA suggested that hyperscalers are already planning 2027 compute capacity buildouts, with currently visible demand signals already suggesting that it will be another very strong year. On hyperscaler capex sustainability, NVDA argued that both hyperscaler balance sheets and cash flows remain very strong, enabling leading players to invest ahead of revenue growth and AI operating profits - similar to the cloud buildup cycle of the last decade. Management also sees financing mechanisms expanding from straight capex to leases, SPVs and other vehicles. NVDA sounded very bullish on its networking ramp (which is consistent with our earnings callback) with management suggesting it already measures as largest global networking player with ambition to exceed combined revenue for all other networking semis suppliers by the end of this year. Finally, on GM, NVDA expects product performance advantages to support margins over time, but does not expect GM to expand beyond $75% . Net, we maintain our C2027E/2028E EPS estimates at ~ 12.50/ ~ 15 and our PT at $245, and we reiterate our Buy rating.",
    "ticker": "NVDA"
  },
  {
    "question": "NVDA如何描述Blackwell+Rubin的积压需求、2027年建设节奏与融资方式？对长期毛利率有什么态度？",
    "question_en": "How does NVDA describe the Blackwell+Rubin backlog, the 2027 buildout pace, financing structures, and its long-term margin stance?",
    "ground_truth": "公司称Blackwell+Rubin的积压需求可能高于公开的规模，并且客户已把重心转向2027年的建设。融资将更为多样化，包含租赁与特殊目的载体等结构，以便在AI转型早期也能投资。长期毛利率目标是维持在中-70%附近，依赖代际性能与总拥有成本的改进来支撑。",
    "context": "- NVDA suggested it has seen upside to the \\(500B backlog number for Blackwell +Rubin, but does not want to continually update this figure. Customers are now shifting focus to C2027 buildouts where NVDA sees continuing significant demand for compute. On capex sustainability, NVDA highlighted the hyperscalers' strong balance sheets and revenue/CFO generation capabilities support further compute buildouts. Agentic capabilities should also contribute to revenues over time.\n- NVDA also suggested it expects financing to proliferate with future financing structures including leases, SPVs, and more. Management drew parallels between AI compute buildouts and the initial cloud buildouts suggesting that hypercalers can invest for future opportunities and do not necessarily need to match cash flows and revenues this early in the AI transition.\n- On margins, NVIDIA highlighted that it does not aim to bring margins meaningfully above $75\\% and thinks $75\\% is a good long term target. NVIDIA does not forecast 2027 margins this far in advance, but sees its margin power coming from compute performance and TCO improvements, with better customer economics in each generation allowing NVIDIA to maintain margins over the longer term.",
    "ticker": "NVDA"
  },
  {
    "question": "管理层如何描述网络业务的规模地位与年内目标？数据中心收入结构如何分布且长期趋势是什么？",
    "question_en": "How does management describe the scale and near-term goal of the networking business, and how is data center revenue split with the longer-term trend?",
    "ground_truth": "管理层表示网络业务增长强劲，已经按收入规模位居全球前列，并希望年内超过其他网络半导体供应商合计。数据中心收入约一半来自五大云厂商，另一半来自新型云、模型公司、企业本地部署与主权需求。长期看非CSP部分增速会更快。",
    "context": "- NVDA is seeing a strong momentum in networking - with the company suggesting at earnings it is already the largest networking company by revenue in the world. By the end of the year NVDA aspires to exceed combined revenues of all other networking semi suppliers. Management expects CPO / CPX to ramp at the end of the year.\n- About half of NVDA data center revenues are with the 5 hyperscalers/CSPs. The remaining ~ 50% is coming from neo clouds, AI model makers, enterprises on-prem buildouts (particularly in regulated industries) and sovereign demand. Longer term, NVDA expects the non-CSP half to outgrow CSPs. Of note, the NVDA SEC filings' key customer disclosures are direct customers, system integrators, and don't necessarily reflect end demand.",
    "ticker": "NVDA"
  },
  {
    "question": "为了应对供应链与HBM供给，NVDA采取了哪些做法，特别是围绕Vera Rubin？",
    "question_en": "What actions does NVDA describe to address supply chain capacity and HBM supply, especially for the Vera Rubin ramp?",
    "ground_truth": "NVDA指出仅有采购承诺不足以确保供应扩张，因此愿意在设备与产能建设上支持生态。HBM被视为高度定制的关键部件，英伟达与供应商深度协作制定规格。公司强调正在努力保障Vera Rubin爬坡所需的HBM供给。",
    "context": "- On the supply chain, NVDA highlighted the strong increase in purchase commitments, but noted that sometimes purchase commitments alone are not sufficient guarantee for suppliers to build out a lot of capacity, so NVDA is open to investing in the ecosystem (supporting equipment purchases and facility construction) to ensure supply scales to meet its ramping needs. On the memory side, NVDA suggested investors should think of NVDA's HBM as a highly custom product, where NVDA worked closely with its suppliers to design specifications. NVDA has been working hard to ensure sufficient HBM supply for the Vera Rubin ramp at the end of the year.",
    "ticker": "NVDA"
  },
  {
    "question": "报告中NVDA对现金流灵活性、竞争格局与人才/AI工具的态度是什么？",
    "question_en": "What does the report say about NVDA’s view on cash flow flexibility, competition, and talent/AI tools?",
    "ground_truth": "公司希望保持自由现金流的机动性，以便在必要时支持生态或把握机会，并认为回购规模不会固定。对竞争并不焦虑，强调在各大云厂商和模型客户中的渗透与出货规模优势，同时也认可开源模型的重要性。人才方面强调工程师占比高，AI工具被视为提升效率而不是裁员手段。",
    "context": "- NVDA wants to maintain FCF flexibility to ensure it can remain nimble with supporting the ecosystem if needed and pursuing valuable opportunities (for example, Groq). NVDA expects to have the ability to repurchase stock as well, but suggested it would not be a static amount.\n- NVIDIA is less concerned about the competition, highlighting its strong presence at every hyperscaler and LLM maker, evidenced by the company having shipped 9GW of Blackwell in C2025. NVIDIA also suggested that going forward NVIDIA's performance advantages will be further highlighted in new multi-modal models and video tools. At the same time, open source models (and fine tuning) will remain an important market.\n- 80% of NVDA's workforce is engineers, and the company views AI tools like Cursor as additive to its workforce with increasing productivity, rather than a means of reducing headcount. The company noted that semiconductor talent is scarce in general and hiring is competitive.",
    "ticker": "NVDA"
  },
  {
    "question": "InferenceXv2本次发布新增了哪些基准覆盖与测试能力？为何强调解耦推理与宽专家并行？",
    "question_en": "What new benchmark coverage and test capabilities does InferenceXv2 introduce, and why does it emphasize disaggregated serving with wide expert parallelism?",
    "ground_truth": "InferenceXv2首次覆盖Blackwell Ultra GB300 NVL72/B300的完整帕累托前沿测试，并首次第三方测试MI355X在解耦+宽专家并行下的多节点FP4/FP8表现。它将持续聚焦解耦推理与宽专家并行，因为这正是前沿实验室的生产做法。文章也会讨论相关系统工程与经济性。",
    "context": "With today’s release, InferenceXv2 is now the first suite to benchmark the Blackwell Ultra GB300 NVL72 and B300 across the whole pareto frontier curve, and it is the first third party benchmark to test disagg+wideEP multi-node FP4 and FP8 MI355X performance. In future iterations of InferenceX, we will continue to focus heavily on disaggregated serving with wide expert parallelism as that is what is deployed in production at Frontier AI Labs like OpenAI, Anthropic, xAI, Google Deepmind, DeepSeek as well as advanced API providers like TogetherAI, Baseten, and Fireworks. In this article, we will also break down the system engineering principles and economics in play around the latest Claude Code Fast mode feature.",
    "ticker": null
  },
  {
    "question": "报告如何论证2026年见顶的情景缺乏证据，并由此得出什么投资周期判断？",
    "question_en": "How does the report argue that a 2026 peak is not evident, and what conclusion does it draw about the investment cycle?",
    "ground_truth": "报告认为2026年见顶缺乏证据，因为供应链联系人正在为贯穿2028年的扩产提前支付。支出方仍计划持续投入数年，且行业关于算力供需缺口扩大的表述加强了这一判断。由此推断投资周期仍健康且可盈利。",
    "context": "Further, the scenario that sees 2026 peaking is just not in evidence - very much the opposite - from all supply chain contacts globally, who are paying cash up front to secure substantial growth across the spectrum of commodity components through 2028. There is simply no indication that the current investment cycle has run its course, and there is plenty of evidence that the spenders intend to keep spending for at least a couple more years. Comments from industry participants about the growing undersupply of compute - for example a recent tweet that \"the gap between compute demand and supply is growing by single digits each day\" - would seem to point to a healthy and ultimately profitable investment cycle.",
    "ticker": "NVDA"
  },
  {
    "question": "报告认为护城河为何有所侵蚀，但仍为何偏好NVIDIA？",
    "question_en": "Why does the report say the moats have eroded somewhat, yet still show preference for NVIDIA?",
    "ground_truth": "护城河被认为有所削弱，主要源于头部模型开发者规模增大并采取多架构并行策略。尽管如此，调研仍显示不少客户偏好英伟达，尤其是大型ASIC与潜在AMD用户在下一年仍会显著扩大对英伟达的需求。",
    "context": "We would say that the moats have eroded a little bit, mostly because of the scale of the frontier model developers, who seem to be taking an architecturally agnostic approach to compute, with multiple approaches that incorporate NVIDIA, AMD, TPU through Google cloud, and internal ASICs. So there's room for multiple approaches, but from our checks we still find preference for NVIDIA in many cases, even in areas where third parties tout lower cost of ownership for peers. The two biggest users of ASICs, and the two biggest potential users of AMD, are each likely to grow their business with NVIDIA by 80%+ in CY26, from our checks.",
    "ticker": "NVDA"
  },
  {
    "question": "作者如何看待AI处理器供给可能缓解的情景及其对NVIDIA市场份额的影响？",
    "question_en": "How does the author view a potential easing of AI processor supply constraints, and what would that imply for NVIDIA’s market share?",
    "ground_truth": "作者认为处理器供给可能在未来几个月改善，但当前尚无证据，且潜在瓶颈可能转向内存、存储、光学与电力等环节。市场关注供应链数据可能对股价形成压力。若供给缓解，反而可能带来份额再次加速，类似CY24的情形。",
    "context": "Supply constraints on AI processors may ease in the next few months, which may well favor NVIDIA. To be clear, that is not currently in evidence, but it is more than possible given constraints on DRAM, eSSD, HDD, optical, microprocessors, and power that may all become bigger bottlenecks than the very steep ramp in processors - it might be a challenge for NVIDIA stock, since 90% of industry checks focus on easily accessible supply chain data points - CoWoS, lead times, etc - rather than demand. But we have high conviction that it would lead to market share re-acceleration, similar to what we saw in CY24 when GPU lead times declined because of space and power constraints.",
    "ticker": "NVDA"
  },
  {
    "question": "Citi对各终端市场需求与板块节奏的判断是什么？哪些公司被视为核心AI持仓或相对受益？",
    "question_en": "What is Citi’s view on demand across end markets and sector cycle positioning, and which companies are seen as core AI holdings or relative beneficiaries?",
    "ground_truth": "Citi认为数据中心需求仍因AI而稳健，是核心配置方向，AVGO与NVDA被视为核心AI持仓；工业略高于季节性、汽车大体季节性。PC/手机/消费端受内存成本上升影响而转弱。模拟芯片处于周期框架的第二阶段，具备自助与产品周期优势的公司更可能跑赢。",
    "context": "We recap 4Q25 earnings and update our coverage rankings (see Figure 1). Demand from the Data Center end market (34% of semi sales) remains solid due to AI and we view AVGO & NVDA as core AI holdings. The industrial end market (10% of sales) is slightly above seasonal while the Auto end market (11% of sales) is roughly seasonal. We believe analog semis group is in Phase 2 of our cyclical framework where stocks with self-help (TXN) and product cycles (MPWR) generally outperform the group. The PC, handset, and consumer end markets (42% of sales) are softening on lower units from rising memory costs, and we remain Neutral on QCOM/INTC.",
    "ticker": null
  },
  {
    "question": "供应链调研显示台积电在产能扩张与资本开支上有哪些关键上修依据？",
    "question_en": "What supply-chain evidence supports the raised view of TSMC’s capacity expansion and capex?",
    "ground_truth": "供应链调研显示台积电的基建与净化间扩张更激进，计划在2027年底前新增多座前端晶圆厂与先进封装厂。设备厂商预计2027年WFE资本开支仍将同比大增，并与台积电紧密协同交付。基于此上修2027与2028年资本开支预期。",
    "context": "Our TSMC \"fab plan research\" suggests more aggressive expansion: We recently spoke to TSMC's equipment and chemical suppliers and found TSMC's infrastructure buildup (more clean rooms) more aggressive than we thought. From now to end-2027, TSMC will build 12 front-end fabs (including 3nm fabs in Arizona and Kumamoto) and four advanced packaging fabs; see Exhibit 1 and Exhibit 18 for our research. Equipment vendors we spoke to in general believe that TSMC's WFE capex will grow another \\(20 - 30\\%\\) Y/Y in 2027. In Video | TMT Wrap-Up: US Semiconductor Equipment | Day 2 (4 Mar 2026), Lam Research, one of TSMC's major equipment vendors, said it is communicating closely with TSMC to ensure equipment delivery won't constrain TSMC's strong need. We therefore lift our estimates of TSMC's capex: 2027 to US\\(65bn (from US\\)59bn) and 2028 to US\\)70bn (from US$60bn).",
    "ticker": "TSMC"
  },
  {
    "question": "报告如何解释台积电从资本开支到收入的转化加速？哪些环节的周期被缩短？",
    "question_en": "How does the report explain faster capex-to-revenue conversion at TSMC, and which steps saw shorter cycle times?",
    "ground_truth": "报告强调台积电通过效率提升把资本开支转化为收入的周期缩短了约9个月。并上调了2027/2028的收入增速假设与目标价。具体环节包括净化间建设、设备进场和新制程量产爬坡的周期同步缩短。",
    "context": "TSMC's \"capex to revenue\" conversion also accelerates: In sum, from first capex dollar to full revenue, TSMC has shortened lead time nine months via strong operational efficiencies. We now assume revenue grows \\(25\\%\\) Y/Y in 2027 and another \\(20\\%\\) Y/Y in 2028 (vs. our original forecasts of \\(+22\\%\\) and \\(+17\\%\\)), and we raise our price target to NT\\(2,288 thanks to improving ROIC, even with higher depreciation expenses. Here are some data points vs. five years ago:\n\n- Clean room from a greenfield (infrastructure capex), shortened from 18 months to 15 months;\n- Tool move-in (WFE capex) from eight months to six months;\n- Production ramp for a new node (from pilot run to full utilization): from 16 months to 12 months.",
    "ticker": "TSMC"
  },
  {
    "question": "为何报告认为先进制程利用率将持续紧张并推动价格上行？",
    "question_en": "Why does the report expect tight advanced-node utilization to persist and lift pricing?",
    "ground_truth": "由于Blackwell拉动，5/4nm在2025年已处于高负载甚至超额利用。随着AI芯片向3nm和2nm迁移，预计紧张会外溢到更先进节点。利用率上行意味着领先制程的晶圆价格有上升空间。",
    "context": "As a result, we saw 5/4nm capacity already running at ≥ 120% utilization rate in 2025, driven by strong Blackwell demand. TSMC needs to borrow some capacity from 7nm for some back-end metal layers in order to have higher throughput. We expect this overutilization to spill over to 3nm and 2nm demand in the following years, given the node migration from those AI chips. For example, Nvidia's major demand has migrated from 4nm to 3nm when Rubin comes up; Google's TPU will be migrated from 3nm to 2nm by end-2027 or early 2028. We expect to see over or close to 100% utilization rate for 3nm in 2026 and 2nm in 2027 or 2028. Accordingly, TSMC's leading-edge wafer prices will increase year over year in our view.",
    "ticker": "TSMC"
  },
  {
    "question": "在先进封装之外，SolC扩产路径与潜在客户结构是什么？",
    "question_en": "Beyond advanced packaging like CoWoS, what is the SolC expansion path and who are the expected users?",
    "ground_truth": "报告认为SolC将成为除CoWoS外的另一重点，2026年末目标约14kwpm，2027年扩至约28kwpm。主要需求来自AMD GPU与部分高端CPU、苹果数据中心/工作站芯片以及台积电的CPO平台。英伟达、Meta与AWS等仍处于设计或试验阶段，尚未最终定案。",
    "context": "Besides CoWoS, we also see SolC expansion being a key focus area for TSMC in coming years. By the end of 2026e, we expect TSMC to build its SolC capacity to 14kwpm. Looking ahead into 2027e, we expect the capacity expansion to reach 28kwpm, with AMD's GPU and some high-end CPU, Apple's data center/Mac Pro chips, and TSMC's COUPE platform for CPO being the main users of SolC. We also see other potential customers looking to adopt SolC, including NVIDIA's next-generation GPU Feynman, Meta's ASIC (MTIA v5?) Apollo, AWS' next-generation accelerator Trainium 5, although it appears that these are still in the design and trial stage and not yet finalized.",
    "ticker": "TSMC"
  },
  {
    "question": "报告如何描述CoWoS扩产对行业的指示意义，以及非台积电产能的预期增长？",
    "question_en": "How does the report describe the signaling value of CoWoS expansion and the expected growth of non-TSMC capacity?",
    "ground_truth": "CoWoS扩产被视为AI GPU/ASIC收入的前瞻指标，台积电计划大幅提升产能并在2027年继续扩张。报告还判断CoWoS在2026年的收入占比会明显上升，成为Foundry 2.0的重要动能。非台积电产能主要来自ASE/SPIL与Amkor，预计在2026翻倍、2027进一步提升。",
    "context": "TSMC's CoWoS capacity expansion and allocation has emerged as a key leading indicator for global AI GPU and AI ASIC revenue, with the company planning to expand CoWoS capacity another 80% y/y, to around 120kwpm by end-2026, reinforcing its pivotal role in driving semiconductor industry capacity and revenue growth. We expect TSMC's CoWoS capacity to expand further to 160-170kwpm by 2027. We now expect CoWoS to account for around 15% of TSMC's total revenue in 2026e, serving as another strong source of growing momentum for Foundry 2.0 TAM.\n\nNon-TSMC CoWoS capacity is mainly from ASE/SPIL and Amkor; we expect it to double to 50kwpm in 2026 and reach around 80kwpm in 2027.",
    "ticker": "TSMC"
  },
  {
    "question": "该报告为何认为云与超大规模数据中心资本开支将长期高位？哪些云厂商的指引支持这一判断？",
    "question_en": "Why does the report expect cloud and hyperscale data center capex to stay structurally elevated, and which providers’ guidance supports this view?",
    "ground_truth": "报告认为云与超大规模数据中心资本开支将长期保持高位，因为AI相关的算力、网络与存储需求持续上升。微软、Alphabet和Meta在最新财报季提高了2025指引并强调2026仍强势，支持了这一判断。资本开支还服务于前沿模型研发与企业AI落地。",
    "context": "As anticipated, cloud and hyperscale datacenter infrastructure spending—across compute, networking, and storage/memory—is likely to remain structurally elevated over the longer term and we believe this suggests significant upside to out-year capex expectation (see recent note here). Growth forecasts for future years have shifted materially higher throughout 2025 and we believe that is likely to persist for the rest of 2025 and into 2026. During the Sep-Qtr reporting season, capex guidance and commentary from three of the top four U.S. cloud service providers—Microsoft, Alphabet, and Meta—have reinforced our view. Each continues to raise their CY25 annual guidance and signal a strong capex outlook for 2026. Cloud/hyperscale providers are investing aggressively to support the development of next-generation frontier models in pursuit of artificial general intelligence, to leverage AI across core business operations, and to meet growing demand in their cloud businesses as enterprises increasingly adopt AI to drive business improvements. Specifically, Meta raised its 2025 capex guidance midpoint to  $71B (up 81\\% Y/Y), from a prior view of$ 69B (up 76\\% Y/Y), driven by additional capacity for AI initiatives and business operations. Meta also expects capex dollar growth in 2026 to be notably larger than in 2025. Google increased its 2025 capex guidance to  $92B (up 75\\% Y/Y), from a previous view of$ 85B (up 60\\% + Y/Y), and anticipates a significant capex increase in 2026. Microsoft reported September quarter capex of ~$35B for F1Q26 (September-end), exceeding its prior view of $30B+. The company now expects FY26 capex growth to outpace FY25 (up 58\\% Y/Y), versus previous commentary suggesting FY26 growth would moderate. We view the latest earnings reports from U.S. cloud service providers as corroborating our medium-term expectations, with 2026/2027 capex growth likely to trend higher as visibility and confidence in sustained spending increases. We expect continued strong tailwinds for companies in our coverage with leverage to AI infrastructure spending, including NVDA (AI compute acceleration processors), AVGO (Google TPU ASIC XPU, Meta MTIA ASIC XPUs, OpenAI ASIC XPU), MRVL (Trainium ASIC XPUs, Maia ASIC XPUs), AMD (#2 merchant GPU supplier), MU (HBM memory, eSSD), WDC (HDD), ALAB (networking connectivity) and Macom (networking connectivity).",
    "ticker": null
  },
  {
    "question": "报告为何认为AMD推理生态的关键问题是“可组合性”，并给出什么改进建议？",
    "question_en": "Why does the report say AMD’s key inference issue is composability, and what improvement does it recommend?",
    "ground_truth": "报告认为AMD的多项推理优化单独表现不错，但与其他优化组合时竞争力不足，尤其是解耦预填充、宽专家并行与FP4的组合。作者因此建议AMD把重点放在不同优化之间的可组合性上，并在全软件栈层面推进分布式推理的组合优化。",
    "context": "Turning to AMD, we find that the biggest issue with inference on their systems and using their software is composability. That is, many of AMDs inference optimization implementations work well in isolation, but when combined with other optimizations, the result is not as competitive as one would expect. Specifically, the composability of disagg prefill, wideEP and FP4 inference optimizations needs significant improvement. While performance is competitive on AMD when enabling just a subset of the SOTA inference optimizations, enabling all three major optimizations that labs use, AMD’s performance is currently not competitive with Nvidia’s. We strongly recommend to AMD that they focus heavily on composability of different inference optimizations. We have been told that AMD will start focusing on software composability of FP4+ distributed inferencing across their whole software stack.",
    "ticker": null
  },
  {
    "question": "推理流程中的prefill与decode各自承担什么计算特点？与TP/EP/DP并行方式的取舍有什么关系？",
    "question_en": "What are the computational characteristics of prefill vs decode, and how do they relate to the tradeoffs among TP/EP/DP parallelism?",
    "ground_truth": "Prefill在请求开始阶段并行处理全部token，计算密集；decode阶段一次只计算一个token，却需要不断读取KV缓存，因此更偏内存带宽。TP强调小批量交互性但需要频繁all-reduce；EP利用MoE稀疏性但要进行更昂贵的all-to-all；DP最易扩展但会重复加载权重，规模化时可能浪费。",
    "context": "Inference contains two main phases: prefill and decode. Prefill occurs during the first forward pass of a request’s lifetime. It is computationally intensive since all tokens in the request are processed in parallel. This phase is responsible for “filling up” the KV cache for a sequence. After prefill, responses are generated (or decoded) one token at a time. Each forward pass loads the entire KV cache for a sequence from HBM, while only performing the computation for a single token, making decode memory (bandwidth) intensive.\n\nTP allows for maximize interactivity at small batch sizes, but it must carry out an allreduce at every layer. EP shards experts, exploiting MoE sparsity, with the drawback being an all-to-all collective (which is more costly than simpler collectives like allreduce) is carried out for MoE layers and can be imbalanced at small batches. DP replicates the entire model (or just parts of a model, like attention) on multiple groups of GPUs (ranks) and then load balances requests among ranks. It is the simplest to scale, but repeats weight loading which can be wasteful at scale.",
    "ticker": null
  },
  {
    "question": "报告如何描述NVIDIA当前市场份额结构与2026年的份额变化预期？为何Rubin仍是竞争焦点？",
    "question_en": "How does the report describe NVIDIA’s current market share mix and its 2026 share outlook, and why does Rubin remain the competitive focal point?",
    "ground_truth": "报告称NVIDIA收入份额约在中高80%区间，ASIC略高于一成，AMD略低于一成。由于规模已很大且供给受限，同行在2026年可能略快增长，份额或小幅回落。尽管如此，客户最关注的仍是下半年出货的Rubin，因此竞争依旧围绕Blackwell与Rubin展开。",
    "context": "What about market share? NVIDIA's revenue share is about 85%, with ASIC just above 10% and AMD just below 5%. Unlike early 2025 when we differed from consensus and expected NVIDIA to gain share (which did play out), we do project peers to grow slightly faster than NVIDIA in CY26. Much of that is that it's just harder to grow as quickly when you are approaching $80 bn per quarter in a supply constrained environment. So share might come down a little this year, perhaps a point or two.\n\nBut the product that every customer, including ASIC users and AMD users, is most focused on is Rubin, shipping in the second half from NVIDIA. Those customers can only get a fraction of what they want, so much of the competitive dynamic will still be Blackwell vs. competition, and Blackwell also should fare very well.",
    "ticker": "NVDA"
  },
  {
    "question": "报告如何看待GTC在市场情绪中的作用？作者为何认为‘耐久性’比短期业绩更关键？",
    "question_en": "How does the report frame GTC’s role in sentiment, and why is durability seen as more important than near-term results?",
    "ground_truth": "报告认为GTC未必能完全消除对资本开支持续性的怀疑，但有望增强市场对份额与路线图的信心，因为类似2024的全面路线图展示将再次强调生态与机架层面的竞争。作者回顾过去几年的经验，指出当投资者对下一年仍存疑时，股价只有在可见性提升后才会出现强势表现，因此需求的可持续性才是核心。",
    "context": "GTC can't completely convince cynical investors about sustainability of capex, but should bring back confidence on the market share point. We're not sure exactly what to expect from GTC, but it should look very similar to 2024, when we got a full look into NVIDIA's 4 year roadmap and it became clear that this race is not just about the silicon, but also rack and ecosystem development. We expect the Groq IP to play a role in this roadmap as well.\n\nBut in each of the last 3 years, early in the year there was skepticism about the following year, and each time when visibility filled in and we realized the strength was durable, the stock had bursts of outperformance. Some year those concerns may be right, but our conviction is pretty high that this pattern will repeat.",
    "ticker": "NVDA"
  },

## User
按照分阶段披露防止Claude偷看答案，把问题和答案分开，并各自汇总存储在Claudehandoff里。然后把文件的绝对地址发我

## Assistant
已按“分阶段披露”把问题与答案分开存储在 Claudehandoff（Claude_Handoff_Package）里。

文件绝对路径：
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/Claude_Handoff_Package/rag_eval_questions.json`
- `/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/Claude_Handoff_Package/rag_eval_answers.json`

## User
理解这个文件的需求然后执行：/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/UCB_RUNBOOK_LATEST.md。注意脚本已更新，要把本session的主线对话历史写入ucb
