---
eid: bdf2d68e3474
is_stale: false
matched_chains:
- core:NVIDIA
- core:B200
- core:GB200
- storage:HBM
- storage:HBM3
- storage:HBM3E
- packaging:TSMC
- packaging:台积电
- optical:800G
- thermal:液冷
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSHEyupSAXj2btEibuy3LiaZdppEzzjBTvjMvSwiaPffWVnIo6A3zX7iaPkw/0?wx_fmt=jpeg)

AMD 的 AI 未来是机架规模的“Helios”：AMD 推进 AI 2025 的重要公告
==============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

随着人工智能硬件需求持续飙升，业内各大芯片设计公司和其他硬件供应商仍处于全力增长模式。游戏的关键不仅在于开发新产品来吸引那些希望构建大规模训练和推理集群的资金雄厚的客户，还在于跟上市场的快速增长，避免仅仅因为增长速度低于整体市场而导致市场份额落后。淘金热仍在全面展开，每个人都想分一杯羹。

作为业内第二大 GPU 供应商，AMD 凭借其 Instinct MI300X 系列 GPU 加速器，在过去几年中相对迅速地占领了 AI 市场。MI300X 并非 AMD 首次进军服务器 GPU，因为 MI300X 使用的是其 CDNA 服务器 GPU 架构的第三代产品，但 MI300X 是 AMD 首个真正全力投入大规模 AI 系统所需功能的架构，这些功能为 AMD 带来了可观的高利润销售额。

现在，凭借这一势头，AMD 计划通过其下一代 AI 服务器硬件继续提升其在 AI 市场的份额。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSVRyF5z3SdicKbV8o2M0h52bljQ1ZUKq6O6sibB63rGlyZ26MmD4qFnPw/640?wx_fmt=jpeg&from=appmsg)

在今天上午举行的“Advancing AI 2025”大会上，AMD 发布了新一代 AI 生态系统，该生态系统已成为公司全面发展的 AI 生态系统。AMD 的新架构基于其第四代 CDNA 架构 CDNA4 以及基于该架构的全新 Instinct MI350 系列加速器，旨在通过更快、更优化的 AI 工作负载加速器及其背后的独特数学原理，进一步深入 AI 市场。这款新硬件上运行着 AMD ROCm 平台的最新版本，现已升级至第 7 版，AMD 宣称其性能得到了诸多提升，并重新关注了软件的零日支持。

与此同时，随着整个行业的重点从购买单个服务器系统转向购买整个机架系统，AMD 也在组建自己的机架规模 AI 计算生态系统，通过收购 ZT Systems 等公司，AMD 已将该生态系统推向了最前沿。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSzwNnic5IyoGXyVJZXicw2pHHfFV335L2XSiadbzUt4OEIGFYia9icicib9NWg/640?wx_fmt=jpeg&from=appmsg)

通过将 Instinct MI350 加速器与 AMD 最新推出的 Pollara 400 AI NIC 和 Turin EPYC CPU 相结合，AMD 现已为客户提供基于 AMD 硬件构建整机柜所需的所有主要组件。与 AMD 的 CPU 和 GPU 计划一样，AMD 正在规划多代机架级硬件，今年的设备只是冰山一角，2026 年 Helios AI 机架将迎来更大规模的推进，该机架将搭载 AMD 的下一代技术。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSfszDkcenuEvcVmWfC0DDKfqToph0nsPKyyMciczzaSxaFrSCvYs8K1A/640?wx_fmt=jpeg&from=appmsg)

但在讨论得太远之前，让我们先来看看 AMD 今天发布的重要公告。

**AMD Instinct MI350 加速器**


------------------------------

##### **加倍投入人工智能**

首先，今天我们要介绍的是AMD Instinct MI350系列GPU加速器。这些加速器基于AMD全新的CDNA4架构，在AI领域取得了更大进展。与MI300X加速器相比，AMD的每时钟周期矩阵（张量）运算性能实际上翻了一番。由于AMD支持精度较低的FP6和FP4格式，这些新加速器的峰值吞吐量更高。在理想的加速器配置下，MI350系列的速度可达MI300X的四倍——这距离AMD首次推出MI300X仅过去了18个月，就实现了显著的增长。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSb5V5bawKPLFXq01LrJ8hKCk2U7DyGVKqYaGIALiaCfPJRdK2jBgQ9GQ/640?wx_fmt=jpeg&from=appmsg)

Instinct MI350 系列基于 AMD 的 CDNA4 架构。CDNA4 是 MI300 系列中使用的 CDNA3 架构的进一步发展，它是一种增量设计，保留了 CDNA3 的大部分基础架构，同时在其他方面进行了一些重要升级，特别注重提高 AI 工作负载的矩阵性能。

这里最大的变化是 AMD 将负责提供矩阵运算支持的矩阵引擎的吞吐量提高了一倍。因此，对于 FP16 及以下的数据类型，CDNA4 计算单元 (CU) 可以处理的矩阵运算数量是 CDNA3 计算单元的两倍。与此同时，传统矢量性能并未实现同等程度的提升，这凸显了 MI350 的晶体管预算比之前的 MI300 更多地转向了 AI 硬件。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKStRUzib7XQyktWwR5M3uyeGOLJEuDicicyu95FBd1lboWYXVaNDOHhz67Q/640?wx_fmt=jpeg&from=appmsg)

同时，CDNA4 还首次为 AMD 的加速器带来了对 FP6 和 FP4 数据类型的原生支持。FP6 和 FP4 是竞争对手 NVIDIA 的 Blackwell 架构的标志性特性之一，它们已成为 AI 推理的新目标，因为开发人员希望从这些昂贵且耗电的 GPU 中榨取每一点 TOP/FLOP 性能。此外，为了在自己的领域超越 NVIDIA，AMD 甚至增强了其架构的 FP6 性能，使其处理速度达到 FP8 的两倍，而 NVIDIA 架构的处理速度与 FP8 相同。本质上，AMD 构建了一个更好的 FP4 单元来支持 FP6，而不是重复使用 FP8 单元来支持 FP6。这会损失芯片面积，但结果是性能翻倍。

为了满足所有这些需求，MI350 系列配备了 288GB HBM3E 显存，总共 8 个堆栈。这与 MI300 上的堆栈数量相同，AMD 不仅受益于 HBM3E 更大的显存容量，还受益于其更高的带宽。总而言之，MI350 加速器提供累计 8 TB/秒的显存带宽，高于 MI300X 上的 192GB 显存和 5.3 TB/秒的带宽。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKScKeT1q7k13JsCfoibhUQPFrpJGv112YApydD68DWNs0aB8chdWibuEAA/640?wx_fmt=jpeg&from=appmsg)

虽然我们会在单独的 CDNA4 架构文章中深入探讨架构的细节，但 MI350 系列在芯片构造方式上也发生了重大变化。AMD 仍在使用 3D 混合键合芯片堆叠技术，将计算“XCD”芯片堆叠在 I/O 和内存 IOD 芯片之上。MI350 系列继续使用 8 个 XCD - 每个有 32 个 CU - 但现在它们堆叠在两个大型 IOD 之上，而 MI300X 上使用的是四个较小的 IOD。在工艺技术方面，CDNA4 XCD 使用的是台积电最新、最先进的节点 N3P。这比 NVIDIA 的 N4 硬件具有显着优势。AMD 告诉我们，完整的芯片中总共有 1850 亿个晶体管，高于 MI300 的 1530 亿个。

这一次，Instinct MI350 系列根据功耗和时钟速度被分为一对加速器 SKU。

主打 SKU 是 MI355X，专为液冷系统设计。这是性能最高的部件，FP16 峰值性能为 5 PFLOPS，时钟速度约为 2.4 GHz。

风冷版将是 MI350X，其硬件完全相同，但峰值时钟速度较低，约为 2.2 GHz（因此功耗也更低）。就 AI 性能而言，这将使 MI350X 的 FP16 峰值性能达到约 4.6 PFLOPS。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSicQC9Qicfspo52bvbhAQDY1JIcUsckKJwuNjHegAiazSsUSpreqpHuj8Q/640?wx_fmt=jpeg&from=appmsg)

否则，正如 AMD 决定根据功耗划分 SKU 所暗示的那样，这一代加速器的功耗将会非常高。MI300X 的功耗为 750 瓦，而同样采用风冷的 MI350X 专为 1000 瓦系统设计，而采用液冷的 MI355X 则能够输出 1400 瓦的功率。AMD 正在大力推广这些部件以最大限度地提高性能，但据该公司称，这正是客户想要的——通过最大限度地发挥每个处理器的性能来实现极致的扩展。与购买硬件和维护这些系统的成本相比，额外的性能值得额外的功耗。

同样值得注意的是“机架”级功耗的上升。得益于液冷提供的高密度，单个机架最多可容纳 128 个 MI355X 加速器，这意味着单个机架仅 GPU 的功耗就可能高达 180 kW。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSUW8ZbnOS5549C8Qic1NTDodhX6jiceYmZ7YkbKD6g1yd0Tb779ibnibJTw/640?wx_fmt=jpeg&from=appmsg)

归根结底，MI350 的几乎所有方面都以某种形式根植于经济效益。AMD 正寻求扩大其 AI 市场份额（尤其是以牺牲 NVIDIA 为代价），该公司不仅希望在性能上追赶甚至超越其竞争对手，还希望在价格上压倒 NVIDIA。具体价格尚未公布，但 AMD 估计，与 NIVIDA 的 GB200 平台相比，MI350 的每美元代币价值可高出 40% 以上，或每代币成本可低 30% 左右。不过，正如所有性能和成本声明一样，这仍有待观察，并且将高度依赖于工作负载。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSuzfpDmriapa08mJEGPDpG7OLIHVuFOBcMdPqvf18k8fpu4yU87qQV9g/640?wx_fmt=jpeg&from=appmsg)

据 AMD 称，Instinct MI350 加速器已开始向其合作伙伴发货。该公司预计这些合作伙伴将在今年第三季度开始提供 MI350 解决方案（包括云和硬件）。然而，该公司尚未公布该产品的量产时间表，因此目前尚不清楚 AMD 能够以多快的速度将所有客户所需的系统交付到客户手中。

**软件++：ROCm 7 发布**

**关注零日支持**


----------------------------------

与 AMD 硬件雄心相对应的软件是 ROCm 软件栈。近十年前，ROCm 软件栈诞生之初，与其竞争对手一样，主要专注于为科研提供高性能计算栈。但近期转向人工智能意味着 AMD 正致力于获得更广泛的支持，并以此构建一个开放的软件生态系统。这至今仍是他们的发展方向。由于 ROCm 软件栈的组建起步相对较晚，传统上一直是 AMD 面临的难题中较为棘手的部分，但近年来，软件业务取得了一些进展，并在软件支持和响应时间方面取得了一些重要的里程碑。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSS96icWfNvQxvRQVbsiaYjeLmu88LdwZhiazb53JCK9WoottefITBlQibug/640?wx_fmt=jpeg&from=appmsg)

今天软件方面的重磅消息是即将发布的 ROCm 7，这是软件堆栈的最新版本，高于今年早些时候的 6.4。此次重大更新引入了对 CDNA4 架构和 MI350 系列加速器的支持。此外，AMD 的软件开发人员也一直致力于提升性能、更好地支持集群规模的运营，以及构建企业级管理和 AI 生命周期功能的框架。最引人注目的是，对于那些在社交媒体上关注 AMD 核心人物的人来说，它已经为热门模型和集成方法提供了开箱即用的支持。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKStwS7vZMvPUWwdcE66VgIK3Bm0VvwM4p6yYaL0eu8gibl4PA8kib1ibyVg/640?wx_fmt=jpeg&from=appmsg)

AMD 高层表示，ROCm 7 的发布标志着公司的关键转折点，公司将从专注于追赶 NVIDIA 转向关注未来发展——尽早支持新的框架和服务。换句话说，公司将专注于尽可能提供即时支持，尤其是对广受欢迎的 Pytorch 的支持。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSfPk0yaSywUC4PxUMmHeico0LhXiaBjsmqqOxiaGaBsrc430UiaPEC5FjCw/640?wx_fmt=jpeg&from=appmsg)

这还包括 AMD 先前宣布的将 ROCm 提升到 Windows 系统一流水平的努力，从而帮助他们培养下一代 ROCm 开发者。虽然直到最近，Windows 系统下才有一些功能可用，例如 HIP 和 WSL 下的各种工具，但 AMD 将在今年第三季度开始预览 Windows 系统下的原生 Pytorch 支持以及 ONNX 运行时支持。或许最重要的是，下一个 Windows 版本将支持在 AMD 最新一代独立 (RDNA 4) 和集成 (RDNA 3) GPU 硬件上进行 ROCm 软件开发。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSZqxibiaxnLaslicdicRY2qBibdrKvf09sVlXzDwE3YEYytTqRwI5q6ebXyg/640?wx_fmt=jpeg&from=appmsg)

此外，软件性能的提升也一直备受关注，多年来，软件一直是新一代硬件总体性能提升的主要来源。例如，AMD 宣称，现有 MI300X 在 ROCm 7 下的推理和训练性能比 ROCm 6.0 快 3.8 倍以上，这全都归功于软件的改进。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSD3m0ceuMKNIoF22ZUQ1GziaXNXff0fdon09t5CggC73TTSMVriaHqvrA/640?wx_fmt=png&from=appmsg)

值得注意的是，这些是 AMD 自 ROCm 6 启动以来所做的所有软件改进的累积改进，因此这些改进并非完全归功于 ROCm 7；而是为了说明 AMD 自 2023 年底推出 MI300X 以来如何提高软件性能。AMD 的软件团队表示，他们不会阻止软件性能改进——他们会尽快部署——因此 ROCm 7 更像是一个滚动发布，而不是性能方面的一个重要里程碑。

新功能涵盖了整个堆栈的一系列功能。从分布式推理到 GEMM 调优，再到 GPU 直接访问，ROCm 7 都进行了改进，所有这些都为开发人员添加了新的工具和功能，以进一步改进他们的 ROCm 程序。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSlYMQY3KFU5BuJXrkgZiaeTJU3ic9W0KibjEatHWrLe45MQWhHOSXlEribg/640?wx_fmt=jpeg&from=appmsg)

而且，正如前面简要提到的，AMD 终于通过 ROCm Enterprise AI 更加关注企业管理需求。该运营堆栈旨在为大型企业提供实际管理和编排基于 AMD 的 AI 集群所需的工具，涵盖从配置到模型微调的所有内容。

ROCm 7 现已以预览版形式发布。最终版本预计将于今年下半年发布。

**Pensando 使生态系统更加完整**


--------------------------

虽然严格来说，AMD 今天并非宣布或推出新产品，但 AMD 也利用今天主题演讲的部分时间介绍了他们的网络技术，并重点介绍了最近发布的 Pollara 400 AI NIC。Pollara 400 AI NIC 是 AMD 之前收购的 Pensando 部门的产品，也是 AMD 收购后推出的首款 NIC，也是构建完整 AMD 硬件生态系统的重要基石。通过提供 AMD CPU、AMD 加速器以及现在适用的高性能 NIC，AMD 的合作伙伴可以构建基于 AMD 的整机系统。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSoKN8ibia4WBnKJQTEa4vX7LGPczBvpzE09DBIbOn6icQicyZ0esDyTlFHA/640?wx_fmt=jpeg&from=appmsg)

顾名思义，Pollara 400 AI NIC 是一款 400G 以太网卡。Pollara 400 的中央控制器基于台积电 N4 工艺打造，旨在用作高度可编程的 P4 NIC，用于扩展 AMD 计算集群，使 AMD 的系统规模从 8 路（目前的扩展极限）扩展到客户所需的规模。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSO8mmiarUXZ9WSJv5uRjfjIYqV0o1QGzgCkm1Vtsyj2kCLNA2MQaZYxw/640?wx_fmt=jpeg&from=appmsg)

值得注意的是，这也是首款支持超级以太网联盟 (UEC) 的 AI NIC，AMD 是该联盟推动下一代以太网发展的指导成员之一。UEC 仍处于早期阶段，AMD 也只是众多参与者之一，但该公司已稳稳地搭上下一代以太网的快车，以提供当前以太网技术无法提供的横向扩展功能和性能。

**AMD MI400 将引领向机架式系统的转变**


------------------------------

最后，但同样重要的一点是AMD全面转向机架级解决方案的问题。随着大客户越来越多地按整机架（包括网络硬件）而非单个服务器购买系统，AMD希望通过提供机架级系统来满足客户（以及竞争对手NVIDIA）的需求。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSzwNnic5IyoGXyVJZXicw2pHHfFV335L2XSiadbzUt4OEIGFYia9icicib9NWg/640?wx_fmt=jpeg&from=appmsg)

如今，AMD 的方案是 MI350 + Turin 第五代 EPYC + Pollara 400。这是 AMD 首次推出以太网产品，可与其 CPU 和 GPU 搭配使用的此类系统。然而，最大的目标在于能够真正纵向扩展（而非横向扩展）到整个机架的机架级系统，而这正是 AMD 为其 GPU 和机架级系统制定一系列全新路线图的初衷。正如我们在其他 AI 供应商那里看到的那样，漫长的硬件周期和所需的巨额投资意味着硬件供应商开始公开未来几年的计划，而 AMD 正是其中之一。

首先，我们来谈谈 GPU 方面的问题。AMD 此前曾发布过 2026 年 MI400 的 GPU 路线图，称其为真正的下一代 GPU 架构，但几乎没有透露任何细节。现在距离 MI400 的发布只有一年左右的时间了，AMD 首次概述了其未来加速器的一些功能和性能目标。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSBvVlaxWEIyicwxBjoqT9fibHCuCdYwE0Y6wsRGFKuazJzNiclkxtWdvCA/640?wx_fmt=jpeg&from=appmsg)

MI400 的性能目标为每秒 20 PFLOPS 的 FP8 运算能力，预计将在低精度下将 MI355X 的 AI 性能提升一倍。MI400 将搭载 432GB 的下一代 HBM4 显存，AMD 宣称其显存带宽将实现真正的代际跃升，达到每秒 19.6 TB，是 MI355X 的两倍多。根据我们目前对 HBM4 的了解，这些数据暗示单个加速器上将有 12 个内存堆栈，但这仍有待确认。AMD 此前尚未公布该芯片的底层架构，但在之前的路线图中，它被描述为“CDNA Next”。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSCK1ouxMcibicZbSKoDGQcGPTL1vjB8SS3Fpe5hIaabRUoqJzD4JWTrlQ/640?wx_fmt=jpeg&from=appmsg)

除了计算性能之外，今天另一个值得关注的消息是，MI400 将支持 Ultra Accelerator Link，这是开发扩展架构的开放行业标准。如果一切按计划进行，UAL 将为 AMD 提供 MI350 系列目前所缺乏的扩展带宽和灵活性，使 AMD 能够在扩展配置中从 8 个 GPU 扩展到高达 1024 个 GPU。

反过来，MI400 将成为 AMD 下一代机架式系统 Helios 的核心。Helios 结合了 MI400、第六代 EPYC “Venice” 和 “Vulcano” 网卡，旨在成为 AMD 针对 NVIDIA 等厂商当前（以及未来）机架式系统推出的有力竞争者。鉴于 NVIDIA 已在其产品路线图中展现出一定实力，AMD 认为，搭载 72 颗 GPU 的 Helios 机架式系统将能够在 AI 性能上匹敌 NVIDIA 的下一代 Vera Rubin 机架式系统，同时在内存容量、内存带宽甚至横向扩展网络带宽方面均胜出。简而言之，AMD 希望在 GPU 和机架层面都占据性能领先地位。

> _Venice 是指基于 Zen 6 架构、台积电 N2 芯片打造的 EPYC CPU。几周前，AMD 刚刚与台积电合作展示了一款该芯片的晶圆，展示了其正在开发的首款 N2 芯片。我们预计 Venice 将于 2026 年上半年上市。_
> 
> _Vulcano 是一款 800G 网络解决方案，基于 TSMC N3 构建，包含 PCIe 6.0 支持以及 Ultra Accelerator Link 支持。_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSAPvpwFfnXpCcZP4xMqPZeqUyePpt0pCgQlMFru8WSa4wVWHfRoTiajw/640?wx_fmt=jpeg&from=appmsg)

_Ian 编辑：这个机架看起来是双倍宽度的。我一直在说，单倍宽度的机架在如今的规模化中是不够用的，我完全期待红队或绿队在未来一两年内重新定义基础机架规格来弥补这一不足。我们已经看到一些 EDA 公司（例如西门子）及其仿真工具采用了双倍宽度的机架设计，但如果这张图片是真实的渲染图，那么它肯定会在明年应用于 AI 领域。_

AMD 的机架计划远不止于此。该公司正在发布一份完整的机架路线图，涵盖公司 AI 产品到 2027 年的发展历程。两年后，尚未命名的下一代 AI 机架将搭载更新的 MI500 加速器、EPYC“Verano”和“Vulcano”网卡。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKS1QKy7jxscy4e7TZg0CNJN65wxQXfsUPWCLY9DPbAzbe5ysibBmY3NzQ/640?wx_fmt=jpeg&from=appmsg)

AMD 的目标是每年对其核心架构进行迭代，只要他们能够坚持在此处发布的路线图，他们就能做到这一点，使用多个新的 CPU 和 GPU 系列来构建速度更快的机架。

最终，AMD 设定了一个新的 5 年目标，即到 2030 年将机架规模能源效率提高 20 倍（相对于 MI300X）。再加上软件优化，有助于减少实际训练模型所需的计算工作量，AMD 雄心勃勃地计划到那时将整体能源效率提高 100 倍。

可以肯定的是，如果一切按计划进行，AMD 未来几年的 AI 产品将迎来一些宏大的计划。但就短期而言，AMD 的 AI 产品将基于全新的 Instinct MI350 系列、CDNA 4 架构，以及千瓦级功耗和低精度数字所能释放的全部性能。

Ryan Smith