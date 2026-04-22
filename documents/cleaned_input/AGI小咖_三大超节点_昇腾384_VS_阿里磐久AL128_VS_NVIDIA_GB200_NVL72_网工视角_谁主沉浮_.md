---
eid: c3a9782a72f6
is_stale: false
matched_chains:
- alibaba
- M7:微软
- M7:NVIDIA
- M7:英伟达
priority: 7
research_type: T3
source_account: AGI小咖
strategic_alert: false
triage_date: '2026-02-01 19:48:37'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/UPhWkN3gKG43qiaSnWNcsFox0OopVNibYiat5ZYTtgUUdNra2DtEK7ECSdp5jrZBIXdz99Y5EmB9BsDUs9vqUYdPQ/0?wx_fmt=jpeg)

三大超节点：昇腾384 VS 阿里磐久AL128 VS NVIDIA GB200 NVL72，网工视角，谁主沉浮？
=========================================================

原创 AGI小咖 AGI小咖 [AGI小咖](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/sz_mmbiz_png/KbdR4ko0NcxG57Eia8WpwVgRmJ0J3JOPenHSfCWb4rQu3BESuwNcHcnkwrqpxf8QmZD6dGrwEpbSpxDu65wKVicA/640?from=appmsg&wx_fmt=png)

AGI小咖

![](https://mmbiz.qpic.cn/sz_mmbiz_png/06lLTFcNUNjG9w5Uegib4mp6jicHFIRsBjKxic1hJd0LIlJ8jUKGibgrxhPRsPxXsdGm431C3ibJWsuoje7aURZCF8A/640?from=appmsg&wx_fmt=png)

  

三大超节点：昇腾384、阿里磐久AL128、NVIDIA GB200 NVL72，结合“AGI小咖”亲历骨干网架构滚动规划从400G集群到2T大容量单机演进的独特经历，用网工视角的“世界观”和“方法论”为您带来三大超节点架构哲学、落地实践以及OCP 2025闪亮登场的ESUN的解读。

PART.01

  

当“网络就是计算机”成为现实

对于身处网络工程领域多年的从业者而言，约翰·盖奇（John Gage）那句“网络就是计算机”（The network is the computer）的预言，在人工智能（AI）工厂崛起的今天已然演变成为现实。AI大模型正沿着“规模定律”（Scaling Law）的指引，向万亿参数和万卡集群的“双万”规模狂飙突进。

正如中国信通院与华为联合发布的《超节点发展报告》所言，当模型参数达到千亿乃至万亿级别，大规模服务器集群进行训练成为标配，而训练集群的总规模（卡数）是数据并行（DP）、张量并行（TP）、流水线并行（PP）和序列并行（CP）等多种并行维度的乘积，单纯扩大数据并行（DP）会减小每张卡的微批次大小（Num\_BS），导致计算效率降低（产生 Bubble），为了继续扩大集群，必须增加张量并行（TP）、流水线并行（PP）和序列并行（CP）等维度（表 1），特别是当并行域（如 TP>8）超出单台服务器的范围时，跨服务器节点的通信带宽成为决定整体训练效率的核心瓶颈。

**并行模式**

**主要通信方式**

**单次通信量**

**单步通信次数**

**能否被掩盖**

数据并行（DP）

All-Reduce

单卡十GB以上

1次

是

张量并行（TP）

All-Gather、Reduce-Scatter

GB级别

多次

否

流水并行（PP）

Send/Recv

MB级别

几十次

是

序列并行（CP）

All-Gather

十GB级别

1次

否

专家并行（EP）

All-To-All

GB级别

多次

否

表 1 不同并行模式下的通信特征

正是这种瓶颈的演变，最终凸显了传统服务器集群架构面临的三堵坚不可摧的“高墙”即通信墙、功耗墙、复杂度墙：

① 通信墙：传统以太网带宽在TB级的集合通信洪流面前捉襟见肘，跨节点通信延迟成为核心瓶颈。

② 功耗与散热墙：高密度堆叠带来的单机柜功率爆炸式增长，液冷从“可选项”变为“标配”，对数据中心能源提出严峻挑战。

③ 复杂度墙：在万卡集群规模带来“故障常态化”，以 GPT-3（175B）到 GPT-4（1.9T）的演进为例，随之而来的是参数增至 10.8 倍，总集合通信达 34.1 倍，跨节点 RDMA 49.3 倍，光电转换 49.3 倍，对系统的可靠性、可用性、可服务性 (RAS) 提出了电信级的苛刻要求。

面对这一系统性危机业界给出了一个趋同的答案——超节点（Supernode），标志着AI基础设施正从“服务器集群”时代迈向“超级计算机”时代。

可以说超节点正是当前AI算力竞赛的“奇点”引擎，是通往AGI的“战略高地”。

在这场定义下一代计算单元的竞赛中本文的三位主角粉墨登场，即NVIDIA GB200 NVL72、华为 Atlas 900 SuperCluster（昇腾384超节点）、阿里磐久液冷超节点 (AL128)，AGI小咖作为骨干网架构从业者，仿佛梦回2019年做某某运营商海外骨干网滚动规划欧美节点反复推演比对CRS 400G集群好还是用NCS 2T大单机替代好的架构方案比对和演进和可拓展性的场景再现。

超节点的核心挑战——如何将大量独立的计算/交换单元通过高速网络连接成一个高效、可靠、可扩展的整体——这与我们当年在骨干网领域面临的挑战何其相似！

接下来“AGI小咖”尝试运用这些来自骨干网实践的经验和“世界观”，从网工最为关注的角度对NVIDIA、华为、阿里的超节点方案进行一次“硬核”解构与对比，希望能为您带来一些独特的启发。

  

PART.02

  

网工闪回——电信级网络集群的架构哲学

我们先回顾一下华为的NetEngine 5000E系列和思科的CRS/NCS系列高端路由器架构设计哲学，为接下来类比阐述超节点做铺垫。

2.1 电信级集群的架构深潜

在21世纪初面对互联网流量的爆炸式增长，单台路由器的处理能力很快达到了极限，网络设备商推出了多机箱集群（Multi-Chassis Cluster）和大容量高密度单机 (High-Density Single-Chassis) 解决方案：

① 多机箱集群解决方案：无论是华为的“集群中央框（CCC）+线卡框（CLC）”架构，还是思科的“线卡机柜（LCC）+交换矩阵机柜（FCC）”架构，其本质都是一个三级Clos交换网络——通过独立的“线卡框”（CLC/LCC）和“中央交换框”（CCC/FCC），使用高速光互联背板将多个物理机柜“粘合”成一个逻辑上的超级路由器，从物理上看计算模块（负责业务处理）和交换矩阵（负责数据交换和转换）独立存在，进而允许网络运营商独立地扩展端口容量（增加CLC/LCC）和交换容量（增加CCC/FCC）来实现按需Scale-out扩展，当然这也一定程度上带来巨大的运维噩梦、空间占用和功耗，如一个多框集群动辄占据数个机柜，功耗数十千瓦，且多机箱的控制面同步、软件升级、故障域隔离极其复杂。

② 大容量单机解决方案：受益于芯片工艺和内部Fabric卡的飞速发展，思科NCS 5500/6000系列等新一代核心设备利用先进的交换Fabric卡和分布式操作系统，实现数十T甚至上百T的交换容量，从而达到一台“高密单框”的容量就超越了上一代的多框集群，同时将功耗、空间和运维复杂度降低了一个数量级。

当然两种方案不可避免也需要综合运用一系列技术实现无损可靠性传输来实现了99.999%的电信级可用性 ，包括不限于全方位的冗余设计（主控、交换网、电源、风扇1:N或N+1备份）、不中断转发（NSF）、不中断路由（NSR）以及在线服务软件升级（ISSU）等。

另外互联网的流量模型是随机的、不可预测的、由海量小包组成的，其控制平面（如BGP、IS-IS等路由协议）是完全分布式的，每个路由器都在独立地做出下一跳的转发决策。

而AI训练的流量模型是高度同步化、确定性的，由少数“大象流”（Elephant Flows）主导，它的“控制平面”并非分布式的路由协议，而是集中式的作业调度器（Job Scheduler）和集合通信库（Collective Communication Library）。

因此，电信集群与AI超节点在硬件层面就编码了完全不同的设计哲学。前者是典型的Scale-Out架构，旨在连接成千上万个独立的路由端点；后者则是极致的Scale-Up架构，旨在将成千上万个紧密耦合的处理器融合成一个单一的、逻辑上的计算端点。这不仅仅是软件层面的差异，更是从控制平面到数据平面、从流量模型到可靠性模型的根本性分歧，下表系统性地总结了这两种架构的本质区别：

**属性**

**(Attribute)**

**AI超节点网络(Scale-UpFabric)**

**电信核心网络**

**(Scale-OutFabric)**

**主要设计目标**

为单一、大规模并行计算任务提供极致的同步化通信，构建一台逻辑上的巨型计算机

为数百万个独立的、非同步的端到端数据流提供高吞吐量、高可用的路由转发

**核心拓扑**

全互联、无阻塞的胖树（Fat-Tree）或Clos拓扑，通常为单层或两层（如NVLink域、UB总线）

多级、可超订（Oversubscribed）的Clos拓扑，物理上分为线卡机箱与交换矩阵机箱

**主要流量模型**

同步化、确定性的“大象流”集合通信（如All-Reduce, All-to-All, All-Gather）。

异步、随机的“老鼠流”与“大象流”混合，流量模式不可预测。

**延迟目标**

纳秒级（ns）到低微秒级（µs）的端到端延迟，抖动（Jitter）必须接近于零

微秒级（µs）到毫秒级（ms）的端到端延迟，对抖动有一定容忍度

**“控制平面”**

作业调度器（Job Scheduler） + 集合通信库（如NCCL, CANN），进行全局、同步的任务编排

分布式路由协议（如BGP, IS-IS, OSPF），每个节点独立计算路由，进行异步的路径决策

**故障处理模型**

“暂停-检查点-恢复/迁移”（Pause-Checkpoint-Resume/Migrate）。单个链路或节点故障可能导致整个训练任务暂停

“绕路而行”（Route Around Failure）。通过快速重路由（FRR）、NSF/NSR等机制，在不中断业务的前提下绕过故障点

**关键使能技术**

专有高速互联（如NVLink, UB）、RDMA、内存语义（Load/Store）、无损以太网（RoCEv2, LLR, CBFC）

IP路由、MPLS、流量工程（TE）、服务质量（QoS）、高可用性协议

  

PART.03

  

三雄争霸——主流超节点架构深度剖析

3.1 NVIDIA GB200 NVL72：高密度大容量单机NCS

NVIDIA GB200 NVL72是一个高度集成、性能极致的“超级单体”，以集成刀片与第五代NVLink Fabric为架构核心，核心组件如下：

① 计算托盘（Compute Tray）设计：每个托盘集成GB200 Grace Blackwell Superchip，整个液冷机柜通过第五代NVLink Switch托盘构建了一个机柜级的、全连接的NVLink域，合计包含36个Grace CPU和72个Blackwell GPU。

② 网络单元——第五代NVLink与NVSwitch：采用了两级Clos无阻塞网络拓扑设计为72个GPU提供了高达1.8TB/s的GPU间双向带宽。每个GPU拥有18个NVLink端口，每个端口带宽100GB/s

③ 物理形态与生态：GB200 NVL72采用了先进的液冷散热方案，将计算、网络、供电和散热紧密地耦合在一个预先设计好的机柜中，其额定热设计功耗（TDP）为132kW，峰值功耗可达192kW 。从Blackwell GPU芯片、NVLink互联协议到上层的CUDA软件层的整个技术体系都由NVIDIA一家掌控。

从架构上看，GB200 NVL72可以被视为一个高度集成化的“单机箱集群”或“盒中集群”（Cluster-in-a-Box）。其中的GPU/CPU计算托盘扮演了电信集群中“线卡”的角色；而由NVSwitch组成的交换平面，则完美对应了“交换网板”的功能。这是一种极致的中心化、一体化设计，类似于一台满配的思科NCS 6000系列这种超高密度单体路由器 。

NVIDIA GB200 NVL72的设计哲学完美神似了骨干网演进中的“NCS高密度单框”思路：NVIDIA凭借其在芯片、协议（NVLink）和软件（CUDA）的端到端掌控力，所有计算单元（GPU刀片）和交换单元（NVSwitch Fabric卡）全部集成在一个物理机柜内，通过高密度的“铜背板”（NVLink）实现极致的“紧耦合”，用极致的物理集成（铜缆+液冷）打造一个AI时代的“超级单体”，进而为客户提供“开箱即用”的极致性能体验，当然也要为此付出高昂的“NVIDIA税”。

3.2 华为昇腾384超节点：神似经典的“电信级集群”

华为昇腾384超节点Atlas 900 A3 SuperPoD——分布式多框集群设计与灵衢(LingQu)光互联为架构核心，其核心组件如下：

① 计算单元：昇腾384超节点创新性地集成了384颗昇腾NPU和192颗鲲鹏CPU，同时满足AI计算和通用计算的需求的一个异构计算平台。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG43qiaSnWNcsFox0OopVNibYiaV4SxCpm0WeZicDyqicnzHnUEdJervDpOURZhibpia5KgBO5F8Qic3F4qV8w/640?wx_fmt=png&from=appmsg)

图1：昇腾384超节点架构示意图

② 网络单元——华为超节点架构灵魂即灵衢总线（Unified Bus）：一种无阻塞、全互联的超高带宽总线协议，革命性的将系统内所有资源——NPU、CPU乃至内存——连接到一个统一的、扁平的地址空间内，真正实现资源解耦和池化。任何一个NPU都可以通过内存语义直接访问系统中任意位置的内存，无需经由CPU中转，彻底打破了传统服务器的资源孤岛。

③ 性能与扩展：在昇腾384超节点内部使用UB总线组建极致的Scale-Up网络，而在多个超节点之间通过标准的RDMA（RoCE）网络进行Scale-Out连接即UBoE（UB over Ethernet）。

④ 生态系统：“硬件聚焦，软件开放”——在硬件层面，从昇腾NPU、鲲鹏CPU到灵衢总线，华为构建了一套完整的、自主可控的技术体系。但在软件层面，华为将核心的CANN计算架构、MindSpore深度学习框架等全面开放给社区，以构建繁荣的开发者生态。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG43qiaSnWNcsFox0OopVNibYiaLcw864ZTHiaeGXH13AXrsRUl4glEu6fWhRFXh9Q7mpTHaf3mY68oxBQ/640?wx_fmt=png&from=appmsg)

图2 昇腾384超节点Atlas 900 A3 SuperPoD

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7kGiaCm52A4nLhD44jqLiaQUQBVk2YXXEicjbTXAnSP3YRtfpbfopZibOTzyiaO1EwRG02nJgJOoWicTbw/640?wx_fmt=png&from=appmsg)

图3 NE5000E 2+8集群系统

NVIDIA GB200 NVL72是NCS，那么昇腾384超节点就是思科CRS和华为NE5000E集群架构的续集，其中NPU计算单元机柜扮演 “线卡框 (CLC)”，“灵衢”高速光互联及交换单元扮演 “中央交换框 (CCC)” 。灵衢总线不仅提供了TB级的高速物理传输，更在协议层面实现了资源池化和统一寻址，这与电信集群通过NSR等技术实现控制平面统一和状态同步的理念异曲同工 ，另外，华为已将“灵衢”标准开放和建立了灵衢社区——试图构建一个“非NVIDIA”的AI算力生态联盟，合纵连横，以“电信级”的可靠性和“开放”的标准对抗NVIDIA的封闭体系。

3.3 阿里磐久AL128：多维解耦与非以太ALink互连

作为全球顶级的云服务商，阿里巴巴在2025云栖大会上发布的全新一代磐久AI Infra 2.0 AL128超节点服务器，代表了第三种哲学——通过灵活的架构解耦与支持开放标准的专用互连协议，实现极致的性能与性价比，具体技术实现如下：

① 分布式设计理念：磐久AL128采用灵活的模块化、多维解耦系统架构即CPU节点与GPU节点解耦、GPU节点与ALink SW节点解耦、算力节点与供电节点解耦，不仅可以兼容行业主流CPU、GPU、ALink SW芯片，还可以灵活支持主力芯片独立演进、CPU与GPU数量的灵活配比。与此同时以128卡为一个基本的液冷计算单元（AL128），采用前后舱分离设计——GPU计算节点在前，网络交换节点（ALink SW）在后。

② 物理结构：磐久AL128采用了GPU节点与ALink SW节点采用正交互连架构设计，实现高速链路极致低损耗，还减少了繁杂的cable布线和耦合，提高了系统的可靠性和可运维性。

③ 网络模块：支持三层的互联网络架构，具体如下：

超节点内Scale-up互联：单级交换，非以太ALink协议——以使用64端口的ALink Switch为例，每个ALink SW节点内置1-2颗ALink Switch芯片，16个GPU节点上的64颗GPU芯片来实现单级交换拓扑下的64颗GPU芯片Scale-up域内全带宽全互连，当然128端口的ALink Switch也类似。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7kGiaCm52A4nLhD44jqLiaQUvuJYGITahJ1ibUXtsXL5l5d16MpolPmxbPsCmZ6xDajJI2ONQBs6TJw/640?wx_fmt=png&from=appmsg)

图4：磐久超节点Scale-up互连拓扑图

超节点Scale-out网络：4张高性能网卡为每颗GPU提供400~800Gbps的Scale-out网络带宽，磐久AL128超节点服务器预留了25.6T~51.2Tbps的超节点间网络通信带宽。

数据中心互联DCN网络：在CPU节点上集成了一张400G~800Gbps的智能网卡，为GPU提供接入存储、数据库、数据预处理、数据计算加速等能力。

④ 关键技术创新之非以太ALink协议：支持UALink国际开放标准协议，也可支持行业主流GPU芯片的原生内存语义互连协议，如：NVLink、xLink、UB、xCN等。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG43qiaSnWNcsFox0OopVNibYiaficqg2ITJb71k1W1OicKM7zYKicFfB1qOjLbbeB9CTgQ7a4VIUIGd2lrA/640?wx_fmt=png&from=appmsg)

图5：阿里云磐久AI Infra2.0 AL128超节点服务器

如果说华为昇腾384超节点神似“集中的”CRS/NE5000E集群，那么阿里的磐久AL128则更像是一个“架构解耦”的、采用“专用高速总线（ALink）”的超级计算单元。它并没有试图用网工熟悉的“以太网交换机”去构建Scale-Up核心，而是清醒地认识到AI负载的特殊性，在Scale-Up层采用了非以太网的ALink协议（支持UALink开放标准）来保证极致性能，而在Scale-Out和DCN层再与开放的以太网生态进行衔接。

另外，磐久AL128将交换平面独立和采用单级直连的设计，可能有借鉴了骨干网核心节点从集中式交换（单框）向分布式交换（Fabric+线卡分离，CLOS架构）演进的思路？ 这种架构的优势在于结构清晰、延迟极低（单跳）、易于扩展（理论上增加SW节点即可），但也对线缆管理、大规模下的故障域控制提出了挑战。

表2：以下是三大超节点的参数对比

**特性**

**NVIDIA GB200 NVL72**

**华为昇腾384超节点**

**阿里磐久 AL128**

**核心哲学**

垂直整合，性能至上

系统工程，架构创新

**灵活解耦，专用互连，拥抱开放**

**计算单元**

72 Blackwell GPU + 36 Grace CPU

**384** 昇腾 NPU + **192** 鲲鹏 CPU

兼容多种AI芯片，**单柜支持128~144卡**

**最大规模（单单元）**

72 GPU

**384 NPU** (超节点单元)

**64 / 128 XPU (ALink** **Scale-up****域)**

**互联技术**

第五代 NVLink

灵衢总线 (Unified Bus)

**非以太ALink协议 (支持UALink)**

**单XPU带宽**

1.8 TB/s (双向)

**784 GB/s** (NPU-UB Switch)

**14T~28Tb (ALink互连带宽/GPU)**

**总带宽**

130 TB/s (GPU间)

TB级

Pb/s级 (Scale-Up带宽)

**网络拓扑**

机柜内全连接无阻塞矩阵

全对等高速互联

**单级交换拓扑 (Scale-Up)**

**物理设计**

单机柜液冷，功耗 >120kW

支持液冷

**多维解耦，正交互连，液冷 (350kW+)**

**生态系统**

封闭 (CUDA + NVLink)

逐步开放 (灵衢规范开放)

**开放 (Scale-Up支持UALink, Scale-Out兼容以太网)**

  

PART.04

  

开放的阳谋——ESUN联盟与以太网的终极之战

面对NVIDIA以NVLink构建的、性能强大但高度封闭的垂直生态，一场旨在“还网于民”的开放运动正在风起云涌。目前Scale-up市场百花齐放、百家争鸣，前序文章我们也分享过[字节Ethlink](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483830&idx=1&sn=9854cc0dea136df12e7fe9a8a319e621&scene=21#wechat_redirect)、[UALink标准联盟](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483845&idx=1&sn=1ca22137928bd5c401aca02c8f09ccdc&scene=21#wechat_redirect)、[博通SUE](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483859&idx=1&sn=805fb3ea86be7d9cf02999644f95055f&scene=21#wechat_redirect)，国内还有腾讯和信通院牵头搞的ETH-X，华为的灵衢总线的协议标准等，趁着OCP 2025年峰会结束不久，聊聊网工视角可能感兴趣的博通SUE的衍生变体——ESUN。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7kGiaCm52A4nLhD44jqLiaQUBcU9icYsq7Ooz9P9C1l5KJORiaZdicq174bcERbVk5Co5SZoeq4icepmWg/640?wx_fmt=png&from=appmsg)

图6：ESUN工作组（有NVIDIA，又有Broadcom）

在OCP 2025年峰会上ESUN（Ethernet for Scale-up Networking）联盟集体亮相，成员包括AMD、Arista、ARM、博通、Cisco、HPE、Marvell、Meta、微软、NVIDIA、OpenAI、Oracle等。ESUN是面向AI Scale-up的开放协议规范，目标挑战AI集群内部被NVIDIANVLINK等专有协议垄断的高速互联市场。有点意思的是ESUN创始成员居然有NVIDIA（作为私有协议的旗手），“星际之门”的主要金主OpenAI、Oracle、微软。

当然我们也乐见ESUN成为长期标准，以太网交换芯片的市场规模将大大增加（从带宽上来看Scale-up是Scale-out的十倍量级，Lighcounting等也预测Scale-up是光互联的重要增量），网工又可以继续再战开放以太网下一个辉煌十年。更多UEC（超以太网联盟）、ESUN和SUE-T（Scale-Up Ethernet Transport）细节可以查阅[上一篇文章](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483872&idx=1&sn=d26436f2f713535cbbaaa1bb3cf98ddf&scene=21#wechat_redirect)或者关注“AGI小咖”后续继续为您分享。

  

PART.05

  

从蓝图到现实——超节点落地案例

AI超节点已经走出实验室，在全球范围内的数据中心和行业应用中落地生根，创造着切实的商业和科研价值。

5.1 NVIDIA生态的市场主导地位

NVIDIA凭借其先发优势和强大的生态护城河在全球范围内高歌猛进：微软Azure已为OpenAI部署了超过4600个节点的GB200 NVL72集群用于训练和运行其最前沿的多万亿参数模型；新兴AI云厂商CoreWeave也利用GB200 NVL72帮助其客户Mistral AI实现了比上一代H200快2.5倍的模型训练速度。Oracle云基础设施（OCI）也选择了GB200 NVL72重新设计了云API以实现机柜级资源的自动化管理等。

5.2 华为昇腾384超节点广泛部署

2025年4月，中国电信全球首个商用智算昇腾超节点在粤港澳大湾区（韶关）算力集群正式发布上线。同时，在国家超级计算广州中心国内首批部署昇腾超节点，另外，鹏城实验室基于昇腾超节点（即昇腾384超节点架构）构建了国内首个 EFLOPS 级 AI算力集群“鹏城云脑”等。华为昇腾384超节点的应用已不再局限于互联网和科研领域，在能源行业、制造业、交通领域的应用也数不胜数。

5.3 阿里巴巴的云原生基石

阿里巴巴的磐久基础设施首先服务于其自身的“云+AI”战略，为通义千问（Qwen）系列大模型的训练和阿里云上庞大的AI应用提供了强大的算力支持 。据说中国80%的科技公司和一半的大模型公司都运行在阿里云上，这背后离不开磐久等基础设施的支撑。

  

PART.06

  

今天的超节点是终点还是沿途驿站？

梦回“AGI小咖”在做某运营商海外骨干网的三年滚动规划中有一次也遇到过集群化部署VS大容量单机的双雄解决方案激烈PK——印象中是2019年规划2020年工程海外全球骨干网架构调整之美洲两大核心节点替换升级和演进规划投资：

一方考虑持续发挥CRS-16余晖和现网CRS系列资产保值，部署CRS-16 400G的2+3集群（即2个交换框+3个线卡框），保留后续CRS-16系列横向端口扩展能力，同时现网核心节点CRS系列过往运行、运营、运维口碑还可以；

另外一方则考虑用最新稳定成熟的大容量单机产品如NCS 6000系列2T大容量高密单框，44RU机箱，印象中最大可扩容到96T，替代CRS-16 400G的即使未来扩展到2+4集群（2个交换框+4个线卡框），除了避免2+4集群高能耗、运维复杂度高、庞大的物理空间占用外，还带来了全球骨干网架构的简洁、高效、预留更多未来横向扩展的空间以及异构大容量单机增强架构的韧性可能，当然海量数据交付也给大容量单机的容量、性能、稳定性、可用性等方面提出不小的挑战。

最后多方博弈、综合评估的结果最终敲定选择采用大容量2T单机替代400G集群，同时也为未来三年全球骨干网的演进指明了方向。

而与国外形成鲜明对比的是之后的两年，国内骨干网核心节点的集群化部署如雨后春笋般拔地而起，例如NE5000E、NE9000E集群在运营商骨干网省级核心节点、汇聚节点、城域核心节点等成功中标和落地部署。

今天的超节点，无论是NVIDIA GB200 NVL72还是华为昇腾384超节点，本质上都是一个“GPU集群”，是为了突破单个服务器（通常是8卡）的计算和通信瓶颈而诞生的。然而，它们也付出了巨大的物理代价：惊人的功耗、复杂的液冷系统、庞大的物理空间。

面相AGI蓝图，当前多机柜、高功耗、运维复杂的超节点形态是AI infra的终点，还是通往AGI之路沿途其中一个璀璨夺目的驿站呢？

随着3D堆叠、芯粒（Chiplet）和硅光子（Silicon Photonics）等技术的成熟，特别是像阿里磐久AL128架构中探索的CPO/NPO（共封装/近封装光学）技术将光引擎直接集成到计算芯片封装内部，我们完全有理由相信，未来会出现性能更强大的“单体”AI计算单元（如AGI小咖所叙的1台顶配2T大容量单机顶1个400G集群）。或许在不远的将来，一个单机柜、甚至一个单系统（Single System）所集成的AI算力、内存和I/O能力，就将相当于今天一整个数据中心（Row）的规模。

届时会不会像“AGI小咖”亲历骨干网架构规划从400G集群演变到2T大容量单机一样，当“单体”的能力足够强大时，“集群”的复杂性便会成为它被淘汰的第一个理由。“走过千山万水，仍需跋山涉水。” 探索AGI时代终极算力形态的征程依然漫长。

AI超级计算机不知什么时候会降临，当前AI时代超级“单体”——10月29日英伟达成为首家市值超过5万亿美元上市公司，另外在刚刚过去的GTC 2025年秋季场，英伟达创始人兼CEO黄仁勋透露Blackwell GPU已出货600万个，与此同时公司已获得截至2026年的累计5000亿美元订单（含下一代Ruben平台），而潜在超级“单体”——OpenAI通过梯云纵、左右手互博战略今年也对外投资了5000亿美元，未来超万亿美元的明星公司。

AGI时代新技术日新月异、百花争放、百家争鸣，最先享受到AI时代红利还是“卖铲人”——GPU、光模块三剑客、内存公司市值屡创新高，您觉得呢？欢迎评论区留下您的判断？

![](https://mmbiz.qpic.cn/mmbiz_png/geTBS8ItJmFHVQJEtITjKRq2icywXqq0IMZ1uvFicrffbcmMghGibqOPwLVrib1Z6YSXpMfiaxRAbt2GS7P3kySqrYg/640?from=appmsg&wx_fmt=png)

往期推荐

[媲美英伟达下一代GPU Scale-up：字节版NVLink重塑MegaScale万卡集群网络？](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483830&idx=1&sn=9854cc0dea136df12e7fe9a8a319e621&scene=21#wechat_redirect)

[博通一统以太网江湖阳谋：SUE一超多强（字节Ethlink、NVLink与UALink）？](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483859&idx=1&sn=805fb3ea86be7d9cf02999644f95055f&scene=21#wechat_redirect)

[字节跳动MegaScale万卡集群复盘与推演](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483697&idx=1&sn=71a3612b974677097ef812a9e1be1e70&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/9iayHx33cLHrceP0RuwoDzEnYOrBZkJiaTDwczjU0UiaQvquFcdhGhwEZ0aPxXzh0YYgNGE46AyLfAPKUX4DJJx0w/640?from=appmsg&wx_fmt=png)

![](https://mmbiz.qpic.cn/mmbiz_png/TkA7T86sgEn1v0LCuO9g39gh5rExLPIm57UJdsm13oL04aW7dJofRaRCdFzO1kBq4lcRDiclQS3rDRXWWicJID8g/640?wx_fmt=png)

![](https://mmbiz.qpic.cn/mmbiz_png/diaanEgqrnsJYMY7lLbKsRiays0u1nq7EiaEHibejrjBuIx7MWJictjEEZH5IbCgX1KbT8Q7cC56GJLXP9OY2e7wnIA/640?wx_fmt=png)

欢迎点个在看您最好看