# How AI Labs Are Solving the Power Crisis: The Onsite Gas Deep Dive

# 人工智能实验室如何解决电力危机：现场燃气深度分析

Bring Your Own Generation, Sayonara Electric Grid, Turbines vs. Recips. vs. Fuel Cells, Why Not Build More CCGTs?, Onsite Power TCO

自带发电，Sayonara电网，涡轮机与电力。与燃料电池相比，为什么不多建CCGT？现场电力总成本

AJEY PANDEY, JEREMIE ELIAHOU ONTIVEROS, AND DYLAN PATEL

阿杰·潘迪、杰里米·埃利亚胡·翁蒂韦罗斯和迪兰·帕特尔

DEC 31, 2025 · PAID

2025年12月31日·付费

![](images/52e74d889048389d4f78b90b48b87d591bc9784b51b0a2859868ff4d8eff10f2.jpg)

![](images/d8fce034beb807f3a6b118311cd63ed48954205ff36dc83e6c02503fdbaed4ce.jpg)

![](images/2da99ebed54d1ea9ab2dc9ac8c07845e597fdb1e7930dea56e497dad5e044eb1.jpg)

![](images/14cf97def30798f759878952fb43328e0cc0d63ebf8e321a92c242302bf38871.jpg)

# The Grid is Old and Tired 网格老旧且疲惫

Nearly two years ago, we were the first to predict a looming power crunch. In our report AI Datacenter Energy Dilemma - Race for AI Datacenter Space, we forecasted AI Power Demand in the US to grow from  $\sim 3\mathrm{GW}$  in 2023 to over 28GW by 2026 - a pressure that would overwhelm America's supply chains. Our prediction proved very accurate.

近两年前，我们是第一个预测即将到来的电力危机的人。在我们的报告《人工智能数据中心能源困境——人工智能数据中心空间竞赛》中，我们预测美国的人工智能电力需求将从2023年的约3GW增长到2026年的超过28GW——这一压力将压垮美国的供应链。我们的预测非常准确。

![](images/287c6396d60935da1dca329d01bce9aca0233184589e92314358e4d2520da0bd.jpg)

# AI Datacenter Energy Dilemma - Race for AI Datacenter Space AI数据中心能源困境——AI数据中心空间竞赛

DYLAN PATEL, DANIEL NISHBALL, AND JEREMIE ELIAHOU ONTIVEROS MARCH 14, 2024

迪兰·帕特尔、丹尼尔·尼什博尔和杰雷米·埃利亚胡·翁蒂韦罗斯 2024年3月14日

Read full story  $\rightarrow$  阅读完整报道

下面的图表说明了情况：仅在德克萨斯州，每月就有数十吉瓦的数据中心负载请求涌入。然而在过去12个月里，批准的容量仅略高于一吉瓦。车队已售罄。

![](images/9c25ce7d460ee9823ff28aa82673a4d4846fc87b775ff99f8304316aed252ed4.jpg)  
Source: ERCOT 2024 Large Flexible Load Task Force (LFLTF)  
来源：ERCOT 2024大型灵活载荷工作组 (LFLTF)

However, AI infrastructure cannot wait for the grid's multiyear transmission upgrades. An AI cloud can generate revenue of \(10 - 12 billion dollars per gigawatt, annually. Getting a 400 MW datacenter online even six months earlier is worth billions. Economic need dwarfs problems like an overloaded electric grid. The industry is already searching for new solutions.

然而，人工智能基础设施不能等待电网多年的输电升级。AI云每年可创造每吉瓦100至120亿美元的收入。即使提前六个月上线400兆瓦的数据中心，价值数十亿美元。经济需求远远超过过载的电网。行业已经在寻找新的解决方案。

Eighteen months ago, Elon Musk shocked the datacenter industry by building a 100,000-GPU cluster in four months. Multiple innovations enabled this incredible achievement, but the energy strategy was the most impressive. xAI entirely bypassed the grid and generated power onsite, using truck-mounted gas turbines and engines. As shown below, xAI has already deployed over 500MW of turbines near its datacenters. In a world where AI Labs are racing to be first with a Gigawatt datacenter, speed is the moat.

十八个月前，埃隆·马斯克震惊了数据中心行业，他在四个月内构建了一个拥有10万GPU的集群。多项创新促成了这一非凡成就，但最令人印象深刻的是能源战略。xAI完全绕过电网，使用卡车上的燃气轮机和发动机在现场发电。如下所示，xAI已在其数据中心附近部署了超过500兆瓦的涡轮机。在AI实验室竞相率先拥有千兆瓦数据中心的世界里，速度是护城河。

![](images/644c7fce345678a8672ff0953fe1566b266fc2cc37f9588bad8c791f4222d9a4.jpg)  
xAl Colossus 1 - twelve SMT-130 turbines (198MW)  
Source: SemiAnalysis Datacenter Industry Model

![](images/4c19aef16e52a3e321a0a72eca12c98a6893ef078127fe6348b3e85ea4381f76.jpg)  
xAl Colossus 2 - seven Titan 350 turbines (266 MW)  
Source: SemiAnalysis Datacenter Industry Model

Source: SemiAnalysis Datacenter Industry Model

来源：半分析数据中心行业模型

One by one, hyperscalers and AI Labs are following suit and temporarily abandoning the grid to build their own onsite power plant. As we discussed months ago in the Datacenter Model, in October 2025, OpenAI and Oracle placed the largest order ever for onsite gas generation, with a 2.3GW plant in Texas. The market for onsite gas generation is entering an era of triple-digit growth annual growth.

超大规模企业和人工智能实验室也纷纷效仿，暂时放弃电网，建设自己的现场发电厂。正如我们几个月前在数据中心模型中讨论的，2025年10月，OpenAI和甲骨文在德克萨斯州下达了有史以来最大的现场天然气发电订单，安装了一座2.3GW的工厂。现场燃气发电市场正进入三位数年增长的时代。

The beneficiaries extend far beyond the usual suspects. Yes, GE Vernova and Siemens Energy have seen their stocks surge. But we're witnessing an unprecedented wave of new entrants, such as:

受益者远远超出了常见的群体。是的，GE Vernova和西门子能源的股票确实上涨。但我们正见证一波前所未有的新入者潮，例如：

- Doosan Enerbility, the Korean industrial giant, timing its H-class turbine launch perfectly. It already booked a 1.9GW order to serve Elon's xAI - as we exclusively unpacked to our Datacenter Industry Model subscribers several weeks ago.

韩国工业巨头斗山能源公司，恰到好处地掌握了H级涡轮机的发射时机。它已经预订了一笔1.9GW的订单，用于为Elon的xAI提供服务——这是我们几周前独家向数据中心行业模型订阅用户披露的。

- Wärtsilä, historically a ship engine manufacturer, realized the same engines that power cruise ships can power large AI clusters. It has already signed 800MW of US datacenter contracts.

瓦锡兰，历史上一家船舶发动机制造商，实现了为大型人工智能集群供能的动力引擎。它已经签署了800兆瓦的美国数据中心合同。

- Boom Supersonic—yes, the supersonic jet company—announced a 1.2 GW turbine contract with Crusoe, treating the margin from datacenter power generation as another round of funding for their Mach 2 passenger jets.

Boom Supersonic——没错，就是超音速喷气机公司——宣布与Crusoe签订1.2 GW涡轮机合同，将数据中心发电的利润率视为其Mach 2客机的又一轮融资。

To understand growth and market share by supplier, we built a building-by-building tracker of sites deploying onsite gas in our Datacenter Model. The results surprised us: 12 different suppliers have now secured  $>400$  MW of datacenter orders each in the US alone, for onsite gas generation.

为了了解各供应商的增长和市场份额，我们在数据中心模型中构建了一个逐栋楼部署现场燃气站点的跟踪器。结果令我们惊讶：仅在美国，已有12家不同供应商各自获得了>400兆瓦的数据中心订单，用于现场燃气发电。

来源：半分析数据中心行业模型  
![](images/01a8d05dff2acb08b915136b549b9a2c438fd0ab4c26849befb6153155605869.jpg)  
Source: SemiAnalysis Datacenter Industry Model

However, onsite power generation brings its own set of challenges. Power costs are often (much) more expensive than via the grid, as detailed below. Permitting can be a lengthy and complicated process. And it's already causing some datacenter delays - most notably one of the Oracle/Stargate GW-scale facilities, which our Datacenter Industry Model predicted three weeks prior to the Bloomberg headlines by analyzing the whole permitting process.

然而，现场发电也带来了一系列挑战。电费通常（远）比电网昂贵，详见下文。许可过程可能漫长且复杂。而且这已经导致了一些数据中心延误——最明显的是甲骨文/星际之门（Stargate）级别的设施之一，我们的数据中心行业模型在彭博新闻头条发布前三周就通过分析整个许可流程预测了这一点。

Again, clever firms like xAI have found remedies. Elon's AI Lab even pioneered a new site selection process - building at the border of two states to maximize the odds of getting a permit early! While Tennessee couldn't deliver on time, Mississippi happily enabled Elon to build a GW-scale power plant.

同样，像xAI这样聪明的公司找到了解决办法。埃隆的人工智能实验室甚至开创了一种新的选址流程——在两个州的交界处建设，以最大化提前获得许可的几率！虽然田纳西未能按时交付，密西西比州却欣然支持埃隆建造一座堪比GW规模的发电厂。

![](images/4923db48b5b2fed4c1a4c9d8a65134f54062dd8e4e16a27e0361748ab5197e1e.jpg)

This report is a deep dive into Bring Your Own Generation (BYOG). We begin with why the grid can't keep up, then provide a technical breakdown of every generation technology available to datacenters—GE Vernova's aeroderivatives, Siemens' industrial turbines, Jenbacher's high-speed engines, Wärtsilä's medium-speed engines, Bloom Energy's fuel cells, and much more.

本报告深入探讨了“自带一代”（BYOG）。我们首先讲述电网为何跟不上，然后详细解析数据中心可用的每一代技术——GE Vernova的航空衍生物、西门子的工业涡轮机、Jenbacher的高速发动机、Wärtsilä的中速发动机、Bloom Energy的燃料电池，以及更多。

Then we examine deployment configurations and operational challenges: fully islanded datacenters, gas + battery hybrids, Energy-as-a-Service models, and the economics that determine which solutions win. Behind the paywall, we share our views on manufacturer positioning, d and the future of onsite generation.

接着，我们考察部署配置和运营挑战：全岛式数据中心、燃气+电池混合动力、能源即服务模式，以及决定哪种解决方案胜出的经济因素。在付费墙后，我们分享了对制造商定位、d以及现场发电未来的看法。

# Is the Electric Grid Dead in the AI Era? 在人工智能时代，电网已经死了吗？

Before we dive into solutions, we need to understand why the grid is failing. To be fair, America's electrical system has been the primary enabler of AI infrastructure so far. Elon aside, every major GPU & XPU clusters today runs on grid power. We've covered many of them in prior SemiAnalysis deep dives:

在我们深入解决方案之前，需要先了解电网为何失效。公平地说，到目前为止，美国的电力系统一直是人工智能基础设施的主要推动力。撇开Elon不谈，如今所有主要的GPU和XPU集群都依赖电网供电。我们在之前的SemiAnalysis深度分析中已经涵盖了许多：

- Microsoft's AI Strategy showing the massive grid-connected facilities for OpenAI in Wisconsin, Georgia and Arizona.

Microsoft的AI战略展示了OpenAI在威斯康星州、佐治亚州和亚利桑那州的大规模并网设施。

- Our Multi-Datacenter Training report, digging into Google's massive grid-powered clusters in Ohio and Iowa/Nebraska, as well as OpenAI's gigawatt cluster in Abilene, TX with Oracle, Crusoe and Lancium.

我们的多数据中心培训报告深入探讨了谷歌在俄亥俄州和爱荷华/内布拉斯加州的庞大电网集群，以及OpenAI在德克萨斯州阿比林的干兆瓦集群，合作伙伴包括Oracle、Crusoe和Lancium。

- Our Meta Superintelligence article laying out their AI large plans, which include some onsite gas generation, but remain primarily served by AEP's system in Ohio and Entergy in Louisiana.

我们的Meta Superintelligence文章阐述了他们的AI大型计划，包括部分现场燃气发电，但主要仍由AEP在俄亥俄州和路易斯安那州的Entergy系统服务。

- Our Amazon's AI Resurgence thesis, discussing AWS' massive Trainium clusters for Anthropic, connected as well to AEP and Entergy's infrastructure.

我们亚马逊的人工智能复兴论文，讨论了AWS为Anthropic打造的庞大Trainium集群，同时也连接了AEP和Entergy的基础设施。

These insights appeared in our Datacenter Industry Model months or years before official announcements. Our model tracks dozens more large-scale clusters under construction for 2026 delivery and beyond—including their exact start dates, full capacity, end-users, and energy strategies.

这些见解早于官方公告数月或数年，出现在我们的数据中心行业模型中。我们的模型跟踪了数十个正在建设中的大型集群，计划2026年交付及以后——包括它们的具体启动日期、满容量、终端用户和能源策略。

But we've hit a tipping point. The large datacenters coming online in 2024-25 secured their power in 2022-23, before the gold rush. Since then, the scramble has been relentless. We estimate roughly a terawatt of load requests have been submitted to US utilities and grid operators.

但我们已经到了临界点。2024-25年上线的大型数据中心在2022-23年实现了供电，早于淘金热。从那以后，争夺战一直持续不断。我们估计大约有一太瓦的负荷请求已提交给美国公用事业公司和电网运营商。

![](images/6afb39cbef00dd6b79261bde604343e08afd35bd4d1f92d5d6afad88c4215f52.jpg)

![](images/ec6c8f91970b862ca4bd7ed955541111868ca833e310da7258b57266e6dfd3cf.jpg)  
Source: SemiAnalysis Datacenter Industry Model  
来源：半分析数据中心行业模型

The result is gridlock - literally. As we explained in AI Training Load Fluctuations at Gigawatt-Scale, the grid is slow by design:

结果就是陷入了真正的僵局。正如我们在《吉瓦级的人工智能训练负载波动》中所解释的，电网设计上是缓慢的：

1. Real-time balancing: Electricity supply and demand must match nearly perfectly, every second. A mismatch risks blackouts for millions, as we saw with the Iberian Peninsula blackout in April 2025.

实时平衡：电力供需必须几乎每秒完美匹配。不匹配可能导致数百万人停电，正如2025年4月伊比利亚半岛停电事件所示。

2. System studies: Every large new load (datacenter) or supply (power plant) triggers deep engineering studies to ensure it won't destabilize the network. And in some places, grid topology changes so quickly that load studies go obsolete before they're completed.

系统研究：每增加一个大型新负载（数据中心）或电源（发电厂）都会触发深度工程研究，以确保不会破坏网络稳定。而且在某些地方，网格拓扑变化极快，以至于负载研究在完成前就被淘汰了。

![](images/cdf53a1768071f2b15442ea9c7f513d77db97902c68b1cd6e5ff2306ff0fd16f.jpg)

When hundreds of developers simultaneously submit interconnection requests, the system seizes up. It becomes a prisoner's dilemma:

# 当数百名开发者同时提交互联请求时，系统会卡死。这成了囚徒困境：

- If everyone coordinated, the grid could handle more requests faster.

# 如果大家协调一致，网格就能更快地处理更多请求。

FERC Order 2023 has pushed grid operators to adopt cluster studies for this purpose, but those reforms were solidified only in 2025.

FERC命令2023推动电网运营商采纳集群研究，但这些改革直到2025年才得以确立。

- In practice, "gold rush" behavior means developers submit multiple speculative requests to different utilities simultaneously

# 实际上，“淘金热”行为意味着开发者会同时向不同的公用事业提交多个投机性请求

For example as of mid-2024, AEP Ohio had 35 GW of load requests—and  $68\%$  didn’t even have land control

例如，截至2024年中，俄亥俄AEP有35 GW的负荷请求——其中68%甚至没有土地控制权

- Speculative requests clog the queue for everyone, encouraging more speculative requests elsewhere

推测性请求会让所有人的队列都被堵塞，从而鼓励更多推测性请求在其他地方出现

- The vicious cycle accelerates

# 恶性循环加速

![](images/c19286e157906e8b8f2f9b6316f862873e97f7d38368883e7f56f9724db16f5d.jpg)

# Accounting for Unsigned Demand

Criteria for including unsigned load additions into the long-term forecast:

Is an area capacity constrained?  
- What loads in the interconnection queue already have land control and thus the ability and desire to sign an immediate ESA?  
- What are the minimum tariff provisions relevant to the respective load?

Ohio Example:

![](images/d472c9b1e1dc44dbe7155a3463076e47d7b03b9aa8293ef30eba8c62afcce7cd.jpg)

![](images/2f91c52d041066ff016e14f1e35a8e215c83fd4cb1aef0f39a5f30d19589d45b.jpg)  
PJM Load Interconnection Queues at AEP

Source: PJM Load Analysis Subcommittee

来源：PJM负荷分析小组委员会

The supply side is equally constrained. The timeline from interconnection request to commercial operation now stretches to five years for most generation types.

供给方同样受到限制。从互联申请到商业运营的时间线现在对大多数发电类型已延长至五年。

The median duration from interconnection request (IR) to commercial operations date (COD) continues to rise, approaching 5 years for projects completed in 2022-2023  
![](images/9ded764905381f00b4bfd1c8610a5ceca6bc6d93f1e4a7a5d535210439836ce2.jpg)  
Souce: Lawrence Berkeley National Lab  
Souce: 劳伦斯伯克利国家实验室

AI infrastructure developers cannot wait five years. In many cases, they cannot wait six months, because waiting six months costs billions of dollars of lost opportunities.

人工智能基础设施开发者不能等五年。在许多情况下，他们无法等待六个月，因为等待六个月会损失数十亿美元的机会。

# Enter BYOG - Bring Your Own Generation 这时，BYOG 登场——带来你自己的一代

The core value proposition of BYOG is simple: start operating without waiting for the grid. A datacenter can run indefinitely on local generation, then convert that equipment to backup power once grid service eventually arrives.

BYOG的核心价值主张很简单：无需等待电网即可开始运营。数据中心可以无限期地依赖本地发电，等电网服务到来后再将设备转换为备用电源。

That's exactly xAI's strategy. They built Colossus using mobile gas turbines, bringing the facility online in months rather than years. Now everyone is following the playbook.

这正是xAI的策略。他们利用移动燃气轮机建造了巨像号，使设施在几个月内投入运行，而非几年。现在大家都在遵循这套剧本。

Let's examine how.

让我们来看看是怎么做到的。

# How to Bring Your Own Generation 如何带来你自己的一代

# The Old World vs The New World  
旧世界与新世界

BYOG involves a complete re-thinking of the way we build power plants. Traditionally, we deliver power via large, centralized GW-scale baseload generators – accompanied by smaller peaker plants to handle spikes in grid-wide load. Heavy-duty gas turbines in combined cycle mode are the most common modern deployment. Their unmatched fuel efficiency (>60%) provides the backbone of our modern civilization. However, their main issue is deployment speed:

BYOG涉及对我们建设电厂方式的彻底重新思考。传统上，我们通过大型集中式GW级基荷发电机供电，辅以较小的尖峰电站以应对电网负载的峰值。重载燃气轮机的联合循环模式是最常见的现代部署方式。它们无与伦比的燃油效率（>60%）是我们现代文明的支柱。然而，它们的主要问题是部署速度：

- There is typically a multi-year lead time to get large turbines, and current lead times are at an all-time high.

通常需要多年时间才能获得大型风机，目前的交货时间创下历史新高。

- Once delivered, construction and commissioning of a large combined-cycle power plant takes  $\sim 2$  years - an eternity in the AI era.

一旦交付，大型联合循环电厂的建设和调试需要~2年——在人工智能时代简直是永恒。

![](images/b9643873e7ac5cc3fb3c09786353924c2334b3c335264b9eb8b1bcad23988870.jpg)

![](images/4a2e6ba7f6a1df0fa250e8451d71644206afb4c9e1d73f9af25d16c7cb12c683.jpg)

A combined cycle gas turbine (CCGT). Source: Knoxville News Sentinel

一台联合循环燃气轮机（CCGT）。来源：诺克斯维尔新闻哨兵

AI Datacenter "BYOG" power plants re-shape the playbook, and xAI led the way for the industry. To deploy faster, Elon's AI Lab relied on small modular 16MW turbines from Solar Turbines, a CAT subsidiary. The turbines are small enough to be transported by standard long-haul trucks. They're deployed in a matter of weeks. Elon didn't even buy them - he rented from Solaris Energy Infrastructure to bypass the equipment lead time. He also leveraged VoltaGrid's fleet of mobile truck-mounted gas engines to deliver faster!

AI数据中心“自带水电厂”重塑了这一策略，xAI引领了行业的发展。为了更快部署，埃隆的人工智能实验室依赖CAT子公司Solar Turbines的小型模块化16MW涡轮机。这些涡轮机体积小到可以用标准长途卡车运输。他们几周后就要部署了。埃隆甚至没买——他是从Solaris Energy Infrastructure租来，绕过设备交期。他还利用VoltaGrid的移动卡车燃气发动机车队，加快了配送速度！

![](images/6439566d20c9105a5d6c3d464ba27dfedeab2c2a8b253e51209711ebbfeb941c.jpg)

Solar SMT130 (rated for 16 MW). Truck for scale. Source: CAT (Solar Turbines)

太阳能SMT130（额定功率16兆瓦）。按比例来说，卡车。来源：CAT（太阳能涡轮机）

![](images/5a1336ba28b50cf38463d3828541203cf26a716f51eafa81ac89e8628927a236.jpg)

![](images/e93a8132d9378ef38f29737d6470eef6ca98751544724ac8b75ab8965eee5c9a.jpg)

Source: Tom's Hardware

来源：Tom's Hardware

Other hyperscalers quickly followed suit. Meta's deployment in Ohio, with Williams, is illustrative – with their power plant comprising five different types of turbines & engines, clearly the design pattern was “I’ll deploy whatever I can get on time!”

其他超大规模企业迅速跟进。Meta在俄亥俄州与威廉姆斯的部署就是一个典型例子——他们的发电厂由五种不同类型的涡轮机和发动机组成，设计模式显然是“我会按时部署我能得到的一切！”

![](images/a181c72afd32f64e68031e11badf1df476ef43ede7ff4db23bb3816b783b7420.jpg)

Socrates South Satellite Image (Nov 11, 2025)

索克拉底斯南卫星图像（2025年11月11日）

Let's now dig into the different types of equipment available to datacenter operators.

现在让我们深入了解数据中心运营商可用的不同类型的设备。

# Equipment Landscape Overview

# 设备概览

Among gas generators available to datacenter developers, there are three broad categories:

# 在面向数据中心开发者的燃气发生器中，主要分为三类：

1. Gas Turbines (GTs) - low-temp, slow-to-ramp industrial gas turbines (IGTs); high-temp, fast-to-ramp aeroderivative gas turbines (Aeros); very large heavy-duty gas turbines.

燃气轮机（GT）——低温、缓慢起降的工业燃气轮机（IGT）；高温、快速到斜坡的空气衍生燃气轮机（Aeros）；非常大型的重型燃气轮机。

2. Reciprocating Internal Combustion Engines (RICES) - both smaller, 3-7 MW high-speed engines; and larger, 10-20 MW medium-speed engines. Sometimes called "recips" for short.

往复式内燃机（RICE）——均为较小的3-7兆瓦高速发动机;以及更大功率的10-20兆瓦中速发动机。有时简称为“recips”。

3. Solid-oxide fuel cells (SOFCs) - the main option available so far is from Bloom Energy.

固体氧化物燃料电池（SOFC）——目前主要的选择是Bloom Energy。

There are additional onsite power options such as co-locating with an existing nuclear power plant, building onsite SMRs, Geothermal, and many more, but we won't discuss them in this report. For the most part, these other solutions are not driving net new power generation in the next  $\sim 3$  years.

还有其他现场电力选项，如与现有核电站共址、建设现场小型模块化反应堆、地热系统等，但本文不会讨论。大多数情况下，这些其他方案在未来~3年内并未推动净新增发电量。

<table><tr><td>Tech</td><td>Size per Unit</td><td>Lead Time</td><td>Start Time to Full Load</td><td>Land Use</td><td>Electrical Efficiency</td><td>Est. LCOE w/ Maintenance</td></tr><tr><td></td><td>MW</td><td>Months</td><td>Minutes</td><td>MW/Acre</td><td>%</td><td>$/MWh</td></tr><tr><td>Aeroderivative GT</td><td>30-60</td><td>18-36</td><td>10</td><td>30-50</td><td>35-40%</td><td>80-130</td></tr><tr><td>Industrial GT</td><td>5-50</td><td>12-36</td><td>20-30</td><td>20-40</td><td>35-40%</td><td>65-110</td></tr><tr><td>Small CCGT</td><td>40-100</td><td>18-36</td><td>30-60</td><td>20-30</td><td>40-55%</td><td>85-160</td></tr><tr><td>Medium-Speed RICE</td><td>7-20</td><td>15-24</td><td>5-10</td><td>8-15</td><td>40-50%</td><td>80-150</td></tr><tr><td>High-Speed RICE</td><td>3-5</td><td>15-24</td><td>5-10</td><td>5-10</td><td>40-50%</td><td>120-200</td></tr><tr><td>Fuel Cells</td><td>0.325</td><td>3-4</td><td>Baseload</td><td>30-100</td><td>50-55%</td><td>100-200</td></tr><tr><td>H-Class CCGT</td><td>600-1000</td><td>36-60</td><td>30-60</td><td>20-30</td><td>50-60%</td><td>100-200</td></tr></table>

Understanding which solutions are the best fit for certain use-cases requires digging into the core tradeoffs. We see the following as most relevant:

理解哪些解决方案最适合特定用例，需要深入挖掘核心权衡。我们认为以下内容最为相关：

- Cost: Usually listed as  $\mathbb{S} / \mathrm{kW}$ . These cost estimates vary wildly and are consistently rising across every generator category. Note that maintenance expenses are also relevant: certain systems have lower useful life, i.e. higher annual maintenance costs.

成本:通常以$/kW表示。这些成本估算差异极大,且在各发电商类别中持续上升。请注意,维护费用也相关:某些系统的使用寿命较低,即每年维护成本较高。

- Lead Time (shipment and installation): Usually listed in months or years. Lead times are increasing across every generator category as demand growth outstrips supply.

交货时间（发货和安装）：通常以月份或年份为单位。随着需求增长超过供应，所有发电类别的交货时间都在延长。

- Note that other factors outside generator availability can affect time-to-power. Most notably, air permitting for onsite generation can take a year or more, even in fast-to-permit states like Texas.

请注意，除发电机可用性外的其他因素也会影响发电时间。最显著的是，现场发电的空气许可可能需要一年甚至更长时间，即使在像德克萨斯这样快速批准的州也是如此。

In addition, installation time varies widely across systems. Some can take barely a few weeks from delivery onsite to power generation, such as small truck-mounted turbines or engines, as well as fuel cells. Large CCGTs can take over 24 months to assemble.

此外，不同系统安装时间差异很大。有些从现场交付到发电只需几周时间，比如小型卡车安装的涡轮机或发动机，以及燃料电池。大型CCGT组装可能需要超过24个月。

- Redundancy & uptime: the expected availability of the generator, expressed in % of uptime over a year, or in “nines” of uptime. The US Electric grid averages  $99.93\%$  (3 nines) over the last ten years, with some areas even higher. For an onsite power plant, redundancy can be managed by adding hot spares and cold spares, or by having additional backup power. The larger the individual turbines, the more difficult managing spares & backup is.

冗余与正常运行时间：发电机的预期可用性，以一年内的正常运行时间百分比表示，或以“九”的正常运行时间表示。过去十年，美国电网的平均覆盖率为 $99.93\%$ （3个99），部分地区甚至更高。对于现场发电厂，冗余可以通过添加热备用和冷备备用，或通过额外的备用电源来管理。单个涡轮机越大，管理备件和备用设备就越困难。

- Ramp Rate: Measured as minutes between cold start and maximum output. A ramp rate of less than 10 minutes makes a generator eligible as reserve generation for an electric grid or backup power. A slow ramp-rate means that the unit is primarily focused on baseload power.

斜坡率：以冷启动到最大输出之间的分钟数计量。斜坡速率少于10分钟时，发电机有资格作为电网或备用电源的备用发电。缓慢的爬升速率意味着该设备主要专注于基载功率。

- Land Use: Measured as MW/acre. This matters more in space-constrained areas. Water use for small generation systems is insubstantial, even as a fleet. However, very large turbines do require significant water use for cooling.

土地利用：以每英亩的MW计量。这在空间有限的地区尤为重要。小型发电系统的用水量微乎其微，即使是作为一个舰队。然而，非常大型的涡轮机确实需要大量用水来冷却。

- Heat Rate and Fuel Efficiency: Measured as BTU of natural gas per kWh. A higher heat rate means lower efficiency—more fuel in, same electricity out, more waste left behind. Nameplate heat rate assumes “peak” operating conditions, typically maximum output. Efficiency drops substantially below  $50\%$  output.

热量和燃料效率：以每千瓦时的天然气BTU计量。更高的热量意味着效率降低——更多燃料流入，输出相同电力，废弃物也更多。名牌热速率假设“峰值”工作条件，通常是最大输出。效率大幅下降到  $50\%$  以下。

○ Many of these onsite gas systems can be configured as combined heat and power (CHP) systems. For datacenters, this would entail using the waste heat from a gas generator for an absorption cooling system, allowing for reduced electricity use in cooling the datacenter.

许多现场燃气系统可以配置为热电联产（CHP）系统。对于数据中心来说，这意味着利用燃气发生器的废热进行吸收冷却系统，从而减少冷却数据中心的用电量。

In reality, we observe that whoever has an open orderbook and can provide good timelines tends to win deals, regardless of most other specs!

实际上，我们观察到，只要有开放的订单簿并且能提供合理的时间表，往往能赢得交易，不管其他规格如何！

Having said that, let's now deep dive into the different types of gas power plants.

话虽如此，现在让我们深入探讨不同类型的燃气发电厂。

# Aeroderivatives and IGTs – highly attractive for datacenters航空衍生物和IGT——对数据中心极具吸引力

Gas turbines run on a Brayton Cycle: compress air, burn fuel in it, and route the hot gas through a turbine. Turbines are differentiated by inlet temperatures. Lower temperatures correspond to lower installation costs, lower maintenance costs, lower peak efficiency, and slower ramp rates.

燃气轮机采用布雷顿循环运行：压缩空气，燃烧燃料，并将热气体通过涡轮机。涡轮机的区别在于入口温度。较低的温度对应较低的安装成本、更低的维护成本、更低的峰值

# 效率以及更慢的坡道速度。

![](images/7ce82bf0329be636d7af0821e8284f20e5384f62a85ff306b9dcba823e7f5f96.jpg)

An aeroderivative gas turbine is simply a jet engine bolted to the ground. GE Vernova's aeros derive from GE jet engines; Mitsubishi Power's from Pratt & Whitney; Siemens Energy's from Rolls-Royce. Because jet engines are designed to deliver massive power in a compact, flight-worthy package, they are relatively easy to adapt for stationary power. Extend the turbine shaft, bolt a generator coil to the end, add intake and exhaust mufflers, and feed fuel from tanks or a pipeline. This is, in part, why Boom Supersonic could pivot so quickly into aeroderivative gas turbines: most of their engineering and manufacturing is carryover.

空气衍生燃气轮机其实就是将喷气发动机固定在地面上。GE Vernova的空气动力学源自GE喷气发动机;普惠旗下的三菱动力;西门子能源来自劳斯莱斯。由于喷气发动机设计用于提供强大动力，且体积紧凑且适合飞行，因此相对容易适应固定动力。延长涡轮轴，在尾端固定发电机线圈，添加进气和排气消声器，并从油箱或管道供油。这也是Boom Supersonic能够如此迅速转向航空衍生燃气轮机的部分原因：他们的大部分工程和制造技术都在延续。

![](images/dc252defcc1ef02810b42404e2c3269b2620ec1e08ccf578ccdcc4a1636d29da.jpg)

![](images/4688efc9e2e9b21feac50526750de77083f5c909d6f3e923826c30cb266ee031.jpg)

Mitsubishi Heavy FT8 MOBILEPAC (rated for 30 MW). Source: Mitsubishi Heavy Industries

三昆重FT8 MOBILEPAC（额定功率30兆瓦）。来源：三菱重工业

We show below a view of the Martin Drake power plant, w/ 6x GE Vernova LM2500XPRESS units. This is how electric utilities deploy aeroderivatives, as “peaker plants” for sudden supply shortages in the grid.

下面展示了马丁·德雷克发电厂的视图，配备6台GE Vernova LM2500XPRESS机组。这就是电力公司部署航空衍生物的方式，作为“峰值电厂”，应对电网中突发的供应短缺。

![](images/e9badaf81ed540fe71ef5d9e7b6dda0ba8f644dd861ca7b8b2cdefafd44e373d.jpg)

The core manufacturers for aeroderivative gas turbines are similar to those of heavy-duty gas turbines: GE Vernova, Mitsubishi Power, and Siemens Energy dominate the market, selling both aeros and lower-temp industrial gas turbines (IGTs). Additionally Caterpillar also produces IGTs under the Solar brand name, as does Everlence (formerly MAN Energy Systems).

航空衍生燃气轮机的核心制造商与重型燃气轮机制造商相似：GE Vernova、三菱电力和西门子能源主导市场，销售空气动力轮机和低温工业燃气轮机（IGT）。此外，卡特彼勒和Everlence（前称MAN能源系统）也以Solar品牌生产IGTs。

Two GE Vernova designs dominate the aeroderivative market:

# 两款GE Vernova设计主导了航空衍生品市场：

• LM2500 - ~34 MW, optimized for fast deployment, especially as LM2500XPRESS. LM2500 - ~34兆瓦，优化为快速部署，尤其是LM2500XPRESS。  
- LM6000 - ~57 MW, now available in fast-deploy LM6000VELOX configurations. LM6000 - ~57兆瓦，现提供快速部署LM6000VELOX配置。

Aeros are reasonably efficient with fuel but extremely efficient with respect to space and weight. They can fit in tight footprints, and in some configurations can be transported on a pair of tractor trailers. Simple-cycle aeros typically come in 30-60 MW packages and can ramp from cold to full output in 5-10 minutes. However, efficiency suffers if they are at less than full steady load. Aeros can also be configured as small combined-cycle plants:

空气动力学在燃油效率上还算合理，但在空间和重量方面极其高效。它们可以容纳在狭小的空间内，某些配置甚至可以装在两辆牵引车上运输。简单循环空气动力学通常采用30-60兆瓦封装，冷运行到满输出可在5-10分钟内完成。然而，如果负载低于满稳，效率会下降。Aeros也可以配置为小型联合循环工厂：

- 1x1 (one combustion turbine feeding one steam turbine), or  
1x1（一台燃烧轮机为一台蒸汽轮机供电），或  
- 2x1 (two combustion turbines feeding one steam turbine).  
2x1（两台燃烧轮机为一台蒸汽轮机供电）。

These combined-cycle setups deliver higher efficiency and more output at the cost of ramp speed. Startup times lengthen to 30-60 minutes.

这些联合循环装置能以更高的效率和更高的产出为代价，牺牲了斜坡速度。启动时间延长至30至60分钟。

At current rates, aeros cost  $1,700 - 2,000/kW in all-in capital expenditure, and based on recent orders, they have lead times of 18-36 months and rising. Smaller turbines can have lead times as short as 12 months, and larger aeros ($ 50 MW) can take up to 36 months. These systems are quick to install (2-4 weeks usually), but the factories are heavily booked. One workaround is truck-mounted turbines, which can be rented and deployed quickly, if available. xAI used this exact strategy, partnering with Solaris Energy Infrastructure to shrink their time-to-power for Colossus 1 and 2.

以目前的汇率来看，空气动力汽车的全部资本支出为每千瓦1700-2000美元，根据最近的订单，交货期为18-36个月，且还在增加。小型涡轮机的交货期可短至12个月，较大型气动型（ $\sim 50$ 兆瓦）则可能长达36个月。这些系统安装很快（通常2-4周），但工厂预订非常紧张。一种变通方法是安装在卡车上的涡轮机，如果有的话，可以租用并快速部署。xAI正是采用了这一策略，与Solaris Energy Infrastructure合作，缩短了Colossus

1和2的供电时间。

# Industrial Gas Turbines (IGTs)

# 工业燃气轮机 (IGT)

Industrial gas turbines work on the same cycle as aeros and share benefits like compact footprints, modularity, and relatively fast lead times. But they are designed from scratch for stationary use rather than adapted from aviation. They typically run at lower inlet temperatures and use simpler designs, which lowers service costs at the expense of efficiency and ramp speed.

工业燃气轮机与空气动力轮机运行相同循环，并共享紧凑的体积、模块化和相对较快的交货时间等优势。但它们是从零开始设计的，用于固定用途，而非从航空领域改装而来。它们通常在较低的进气口温度下运行，采用更简单的设计，这降低了服务成本，但牺牲了效率和起降速度。

![](images/32ec3387c4adfdf4723e7c95ec142eee3dbc1487f95b16daaf26ad592c0e5ee3.jpg)  
Cutaway of SMT130 IGT. Source: Solar Turbines  
SMT130 IGT的剖面图。来源：太阳能涡轮机

Simple-cycle IGTs span roughly 5-50 MW and ramp from cold to full output in  $\sim 20$  minutes. That makes them too slow, on their own, to serve as peaker plants or emergency backup without help from batteries or diesel units. Like aeros, IGTs can be upgraded to combined-cycle configurations, improving efficiency while further slowing ramp rate.

简单循环IGT的功率范围大约为5-50兆瓦，从冷到满输出大约需要20分钟。这使得它们单独运行时速度过慢，无法在没有电池或柴油机组协助的情况下作为尖峰电站或应急备份。与空气动力学类似，IGT可以升级为联合循环配置，提高效率并进一步减缓加速速度。

The most common dedicated industrial gas turbines are the Siemens Energy SGT-800 and Solar Titan Series. However, smaller heavy-duty gas turbines like the GE Vernova 6B also sometimes take on similar use cases.

最常见的专用工业燃气轮机是西门子能源SGT-800和Solar Titan系列。然而，像GE Vernova 6B这样的小型重型燃气轮机有时也会采用类似的应用场景。

![](images/dd678f49679091c2892d30cbf4a7585516f6f61af35804bb2d9ec799a0c774bf.jpg)  
Solar SMT130 (rated for 60 MW). Truck for Scale. Source: CAT (Solar Turbine)  
太阳能SMT130（额定功率60兆瓦）。卡车换比例。来源：CAT（太阳能涡轮机）

At current rates, IGTs cost $1,500- 1,800/kW in all-in capital expenditure, with lead times of approximately 12-36 months, similar to aeros. However, procuring a used or refurbished IGT can shrink lead times to under 12 months, which is how Fermi America is procuring power.

以目前的汇率，IGT的全部资本支出成本为每千瓦1500-1800美元，交期约为12至36个月，类似于空气动力学。然而，采购二手或翻新的IGT可以将交货时间缩短到不到12个月，这也是费米美洲采购电力的方式。

Overall, we believe that aeroderivatives and IGTs are a very attractive solution for onsite power generation, because:

总体而言，我们认为航空衍生物和IGT是现场发电非常有吸引力的解决方案，原因包括：

- They are the "right" size: small enough to facilitate redundancy, large enough to avoid having too many units onsite and complexifying maintenance.

它们的规模“合适”：足够小以促进冗余，又足够大以避免现场设备过多和维护复杂化。

- They have a fast ramp-rate: while they aren't as energy-efficient as others, they can more easily be repurposed for backup power.

它们的加速速度很快：虽然节能不如其他设备，但更容易被用作备用电源。

- They are quick to deploy, normal trucks and construction crews can transport and install them, instead of the insane heavy-lift infrastructure necessary for heavy-duty turbines.

它们部署迅速，普通卡车和施工队可以运输和安装，而不必依赖重型涡轮所需的繁重吊装设施。

We'll discuss these concepts later in the report when discussing deployment considerations. The main issue with aeros and IGTs is, increasingly, lead times.

我们将在报告后面讨论部署考虑时讨论这些概念。气动型和IGT的主要问题越来越多地是交货时间。

The most supply-constrained component in gas turbines are the turbine blades and cores, which must handle high temperatures and speeds. These blades use exotic monocrystalline nickel alloys that include rare-earth metals like rhenium, cobalt, tantalum, tungsten, and yttrium. Notably, yttrium is among the rare earths under export control from the Chinese government. The cores, meanwhile, require high-temperature ceramics that are in short supply.

燃气轮机中供电最受限的部件是涡轮叶片和核心，必须承受高温和高转速。这些刀片使用稀有的单晶镍合金，包括铌、钴、钽、钨和钇等稀土金属。值得注意的是，钇是中国政府出口管制下的稀土之一。而核心则需要供应短缺的高温陶瓷材料。

# Reciprocating Engines (RICE) 往复式发动机 (RICE)

Reciprocating engines function like automotive engines, but at a much larger scale, an 11MW engine can be more than 45 feet (14 m) long. They use four-stroke combustion cycles and are divided by rotation speed:

往复式发动机的工作原理类似汽车发动机，但在更大尺度上，11兆瓦的发动机长度可超过45英尺（14米）。它们采用四冲程燃烧循环，并按转速划分：

- High-speed engines -  $\sim 1,500$  rpm; smaller in footprint and output.

高速发动机——转速~1500转/分钟;体积和输出都更小。

- Medium-speed engines -  $\sim 750$  rpm; generally lower maintenance costs due to lower mechanical stress.

中速发动机 - ~750转/分钟;通常由于机械应力较低，维护成本较低。

RICES can ramp from cold to full output in 10 minutes, similar to aeros in practice. This lets RICES work as peaker plants or as backup generators, eliminating the need

for diesel backups. On paper, RICE O&M looks higher than for turbines because there are more moving parts. In practice, they handle fuel impurities, dust, and high ambient temperatures better than many turbines and suffer less de-rating in hot climates.

RICES可以从冷到满输出在10分钟内完成，类似于实际的气动动力学。这使得RICES可以作为尖峰发电厂或备用发电机，无需柴油备份。理论上，RICE的运送和维护看起来比涡轮机更高，因为有更多活动部件。实际上，它们比许多涡轮机更能处理燃料杂质、灰尘和高温，且在炎热气候下降低额定能力更小。

![](images/5002c69e5a50488071f81a4400a0590eb3a8518cd62f79cc5d10f13878e58b3e.jpg)

Medium-speed engine manufacturing is fairly consolidated, with the primary manufacturers being Wärtsilä, Bergen Engines, and Everlence (formerly MAN Energy).

中速发动机制造相对整合，主要制造商为瓦锡兰、卑尔根发动机和埃弗伦斯（前称曼恩能源）。

![](images/e4ac368b3466307fd97c37ea918ebc2214032b5e57d4629ac8021ff783586738.jpg)

High-speed engine manufacturing is not as consolidated as turbines. Outside the prominent players in Jenbacher, CAT, Cummins, and Rolls Royce subsidiary MTU, there are a wide range of manufacturers, because high-speed gas engines are functionally equivalent to the diesel engine designs currently used for backup power at many datacenters. The most consequential reciprocating engine is the Jenbacher J624, a 4.5MW turbocharged gas engine that can be containerized for easier logistics. This system is the preferred generator for VoltaGrid's energy integration services.

高速发动机制造不像涡轮那样集中。除了Jenbacher、CAT、Cummins和劳斯莱斯子公司MTU等知名厂商外，还有众多制造商，因为高速燃气发动机在功能上等同于目前许多数据中心用作备用电源的柴油发动机设计。最具影响力的往复式发动机是Jenbacher J624，这是一款4.5MW涡轮增压燃气发动机，可装箱以便物流更便捷。该系统是VoltaGrid能源集成服务的首选发电机。

![](images/10c8fc44ef1d5348cbea96f36cc05014519c8d8d81468344ef8e09fc40568f8e.jpg)  
Source: VoltaGrid  
来源：VoltaGrid

RICE systems typically generate less power per unit than equivalent turbines. Medium-speed engines run between 7 MW and 20 MW, with the higher power outputs enabled by turbocharging. High-speed engines are even smaller, with per-unit outputs between 3 MW and 5 MW. However, RICE generators are more efficient than turbines when running at partial loads between  $50\%$  and  $80\%$ .

RICE系统通常单位发电量低于同类涡轮机。中速发动机功率在7兆瓦至20兆瓦之间，涡轮增压实现了更高的功率输出。高速发动机体积更小，单位输出功率在3兆瓦到5兆瓦之

间。然而，当部分负载在  $50\%$  到  $80\%$  之间运行时，RICE发电机的效率比涡轮机更高。

Reciprocating engines operate at much lower temperatures than gas turbines, closer to  $600^{\circ}$ - $700^{\circ}$ C. This dramatically reduces their need for high-performance alloys. Only the high-temperature components in the pistons, combustion chambers, and turbochargers still need rare nickel and cobalt alloys, and the rest can be manufactured with simple cast iron, steel, and aluminum. However, RICES overall are less dependent on critical minerals, especially if emissions controls are relaxed during a materials supply crunch.

往复式发动机的运行温度远低于燃气轮机，接近  $600^{\circ} \mathrm{C}$  。这大大减少了他们对高性能合金的需求。只有活塞、燃烧室和涡轮增压器中的高温部件仍需稀有的镍和钴合金，其余部分可用简单的铸铁、钢和铝制造。然而，总体而言，稻米对关键矿物的依赖较少，尤其是在材料供应紧张期间放宽排放管控时。

At current rates, reciprocating engines cost \(1,700 - 2,000/kW in all-in capital expenditure and have lead times of 15-24 months. Compared to turbines, these systems are less delayed in manufacturing; the manufacturing timeline is closer to 12-18 months. However, medium-speed RICES are considerably heavier than turbines, and installation and commissioning can take up to \(\sim 10\) months.

以目前价格计算，往复式发动机的全部资本支出成本为每千瓦1700-2000美元，交货期为15至24个月。与涡轮机相比，这些系统制造延迟更短；制造时间更接近12到18个月。然而，中速RICE比涡轮机重得多，安装和调试可能耗时长达~10个月。

High-speed engines can be much faster to deploy. For example, at the initial Colossus 1 deployment, xAI leveraged 34 VoltaGrid truck-mounted systems, incorporating high-speed engines from Jembacher. High-speed engines, in particular, are popular with energy procurement vendors (described later). Their wide availability and small unit size offer faster time-to-power. We show below a VoltaGrid 50MW deployment in San Antonio, with twenty Jembacher J620 (rated 3.36kW per unit).

高速发动机的部署速度要快得多。例如，在最初部署Colossus1时，xAI利用了34套VoltaGrid卡车安装系统，采用了Jembacher的高速发动机。尤其是高速发动机，在能源采购供应商中非常受欢迎（后文将详细说明）。其广泛供应和小型单元尺寸使供电时间更快。下面展示了圣安东尼奥的VoltaGrid50MW部署，配备20台Jembacher J620（每台额定功率3.36千瓦）。

![](images/1b316ba6583f81be3e6265c93ef7baf98a70f76fd4d57e360a4686e1563f14a6.jpg)

![](images/19c6fee7ea5bcda62a5e5913c480ff75244581cfad6040abf75839bf313918de.jpg)

Source: Voltagrid

来源：Voltagrid

The tradeoff is scale: to build a 2 GW onsite gas system with 5 MW engines, you need 500 units! That has major operational consequences. If each engine needs minor servicing every 2,000 hours, the maintenance staff would perform more than 2,000 services per year, almost 40 per week. These costs are more predictable than turbine overhauls (which can involve swapping entire cores), but they add up, especially for fleets with many small units. Space and spares inventories grow similarly, although vertical stacking of small generators can mitigate land use, a trick not available for medium-speed engines.

权衡在于规模：要建设一个2GW的现场燃气系统和5兆瓦发动机，你需要500台机组！这会带来重大的作影响。如果每台发动机每2000小时需要进行小规模维护，维护人员每年将进行超过2000次维护，每周近40次。这些成本比涡轮大修（可能需要更换整个核心）更可预测，但对于拥有大量小型单位的舰队来说，成本会累积起来。空间和备件库存也类似增长，尽管垂直堆放小型发电机可以减少土地使用，而中速机车则无法实现这一技巧。

# Fuel cells and Bloom Energy's ascent 燃料电池与Bloom Energy的崛起

A fairly niche solution is now taking an increasingly large share of the pie: fuel cells. Often associated with hydrogen, Bloom Energy's SOFC fuel cells can run on natural gas too and are pitched as baseload generation. We first called out Bloom Energy as a big winner in last 2024 in the datacenter model. Since then the orders have skyrocketed.

一个相当小众的解决方案现在占据了越来越大的市场份额：燃料电池。Bloom Energy的SOFC燃料电池通常与氢气相关，也可以使用天然气，并被定位为基载发电。我们最早在2024年就将Bloom Energy评为数据中心模式的大赢家。从那以后订单激增。

![](images/af5df242cfca4857b0623bb25102dbb55c5aa90c41e30ad2037c5b6bb21edae8.jpg)

![](images/b634f720b61e95ef1fbd428d8dd0af4a0c0af9c2c365f78acb51883f8faacc47.jpg)  
Source: Power Engineering

# 来源：动力工程

Bloom's "Energy Server" is made up multiple  $\sim 1\mathrm{kW}$  stacks, assembled into  $\sim 65\mathrm{kW}$  modules, and packaged into a  $325\mathrm{kW}$  power generator. To date, the largest operational SOFC-based power plants are in the tens of MW, mostly in the US and Korea.

Bloom的“能量服务器”由多个~1kW的堆栈组成，组装成~65kW的模块，并封装在一个325kW的发电机中。迄今为止，最大的SOFC核电厂规模达数十兆瓦，主要分布在美国和韩国。

# Bloom Energy Server Architecture

![](images/64f03351fc74f705d4027a67116c46e3582ea982b2d78f6d8168832757f70842.jpg)

# 1. How it Works

Solid oxide fuel cells convert fuel into electricity without combustion.

![](images/962f6804fb6f508ede69ecb6c08b60a0ebb98920f06d9382170535526caf46ae.jpg)

![](images/c517f78bf0a57a49bc0c731e2447f86db4ff86dca6504030dca11c3d226b8d08.jpg)  
Source: Bloom Energy

来源：Bloom Energy

The way they generate energy is very different from that of traditional generators. There is no combustion process. Instead, oxygen is electrochemically reduced to oxide ions, which flows through a ceramic electrolyte. At the other end of the fuel cell, these ions combine with hydrogen atoms stripped from methane natural gas. This combination releases water, CO2, and electricity.

它们的发电方式与传统发电机非常不同。没有燃烧过程。相反，氧气通过电化学还原为氧化物离子，通过陶瓷电解质流动。在燃料电池的另一端，这些离子与从甲烷天然气中提取的氢原子结合。这种组合释放水、二氧化碳和电力。

![](images/ab651b17c4664252cc45b8790cd893317e9047709125084d828afd967419aa5b.jpg)

This fundamental difference provides Bloom's fuel cells with a key advantage: they do NOT generate material air pollution, besides CO2. The permitting at the EPA level is significantly smoother and easier than that of combustion generators. That's why we often see them in population centers, such as near offices.

这一根本性差异为布鲁姆燃料电池带来了一个关键优势：它们不产生物质空气污染，除了二氧化碳。EPA级别的许可流程比燃烧发生器要顺畅且容易得多。这就是为什么我们经常在人口密集区，比如办公室附近看到它们。

Bloom's killer feature is the speed of deployment. It barely requires precast pads and a simple installation of modules. Once factoring-in the electrical work, installation & commissioning can be done in a matter of weeks, matching the speed of aeroderivatives and high-speed RICE.

Bloom的杀手锏是部署速度。它几乎不需要预制垫和简单的模块安装。一旦考虑电气工作，安装和调试可在数周内完成，速度可媲美航空衍生剂和高速RICE发动机。

In the AI era where speed is the moat, that advantage alone is enough to place Bloom on the map.

在速度是护城河的AI时代，仅凭这一点优势就足以让布鲁姆声名鹊起。

![](images/91268c20090d0c75a85c7574dd44e7715883c8811a0beaf8d3a0d4ae271b1d47.jpg)

![](images/4b7e92c10d3b9e3e6feb347635022d2fc9cf32cd7557cd756ce310beee5b8519.jpg)

![](images/5fd0ebef79cc0300e36dec8a029c606c37d801a6b8f3f56894269be2815d25c2.jpg)

Bloom's main challenge is cost. Fuel cell efficiency is quite good, with an equivalent heat rate of 6,000-7,000 BTU/kWh, which is on-par with CCGTs. However, the costs for fuel cell systems are notably higher than turbines or RICE systems, at a capex cost between  $3,000-$ 4,000/kW. Bloom does not advertise ramp rates, suggesting these units are too slow to function as peakers or emergency backup.

布鲁姆面临的主要挑战是成本。燃料电池效率相当不错，等效热量为6,000-7,000 BTU/kWh，与CCGT相当。然而，燃料电池系统的成本明显高于涡轮机或RICE系统，资本支出在每千瓦3000至4000美元之间。Bloom不宣传爬坡速率，暗示这些设备速度太慢，无法作为峰值或紧急备用。

Maintenance has historically also been notably higher than other solutions. Individual fuel cell stacks last roughly 5-6 years, then must be replaced and refurbished. This percell replacement makes up  $\sim 65\%$  of service costs, although specific numbers are kept close to vest. Bloom discloses little about its materials beyond the use of ceramics in the cell core, but claim that their fuel cells have no critical mineral dependence on China or other contested regions.

维护费历来也明显高于其他方案。单个燃料电池组大约可以使用5-6年，之后必须更换和翻新。这种每单元更换占服务成本的\~ $65\%$ ，尽管具体数字会保密。Bloom几乎不透露其材料，除了电池芯中使用陶瓷，但声称其燃料电池对中国或其他有争议地区的矿产依赖性不强。

![](images/2e2415527619ff68188fb0446b809d87c86c22e544a33b1df59e7374e16adaf4.jpg)  
SERVICE OFFERING OVERVIEW

![](images/273e2bad10fe7fd56172c9b23a882d0d684865744716bdcab9ede3f79159c736.jpg)

Source: Bloom Energy

来源：Bloom Energy

We provide TCO estimates for Bloom fuel cells behind the paywall.

我们在付费墙后提供Bloom燃料电池的总使用成本估算。

# Heavy-duty gas turbines: the future of BYOG?

# 重型燃气轮机：BYOG的未来？

Before ChatGPT, only utilities and independent power producers (IPPs) had any reason to buy a gas turbine larger than 250 MW, because turbines above that threshold are simply too large to use for most industrial applications. As explained above, speed of deployment is an issue, however, we're increasingly seeing developers provide "bridge power" via smaller aeroderivatives/RICE then shift them as backup/ redundancy once the big CCGT is operational.

在ChatGPT出现之前，只有公用事业公司和独立发电商（IPP）有理由购买超过250兆瓦的燃气轮机，因为超过这个阈值的涡轮机体积太大，无法用于大多数工业应用。如上所述，部署速度是个问题，但我们越来越多地看到开发者通过较小的航空衍生物/RICE提供“桥梁动力”，然后在大型CCGT投入运行后将其作为备份/冗余转移。

Large turbines are grouped into classes based on combustion (turbine inlet) temperature and technology stack:

大型涡轮机根据燃烧（涡轮入口）、温度和技术堆栈分为不同类别：

E-Class and F-Class - Older, lower-temperature, lower-efficiency designs. Some F-class units are still sold, usually into developing markets, because they offer decent efficiency at lower capex. The line between "industrial" turbines and small E/F-class frames is fuzzy, with the below famous models straddling that boundary:

E级和F级——较老、温度更低、效率较低的设计。部分F级机组仍被销售，通常面向发展中国家，因为它们在较低资本支出下提供了不错的效率。“工业”涡轮机与小型E/F级

# 车架之间的界限模糊，以下著名型号正处于这一界限之上：

GE Vernova 6B

# 通用电气维诺瓦6B

GE Vernova 7E

# 通用电气维诺瓦7E

Siemens Energy SGT6-2000E

# 西门子能源SGT6-2000E

H-Class and equivalents – Modern, high-temperature designs. These run firing temperatures comparable to modern aeros and jet engines, but with roughly 10x the per-unit power. The most prominent examples are:

# H级及同等车型——现代高温设计。这些发动机的燃烧温度可与现代空气动力学和喷气发动机相当，但单位功率大约是其10倍。最著名的例子有：

GE Vernova HA series (e.g., HA.02)

GE Vernova HA 系列 (例如 HA.02)

Siemens Energy H/HL

# 西门子能源H/HL

- Mitsubishi Heavy Industries J series (e.g., H510J)  
- More recently, Korean firm Doosan Enerbility has started production of a new H-class turbine, the DGT6. It's rare to see new entrants in a decade-old market, but Doosan has deep experience in steam turbine production and a track record of building Mitsubishi-designed F-class turbines.

As shown below, these systems are both very large and heavy. The installation and commissioning process can take a while.

![](images/6bd54cc3994a4d0f10a011b4df5ac032d3dd7110120dd66890a1b7231075dc3c.jpg)

![](images/1d94f27170de8cdc5c2497125ada3231346bb06b66d13b59337ff7de0e03c20f.jpg)  
A view of the Three Rivers CCGT in Grundy County, IL. Satellite Image. 伊利诺伊州格伦迪县三河CCGT的视角。卫星图像。

# Combined-Cycle Gas Turbines (CCGTs) 联合循环燃气轮机 (CCGT)

Combined-cycle gas turbines (CCGTs) exploit the fact that simple-cycle exhaust is still very hot, hot enough to boil water into steam. Routing exhaust through a heat recovery steam generator (HRSG) produces steam for a separate steam turbine and generator. The result is a second round of power from the same fuel. By turning one turbine's trash into another turbine's treasure, CCGTs can run  $50 - 80\%$  more efficiently than a simple-cycle turbine.

联合循环燃气轮机（CCGT）利用了简单循环排气仍然非常高温的特性，热到足以将水煮成蒸汽。通过热回收蒸汽发生器（HRSG）将废气引流，为独立的蒸汽轮机和发电机产生蒸汽。结果是同样燃料的第二轮动力。通过将一个涡轮机的垃圾变成另一个涡轮机的宝藏，CCGT的运行效率比简单循环涡轮高出  $50\%$  到  $80\%$  。

![](images/be669b36355a5b67b8fbe2a8b541da0816a975d0f1045f3e50207a30edb1f595.jpg)

The CCGTs most vaunted for large loads are heavy-duty CCGTs, which can reach gigawatt-scale outputs. However, even small aeroderivative or industrial gas turbines can be sold with an integrated steam turbine, which can dramatically increase power output with near-identical fuel inputs. Common configurations are:

最受推崇用于大负载的CCGT是重型CCGT，其输出功率可达吉瓦级。然而，即使是小型的航空衍生品或工业燃气轮机，也可以集成蒸汽轮机，在几乎相同的燃料输入条件下，能够显著提升功率输出。常见的配置有：

- 1x1 - One gas turbine feeding one steam turbine  
1x1 - 一台燃气轮机为一台蒸汽轮机供电  
- 2x1 - Two gas turbines feeding one steam turbine  
2x1 - 两台燃气轮机为一台蒸汽轮机供电

In theory, more gas turbines can feed a single steam turbine but returns diminish. The primary drawback of a CCGT system is the ramp rate: the addition of the steam turbine slows the time from cold start to full output to 30 minutes or more.

理论上，更多的燃气轮机可以为单台蒸汽轮机供电，但回馈会减少。CCGT系统的主要缺点是坡度：蒸汽轮机的加入会将冷启动到满输出的时间缩短到30分钟甚至更久。

The other major drawback is the lead time. Installation & commissioning is even longer than for a simple cycle deployment.

另一个主要缺点是交货时间。安装和调试比简单周期部署更长。

# From equipment to execution: deployment, challenges, economics from设备到执行：部署、挑战、经济性

Understanding the equipment landscape is necessary but not sufficient. The real complexity in onsite gas isn't choosing between an LM2500 and a Jenbacher J624—it's figuring out how to configure, deploy, and operate these systems to meet datacenter uptime requirements.

了解设备环境是必要的，但还不够。现场燃气的真正复杂之处不在于在LM2500和Jenbacher J624之间做出选择，而是如何配置、部署和作这些系统以满足数据中心的正常运行时间要求。

The electric grid is a marvel of systems engineering: thousands of generators,

hundreds of transmission lines, and sophisticated market mechanisms that together deliver  $99.93\%$  average uptime. When you go off-grid, you're taking on that complexity yourself—with a single plant that has to match grid-level reliability. Redundancy and uptime are the key reason why onsite gas power costs are, in most cases, structurally much more expensive than power delivered by the grid.

电网是系统工程的奇迹：数干台发电机、数百条输电线路和复杂的市场机制，共同实现了99.93%的平均运行时间。当你离网时，你自己承担了这些复杂性——只有一座电厂必须达到电网级别的可靠性。冗余性和运行时间是现场燃气发电成本在结构上远高于电网供电的关键原因。

The next section examines how leading deployments are solving this challenge, and what it means for equipment selection.

下一节将探讨领先部署如何解决这一挑战，以及这对设备选择意味着什么。

# Crusoe and xAI: bridge power deployment《克鲁索》与《xAI》：桥梁力量部署

One of the most popular onsite gas strategies so far has been "bridge power". The datacenter campuses have an active discussion with the grid to get electrical service, but begin operations before via onsite power.

迄今为止，最受欢迎的现场燃气策略之一是“桥梁动力”。数据中心园区与电网积极讨论争取电力服务，但先通过现场供电开始运行。

Bridge power clears electricity as a bottleneck to operation, allowing a datacenter to start training models or generating revenue several months earlier. This speedup is significant! AI cloud revenue can net $10-12M per MW annually, meaning that getting 200 MW of datacenter powered and online even six months earlier can net $1-1.2 billion in revenue.

桥接电力消除了电力作为运行瓶颈的缺口，使数据中心能够提前几个月开始训练模型或产生收入。这种加速非常重要！AI云收入每年可净化1000万至1200万美元，这意味着提前六个月让200兆瓦的数据中心供电并上线，可净赚10亿至12亿美元的收入。

Bridge power brings two advantages:

# 桥梁动力有两个优势：

1. The uptime requirements can be matched to the workload. For example, in Abilene TX and Memphis TN, both xAI and Crusoe/OpenAI are deploying large training clusters. Training jobs don't need particularly elevated uptime, given the inherent unreliability of large GPU clusters. As such, "overbuilding" the power plant for redundancy can be avoided. Once a grid connection is secured, the campus can be more fungible and also used for inference.

运行时间的要求可以根据工作负载进行匹配。例如，在德克萨斯州阿比林和田纳西州孟菲斯，xAI和Crusoe/OpenAI都在部署大型训练集群。鉴于大型GPU集群固有的不可靠性，培训工作并不需要特别高的运行时间。因此，可以避免为冗余而“过度建设”电厂。一旦网格连接得到保障，校园可以更加可替代，也可用于推断。

2. Favorable economics via removal of diesel generator backup. In both Memphis and Abilene, the absence of backup reduces datacenter capex/MW. Once a grid connection is secured, the turbines can act as backup – as such, fast ramp-rate systems are preferred, e.g. aeroderivatives.

通过移除柴油发电机备份带来有利经济效益。在孟菲斯和阿比林，缺乏备份会降低数据中心的资本支出/MW。一旦电网连接稳固，涡轮机可作为备用——因此优先采用快速爬行速率系统，例如空气衍生物。

To ensure reasonable uptime, xAI paired the turbines with MegaPacks. That also enables to smooth out load fluctuations – an issue we'll discuss below.

为了确保合理的运行时间，xAI将涡轮机与MegaPacks结合使用。这也有助于平滑负载波动——这是我们下文将讨论的问题。

![](images/45e476855a266b5444f24b1e3245118eab5d16e05fdb3f7cdba0a2877d8d9c53.jpg)  
Satellite image over xAI Memphis  
通过xAI孟菲斯卫星图像

Staying Off-Grid Forever: redundancy challenges, Energy-as-a-Service

永远离网：冗余挑战，能源即服务

Many generator vendors suggest that datacenter owners should never bother interconnecting with the broader electric grid; instead, they argue that their datacenter customers should stay off-grid forever. Firms like VoltaGrid offer a full "Energy-as-a-Service" package managing all aspects of electric service:

许多发电机厂商建议数据中心业主永远不应与更广泛的电网互联;相反，他们主张数据中心客户应永远离网。像VoltaGrid这样的公司提供完整的“能源即服务”套餐，管理电力服务的各个方面：

Electric energy - MW of capacity and MWh of energy

电能——容量的兆瓦数和电量的兆瓦时

- Power quality - Voltage and frequency tolerances

功率质量——电压和频率公差

- Reliability - Targeted "nines" of uptime

可靠性——目标“九小时”正常运行时间

- Time-to-power - Months from contract to operation

投电时间——从合同到运营的月份

They typically sign long-term PPAs with customers who pay for electric service – the EaaS vendors essentially acts as a utility. They procure equipment, design the deployment, sometimes assemble the BoM, and maintain & operate the power plant.

他们通常与支付电力服务费用的客户签订长期PPA——EaaS供应商本质上充当公用事业公司的角色。他们采购设备，设计部署，有时组装BoM，并维护和运营发电厂。

A key challenge when deploying off-grid generation is managing redundancy. For example, the 1.4GW Vantage DC campus in Shackelford County, TX will deploy 2.3GW of VoltaGrid systems. These systems being small facilitates redundancy – but if you were to deploy onsite power with large heavy duty turbines, redundancy might be too simply have two power plants, if not more.

部署离网发电时的一个关键挑战是管理冗余。例如，位于德克萨斯州沙克尔福德县的1.4GWVantage DC园区将部署2.3GW的VoltaGrid系统。这些系统体积小便于冗余——但如果你要用大型重型涡轮机部署现场电力，冗余可能就是拥有两个甚至更多发电厂。

Generation vendors will suggest at minimum an N+1 configuration, if not an N+1+1 configuration. An N+1 configuration maintains full generation capacity even if one generator unexpectedly shuts down, whereas an N+1+1 configuration enables this flexibility while also keeping another generator on standby to enable maintenance cycles. It's the equivalent of driving a car with a spare tire and a tire repair kit. Note that N+1 or N+1+1 does not necessarily refer to a literal count of generators, given that datacenter loads are typically much larger than individual onsite gas generators. For example, consider a datacenter with an all-in (IT + non-IT) power demand of 200 MW:

发电厂商至少建议采用  $\mathrm{N} + 1$  配置，甚至  $\mathrm{N} + 1 + 1$  配置。  $\mathrm{N} + 1$  配置即使一台发电机意外停机，也能保持全发电能力;而  $\mathrm{N} + 1 + 1$  配置则在保持另一台发电机待命以实现维护周期的同时，实现这种灵活性。这相当于开车时带着备胎和轮胎修理包。注意，  $\mathrm{N} + 1$  或  $\mathrm{N} + 1 + 1$  不一定指发电机的字面数量，因为数据中心负载通常远大于单个现场燃气发生器。例如，考虑一个数据中心，其全输入（IT + 非 IT）电力需求为200兆瓦：

# Example 1: 11-MW RICES

# 示例1: 11兆瓦稻米

- Generation fleet:  $26 \times 11$  MW RICE units

发电车队： $26 \times 11$  兆瓦RICE机组

Total capacity: 286 MW

总装机容量：286兆瓦

Under normal operation:

# 在正常作下:

23 engines run at  $\sim 80\%$  load to produce  $200+$  MW.

23台发动机以\~80%负载运行，产生200+ MW的电力。

- One generator failure: 22 engines ramp modestly to  $\sim 82\%$  load.

1台发电机故障：22台发动机负载缓升至\~82%。

- 3 spare engines remain for maintenance or as cold standby.

剩余3台备用发动机用于维护或冷备。

Running engines below full load reduces O&M, and the extra units provide a buffer for maintenance scheduling.

# 发动机低于满载运行可减少运转和维护，额外的机组为维护安排提供了缓冲。

Nexus Datacenter is using a similar approach: they have recently applied for an air permit for a fleet of thirty Everlence 18V51/60G gas engines, each good for  $20.4\mathrm{MW}$ , for a total of  $613\mathrm{MW}$  of generation. This site will also include  $152\mathrm{MW}$  of diesel backup generation, which likely fulfills the  $\mathrm{N} + 1$  redundancy requirements for the total site.

- Nexus Datacenter也采用了类似的方法：他们最近申请了一批由三十台Everlence 18V51/60G燃气发动机组成的机队的空中许可，每台可装配20.4兆瓦，总发电量为613兆瓦。该场地还将配备152兆瓦的柴油备用发电，可能满足整个场地的N+1冗余需求。

# Example 2: 30-MW Aeroderivatives

# 示例2：30兆瓦航空衍生物

- Generation fleet:  $9 \times 30$  MW aeros

发电机队： $9 \times 30$  兆瓦aeros发动机

Total capacity: 270 MW

总装机容量：270兆瓦

Under normal operation:

# 在正常作下：

- 7 turbines run at  $\sim 95\%$  load for best efficiency.

7台涡轮机以~95%负载运行以达到最佳效率。

- One turbine failure: the 8th turbine starts, maintaining output.

一次涡轮故障：第八台涡轮启动，保持输出。

- The 9th turbine remains in reserve for maintenance.

# 第9台涡轮机仍作为备用机进行维护。

Because turbine overhauls are more disruptive than engine maintenance, some vendors offer hot-swap programs: a turbine due for major service is swapped out for a replacement core.

由于涡轮大修比发动机维护更具干扰性，一些厂商提供热插拔计划：即将进行大修的涡轮机被更换为替换核心。

In hot climates, such as the American Southwest, derating may require 10-11 aeros to maintain  $\mathrm{N} + 1 + 1$  redundancy.

在炎热气候中，如美国西南部，降额可能需要10- 11个气动装置以维持N+1+1的冗余。

Crusoe's Abilene site for Oracle and OpenAI uses a version of this setup, with a deployed fleet of ten turbines, with five GE Vernova LM2500XPRESS aeroderivative gas turbines and five Titan 350, good for 360MW of nameplate generation.

Crusoe位于阿比林的Oracle和OpenAI站点采用了该方案的版本，部署了十台涡轮队，其中五台GE Vernova LM2500XPRESS气动衍生燃气轮机和五台Titan 350，最大功率可达360兆瓦的名牌发电量。

![](images/f87d92be84814af7fe4ad16916f6db1bd854f9cc28c4a930ad1244fc4e28c5ac.jpg)

# Example 3: Meta + Williams Socrates South 示例3: Meta + 威廉姆斯·苏格拉底南

Meta and Williams are building a pair of 200 MW behind-the-meter gas plants to power Meta's New Albany Hub, which we have covered in this article: Meta's new ultra-fast "tent" datacenters in Ohio - SemiAnalysis

Meta和Williams正在建设两座200兆瓦的表后燃气电站，为Meta的新奥尔巴尼枢纽供电，我们在本文中介绍了：Meta在俄亥俄州的新超高速“帐篷”数据中心——SemiAnalysis

![](images/6253f9b7bc028cfcb4fb169efb03600675add3a132f9042997c845b44bcf32d6.jpg)  
Socrates South Satellite Image (Nov 11, 2025)  
索克拉底斯南卫星图像（2025年11月11日）

The Socrates South project is a hybrid fleet:

Socrates South项目是一个混合车队：

-  $3 \times$  Solar Titan 250 IGTs (23 MW)  
$3 \times$  太阳泰坦250IGTs (23兆瓦)  
-  $9 \times$  Solar Titan 130 IGTs (16.5 MW)  
$9 \times$  太阳泰坦 130 IGTs (16.5兆瓦)  
•  $3 \times$  Siemens SGT-400 IGTs (14.3 MW)  
$3 \times$  西门子SGT-400IGTs (14.3兆瓦)

# $15 \times$  卡特彼勒3520快速启动发动机 (3.1兆瓦)

Nameplate capacity inside the fence is 306 MW: roughly 260 MW from turbines and 46 MW from engines. Under normal conditions, a subset of IGTs runs steadily to deliver 200 MW. If one or two IGTs trip, the RICE fleet can ramp quickly to cover the gap. Additional IGTs remain available for maintenance switchover. This supports an  $\mathrm{N} + 1 + 1$  behind-the-meter design.

围栏内的名牌容量为306兆瓦：约260兆瓦来自涡轮机，46兆瓦来自发动机。在正常条件下，部分IGT稳定运行以输送200兆瓦。如果一两艘IGT发生故障，RICE舰队可以迅速跳跃以覆盖空隙。额外的IGT仍可供维护切换。这支持N+1+1的仪表后方设计。

However, this is a patchwork implementation compared to the first two examples. The turbines don't match, and the engines used are smaller, 1800-rpm high-speed gas engines. This suggests that Williams prioritized time-to-power over standardized maintenance schedules.

然而，与前两个例子相比，这只是一个拼凑式的实现。涡轮不匹配，使用的发动机是更小的1800转/分钟高速燃气发动机。这表明威廉姆斯更重视供电时间而非标准化维护计划。

# Match the grid's uptime: Overbuild, Grid-as-backup, Batteries

# 匹配电网的正常运行时间：超建、电网作为备份、电池

To match the "three nines" of uptime provided by the grid, an onsite power plant must be "overbuilt" for redundancy. This is typically the key reason for higher onsite generation power costs, relative to the grid.

为了匹配电网提供的“三九”运行时间，现场电厂必须“超建”以实现冗余。这通常是相较于电网更高的现场发电成本的主要原因。

Redundancy introduces a new headache for operators: there is a tradeoff between the size of a system and the "overbuild" ratio. While H class and F class turbines are more energy-efficient than aeros, the higher redundancy needs means than, if poorly designed, an islanded system based on heavy duty turbines can yield higher power costs than aeros. Other solutions than a simple "overbuild" must be considered, such as using smaller turbines as "backup", batteries, or even a grid connection.

冗余给操作员带来了新的难题：系统规模与“超建”比例之间存在权衡。虽然H级和F级涡轮比空气动力涡轮更节能，但更高的冗余需求意味着，如果设计不当，基于重型涡轮机的孤岛式系统可能会产生比航空发动机更高的电力成本。除了简单的“过度建设”，还必须考虑其他解决方案，比如使用较小的涡轮机作为“备用”、电池，甚至电网连接。

![](images/1b2724aaa4736157fbf939c61d135f7503e5e305c7d00674754b16007c9e79be.jpg)

To understand the overbuild ratio, we can use a practical example. In Shackelford County, TX, VoltaGrid is poweing a 1.4GW datacenter (IT capacity) with 2.3GW of Jembacher systems (64% overbuild). We can break this down in the following way:

为了理解过建比率，我们可以用一个实际例子。在德克萨斯州沙克尔福德县，VoltaGrid正在建设一个1.4GW的数据中心（IT容量），配备2.3GW的Jembacher系统（ $64\%$  超建）。我们可以这样分解：

- Peak PUE overbuild: as is typical for a grid-connected sites in Texas, there is a  $1.4 \times 1.5 \times$  over provisioning, largely related to cooling.

PUE过建峰值：在德克萨斯州，电网连接站点常见，配置过剩是1.4-1.5倍，主要与冷却有关。

- There is an additional  $10 - 17\%$  overbuild related to redundancy.

还有10-17%的超建与冗余有关。

For H/F class systems, a simple overbuild is often not the most economical path. Some operators are considering a grid connection solely for backup purposes - but that introduces interconnection timeline challenges, and complicates the site selection process (need access to high-voltage lines). A huge battery plant can also be built - as we illustrate below with xAI's Colossus 2 deployment - but that's both expensive and impractical, given 2-4hrs of typical storage duration. Lastly, a combination of different sizes of turbines and engines can be used, with H-class in combined-cycle mode operating as baseload, and IGTs/aeros/RICE as backup—but that's typically more expensive than a grid connection or a 2-4hr BESS.

对于H/F级系统，简单的过度建造往往不是最经济的方案。一些运营商考虑仅作为备用电网连接——但这会带来互联时间限制，并使选址过程复杂（需要接入高压线路）。也可以建造一个大型电池厂——正如我们在下面用xAI的Colossus 2部署展示的那样——但这既昂贵又不切实际，因为典型的存储时间只有2-4小时。最后，可以组合不同尺寸的涡轮和发动机，H级的联合循环模式作为基载运行，IGT/aeros/RICE作为备用——但

这通常比电网连接或2-4小时的BESS更昂贵。

# Managing Load Surges 管理负载浪涌

AI compute load, particularly training, is highly variable, including megawatt-scale power surges and dips on a sub-second basis. The more inertia a power system has, the better it can manage short-term power fluctuations while maintaining power frequency. If frequency deviates too far from the  $50\mathrm{Hz}$  or  $60\mathrm{Hz}$  baseline, the power fluctuations can trip breakers or cause malfunctions. All thermal generators have some inertia, because they are generating electricity with a spinning heavy object. However, a developer can increase inertia with auxiliary systems:

人工智能计算负载，尤其是训练负载，变化很大，包括兆瓦级的功率激增和下降，影响不到秒级。电力系统的惯性越大，在保持电力频率的同时，能够更好地管理短期功率波动。如果频率偏离  $50\mathrm{Hz}$  或  $60\mathrm{Hz}$  基准线太远，功率波动可能导致断路器跳闸或故障。所有热发电机都有一定的惯性，因为它们是用旋转的重物发电的。然而，显影剂可以通过辅助系统增加惯性：

- Synchronous condensers - These are essentially generators spun up as motors, with no mechanical load. Once synchronized to the grid, they consume only small losses. During sudden load changes, they absorb or supply reactive power, stabilizing voltage and adding short-duration inertia. Their energy capacity is small, so they help for seconds, not minutes.

同步冷凝器——本质上是将发电机转为电动机，没有机械负载。一旦与电网同步，它们只会消耗较小的损耗。在突然的负载变化中，它们吸收或提供无功功率，稳定电压并增加短时间惯性。它们的能量容量很小，所以只能帮助几秒钟，而不是几分钟。

![](images/28e944cc61408e7a0ba9000408bf49e9d3994b9216c45bc9b78c29a5639088f9.jpg)

![](images/ca01a306596f8eaaa25d900951999b95d8fdf7e02e7eed601bb55a85691a32b6.jpg)

Source: Baldor.com

来源：Baldor.com

- Flywheels - These add a real rotational energy buffer. A motor-generator is coupled to a large flywheel and connected between generation and load. Flywheels can inject or absorb real power (not just reactive) for 5-30 seconds, smoothing transients, generator trips, and voltage dips. Bergen, for example, packages flywheels alongside its engines via an affiliate vendor.

飞轮——它们增加了真正的旋转能量缓冲。电动发电机与大型飞轮连接，并在发电和负载之间连接。飞轮可以注入或吸收实际功率（不仅仅是无功电），持续5-30秒，平滑瞬变、发电机跳闸和电压下降。例如，Bergen通过关联供应商将飞轮与发动机一同包装。

![](images/e1831c6e797f1e08d90576107d4687b79d0334c1fbd3665cd4d0730271b52a0c.jpg)

- Battery energy storage systems (BESS) – Batteries can ramp as quickly as the load changes, providing “synthetic inertia” through high-speed control, as described in an earlier article. They excel at frequency regulation, but because inverters are current-limited, they contribute less to reactive power and fault currents than synchronous machines.

电池储能系统（BESS）——电池可以随着负载变化迅速加速，通过高速控制提供“合成惯性”，如早前文章所述。它们在频率调节方面表现出色，但由于逆变器是限流的，对无功功率和故障电流的贡献低于同步机。

VoltaGrid combines RICE fleets with synchronous condensers. Bergen Engines has sold engines with flywheels from a vendor under the same parent company. Engine manufacturer Wärtsilä has a battery energy storage vertical that they may bundle with datacenter projects. Bloom claims that their fuel cell systems don't need any equipment to manage load fluctuations. The exact system used depends a bit on local constraints and mostly on what the vendor prefers to use. xAI prefers to use Tesla's Megapacks for backup and handling load fluctuations.

VoltaGrid将RICE车队与同步冷凝器结合在一起。Bergen Engines曾在同一母公司旗下的供应商销售带飞轮发动机。发动机制造商Wärtsilä有一个电池储能垂直领域，可能会与数据中心项目捆绑销售。Bloom声称他们的燃料电池系统不需要任何设备来管理负载波动。具体使用的系统在一定程度上取决于本地限制，主要取决于供应商偏好使用什么。xAI更倾向于使用特斯拉的Megapack来备份和处理负载波动。

![](images/03e123cd8e87b830e115231c3edcad749ad2f03ea3a0887e211b311fbbb32c0a.jpg)

# Can we even build enough gas power plants to power AI?

# 我们真的能建造足够的燃气发电厂来驱动人工智能吗？

Current lead times for gas generation systems are unprecedented. Historically, gas turbine manufacturers have only taken orders on average 20 months in advance of shipment from factories, but now the Big Three of manufacturers, GE Vernova, Siemens Energy, and Mitsubishi Power, are accepting orders into 2028 and 2029, with nonrefundable reservation slots beyond that Every public manufacturer of gas systems reports rising datacenter demand, but most are responding with caution, not a full-send buildup.

目前燃气发电系统的交货时间前所未有。历史上，燃气轮机制造商平均只在工厂发货前20个月接单，但现在GE Vernova、西门子能源和三菱三大制造商正接受2028年和2029年的订单，预订名额不退还。所有公共燃气系统制造商都报告数据中心需求上升，但大多数厂商对此持谨慎态度，不是全力打造。

- GE Vernova has promised to increase production to 24 GW/year, but that only returns them to its 2007-2016 levels. They are investing in new staff in machinery, but do not intend to increase factory footprint.

GE Vernova承诺将产量提升至24 GW/年，但这仅回归到2007年至2016年的水平。他们正在投资机械新员工，但无意扩大工厂规模。

- Siemens Energy also plans to invest in production without increasing factory footprint. They are instead prioritizing price increases, leaning on service revenue, and prioritizing investments with short payback periods. They plan to scale annual capacity from  $\sim 20\mathrm{GW}$  to  $>30\mathrm{GW}$  by 2028-30.

西门子能源也计划在不扩大工厂规模的情况下投资生产。他们反而优先考虑价格上涨，依赖服务收入，优先投资回本期短。他们计划在2028-30财年将年装机容量从 $\sim 20\mathrm{GW}$  扩展到  $>30\mathrm{GW}$  。

- Mitsubishi Heavy Industries has guided to increase gas turbine & combined-cycle production by  $30 \%$ in recent earnings calls, contrary to Bloomberg reporting

about plans to double capacity by 2027.

三菱重工业在最近的财报电话会议中已建议将燃气轮机和复合循环产量增加  $30\%$  这与彭博社关于计划到2027年将产能翻倍的说法相反。

- Caterpillar plans to double engine production and  $2.5 \times$  turbine production between 2024 and 2030, but their Solar-branded turbine production averaged  $\sim 600$  MW/year between 2020–2024, with a 2022 peak production of  $1.2 \mathrm{GW}$ .

卡特彼勒计划在2024年至2030年间将发动机产量翻倍，涡轮机产量翻倍，涡轮机产量为2020年至2024年间平均每年约600兆瓦，2022年峰值产量为1.2吉瓦。

- Wärtsilä has promised only incremental expansion, preferring to "wait and see" on datacenter demand and preserve relationships with marine customers.

瓦锡兰承诺仅进行渐进式扩展，倾向于“观望”数据中心需求，并保持与海事客户的关系。

Of the major gas generation manufacturers, only Bloom Energy, Caterpillar, and newcomer Boom Supersonic have announced ambitious expansion plans. Bloom Energy has claimed they can reach 2 GW/year of production capacity by end of 2026, and Boom Supersonic plans to reach 2 GW/year by end of 2028. At first glance, few manufacturers appear fully "AGI-pilled" despite surging demand. Some of that hesitation reflects real manufacturing limits; much of it reflects PTSD from 30 years of boom-bust cycles in gas generation. Notably, the worst bottlenecks are in heavy-duty turbines. Aeros, IGTs, and RICE systems are less constrained.

在主要燃气发电制造商中，只有Bloom Energy、Caterpillar和新晋的Boom Supersonic宣布了雄心勃勃的扩张计划。Bloom Energy声称，到2026年底可实现2 GW年产能，Boom Supersonic计划在2028年底达到2 GW/年。乍一看，尽管需求激增，几乎没有制造商显得完全“AGI效应”。部分犹豫反映了制造业的真实限制;这很大程度上反映了30年来能源生产繁荣与萧条周期带来的创伤后应激障碍（PTSD）。值得注意的是，重型涡轮机中瓶颈最严重。气动系统、IGT和RICE系统则受限较少。

# The Two Boom-Bust Cycles of Gas Turbines 燃气轮机的两次繁荣与衰退周期

Since the mid-‘90s, the gas turbine industry has seen two boom-bust cycles rock the industry. The first boom, between 1997 and 2002, was driven by electric power deregulation in parts of the United States, which pulled in new companies as independent power producers, as well as (ironically enough) high expectations of electric demand growth coming from the dotcom bubble, as popularized by the Huber and Mills paper “The Internet Begins with Coal.” Large players like Calpine, Duke, Williams, and NRG placed block orders for turbines, sending GE Vernova (then GE Power) and Siemens Energy (then Siemens AG’s power segment) into lunar order volumes. GE shipped more than 60 GW of gas turbines in 2001; Siemens peaked at  $20+$

自90年代中期以来，燃气轮机行业经历了两次繁荣与萧条周期的动荡。1997年至2002年间的第一次繁荣，是由美国部分地区的电力放松管制推动的，吸引了新公司成为独立电力生产商，同时（具有讽刺意味的是）互联网泡沫带来的电力需求增长预期很高，正如Huber和Mills的论文《互联网始于煤炭》所广为人知的那样。像Calpine、Duke、Williams和NRG这样的大型企业下单，将GE Vernova（当时为GE Power）和西门子能源（当时为西门子电力公司电力部门）投入月球订单。通用电气在2001年出货了超过60吉瓦的燃气轮机；西门子在2002年达到  $20+$  GW峰值。

![](images/6522ba41c3b2e465f784e546090cb51b5129fb35205ffe9d38fe951b35e9a93e.jpg)

Annual U.S. simple-cycle gas turbine power plant capacity additions (1970-2025) megawatts  
来源：能源信息管理局  
![](images/fc0c78bb7e41cb2dcc0e775a89f7737d58be53da0b220a414a94aca6077e2985.jpg)  
Data source: U.S. Energy Information Administration, Electric Power Monthly  
Source: Energy Information Administration

The crash came fast. The dot-com bubble burst, the Enron scandal shook the power trading business, and orders dried up, leaving GE and Siemens in a manufacturing winter for the next few years. The second “boom” in the gas turbine industry was less a boom than a stabilization of orders. Between 2006 and 2016, GE averaged about 20 GW/year of turbine shipments, and Siemens about 15 GW/year. Then, between 2017 and 2022, the bottom fell out on the market, with both GE and Siemens seeing production lows under 10 GW/year.

撞击来得很快。互联网泡沫破裂，安然丑闻震撼了电力交易行业，订单枯竭，使通用电气和西门子在接下来的几年内陷入制造业寒冬。燃气轮机行业的第二次“繁荣”与其说是繁荣，不如说是订单的稳定。2006年至2016年间，GE年均约20吉瓦涡轮出货，西门子约15吉瓦。随后，在2017年至2022年间，市场陷入低谷，GE和西门子的产量均低于每年10吉瓦。

These two large companies have both institutional memory of the Y2K gas turbine boom and recent memory of generationally low sales. Notably, Mitsubishi Heavy Industries has largely escaped these boom-bust cycles. Until extremely recently, MHI has sold a fraction of the hardware of GE Vernova and Siemens Energy. It has only

become part of a “Big Three” because the larger companies have shrunk to its sales volume and other players like Alstom Energy and Westinghouse have shuttered or been acquired. This may in part explain MHI’s interest in expansion, although its supposed doubling plan has not been corroborated in earnings calls.

这两家大型公司既有对千年燃气涡轮热潮的机构记忆，也有近年来销售低迷的记忆。值得注意的是，三菱重工业基本避免了这些繁荣与萧条的周期。直到极近，MHI仅出售GE Vernova和西门子能源的硬件一小部分。它之所以成为“三大巨头”之一，是因为大型公司已减少销售额，而阿尔斯通能源和西屋电气等其他企业已关闭或被收购。这或许部分解释了MHI对扩张的兴趣，尽管其所谓的双倍计划尚未在财报电话会议中得到证实。

# Supply Chain Bottlenecks供应链瓶颈

However, within gas turbines, even a guarantee of high future demand may not push forward increased production, because of internal bottlenecks in the production and logistics of gas turbine cores.

然而，在燃气轮机内部，即使未来需求高，也可能无法推动产量增长，因为燃气轮机核心的生产和物流存在内部瓶颈。

Gas turbine blades and vanes are among the high watermarks for civilizational technological competence, requiring an insane quality of metallurgy and machining to manufacture properly.

燃气轮机叶片和叶片是文明技术能力的高标之一，需要极高的冶金和加工技术才能正确制造。

![](images/aaa22a7c41203c5f2645dd7fbb97e2a15c5d91e21f16be0cabb7f8302ad2a8ff.jpg)  
Machining a single turbine blade. Source: Reliable Turbine Services, LLC  
加工单个涡轮叶片。来源：可靠涡轮服务有限责任公司

Turbine blades and vanes are among the most demanding components modern industry makes. Manufacturing them requires extraordinary metallurgical and machining precision. As a result, Western production is concentrated in four firms:

涡轮叶片和叶片是现代工业制造的最要求高的部件之一。制造它们需要极高的冶金和加工精度。因此，西方的生产主要集中在四家公司：

- Precision Castparts Corporation (PCC)

# 精密铸件公司 (PCC)

Howmet Aerospace

# 豪梅特航空航天

- Consolidated Precision Products (CPP)

# 综合精密产品公司（CPP）

- Doncasters

These companies supply not only industrial and electrical gas turbines but also civilian and military jet engines as well. All except CPP have vertically-integrated metals supply, but they are a fraction of the size of their customers, and thus much more vulnerable to market shocks. The second gas turbine bust coincided with a COVID-driven slump in aerospace orders, meaning these companies have recently been hit quite hard. An increase in demand would require these companies not only to hire more specialized staff, but also to reckon with their supply chain for materials like yttrium, rhenium, single-crystal nickel, and cobalt. More importantly, they are likely reluctant to make these investments because they stand to lose the most if they follow an AI bubble off a cliff.

这些公司不仅供应工业和电力燃气轮机，还供应民用和军用喷气发动机。除CPP外，所有公司均采用垂直整合的金属供应，但其规模仅为客户的一小部分，因此更易受到市场冲击的影响。第二次燃气轮机崩盘恰逢新冠疫情导致的航空航天订单下滑，这意味着这些公司近期受到了相当严重的打击。需求的增加不仅要求这些公司雇佣更多专业员工，还要考虑钇、铅、单晶镍和钴等材料的供应链问题。更重要的是，他们很可能不愿意进行这些投资，因为如果他们顺着人工智能泡沫跌落悬崖，损失最大。

Additionally, heavy-duty gas turbine production is constrained by logistics. The turbine cores alone are 300-500-ton systems that need specialized barges, rail cars, and truck trailers to transport. Even after permitting, heavy-duty gas turbines need 24-30 months to build, install, and test before they are ready to run. Aftermarket OEMs can build new plants around refurbished cores, but moving and integrating those cores remains a major challenge. These constraints are less severe for aeros and IGTs, which are small enough to ship on standard containers or conventional trailers.

此外，重型燃气轮机生产受后勤限制。仅涡轮核心就有300-500吨重的系统，需要专用驳船、铁路车厢和卡车拖车来运输。即使获得许可，重型燃气轮机仍需24-30个月来建

造、安装和测试，才能准备运行。售后厂OEM可以围绕翻新核心建造新电厂，但移动和整合这些核心仍是一大挑战。对于aeros和IGT来说，这些限制较宽，因为它们体积较小，可以装在标准集装箱或传统拖车上运输。

![](images/6fe58ac6cd247564fd27baf278cc94d45cb13140e751e1b79dca1812b92bb0f1.jpg)  
Siemens SGT5-800H H-Class turbine on a self-propelled modular transport (SPMT).  
Source: Siemens China  
西门子SGT5-800H H级涡轮机搭载自走模块化运输机（SPMT）。来源：西门子中

国

# New entrants to the rescue: from jets to ships? 新加入救援的队伍：从喷气机到舰船？

As often, in times of constraints, many smart firms are exploring solutions. ProEnergy was one of the first to come with innovations. Its PE6000 program retrofits CF6-80C2 engine cores from Boeing 747 and delivers operational aeroderivative gas turbines with near-identical specs and packaging to the GE Vernova LM6000.

在压力时期，许多聪明的公司都在探索解决方案。ProEnergy是最早带来创新的机构之一。其PE6000项目改装了波音747的CF6-80C2发动机核心，并交付了与GE Vernova LM6000规格和包装几乎相同的可运行航空衍生燃气轮机。

![](images/27f43573c08e93e94c91d3b87ec06d3142282513eb225739236dc0871112475b.jpg)

![](images/eb1490698d5c311e0172a2a981b54e0b3a5b011a41c22275186994fd9aed69ea.jpg)

ProEnergy PE6000. Source: Datacenter Dynamics

ProEnergy PE6000。来源：Datacenter Dynamics

More recently, Boom Supersonic has announced the development of the Superpower aeroderivative gas turbine, based on their supersonic jet engine design. Its proposed form factor looks remarkably similar to the GE Vernova LM2500, and it operates on the same principle: a small jet engine that can fit in one shipping container (with auxiliary intake, controls, and exhaust equipment fitting in 1-2 more shipping containers). Testing for this engine is still underway, but preliminary advertised specs suggest the Superpower will produce 42 MW per unit, even at high ambient air temperatures.

最近，Boom Supersonic宣布开发基于其超音速喷气发动机设计的Superpower航空衍生燃气轮机。其拟议的外形与GE Vernova LM2500极为相似，原理相同：一台小型喷气发动机可装入一个集装箱（辅助进气口、控制装置和排气设备可装进1-2个集装箱）。该发动机的测试仍在进行中，但初步宣传规格显示，Superpower即使在高温环境下，每单位也能输出42兆瓦的功率。

![](images/2f1a1988e2eeeacfb14e065e2a51f2b565040ae97f9a692361c2c90180178b24.jpg)

Source: @bscholl, Twitter

来源：@bscholl, Twitter

The first 1.2 GW of production has already been booked for Crusoe, with a targeted 200 MW of production in 2027 and 1 GW in 2028, and 2 GW in 2029. The initial order

price suggests a hardware cost of \(1,000/kW, but that figure does not include balance of plant, shipping, or commissioning, and should not be directly compared against all-in cost figures. Boom Supersonic have vertically integrated production for blade and vane production, but rely on external vendors for metallurgy, which may remain a supply chain bottleneck.

Crusoe的首批1.2GW发电量已预订，目标为2027年200兆瓦，2028年为1GW，2029年为2GW。初始订单价格显示硬件成本为每千瓦1000美元，但该数字未包含设备、运输或调试余额，不应直接与整体成本进行比较。Boom Supersonic在刀片和叶片生产方面实现垂直整合生产，但在冶金方面依赖外部供应商，这可能仍是供应链瓶颈。

We haven't yet seen other firms jump on the retrofit wagon. However, medium-speed engines are largely manufactured by firms with a long experience building ship engines – such as Wärtsila. In fact, they are largely the same engines and can be manufactured in the same facility. When will we see old ship engines retrofitted to power datacenters?

我们还没看到其他公司加入改造潮流。然而，中速发动机主要由拥有丰富造船经验的公司制造，如Wärtsila。事实上，它们基本上是相同的发动机，并且可以在同一工厂制造。我们什么时候能看到旧舰船发动机被改装用于数据中心的动力？

Let's now turn our attention to comparing the different solutions and manufacturers. We'll also analyze the economics and TCO of onsite power generation, and compare it to the electric grid in the US.

现在让我们把注意力转向比较不同的解决方案和制造商。我们还将分析现场发电的经济性和总成本，并将其与美国电网进行比较。

# Onsite gas TCO analysis and leading manufacturers

# 现场燃气TCO分析及主要制造商

The cost of ownership for generation resources can roughly be split into $/kW for capital expenditure and $/MWh for operating expenditure, with upfront fixed costs for permitting:

发电资源的拥有成本大致可分为资本支出的每千瓦美元和运营支出的每兆瓦时美元，许可的前期固定成本如下：

<table><tr><td colspan="2">Generation Type</td><td colspan="2">IGT</td><td colspan="2">Aero</td><td colspan="2">High-Speed RICE</td><td colspan="2">Medium-Speed RICE</td><td colspan="2">Fuel Cell</td></tr><tr><td colspan="2">Range</td><td>Low</td><td>High</td><td>Low</td><td>High</td><td>Low</td><td>High</td><td>Low</td><td>High</td><td>Low</td><td>High</td></tr><tr><td>Datacenter size</td><td>MW (IT)</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td><td>1,000</td></tr><tr><td>Peak PUE Overbuild</td><td>%</td><td>1.40</td><td>1.50</td><td>1.40</td><td>1.50</td><td>1.40</td><td>1.50</td><td>1.40</td><td>1.50</td><td>1.40</td><td>1.50</td></tr><tr><td>Redundancy Overbuild</td><td>%</td><td>120%</td><td>130%</td><td>120%</td><td>130%</td><td>110%</td><td>120%</td><td>115%</td><td>125%</td><td>105%</td><td>110%</td></tr><tr><td>Total Power Plant size</td><td>MW</td><td>1,680</td><td>1,950</td><td>1,680</td><td>1,950</td><td>1,540</td><td>1,800</td><td>1,610</td><td>1,875</td><td>1,470</td><td>1,650</td></tr><tr><td>IT Load Utilization</td><td></td><td>80%</td><td>70%</td><td>80%</td><td>70%</td><td>80%</td><td>70%</td><td>80%</td><td>70%</td><td>80%</td><td>70%</td></tr><tr><td>Avg PUE</td><td></td><td>1.25</td><td>1.35</td><td>1.25</td><td>1.35</td><td>1.25</td><td>1.35</td><td>1.25</td><td>1.35</td><td>1.25</td><td>1.35</td></tr><tr><td>Avg utilization</td><td>semianalysis</td><td>59.5%</td><td>48.5%</td><td>59.5%</td><td>48.5%</td><td>64.9%</td><td>52.5%</td><td>62.1%</td><td>50.4%</td><td>68.0%</td><td>57.3%</td></tr><tr><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>Base Generator CaPEX</td><td>$/kW</td><td>$1,600</td><td>$1,900</td><td>$1,700</td><td>$2,000</td><td>$1,800</td><td>$2,200</td><td>$1,900</td><td>$2,300</td><td>$3,000</td><td>$4,000</td></tr><tr><td>Heat Rate</td><td>BTU/kWh</td><td>8,500</td><td>10,000</td><td>8,500</td><td>9,500</td><td>7,000</td><td>8,500</td><td>7,000</td><td>8,500</td><td>6,000</td><td>7,000</td></tr><tr><td>Cost of Natural Gas</td><td>$/MMBTU</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td><td>$4.00</td></tr><tr><td>Used Life</td><td>Years</td><td>13</td><td>14</td><td>15</td><td>16</td><td>17</td><td>18</td><td>19</td><td>20</td><td>21</td><td>22</td></tr><tr><td>Weighted Average Cost of Capital</td><td>%/yr</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td><td>9%</td></tr><tr><td>Amortized Capex Per Year</td><td>$/MW-yr</td><td>$333,470</td><td>$517,406</td><td>$343,577</td><td>$520,910</td><td>$431,933</td><td>$715,471</td><td>$315,146</td><td>$472,419</td><td>$516,174</td><td>$847,659</td></tr><tr><td>Estimated O&amp;M Cost Per Year</td><td>$/MW-yr</td><td>$161,280</td><td>$259,350</td><td>$171,360</td><td>$273,000</td><td>$166,320</td><td>$277,200</td><td>$183,540</td><td>$301,875</td><td>$220,500</td><td>$396,000</td></tr><tr><td>Amortized Capex Per MWh</td><td>$/MWh</td><td>$38.07</td><td>$62.50</td><td>$39.22</td><td>$62.93</td><td>$49.31</td><td>$86.43</td><td>$35.98</td><td>$57.07</td><td>$58.92</td><td>$102.40</td></tr><tr><td>Fuel Cost</td><td>$/MWh</td><td>$34.00</td><td>$40.00</td><td>$34.00</td><td>$38.00</td><td>$28.00</td><td>$34.00</td><td>$28.00</td><td>$34.00</td><td>$24.00</td><td>$28.00</td></tr><tr><td>Maintenance Cost</td><td>$/MWh</td><td>$18.41</td><td>$31.33</td><td>$19.56</td><td>$32.98</td><td>$18.99</td><td>$33.49</td><td>$20.95</td><td>$36.47</td><td>$25.17</td><td>$47.84</td></tr><tr><td>Total Ownership Cost per MWh (Breakeven)</td><td>$/MWh</td><td>$90.48</td><td>$133.83</td><td>$92.78</td><td>$133.90</td><td>$96.29</td><td>$153.91</td><td>$84.93</td><td>$127.53</td><td>$108.10</td><td>$178.23</td></tr></table>

Source: SemiAnalysis  
来源：SemiAnalysis

Note that Bloom fuel cells have a functional service life of 5-6 years. The useful life figure attached reflects a 15-year service agreement, in which end-of-life cells are replaced through the service lifetime. For this reason, we also estimate higher annual maintenance costs.

请注意，布鲁姆燃料电池的功能使用寿命为5-6年。附上的使用寿命数据反映了一份为期15年的服务协议，该协议中报废电池在服役期间被更换。因此，我们也估算了较高的年度维护成本。

Different projects account for capital differently. A pure merchant power plant must recover capex via energy sales and capacity payments. Some onsite systems, though, are better compared to "powered land." In many datacenter hotspots, plots are priced less by acreage and more by the amount of pre-approved electric service and time-to-power. In extreme cases, powered land with  $< 18$ -month time-to-power is so exorbitantly priced that it's cheaper to buy unpowered land and build onsite generation instead.

不同项目对资本的解释不同。纯商业电厂必须通过能源销售和装能付款回收资本支出。不过，有些现场系统比“有电的土地”更好。在许多数据中心热点，地块的定价更多是按预先批准的电力服务数量和通电时间来定价，而非按面积计价。在极端情况下，有动力的土地  $< 18$ -month time-to-power is so exorbitantly priced that it's cheaper to buy unpowered land and build onsite generation instead.

These TCO estimates assume a doubly-redundant "overbuild." The first overbuild factor is for PUE, converting IT load into all-in datacenter load. Our estimate assumes a PUE of 1.4. The second overbuild factor is for the  $N + 1 + 1$  redundancy mentioned above, so that the onsite power system can maintain  $99.9\%$  reliability while also allowing for maintenance cycles. Utility grid operators also stack redundancy factors when assessing how many generators need to be on the grid: first, they add a reserve margin to grid-wide generation need, then they derate all generators on their system with an Effective Load Carrying Capacity (ELCC).

这些总成本估算假设了双重冗余的“超建”。第一个超建因素是PUE，将IT负载转化为数据中心的全部负载。我们的估计假设PUE为1.4。第二个超建系数是上述N+1+1冗余，使现场电力系统能够保持99.9%的可靠性，同时允许维护周期。公用事业电网运营商在评估需要在电网上安装多少发电机时，还会叠加冗余率：首先，他们将整个电网发电需求加上储备余裕，然后用有效负荷承载能力（ELCC）降低系统中所有发电机的额定额。

This redundancy increases overall capex. However, these capex costs can also be mitigated reducing the overbuild. This can be managed through "peak shaving" (setting an artificial ceiling on power draw by reducing compute), or through a dense networking system that can shift workloads from one datacenter in a campus to another. Our attached TCO estimates assume a  $140\%$  PUE overbuild, but a well networked hyperscaler campus could get away with a  $120\%$  PUE overbuild, and a gutsy developer could reduce that margin even further.

这种冗余增加了整体资本支出。然而，这些资本支出成本也可以通过减少过度建设来缓解。这可以通过“削峰”（通过减少计算量设定人为的功耗上限）或通过密集的网络系统来管理，将工作负载从园区内的一个数据中心转移到另一个。我们附上的TCO估计假设PUE超建为  $140\%$  ，但网络良好的超大规模园区可以承受  $120\%$  的PUE超建，而有胆识的开发者甚至能进一步降低这一优势。

However, these estimates only cover the cost of installing and operating these energy resources. The cost recovery and ultimate business case of each of these systems depends on how they are deployed in the short and long term.

然而，这些估算仅涵盖了安装和运营这些能源资源的成本。这些系统的成本回收和最终商业案例取决于它们在短期和长期的部署方式。

# Retooling Onsite Generation After Interconnection 互联后现场发电的重新配置

However, bridge power is (in theory) only temporary. The decision to invest in onsite generation solutions must also consider what the assets will do when (or if) the datacenter interconnects with grid electric power, which is typically cheaper when available.

然而，桥接电源（理论上）只是暂时的。投资现场发电解决方案的决策还必须考虑资产在数据中心与电网互联时会做什么，而电网电力通常在可用时成本更低。

# Backup Power (<100 hrs) 备用电源 (<100 hrs)

Backup systems run only during emergencies, usually less than 100 hours per year. They can be expensive to operate and maintain, as long as they start reliably and ramp to full power under 10 minutes.

备用系统仅在紧急情况下运行，通常每年少于100小时。只要启动可靠并在10分钟内达到满功率，这些设备运营和维护成本可能较高。

Many datacenters already have banks of small high-speed diesel generators that serve this purpose. However, a fast-ramping aeroderivative or RICE generator can also

function as indefinite backup power, owing to their fast ramp rates. A BESS can also serve as backup power, but its effectiveness is limited by total energy storage—if a battery is designed for 4-hour storage, it will face challenges maintaining power through a 5-hour outage.

许多数据中心已经拥有一批小型高速柴油发电机，用于实现这一目的。然而，快速斜坡空气衍生物或RICE发电机也可作为无限备份电源，因其快速的斜坡速率。BESS也可以作为备用电源，但其效能受限于总储能——如果电池设计为4小时储能，5小时停电后仍需维持电力。

Reconfiguring a bridge power solution to backup power will face no administrative hurdles, although other configurations described below will allow onsite energy resources to earn extra revenue, improving their economics.

将桥梁电力解决方案重新配置为备用电源不会遇到行政障碍，尽管下文描述的其他配置将允许现场能源资源获得额外收入，从而提升其经济效益。

# Peaker Plants (100-1,000 hrs)峰值工厂 (100-1000小时)

Power demand on the electric grid fluctuates between hours and seasons. The grid is primarily sized for peak demands, but most of the time, overall electric load is far below that peak. Peaker plants and demand response resources fill the gap during rare, expensive hours—typically 100-1,000 hours per year.

电网的用电需求在工作时间和季节之间波动。电网主要针对峰值需求设计，但大多数时候，整体电力负荷远低于峰值。尖峰电厂和需求响应资源在稀有且昂贵的工时（通常每年100至1000小时）填补了这一空缺。

Unlike sudden power outages, peak events are largely predictable, because they are primarily driven by heating, air conditioning, and behind-the-meter solar generation. Typically, peak events occur on very hot late evenings, or very cold early mornings, driven by high HVAC demand and falling generation from BTM PV systems. Peak events typically require fast-responding power assets that are otherwise too expensive to run all the time. RICE generators, aeroderivative turbines, and BESS all meet this criteria.

与突发停电不同，峰值事件大多是可预测的，因为它们主要由供暖、空调和超额太阳能驱动。通常，高峰事件发生在非常炎热的深夜或非常寒冷的清晨，主要由高暖通空调需求和BTM光伏系统发电量下降推动。峰值事件通常需要快速响应的电力资源，否则成本过高无法持续运行。RICE发电机、航空衍生涡轮和BESSS都符合这些标准。

In the case of batteries, they can be configured to charge during low-cost times of the day and discharge during high-cost times of the day, especially during peak events. This appears to be how xAI uses its Megapack battery systems at their Colossus sites, in combination with the load smoothing described above.

对于电池，它们可以配置为在低成本时段充电，在高成本时段放电，尤其是在高峰期。这似乎就是xAI在其Colossus站点使用Megapack电池系统的方式，结合上述负载平滑处理。

The challenge here is administrative. Large datacenters rarely see real-time wholesale prices directly unless they use a wholesale power tariff or contract for energy directly. However, if they want to, datacenter owners can respond to peak events through:

这里的挑战在于行政层面。大型数据中心很少直接看到实时批发价格，除非他们直接使用批发电价或能源合同。然而，如果数据中心所有者愿意，可以通过以下方式应对高峰事件：

- Utility demand response programs

# 公用事业需求响应项目

- Direct engagement with grid operators like ERCOT, PJM, or MISO

# 直接与电网运营商如ERCOT、PJM或MISO合作

- Capacity markets (PJM, MISO) where resources get paid to stand by for emergencies

# 容量市场（PJM、MISO），资源获得报酬以备不时之需

ERCOT lacks a capacity market but offers scarcity pricing that rewards generation during tight periods, at the cost of greater risk for generators that need scarcity pricing to secure revenue.

# ERCOT缺乏容量市场，但提供稀缺定价，在紧张时期奖励发电，代价是需要稀缺定价以获得收入的发电者面临更大风险。

However, operating onsite gas generation or energy storage as peak assets requires integration with local electric utilities and/or grid operators. This can be used as an incentive to speed up grid interconnection, but it opens datacenter developers to additional administrative complexity. Additionally, reconfiguring an onsite gas system into a peaker plant requires the system to have good economics as a peaker plant, independent of its value to the collocated datacenter. If the local grid topography already has a glut of generation, then an onsite gas system becomes stranded once it is no longer a bridge power asset. This problem can be offloaded by locking the asset into a long-term (15-year or longer) bilateral capacity agreement, which assures the profitability of the generator asset and offloads the price risk onto the off-taker.

然而，作为尖峰资产运营现场燃气发电或储能需要与当地电力公用事业和/或电网运营商整合。这可以作为加速电网互联的激励措施，但也使数据中心开发者面临额外的管理复杂性。此外，将现场燃气系统重新配置为尖峰电厂，要求系统具有良好的经济性，这与其对共址数据中心的价值无关。如果本地电网地形已经出现发电过剩，那么当现场燃气系统不再是桥梁电力资产时，就会陷入困境。这个问题可以通过将资产锁定在长期（15年或更长）的双边产能协议中来解决，这样既保证发电商资产的盈利能力，也将价格风

险转嫁给购买方。

# Dispatchable Generation (1,000-7,000 hrs) 可调度生成 (1,000-7,000小时)

When generator vendors say "baseload generation," they sometimes mean "dispatchable generation." Once a datacenter has interconnected with the broader electric grid, it could reconfigure some or all of its generation assets to run "in front of the meter" (FTM) and sell electricity into a wholesale power market. These systems would be dispatched by grid operators based on cost to run, ramp rate, and local physical constraints, and the owners would be compensated for the electricity produced.

当发电机厂商说“基载发电”时，有时指的是“可调度发电”。一旦数据中心与更广泛的电网互联，它可以重新配置部分或全部发电资产，使其“在电表前”运行（FTM），并将电力卖给批发电力市场。这些系统由电网运营商根据运行成本、坡道速率和当地物理限制分配，业主将获得发电的报酬。

This approach would enable the continued use of slower-to-ramp generation resources like industrial gas turbines, small combined-cycle gas turbines, and gas-fed fuel cells. However, it also requires those resources to be competitive on a cost-per-energy basis against existing coal, gas, and renewable energy options. Again, this requires the onsite gas system to be configured as a profitable merchant power plant at the design stage. This is challenging, because merchant power production is a challenging business by default, much less for hyperscalers with limited experience in wholesale power.

这种方法将使得工业燃气轮机、小型联合循环燃气轮机和燃气燃料电池等慢速发电资源得以持续使用。然而，这也要求这些资源在每能源成本上与现有的煤炭、天然气和可再生能源方案具有竞争力。这同样要求现场燃气系统在设计阶段就配置为盈利的商用电厂。这很有挑战性，因为商户电力生产本身就是一项具有挑战性的行业，更不用说对于批发电力经验有限的超大规模企业来说更是如此。

More importantly, all of these onsite gas systems have relatively high costs of electricity, relative to low wholesale power costs, particularly in Texas, which has seen the most interest in onsite gas. Even the lowest-cost options assessed are unlikely to meet cost-based dispatch more than  $5\%$  of the time. Even if a developer writes off capital expenditure for their onsite gas systems, unless the datacenter is powered by an H-Class CCGT, its onsite gas system will struggle to meet the high efficiency and low maintenance costs necessary to be competitive in a wholesale power market.

更重要的是，所有这些现场燃气系统的电价相对较高，而批发电价较低，尤其是在德州，那里对现场燃气的兴趣最高。即使是最低成本的选项，也不太可能超过5%的时间满足基于成本的调度。即使开发商为其现场燃气系统抵销资本支出，除非数据中心由H级CCGT供电，否则其现场燃气系统仍难以满足在批发电力市场中保持竞争力所需的高效

率和低维护成本。

# Who are the Winners?

# 谁是获奖者?

Among manufacturers of generators, the winners are whoever can scale the fastest and fulfill the most new orders.

在发电机制造商中，赢家是扩张最快、完成新订单最多的企业。

- GE Vernova (GEV) and Siemens Energy (ENR.DE) are the big players, but they're playing it safe. There's a bidding war for their hardware, which directly increases their margins, but their orders through 2029 are booked. They won't see new revenue growth until 2030 outside of new customers paying extra money to cut in line.

GE Vernova（GEV）和西门子能源（ENR.DE）是主要参与者，但他们采取了保守策略。他们的硬件正处于竞价战，这直接提高了利润率，但订单到2029年都已经订好了。除非新客户多付钱排队，否则他们要到2030年才会看到新的收入增长。

- Mitsubishi Power (7011) is scaling faster, but they have not announced any projects for datacenters yet. However, their FT8 and FT4000 aeroderivative turbines are proven designs that could easily take market share for datacenters...if there's open capacity.

三石动力（7011）的扩展速度更快，但尚未宣布任何数据中心项目。然而，他们的FT8和FT4000航空衍生涡轮机设计已被验证，足以轻松占据数据中心市场份额……如果有空位的话。

- Doosan Enerbility (034020) is underrated. Their stock has spiked in 2025 after they shipped their first H-Class turbine, but we think there's more room to grow. As of December 2025, Doosan has signed contracts to produce 5 H-class turbines for xAI, with the first two turbines shipped by end of 2026. Doosan is already a gigawatt-scale producer of steam turbines, so they know how to scale. Any reluctance from GEV and Siemens Energy is free real estate for Doosan.

斗山能源（034020）被低估了。2025年他们首批H级涡轮机出货后库存激增，但我们认为仍有增长空间。截至2025年12月，斗山已签订合同，为xAI生产5台H级风机，首批两台将于2026年底前出货。斗山已经是吉瓦级蒸汽涡轮机生产商，所以他们懂得如何扩展。GEV和西门子能源的任何犹豫，都意味着斗山免费拥有房地产。

- Caterpillar (CAT) is scaling now, and they're among the few companies that manufacture turbines and reciprocating engines. CAT's Solar turbines are the choice for Solaris Energy, but some developers may simply buy their own.

卡特彼勒（CAT）正在扩大规模，他们是少数制造涡轮机和往复式发动机的公司之一。Cat的太阳能涡轮机是Solaris Energy的首选，但一些开发商可能会自行购买。

- Everlence (private) also manufacturers both turbines and engines, but they've remained quiet so far. They have recently signed a deal for 600 MW of engines, which suggests they have capacity for datacenters.

Everlence（私营）也生产涡轮机和发动机，但迄今保持沉默。他们最近签署了一份600兆瓦发动机的协议，这表明他们具备数据中心的容量。

- Wärtsilä and Bergen (both private) both see the opportunity and are ready to sign with datacenters. However, they both have existing relationships with shipbuilders, and these customers tend to have long memories. If they divert production away from legacy customers and towards AI, they may lose those established customers for a decade.

Wärtsilä和Bergen（均为私营）都看到了机会，准备与数据中心签约。不过，他们都与造船商有现有合作关系，这些客户往往记忆力很强。如果他们将生产从传统客户转向人工智能，可能会失去这些已有客户十年。

- Cummins (CMI), Rolls Royce (RR.LSE) and Jenbacher (private) have lots of room to scale. Cummins and Rolls Royce have not signed datacenter contracts yet, but Jenbacher has massive deals for VoltaGrid.

康明斯（CMI），劳斯莱斯（RR.LSE）和Jenbacher（私立）有很大的扩展空间。康明斯和劳斯莱斯尚未签署数据中心合同，但詹巴赫与VoltaGrid有大量合作。

- Bloom Energy (BE) is on track to scale even more. For all their issues with high capex and opex, their proposed time-to-power is by far the fastest option for datacenter customers—and for many customers, that is all that matters.

Bloom Energy（BE）正朝着进一步扩展的趋势迈进。尽管他们面临高资本支出和运营支出的问题，但他们提出的供电时间方案无疑是数据中心客户最快的选择——对许多客户来说，这才是最重要的。

# The Next Bottleneck: Supporting Construction 下一个瓶颈：支持施工

We have seen orders spike for generation manufacturers, but the turbine/engine is only the first step: onsite power also needs electrical equipment, EPCs, and gas contracts.

我们看到发电制造商的订单激增，但涡轮/发动机只是第一步：现场电力还需要电气设备、EPC和燃气合同。

- Electrical Equipment: Provide the switchgear, power distribution, protection, and power-quality hardware that connects onsite gas generators to the datacenter or facility load safely and reliably.

电气设备：提供开关设备、电力分配、保护和电力质量硬件，安全可靠地将现场燃气发生器连接到数据中心或设施负载。

○Powell Industries (POWL), Vertiv (VRT),ABB(ABB.ST)

鲍威尔工业 (POWL)、Vertiv (VRT)、ABB (ABB. ST)

- Midstream Gas: Own and operate the pipelines, processing plants, and compression infrastructure that deliver natural gas to onsite generators at the required pressure, volume, and reliability.

中游天然气：拥有并运营管道、加工厂和压缩基础设施，将天然气以所需的压力、容量和可靠性输送到现场发电商。

Energy Transfer (ET), Williams (WMB), Targa Resources (TRGP)

能源转移（ET）、威廉姆斯（WMB）、塔尔加资源（TRGP）

- Engineering, Procurement and Construction (EPCs): Design, procure, and construct turnkey onsite gas generation systems, integrating engines or turbines with electrical, gas, and civil infrastructure and delivering a commissioned facility. Most players are either private or very diversified.

工程、采购与建设（EPC）：设计、采购和建造现场交钥匙燃气发电系统，将发动机或涡轮机与电力、燃气和土建基础设施集成，并交付调试设施。大多数玩家要么是私人，要么非常多元化。

We think the closest EPC pure play is Argan (AGX), who is well-positioned to take 2027-28 contracts for CCGTs ordered in 2025-26. Build costs have risen from a normalized $1,000/kW to $2,200-$2,500/kW in recent projects. For EPCs operating under fixed contracts like AGX, RUPOs won't show the same growth because of the shift toward owner-furnished equipment (OFE). Competitive power ventures (CPVs) and Big Tech often buy key materials, such as turbines, and EPCs enter the contract to build the plant around that equipment. That gives EPCs a smaller revenue base to take a cut from, but it allows them to use less bonding capacity for the same profit. As a result, they can take on multiple projects simultaneously than if they also had to backstop the cost of expensive equipment.

我们认为最接近的EPC纯粹竞争者是Argan（AGX），他们有能力接受2027-28年度合同，购买2025-26年订购的CCGT项目。近期项目的建造成本已从标准化的每千瓦1000美元上涨至2200至2500美元。对于像AGX这样固定合同运营的EPC，由于向业主自给设备（OFE）的转变，RUPO的增长将不会达到同样的水平。竞争性电力企业（CPV）和大型科技公司通常会购买关键材料，如涡轮机，EPC则签订合同，围绕这些设备建造工厂。这让EPC的收入基础较小，但允许他们以更少的保证金能力获得相同利润。因此，他们可以同时承担多个项目，而非同时承担昂贵设备的成本。

# Discussion about this post

# 关于这篇帖子的讨论

Comments Restacks

![](images/684b71253bb006257b71cc7c6c4f1610ad921a6b38a0a4a20207028d2e876823.jpg)

Write a comment...

![](images/27ad823afbe6d223b2ca1c0c6dcdff9fec6b1dca1b917dc37e978d508cbd8b9e.jpg)

OutspokenGeek OutspokenGeek 8h Edited

Hmm ... Reading this, I get the appearance that Bloom is still underappreciated. This piece doesn't talk much about how and why Bloom can scale and no insights into the fundamentals of how they have managed to be even a player. I published a deep dive into Bloom a month ago for those who might be interested in all this and more -

嗯……读到这里，我感觉布鲁姆依然被低估。这篇文章并没有详细说明布鲁姆如何以及为什么能实现规模，也没有深入探讨他们是如何成为选手的根本原因。一个月前我发布了一篇关于Bloom的深入分析，供可能对这些内容及更多内容感兴趣的人参考——

https://outspokengeek.substack.com/p/the-implausible-bloom-of-an-energy

https://outspokengeek.substack.com/p/the-implausible-bloom-of-an-energy

LIKE (2)

![](images/7a090e04d8303aa40f8d9b3adfd7d12575699e80add70fd576e36663f30dd45a.jpg)

比如 (2)

![](images/1a42d1367de902fd77a304eb0b064cfaf681c1943b2aa8bc149643d19e25cdcd.jpg)

REPLY

![](images/1200f2ad1a90ecb27e5ce5ce65136261aad56712dfb6c10119ead4506124ba76.jpg)

SHARE

1 reply

# 1条回复

1 more comment...

还有一条评论……