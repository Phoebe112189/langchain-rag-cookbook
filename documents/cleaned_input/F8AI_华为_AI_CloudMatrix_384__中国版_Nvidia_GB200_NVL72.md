---
eid: 9447eaa6640c
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:H100
- core:B200
- core:GB200
- core:DGX
- storage:三星
- storage:HBM
- storage:HBM2
- storage:HBM2E
- packaging:台积电
- optical:LPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUlKfFDzQj2te572Q1FcfbKicDKFW14kPRt5RxrS0nkf2x5RGHWvicxb4w/0?wx_fmt=jpeg)

华为 AI CloudMatrix 384——中国版 Nvidia GB200 NVL72
=============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUMLq5gM1ZiaoWGsA5lFWCMgNukpd0M3aOWuUwhT0BBcQaJ9k0mSmBzTg/640?wx_fmt=jpeg&from=appmsg)

华为凭借其全新 AI 加速器和机架级架构，正掀起波澜。让我们来了解一下中国最新、最强大的国产解决方案——基于 Ascend 910C 打造的 CloudMatrix 384。该解决方案与 GB200 NVL72 直接竞争，并且在某些指标上比 Nvidia 的机架级解决方案更为先进。其工程优势体现在系统层面，而不仅仅是芯片层面，创新涵盖了网络、光学和软件层面。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUE0ib02TmdXSicXGGCZgfgicF1cfCQaGwk3dRmiaCFWp0pE37L3I3B6qUAw/640?wx_fmt=png&from=appmsg)

来源：华为

华为Ascend芯片对SemiAnalysis来说并不陌生，但在这个系统比微架构更重要的世界里，华为正在突破AI系统性能的极限。这其中存在着一些权衡，但考虑到出口管制和国内产量低迷，中国出口管制显然还存在更多漏洞。

虽然昇腾芯片可以在中芯国际生产，但我们注意到，这是一款全球芯片，其高带宽存储器（HBM）来自韩国，主要晶圆生产来自台积电，并由来自美国、荷兰和日本的数百亿台晶圆制造设备制造。我们深入探讨了中国国内生产的可能性，以及积极规避出口管制的可能性，以及为什么美国政府需要关注这些关键的新领域以限制中国的人工智能能力。

华为的芯片落后了一代，但其扩展解决方案可以说比英伟达和AMD目前在售的产品领先一代。那么，华为CloudMatrix 384（CM384）的规格是什么呢？

CloudMatrix 384 由 384 块 Ascend 910C 芯片组成，通过全对全拓扑结构连接。其权衡很简单：拥有五倍的 Ascend 数量，足以弥补每块 GPU 性能仅为 Nvidia Blackwell 的三分之一。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUeMJoD51Ws8jcnNqXjmU4zroWXYwpHDCu59Evjf5TEWnOt7tWOvC9GQ/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis、Nvidia、华为

完整的 CloudMatrix 系统现在可以提供300 PFLOP 的密集 BF16 计算能力，几乎是 GB200 NVL72 的两倍。凭借超过3.6 倍的总内存容量和2.1 倍的内存带宽，华为和中国现在拥有可以超越 Nvidia 的 AI 系统能力。

更重要的是，CM384 非常适合中国的优势，即国内网络生产、防止网络故障的基础设施软件，并且随着产量的进一步提高，能够扩展到更大的领域。

这里的缺点是，它需要4.1倍GB200 NVL72 的功率，每 FLOP 的功率差 2.5 倍，每 TB/s 内存带宽的功率差 1.9 倍，每 TB HBM 内存容量的功率差 1.2 倍。

在中国，权力的不足是相关的，但并不是限制因素。

中国没有电力限制，只有硅片限制

西方普遍认为人工智能受限于电力，但在中国，情况恰恰相反。过去十年，西方国家一直在将以煤炭为主的电力基础设施转型，转向更环保的天然气和可再生能源发电，并提高人均能源利用效率。而中国的情况则截然相反，随着人们生活水平的提高和持续的大量投资，中国对电力的需求巨大。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vU6oktYeKicLjSQAxXWymsoWiaEtvfTDGFaYYVrU9VAN5lM2mQiciaBOb1mg/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis数据中心模型

其中大部分电力来自煤炭，但中国也拥有最大的太阳能、水电和风电装机容量，目前在核电部署方面也处于领先地位。而美国仅维持着上世纪70年代部署的核电规模。简而言之，升级和增加美国电网的容量是徒劳的，而中国自2011年以来，也就是大约过去10年里，新增的容量相当于美国电网的容量。

如果由于相对充足的电力而不存在功率限制，那么放弃功率密度并增加扩展性（包括设计中的光学器件）是合理的。CM384 的设计甚至考虑了机架外的系统级限制，我们认为，制约中国 AI 雄心壮志的不仅仅是相对充足的电力供应。我们认为，华为的解决方案有多种持续扩展的途径。

中国能生产多少台Ascend 910C和CloudMatrix 384？

一个常见的误解是，华为的910C芯片是中国制造的。它完全在中国设计，但中国仍然严重依赖外国生产。无论是三星的高密度显存 (HBM)，台积电的晶圆，还是美国、荷兰和日本的设备，中国都严重依赖外国产业。

虽然中国最大的晶圆代工厂中芯国际确实拥有 7nm 工艺，但 Ascend 910B 和 910C 的绝大部分芯片都是采用台积电的 7nm 工艺制造的。事实上，美国政府、TechInsights 等公司已经采购了 Ascend 910B 和 910C，而且每一台都使用了台积电的芯片。华为通过另一家公司 Sophgo 购买了价值约 5 亿美元的 7nm 晶圆，从而规避了针对台积电的制裁。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUCjL2xsU9vAwuaDl2AZDIASMEwibLWzZEe7XmqQZ9bPnR5PujSdribTsg/640?wx_fmt=png&from=appmsg)

来源：SemiAnalysis数据中心模型

台积电因公然违反制裁被罚款10亿美元，仅为其利润的两倍。有传言称华为仍在通过另一家第三方公司从台积电获得晶圆，但我们无法证实此传言。

华为的HBM Access

依赖国外尖端技术是其中一部分原因，但中国对高带宽存储器 (HBM) 的依赖程度更高。由于长鑫存储 (CXMT) 距离实现合理产量还有一年时间，中国目前尚无法可靠地生产这种存储器。幸运的是，三星出手相助。作为中国最大的 HBM 供应商，华为通过三星储备了总计 1300 万个 HBM 堆栈，这些堆栈可在 HBM 禁令颁布前用于 160 万个 Ascend 910C 芯片。

此外，这种被禁的HBM仍在被重新出口到中国。HBM出口禁令专门针对HBM原始封装。只要不超过FLOPS规定，带有HBM的芯片仍然可以发货。CoAsia Electronics是三星在大中华区的HBM独家经销商，他们一直在向ASIC设计服务公司Faraday发货HBM2E，后者委托SPIL将其与廉价的16nm逻辑芯片一起“封装”。

法拉第随后将该系统封装后运往中国，这在技术上是允许的，但中国公司可以通过拆焊的方式回收 HBM。我们认为他们采用了一些技术，使得 HBM 很容易从封装中取出，例如使用非常脆弱的低温焊锡凸点，所以当我们说它是“封装”时，我们的意思可能是最宽泛的。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vU71TkiaQBZ3ClD5lPzzNicAPkH0AFvjp6pO26g5Uf5YIOlzOY3Kftuceg/640?wx_fmt=png&from=appmsg)

消息来源：CoAsia Electronics

自 2025 年这些出口管制措施生效后，CoAsia 的收入便呈爆炸式增长，这绝非巧合。

中国国内晶圆代工厂仍可实现产能提升

海外生产仍然需要，但中国国内半导体供应链能力已快速提升，且仍被低估。我们一直在对中芯国际和长鑫存储的制造能力发出警告。良率和产量仍然是问题，但问题是，随着中国GPU产能的提升，长期来看会发生什么。

中芯国际和长鑫存储均已获得价值数百亿美元的工具，并且尽管受到制裁，他们仍然从外国获得大量单一来源的化学品和材料。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUXyicm4aqpkekgEQytq7vlGxH9fr8fdITsWf8R11BicGTonvd2bTt532A/640?wx_fmt=png&from=appmsg)

资料来源：SemiAnalysis

中芯国际正在上海、深圳和北京增加先进节点产能。今年，他们的月产能将达到近5万片晶圆。由于能够持续获得外国设备，且缺乏有效的制裁和执法，他们的产能还在持续扩张。如果他们能够提高良率，就能在华为Ascend 910C封装上取得显著成果。

虽然台积电已经提供了 290 万个芯片，足以在 2024 年和 2025 年为 80 万个 Ascend 910B 和 105 万个 Ascend 910C 提供产能，但如果 HBM、晶圆制造工具、工具维修和光刻胶等化学品不能得到有效控制，中芯国际的产能有可能大幅增加。

CloudMatrix 384系统架构

接下来让我们深入了解 CloudMatrix 384 架构、扩展网络、横向扩展网络、功率预算和成本。

完整的 CloudMatrix 系统分布在 16 个机架上，其中 12 个计算机架每个包含 32 个 GPU。在这 16 个机架的中间，有 4 个机架用于纵向扩展交换机。为了扩大全球规模，华为正在跨多个机架进行纵向扩展，为此华为不得不使用光学器件。像华为这样在“全对全”的纵向扩展中实现数百个 GPU 并非易事。  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vUNYPfPEgN3GmibQtlba7Oep1D73zicULAbCdgibyLYrIzHSo8ooRUMFskg/640?wx_fmt=jpeg&from=appmsg)

资料来源：SemiAnalysis

  

与 DGX H100 NVL256“Ranger”的相似之处

早在 2022 年，Nvidia 就宣布推出 DGX H100 NVL256 “Ranger” 平台，但由于其价格过高、功耗高、可靠性低（需要大量的光收发器和两层网络），最终决定不将其投入生产。CloudMatrix Pod 需要 6,912 个 400G LPO 收发器用于网络，其中绝大多数用于扩展网络。  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJCqZnrzSB9gtJRMiahTf7vU7hshXdHHTmrK4ldYGz3ibjkMpt9Oye1niamLltIegzCTSLu8fJecqsoA/640?wx_fmt=png&from=appmsg)

资料来源：Nvidia HotChips