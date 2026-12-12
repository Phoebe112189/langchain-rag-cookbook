---
eid: 3b4d91365d31
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:黄仁勋
- core:B200
- core:GB200
- core:NVLink
- storage:HBM
- storage:HBM3
- storage:HBM3E
- asic:TPU
- asic:Trillium
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIRLaxsianbpicWr9xgMibv3Cfo2NyOe3do8guXAmVniaxoLr0jBiaUo33ftiatsTHsSxQRARbehgEqfsBw/0?wx_fmt=jpeg)

谷歌的Ironwood TPU所构成的威胁比英伟达所宣称的要大得多
=================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

巧克力工厂自主研发的硅芯片拥有Blackwell级别的性能，并且能够大规模应用

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfpW7KNKoQWqm68GB4EjicxlKWibqSia4SqCxml9WDeHH1w0IVLtXgPusgw/640?wx_fmt=jpeg&from=appmsg)

小心了，Jensen！谷歌凭借其 TPU 一次又一次地证明，重要的不是加速器的大小，而是它们在生产环境中扩展的效率。

如今，随着最新一代 Ironwood 加速器计划在未来几周内全面上市，Chocolate Factory 不仅拥有规模优势，而且还配备了强大的张量处理单元 (TPU)，足以与 Nvidia 的 Blackwell巨兽一较高下。

谷歌的 TPU v7 加速器于 4 月份首次发布，同时还与 El Capitan 超级计算机进行了滑稽的糟糕比较——不，Ironwood TPU Pod 的速度并不是美国能源部最大的钢铁机器的 24 倍——与前几代相比，谷歌的 TPU v7 加速器在性能上有了重大飞跃。

从历史上看，谷歌的 TPU 在原始 FLOPS、内存容量和带宽方面一直远逊于英伟达以及最近的 AMD 等公司的当代 GPU，谷歌只是通过增加 TPU 的数量来弥补这一不足。

谷歌以 pod（大型、可扩展的计算域）的形式提供其 TPU，每个 pod 包含数百甚至数千个芯片。如果需要额外的计算能力，用户可以扩展到多个 pod。

在将浮点运算性能标准化到相同精度后，谷歌的 TPU v7 加速器提供的性能与英伟达 Blackwell GPU 的性能非常接近。

每个 Ironwood TPU 都拥有 4.6 petaFLOPS 的密集 FP8 性能，略高于 Nvidia 的 B200 的 4.5 petaFLOPS，略低于 GPU 巨头 Nvidia 更强大、更耗电的 GB200 和 GB300 加速器的 5 petaFLOPS。

该计算平台配备了 192 GB 的 HBM3e 内存，提供 7.4 TB/s 的带宽，这使其与英伟达的 B200（192GB HBM 和 8TB/s 内存带宽）处于同一水平。

对于芯片间通信，每个 TPU 具有四个 ICI 链路，可提供9.6 Tbps 的总双向带宽，而 B200 和 B300 的带宽为 14.4 Tbps (1.8 TB/s)。 

简而言之，Ironwood 是谷歌迄今为止功能最强大的 TPU，其性能是 TPU v5p 的 10 倍，是去年发布的 TPU v6e“Trillium”加速器的 4 倍，并且大致与英伟达和 AMD 的最新芯片的性能相当。

### 性能与规模相匹配

但正如我们之前提到的，谷歌真正的诀窍在于能够将TPU扩展到真正庞大的计算域。英伟达的NVL72机架式系统利用其专有的NVLink互连技术，将72个最新的Blackwell加速器连接成一个单一的计算域。AMD明年也将在其Helios机架式系统和MI450系列中实现类似的功能。

相比之下，Ironwood 的规模就显得庞大了，谷歌提供的芯片组最低配置为 256 个 pod，最高配置为 9216 个 pod。如果这还不够，财力雄厚的用户还可以扩展到更多 pod。早在今年 4 月，谷歌就告诉我们，其 Jupiter 数据中心网络技术理论上可以支持最多 43 个 TPU v7 pod（约 40 万个加速器）的计算集群。尽管如此，虽然理论上可以支持，但谷歌的 TPU v7 集群在实际应用中究竟能达到多大规模，目前尚不清楚。

需要明确的是，包含数十万个英伟达GPU的计算集群确实存在，而且实际上已经很常见。不同之处在于，在Blackwell架构之前，这些集群都是使用八路GPU单元构建的，并以大规模横向扩展的方式排列。英伟达的NVL72将计算单元的性能提升了九倍，但仍然远不及谷歌的TPU POD。

谷歌扩展计算架构的方法与英伟达截然不同。这家GPU巨头为其机架级平台选择了一种大型、相对扁平的交换机拓扑结构（我们已在此处详细讨论过），而谷歌则采用了一种3D环面拓扑结构，其中每个芯片都以三维网格的形式与其他芯片连接。

这种拓扑结构无需使用高性能数据包交换机，而高性能数据包交换机价格昂贵、耗电量大，并且在高负载下可能会引入不必要的延迟。

虽然环面拓扑可以消除交换机延迟，但网状拓扑意味着任何一个芯片与其他芯片通信可能需要更多跳数。随着环面规模的扩大，芯片间延迟的可能性也会增加。通过使用交换机，英伟达和AMD能够确保其GPU与下一个芯片之间的距离最多不超过两跳。

据我们了解，哪种方案更优取决于工作负载。某些工作负载可能受益于大型多跳拓扑结构，例如谷歌 TPU pod 中使用的 2D 和 3D 环面，而另一些工作负载则可能在英伟达和 AMD 机架式设计所提供的较小规模的交换式计算域上表现更佳。

因此，谷歌采用了一种不同的交换技术，使其能够将 TPU 模块切割成各种形状和尺寸，以便更好地适应其自身内部和客户的工作负载。

与你可能熟悉的包交换机不同，谷歌采用的是光路交换机（OCS）。这种交换机更像是20世纪的电话交换机。OCS设备使用多种方法（例如MEMS器件）将一个TPU连接到另一个TPU。由于这种连接通常是通过物理方式将一个端口连接到另一个端口来实现的，因此几乎不会引入延迟。

此外，OCS 还有助于提高容错能力，因为如果 TPU 发生故障，OCS 设备可以将其从网络中移除，并用正常工作的部件替换它。

### 战胜竞争对手

自 2021 年 TPU v4 发布以来，谷歌就一直在其 TPU pod 中使用2D 和 3D 环面以及 OCS 设备。谷歌在生产环境中运行大规模计算架构方面也经验丰富。

其 TPU v4 支持最大 4096 个芯片的 POD，而 TPU v5p 则将其提升了一倍多，达到 8960 个芯片。因此，对于谷歌来说，Ironwood 将 TPU POD 的数量提升到 9216 个应该不成问题。

这些海量计算资源的出现无疑引起了各大模型构建者的关注，其中包括那些与谷歌Gemini模型直接竞争的公司。Anthropic是谷歌最大的客户之一，该公司已宣布计划利用多达一百万个TPU来训练和运行其下一代Claude模型。

考虑到模型开发商 Anthropic 还在Project Rainier下将其工作负载部署到亚马逊数十万台 Trainium 2 加速器上，而这些加速器在其计算结构中也采用了 2D 和 3D 环面网格拓扑结构，因此 Anthropic 采用 Google 的 TPU 技术也就不足为奇了。

尽管英伟达首席执行官黄仁勋可能会淡化人工智能ASIC对其GPU帝国的威胁，但很难忽视这样一个事实：谷歌、亚马逊等公司的芯片在硬件能力和网络可扩展性方面正在迅速赶上，而软件往往最终成为决定性因素。 

或许这就是为什么分析师们每个季度都会不断提出这个问题的原因。

theregister.com