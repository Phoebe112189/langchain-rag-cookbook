---
eid: 92d8c1d1d2b1
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEor3RqH9niaaXPJ1Jicb1EkFeEI4iazdOCQF4XVSfNs5oWusNs2GLa0qYQ/0?wx_fmt=jpeg)

AMD 的 Magny Cours 和 HyperTransport 互连技术：高核心数时代的经典之作
===================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如今，我们已经习惯了拥有 16 个或更多核心的桌面处理器，服务器 CPU 的核心数量更是这个数字的数倍。但即使在 2010 年之前，英特尔和 AMD 也在努力实现更高的核心数量。AMD 的“Magny Cours”（皓龙 6000 系列）就是这样的尝试之一。回顾 AMD 如何在 2010 年代之前的技术基础上实现核心数量的扩展，应该会是一次有趣的回顾。特别感谢 cha0shacker 提供对双路皓龙 6180 SE 系统的访问。

Magny Cours 芯片本质上是两块并排的 Phenom II X6 CPU 芯片。与流片新的更高核心数芯片相比，重复使用上一代的 6 核芯片可以降低验证要求并提高良率。两块芯片通过 HyperTransport (HT) 链路连接，该链路从 K8 代开始桥接多个插槽。Magny Cours 采用相同的概念，但通过封装 PCB 走线运行 HyperTransport 信号。与双插槽设置非常相似，Magny Cours 芯片上的两块芯片各自拥有独立的内存控制器，并且同一块芯片上的内核可以更快地访问本地连接的内存。这创建了一个 NUMA（非统一内存访问）设置，不过 Magny Cours 也可以配置为跨节点交错内存访问，以使用非 NUMA 感知代码来扩展性能。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEX9efniaQS4LrvyxRQMQhfjPNPJjvHAE5Csvx2ibC99doPlpBEibOGD74Q/640?wx_fmt=jpeg&from=appmsg)

  

Magny Cours 的封装内链路设置有些尴尬。每个芯片有四个 HT 端口，每个端口 16 位宽，能够在“非联动”模式下运行，提供两个 8 位子链路。两个芯片通过一个 16 位“联动”链路以及来自另一个端口的 8 位子链路连接。不过，AMD 从未支持使用 8 位跨芯片链路，或许是因为其额外带宽难以利用，而且跨非均衡链路交错传输数据听起来很复杂。Magny Cours 使用第三代 HT 链路，运行速度高达 6.4 GT/s，因此两个芯片之间共计带宽为 12.8 GB/s。如果加上禁用的 8 位子链路，封装内带宽将提升至 19.2 GB/s。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEHSq93Fia0jkiajyUYNfU0BAib92kEGU3MicorBoZ7PETkubaoMFCy68r8A/640?wx_fmt=png&from=appmsg)

由于每个封装内连接了一个半端口，因此每个芯片有 2.5 个 HT 端口可用于外部连接。AMD 决定利用这些端口为 G34 封装提供四个外部 HT 端口。其中一个通常用于单插槽或双插槽系统中的 IO，而另外三个则连接到另一个插槽。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWE4scxKMMd3ojH4Nn3zdQ18V5VBkL14AHVy2gBBbdFcuqY3M4qPeuiaGg/640?wx_fmt=jpeg&from=appmsg)

四插槽系统则要复杂得多，实现方式可以分配链路，优先考虑 IO 带宽或跨插槽带宽。AMD 的幻灯片展示了一个基本示例，其中四个 16 位 HT 链路分配给 IO，但也可以只连接两个插槽。

HyperTransport性能


--------------------

在我们测试的双插槽设置中，两个端口以“联动”模式运行，连接两个插槽上相应的芯片。第三个端口则以“非联动”模式运行，提供一对 8 位链路，将第一个插槽上的芯片 0 连接到第二个插槽上的芯片 1，反之亦然。这样就形成了一个全连接网格。最终的拓扑结构类似于正方形，其边上的链路带宽较大，对角线上的链路带宽较小。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEPwRGZU8OeMrWwHHJwsBoP7DSuA84R1CqicbfsZE0NYuToDec6hibCnOg/640?wx_fmt=png&from=appmsg)

跨节点内存延迟为 120-130 纳秒，比本地内存访问大约高出 50-60 纳秒。Magny Cours 的延迟与较新的英特尔 Westmere 双插槽配置大致相同。这两款 2010 年左右推出的双插槽系统，无论是本地访问还是远程访问，都比现代系统显著降低了延迟。远程内存访问相对于本地内存访问的延迟损失也更低，这表明内存控制器和跨插槽链路的延迟都更低。

核心到核心延迟


-----------

与前几代 AMD 产品一样，Magny Cours 的内存控制器 (MCT) 负责确保一致性。它们可以以广播模式运行，MCT 会在每个内存请求中探测所有设备。这种方案虽然简单，但会产生大量探测流量，并增加 DRAM 延迟，因为 MCT 必须等待探测响应才能从 DRAM 返回数据。大多数内存请求不需要来自其他缓存的数据，因此 AMD 实现了“HT 辅助”选项，为每个芯片预留 1 MB 的 L3 缓存，用作探测过滤器。MCT 使用探测过滤器来记住其本地地址空间中哪些行已在整个系统中缓存，以及如果已缓存，则缓存在什么状态。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEe1lhjFb89WFSCruvBnyicyVk1d9ViahPoAEwUQXNGPm2cxqukV9E9fuA/640?wx_fmt=jpeg&from=appmsg)

  

无论是否启用 HT 辅助，Magny Cours 的 MCT 都全权负责确保缓存一致性。因此，核心间的传输必须由拥有相关缓存行的 MCT 协调。如果缓存行位于另一个芯片上，则同一芯片上的核心可能需要通过该芯片交换数据。同一芯片内的传输延迟约为 180 纳秒，而传输到同一插槽内的另一个芯片时，延迟会额外增加约 50 纳秒。在最坏的情况下，当缓存行在三个芯片之间（两个核心位于不同的芯片上，由第三个芯片上的内存控制器协调）进行传输时，延迟可能会超过 300 纳秒。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEiaNkoI5p1wUOFSib2cuxAsjmFFyBjz808HAsOre3vC6EXEzIhZXgia6jA/640?wx_fmt=png&from=appmsg)

相比之下，英特尔稍新的 Westmere 使用 L3 缓存中的核心有效位作为探测过滤器，即使地址位于另一个芯片，也可以在同一芯片内完成核心到核心的传输。核心到核心的延迟也全面降低。

带宽


------

AMD 的配置的带宽情况相当复杂，因为它是一个四节点系统，而 Westmere 的双节点配置核心数量只有后者的一半。Magny Cours 通过 16 位 HT 链路连接，两者之间带宽约为 5 GB/s，相比跨插槽链路，封装内链路的性能略胜一筹。8 位“对角线”跨插槽链路的跨节点带宽最低，约为 4.4 GB/s。

![跨节点带宽（GB/s）](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEp9DYo8ZGicAjXmHUQ9BtXbTfdpicBrQ1TR9yoe5icMQkByqxicibgicPvQoQ/640?wx_fmt=png&from=appmsg "跨节点带宽（GB/s）")

  

简单来说，从一个插槽读取另一个插槽数据的速度来看，Opteron 6180 SE 与 Xeon X5650 (Westmere) 系统的速度差不多。当然，得益于更新的 DDR 版本、更宽的内存总线以及改进的跨插槽链路，现代配置可以享受到更高的带宽。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEia6L2abFpHYrbx1qDxsK2udWRjJkldvdiaibsI2gAYzVWK6eRfX8QwkFw/640?wx_fmt=png&from=appmsg)

两个插槽上的核心都从对方的内存池读取数据，跨插槽带宽将达到略高于 17 GB/s，但要达到这个数字，需要确保使用 16 位链路而非 8 位链路。重复相同的实验，但使用 8 位对角链路，只能达到 12.33 GB/s。我通过一个复杂的测试，将跨节点总带宽推高到 19.3 GB/s，其中每个芯片上的核心通过 16 位链路从连接到另一个芯片的内存读取数据。总结一下，请参考以下简单的图片：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEE52nPibibnkMr3jkh1SJEu40enoCY9at4XahUibNY6EWHtbOPCgsIzXww/640?wx_fmt=jpeg&from=appmsg)

  

支持 NUMA 的应用程序当然会尝试将内存访问保持在本地，并尽量减少通过 HyperTransport 链路进行更昂贵的访问。我能够在所有核心都从其直接连接的内存池读取数据的情况下，在整个系统中实现略高于 48 GB/s 的 DRAM 带宽。这使得旧款 Opteron 系统的 DRAM 带宽与相对较新的 Ryzen 3950X 配置相当。当然，较新的 16 核芯片拥有更高的缓存带宽，并且不具备 NUMA 特性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEQffSZLyVBeoPtCk7zdqgZs4ic2XmYdfjPWoBCcYqYyRcyAibhH3cgFzw/640?wx_fmt=png&from=appmsg)

  

芯片内互连


---------

Magny Cours 的片上网络（或北桥）将其六个核心桥接到本地内存控制器和 HyperTransport 链路。AMD 的北桥设计内部由两个交叉开关组成，分别称为系统请求接口 (SRI) 和 XBAR。核心连接到 SRI，而 XBAR 将 SRI 与内存控制器和 HyperTransport 链路连接起来。这种两级划分可能会减少每个交叉开关上的端口数量。10h CPU 在 SRI 和 XBAR 之间有一个 32 个条目的系统请求队列，高于早期基于 K8 的 Opterons 中的 24 个条目。在 XBAR 上，AMD 有一个 56 个条目的 XBAR 调度程序 (XCS)，用于跟踪来自 SRI、内存控制器和 HyperTransport 链路的命令。

> Crossbar：这种拓扑结构易于构建，自然地提供低延迟的有序网络。它适用于线路数量相对较少的情况。这种拓扑结构适用于节点数量较少的互连。
> 
> *   Arm 的 AMBA 5 CHI 架构规范（https://kolegite.com/EE\_library/datasheets\_and\_manuals/FPGA/AMBA/IHI0050E\_a\_amba\_5\_chi\_architecture\_spec.pdf ），关于交叉、环形和网状互连之间的权衡
>     

AMD 早期片上网络中的交叉开关设置在低内存延迟方面表现出色。仅采用指针追逐模式的基准内存延迟为 72.2 纳秒。具有更复杂互连的现代服务器芯片的内存延迟通常会超过 100 纳秒。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEQxoPabAnCqB6VchDic4ibPibwasHXp6aEhWfhVK39FSLYqVeMvHaVpWYw/640?wx_fmt=png&from=appmsg)

  

随着带宽需求的增加，互连在确保延迟敏感线程不会受到带宽需求高线程的压制方面表现平平。当同一芯片上的其他五个核心产生带宽负载时，延迟将增加到 177 纳秒，比未负载时的延迟增加了两倍多。通过 HyperTransport 连接的其他节点可能会在本地内存控制器上产生更大的争用。当另一个芯片上的核心从同一内存控制器读取数据时，带宽会降至 8.3 GB/s，而本地核心的延迟则会飙升至近 400 纳秒。Magny Cours 很可能在互连的多个点上遭遇争用。然而，最值得注意的问题是内存带宽与配置应有的水平相比过低。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEJMbQ8XbicrdWiaH2RWricaQoCPNU33XKq00TLUtpWXLk6m1xKI5GfQoCw/640?wx_fmt=png&from=appmsg)

  

三核足以达到 Magny Cours 的带宽极限，约为 10.4 GB/s。如果每个节点都使用双通道 DDR3-1333，测试系统每个节点的 DRAM 带宽应为 21.3 GB/s，即四个节点共计 85.3 GB/s。然而，带宽测试结果却远远达不到要求：即使使用所有 6 个核心读取大型阵列，Opteron 6180 SE 上的单颗芯片也只比搭载 DDR2-800 的 Phenom II X4 945 好一点点，比搭载快速 DDR2 的 Phenom X4 9950 稍差一点。这可能是由于北桥时钟频率较低（1.8 GHz），与内存控制器（可能是 64 位）的连接较窄，或者内存控制器的队列条目不足以吸收 DDR 延迟。无论如何，Magny Cours 都未能充分发挥 DDR3 的大部分潜在带宽优势。 Bulldozer 似乎已经解决了这个问题，它使用 2.2 GHz 北桥时钟可以实现超过 20 GB/s 的速度。

单线程性能：SPEC CPU2017


======================

Magny Cours 的设计目标是提供高核心数，而非最大化单线程性能。Opteron 6180 SE 的核心频率为 2.5 GHz，北桥频率为 1.8 GHz，甚至比第一代 Phenom 还要慢。由于同一封装中集成了两颗桌面级芯片，AMD 需要降低主频来控制功耗。因此，其单线程 SPEC CPU2017 得分并不理想。Opteron 6180 SE 的性能仅次于英特尔最新的 Goldmont Plus 核心，后者主频最高可达 2.7 GHz。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEfTdRVBmt1Em1LiaRGEhFENNToxysUDTgAXBmRoVKKwARicQ7bgWZ4mpg/640?wx_fmt=png&from=appmsg)

  

AMD 几年后的客户端设计在 SPEC CPU2017 测试中取得了更好的成绩。老款 Phenom X4 9950 在两个测试套件中都略胜一筹。其较小的 2 MB L3 缓存被更高的主频所抵消，超频至 2.8 GHz 更是锦上添花。尽管 Opteron 6180 因用作探测过滤器而损失了 1 MB L3 缓存，导致 L3 缓存仅为 5 MB，但其 L3 命中率仍然远超上一代产品。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWERJp05wMWQKOh1hIyS4EM4BWiabRBliazMNQNxBQ6uICdXTiadsEqT0nhQ/640?wx_fmt=png&from=appmsg)

  

当然，更大L3缓存的具体优势可能因人而异。510.parset测试很好地展示了更大缓存所能带来的性能提升，巨大的命中率差异使Opteron 6180 SE领先Phenom X4 9950 9.4%。相反，548.exchange2测试是一项高IPC测试，但数据占用空间却非常小。在该子测试中，Phenom X4 9950利用其12%的主频优势，取得了11%的领先优势。

最后的话


========

2000 年代后期的技术使得核心数量扩展成为一项艰巨的任务。Magny Cours 采用了一系列技术来提高核心数量，同时控制成本。从 L3 容量中分离出一个监听过滤器有助于减少芯片面积需求。在更高层面上，AMD 在不同的细分市场中重复使用较小的芯片，并使用同一芯片的多个实例来扩展核心数量。因此，AMD 可以在生产中保留更少、更小的芯片。在某些方面，AMD 当时的策略与其当前的策略有相似之处，后者也致力于在不同用途中重复使用较小的芯片。

虽然成本低廉，但 AMD 的做法也有其弊端。由于每个六核芯片都是一个独立的单元，拥有自己的核心和内存控制器，Magny Cours 依赖于支持 NUMA 的软件来实现最佳性能。英特尔在增加核心数量时也必须处理 NUMA 特性，但其八核 Nehalem-EX 和十核 Westmere EX 在每个 NUMA 节点中提供了更多核心和更大的内存带宽。AMD 的 HyperTransport 和低延迟北桥确实在保持 NUMA 跨节点成本低廉方面功不可没，因为跨节点内存访问的延迟远低于现代设计。但与英特尔相比，AMD 仍然更依赖针对 NUMA 编写的软件。

深入挖掘后，我们发现 Magny Cours 存在一些问题。对于 DDR3 系统来说，内存带宽表现不佳，而且北桥在高带宽负载下难以保持公平性。四节点系统可能完全连接，但“对角”链路的带宽较低。所有这些都使得该系统可能更难调优，尤其是与具有统一内存访问的现代 24 核芯片相比。在 2010 年之前的几年里，构建高核心数系统是一项相当大的挑战，因此出现问题也是意料之中的。

但 Magny Cours 策略显然效果显著，足以规划 AMD 未来几代产品的可扩展性发展方向。AMD 将继续在服务器和客户端产品中重复使用小型芯片，并通过扩展芯片数量来扩展核心数量。即使是 Bulldozer Opterons 处理器，AMD 也沿用了这种四插槽、每插槽两颗芯片的通用配置，直到 Zen1 才进行了更新。Zen1 或许是 Magny Cours 策略的终极演进，每个插槽配备四颗芯片，并用 Infinity Fabric 组件取代了北桥/HyperTransport 组合。如今，AMD 继续采用多芯片策略，但芯片类型更多（IO 芯片和 CCD），以提供更统一的内存访问。

chipsandcheese.com