---
eid: e626a6816256955b4a967f35d746750633752383
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
面向AI高性能网络关键技术：Scale Out（横向扩展）技术


提醒：更新下载，已领请忽略！

数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。

之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。

——以下正文——

本文来自“2025年AI网络技术白皮书”，系列文章：

[面向AI高性能网络关键技术：Scale Up（纵向扩展）技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761598&idx=1&sn=e9db8944a09482fa3b900b56276188d2&scene=21#wechat_redirect)

[AI网络架构变革与性能演进分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761597&idx=1&sn=995867378dd151c8660f9903d4f33da5&scene=21#wechat_redirect)

[面向AI高性能网络关键技术：UALink技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761619&idx=1&sn=6f9acc71662e9e5a3bca5ff0fd4df184&scene=21#wechat_redirect)

[面向AI高性能网络关键技术：4种新型互连技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761626&idx=1&sn=353c69eeecd5e3b69d3ae81f1ae68785&scene=21#wechat_redirect)

[面向AI高性能网络关键技术：超节点（SuperPod）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761695&idx=1&sn=e6741f20d9575509e4758406fcf94893&scene=21#wechat_redirect)


在面向大模型训练的AI集群中，InfiniBand凭借其高带宽、低延迟和原生RDMA能力，成为英伟达等厂商构建高性能训练网络的首选Scale Out（横向扩展）互连技术。

1、IB架构与协议栈

集群结构上，InfiniBand与NVLink、NVSwitch协同构建三层通信架构：

●节点内通信：依赖NVLink或NVSwitch,实现单节点内GPU间的高速互联；

●节点间通信：通过InfiniBand网络实现跨服务器GPU通信，支撑分布式训练；

●多节点组网：使用InfiniBand交换机(如Quantum、Spectrum)构建Fat-Tree或Dragonfly拓扑，确保通信性能和扩展性。

在DGX系列中，一台服务器内部的8块GPU通过NVSwitch实现全互联，每台服务器配备多个HDR或NDR InfiniBand网卡，提供最高达800 Gb/s的通信带宽。服务器间通过InfiniBand Spine-Leaf网络结构连接，构建成标准的两层Fat-Tree或Dragonfly+拓扑网络，以保障任意GPU对任意GPU的高带宽、低阻塞通信。

InfiniBand的技术优势包括原生支持RDMA与零拷贝通信，避免CPU参与，大幅降低延迟；具备端到端通信可靠性机制(E2E Reliability),无需依赖软件协议重传；通过Subnet Manager管理网络拓扑、路径与服务等级，实现可编程与集中调度。

InfiniBand采用分层协议栈设计，与OSI模型类似但针对高性能场景进行了优化：


物理层：定义高速串行传输接口，支持多速率(HDR、NDR、XDR)和编码方式(NRZ、PAM4),确保高速稳定的信号传输。

链路层：负责数据帧的组装、流量控制、错误检测(CRC校验)和虚拟通道管理。虚拟通道允许在同一物理链路上划分多个逻辑通道，实现流量隔离和优先级管理，避免热点和拥塞扩散。链路层还保证数据传输的可靠性和有序性，是InfiniBand实现端到端高性能通信的基础。

网络层：网络层实现数据包的路由与路径选择功能。InfiniBand支持多种拓扑和多路径路由策略，包括静态路由和自适应路由，以提高网络负载均衡和容错能力。

传输层：传输层是协议栈的核心，提供多种通信服务类型：可靠连接(RC,Reliable Connection),面向连接，确保数据有序且无丢失(需确认),适合大多数训练同步通信；可靠数据报(RD,Reliable Datagram),无连接，支持多目标通信(需确认);不可靠连接(UC,Unreliable Connection),面向连接，不保证交付(无需确认);不可靠数据报(UD,Unreliable Datagram),无连接，不保证交付(无需确认)。

InfiniBand协议栈从物理层到传输层全栈自研，内置RDMA与流控机制，保证硬件层面端到端的高效和可靠。

2、关键技术与带宽演进

InfiniBand的核心优势之一是其底层通信协议中原生集成了RDMA机制，无需操作系统介入，即可通过GPUDirect技术实现节点之间的GPU直达通信，极大减少延迟与内存拷贝开销，是大规模训练任务通信效率的关键保障。

(1)RDMA与GPUDirect

InfiniBand专为高性能通信设计，不依赖软件协议堆栈即可提供低延迟、零拷贝的数据交换路径。通过GPUDirect RDMA技术，网卡可以直接访问GPU,跳过CPU和主内存，从而降低通信延迟至微秒级，并释放主机资源用于计算。

(2)拥塞控制与链路可靠性机制

InfiniBand的另一个核心特性是其端到端的通信可靠性机制，协议层自带包序列管理、确认与重传机制，确保每个数据包都可靠送达，这一点使其在应对大规模GPU同步通信中的网络抖动和丢包问题上表现更优。同时它还支持服务等级与虚拟通道机制，用于多租户隔离和流量调度；自适应路径选择与FEC,增强网络弹性与稳定性；以及Subnet Manager,可控制拓扑路径、拥塞点规避与QoS策略。

(3)带宽演进

InfiniBand的物理层带宽已历经数代跃升，从早期的10Gb/s到最新单端口800Gb/s:


3、InfiniBand与以太网

在实际部署中，InfiniBand与以太网形成互补关系。二者的核心差异主要体现在协议架构、性能稳定性与管理方式等方面：


在以太网生态逐步引入RoCEv2、CXL互联协议的背景下，也出现了InfiniBand与以太网融合的趋势，例如英伟达Quantum-2同时支持IB与Ethernet。

4、RoCEv2技术

RoCE是一种通过以太网网络进行远程直接内存访问的网络协议。和InfiniBand协议一样，RoCE协议通过发送方直接将数据写入接收方的内存中，无需经过接收方的操作系统内核，从而实现高带宽，低延迟的数据传输。RoCE协议可以无缝地集成到已有的以太网网络架构中，而无需更换交换设备，因此得到了产业界的广泛支持。

5、高性能RDMA技术

目前RoCE的主流版本有两个：RoCEv1和RoCEv2,分别由IBTA于2010年和2014年推出。RoCEv1在网络层和传输层复用了InfiniBand协议，仅在链路层使用以太网协议，允许在同一以太网广播域中的任意两台主机之间进行通信。而RoCEv2则将协议扩展到了网络层，这意味着RoCEv2数据包可以被现有以太网协议设备路由，进一步提高了与现有设备的兼容性和适用范围。因此，在现代智算网络中，RoCEv2取代了RoCEv1,成为和InfiniBand一样的主流RDMA网络协议技术。


RoCEv2通过以下特性实现高性能数据传输：

零拷贝数据传输：应用程序可直接访问远程内存，绕过操作系统内核，减少数据拷贝次数(从传统TCP/IP的4次拷贝降至1次),显著降低CPU开销。在100Gbps网络下，RoCEv2的端到端延迟可低至1微秒以内，优于TCP/IP的10-20微秒。

高效协议栈：基于UDP封装，省去TCP的连接建立、拥塞控制等开销，保持以太网帧格式不变，便于网络设备处理。支持大规模并发连接，单网卡可支持数百万个活跃队列对，满足微服务、容器化环境的高并发需求。

内核旁路：RoCEv2通过用户态驱动直接操作网卡硬件，避免了内核上下文切换。每次通信可节省约2000个CPU时钟周期，这对于高频交易等场景至关重要。


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
