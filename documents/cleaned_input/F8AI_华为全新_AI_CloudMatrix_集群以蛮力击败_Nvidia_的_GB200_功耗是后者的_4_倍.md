---
eid: 820c9c5bf42e
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:B200
- core:GB200
- storage:三星
- storage:HBM
- storage:HBM2
- storage:HBM2E
- packaging:台积电
- packaging:Chiplet
- optical:800G
- optical:光模块
- optical:LPO
- pcb:CCL
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJTIkMNprc5Aktd6KzpwVkpuvuBN5PC7XHnLHgq1uH4CPPoHGItiayuexKld1WNKPwaicxBGicezBs2Q/0?wx_fmt=jpeg)

华为全新 AI CloudMatrix 集群以蛮力击败 Nvidia 的 GB200，功耗是后者的 4 倍
=====================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![华为的FusionModule800，图片仅供参考](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJTIkMNprc5Aktd6KzpwVkpEwibfyCiaECCCLVtDhzrI2GRJ5ewX8lfS7PGBqbOBliaE22L8U2NwsVag/640?wx_fmt=jpeg&from=appmsg)

（图片来源：华为）

由于无法使用尖端工艺技术生产高端AI处理器，华为不得不依靠“蛮力”——安装比业内竞争对手更多的处理器，以实现相当的AI性能。据SemiAnalysis报道，为此，华为采取了多管齐下的战略  
  
，包括双芯片海思昇腾910C处理器、光互连技术以及基于专有软件的华为AI CloudMatrix 384机架级解决方案。尽管整个系统的每瓦性能比Nvidia的GB200 NVL72低2.3倍，但它仍然能够帮助中国企业训练先进的AI模型。

一览
--

华为CloudMatrix 384是一个机架级AI系统，由384颗Ascend 910C处理器组成，这些处理器部署在一个全光纤、全网状网络中。该系统横跨16个机架，其中包括12个计算机架，每个机架容纳32个加速器，以及4个网络机架，使用6,912个800G LPO光模块实现高带宽互连。 

与使用铜线互连的传统系统不同，CloudMatrix 完全依赖光纤实现机架内和机架间的连接，从而实现极高的聚合通信带宽。CloudMatrix 384 是一款企业级设备，具有容错功能，并专为可扩展性而设计。 

性能方面，CloudMatrix 384 可提供约 300 PFLOP 的密集 BF16 计算能力，几乎是 Nvidia GB200 NVL72 系统（约 180 BF16 PFLOP）吞吐量的两倍。尽管使用了 HBM2E，它的总内存带宽仍提高了 2.1 倍，HBM 容量也提高了 3.6 倍以上。得益于其光纤互连技术，该机器的纵向扩展带宽提高了 2.1 倍，横向扩展带宽提高了 5.3 倍。 

然而，这些性能优势是有代价的：与 Nvidia 相比，该系统每 FLOP 的功率效率低 2.3 倍，每 TB/s 内存带宽的效率低 1.8 倍，每 TB HBM 内存的效率低 1.1 倍。

Nvidia GB200 NVL72 与华为 CloudMatrix CM384 的比较
--------------------------------------------

第 0 行 - 第 0 单元格

GB200 NVL72

CloudMatrix CM384

不同之处

BF16 密集 PFLOPS

180.0 PFLOPS

300.0 PFLOPS

1.7倍

HBM 容量

13.8 TB

49.2 TB

3.6倍

HBM 带宽

576.0 TB/秒

1229.0 TB/秒

2.1倍

扩大带宽

518400.0 Gb/s 单向

1075200.0 Gb/s 单向

2.1倍

扩大域大小

72.0 GPU

384.0 GPU

5.3倍

扩展带宽

28800.0 Gb/s 单向

153600.0 Gb/s 单向

5.3倍

全系统电源

145千瓦

559千瓦

3.9倍

每 BF16 密集 FLOP 的总功耗

0.81 W/TFLOP

1.87 W/TFLOP

2.3倍

每内存带宽总功率

每 TB/秒 251.7 瓦

每 TB/秒 455.2 瓦

1.8倍

每单位内存容量的总功率

10.5千瓦/TB

11.4千瓦/TB

1.1倍

但这并不重要，因为中国公司（包括华为）无论如何都无法获得英伟达的GB200 NVL72。因此，如果他们想要获得真正高性能的AI训练，他们肯定愿意投资华为的CloudMatrix 384。 

归根结底，中国大陆的平均电价已从2022年的90.70美元/兆瓦时降至2025年部分地区的56美元/兆瓦时，因此华为CM384的用户不太可能因为电费问题而破产。因此，对于能源丰富但先进硅片资源受限的中国来说，华为的AI方案似乎行之有效。

HiSilicon Ascend 910C：华为采用双芯片
-----------------------------

几个月前，我们第一次看到华为海思 Ascend 910C 处理器时，看到的是一张计算芯片的裸片照片，推测是中芯国际生产的，芯片上有一个 I/O 接口，应该用来连接芯片。所以我们以为它只带一个计算芯片。结果我们错了。 

显然，海思 Ascend 910C 是一款双 chiplet 处理器，配备八个 HBM2E 内存模块，没有 I/O 芯片，类似于 AMD 的 Instinct MI250X 和 Nvidia 的 B200。该处理器可提供 780 BF16 TFLOPS，而 MI250X 为 383 BF16 TFLOPS，B200 为 2.25 - 2.5 BF16 TFLOPS。 

Nvidia B200 与华为 Ascend 910C 的比较
-------------------------------

第 0 行 - 第 0 单元格

Nvidia B200（GB200）

华为Ascend 910C

不同之处

BF16 高密度 TFLOPS

2500.0 TFLOPS

780.0 TFLOPS

0.3倍

HBM 容量

192.0 GB

128.0 GB

0.7倍

HBM 带宽

8.0 TB/秒

3.2 TB/秒

0.4倍

扩大带宽

7200.0 Gb/s 单向

2800.0 Gb/s 单向

0.4倍

扩展带宽

400.0 Gb/s 单向

400.0 Gb/s 单向

1.0x

海思 Ascend 910C 处理器在中国设计，用于大规模训练和推理工作负载。该处理器采用知名公司先进的 EDA 工具设计，并可采用 7 纳米级工艺技术生产。SemiAnalysis 报告称，虽然中芯国际能够为 Ascend 910C 生产计算芯片，但华为使用的 Ascend 910C 芯片绝大多数是由台积电通过与 Sophgo 等第三方实体合作的变通方法生产的，这使得华为能够在美国的限制下获得晶圆。据估计，华为在 2023 年至 2025 年期间获得了足够生产超过 100 万颗 Ascend 910C 处理器的晶圆。尽管如此，随着中芯国际能力的提升，华为可以将更多生产外包给国内代工厂。

Ascend 910C 使用 HBM2E 内存，其中大部分是通过另一家代理商 CoAsia Electronics 从三星采购的。CoAsia 将 HBM2E 组件运送给设计服务公司智原科技 (Faraday Technology)，后者随后与 SPIL 合作组装 HBM2E 堆栈以及低性能 16nm 逻辑芯片。这些组件在技术上符合美国出口管制，因为它们未超过美国法规规定的任何阈值。系统级封装 (SiP) 单元运往中国后，拆焊 HBM2E 堆栈并将其运往华为，华为随后将其重新安装在 Ascend 910C SiP 上。

从性能方面来看，Ascend 910C 的单芯片性能远不及 Nvidia 最新的 B200AI GPU，但华为的系统设计策略通过增加每个系统的芯片数量来弥补这一点。

更多处理器=更高性能
----------

顾名思义，CloudMatrix 384 是一个高密度计算集群，由 384 个 Ascend 910C AI 处理器组成，物理上组织成一个 16 机架系统，每个机架配备 32 个 AI 加速器。在此布局中，12 个机架容纳计算模块，另外 4 个机架用于通信交换。与 Nvidia 的架构一样，所有 Ascend 910C 都可以相互通信，因为它们使用自定义网状网络互连。

然而，CM384 的一个显著特点是其机架内和机架间所有内部通信均完全依赖光纤链路。它集成了 6,912 个线性可插拔光纤 (LPO) 收发器，每个收发器的额定速率为 800 Gbps，从而实现了超过 5.5 Pbps（687.5 TB/s）的总内部带宽，并实现了低延迟和极低的信号完整性损失。该系统支持纵向扩展和横向扩展拓扑：通过 384 个处理器内的全网状结构进行纵向扩展，通过额外的集群间连接进行横向扩展，从而能够在更大的超大规模环境中部署，同时保持紧密的计算集成。

华为 CloudMatrix 384 搭载 384 个处理器，可提供 300 PFLOP 的密集 BF16 计算性能，比 Nvidia 的 GB200 NVL72 高出 166%。然而，CM384 的全系统功耗（包括网络和存储）约为 559 kW，而 Nvidia 的 GB200 NVL72 功耗为 145 kW。 

因此，Nvidia 的解决方案比华为的解决方案的能效高出 2.3 倍。不过，如上所述，如果华为能够批量交付其 CloudMatrix 384，并提供合适的软件和支持，那么其客户最不需要关心的就是系统的功耗。

Tom's Hardware