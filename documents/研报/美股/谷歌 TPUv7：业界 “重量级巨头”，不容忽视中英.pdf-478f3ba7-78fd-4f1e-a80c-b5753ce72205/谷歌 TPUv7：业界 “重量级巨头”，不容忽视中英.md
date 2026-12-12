# TPUv7: Google Takes a Swing at the King

# TPUv7：谷歌对国王发起攻击

Potential End of the CUDA Moat?, Anthropic's 1GW+ TPU Purchase, The more (TPU) Meta/SSI/xAI/OAI/Anthro buy the more (GPU capex) you save, Next Generation TPUv8AX and TPUv8X versus Vera Rubin

CUDA护城河的潜在终结？Anthropic的1GW+TPU收购，越多（TPU）Meta/SSI/xAI/OAI/Anthro购买越省钱，下一代TPUv8AX和TPUv8X对抗Vera Rubin。

DYLAN PATEL MYRON XIE DANIEL NISHBALL

迪兰·帕特尔，谢迈伦 ，丹尼尔·尼什巴尔，AND 9 OTHERS

NOV 28, 2025 · PAID

2025年11月28日·付费

![](images/f0867c752b65544cc269411ed7b215c25fd61b7da501433ecbf15889a9113122.jpg)

![](images/0183f0e258da96bd94c90a0708d7e6aae1068f10710b77dbaf74477d75e22562.jpg)

![](images/45ab13977d12134d0f54fbe21555dfe17218d7cb90f51bae78c84ef795149dc2.jpg)

![](images/2d416c0150c8b56485c6b5695cf3c833822cb95adb0d40f1e58bd78b1e7cf589.jpg)

The two best models in the world, Anthropic's Claude 4.5 Opus and Google's Gemini 3 have the majority of their training and inference infrastructure on Google's TPUs and Amazon's Trainium. Now Google is selling TPUs physically to multiple firms. Is this the end of Nvidia's dominance?

世界上最好的两大模型，Anthropic的Claude 4.5 Opus和谷歌的Gemini 3，其大部分训练和推理基础设施都依赖于谷歌的TPU和亚马逊的Trainium。现在谷歌正在向多家公司实体销售TPU。这是否意味着英伟达的统治地位结束？

The dawn of the AI era is here, and it is crucial to understand that the cost structure of AI-driven software deviates considerably from traditional software. Chip microarchitecture and system architecture play a vital role in the development and scalability of these innovative new forms of software. The hardware infrastructure on which AI software runs has a notably larger impact on Capex and Opex, and subsequently the gross margins, in contrast to earlier generations of software, where developer costs were relatively larger. Consequently, it is even more crucial to devote considerable attention to optimizing your AI infrastructure to be able to deploy AI software. Firms that have an advantage in infrastructure will also have an advantage in the ability to deploy and scale applications with AI.

人工智能时代的曙光已经到来，必须明白人工智能驱动软件的成本结构与传统软件有很大不同。芯片微架构和系统架构在这些创新新型软件的发展和可扩展性中发挥着至关重要的作用。AI软件运行的硬件基础设施对资本支出和运营支出，进而影响毛利率，这与早期软件开发成本相对较高形成鲜明对比。因此，更加重要的是投入大量精力优化您的人工智能基础设施，以部署人工智能软件。在基础设施方面拥有优势的企业，在部署和扩展应用方面也将更具优势。

Google had peddled the idea of building AI-specific infrastructure as far back as 2006, but the problem came to a boiling point in 2013. They realized they needed to double the number of datacenters they had if they wanted to deploy AI at any scale. As such, they started laying the groundwork for their TPU chips which were put into

computing and storage. Two very different companies optimized their efforts for infrastructure for different eras of computing and software paradigms.

谷歌早在2006年就开始推销构建专门AI基础设施的想法，但问题在2013年达到了临界点。他们意识到，如果想在任何规模上部署人工智能，就必须将现有的数据中心数量翻倍。因此，他们开始为TPU芯片奠定基础，并于2016年投入生产。与亚马逊相比很有趣，亚马逊同年意识到他们也需要制造定制硅片。2013年，他们启动了Nitro项目，专注于开发硅片以优化通用CPU计算和存储。两家截然不同的公司针对不同时代的计算和软件范式优化了基础设施建设。

We’ve long believed that the TPU is among the world’s best systems for AI training and inference, neck and neck with king of the jungle Nvidia. 2.5 years ago we wrote about TPU supremacy, and this thesis has proven to be very correct.

我们长期以来一直相信，TPU是全球最优秀的AI训练和推理系统之一，与霸主英伟达不相上下。2年半前我们写过TPU的霸权，这个论点被证明非常正确。

![](images/bf36bc6e5125bba68a71586cc9c0c54d4f3986f372eb62a0be34c332cf2c52dc.jpg)

# Google AI Infrastructure Supremacy: Systems Matter More Than Microarchitecture

谷歌人工智能基础设施霸主地位：系统比微架构更重要

DYLAN PATEL, GEORGE COZMA, AND GERALD WONG  
APRIL 12, 2023

迪兰·帕特尔、乔治·科兹马和杰拉尔德·黄 2023年4月12日

Read full story $\rightarrow$ 阅读完整报道

TPU's results speak for themselves: Gemini 3 is one of the best models in the world and was trained entirely on TPUs. In this report, we will talk about the huge changes in Google's strategy to properly commercialize the TPU for external customers, becoming the newest and most threatening merchant silicon challenger to Nvidia.

TPU的成果不言自明：双子座3号是世界上最好的模型之一，完全基于TPU训练。在这份报告中，我们将讨论谷歌在为外部客户妥善商业化TPU战略上的巨大变化，谷歌将成为英伟达最新且最具威胁的商用硅片挑战者。

We plan to:

# 我们的计划是:

- (Re-)Educate our clients and new readers about the rapidly growing commercial success of external TPU customers, starting with Anthropic and extending to Meta, SSI, xAI and even potentially OpenAI...

（再——）向我们的客户和新读者介绍外部TPU客户快速增长的商业成功，从Anthropic开始，延伸到Meta、SSI、xAI，甚至潜在的OpenAI……

Show that: The more (TPU) you buy, the more (NVIDIA GPU capex) you save! OpenAI hasn't even deployed TPU yet and already increased perf per TCO by getting $\sim 30\%$ off their compute fleet due to competitive threats

证明这一点：你买的（TPU）越多，节省的（NVIDIA GPU资本支出）就越多！OpenAI甚至还没部署TPU，但由于竞争威胁，计算队伍中已经降低了约 $30\%$ 的总有效率

- Explain the circular economy deals for AI Infrastructure.

解释一下人工智能基础设施的循环经济协议。

- Revisit our original TPU deep dive with a refresher on the TPU hardware stack

from silicon down to the software layer.

回顾我们最初的TPU深度分析，回顾TPU硬件堆栈从硅片到软件层的全貌。

- Cover the positive developments on the open software ecosystem front as well as the critical missing ingredient for Google to make the TPU ecosystem a viable challenger to the CUDA moat: open source their XLA:TPU compiler, runtime, and multi-pod "MegaScaler" code.

介绍开源软件生态系统的积极发展，以及谷歌让TPU生态系统成为CUDA护城河有力挑战者的关键缺失要素：开源其XLA：TPU编译器、运行时和多重“MegaScaler”代码。

- In the paywall, we will discuss the implications for Nvidia's moat and compare Vera Rubin to the next gen TPUv8AX/8X (aka Sunfish/Zebrafish)

在付费墙中，我们将讨论对英伟达护城河的影响，并将Vera Rubin与下一代TPUv8AX/8X（又名Sunfish/Zebrafish）进行比较

- Also cover the long term threat to Nvidia.

还要谈谈对英伟达的长期威胁。

First, let's talk about the impact this news has had on the ecosystem. TPU performance has clearly caught the attention of its rivals. Sam Altman has acknowledged "rough vibes" ahead for OpenAI as Gemini has stolen the thunder from OpenAI. Nvidia even put out a reassuring PR telling everyone to keep calm and carry on — we are well ahead of the competition.

首先，让我们谈谈这一消息对生态系统产生的影响。TPU的表现显然引起了竞争对手的关注。Sam Altman承认OpenAI前景“艰难”，因为Gemini抢先了OpenAI的风头。英伟达甚至发布了一份安抚性的宣传，告诉大家保持冷静，继续前进——我们远远领先于竞争对手。

![](images/a4ac474370b85d212d223fb0f083172608138ad75e417e98e6edac4d8a31fc4b.jpg)  
Source: Nvidia   
来源：Nvidia

We understand why. These past few months have been win after win for the Google Deepmind, GCP, and TPU complex. The huge upwards revisions to TPU production

volumes, Anthropic's $>1$ GW TPU buildout, SOTA models Gemini 3 and Opus 4.5 trained on TPU, and now an expanding list of clients being targeted (Meta, SSI, xAI, OAI) lining up for TPUs. This has driven a huge re- rating of the Google and TPU supply chain at the expense of the Nvidia GPU- focused supply chain. While the "sudden" emergence of Google and the TPU supply chain has caught many by surprise, SemiAnalysis institutional product subscribers have been anticipating this for the last year.

我们理解原因。过去几个月，Google Deepmind、GCP和TPU体系接连获胜。TPU产量大幅上调，Anthropic>1GW的TPU构建，基于TPU训练的Gemini 3和Opus 4.5SOTA型号，以及越来越多的客户（Meta、SSI、xAI、OAI）纷纷争取TPU。这导致谷歌和TPU供应链大幅重评，牺牲了英伟达以GPU为核心的供应链。虽然谷歌和TPU供应链的“突然”出现让许多人感到意外，SemiAnalysis机构产品订阅者在过去一年里一直在期待这一趋势。

![](images/563ea77d2b29c1f3c49977b97bc450681e6ca07441c4db223b1f56e3bf03a950.jpg)  
Source: SemiAnalysis and Bloomberg   
来源：SemiAnalysis 和 Bloomberg

Another reason Nvidia has been on the defensive is a growing chorus of skeptics who argue the company is propping up a "circular economy" by funding cash-burning AI startups, essentially moving money from one pocket to another with extra steps. We think this view is misplaced, but it has clearly struck a nerve inside Nvidia. The finance team issued a detailed response, reproduced below.

英伟达之所以处于防御状态，另一个原因是越来越多的怀疑者认为公司通过资助耗费现金的人工智能初创公司，实际上是在支撑“循环经济”，实际上是在通过额外步骤将资金从一个口袋转移到另一个口袋。我们认为这种观点是错误的，但显然它触动了Nvidia内部的神经。财务团队发布了详细回应，内容如下。

# Circular financing is an unsustainable business practice

Claim: NVIDIA is participating in a $610B circular financing scheme whereby NVIDIA invests in AI startups, startups commit to cloud spending, CSPs and startups purchase NVIDIA hardware, NVIDIA recognizes revenue, but the cash never completes the circuit because the underlying economic activity – AI applications generating profit – remains insufficient.

revenue and an even smaller share of approximately $1T raised each year across global private capital markets. In Q3 and Q3 YTD, NVIDIA invested in private companies $3.7B and $4.7B, representing 7% and 3% of revenue, respectively. The companies in NVIDIA's strategic investment portfolio mainly raise capital from third-party financing providers, not from NVIDIA.

Second, NVIDIA is completely transparent about strategic investments, which are reported on the balance sheet in long-term assets and marketable securities, on the income statement in OI&E, and on the cash flow statement in cash flow from investing activities.

Third, the companies in NVIDIA's strategic investment portfolio are growing their own revenues rapidly, indicating a path to profitability and strong underlying customer demand for AI applications. The companies in NVIDIA's strategic investment portfolio predominantly generate revenue from third-party customers, not from NVIDIA.

Source: Nvidia FY26Q3 Earnings Responses, Bernstein Research

来源：英伟达2026财年第三季度财报报告，伯恩斯坦研究

We think a more realistic explanation is that Nvidia aims to protect its dominant position at the foundation labs by offering equity investment rather than cutting prices, which would lower Gross margins and cause widespread investor panic. Below, we outline the OpenAI and Anthropic arrangements to show how frontier labs can lower GPU TCO by buying, or threatening to buy TPUs.

我们认为更现实的解释是，英伟达旨在通过提供股权投资来保护其在基金会实验室的主导地位，而非降价，因为降价会降低毛利率并引发广泛的投资者恐慌。下面，我们将概述OpenAI和Anthropic的合作安排，展示前沿实验室如何通过购买或威胁购买TPU来降低GPU的总使用成本（TCO）。

<table><tr><td colspan="4">The More (TPU) You Buy The More (GPU) You Save</td></tr><tr><td colspan="2"></td><td>OpenAI-NVDA</td><td>Anthropic-NVDA-MSFT</td></tr><tr><td>NVDA GPU Content</td><td>$B/GW</td><td>$22</td><td>$22</td></tr><tr><td>Rest of System Content</td><td>$B/GW</td><td>$12</td><td>$12</td></tr><tr><td>Crit IT Content</td><td>$B/GW</td><td>$34</td><td>$34</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Nvidia Equity Rebate</td><td>$B/GW</td><td>$10</td><td>$5</td></tr><tr><td>Microsoft Equity Rebate</td><td>$B/GW</td><td>$0</td><td>$10</td></tr><tr><td>Nvidia/Partner Discount %</td><td>%</td><td>29%</td><td>44%</td></tr></table>

Source: SemiAnalysis TCO Model, Anthropic and OpenAI   
来源：SemiAnalysis TCO 模型、Anthropic 和 OpenAI

OpenAI hasn't even deployed TPUs yet and they've already saved $\sim 30\%$ on their entire lab wide NVIDIA fleet. This demonstrates how the perf per TCO advantage of TPUs is so strong that you already get the gains from adopting TPUs even before turning one on.

OpenAI甚至还没部署TPU，但他们已经在整个实验室的NVIDIA设备中节省了\~30%。这说明了TPU的每TCO性能优势如此强大，甚至在启用TPU之前，你就已经获得了采用TPU的收益。

Our Accelerator Industry Model, Datacenter Industry Model and Core Research subscribers saw the industry implications well before this was announced and became market consensus. In early August, we shared with our Accelerator Model clients that we saw massive upward revisions for Broadcom / Google TPU orders in the supply chain for 2026. We also revealed that the reason for these order increases was the fact that Google would begin selling systems externally to multiple customers. In early

September, we revealed that one of the big external customers will be Anthropic, with demand of at least 1 million TPUs. This was officially confirmed by Anthropic and Google in October. We also called out Meta as a big TPU customer on the 7th of November, weeks before others. In addition we have discussed other customers as well.

我们的加速器行业模型、数据中心行业模型和核心研究订阅者早在宣布并成为市场共识之前就已看到行业影响。八月初，我们与加速器模型客户分享了2026年Broadcom / Google TPU供应链订单的大幅上调。我们还透露，订单增加的原因是谷歌将开始向多个客户外部销售系统。九月初，我们披露了Anthropic作为主要外部客户之一，需求至少有100万个TPU。这一消息在十月得到了Anthropic和谷歌的正式确认。我们还在11月7日点名Meta是TPU的大客户，比其他公司早了几周。此外，我们也讨论了其他客户。

As a result, our institutional clients have had plenty of heads up on one of the largest performance dispersions in the AI Trade to date. SemiAnalysis was the first to break all these insights because no other research firm can connect the dots from the fabs to supply chain through the datacenters to the labs. To get access to these insights as and stay ahead of the curve: sales@semianalysis.com

因此，我们的机构客户对人工智能行业迄今为止最大的业绩分散之一有了充分的预知。SemiAnalysis是第一个打破所有这些洞见的公司，因为没有其他研究公司能将晶圆厂、供应链、数据中心再到实验室的线索串联起来。要获取这些洞见并保持领先：

sales@semianalysis.com

Onto the deal.

说说正事。

# Google's Big TPU Externalization  
Push and The Anthropic Deal  
谷歌大规模TPU外部化推动与“人为交易”

The TPU stack has long rivaled Nvidia's AI hardware, yet it has mostly supported Google's internal workloads. In typical Google fashion, it never fully commercialized the TPU even after making it available to GCP customers in 2018. That is starting to change. Over the past few months, Google has mobilized efforts across the whole stack to bring TPUs to external customers through GCP or by selling complete TPU systems as a merchant vendor. The search giant is leveraging its strong in-house silicon design capabilities to become a truly differentiated cloud provider.

Furthermore, it aligns with marquis customer Anthropic's continued push to diversify away from its dependence on NVDA.

TPU协议栈长期以来一直与英伟达的AI硬件抗衡，但它主要支持谷歌内部工作负载。按照谷歌的惯例，即使在2018年向GCP客户开放TPU后，谷歌也从未将其完全商业化。这种情况正在发生变化。过去几个月，谷歌已在整个技术栈中动员力量，通过GCP或作为商户供应商销售完整TPU系统，将TPU带给外部客户。这家搜索巨头正利用其强大的内部硅片设计能力，成为真正差异化的云服务提供商。此外，这也与主要客户Anthropic持续推动多元化，摆脱对NVDA的依赖相契合。

来源：半分析代币经济学模型  
![](images/92755d7dd167878173b0af5d5caf3a8aac68888726ada97a8fed1afcc2441ae0.jpg)  
Source: SemiAnalysis Tokenomics Model

The Anthropic deal marks a major milestone in this push. We understand that GCP CEO Thomas Kurian played a central role in the negotiations. Google committed early by investing aggressively in Anthropic's funding rounds, even agreeing to no voting rights and a $15\%$ cap on their ownership to expand the use of TPUs beyond internal Google. This strategy was eased by the presence of former DeepMind TPU talent within the foundation lab, resulting in Anthropic training Sonnet and Opus 4.5 on multiple types of hardware including TPUs. Google has already built a substantial facility for Anthropic, as shown below as part of our building-by-building tracker of AI labs.

Anthropic的交易标志着这一推动的一个重要里程碑。我们了解到GCP首席执行官托马斯·库里安在谈判中发挥了核心作用。谷歌早早承诺，积极投资Anthropic的融资轮，甚至同意不赋予投票权，并限制其持股上限 $15\%$ ，以扩大TPU的使用范围，超出谷歌内部。这一策略因基础实验室中前DeepMind TPU人才的加入而得以缓解，促成了Anthropic培训Sonnet和Opus 4.5在多种硬件上，包括TPUs。谷歌已经为Anthropic建造了一个大型设施，如下图所示，作为我们逐栋楼AI实验室追踪的一部分。

来源：半分析数据中心行业模型  
![](images/f109ec07a40b5d313f8007b9a7a252ae50f2ee4fead54e782d5d6cf978dbd808.jpg)  
Source: SemiAnalysis Datacenter Industry Model

Beyond renting capacity in Google datacenters through GCP, Anthropic will deploy TPUs in its own facilities, positioning Google to compete directly with Nvidia as a true merchant hardware vendor.

除了通过GCP租赁谷歌数据中心的容量外，Anthropic还将在自有设施部署TPU，使谷歌能够直接与英伟达竞争，成为真正的商用硬件供应商。

In terms of the split of the 1M TPUs:

# 关于1M TPU的拆分情况：

1. The first phase of the deal covers 400k TPUv7 Ironwoods, worth ~$10 billion in finished racks that Broadcom will sell directly to Anthropic. Anthropic is the fourth customer referenced in Broadcom's most recent earnings call. Fluidstack, a gold-rated ClusterMax Neocloud provider, will handle on-site setup, cabling, burn-in, acceptance testing, and remote hands work as Anthropic offloads managing physical servers. DC infrastructure will be supplied by TeraWulf (WULF) and Cipher Mining (CIFR).

交易的第一阶段涵盖40万台TPUv7铁木，成品货架价值约100亿美元，博通将直接出售给Anthropic。Anthropic是博通最新财报电话会议中提到的第四个客户。Fluidstack是一家获得金级评级的ClusterMax Neocloud供应商，将负责现场搭建、布线、烧屏、验收测试以及远程作，Anthropic则负责管理物理服务器。直流基础设施将由TeraWulf（WULF）和Cipher Mining（CIFR）提供。

2. The remaining 600k TPUv7 units will be rented through GCP in a deal we estimate at $42 billion of RPO, accounting for most of the $49 billion increase in GCP's backlog reported in the third quarter.

剩余的60万台TPUv7单元将通过GCP租赁，我们估计该交易金额为420亿美元的RPO，占GCP第三季度报告的490亿美元积压订单增长的大部分。

3. We believe additional deals with Meta, OAI, SSI, and xAI could provide additional RPO + direct hardware sales for GCP in coming quarters.

我们认为与Meta、OAI、SSI和xAI的进一步合作，未来几个季度将为GCP带来额外的RPO+直接硬件销售。

Despite heavy internal and external demand, Google has not been able to deploy TPUs at the pace it wants. Even though it has more control over its hardware supply than other hyperscalers that still need curry favor with Jensen, Google's main bottleneck is power.

尽管内部和外部需求都很大，谷歌仍未能以理想的速度部署TPU。尽管谷歌对硬件供应的控制力比其他仍需讨好詹森的超大规模企业更大，但谷歌的主要瓶颈是电力。

While other hyperscalers have expanded their own sites and secured significant colocation capacity, Google has moved more slowly. We believe the core issue is contractual and administrative. Each new datacenter vendor requires a Master Services Agreement, and these are multibillion-dollar, multiyear commitments that naturally involve some bureaucracy. Yet Google's process is especially slow, often taking up to three years from initial discussions to a signed MSA.

当其他超大规模企业扩展了自己的站点并获得了显著的托管容量时，谷歌的动作却更为缓慢。我们认为核心问题在于合同和管理层面。每个新的数据中心供应商都需要一份主服务协议，而这些协议是数十亿美元、多年期的承诺，自然会涉及一定的官僚程序。然

而，谷歌的流程尤其缓慢，从初步讨论到签署MSA通常需要长达三年时间。

Google's workaround carries major implications for Neocloud providers and cryptominers looking to pivot to AI DC infrastructure. Instead of leasing directly, Google offers a credit backstop, an off-balance-sheet "IOU" to step in if Fluidstack cannot pay its datacenter rent.

谷歌的权宜之计对新云提供商和希望转向AI数据中心基础设施的加密挖矿者具有重大影响。谷歌没有直接租赁，而是提供信用后备方案，即在Fluidstack无法支付数据中心租金时，借据（off-balance sheet）来替代。

# Fluidstack Transaction Overview

WULF Compute Signs Three 10-Year Leases with Fluidstack, Including 160+ MW CB-5 Expansion

360+ MW

Critical IT Load

Under Contract at Lake Mariner (CB-3, CB-4 & CB-5)

~\\(6.7Bn

Contract Value

Over Initial 10-Year Terms

10-Year

Extension Options

Could Add Additional $9Bn in Revenue

Google

\~14% Stake in WULF

Structured for Benefit of Lenders During Construction

Backstops $3.2Bn

of Fluidstack Obligations in Support of Project Debt

![](images/f742bfa4bea8c01ef76625f323b04a9cdf4a471a3ac062b0c5271cc0f92dfda8.jpg)

Fluidstack has exercised the option to sign CB-5, adding 160+ MW of Critical IT Load 360+ MW contracted capacity to be delivered by YE 2026

![](images/c61aa2601db7fa93374008235fd091366958d776b6df50eefba382959d2074da.jpg)

TERRAWULF

Source: TeraWulf

来源：TeraWulf

Neoclouds like Fluidstack are nimble and flexible, making it easier for them to deal with new datacenter vendors like reformed cryptominers. This mechanic has been key to our bullish views on the cryptomining industry – notably we were calling out numerous including IREN and Applied Digital at the beginning of the year when stock prices were materially lower.

像Fluidstack这样的新云灵活灵活，使他们更容易应对新兴数据中心厂商，如改革后的加密矿工。这一机制对我们对加密挖矿行业持看法至关重要——尤其是在年初股价大幅下跌时，我们点名了包括IREN和Applied Digital在内的众多公司。

The opportunity for miners rests on a simple dynamic: the datacenter industry faces acute power constraints power, and cryptominers already control capacity through their PPAs and existing electrical infrastructure. We expect many more agreements to follow in the coming weeks and quarters.

矿工的机会基于一个简单的动态：数据中心行业面临严重的电力限制，而加密矿工已经通过其PPA和现有电力基础设施控制了容量。我们预计未来几周和几个季度还会有更多协议。

# How Google reshaped the Neocloud market

# 谷歌如何重塑新云市场

Prior to the Google/Fluidstack/TeraWulf deal, we had not seen any deal with a mere off-balance-sheet "IOU" in the Neocloud market. After the deal, we believe it has become the new de-facto standard financing template. This solves a key headache for Neoclouds looking to secure datacenter capacity and grow their business:

在谷歌/Fluidstack/TeraWulf交易之前，我们从未见过Neocloud市场中仅有单纯的资产负债表外“欠条”交易。交易达成后，我们认为它已成为新的事实标准融资模板。这解决了希望保障数据中心容量并扩大业务的新型云用户的一个关键难题：

- A GPU cluster has a useful and economic life of 4-5years

GPU集群的实用且经济的使用寿命大约是4-5年

- A large datacenter lease is typically $15+$ years, with a typical payback period of $\sim 8$ years.

大型数据中心租赁通常为15+年，回本期通常为~8年。

This duration mismatch has made it very complicated for both Neoclouds and Datacenter vendors to secure financing for projects. But with the rise of the "hyperscaler backstop", we believe the financing issues are solved. We expect a new wave of growth for the NeoCloud industry. Check out our Accelerator and Datacenter models to understand the key beneficiaries. These are the how's and why's behind the Anthropic deal, now let's get into the hardware.

这种持续时间不匹配使得新云和数据中心供应商在为项目融资方面变得非常困难。但随着“超大规模企业后备方案”的兴起，我们相信融资问题已经得到解决。我们预计新云行业将迎来新一轮的增长浪潮。请查看我们的加速器和数据中心模型，了解主要受益者。以下是Anthropic交易背后的原因和过程，现在让我们进入硬件方面。

Furthermore Neoclouds who count Jensen as an investor such as CoreWeave, Nebius, Crusoe, Together, Lambda, Firmus, and Nscale all have a notable incentive to not adopt any competing technology in their datacenter: TPUs, AMD GPUs, or even Arista switches are off limits! This leaves a gaping hole in the market for TPU hosting a combination of crypto miners + Fluidstack to fill the void as TPU neoclouds. In the coming months, we expect to see more neoclouds make the tough decision between pursuing a growing TPU hosting opportunity and securing allocations the latest and greatest Nvidia Rubin systems.

此外，将Jensen列为投资者的Neocloud公司，如CoreWeave、Nebius、Crusoe、Together、Lambda、Firmus和Nscale，都有明显动力避免在其数据中心采用任何竞争技术：TPU、AMD GPU，甚至Arista交换机都被禁止使用！这在市场上留下了一个巨大的空缺，需要托管加密矿工+Fluidstack组合来填补TPU新云的空白。未来几个月，我们预计会看到更多新云用户在追求日益增长的TPU主机机会和获得最新最优质的Nvidia Rubin系统分配之间做出艰难抉择。

# TPUv7 Ironwood – Why do Anthropic and other customers want TPU?

# TPUv7 Ironwood——为什么Anthropic和其他客户都想要TPU？

The answer is simple. It is a strong chip inside an excellent system, and that combination offers compelling performance and TCO for Anthropic. 2.5 years ago, we wrote about Google's compute infrastructure advantage. Even with silicon that lagged Nvidia's on paper, Google's system-level engineering allowed the TPU stack to match Nvidia in both performance and cost efficiency.

答案很简单。它是一颗强力芯片，内置于优秀系统中，这种组合为Anthropic带来了引人注目的性能和TCO。2年半前，我们曾报道过谷歌在计算基础设施上的优势。即使其硅片在纸面上落后于英伟达，谷歌的系统级工程也使TPU技术栈在性能和成本效益上都能与英伟达匹敌。

![](images/117011091b2f60c5a20d61ede2ba3dab472c7008c100bc46401a469099f43959.jpg)

# Google AI Infrastructure Supremacy: Systems Matter More Than Microarchitecture

# 谷歌人工智能基础设施霸主地位：系统比微架构更重要

DYLAN PATEL, GEORGE COZMA, AND GERALD WONG  
APRIL 12, 2023

迪兰·帕特尔、乔治·科兹马和杰拉尔德·黄

2023年4月12日

# Read full story $\rightarrow$ 阅读完整报道

We argued then that "systems matter more than microarchitecture," and the past two years have reinforced that view. Anthropic's massive TPU orders are a direct validation of the platform's technical strength. The GPU ecosystem has shifted forward as well. Nvidia's GB200 represents a major leap forward, pushing Nvidia toward becoming a true systems company that designs full servers rather than only the chip package inside.

当时我们主张“系统比微架构更重要”，过去两年进一步强化了这一观点。Anthropic大量TPU订单直接验证了该平台的技术实力。GPU生态系统也在不断进步。英伟达的GB200代表了一次重大飞跃，推动英伟达成为真正设计全服务器而非仅芯片封装的系统公司。

While we are on the topic of the GB200's huge innovation in rack-scale interconnect, one underappreciated point is that Google has been scaling up TPUs within and across racks since TPU v2 back in 2017! Further down in the report, we feature a deep dive on Google's ICI scale-up networking, the only real rival to Nvidia's NVLink.

说到GB200在机架级互联领域的巨大创新，有一个被低估的事实是，自2017年TPU v2以来，谷歌一直在机架内外扩展TPU！在报告的后面，我们深入探讨了谷歌的ICI扩展网络，这是英伟达NVLink的唯一真正竞争对手。

Google's recent Gemini 3 model is now viewed as the state of the art frontier LLM. Like all earlier versions of Gemini, it was trained entirely on TPUs. That result offers concrete proof of both TPU capability and Google's broader infrastructure advantage.

谷歌最近的Gemini 3型号现在被视为最先进的前沿大型语言模型。与所有早期版本的双子座一样，它完全基于TPU进行训练。这一结果为TPU的能力和谷歌更广泛的发展设施优势提供了有力证据。

Today's attention often centers on hardware for inference and post-training, yet pretraining a frontier model remains the hardest and most resource-intensive challenge in AI hardware. The TPU platform has passed that test decisively. This stands in sharp contrast to rivals: OpenAI's leading researchers have not completed a successful full-scale pre-training run that was broadly for a new frontier model since GPT-4o in May

2024, highlighting the significant technical hurdle that Google's TPU fleet has managed to overcome.

如今的关注点常集中在推理和后期训练的硬件上，但前沿模型的预训练仍然是人工智能硬件中最艰难且最耗资源的挑战。TPU的平台在这一考验中表现得非常出色。这与竞争对手形成鲜明对比：OpenAI的顶尖研究人员自2024年5月GPT-4o以来，尚未完成广泛针对新前沿模型的全面预训练，凸显了谷歌TPU团队克服的重大技术障碍。

One of the key highlights of the new model include noticeable gains in tool calling and agentic capability, especially on longer-horizon tasks for economically valuable tasks. Vending Bench is an evaluation that aims to measure how well models would run a business over a long period of time by placing them as the owner of a simulated vending machine business and Gemini 3 destroyed the competition.

新模型的一个关键亮点是工具调用和代理能力的显著提升，尤其是在经济价值较高的长期任务上。自动售货台是一种评估，旨在通过将模型置于模拟自动售货机企业的所有者中，衡量长期经营企业的能力，而Gemini3击败了竞争对手。

![](images/4b0c6853817392100b24ee785db768d46b56ea45e5ea67228f2be5e13c16f86b.jpg)  
来源：Vending-Bench

This launch brought not just improved capabilities but new products. Antigravity, a product born from the acqui-hire of former Windsurf CEO Varun Mohan and team, is Google's answer to OpenAI's Codex, officially entering Gemini into the vibe coding token guzzling wars.

此次发布不仅带来了性能提升，还带来了新产品。Antigravity是一款由前Windsurf CEO Varun Mohan及其团队收购而诞生的产品，是谷歌对OpenAI代码Codex的回应，正式让Gemini加入了氛围编码代币大战。

For Google to quietly muscle in and establish a performance lead in one of the most challenging hardware problems is a truly impressive feat for a company whose core business isn't, or should we say, wasn't in hardware business.

谷歌能够悄然介入并在最具挑战性的硬件问题之一中取得性能领先，对于一家核心业务并非硬件业务的公司来说，这无疑是一项令人印象深刻的成就。

# Microarchitecture is still a big deal: Ironwood nears Blackwell

# 微架构依然是个大问题：Ironwood接近Blackwell

The corollary to "Systems matter more than Microarchitecture", is that while Google has been pushing the boundary on system and networking design, TPU silicon itself wasn't too ground-breaking. Since then, TPU silicon has made massive strides with the latest generations.

“系统比微架构更重要”的推论是，虽然谷歌在系统和网络设计上不断突破边界，但TPU硅片本身并不算开创性。自那以后，TPU硅在最新一代产品中取得了巨大进步。

From the outset, Google's design philosophy has been more conservative on silicon relative to Nvidia. Historically, TPUs have shipped with significantly fewer peak theoretical FLOPs, and lower memory specs than corresponding Nvidia GPUs.

从一开始，谷歌在硅芯片设计理念上相较于英伟达更为保守。历史上，TPU出厂时峰值理论FLOP数量明显少于相应的英伟达GPU和更低的内存规格。

There are 3 reasons for this. First, Google places a high internal emphasis on 'RAS' (Reliability, Availability, and Serviceability) for their infrastructure. Google prefers to sacrifice absolute performance in exchange for greater hardware uptime. Running things to the limit means higher instances of hardware mortality which has a real TCO impact in terms of system downtime and hot spares. After all, the hardware you cannot use has infinite TCO relative to performance.

这有三个原因。首先，谷歌在其基础设施中高度重视“RAS”（可靠性、可用性和可服务性）。谷歌更愿意牺牲绝对性能，以换取更高的硬件运行时间。运行到极限意味着硬件死亡率更高，这对系统的停机时间和热备箱对TCO有真正的影响。毕竟，你不能用的硬件相对于性能来说，总有价值（TCO）是无限的。

The second reason is that up until 2023, Google's primary AI workload was recommendation system models to power their core Search and Ad properties. RecSys workloads carry much lower arithmetic intensity compared to LLM workloads which means fewer FLOPs are required relative to every bit of data that is transferred.

第二个原因是，直到2023年，谷歌的主要AI工作负载是推荐系统模型，以驱动其核心搜索和广告属性。RecSys工作负载的算术强度远低于LLM工作负载，这意味着相对于传输的每比特数据，所需的FLOP数量更少。

![](images/d8e63a3bf700de288f0ff0e801c4dbe163bd94a8d1b3788a20b8fad325417c91.jpg)

The third comes down to the utility of "peak theoretical FLOPs" numbers that are marketed and how they can be manipulated. Merchant GPU providers like Nvidia and AMD want to market the best performance specifications possible for their chips. This incentivizes them to stretch marketed FLOPs to the highest number possible. In practice, these numbers are unable to be sustained. On the other hand, the TPU has primarily been internal facing, with much less pressure to inflate these specifications externally. This has important implications that we'll discuss further. The generous way to look at it would be Nvidia is better at DVFS therefore happy to report peak specs only.

After we ushered in the LLM era, there has been a clear shift in Google's TPU design philosophy. We can see that with the 2 most recent TPU generations that were designed-post LLM: TPUv6 Trillium (Ghostlite) and TPUv7 Ironwood (Ghostfish) reflect that change. We can see in the chart below that for TPUv4 and v5, compute throughput was much lower than the Nvidia flagship at the time. TPUv6 came very close to the H100/H200 on FLOPs, but it came 2 years later than the H100. With TPU v7, the gap narrows further with servers available only a few quarters later, while delivering almost the same level of peak theoretical FLOPs.

在我们开启大型语言模型时代后，谷歌的TPU设计理念发生了明显转变。我们可以从最近两代大型语言模型之后设计的TPU世代看到这一点：TPUv6三叶草（Ghostlite）和TPUv7铁木（Ghostfish）反映了这一变化。从下面的图表可以看到，TPUv4和v5的计算吞吐量远低于当时的Nvidia旗舰机。TPUv6在浮点卖点上非常接近H100/H200，但比H100晚了两年。而TPU v7则进一步缩小，服务器仅在几个季度后可用，理论峰值FLOP表现几乎保持相同水平。

![](images/f2ebc4e644003babbb4f1ae919b212f6fed00f6b295e5e1546e4835db3bd31f3.jpg)  
Source: SemiAnalysis, Nvidia, Google   
来源：SemiAnalysis、Nvidia、Google

What drove these performance gains? Partially it's that Google started announcing TPUs as they ramp into production rather than after the next generation was being deployed. Furthermore, TPU v6 Trillium is manufactured on the same N5 node as

TPU v5p with similar silicon area but was able to deliver a whopping 2x increase in peak theoretical FLOPs with significantly less power! For Trillium, Google quadrupled the size of each systolic array to $256 \times 256$ tiles from $128 \times 128$ , and this increase in array size is what has delivered the increase in compute.

这些性能提升的驱动力是什么？部分原因是谷歌开始在TPU进入生产阶段发布，而不是等到下一代产品部署后才发布。此外，TPU v6 Trillium 与 TPU v5p 在同一颗 N5 节点上制造，硅面积相近，但理论峰值 FLOP 提升了惊人的两倍，功耗显著降低！对于 Trillium，谷歌将每个系统阵列的大小从 $128 \times 128$ 增加到 $256 \times 256$ ，正是这种阵列尺寸的增加带来了计算量的提升。

<table><tr><td colspan="6">Google TPU Chip Specifications</td></tr><tr><td></td><td>Unit</td><td>TPU v5e (Viperlite)</td><td>TPU v5p (Viperfish)</td><td>TPU v6 (Trillium)</td><td>TPU v7 (Ironwood)</td></tr><tr><td colspan="6">Chip Specifications</td></tr><tr><td>Logic Die Configuration</td><td>-</td><td>1x Compute Die, 1x IOD, 2x HBM2E 4-Hi</td><td>1x Compute Die, 1x IOD, 6x HBM2E 8-Hi</td><td>1x Compute Die, 1x IOD, 2x HBM3 8-Hi</td><td>2x Compute Dies, 1x IOD, 8x HBM3E 8-Hi</td></tr><tr><td>System availability</td><td>-</td><td>4Q23</td><td>1Q24</td><td>4Q24</td><td>4Q25</td></tr><tr><td>Foundry Node (compute)</td><td>-</td><td colspan="2">N5</td><td>N5P</td><td>N3E</td></tr><tr><td>HBM Capacity</td><td>GB</td><td>16GB HBM2E</td><td>95GB HBM2E</td><td>32GB HBM3</td><td>192GB HBM3E</td></tr><tr><td>HBM Bandwidth</td><td>GB/s</td><td>819</td><td>2,765</td><td>1,640</td><td>7,380</td></tr><tr><td>Packaging</td><td>-</td><td colspan="4">CoWoS-S</td></tr><tr><td>FP8 TFLOPs (Dense)</td><td>TFLOPs</td><td>-</td><td>459</td><td>918</td><td>4,614</td></tr><tr><td>INT8 TFLOPs (Dense)</td><td>TFLOPs</td><td>394</td><td>918</td><td>1,836</td><td>4,614</td></tr><tr><td>BF16 TFLOPs (Dense)</td><td>TFLOPs</td><td>197</td><td>459</td><td>918</td><td>2,307</td></tr><tr><td>Chip TDP</td><td>W</td><td>~300</td><td>~550</td><td>~390</td><td>~980</td></tr><tr><td colspan="6">Scale Up Networking</td></tr><tr><td>Scale Up Topology</td><td>-</td><td>2D Torus</td><td>3D Torus</td><td>2D Torus</td><td>2D/3D Torus</td></tr><tr><td>Interchip Interconnect Bandwidth Uni-directional</td><td>Gb/s</td><td>1,600</td><td>4,800</td><td>3,200</td><td>4,800</td></tr><tr><td>TPU Pod Size</td><td>#</td><td>256</td><td>8,960</td><td>256</td><td>9,216</td></tr></table>

Source: SemiAnalysis, Google   
来源：SemiAnalysis，谷歌

Trillium was also the last of the “E” (lite) SKUs which meant it was equipped with only 2 sites of HBM3. While Trillium closed the gap to Hopper on compute, it fell far short of the H100/H200 on memory capacity and bandwidth, with only 2 stacks of HBM3 vs 5 and 6 stacks of HBM3 and HBM3E respectively. This made it painful to use for novices, but the performance TCO achieved for Trillium is unbeatable if you get shard your model properly and utilize all those cheap FLOPS.

Trillium也是最后一款“E”（轻量版）SKU，这意味着它仅配备了两个HBM3站点。虽然Trillium在计算能力上追赶了Hopper，但在内存容量和带宽方面远不及H100/H200，HBM3仅有2个堆栈，而HBM3和HBM3E则分别为5个和6个堆栈。这让新手用起来很麻烦，但如果你正确地处理模型分片并利用那些廉价的FLOPS，Trillium实现的性能TCO无可匹敌。

![](images/e57b0fd02445008d08f0d2e87c8126e5209036bbebf41f89976f2c3c004bfe83.jpg)  
Source: SemiAnalysis

TPU v7 Ironwood is the next iteration where Google nearly completely closes the gap to the corresponding Nvidia flagship GPU on FLOPs, memory, and bandwidth albeit with general availability 1 year later than Blackwell. Compared to the GB200, FLOPs and memory bandwidth only have a slight shortfall, with capacity being the same with 8-Hi HBM3E, which is of course a significant shortfall to GB300 which has 288GB of 12-Hi HBM3E.

TPU v7 Ironwood 是谷歌在 FLOP、内存和带宽方面几乎完全缩小与 Nvidia 旗舰 GPU 差距的下一个版本，尽管其正式上市比 Blackwell 晚了一年。与 GB200 相比，FLOP 和内存带宽仅有轻微不足，8-Hi HBM3E 的容量相同，这当然比 GB300 拥有 288GB 的 12-Hi HBM3E 来说是个显著的不足。

![](images/6f13a772b3dfcdc3df5561150d3887c24dccbe251ac95e99e1baacf0e312bbc3.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

Theoretical absolute performance is one thing but what matters is real world performance per Total Cost of Ownership (TCO).

理论上的绝对性能是一回事，但重要的是实际的总拥有成本（TCO）表现。

While Google procures TPUs through Broadcom and pays a hefty margin, it is significantly less than the margin Nvidia earns on not only the GPUs they sell but entire the whole system including CPUs, Switches, NICs, system memory, cabling and connectors. From Google's perspective this results in the all-in TCO per Ironwood chip for the full 3D Torus configuration being $\sim 44\%$ lower than the TCO of a GB200 server.

虽然谷歌通过博通采购TPU并支付高额利润，但这远低于英伟达不仅销售GPU的利润率，还低于整个系统（包括CPU、交换机、网卡、系统内存、线缆和连接器）的利润。从谷歌的角度来看，这导致全3D Torus配置的Ironwood芯片全部TCO比GB200服务器的TCO低\~44%。

This more than makes up for the $\sim 10\%$ shortfall on peak FLOPs and peak memory bandwidth. This is from the perspective of Google and the price they procure TPU servers at.

这完全弥补了峰值浮点和峰值内存带宽约 $10\%$ 的不足。这是从谷歌的角度和他们采购TPU服务器的价格来看的。

<table><tr><td colspan="6">Nvidia vs TPU SKUs Performance per TCO Comparison</td></tr><tr><td>Chip</td><td>Unit</td><td>GB200 NVL72 (Spectrum)</td><td>GB300 NVL 72 (Spectrum)</td><td>TPU v7 - 3D Torus - Internal</td><td>TPU v7 - 3D Torus - External</td></tr><tr><td>Customer Profile</td><td></td><td>Hyperscaler</td><td>Hyperscaler</td><td>Hyperscaler</td><td>Neocloud Giants</td></tr><tr><td>Total Cost per Unit per Hour</td><td>USD/hr/GPU</td><td>$2.28</td><td>$2.73</td><td>$1.28</td><td>$1.60</td></tr><tr><td>Capital Cost as % of Total Ownership Cost</td><td>%</td><td>77.4%</td><td>79.0%</td><td>72.7%</td><td>72.7%</td></tr><tr><td>Marketed TFLOPS (FP8)</td><td>TFLOPS</td><td>5,000</td><td>5,000</td><td>4,614</td><td>4,614</td></tr><tr><td>Marketed TFLOPS (FP4)1</td><td>TFLOPS</td><td>10,000</td><td>15,000</td><td>4,614</td><td>4,614</td></tr><tr><td>Memory Bandwidth per Logical GPU</td><td>TB/s</td><td>8.0</td><td>8.0</td><td>7.3</td><td>7.3</td></tr><tr><td>Memory Capacity</td><td>GB</td><td>192</td><td>288</td><td>192</td><td>192</td></tr><tr><td>Marketed TFLOPS (FP8) / Memory Bandwidth</td><td>TFLOPS/TB/s</td><td>625</td><td>625</td><td>632</td><td>632</td></tr><tr><td>TCO per Marketed FP8 Dense PFLOP</td><td>$/hr per PFLOP</td><td>$0.46</td><td>$0.55</td><td>$0.28</td><td>$0.40</td></tr><tr><td>TCO per Marketed FP4 Dense PFLOP</td><td>$/hr per PFLOP</td><td>$0.23</td><td>$0.18</td><td>$0.28</td><td>$0.40</td></tr><tr><td>TCO per Memory Bandwidth</td><td>$/hr per TB/s</td><td>$0.28</td><td>$0.34</td><td>$0.18</td><td>$0.25</td></tr><tr><td>TCO per Memory Capacity</td><td>$/hr per TB</td><td>$11.87</td><td>$9.47</td><td>$6.67</td><td>$9.65</td></tr></table>

Source: SemiAnalysis AI TCO Model   
来源：SemiAnalysis AI TCO 模型

What about Google's external customers when Google adds their margin on top? We assume that in the case where Google earns a margin on leasing TPU 7 to external customers that the TCO per hour can still be up to $\sim 30\%$ lower than the cost of the GB200 and $\sim 41\%$ lower than the cost of the GB300. This is what we believe is reflective of Anthropic's pricing via GCP.

当谷歌将外部客户的利润加到顶端时，他们会怎么办？我们假设，如果谷歌通过将TPU7租赁给外部客户获得利润，每小时的总使用成本仍可比GB200的成本低约 $30\%$ ，比GB300的成本低 $\sim 41\%$ 。我们认为这反映了Anthropic通过GCP定价的特点。

![](images/4858128938b46145fdbbe21c5c135cb9679f18dca929f1de33c8f31d6380a9ec.jpg)

Source: SemiAnalysis AI TCO Model

来源：SemiAnalysis AI TCO 模型

# WhyAnthropicIsBettingonTPUs为什么Anthropic押注TPU

Comparing theoretical FLOPs tells only part of the story. What matters is effective FLOPs, since peak numbers are almost never reached in real-world workloads.

比较理论上的浮点只讲述了部分情况。关键是有效的FLOP，因为在实际工作负载中几

# 乎不会达到峰值。

In practice, Nvidia GPUs typically achieve only about a small portion of their theoretical peak once communication overhead, memory stalls, power limits, and other system effects are factored in. A good rule of thumb for training is $30\%$ , but utilization also varies heavily by workload. A large share of the gap comes down to software and compiler efficiency. Nvidia's advantage here stems from the CUDA moat and the wide set of open source libraries that come out of the box, helping workloads run efficiently with high realized FLOPs and memory bandwidth.

实际上，考虑到通信开销、内存停滞、功耗限制及其他系统影响，Nvidia GPU通常只能达到理论峰值的一小部分。培训的一个经验法则是 $30\%$ ，但利用率也因工作量而异。很大一部分差距归结于软件和编译器的效率。英伟达在这方面的优势来自CUDA护城河和开箱即用的大量开源库，帮助工作负载高效运行，实现高FLOP和内存带宽。

The TPU software stack is not as easy to use, though this is beginning to change. Inside Google, TPUs benefit from excellent internal tooling that is not exposed to external customers, which makes out of the box performance weaker. However, this only applies to small and/or lazy users, and Anthropic is neither of those.

TPU软件栈使用起来不那么简单，尽管这种情况正在开始改变。在谷歌内部，TPU受益于优秀的内部工具，这些工具不会暴露给外部客户，这使得开箱即用的性能较差。不过这只适用于小用户和/或懒惰用户，而Anthropic都不是。

Anthropic has strong engineering resources and ex-Google compiler experts who know both the TPU stack and understand their own model architecture well. They can invest in custom kernels to drive high TPU efficiency. As a result, they can reach substantially higher MFU and much better $/ / \mathrm{PFLOP}$ performance.

Anthropic拥有强大的工程资源和前谷歌编译器专家，他们既熟悉TPU栈，也熟悉自己的模型架构。他们可以投资定制内核，以提升高TPU效率。因此，它们可以实现显著更高的MFU和更优的 $/ / \text{PFLOP}$ 性能。

We believe that despite lower marketed peak FLOPs, TPUs can reach higher realized Model FLOP Utilization (MFU) than Blackwell, which translates into higher effective FLOPs for Ironwood. A major reason is that marketed GPU FLOPs from Nvidia and AMD are significantly inflated. Even in tests designed to maximize throughput through GEMMs shaped far from real workloads, Hopper only reached about $\sim 80\%$ of peak, Blackwell landed in the 70s, and AMD's MI300 series in the 50s-60s.

我们认为，尽管峰值浮卖价较低，TPU的实现模型浮卖利用率（MFU）仍高于Blackwell，这为Ironwood带来了更高的有效浮付率。一个主要原因是Nvidia和AMD发布的GPU浮现率明显被高估。即使在设计通过远离实际工作负载的GEMM最大化吞吐量的测试中，Hopper也只达到了峰值的约 $80\%$ 左右，Blackwell在70年代登陆，AMD的MI300系列则在50至60年代。

The limiting factor is power delivery. These chips cannot sustain the clock speeds used in the peak math. Nvidia and AMD implement Dynamic Voltage and Frequency Scaling which means that the chip's clock frequency is dynamically adjusted based on power consumption and thermals rather than a stable clock frequency that can actually be sustained. Nvidia and AMD then select the highest clock frequency that could possibly be delivered, even if very intermittently, to be used in the calculation of

peak theoretical FLOPs (operations per cycle per ALU x number of ALUs x cycles per second i.e. clock frequency).

限制因素是功率输出。这些芯片无法维持峰值数学中使用的时钟频率。英伟达和AMD实现了动态电压和频率缩放，这意味着芯片的时钟频率是根据功耗和散热动态调整，而不是一个可以持续的稳定时钟频率。随后，英伟达和AMD选择可能实现的最高时钟频率，即使非常间歇性，用于计算理论峰值FLOP（每周期作数每ALUXALU数量x每秒周期，即时钟频率）。

There are other tricks that are employed, like running GEMMs on tensors filled with zeroes, as $0 \times 0 = 0$ , the transistors don't need to switch state from 0 to 1, therefore reducing the power draw of each operation. Of course, in the real world, zero-filled tensors are not multiplied together.

还有其他技巧，比如在充满零的张量上运行GEMM，因为 $0 \times 0 = 0$ ，晶体管无需从0切换状态到1，从而降低每次作的功耗。当然，在现实世界中，零填充张量不会相乘。

![](images/59f99fce68bae18e60a05cb19e5858052ee1ec782404bc0e90f39ec126a97ce0.jpg)

# MI300X vs H100 vs H200 Benchmark Part 1: Training - CUDA Moat Still Alive

MI300X vs H100 vs H200基准测试 第一部分：训练——CUDA护城河依然存在

DYLAN PATEL, DANIEL NISHBALL, AND REYK KNUHTSEN DECEMBER 23, 2024

迪兰·帕特尔、丹尼尔·尼什博尔和雷克·克努森

2024年12月23日

Read full story $\rightarrow$ 阅读完整报道

When we put together much lower TCO and higher effective FLOPs utilization, from the perspective of Google the $ per effective FLOP becomes much cheaper, with ~15% MFU being the breakeven with GB300 at 30% MFU. This means if Google (or Anthropic) manages to hit half the FLOPs utilization of GB300, they still come out even. Of course, with Google's elite compiler engineer team and deep understanding of their own models, the MFU they can realize on TPUs could be 40% potentially. That would be a whopping ~62% reduction in cost per effective training FLOP!

当我们把更低的总销售成本（TCO）和更高的有效浮点利用率结合起来时，从谷歌的角度来看，每个有效浮卖点的美元成本会变得更便宜，约 $15\%$ 的MFU是盈亏平衡，而GB300则是 $30\%$ 的MFU。这意味着即使谷歌（或Anthropic）能达到300GB的FLOP使用率的一半，它们仍然能持平。当然，凭借谷歌顶尖的编译器工程师团队和对自身模型的深刻理解，他们在TPU上实现的MFU潜力可能达到 $40\%$ 。这将是每次有效训练失败的成本大幅降低 $\sim 62\%$ ！

![](images/57ba33b36c48fb78745918b8f0b26a82e4fc53112f75d3fc140cd4023c16d822.jpg)

However, when looking at the 600K rented TPUs, when we incorporate the higher TCO that Anthropic pays (ie inclusive of Google's margin stacking) into this analysis, we estimate the cost to Anthropic to be \(1.60 per TPU-hour from GCP, narrowing the TCO advantage. We believe that Anthropic can realize \(40\%\) MFU on TPUs due to both their focus on performance optimization as well as the TPU's marketed FLOPs inherently being more realistic. This provides Anthropic with a staggering \(\sim 52\%\) lower TCO per effective PFLOP compared to GB300 NVL72. The equilibrium where TCO per effective FLOP compared to the GB300 baseline is the same is at a much lower \(19\%\) extracted MFU for Anthropic. This means that Anthropic can suffer a sizeable performance shortfall relative to the baseline GB300 and the perf/TCO for training FLOPs still ends up being the same as the baseline Nvidia system.

然而，在考虑60万租赁TPU时，当我们将Anthropic支付的更高TCO（即包含Google的利润堆叠）纳入分析时，我们估计Anthropic从GCP支付的每TPU小时成本为1.60美元，缩小了TCO优势。我们认为Anthropic能够实现TPU的 $40\%$ MFU，这既是因为他们注重性能优化，也因为TPU市场推广的FLOP本身更为真实。这使得Anthropic每有效PFLOP的总总使用成本（TCO）相比GB300 NVL72低出惊人约 $52\%$ 。在Anthropic提取MFU的 $19\%$ 时，每有效FLOP的TCO与GB300基线相等的平衡点是如此。这意味着Anthropic相较于基础GB300可能会有较大的性能劣势，而训练FLOP的效能/TCO最终还是和基础Nvidia系统一样。

![](images/9d89ef869ca35ad3aea9dd426c1dfb69094b6d5a725ca9b1d847235d3ccf0e5b.jpg)  
*Note: Assumes GCP earns a margin when renting TPU 7 to external customers   
Source: SemiAnalysis   
来源：SemiAnalysis

FLOPs are not the end all and be all for performance, memory bandwidth is super important for inference, especially on the bandwidth intensive decode step. It should be no surprise that $\$ per$ memory bandwidth for the TPU also ends up being much cheaper than GB300. There is significant evidence that at small message sizes such as 16MB to 64MB (loading an expert of a single layer), TPU’s even achieve higher memory bandwidth utilization then GPUs.

FLOP并不是性能的全部，内存带宽对推理非常重要，尤其是在带宽密集的解码步骤。TPU每内存带宽的花费也远低于GB300，这并不令人意外。有大量证据表明，在16MB

![](images/75c684be60c03c979b3147325c219a2fe82788be2de1ff33349cd257e7ed9779.jpg)  
Source: SemiAnalysis AI TCO Model   
来源：SemiAnalysis AI TCO 模型

All of this translates into more efficient compute to train and serve a model.

Anthropic's release of Opus 4.5 continued the usual focus on coding, setting a new SWE-Bench record. The main surprise was a $\sim 67\%$ price cut on the API. This price cut paired with the lower morbidity and higher token efficiency of the model compared to Sonnet (76% fewer tokens to match Sonnet's best score, and 45% fewer to exceed it by 4 points) means Opus 4.5 is the best model for coding use cases and could effectively raise Anthropic's realized token pricing as Sonnet is over $90\%$ of token mix today.

所有这些都转化为更高效的计算来训练和服务模型。Anthropic发布的Opus 4.5延续了对编码的常规关注，创造了新的SWE-Bench纪录。最令人惊讶的是API降价\~67%。这一降价，加上模型相比Sonnet更少冗长且代币效率更高（少了76%以匹配Sonnet最佳分数，少45%以超越4分），使得Opus 4.5成为编码用例的最佳模型，有望有效提升Anthropic实现的代币定价，因为Sonnet目前占代币组合的90%以上。

![](images/114fee6650c13b8e83c4e39761222e8b3e5c73973e609521e2aadb3483faaa28.jpg)  
Source: SemiAnalysis Tokenomics Model, Anthropic as of 11/24/25   
来源：半分析代币经济学模型，截至2025年11月24日的人格模型

![](images/34d76a7c652c1c1e40382fd2bc90ca1554b1d4918409cd92bea621a8064bd76c.jpg)

![](images/bd03ada7326a588b2fbb868fdba3b81ef9366c44a551485ec2eacb642c595245.jpg)  
Source: Anthropic and SemiAnalysis Tokenomics Model, 50:1 ISL:OSL   
来源：拟人与半分析代币经济学模型，50：1 ISL：OSL

# Google threading the needle on margins

# 谷歌“穿针”的边际线

When it comes to pricing for external customers, Google needs to thread the needle to balance their own profitability whilst offering customers a competitive proposition. Our estimate for Anthropic pricing is on the lower end of ranges we've heard for external pricing. For a flagship customer such as Anthropic, who will provide valuable input into both the software and hardware roadmap whilst ordering a huge amount of volumes, we'd expect sweetheart pricing. While Nvidia's eye-watering 4x markup (~75% gross margin) offers a lot of room for pricing flexibility, a good amount of oxygen is sucked away by Broadcom. Broadcom, as the TPU's co-designer, earns a high margin on the silicon which is the largest component of system BOM. Still, this leaves a lot of room for Google to earn very good acceptable margins.

在为外部客户定价方面，谷歌需要在平衡自身盈利能力的同时，为客户提供有竞争力的方案。我们对Anthropic定价的估算处于外部定价范围的较低端。对于像Anthropic这样的旗舰客户，他们将在软件和硬件路线图上提供宝贵建议，同时订购大量订单，我们预计会有优惠的价格。虽然英伟达惊人的4倍加价（ $\sim 75\%$ 毛利率）为定价灵活性提供了很大空间，但博通却吸走了不少空间。作为TPU的联合设计者，博通在硅片上获得高利润率，而硅片是系统物料清单中最大的组成部分。不过，这仍然为谷歌赚取相当可接受的利润空间留出了很大空间。

We can see this from comparing the GCP Anthropic deal to other large GPU-based cloud deals. Note that this is looking at the 600k TPUs that is being rented with the remaining 400k TPU v7 chips being bought upfront by Anthropic.

我们可以从GCP Anthropic的交易与其他大型GPU云交易的对比中看到这一点。请注意，这里指的是租赁的60万TPU，剩余的40万TPU v7芯片由Anthropic提前购买。

Under these assumptions, the TPU v7 economics show superior EBIT margins than the other large GPU-based cloud deals we have observed, with only OCI-OpenAI coming close. Even with Broadcom's margin stack on the chip-level BOM, Google can still eke out far superior margins and returns than much more commoditized GPU deals. This is where the TPU stack allows GCP to be a truly differentiated CSP. Meanwhile someone like Microsoft Azure, whose ASIC program is struggling, is confined to earning more mediocre returns in the more business of leasing merchant

hardware.

在这些假设下，TPU v7经济学显示出优于我们观察到的其他大型基于GPU云交易的EBIT利润率，只有OCI-OpenAI接近。即使博通在芯片级物料清单上建立了利润体系，谷歌仍然能获得远远优于商品化GPU协议的利润率和回报。这正是TPU栈使GCP成为真正差异化CSP的地方。与此同时，像Microsoft Azure这样的ASIC项目陷入困境，只能在租赁商用硬件的业务中获得平庸的回报。

![](images/949cc5537b20d97d31ef1cfc26ef079c71015f7be6ffaa724e16f90d78b14448.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

# TPU system and network architecture  
TPU系统与网络架构

We’ve so far discussed how TPUs compare to Nvidia GPUs, focusing on per chip specs and the shortcomings. Now, let’s get back to the system discussion which is where TPU’s capabilities really start to diverge. One of the most distinctive features of the TPU is its extremely large scale up world size through the ICI protocol. The world size of a TPU pod reaches 9216 Ironwood TPUs, with large pod sizes being a feature of TPUs as early as TPUv2 back in 2017 scaling up to a full 256 1024-chip cluster size. Let’s start at the rack level, the basic building block of each TPU superpod.

到目前为止，我们已经讨论了TPU与英伟达GPU的比较，重点关注每颗芯片的规格和不足之处。现在，让我们回到系统讨论，这正是TPU能力真正开始分歧的地方。TPU最显著的特点之一是通过ICI协议实现了极其大规模的全球规模。TPU单元的世界规模可达9216个Ironwood TPU，早在2017年TPUv2发布时就已具备大型单元，扩展至完整的256个1024芯片集群。我们先从机架层面说起，这是每个TPU超级舱的基本构建单元。

# Ironwood Rack Architecture 铁木架架构

![](images/a0eec3556314113d42f8d5767e7113c7bbd05ed12d8c2efa2b83ccc1ec9d1f5f.jpg)

![](images/341ec766550f97380c1e6c00c2abf9466bef8c0f3c71653c196cfbcdb12d3749.jpg)  
Source: Google at Hot Chips 2025   
来源：Google 2025 Hot Chips

The TPU rack has a similar design over the last couple of generations. Each rack consists of 16 TPU Trays, 16 or 8 Host CPU Trays depending on the cooling configuration, a ToR Switch, power supply units, and BBUs.

TPU机架在过去几代中设计类似。每个机架由16个TPU托盘、16个或8个主机CPU托盘（根据散热配置）、一个ToR开关、电源单元和BBU组成。

# TPU v7 Ironwood Rack

![](images/6d7f84392ebe954f720ff0e8133948a7dce231731c3c623f34acb17c30ca19f8.jpg)

![](images/ca3003885d21a1a6c6945ccc6179b4eaae22c4a7c5f4c598fd358f88853e7f8c.jpg)

Source: SemiAnalysis

来源：SemiAnalysis

Each TPU tray consists of 1 TPU board with 4 TPU chip packages mounted. Each Ironwood TPU will have 4 OSFP cages for ICI connections and 1 CDFP PCIe cage for the connection to the Host CPU.

每个TPU托盘由1块TPU板组成，安装了4个TPU芯片封装。每个Ironwood TPU将配备4个OSFP笼用于ICI连接，以及1个CDFP PCIe笼用于主机CPU连接。

# TPU v7 Ironwood Tray

![](images/0e1882d12275a336430f0f36895fdd4afa6e6c2accdcc915c807959ed9c28685.jpg)

# 16 OSFP Cagesi

# 4 CDFP PCIe cages (on the other side of the boards)

Source: SemiAnalysis

来源：SemiAnalysis

![](images/65de502294ddf875fc24f18bd538b4bb8cbd7c915b96eb213bafb5beb601aba9.jpg)

Source: Google

来源：Google

Google has been implementing liquid cooled TPU racks since TPU v3 in 2018, but there are still some TPU generations in between that were designed to be air-cooled. The main difference between the liquid cooled and the air-cooled rack is that the air-cooled rack has 2 TPU trays to 1 host CPU tray ratio while the liquid cooled rack has a 1 to 1 ratio instead.

谷歌自2018年TPU v3起就开始实施液冷TPU机架，但中间仍有一些TPU世代设计为风冷。液冷机架和风冷机架的主要区别在于，风冷机架有2个TPU托盘对1个主机CPU托盘的比例，而液冷机架则是1：1的比例。

![](images/eb23be1d4daac309239e5017d1bcebf3d819f83f8bf72ec9463168b6f43825a8.jpg)

![](images/14aed1449153a033ee7858037b3760fa6a4915d4ab94538b9f119420be837136.jpg)

Source: SemiAnalysis, Google

来源：SemiAnalysis，谷歌

An innovative design of TPU's liquid cooling is that the flow rate of the coolant is actively controlled by the valves. This enables much more efficient cooling as the flow can be adjusted depending on the amount of workload that each chip has at any given time. Google's TPU has also long adopted vertical power delivery, in which the VRM modules of the TPUs are on the other side of the PCB board. These VRM modules also require a cold plate for cooling.

TPU液冷的创新设计是通过阀门主动控制冷却液的流量。这使冷却效率大大提升，因为流量可以根据每颗芯片当前的工作负载进行调整。谷歌的TPU长期采用垂直电源传输，TPU的VRM模块位于PCB板的另一侧。这些VRM模块还需要冷却板来冷却。

Overall, the TPU rack design is much simpler than that of the Nvidia Oberon NVL72 design, which has a much higher density and utilizes a backplane to connect GPUs to scale up switches. The scale up connections between the TPU trays are all over external copper cables or optics, which will be explained in the ICI section below. The connection between the TPU tray and the CPU tray is also over PCIe DAC cable.

总体而言，TPU机架设计比Nvidia Oberon NVL72设计简单得多，后者密度更高，并利用背板连接GPU以扩大交换机规模。TPU托盘之间的放大连接全部通过外部铜缆或光学元件进行，相关内容将在下文ICI部分详细说明。TPU托盘和CPU托盘之间的连接也是通过PCIe DAC线缆连接的。

# Inter-Chip Interconnect (ICI) – The Key to Expanding Scale-Up World

# Size

# 芯片间互联（ICI）——扩大全球规模化的关键

The building block of Google's ICI scale-up network for TPUv7 is a 4x4x4 3D torus consisting of 64 TPUs. Each 4x4x4 cube of 64 TPUs maps to one physical rack of 64 TPUs. This is an ideal dimension as all 64 TPUs can be connected electrically to each other and still fit in a physical rack.

谷歌ICITPUv7扩展网络的构建模块是一个由64个TPU组成的 $4 \times 4 \times 4$ 三维环面。每个 $4 \times 4 \times 4$ 的立方体，共64个TPU，对应到一个64个TPU的物理机架。这是理想的尺寸，因为所有64个TPU都可以电气连接，同时仍能装入实体机架。

![](images/fb228023603eded26f0b08c71bd8c6bda96ce30fbb2df79d9156074cb58f4794.jpg)

The TPUs are connected to each other in a 3D torus configuration, with each TPU connecting to 6 neighbors total - 2 logically adjacent neighboring TPUs for each of the X, Y and Z axes.

Each TPU is always connected to 2 other TPUs via PCB traces within the compute tray but depending on where the TPU is located within the $4 \times 4 \times 4$ cube, it will connect to 4 other neighbors either via Direct Attach Copper (DAC) cables or via an Optical Transceiver.

Connections within the interior of the 4x4x4 cube happen over copper, while connections outside of the 4x4x4 cube (including wrap-around connections back to the other side of the cube as well as connections to neighboring 4x4x4 cubes) will use optical transceivers and OCSs. In the below diagram, we see that as this is a 3D Torus network: TPU 2,3,4 (on the Z+ face) has a wraparound connection back to the opposite Z-axis face to TPU 2,3,1 (on the Z- face) using an 800G optical transceiver and routing through an OCS.

![](images/aa2837af11d0bbea37bb6306bef14e663ce235b545aae30642290c619ca759b5.jpg)  
Source: Google, SemiAnalysis   
来源：谷歌，SemiAnalysis

As mentioned above, in addition to the 2 neighboring TPUs that are always connected via PCB traces, TPUs will connect to 4 other neighbors using DACs, transceivers or a mix of both depending on where in the $4 \times 4 \times 4$ cube they are.

如上所述，除了两个总是通过PCB线路连接的相邻TPU外，TPU还会根据4x4x4立方体的位置，通过DAC、收发器或两者混合连接另外4个邻居。

TPUs in the interior of the 4x4x4 cube will connect to the 4 other neighbors exclusively using DACs, TPUs on the face of the cube will connect via 3 DACs and 1 optical transceiver, TPUs on the edge of the cube will connect via 2 optical transceivers and 2 DACs, while TPUs on the corners will connect via 1 DAC and 3 optical transceivers. You can remember how many transceivers a given TPU will use by looking at how many of the TPU's sides are facing the "outside" of the cube.

4x4x4立方体内部的TPU通过DAC与另外4个邻居连接，立方体表面的TPU通过3个DAC和1个光收发器连接，立方体边缘的TPU通过2个光收发器和2个DAC连接，角落的TPU通过1个DAC和3个光收发器连接。你可以通过观察TPU面向立方体“外侧”的侧面数量来记住每个TPU会用多少收发器。

![](images/9c6b6cc115c3041ecd35cb0a8232d47576f253461afd17109564426f73de76d3.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

The diagram above, as well as the table below, summarizes the number of respective location types for TPUs and can be used to derive the attach ratio of 1.5 Optical Transceivers per TPU v7. These transceivers connect to Optical Circuit Switches (OCSs) which enable connections between 4x4x4 cubes – more on that in the next section.

上图及下表总结了TPU的相应位置类型数量，可用于推导每个TPU v7 1.5个光收发器的连接比率。这些收发器连接到光电路交换机（OCS），使4x4x4立方体之间能够实现连接——下节会详细介绍。

<table><tr><td colspan="3">Google TV-USB Torus Connections Attach Rates</td></tr><tr><td></td><td>Per TPU</td><td>Rack Total</td></tr><tr><td>8 Interior TPUs</td><td></td><td></td></tr><tr><td>Copper Cables</td><td>4</td><td>32</td></tr><tr><td>PCB Traces</td><td>2</td><td>16</td></tr><tr><td>Optical Transceivers</td><td>0</td><td>0</td></tr><tr><td>8 Corner TPUs</td><td></td><td></td></tr><tr><td>Copper Cables</td><td>1</td><td>8</td></tr><tr><td>PCB Traces</td><td>2</td><td>16</td></tr><tr><td>Optical Transceivers</td><td>3</td><td>24</td></tr><tr><td>24 Edge TPUs</td><td></td><td></td></tr><tr><td>Copper Cables</td><td>2</td><td>48</td></tr><tr><td>PCB Traces</td><td>2</td><td>48</td></tr><tr><td>Optical Transceivers</td><td>2</td><td>48</td></tr><tr><td>24 Face TPUs</td><td></td><td></td></tr><tr><td>Copper Cables</td><td>3</td><td>72</td></tr><tr><td>PCB Traces</td><td>2</td><td>48</td></tr><tr><td>Optical Transceivers</td><td>1</td><td>24</td></tr><tr><td>Total for 64 TPU Rack</td><td></td><td></td></tr><tr><td>Copper Cable</td><td>1.25</td><td>80</td></tr><tr><td>PCB</td><td>1.00</td><td>64</td></tr><tr><td>Optical Transceivers</td><td>1.50</td><td>96</td></tr></table>

Source: SemiAnalysis, Google   
来源：SemiAnalysis，谷歌

# Optics for ICI  
ICI光学

Google adopts a software-defined networking approach to manage network routes through Optical Circuit Switches (OCSs). An NxN OCS is basically a massive train station with N tracks in and N tracks out. Any train coming in can be transferred to any train coming out, but this has to be reconfigured at the station. Trains cannot be "looped back" or sent back on another N track in, they must be routed only to one of the N tracks out.

谷歌采用软件定义网络方法来管理光电路交换机（OCS）的网络路由。NxN的OCS基本上是一个巨大的火车站，有N条轨道进出。任何进站列车都可以换乘任何出站列车，但必须在车站重新配置。列车不能被“环回”或从另一条N线返回，必须只引导到出线的N线之一。

The benefit of this approach is that the network can assemble smaller logical TPU slices – for different workloads from the theoretical maximum of 9,216 chips in the ICI network layer. By rerouting ICI paths around faults in the network through slicing a larger cluster, cluster availability improves.

这种方法的好处是网络可以组装更小的逻辑TPU片——针对不同工作负载，而非ICI网

络层理论上最大9,216块芯片。通过切片更大的集群，将ICI路径绕过网络中的故障，从而提升集群可用性。

Unlike Electronic Packet Switching (EPS) switches such as an Arista Tomahawk 5 where there is a fixed total bandwidth that is further split into several ports of smaller bandwidth sizes, OCSs allow any bandwidth of optical fiber to be connected to its ports. OCSs is also low latency compared to EPSs because optical signals entering an OCS simply bounce from the input port to the output port. For EPSs, optical signals must be converted to electrical signals when entering the switch – one key reason why an OCS is typically more power efficient than an EPS. An EPS also allows routing of packets from any port to any port, while an OCS only allows you to route an “in” port to any other “out” port only.

与电子分组交换（EPS）交换机（如Arista Tomahawk 5）不同，后者拥有固定的总带宽并进一步分割成多个较小带宽的端口，OCS允许任何带宽的光纤连接到其端口。OCS的延迟也比EPS低，因为进入OCS的光信号直接从输入端口反射到输出端口。对于EPS，进入开关时必须将光信号转换为电信号——这是OCS通常比EPS更节能的关键原因之一。EPS还允许将数据包从任意端口路由到任意端口，而OCS只能将“入”端口路由到其他“出”端口。

![](images/bbb17823e826ee075516830a4ec4ca1ac2c98ca09c5565798d2bf1372be206b6.jpg)  
Source: Google   
来源：Google

OCS ports only route individual fiber strands. This becomes a challenge for standard duplex transceivers because bandwidth is transmitted over multiple fiber strands, which reduces the effective radix and bandwidth of the OCS. To solve this problem, an FR optical transceiver is used to consolidate all wavelengths onto a single fiber strand to be connected to 1 OCS port. The Apollo Project innovatively achieved this in two steps. First, the 8 wavelengths – 1 wavelength for each 100G lane – are multiplexed through Coarse Wave Division Multiplexing (CWDM8) to transmit 800G over a single fiber pair, instead of 8 fiber pairs. Second, an optical circulator is integrated on the wave division multiplexing (WDM) transceiver to enable full duplex data flow, reducing requirements from 1 fiber pair to only 1 fiber strand.

> OCS端口只路由单个光纤线。这对标准双工收发器来说是个挑战，因为带宽是通过多股

光纤传输的，降低了OCS的有效基数和带宽。为解决此问题，使用FR光收发器将所有波长整合到单一光纤线上，并连接到1个OCS端口。阿波罗计划通过两个步骤创新地实现了这一目标。首先，这8个波长——每个100G通道对应1个波长——通过粗波分复用（CWDM8）复用，使800G信号通过单对光纤传输，而非8对光纤。其次，在波分复用（WDM）收发机上集成了一个光循环器，实现全双工数据流，将对光纤的需求从1对减少到仅1根光纤线。

![](images/cf88f0d2c8ff311edbe6b3affe7f17aaeb5ae72d1d30100dd30a77529a066b0c.jpg)  
Source: Google   
来源：Google

The circulator forms a bi-directional link by combining the Tx and Rx fiber strands at the transceiver onto a single fiber strand that is sent to the OCS switch.

循环器通过将收发器处的发射和接收光纤线合并到单根光纤线上，再发送到OCS开关，形成双向链路。

![](images/1c97718eaf5f42ccdacada72b4f60a7103106cf43bf3f5fb5450b86e1d9e1d91.jpg)  
Source: Google   
来源：Google

# Connecting Many 64 TPU Cubes Together

# 连接许多64个TPU立方体

Google's ICI scale-up network is unique in that it allows the connection of multiple 64 TPU 4x4x4 Cubes together in a 3D torus configuration to create massive world sizes. The TPUv7 has a stated maximum world size of 9,216 TPUs but today, Google supports the configuration of TPUs into multiple different slice sizes of between 4

TPUs all the way up to 2,048 TPUs.

谷歌的ICI扩展网络独特之处在于，它允许将多个64个TPU 4x4x4立方体以3D环面结构连接，从而创造出巨大的世界尺寸。TPUv7 的最大全球规模为 9,216 TPU，但目前谷歌支持将 TPU 配置为多个不同切片大小，从 4 个 TPU 到最高可达 2,048 个 TPU。

# Supported configurations

TPU7x chips have a direct connection to the nearest neighboring chips in 3 dimensions, resulting in a 3D mesh of networking connections. Slices larger than 64 chips are made up of one or more 4x4x4 "cubes" of chips.

The following table shows common 3D slice shapes that are supported for TPU7x:

<table><tr><td>Topology</td><td>TPU chips</td><td>Hosts</td><td>VMs</td><td>Cubes</td><td>Scope</td></tr><tr><td>2x2x1</td><td>4</td><td>1</td><td>1</td><td>1/16</td><td>Single-host</td></tr><tr><td>2x2x2</td><td>8</td><td>2</td><td>2</td><td>1/8</td><td>Multi-host</td></tr><tr><td>2x2x4</td><td>16</td><td>4</td><td>4</td><td>1/4</td><td>Multi-host</td></tr><tr><td>2x4x4</td><td>32</td><td>8</td><td>8</td><td>1/2</td><td>Multi-host</td></tr><tr><td>4x4x4</td><td>64</td><td>16</td><td>16</td><td>1</td><td>Multi-host</td></tr><tr><td>4x4x8</td><td>128</td><td>32</td><td>32</td><td>2</td><td>Multi-host</td></tr><tr><td>4x8x8</td><td>256</td><td>64</td><td>64</td><td>4</td><td>Multi-host</td></tr><tr><td>8x8x8</td><td>512</td><td>128</td><td>128</td><td>8</td><td>Multi-host</td></tr><tr><td>8x8x16</td><td>1024</td><td>256</td><td>256</td><td>16</td><td>Multi-host</td></tr><tr><td>8x16x16</td><td>2048</td><td>512</td><td>512</td><td>32</td><td>Multi-host</td></tr></table>

Source: Google   
来源：Google

While Google can innovatively achieve an impressive scale-up cluster of 9,216 TPUs, the benefit of running training workloads on incrementally larger block sizes of up to approximately 8,000 TPUs at any point in time decreases. This is because larger block sizes are more prone to failures and disruption, therefore decreasing slice availability, which is defined by the fraction of time in which the ICI cluster is able to form a contiguous 3D torus slice.

虽然谷歌能够创新地实现9,216个TPU的规模扩大集群，但在任何时刻运行训练工作负载在约8,000个最大块上的增量化块时，其效益会减少。这是因为块大小越大更容易发生故障和中断，从而降低切片可用性，而切片可用性由ICI聚类能够形成连续三维环面切片的时间比例来定义。

![](images/97bdc89bb8aa01387d793b2a89168676e472ae13da0f8692811b16d4b89591e1.jpg)  
Goodput vs CPU Host Availability with/without OCS

For slices that can fit entirely within a 4x4x4 Cube, we can simply carve these slices out of that cube using the copper interconnects within the rack as well as the optical transceivers on the face/edge/corner of the cube to wrap around and complete the 3D Torus if needed.

To see how wraparound and inter-cube connections are made, let's start by looking at how we would create a 64 TPU slice in a 4x4x4 topography. We can use the unit 4x4x4 cube of 64 TPUs corresponding to one physical 64 TPU rack to build up this topography. All 8 TPUs in the interior of the 4x4x4 cube can fully connect to all 6 neighbors using copper. If a TPU does not have an interior neighbor along a given axis, it will wrap around and connect to a TPU on the opposite side of the cube. For example, TPU 4,1,4 has no interior neighbor in the Z+ direction, so it will use one 800G optical transceiver to connect to an OCS assigned to the Z-axis, with the OCS configured to direct this connection to the Z- side of the cube, connecting to TPU 4,1,1. In the Y- direction, TPU 1,1,1 will use an optical transceiver to connect to a Y-axis OCS to link to the Y+ side of TPU 1,4,1 and so on.

对于能完全放进 $4 \times 4 \times 4$ 立方体的切片，我们可以直接用机架内的铜互连以及立方体面/边缘/角落的光学收发器，从立方体中切割出来，这样可以环绕并完成三维环面。为了解环绕和立方体间连接是如何实现的，我们先看看如何在 $4 \times 4 \times 4$ 的地形中创建一个64 TPU切片。我们可以使用 $4 \times 4 \times 4$ 的64个TPU单元，对应一个物理64个TPU机架来构建这种地形。 $4 \times 4 \times 4$ 立方体内部的8个TPU都能用铜线完全连接到所有6个邻居。如果TPU在某一轴线上没有内部邻居，它会绕行并连接到立方体对侧的TPU。例如，TPU 4,1,4在 $\mathrm{Z}+$ 方向没有内部邻居，因此它会使用一个800G光收发器连接到分配到Z轴的OCS，OCS则设置为将该连接导向立方体Z侧，连接到TPU 4,1,1。在Y方向，TPU 1,1,1将使用光收发器连接到Y轴OCS，以连接TPU 1,4,1的Y+侧，依此类推。

![](images/563172fdc594c6fed2f7c6f74f2f0dab43972fd67df2cb33e13ef3667edd6a3c.jpg)

![](images/402dff1a1783c23422309579ad8511dc290c9c72afbfde83ca0c21f48c0795b3.jpg)  
Source: SemiAnalysis, Google   
来源：SemiAnalysis，谷歌

Each face of the 4x4x4 cube will connect via 16 different OCSs – one OCS for each TPU on each face.

4x4x4立方体的每个面通过16个不同的OCS连接——每个面的TPU对应一个OCS。

For example, in the diagram below, on the X+ face, TPU 4,3,2 connects to the input side of OCS X,3,2. OCS X,3,2's input side will also connect to the same TPU Index (4,3,2) on the X+ face of all 144 4x4x4 Cubes in the 9,216 TPU cluster. OCS X,3,2's output side will then connect to the same TPU Index for every single cube in the cluster except this time on the X- face - so it will connect to TPU 1,3,2 on all 144 cubes of the cluster. The diagram below illustrates how all 16 TPUs on the X+ face of Cube A connect via 16 OCSs to 16 TPUs on the X- of Cube B.

例如，在下图中，在 $\mathrm{X}+$ 面上，TPU 4,3,2连接到 OCS X，3,2的输入端。OCSS，3,2的输入端也会连接到9,216个TPU集群中所有144个 $4 \times 4 \times 4$ 立方体 $\mathrm{X}+$ 面上的同一TPU索引（4,3,2）。OCSS，3,2的输出端会连接到集群中每个立方体的同一个TPU索引，除了这次在X-面——因此它会连接到集群中所有144个立方体上的TPU1、3、2。下图展示了立方体 $\mathrm{AX}+$ 面上的16个TPU如何通过16个OCS连接到立方体B的X-面上的16个TPU。

These connections allow any “+” face of any cube to connect to the “-” face of any other cube, enabling complete fungibility of cubes when forming slices.

这些连接允许任何立方体的“+”面连接到任何其他立方体的“-”面，从而实现立方体在形成切片时的完全可替代性。

There are two constraints to briefly point out. First, TPUs of one Index on a given face can never connect directly to a different index - so TPU 4,3,2 could never be configured to connect to TPU 1,2,3. Second, as the OCS essentially acts as a patch panel - TPUs connected on the input side cannot "loop back" to connect to any other TPU that is also connected on the input side of the OCS - as an example, TPU 4,3,2 can never connect to TPU 4,3,3. So - any TPU on the "+" face can never connect to the "+" face of any other cube, and any TPU on the "-" face can never connect to the "-" face of any other cube.

这里有两个限制需要简要指出。首先，某一面上某一索引的TPU永远无法直接连接到不同的索引——因此TPU 4,3,2 永远无法配置连接到 TPU 1,2,3。其次，由于 OCS 本质上是一个配线板——连接在输入端的TPU不能“回环”连接到同样连接在输入端的其他TPU——例如，TPU 4,3,2 永远无法连接到 TPU 4,3,3。因此——任何位于“+”面的TPU都无法连接到任何其他立方体的“+”面，任何位于“-”面的TPU也无法连接到任何其他立方体的“-”面。

![](images/78c6aa815523751b669acd6968bacf458308d78b82af5ae46e4afed9c80fe998.jpg)  
Source: SemiAnalysis, Google

Let's go larger and see how a 4x4x8 Topography could be set up. In this configuration, we extend the slice by connecting two 64 TPU 4x4x4 cubes along the Z-axis. In this case, the OCS will reconfigure the optical port that TPU 4,1,4 is connected to so that it now connects to TPU 4,1,5 instead of wrapping around back to TPU 4,1,1 as was the case for a standalone 4x4x4 topography. Extending this, we will have 16 optical connections extending from the Z- and Z+ faces of each of the two 4x4x4 TPU cubes, for a total of 64 Fiber strands connected into 16 Z-Axis OCSs.

我们来更大一些，看看如何搭建一个 $4 \times 4 \times 8$ 的地形图。在此配置中，我们通过沿Z轴连接两个64个TPU $4 \times 4 \times 4$ 立方体来扩展切片。在这种情况下，OCS会重新配置TPU 4,1,4 连接的光端口，使其连接到TPU 4,1,5，而不是像独立 $4 \times 4 \times 4$ 拓扑那样绕回TPU 4,1,1。进一步，我们将从两个 $4 \times 4 \times 4$ TPU立方体的Z-和Z+面延伸出16个光纤连接，总计64根 光纤线连接到16个Z轴OCS。

It is important to remind readers that Cube A and Cube B depicted below are not necessarily physically located next to each other. Instead, they are connected via OCSs and they could each be in completely different locations in the datacenter.

需要提醒读者，下面所示的立方体A和立方体B不一定物理上相邻。相反，它们通过OCS连接，且可能分别位于数据中心的不同位置。

![](images/c58c7e1f02e99d00653106f3800c834653ee67bbbe54b484479b00b0d358e36a.jpg)

![](images/cb2e095649940ee3afb2dfafc536514530af4310f2899df3e25210ff398060db.jpg)  
Source: SemiAnalysis, Google   
来源：SemiAnalysis，谷歌

We will now move to a much larger topology – the 16x16x16 topology, which brings us up to 4,096 TPUs. In this topology, we use a total of 48 OCSs to connect 64 Cubes of 64 TPUs each. In the diagram below, each multi-colored cube represents one 64 TPU 4x4x4 cube. Taking the bottom right 4x4x4 cube as an example – this cube is connected to adjacent cubes along the Y-axis via OCSs.

接下来我们将进入更大的拓扑——16x16x16拓扑，总共达到4096个TPU。在这种拓扑结构中，我们共使用48个OCS来连接64个64个TPU的立方体。在下图中，每个多色立方体代表一个64 TPU 4x4立方体。以右下角4x4x4的立方体为例——这个立方体通过OCS与Y轴相邻的立方体相连。

The maximum world size of 9,216 TPUs is built up using 144 4x4x4 cubes requiring 96 optical connections each amounting to a total requirement of 13,824 ports. Dividing this total port requirement by 288 (144 input and 144 output ports on each OCS) means we need 48 144x144 OCSs to support this maximum world size.

最大世界大小为9,216个TPU，使用144个4x4x4立方体构建，每个立方体需要96个光连接，总共需要13,824个端口。将总端口需求除以288（每个OCS有144个输入端口和144个输出端口），意味着我们需要48个144x144的OCS来支持这个最大世界大小。

![](images/b8152a8d5fb39ed40d92ed9e84f1537d9219cf84de1eef524d665ea960b29579.jpg)  
Source: SemiAnalysis, Google   
来源：SemiAnalysis，谷歌

# Why use Google's ICI 3D Torus Architecture?

# 为什么使用谷歌的ICl 3D环形架构？

But what is so great about Google's unique ICI scale-up network - other than all the fancy cube diagrams one can spend countless hours drawing?

但谷歌独特的ICI扩展网络有什么了不起的——除了那些花上无数小时绘制的华丽立方图之外？

World Size: The most obvious benefit is the very large 9,216 TPU maximum world size that the TPUv7 Ironwood supports. Even though the maximum slice size of 9,216 may rarely be used due to the drawback of diminished goodput, slices of thousands of TPUs can and are commonly used. This is far larger than the 64 or 72 GPU world size that is common in the merchant accelerator market and for other custom silicon providers.

世界大小：最明显的优势是TPUv7铁木支持的最大9,216 TPU世界大小。尽管最大切片大小9,216因产值减而很少被使用，但数千个TPU切片仍被广泛使用。这远大于商用加速器市场及其他定制芯片供应商常见的64或72 GPU全球规模。

Reconfigurable and Fungibility: The use of OCSs mean that the network topology inherently supports the reconfiguration of network connections to support a high number of different topologies – in theory thousands of topologies. Google's documentation site lists out 10 different combinations (image earlier in this section), but these are only the most common 3D slice shapes – there are many more available.

可重构性和可替代性：使用OCS意味着网络拓扑本质上支持网络连接的重新配置，以支持大量不同的拓扑——理论上可达数千种拓扑。谷歌的文档网站列出了10种不同的组合（本节前面的图片），但这些只是最常见的3D切片形状——还有更多可选的。

Even slices of the same size can be reconfigured differently. In the simple example of a Twisted 2D Torus diagrammed below, we see how looping across to an index of a different X coordinate instead of an index of the same X coordinate can reduce the worst-case number of hops and the worst-case bisection bandwidth. This can help improve all to all collective throughput. A TPUv7 cluster will twist at the 4x4x4 cube level.

即使是相同大小的切片，也可以以不同方式重新配置。在下面图示的简单扭曲二维环面示例中，我们看到将交叉环绕到不同X坐标的索引而非同一X坐标的索引，可以减少最坏情况下的跳数和最坏情况下的二分割带宽。这有助于提升全到全的集体吞吐量。TPUv7的集群在4x4x4立方体层面会扭转。

![](images/596a6e30ddfc6fc2a5216cff26d89c1f67597ffbee976609d8976f5143f0b0aa.jpg)

![](images/6de8c11eb72b45a81f49d2bd8d18b3624bf550bababac4b6904c5d9367613e44.jpg)  
Source: SemiAnalysis, Google

Reconfigurability also opens the door to a broad diversity of parallelisms. In a 64 or 72 GPU world size, different parallelism combinations are generally limited to the factors of 64. When it comes to the ICI scale-up network, the possibilities for implementing topologies to precisely match the combination of data parallelism, tensor parallelism and pipeline parallelism desired are plentiful.

The fact that OCSs allow one to connect any “+” face of any cube to the “-” face of any other cube means that there is complete fungibility of cubes. Slices can be formed out of any set of cubes. So if there are any faults or change in user demands or usage, this will not obstruct the formation of new topology slices.

# TPUv4: Circuit-switched Reconfigurability

- User C: I want 2048 TPUs in $8 \times 16 \times 16$

![](images/1af409627def424ead5d49e454675fa17592f6786abb8618602ed0ac06835bb7.jpg)  
Source: Google   
来源：Google

Lower Cost: Google's ICI network has a lower cost than most switched scale-up networks. Though the FR optics used can be slightly expensive due to the use of circulators, the mesh network reduces the overall number of switches and ports that are needed and eliminates cost arising from connections between switches.

成本更低：谷歌的ICI网络成本低于大多数可切换式扩展网络。虽然由于使用循环器，所用的FR光学设备可能略有成本，但网状网络减少了所需的交换机和端口数量，并消除了交换机间连接带来的成本。

![](images/e563ca1a1cea9f443a4d13649ab77af449d5e968e538b90dcf361fc5a672cfaf.jpg)

![](images/d7a8389e031fef0dd1f77c206fb80520d65942fe87975065db6700aa79647544.jpg)

Source: SemiAnalysis

来源：SemiAnalysis

Low Latency and Better Locality: The use of direct links between TPUs means that it is possible to achieve much lower latency for TPUs that are physically located close to one another or are reconfigured to connect directly to each other. TPUs that are close to each other also have better data locality.

低延迟和更好的本地性：TPU之间的直接链路意味着对于物理上彼此靠近或重新配置为直接连接的TPU来说，可以实现更低的延迟。彼此较近的TPU也具有更好的数据局域性。

# Datacenter Network (DCN) – Scaling Beyond 9,216 TPUs

# 数据中心网络 (DCN) ——扩展超过9,216个TPU

The Datacenter Network (DCN) is a network separate to ICI that serves the role of both a typical backend and front-end network. It connects across an even larger domain - 147k TPUs in the case of TPUv7 clusters.

数据中心网络（DCN）是一个独立于ICI的网络，既承担典型的后端和前端网络角色。它连接的域更大——TPUv7集群中有147k TPU。

As discussed in our earlier post on Mission Apollo, where Google proposed replacing the Electronic Packet Switch (EPS)-containing spine layer of the traditional “Clos” architecture with Paloma Optical Circuit Switches (OCS), Google’s DCN consists of an optically switched Datacenter Network Interconnect (DCNI) layer that combines several aggregation blocks, each of which connects several 9,216 TPU ICI clusters.

正如我们之前关于阿波罗任务的文章中讨论的，谷歌提议用Paloma光电路交换机（OCS）取代传统“Clos”架构中包含电子分组交换机（EPS）的脊层，谷歌的DCN由一个光学交换数据中心网络互连（DCNI）层组成，该层结合了多个聚合模块，每个模块连接多个9,216个TPU ICI集群。

In 2022, Google's Apollo project proposed a DCN architecture that described using 136x136 OCS switches for TPUv4 pods with a pod size of 4,096 TPUs. OCS switches at the DCNI layer were organized into 4 Apollo zones, each containing a maximum of 8 racks of 8 OCS switches for a total of 256 OCS switches. When it comes to Ironwood, to support up to 147 TPUv7s on the same network, we hypothesize that the number of ports on the OCS will nearly double as opposed to increasing the maximum number of OCS switches.

The diagram below illustrates what an Ironwood DCN network using 32 racks holding 256 300x300 OCS switches could look like. Assuming that there is no oversubscription between the spine layers of each aggregation block, a maximum of 16 ICI pods can be connected in the DCN with 4 aggregation blocks connecting 4 ICI pods each – a total of 147,456 TPUs.

2022年，谷歌的阿波罗项目提出了一种DCN架构，描述了使用136x136 OCS交换机来运行TPUv4单元，每个单元尺寸为4,096个TPU。DCNI层的OCS交换机被组织成4个Apollo区，每个区最多包含8个机架，每组8个OCS交换机，总计256个OCS交换机。关于Ironwood，为了支持同一网络上最多147个TPUv7，我们假设OCS端口数量将几乎翻倍，而不会增加最大OCS交换机数量。下图展示了使用32个机架、容纳256个300x300 OCS交换机的Ironwood DCN网络可能的样貌。假设每个聚合块的脊背层之间没有超额订阅，DCN中最多可连接16个ICI单元，每个4个聚合模块连接4个ICI单元——总计147,456个TPU。

The DCNI layer connects the 4 aggregation blocks - depicted as the top layer in the diagram below. As with ICI, FR Optics are used to connect to the OCSs in order to maximize bandwidth per port on each OCS.

DCNI层连接了4个聚合块——在下图中显示为顶层。与ICI类似，FR光学用于连接OCS，以最大化每个OCS端口的带宽。

![](images/622550fa4f9a2acc017e4e64fedfa982e5457e57c4d98d8e11e904e9b9af629c.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

While existing Ironwood clusters may only have 1 or 2 aggregation blocks, Google DCN's unique architecture allows for new aggregation blocks of TPUs to be added to the network without significant rewiring.

虽然现有的Ironwood集群可能只有1到2个聚合块，但Google DCN独特的架构允许在不

需重大布线的情况下向网络添加新的聚合块TPU。

By using OCSs for the DCNI layer, the size of the DCN fabric can be incrementally expanded and the network can be re-striped to support new aggregation blocks.

Furthermore, the bandwidth of aggregation blocks can be upgraded without having to change the make-up of the DCN layer. This allows the link speeds of existing aggregation blocks to be refreshed without changing the fundamental architecture of the network itself. The process of fabric expansion cannot go on indefinitely – at significant scale, it becomes unmanageable to rewire the network.

通过使用 OCS 作为 DCNI 层，可以逐步扩展 DCN 结构的大小，并重新划线以支持新的聚合块。此外，聚合块的带宽可以升级，而无需改变 DCN 层的构成。这使得现有聚合块的链路速度可以被刷新，而不改变网络的基本架构。织物扩展的过程无法无限期持续——在大规模情况下，重新布线网络变得难以管理。

![](images/eebb949b4e5fe1f1c2b1ef714dac2887a5bd93e36a11fd9c6d7c493922dbb9f3.jpg)  
Source: SemiAnalysis, Google   
来源：SemiAnalysis，谷歌

# TPU Software Strategy – Another Monumental Shift

# TPU软件战略——又一次重大转变

Traditionally, TPU software and hardware teams have been internal-facing. This comes with advantages such as the absence of pressure by marketing teams to inflate stated theoretical FLOPs.

传统上，TPU的软硬件团队主要面向内部。这带来了诸如营销团队无需膨胀理论浮付的压力等优势。

Another advantage of being only internal facing is that the TPU teams heavily prioritized internal feature requests & optimizing internal workloads. The disadvantage is that they did not care much about external customers or workloads. The number of external developers in the TPU ecosystem is way lower than in the CUDA ecosystem. This is one of the main weaknesses of the TPU as it is with all non-Nvidia accelerators.

仅面向内部的另一个优势是TPU团队会优先考虑内部功能请求并优化内部工作负载。缺点是他们不太关心外部客户或工作负载。TPU生态系统中的外部开发者数量远低于CUDA生态系统。这是TPU的主要弱点之一，就像所有非Nvidia加速器一样。

Google has since revised their software strategy for externally-facing customers and

has already made major changes to their TPU team's KPIs and how they approach contributing to the AI/ML ecosystem. There are 2 major changes that we will discuss:

此后，谷歌已修订了面向外部客户的软件战略，并已对TPU团队的KPI及对AI/ML生态系统贡献方式进行了重大调整。我们将讨论两个主要变化：

1. Massive engineering effort on PyTorch TPU “native” support

PyTorch TPU“原生”支持的大规模工程工作

2. Massive engineering effort on vLLM/SGLang TPU support

vLLM/SGLang TPU 支持的大规模工程工作

The externalization strategy is clear to see by looking at the number of contributions from various TPU software repos by Google. We can see a noticeable increase in vLLM contributions starting from March. Then from May, the "tpu-inference" repo was created which is the official vLLM TPU unified back-end, and since then there has been a flurry of activity.

从谷歌来自不同TPU软件仓库的贡献数量中，外部化策略一目了然。从三月开始，vLLM缴款将明显增加。然后从五月开始，创建了“tpu-inference”仓库，这是官方的vLLM TPU统一后端，从那以后活动频繁。

![](images/a9fd51ae3d2e2daa81b7e634bf1c73548de65a49c6200aff5d3622cc21f63c5f.jpg)  
Source:GitHub, SemiAnalysis   
来源：GitHub，SemiAnalysis

Traditionally, Google only had first class support on the Jax/XLA:TPU stack (and TensorFlow/TF-Mesh RIP), but treated PyTorch on TPU as second class citizen. It relied on lazy tensor graph capture through PyTorch/XLA instead of having a first-class eager execution mode. Furthermore, it did not support PyTorch native distributed APIs (torchdistributed.*) or support PyTorch native parallelism APIs (DTensor, FSDP2, DDP, etc), but relied on weird out of tree XLA SPMD APIs (torch_xla.experimental.spmd_fsdp, torch_xladistributed.spmd, etc.). This has led to a subpar non-native experience for external users that are used to the native PyTorch CUDA backend on GPUs and trying to switch to TPUs.

传统上，谷歌只支持Jax/XLA：TPU栈（以及TensorFlow/TF-Mesh RIP）上的一级支

持，但对TPU上的PyTorch视为二级公民。它依赖于通过PyTorch/XLA进行懒惰的张量图捕获，而不是一流的积极执行模式。此外，它不支持PyTorch原生分布式API（torchdistributed.*），也不支持PyTorch原生并行处理API（如DTensor、FSDP2、DDP等），而是依赖一些奇怪的树外XLA SPMD API

(torch_xlaexperimental.spmd_fsdp、torch_xladistributed.spmd 等)。这导致外部用户在非原生环境中体验较差，尤其是那些习惯了GPU原生PyTorch CUDA后端并尝试切换到TPU的用户。

Example usage:   
```python
import torch
import torch_xla.core.xla_model as xm
import torch_xladistributed.spmd as xs
from torch_xla.experimental.spmdfully_sharded_data_parallel import
SpmdFullyShardedDataParallel as FSDPv2
# Define the mesh following common SPMD practice
num/devices = xr.global_routine_device_count()
mesh_shape = (num/devices, 1)
device_ids = np.array(range(num/devices))
# To be noted, the mesh must have an axis named 'fsdp', which the weights and activations will be sharded on.
mesh = xs.Mesh(device_ids, mesh_shape, ('fsdp', 'model'))
# Shard the input, and assume x is a 2D tensor.
x = xs mark_sharding(x, mesh, ('fsdp', None))
# As normal FSDP, but an extra mesh is needed.
model = FSDPv2(my_module, mesh)
optim = torch.optim.Adam(model.params(), lr=0.0001)
output = model(x, y)
loss = output-sum()
loss_backward()
optim.step() 
```

Source: XLA

来源：XLA

In October, Google's "Captain Awesome" Robert Hundt quietly announced in the XLA repo that they will be moving away from a non-native lazy tensor backend towards a "native" TPU PyTorch backend that will support eager execution by default & integration with torch.compile & DTensor & torchdistributed APIs, etc. They will be doing this through the use of PrivateUse1 TorchDispatch key. This will mainly do done for Meta who has renewed interest in buying TPUs & does not want to move to JAX. It will also make it for people that enjoy PyTorch and do not like JAX to use TPUs too.

去年十月，谷歌的“超棒队长”Robert Hundt在XLA仓库中悄然宣布，他们将从非原生的懒张量后端转向“原生”TPU PyTorch后端，支持默认的急切执行，并集成torch.compile、DTensor和torchdistributed API等。他们将通过使用PrivateUse1 TorchDispatch密钥来实现这一点。这主要是为了Meta，因为Meta重新燃起购买TPU的兴趣，不想转向JAX。这也会让喜欢PyTorch但不喜欢JAX的用户也能使用TPU。

Previously from 2020 to 2023, heavily used by a couple of teams at Meta FAIR used PyTorch XLA on TPUs but it was not widely adopted thus Meta leadership ended up cancelling the contracts in 2023. PyTorch XLA on TPUs is not a fun experience. The Meta FAIR GCP TPUs back then were even run using SLURM and not anything typical you would find on TPU stack like GKE/Xmanager/borg/etc.

此前从2020年到2023年，Meta FAIR的几个团队大量使用PyTorch XLA在TPU上，但

未被广泛采用，因此Meta领导层最终在2023年取消了合同。TPU上的PyTorch XLA体验并不愉快。当时的Meta FAIR GCP TPU甚至是用SLURM运行的，而不是像GKE、Xmanager、borg等TPU堆叠中常见的技术。

![](images/3772bad88ef063eeb430d29d0543073e057a8e764920df95049a3d3d634326e8.jpg)  
Source:GitHub   
来源：GitHub

This new PyTorch $\ll$ TPU will create a smoother transition for ML scientists that are used to PyTorch on GPUs to switch to PyTorch on TPUs and take advantage of the higher performance per TCO on TPUs.

这款新的PyTorch $\ll$ TPU将为习惯于GPU上的PyTorch机器学习科学家带来更平稳的过渡，他们可以切换到TPU上的PyTorch，并利用TPU每总一部分的更高性能。

Pallas is the kernel authoring language for writing custom kernels for TPU (similar to cuTile or Triton or CuTe-DSL). Meta & Google have also started work on supporting Pallas kernels as a codegen target for the Torch Dynamo/Inductor compile stack. This will allow for native TPU integration with PyTorch's native torch.compile API & allow for end users to register custom pallas ops into PyTorch.

Pallas 是用于为 TPU 编写自定义内核的内核编写语言（类似于 cuTile、Triton 或 CuTe-DSL）。Meta 和 Google 也开始开发支持 Pallas 内核作为 Torch Dynamo/Inductor 编译栈的代码生成目标。这将使 TPU 能够与 PyTorch 的原生torch.compile API 集成，并允许终端用户在 PyTorch 中注册自定义的 Pallas 作。

![](images/cc241a94c06ffd647ab832ffd06593249873de2e863eeb4044277f5417c97d44.jpg)  
Source:GitHub   
来源：GitHub

In addition to the core in tree PyTorch native APIs, there is also work behind the scenes on integrating TPU pallas kernel language as a codegen target for Helion. You can think of Helion as a higher-level language for writing decently performing kernels in a high level language. Users can think about Helion as a low level Aten operators rather than as high level Triton/Pallas due to its similarity matching much closer to the Native PyTorch Aten ops.

除了树形PyTorch原生API的核心外，幕后还有将TPU Pallas内核语言集成为Helion代码生成目标的工作。你可以把Helion看作是一种高级语言，用于在高级语言中编写性能不错的核。用户可以把赫利昂看作是低级的阿顿干员，而不是高级的特里同/帕拉斯，因为它们的相似度更接近原生的PyTorch Aten作。

PyTorch

Learn

Community

Pro

cts Docs

Blog & News

About

JOIN

#

Q

Blog

# Helion: A High-Level DSL for Performant and Portable ML Kernels

By PyTorch Team at Meta October 22, 2025

# Introduction to Helion

In modern machine learning, the demand for high-performance computation has led to a proliferation of custom kernels. While these kernels can deliver impressive performance, they are often written in low-level, hardware-specific languages. This creates a long-term maintenance burden: A kernel meticulously optimized for one

Source: PyTorch Foundation

来源：PyTorch基金会

# Warning: an opinionated take

![](images/f25890813ef4bc57de7691066298b922062308926127277dc4fdd20d39ed030c.jpg)  
来源：PyTorch 马克·萨鲁菲姆

Source: PyTorch Mark Saroufim

Another area where the CUDA ecosystem is supreme is for open ecosystem inference. Historically, vLLM & SGLang support CUDA as first class (as ROCm as $2^{\text{nd}}$ class citizen). Now Google wants in to the vLLM & SGLang open inference ecosystem and have announced beta TPU v5p/v6e support for vLLM & SGLang through a very "unique" integration.

CUDA生态系统在开放生态系统推断方面也占据主导地位。历史上，vLLM和SGLang支持CUDA作为一等公民（作为二级公民支持ROCm）。现在谷歌想进入vLLM和SGLang的开放推理生态系统，并宣布通过一个非常“独特”的集成，支持vLLM和SGLang的测试版TPU v5p/v6e。

# VLLM TPU

PREVIEW

# A New Unified Backend Supporting PyTorch and JAX on TPU

Source:vLLM

来源：vLLM

vLLM& SGLang currently does this by lowering the PyTorch modelling code into JAX and taking advantage of the existing mature JAX TPU compilation flow. In the future once PyTorch XLA RFC #9684 (aka native TPU PyTorch backend) gets implemented, vLLM & SGLang plan on evaluating whether to switch to using that instead of translating modelling from PyTorch to JAX through TorchAX.

vLLM 和 SGLang 目前通过将 PyTorch 建模代码降级到 JAX 中，并利用现有成熟的 JAX TPU 编译流程来实现这一点。未来，一旦 PyTorch XLA RFC #9684（即原生 TPU PyTorch 后端）实现，vLLM 和 SGLang 计划评估是否改用 vLLM 和 SGLang，而不是通过 TorchAX 将建模从 PyTorch 转换到 JAX。

Google & vLLM claim that this lowering to jax path does not require any changes to the PyTorch modelling code but given how few models vLLM TPU supports so far, we doubt this is true.

Google 和 vLLM 声称这种降到 jax 路径不需要修改 PyTorch 建模代码，但鉴于 vLLM TPU 目前支持的模型很少，我们对此表示怀疑。

Furthermore, Google has open-sourced & integrated some of their TPU kernels into vLLM such as a TPU optimized paged attention kernels, compute-comms overlapped GEMM kernels & a couple other quantized matmul kernels. They do not yet have MLA-friendly TPU kernels. It would be interesting to see once Inductor Pallas TPU codegen integration is more mature, whether it is possible to integrate kernel fusion & pattern matching into the existing vLLM PassManager. SGLang is also looking into implementing an torch.compile PassManager to make managing kernel fusions for many models more maintainable.

此外，谷歌开源并集成了一些TPU内核到vLLM，如优化的TPU分页注意力内核、计算通信重叠的GEMM内核以及其他几种量化的matmul内核。他们目前还没有支持MLA的TPU内核。当Inductor Pallas的TPU代码生成集成更成熟时，是否能将内核融合和模式匹配集成到现有的vLLM PassManager中，将非常有趣。SGLang还在考虑实现torch.compile PassManager，以使管理许多模型的内核融合更易维护。

For Ragged Paged Attention v3, TPU handles it quite differently from vLLM GPU.

vLLM manages KV cache with a technique similar to virtual memory and paging. However, this technique requires fetching dynamic addresses and performing scatter operations, something TPUs don't support well. As a result, TPU kernels leverage fine-grained operation pipelining. Specifically, TPU's page attention kernel prefetches query and KV blocks for the next sequence, so the memory loading is overlapped with computation.

对于Ragged Paged Attention v3，TPU的处理方式和vLLM GPU完全不同。vLLM通过类似虚拟内存和分页的技术管理KV缓存。然而，这种技术需要获取动态地址并执行散点作，而TPU对此支持不佳。因此，TPU内核采用了细粒度作流水线技术。具体来说，TPU的页面注意力内核预取查询和KV块，使得内存加载与计算重叠。

In the existing vLLM MoE kernel, we sort tokens by expert ID, dispatch tokens to the devices with the corresponding experts, perform group matrix multiplication, and combine tokens from experts back to original devices. However, the kernel performs poorly for two reasons: TPUs are slow at performing sorting operations, and the kernel is unable to overlap communication with computation.

在现有的vLLM MoE内核中，我们按专家ID排序令牌，向对应专家的设备发送令牌，进行群矩阵乘法，并将专家的令牌合并回原始设备。然而，内核表现不佳有两个原因：TPU在执行排序作时较慢，且内核无法实现与计算的通信重叠。

To work around this issue, Google developers designed all-fused MoE. All-fused MoE dispatches tokens for one expert per device at a time while overlapping MoE dispatch & MoE combine communications & avoiding sorting tokens by expert ID. With all-fused MoE, the Google engineer reported 3 - 4x speedup over existing kernels.

为了解决这个问题，谷歌开发者设计了全熔融的MoE。全融合的MoE会为每个设备一次派遣一个专家的令牌，同时重叠MoE调度和MoE合并通信，避免按专家ID排序令牌。在全融合MoE的应用中，谷歌工程师报告称其速度比现有内核提升了3到4倍。

timesteps 0

timestep 1

![](images/d6b804fcd9c03c80c9137d7263fea8813fa45f3ff2302206bedb6b5e3e3e5bc1.jpg)

# timestep 2

# semianalysis

# timesteps 3

# timesteps 4

Source: SemiAnalysis

来源：SemiAnalysis

![](images/102c98ccf29f37f1de5f52f5ee8bd154d45586b23bea23d38952f99eec45b679.jpg)

Furthermore, another hardware unit in TPUs is the SparseCore (SC) used to accelerate embedding lookups and updates. SC comes with a scalar subcore SparseCore Sequencer (SCS) and multiple vector subcores SparseCore Tiles (SCT). SCT supports local and remote direct memory access at a more fine-grained 4-byte or 32-byte granularity, compared to TPU TensorCore's 512-byte loads. This enables SC to perform gather/scatter operations and ICI communications while overlapping with TensorCore operations.

此外，TPU中的另一个硬件单元是SparseCore（SC），用于加速嵌入查找和更新。SC配备了标量子核SparseCore Sequencer（SCS）和多向量子核心SparseCore Tiles（SCT）。SCT支持本地和远程直接内存访问，粒度更细，分别为4字节或32字节，相较于TPU TensorCore的512字节加载。这使得SC能够在与TensorCore作重叠的情况下执行采集/散射作和ICI通信。

At JAX DevLabs, we learned that programmability of SparseCore is a work in progress. We can expect Mosaic, the TPU custom kernel compiler, to compile in an MPMD fashion, where SCS and SCT executes different kernels, and different SparseCores can

run different programs. We suspect once the programmability catches up, TPU MoE kernels would be able to perform dispatch and combine operations in a similar way as GPUs, instead of dispatching by expert IDs.

在JAX DevLabs，我们了解到SparseCore的可编程性仍在进行中。我们可以预期Mosaic，TPU的自定义内核编译器，将以MPMD方式编译，其中SCS和SCT执行不同的内核，不同的SparseCore可以运行不同的程序。我们猜测，一旦可编程性赶上，TPUMoE内核将能够像GPU一样执行调度和合并作，而不是按专家ID调度。

Arrows: Red - Control. Purple - Dataflow. Black - Data   
![](images/373f0ffc103e0f8d35b926a8765ef77cbc8e7749eff80f03ff9cc1d3a9c0ac25.jpg)  
Source: Google   
来源：Google

In terms of disaggregated prefetch decode, which we described in depth in our AMD 2.0 post, Google has experimental support on vLLM for single host disagg PD, not they do not support multi-host wideEP disagg prefetch or MTP yet. These inference optimizations are critical to lower the TCO per million tokens and increase the perf per dollar and perf per watt. Furthermore, they have not yet integrated TPU vLLM inference support into popular RL frameworks like VERL, etc. Google is slowly moving in the correct direction in terms of how they approach the open AI/ML ecosystem especially for their "native" TPU backend.

关于我们在AMD 2.0帖子中详细描述的拆分预填充解码，谷歌在vLLM上对单主机分包预填充有实验性支持，但他们还不支持多主机的wideEP分拆分接替预填充或MTP。这些推理优化对于降低每百万代币的总使用成本（TCO）和提升每美元和每瓦的每瓦数至关重要。此外，他们尚未将TPU vLLM推理支持集成到流行的RL框架如VERL等中。谷歌在开放AI/机器学习生态系统的处理方式上，尤其是针对他们的“原生”TPU后端，正慢慢朝着正确的方向前进。

# vLLM TPU Benchmarks are not relevant yet vLLM TPU 基准尚未具备相关性

This week, there was an new inference benchmark on TPUv6e that dropped claiming that TPUv6e has 5x worst performance per dollar than NVIDIA GPUs. We disagree mainly due to 2 reasons. First of all, this is benchmark is on vLLM on TPUs which was only released an couple month ago thus does not yet have optimized performance. Google internal Gemini workloads & Anthropic workloads work on an internal custom inference stack that has better perf per TCO than NVIDIA GPUs.

本周，发布了一项关于TPUv6e的新推理基准测试，声称TPUv6e的每美元性能比

NVIDIA GPU差5倍。我们主要有两个分歧。首先，这是基于TPU的vLLM基准测试，而TPU才发布几个月，性能尚未优化。谷歌一下内部Gemini工作负载和Anthropic工作负载，是基于内部定制推理栈，按总成本（TCO）的效能比NVIDIA GPU更好。

Secondly, Aritifical Analysis's cost per million tokens is using the list price of $\$ 2.7/\mathrm{hr}/$ chip for TPUv6e. No major customers of TPUs is paying anywhere close to that much for TPUv6e given the BOM is a tiny fraction of the H100. As everyone knows, most clouds have an high ball list price such that their account sales executives can do “car salesman” tactics and give massive discounts so that the customer thinks they are getting a good deal. The SemiAnalysis AI TCO Model tracks the acutal market rental price of TPUs across all the various contract lengths (1 month, 1 year, 3 years, etc).

其次，Artificial Analysis的每百万代币成本是TPUv6e的标价为每颗芯片2.7美元/小时。鉴于BOM仅为H100的一小部分，没有任何TPU主要用户愿意为TPUv6e支付这么高的费用。众所周知，大多数云端都有高昂的标价，客户销售人员可以采取“汽车销售员”的策略，给出大幅折扣，让客户觉得他们得到了好交易。SemiAnalysis AI TCO模型追踪了各种合同长度（1个月、1年、3年等）TPU的实际市场租金。

Cost per Million Input and Output Tokens at 30 tokens/s Per Query Output Speed   
Llama 3.3 70B | Cost per One Million Input and One Million Output Tokens (USD) at 30 tokens/s Output Speed   
![](images/61d366a3a5b08bfbc5ed9759c0a5cb92757cfdef86295aa4f9168e5f34a82dab.jpg)  
Source: artificialanalysis   
来源：artificialanalysis

# Critical Missing Piece of TPU Software Strategy TPU软件状态的关键缺失环节

One part where Google is still approaching their software strategy incorrectly is with their XLA graph compiler & networking libraries & TPU runtime is still not open sourced nor well documented. This has led to frustrated users across the spectrum from advanced users to the average user of not being able to debug what is going wrong with their code. Furthermore their MegaScale codebase for multi-pod training is not open source either.

谷歌在软件策略上仍然错误的一个方面是，在他们的XLA图编译器和网络库上，TPU运行时仍未开源，文档也不完善。这导致从高级用户到普通用户都感到沮丧，无法调试代码出了什么问题。此外，他们的MegaScale多重训练代码库也不是开源的。

We strongly believe that in order to accelerate the adoption, Google should open source it and the increased user adoption will outweigh all the software IP they will make public & free. Just like how PyTorch or Linux being open sourced rapidly

increased adoption, open sourcing XLA:TPU & TPU runtime & networking labs will rapidly accelerated this too.

我们坚信，为了加快采用速度，谷歌应该开源，用户的普及率将超过他们公开且免费发布的所有软件知识产权。就像PyTorch或Linux开源迅速提升了采用率一样，开源的XLA：TPU、TPU运行时和网络库也将迅速加速这一进程。

# What does this mean for Nvidia? 这对Nvidia意味着什么？

Now that Google has gotten their act together on TPU and is selling them externally for people to put in their own datacenters, what are the implications on Nvidia's business? Does Nvidia finally have a legitimate competitor that will put its market share and margins at threat? Behind the paywall, we will share our thoughts on what this means for Nvidia as well as reveal more about the TPU roadmap.

现在谷歌已经整合了TPU，并开始将TPU出售给外部用户，让人们安装在自己的数据中心中，这对英伟达的业务有什么影响？英伟达是否终于有了真正的竞争对手，会威胁到其市场份额和利润率？在付费墙后，我们将分享对英伟达影响的看法，并透露更多关于TPU路线图的信息。

While Ironwood is a proper competitor to Blackwell, Nvidia once again hits back with Vera Rubin. Vera Rubin will deliver huge performance uptlfts across compute, memory and network with TPU v8 seeing much smaller improvements.

虽然Ironwood是Blackwell的真正竞争对手，Nvidia再次通过Vera Rubin回击。Vera Rubin将在计算、内存和网络方面带来巨大的性能提升，TPU v8的提升则小得多。

The $8^{\text{th}}$ generation TPUs will be available in 2027 and will be competing against Nvidia Vera Rubin. There will be 2 versions of TPU v8 but this will be different from the “P” (full) and “E” (lite) SKUs that featured in the then $4^{\text{th}}$ and $5^{\text{th}}$ generations. Rather, it is a dual track with one SKU co-designed with Broadcom (TPU 8AX codenamed “Sunfish”) and one SKU co-designed with MediaTek (TPU 8X codenamed “Zebrafish”).

第8代TPU将于2027年上市，将与Nvidia Vera Rubin竞争。TPU v8将有两个版本，但这与当时第四代和第五代中出现的“P”（全套）和“E”（轻量版）SKU不同。相反，它是一个双轨道，一个SKU由博通联合设计（TPU 8AX，代号“Sunfish”），另一个SKU由联发科联合设计（TPU 8X代号“Zebrafish”）。

TPU 8AX is very similar to Ironwood, even staying on the same N3E logic node with a similar layout with 2 compute die, 1 I/O chiplet, and 8 stacks of HBM3E. The memory is upgraded to 12-high stacks from 8-high and with the highest pin speeds of 9.6Gbps from SK Hynix giving it over a $\sim 30\%$ boost in memory bandwidth vs TPU v7.

TPU 8AX与Ironwood非常相似，甚至仍使用相同的N3E逻辑节点，布局相似，配备2个计算芯片、1个I/O芯片组和8个HBM3E堆栈。内存从8个高升级为12个高堆栈，最高引脚速度为SK海力士的9.6Gbps，相比TPU v7提升了超过 $30\%$ 的内存带宽。

TPU v8X only has a single compute die, one I/O die and 6 stacks of HBM3E 12-high. The compute die for TPU v8X will be on N3P, not N3E. The strategy behind Google choosing to partner with MediaTek is to reduce the margin that they pay to their

silicon design partners or specifically Broadcom. Broadcom charges Google for the whole System in Package which they stack a healthy margin on. This includes HBM.

TPU v8X 仅配备一个计算芯片、一个 I/O 芯片和 6 个 HBM3E 12 高堆栈。TPU v8X 的计算芯片会在 N3P 上，而不是 N3E。谷歌选择与联发科合作的策略是降低他们支付给芯片设计合作伙伴，特别是博通的利润。博通向谷歌收取整个系统封装费用，并且在这上面有相当高的利润率。这包括HBM。

This is despite Google being largely responsible for both the front-end and back-end design of the compute elements of the chip, with Broadcom contributing various PHYs (most importantly Broadcom's best in class SerDes) and controllers. Google wants to move to a model where their silicon partner only charges for the things they add value on and get closer to paying BOM cost for their silicon.

尽管谷歌在芯片计算元件的前后端设计中承担了主要责任，博通贡献了各种PHY（最重要的是博通同级最佳的SerDes）和控制器。谷歌希望转向一种模式，让他们的硅芯片合作伙伴只对他们增值的部分收费，从而更接近支付芯片的物料清单成本。

This is where MediaTek comes in who is much more flexible on the custom silicon model. With MediaTek, Google is on the way to moving to a "Customer Owned Tooling" model where the end customer owns and is responsible the entire design end to end. This is the point where custom silicon because truly vertically integrated and the end goal of every hyperscaler. This is ambitious, as it would require the hyperscalers to have full end to end silicon capability like one of major silicon design houses.

这时联发科就派上用场了，他们在定制硅片模型上更加灵活。借助联发科，谷歌正朝着“客户拥有的工具”模式迈进，最终客户拥有并负责整个设计的端到端。这正是定制硅片真正实现垂直整合的时刻，也是每个超大规模企业的最终目标。这很雄心勃勃，因为这需要超大规模企业具备像主要硅设计公司那样的端到端硅能力。

For TPU V8X, Google was still assisted by MediaTek on the compute side of things with MediaTek owning the tapeout at TSMC and providing their 3nm design libraries to the Google engineering team. Without Broadcom holding their hand, taping out this chip took much longer than expected but this finally happened this quarter.

对于TPU V8X，谷歌在计算方面仍由联发科协助，联发科在台积电拥有磁带输出，并将3纳米设计库提供给谷歌工程团队。没有博通的手把手，这个芯片的封印过程比预期花了更长时间，但这终于在本季度实现了。

MediaTek's big design contribution is in the I/O chiplet which features MediaTek's own 224G SerDes. The other thing MediaTek is responsible for is packaging design, which is something that is more in the realm of chip designers. What moves the needle in a big way is that with MediaTek, Google can directly procure HBM from primarily SK Hynix, rather than have it go run through the COGS of a silicon house and have margin stacked on it. This is important given that HBM tends to be the largest component of package level BOM.

联发科最大的设计贡献在于I/O芯片组，该芯片组搭载了联发科自有的224G SerDes处理器。联发科还负责封装设计，这更多属于芯片设计师的职责。推动这一局面的重大变化在于，借助联发科，谷歌可以直接从主要的SK海力士采购HBM，而不是让它经过硅片公司的销轴数计算并积累利润。这很重要，因为HBM通常是包级物料清单中最大的组成部分。

While the big change in TPU v8 is that Google is working with 2 design houses, engineering resources seemed to have been spent adapting to this new model and ramping up their collaboration with MediaTek. We were the first to reveal the dual track approach and have constantly been sending status updates on the TPUv8 projects as it has huge implications for Broadcom and Mediatek in the Accelerator Model.

虽然TPU V8的最大变化是谷歌与两家设计公司合作，但工程资源似乎被投入到适应新模式并加大与联发科的合作力度。我们率先揭示了双轨方案，并持续更新TPUv8项目的最新进展，因为这对博通和联发科在加速器模型中具有重大影响。

The result is that the gen-on-gen TPUv8 performance uptlifts are much milder relative to what Nvidia plans achieve with Rubin in terms of both compute and memory. For external customers the TCO per effective FLOP advantage remains, but it is much narrower than Ironwood compared to Blackwell.

结果是，TPUv8在计算和内存方面，相较于Nvidia计划通过Rubin实现的性能提升，要温和得多。对于外部客户来说，每有效FLOP的总成本优势依然存在，但相比Blackwell，这一优势比Ironwood要窄得多。

![](images/d75200fd7745fbf381872152f71e3bd3671c04f6483a89e32f02c8c8cfdfc823.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

![](images/612f6fdaec9b244aed839287629d1b9852ee60bf8f88f69f044aadd1fb3fd0ae.jpg)

On cost per memory bandwidth, there is still a very slight advantage for external customers but far from the advantages. Again, this is down to Rubin going to a whopping 20TB/S of bandwidth per chip with HBM4 using ~10Gbps pin speeds, while TPU 8 continues to use HBM3E delivering half the bandwidth at 9.8TB/s for v8AX.

在内存带宽成本方面，外部客户仍有非常小的优势，但远非优势。这同样归功于Rubin在HBM4时每颗芯片带宽达到了惊人的20TB/S，而TPU 8则继续使用HBM3E，v8AX以9.8TB/s的速度提供一半带宽。

![](images/0940c11ebc3da8d2c23fbae14c939d691e6b3b9aca7586aaf76660b7ea16e10b.jpg)  
Source: SemiAnalysis   
来源：SemiAnalysis

With Nvidia once again clawing back the performance gap relative to TPU v8, this is why Anthropic needed to rebuild their Nvidia partnership.

随着Nvidia再次缩小相对于TPU v8的性能差距，这也是Anthropic需要重建与Nvidia合作关系的原因。

While TPU (and Trainium) have found ways to thread the performance/TCO needle in Anthropic's favor, Nvidia always runs fast and delivers innovation at breakneck pace that is simply too hard to ignore. This is seen in the chart below, as Nvidia remains the dominant player when it comes to FLOPs shipped.

虽然TPU（和Trainium）找到了在性能和总成本方面有利于Anthropic的方法，而Nvidia始终运行迅速，创新速度惊人，难以忽视。这在下图中可见一斑，因为英伟达依然是浮点卖点出货量的主导者。

![](images/7f1c7176e220a373c7eeea0f99535e348ce5f967f91e71608c3175656d0da736.jpg)

来源：半分析加速器模型  
![](images/314e7f9dd300515a16f187f1f790035072d92b470b6c0dc6ba6219cee476bd26.jpg)  
Source: SemiAnalysis Accelerator Model

Nvidia initially had a much less aggressive target for Rubin, but they upped the power from 1800W to 2300W in order to improve FLOPS and the HBM speed from 13TB/s to 20TB/s. This was largely because of Nvidia's paranoia and competitive pressure from AMD and Google. Nvidia is sprinting as fast as possible at the speed of light.

英伟达最初对Rubin的目标要不那么激进，但他们将功率从1800W提升到2300W，以提升FLOPS和HBM速度，从13TB/s提升到20TB/s。这主要是因为英伟达的偏执以及来自AMD和谷歌的竞争压力。英伟达正以光速尽可能快地冲刺。

If Nvidia's aggressive last minute FLOPS and memory bandwidth increases work out, Google's TPU goes from competitive externally to uncompetitive with the TPUv8, because they were so tepid on design choices.

如果英伟达在最后时刻激进提升的FLOPS和内存带宽提升奏效，谷歌的TPU将从外部竞争力变成与TPUv8无竞争力，因为他们在设计选择上过于冷淡。

![](images/299d9e91b960dc08670dd61e472de05ae544d261ab0ebb81d169c32c34d7014f.jpg)

# OpenAI Chip Team Is Now Serious OpenAI芯片团队现在变得严肃

DYLAN PATEL JUNE 3,2024

迪兰·帕特尔 2024年6月3日

Read full story $\rightarrow$ 阅读完整报道

Google historically had significantly better TCO than GPUs with TPUs, that may not be forever. Google has had some TPUv8 delays on the silicon side plus they have a slow supply chain from chip fabrication to assembled rack to running workloads in a datacenter.

谷歌历来的总使用成本明显优于带TPU的显卡，但这可能不会永远持续。谷歌在硅片方面经历了一些TPUv8延期，而且从芯片制造到组装机架再到数据中心工作负载的供应链都很慢。

Furthermore, Google has a tepid TPUv8 design that simply doesn't go fast enough on TSMC's 2nm, or HBM4 given the timeframe of its launch. Nvidia is on 3nm and HBM4, and in the same time frame, AMD is gunning for 2nm and HBM4. Google despite paying through the nose for Broadcom SerDes is only moving onto 224G in 2027.

此外，谷歌的TPUv8设计平淡无奇，鉴于发布时间，在台积电的2nm或HBM4上速度都不够快。Nvidia正在推进3nm和HBM4，同时AMD也在瞄准2nm和HBM4。尽管谷歌为Broadcom SerDes支付了高昂费用，但他们直到2027年才开始转向224G。

Google is ceding huge TCO advantages away to Rubin. We may end up in a world where Rubin in the Kyber rack is competitive or better TCO than Google's TPUv8

even for many of Google's internal workloads

谷歌正在将巨大的TCO（总积成本）优势拱手让给Rubin。我们可能会进入一个世界，Kyber Rack 中的 Rubin 在许多内部工作负载中也能竞争或优于 Google 的 TPUv8 的总成本

The cards have been shown by Google, and now Nvidia has to execute to remain the lion at the top of the food chain. Nvidia tends to push at the speed of light but if they hit delays or miss perf on Rubin Oberon and Rubin Kyber, they could be dethroned.

谷歌已经展示了这些卡，现在英伟达必须执行任务，以保持食物链顶端的雄狮地位。Nvidia往往以光速推进，但如果他们在Rubin Oberon和Rubin Kyber上遇到延迟或失误，可能会被取代。

![](images/d24f5ccd2bec1e8e27413f7f3634847cac3443f1a6b3f1d77d286d30f30d8e68.jpg)

20 Likes 3 Restacks

20个赞 3重组

Previous

![](images/a9d148303a960af3534ebdb9227f56eab39d7f54f7495cfddfdbca1045ed2fe2.jpg)

A guest post by

嘉宾文章

Michael Chen

陈米高

Orz

# Discussion about this post 关于这篇帖子的讨论

Comments Restacks

![](images/0a76c3355a12275a6b5e3c558414aa8930b750713e864b2b32bccc3e7d2befff.jpg)

Write a comment...

![](images/d5bc2adfcdaef9a1ad2b0d843bef6b096b3112d6cabc6e85b149356b4aaab473.jpg)

Neural Foundry

![](images/39f1d6862e5b914edd178fb85703c92b3bde1ea9075b3f8e135fcb02fef468a8.jpg)

Neural Foundry Substack

神经铸造厂

神经铸造子栈

10m

The above represents how ChatGPT sees things and what ChatGPT has captured is that TPUs are "not just another accelerator", TPUs represent a new way to do business in the world of computing.

上面描述了ChatGPT的视角，ChatGPT捕捉到的是TPU“不仅仅是另一个加速器”，TPU代表了计算世界中一种全新的商业方式。

Firstly, The example from OpenAI is telling - OpenAI hasn't even yet turned on their TPUs and have already shaved $\sim 30\%$ off Nvidia's total cost of ownership simply because they can credibly threaten to switch. This isn't about FLOPS, this is about leverage. When TPUs (and Trainium) prove themselves at frontier scales, CUDA will be less of a barrier to entry and more like a floor to negotiate prices down from. The real number that matters then will be the dollar amount you pay per effective FLOP, when you factor in TPU's more realistic peak performance figures plus a higher memory access frequency for optimized workloads, the economics are going to be difficult for any serious lab to ignore.

首先，OpenAI的例子很有启发性——OpenAI甚至还没启用TPU，却已经因为有理由威胁要切换，就已经削减了Nvidia的总拥有成本约 $30\%$ 。这不是关于浮点，而是杠杆问题。当TPU（以及Trainium）

在前沿规模证明自己时，CUDA将不再是进入门槛，更像是谈判降价的底线。真正重要的数字是你每个有效浮点价支付的金额，考虑到TPU更真实的峰值性能数据和更高的内存访问频率以实现优化工作负载，这些经济性对任何严肃实验室来说都难以忽视。

Secondly, the IOU construct being used by Google, Fluidstack and TeraWulf is large. Credit from hyperscalers backing cloud lease commitments for neo-clouds converts stranded crypto PPAs into AI processing capability and allows Google to provision its TPU capability into third party locations without needing to own all of the equipment stack. This is a new financing model for accelerators and is potentially more detrimental to Nvidia's long-term viability than the "circular economy" marketing speak around startups' use of equity to fund early stage development.

其次，Google、Fluidstack和TeraWulf使用的IOU结构很大。支持新云云租赁承诺的超大规模企业的信用，将搁置的加密PPA转化为AI处理能力，使谷歌能够在无需拥有全部设备栈的情况下，将TPU能力部署到第三方地点。这是一种加速器的新融资模式，可能比初创企业利用股权资助早期开发的“循环经济”营销说法更不利于英伟达的长期生存能力。

Lastly, TPUs are rapidly becoming "elite operator hardware". While average users will still get the ergonomic benefits of CUDA, elite operators such as those at Anthropic who have the developer talent and stable workloads necessary to fine-tune their TPU stacks for maximum throughput and best-in-class TCO will see the TPU stack as an advantage, not a disadvantage. Therefore your analysis of Google's closed stance towards open sourcing its XLA/routine/ MegaScale stack is important - the decision to open-source the stack is the difference between TPUs being a club good for a few large organizations and them becoming a platform.

最后，TPU正迅速成为“精英作硬件”。虽然普通用户仍能享受CUDA的人体工学优势，但像Anthropic这样拥有开发者人才和稳定工作负载、能够精细调优TPU堆栈以实现最大吞吐量和顶级总成本的精英运营者，会将TPU协议栈视为优势，而非劣势。因此，你对谷歌对其XLA/运行时/巨规模技术栈开源的封闭态度的分析很重要——决定开源该技术栈，决定TPU是少数大型组织的俱乐部，还是成为一个平台。

Rubin vs v7/v8 will be important, but this article illustrates the larger trend: Nvidia's moat is no longer unconditional; it is conditional upon Nvidia executing flawlessly while hyperscalers use custom silicon, neocloud financing and software investments to extract away Nvidia's systemic margin.

Rubin与v7/v8的比较很重要，但本文展示了更大的趋势：英伟达的护城河不再是无条件的；这取决于英伟达完美执行，而超大规模企业则利用定制硅片、新云融资和软件投资来削减英伟达的系统性利润。