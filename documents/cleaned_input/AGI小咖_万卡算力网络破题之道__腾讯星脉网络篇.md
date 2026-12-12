---
eid: aa17a70cf589
is_stale: false
matched_chains:
- core:NVLink
- pcb:CCL
priority: 8
research_type: T2
source_account: AGI小咖
strategic_alert: false
triage_date: '2026-02-01 19:48:37'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/UPhWkN3gKG7f7y68IR7hTrPy3CoaicVX6k88W8o8GhAGeTfQ8kOeEOR0kSQSXZknluHySnicSKjvpMb70rNDqt0Q/0?wx_fmt=jpeg)

万卡算力网络破题之道——腾讯星脉网络篇
===================

原创 云网智策 云网智策 [AGI小咖](javascript:void\(0\);)

在小说阅读器中沉浸阅读

【—AGI小咖—账号战略升级提醒】洞察AGI时代，架构先行。本账号聚焦AI时代算力集群与芯片架构挑战，欢迎持续关注！前期我们分享了百度百舸、阿里HPN智算网络的组网架构，本期从腾讯星脉网络的视角谈谈其如何利用“多轨道”、“TCCL+GOR”端网融合协同设计来破解万卡集群网络面临的哈希极化、拓扑盲点和拥塞抖动等核心难题的。

一：万卡集群的网络挑战
===========

随着AI大模型参数规模从千亿向万亿发展，单独的计算芯片和存储芯片已无法满足AI大模型对参数量和计算量的需求，成为了制约 AI 技术发展的“算力墙”和“存储墙”两大瓶颈，那么如何构建适配大模型算力的高性能网络，突破现有Scale-Out架构的瓶颈，已成为智算时代亟待解决的关键技术难题。关于万卡集群算力网络所面临的核心网络诉求的详细描述请查阅前序文章：《[万卡算力瓶颈破题之道：深度解析阿里](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483683&idx=1&sn=adcaf97838b5a80528fdc34bafb6e76f&scene=21#wechat_redirect)[HPN 7.0](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483683&idx=1&sn=adcaf97838b5a80528fdc34bafb6e76f&scene=21#wechat_redirect)[网络架构](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483683&idx=1&sn=adcaf97838b5a80528fdc34bafb6e76f&scene=21#wechat_redirect)》、《[万亿参数的](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[“](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[神经中枢](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[”](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[：深度拆解百度从万卡到十万卡集群的智算网络进化史](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)》

二：星脉网络AI infra基础设施核心组件
======================

为应对上述挑战，腾讯星脉网络（Astral Network）提出多轨道和端网协同优化方案，具体如下：

2.1 多轨道（Multi-Rail）网络架构
-----------------------

星脉网络为超大规模GPU集群构建了高带宽、多轨道的物理网络基础设施，其核心特征是多轨道（Multi-rail）：

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7f7y68IR7hTrPy3CoaicVX6I1Kic2XU1MDLib0JOIqBckK3o1n53Cu9kHuHDAVDIN6TfTPLLtn1lEiaw/640?wx_fmt=png&from=appmsg)

图1：星脉网络多轨道集群设计

**服务器接入层面**：每个服务器均配有 8 个端口速率为 400 Gbit/s 且支持基于融合以太网远端内存直接访问技术 （RoCE） 的网卡 （NIC）。每个双端口网卡通过同轨道的Leaf层交换机与其他服务器的同序号网卡实现互联。如图1所示，第一台服务器的NIC1到第二台服务器的NIC1的流量通过Rail 1交换机传输。网卡支持RoCEv2 协议，并且使能优先级流量控制 **（PFC）**和动态水线的数据中心拥塞控制机制**（DCQCN）**实现无损网络。

**经典的Clos架构：**通过二层（Spine） 交换机实现一层（Leaf） 交换机的全互联，最终形成一个两层的多轨道网络拓扑。

2.2 TCCL和GOR端网协同
----------------

星脉网络端网协同两大核心组件：运行在 GPU 服务器上的拓扑感知集合通信库 （TCCL）和管理 RoCE 网络中流量路由的全局优化路由器 （GOR）。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7f7y68IR7hTrPy3CoaicVX6nsxqaF6vib7KXBmkKib3YMaobgicb2wxCwIG1XEFRzicZkyXiaeeOiaZzKdw/640?wx_fmt=png&from=appmsg)

图2：星脉网络TCCL和GOR的端网协同

**TCCL**：部署于GPU服务器端，实时感知LLM训练的并行策略与网络的物理拓扑，在通信发生前，进行精细化的静态路径规划即路径预规划。

**GOR** ：作为全局网络拓扑的集中式控制器，实时监控全网状态，负责动态调整流量路径，主动规避拥塞和处理故障。

### 2.2.1 TCCL：端侧的静态优化与智能执行

当前主流集合通信库（如NCCL）依赖默认的输入服务器顺序决定集合通信路径规划的局限性，TCCL做了三大核心优化：

1.**基于拓扑的路径规划**：TCCL从GOR获取全局网络拓扑信息，在规划AllReduce等集合通信操作时，严格遵循以下原则：

①**轨道亲和性**（Rail Affinity）与**Block亲和性**原则；

②在同一轨道和同一Block内通信优先；

③最大化本地流量，最小化跨Spine核心层的流量。

2.**异构网络****并行通信**：鉴于NVLink和RoCE网络的传输延迟分别为200 ns和4μs，整个集合通信网络的通信受限于RoCE网络。因此，TCCL专门设计了**动态滑动窗口机制**TCCL，实时识别服务器内部的NVLink通道和外部的RoCE网络通道的带宽和延迟，在在集合通信粒度上动态切片TP  AllReduce，将每个GPU上要传输的消息分为两个部分，分别用于NVLink通道和RoCE网络通道，实现两个通道之间的动态协同，从而最大化的释放和压榨可用带宽资源。

3.**哈希正交与冲突避免**：为了从源头彻底消除ECMP哈希冲突，在建立RoCE QP（Queue Pair）连接前，TCCL利用从GOR上获取交换机的精确哈希算法模型，TCCL会主动为并行的多个大象流计算并分配一组能实现哈希正交（Hash Orthogonal）的源端口号，从而确保经过ECMP哈希计算后的流量，能被均匀地映射到不同的物理链路上。

### 2.2.2 GOR：全局的动态感知与智能调度

GOR是如何将一次完整的“感知\-决策\-执行”调度周期压缩到一个LLM训练迭代（约10-30秒）内，我们一起一探究竟：

1.**实时监控与毫秒级告警**：GOR主要依赖ECN（显式拥塞通知）进行拥塞检测能力，通过设定精细的三级告警阈值（例如，基于ECN标记数量的持续时间或频率），实现毫秒级的拥塞事件识别。

2.**拥塞流识别与定位**：一旦触发告警，GOR联动sFlow等工具，对拥塞端口的流量进行采样，通过分析数据包的五元组信息，快速、精准地识别出导致拥塞的Top-N大象流。

3.**智能重路由决策**：

○**路径探测**：查询全局有效可达网络拓扑图，结合Telemetry实时采集的链路负载情况，挑选可达目的地的所有备选ECMP路径。

○**沙盘推演**：利用内置的**ECMP哈希算法模拟器**，将备选路径叠加流量后在模拟器进行仿真模拟和效果呈现。

○**递归验证**：在路径确定下发前，GOR会进行递归验证以确保新路径上的中间经过的所有链路在叠加承载新增流量后，链路负载控制在安全阈值（如75%）以下，避免人为产生二次拥塞。

4.**路径更新无感知**：GOR通过控制通道向源服务器的TCCL下达指令更新特定流的源端口，确保TCCL在下一次传输时使用新端口，流量被无感知地切换至新路径上，并且整个拥塞化解过程所耗费的时间控制在一次训练迭代内闭环。

### 2.2.3 GOR与TCCL协同工作机制推演

**正常场景**下TCCL从GOR获取拓扑信息进行静态路径优化规划，并执行通信；而GOR则在后台静默监控，提供必要的信息支持，那么故障场景下GOR控制器是如何借助ECN拥塞检测能力与TCCL进行联动呢？请看一下推演：

1.**拥塞感知与告警**：GOR控制器基于ECN标记数，通过精细化阈值实时监控全网，一旦检测到链路拥塞触发毫秒级告警。

2.**拥塞识别与定位**：告警触发后，GOR和sFlow流量采样协同机制，基于五元组信息精准识别并定位造成拥塞的大象流。

3.**最优路径计算与****沙盘推演**：GOR探测所有备选路径和利用哈希算法模拟器进行“沙盘推演”计算出来的新路径，再通过递归验证确保新路径避免出现人为制造二次拥塞。

4.**路径更新与流量调度**：GOR通过控制通道向源端服务器的TCCL下发指令，TCCL接收后执行对目标拥塞流量的源端口的修改从而引导流量去往新的路径上。

三：架构横向对比与行业实践
=============

3.1 与阿里HPN、百度AI网络的对比
--------------------

**阿里HPN**：采用“非堆叠双TOR”和“双平面”、“单层千卡、两层万卡”物理组网设计从物理层面消除哈希极化，同时通过端网协同优化来实现整体无损网络效能提升。例如μFab方案通过支持μFab-E的智能网卡与交换机的联动实现网卡级智能限速及动态路径选择，同时利用端侧HPCC高精度拥塞控制算法来进一步实现端侧流控参数的精细化调优，更多细节可以参考前序文章《[万卡算力瓶颈破题之道：深度解析阿里](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483683&idx=1&sn=adcaf97838b5a80528fdc34bafb6e76f&scene=21#wechat_redirect)[HPN 7.0](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483683&idx=1&sn=adcaf97838b5a80528fdc34bafb6e76f&scene=21#wechat_redirect)[网络架构](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483683&idx=1&sn=adcaf97838b5a80528fdc34bafb6e76f&scene=21#wechat_redirect)》、

**百度****百舸**：在多轨道组网和两层CLOS架构层面跟腾讯星脉网络有点类似，在用拥塞控制层面，利用**自适应路由（Adaptive Routing, AR）****、****HPN控制器、DDC、PD 分离和 EP 并行**这一套组合拳来实现全局拥塞控制和端网协同，更多细节可以参考前序文章。《[万亿参数的](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[“](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[神经中枢](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[”](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)[：深度拆解百度从万卡到十万卡集群的智算网络进化史](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247483668&idx=1&sn=38275789736dda3243a8d00bfcbcde3e&scene=21#wechat_redirect)》

**腾讯星脉**：在经典的Clos物理架构之上，通过TCCL与GOR两大控制器实现端网协同，从而达到精细化的全局调度和主动拥塞管理的目的。

3.2 对标Meta：模型\-芯片\-网络协同设计的启示
----------------------------

接下来从全球范围内的行业巨头Meta自研AI芯片MTIA的规模化实践中寻找更多智算网络基础协同设计的理念答案：

**模型\-芯片\-网络协同设计是核心**：Meta成功的关键在于**协同设计（Co-design）**，不仅将AI模型（推荐模型DLRM）、自研AI芯片（MTIA）及网络基础设施三者作为一个整体进行联合优化，从而打破了打破计算、通信与应用之间壁垒。

**自动化调优（Autotuning）是****刚需**：面对海量模型、复杂的硬件参数（如MTIA独特的SRAM/LPDDR内存层级）和网络拓扑，Meta构建了强大的自动化调优框架，用于寻找模型分片、数据放置、算子融合、批处理大小等最佳参数组合，从而最大化释放大规模网络集群的潜力。

3.3 面向未来的挑战
-----------

随着AI集群规模向十万卡乃至百万卡级别演进，以及以MoE（Mixture of Experts）和DeepSeek为代表的新型模型架构的出现，引入了密集All-to-All通信范式，极大地增加了网络流量的复杂性和不可预测性，面对新的挑战，TCCL和GOR又如何继续发挥端网协同的作用，实时处理海量监控数据、完成日益复杂的全局路径计算并秒级下发调度指令的要求，并且将整个拥塞化解过程所耗费的时间控制在一次训练迭代内闭环。以上几个问题或许在新的星脉网络架构中得以解决，期待在不久的腾讯生态峰会上更多的分享和探讨。【AGI小咖：洞察AGI时代，架构先行】本文由【AGI小咖】原创。您的转发、在看和点赞是对我们最大的支持！欢迎留言讨论。

修改于