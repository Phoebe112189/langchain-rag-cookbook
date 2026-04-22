---
eid: b57ec656f7b10623f4aa6628f0981933357b0373
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
UALink 1.0对比NVLink 5.0、UB-Mesh


参考阅读：

*   [Synopsys推出业界首个超以太网和UALink IP解决方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501698&idx=2&sn=2f42e63353d9356f5022b9b5929949e6&scene=21#wechat_redirect)

*   [GPU互连新标准：UALink联盟能否打破NVIDIA垄断？](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500722&idx=1&sn=1787c11fdfb13055531bcd045824dabb&scene=21#wechat_redirect)

*   [UALink（Ultra Accelerator Link）（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496731&idx=2&sn=44d2d25626907ffa7bc799b91490f3f1&scene=21#wechat_redirect)

*   [UB-Mesh：一种分层局部化的n维全互连数据中心网络架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503202&idx=1&sn=3b6e86f8a6fdfa2bace891a8e570b281&scene=21#wechat_redirect)

*   [NVlink：突破AI与HPC的数据传输瓶颈](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494687&idx=2&sn=511fa0e78e19b8c71a7818089a421600&scene=21#wechat_redirect)

*   [AMD携手Broadcom，PCIe Gen7交换机与AFL技术，剑指NVIDIA NVLink](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494231&idx=2&sn=b91a3043bc7a754d07f281106fcdae79&scene=21#wechat_redirect)


下载UALink\_200 Rev 1.0 Specification：

https://ualinkconsortium.org/specification/

UALink 1.0

系统架构

*   多节点加速器系统：规范设计用于实现加速器间的低延迟、高效通信，支持多节点系统架构。

*   系统节点定义：每个节点包含一个或多个主机CPU及一个或多个加速器，节点内部采用特定互连技术（如CXL、PCIe、XGMI）。

*   加速器配置：系统包含M个加速器，每个加速器具有N个对称端口，流量可均匀分配至所有端口。

*   操作系统管理：每个系统节点（称为“OS域”）通常由单一操作系统镜像管理。

*   UALink交换机：用于加速器间的连接。

*   Pod（群集）：由UALink和交换机物理连接的所有加速器和交换机的集合。

*   虚拟Pod（虚拟群集）：Pod的非重叠分区，内部加速器可通信，外部隔离，通过交换机端口划分实现。

*   最大加速器支持：UALink交换机支持最多1024个加速器的直接load/store访问。

*   跨节点访问：一个节点内的加速器可访问其他节点中加速器的内存或主机内存，但主机无法访问远程节点内存。

*   限制：当前版本不支持设备连接交换机，也不支持网络内计算、内存内计算或近内存计算。


协议栈

*   协议栈结构：包括UALink协议层接口（UPLI）、数据链路层（DL）和物理层。

*   UPLI通道：


*   请求通道（Req）：含信号如\`ReqSrcPhysAccID\`（源加速器ID，10位）、\`ReqDstPhysAccID\`（目标加速器ID，10位）、\`ReqPortID\`（端口ID，2位）、\`ReqCmd\`（命令，6位）、\`ReqLen\`（长度，6位）、\`ReqAddr\`（地址）、\`ReqTag\`（标签）。


*   读响应/数据通道、写响应通道、发起者数据通道，各具特定信号。


*   事务类型：支持读、写、供应商自定义命令、UPLI写消息请求和原子操作。

*   寻址方式：支持系统物理地址（SPA）和网络物理地址（NPA），可选扁平全局寻址。

*   路由：基于源和目标标识符。

*   分叉：一个UALink站点含4个lane，可配置为1个x4、2个x2或4个x1端口，Pod内分叉方式一致。

*   时分复用（TDM）：\`ReqPortID\`控制分叉链路路由及UPLI接口的TDM，各通道TDM周期独立。

*   信用返回接口：每通道含4个\`CreditVld\`位和1个\`CreditVldParity\`校验位，控制字段独立校验。

*   错误处理：定义UPLI控制错误及其处理机制。

*   掉线模式：事务层（TL）和UPLI可进入掉线模式处理错误。

*   隔离模式：链路故障后，UPLI发起者可进入隔离模式，避免生成新流量。

*   重置信号：\`UPLIReset\_N\`为低电平有效重置信号，可随时置位。


事务层（TL）

*   Flit大小：64字节。

*   Flit结构：分为上、下Half-Flit，每Half-Flit含多个4字节扇区。

*   Flit排序与打包：定义打包规则及示例。

*   地址缓存：含发送（Tx）和接收（Rx）地址缓存，基于目标加速器ID索引，用于压缩请求。

*   流控制：TL Flit可携带流控制（FC）指示。

*   安全特性：支持加密，可选完整性保护，通过Tag Half-Flit携带认证标签。


数据链路层（DL）

*   Flit打包：TL的64字节Flit打包为DL的640字节Flit。

*   DL Flit格式：含5个段，每段为整数个扇区，附带段头（SH）和CRC校验。

*   DL消息服务：提供基本消息和控制消息，支持速率通告、ID查询等，含UART通信机制。

*   链路级重传：基于640字节Flit实现。

*   链路状态：包括DL空闲、DL NOP等状态。

*   错误检测：通过CRC校验检测Flit错误。


物理层

*   接口：连接数据链路层与物理介质。

*   编码：采用64B/66B块编码。

*   调和子层（RS）：管理DL Flit到PCS码字的对齐，处理对齐标记（AM）的插入与检测。

*   数据速率：支持100GBASE-R、200GBASE-R、400GBASE-R、800GBASE-R。

*   前向纠错（FEC）：用于错误校正。

*   Lane去偏斜：通过对齐标记实现。

*   交织：支持4路、2路、1路交织。

*   链路故障信令：定义故障信令机制。


安全性（UALinkSec）

*   目标：为虚拟群集内加速器间数据提供机密性及可选完整性（含重放保护）。

*   加密：基于每个UALink事务。

*   字段加密：请求中地址\[17:2\]、UPLI事务ID Tag和ASI，响应中仅加密UPLI事务ID Tag。

*   密钥管理：每个端口维护活动和备用主密钥，支持密钥派生和交换。


可管理性

*   UALink Pod控制器：管理Pod。

*   虚拟Pod管理：支持创建和配置。


交换机要求

*   功能：中继加速器间的请求和响应。

*   连接：端口仅连接加速器，不支持交换机间互连。

*   通信模式：单播中继。

*   流控制：确保缓冲区空间不限制请求和响应。

*   非阻塞架构：端口间流量独立。

*   路由表：根据目标加速器ID确定出口。

*   延迟目标：128 lane交换机空载端到端延迟<200ns。

*   性能目标：核心维持200Gbps后FEC线路速率。


NVLink 5.0


总体性能

*   双向带宽：每GPU 1.8 TB/s。

*   最大GPU数量：576个。

*   性能对比：比PCIe Gen 5快14倍。


链路规格

*   链路数：每GPU 18条。

*   链路速度：每方向100 GB/s，双向200 GB/s。

*   信令速率：约50 Gbit/s每差分对。

*   编码：PAM4，相较NRZ数据量翻倍。

*   子链路：每子链路含4个差分对，双向通信。

*   差分对数：每GPU 72个（18子链路×4）。


NVLink Switch

*   规模：支持576个GPU无阻塞互连。

*   交换容量：14.4 TB/s。

*   端口带宽：双向100 GB/s。

*   SHARP引擎：加速规约和多播。

*   系统示例：GB200 NVL72（72 GPU，130 TB/s带宽）。

*   端口数：每芯片144个NVLink端口。


物理层

*   传输介质：机架内铜基串行互连，线缆长度<4米。

*   机架间扩展：OSFP光模块，支持400G/800G，或InfiniBand Quantum-X800（800 Gb/s）。


能效

*   功耗效率：1.3 pJ/bit，比PCIe Gen 5（6.5 pJ/bit）高5倍。


协议与功能

*   缓存一致性：支持GPU与CPU（Grace CPU）间内存共享和原子操作。

*   RAS引擎：用于自检和AI预测性维护。

*   安全性：支持数据传输加密。


物理实现

*   形式：SXM（如B200）和PCIe（如H200 NVL PCIe Gen5）。

*   系统示例：HGX B200通过NVLink完全互连。


关键演进

*   带宽提升：较NVLink 4.0每链路带宽翻倍，链路数不变，得益于信令效率和编码优化。


UB-Mesh

核心架构与拓扑

*   nD-FullMesh拓扑：不同于传统对称带宽数据中心，采用分层局部化网络，利用LLM训练数据局部性。

*   设计原则：优先短距离直接互连，减少数据移动距离和交换机使用。

*   递归构建：从板上1D全网格，扩展至机架内2D、跨机架3D、楼层4D及更高维度全网格。

*   物理映射：支持多种NPU组织形式。

*   成本优化：最大化直接线缆互连，减少高带宽交换机和光模块需求。


UB-Mesh-Pod实现

*   拓扑：基于4D-FullMesh。

*   硬件组件：


*   NPU：AI计算单元，配备2个UB IO控制器，提供x72 UB通道。


*   CPU：主机程序执行，配备1个UB IO控制器，提供x32 UB通道。


*   LRS（低基数交换机）：x72 UB IO容量。


*   HRS（高基数交换机）：x512 UB IO容量，用于Pod级交换。


*   NIC：网络接口卡。


*   统一总线（UB）：支持灵活IO带宽分配和资源池化。

*   全路径路由（APR）：管理数据流量，结合拓扑感知性能增强和64+1备份设计。

*   扩展性：支持高达8K NPUs。


统一总线（UB）互连

*   特点：统一互连方式，区别于传统PCIe、NVLINK等技术。

*   优势：提升IO分配灵活性，支持对等通信和跨层优化。


全路径路由（APR）

*   机制：结合源路由、结构化寻址、线性表查找和无死锁流控制。

*   实现：源路由通过8字节SR头（含4位ptr和12位位图）实现，TFC算法仅用2个VL资源确保无死锁。


容错机制

*   自愈系统：链路失效时切换备用路径，NPU失效时激活备用NPU（64+1设计）。

*   快速恢复：通过直接通知技术实现。


性能优化

*   集体通信：拓扑感知算法，如Multi-Ring（All-Reduce）、Multi-Path All2All。

*   CCU单元：卸载集体通信任务，支持HBM读写和在线数据归约。


成本与性能

*   成本效益：相比Clos网络，高基数交换机减少98%，光模块减少93%，系统成本提升2.04倍，网络成本占比从67%降至20%。

*   性能表现：LLM训练任务性能下降<7%，线性扩展率>95%。

*   可用性：MTBF 98.5小时（Clos 13.8小时），可用性98.8%（Clos 91.6%），优化MTTR后可达99.78%。


可扩展性

*   当前：支持8K NPUs。

*   未来：可演进至5D或更高维度。


与其他拓扑比较

*   3D-Torus：UB-Mesh更高效支持all-to-all通信。

*   6D Torus：UB-Mesh提供更高NPU间带宽，适应复杂通信模式。


对比表格

1\. 系统架构

特性

UALink 1.0

NVLink 5.0

UB-Mesh

架构类型

多节点加速器系统，支持Pod和虚拟Pod分区

GPU中心架构，分层拓扑（如GB200 NVL72）

nD-FullMesh拓扑，分层局部化设计

核心组件

主机CPU、加速器、UALink交换机

GPU、NVLink Switch、Grace CPU

NPU、CPU、LRS/HRS交换机、NIC

节点定义

1+主机CPU，1+加速器，单一OS域

GPU为主，含CPU支持

NPU为主，CPU辅助

目标应用

加速器间低延迟通信

GPU高性能计算（如AI、科学计算）

LLM训练优化，利用数据局部性


2\. 链路与物理层

特性

UALink 1.0

NVLink 5.0

UB-Mesh

链路数量

x1, x2, x4 可分叉配置

每GPU 18条链路

nD-FullMesh，数量取决于维度和节点数，强调直接互连。UB-Mesh-Pod为4D-FullMesh，机架内和机架间为2D-FullMesh。

链路带宽

每Lane 106.25Gbps 或   212.5Gbps，取决于配置

每链路双向200 GB/s（单向100 GB/s）

高带宽短程通信，低带宽长程通信。NPU提供x72 UB通道。

信令速率

每Lane 106.25 Gbps 或 212.5 Gbps

50 Gbit/s每差分对


编码方式

64B/66B

PAM4


物理介质

铜缆 (支持如 200GBASE-KR1/CR1 等标准)

机架内铜缆（<4米），机架间OSFP光模块（400G/800G）


差分对/通道数

每 Lane 1 个差分对, 每端口数量取决于分叉配置 (x1,   x2, x4)

每GPU 72个差分对（18子链路×4）

NPU: x72 UB 通道/控制器 (共 2 个控制器),   CPU: x32 UB 通道, HRS: x512 UB 通道, 每通道差分对数未说明

数据速率标准

支持 200GBASE-KR1/CR1,   400GBASE-KR2/CR2, 800GBASE-KR4/CR4, 100GBASE-KR1/CR1, 200GBASE-KR2/CR2,   400GBASE-KR4/CR4

每链路 100 GB/s (单向), 信令速率约 50   Gbit/s 每差分对


前向纠错（FEC）

使用 FEC, 100GBASE-R 支持 RS(544,   514), 支持减少交织 FEC


3\. 协议与事务

特性

UALink 1.0

NVLink 5.0

UB-Mesh

协议栈层

协议层 (UPLI), 事务层 (TL), 数据链路层   (DL), 物理层 (PHY)

物理层, 数据链路层 (推断), 互连/传输层 (SHARP,   缓存一致性), 更高层 (缓存一致性)

侧重于拓扑和互连

事务类型

内存读写, 写入消息, 原子操作, 供应商自定义

读写, 原子操作, 集合通信 (All-Reduce, 多播)

短距离高带宽直接互连, 分层带宽分配, 集合通信   (All-Reduce, All-to-All)

寻址方式

系统物理地址 (SPA), 网络物理地址 (NPA),   基于标识符的路由

共享地址空间 (GPU-CPU 缓存一致性)

nD-FullMesh 拓扑感知, 结构化寻址

路由机制

UALink 交换机, 单播, 虚拟 Pod 分区,   基于源/目标加速器和端口ID

NVLink 交换机, 全互连非阻塞, 分层拓扑

全路径路由 (APR - 源路由, 结构化寻址 &   线性表查找), 拓扑感知快速故障恢复, 直接通知

流控制

UPLI 接口信用, 事务层信用, 交换机流控制 (防丢包)


全路径路由中的无死锁流控制, 分层带宽分配

错误处理

DL CRC, 链路级重传, UPLI   错误检测和丢弃/隔离模式, PHY FEC, 链路故障通知

RAS 引擎 (自检, 预测性维护), 数据传输加密

自愈能力 (备用路径, 备用 NPU), 拓扑感知直接故障通知


4\. 交换机特性

特性

UALink 1.0

NVLink 5.0

UB-Mesh

交换机类型

UALink 交换机，逻辑划分

第五代 NVLink 交换机

低基数 (LRS)/ 高基数 (HRS)   交换机，目标减少使用，机架内 NPU 2D 全网格，NPU 可充当路由器

交换容量

核心建议 200Gbps 后 FEC 线路速率，取决于规模

14.4 TB/s 无阻塞

LRS: UB x72 IO，HRS: UB x512 IO   (Pod 级)。系统成本效益比 Clos 高 2.04 倍

端口带宽

每个端口连接加速器，支持 x1/x2/x4 UALink。Pod   内速率相同

每个端口 100 GB/s 双向，每 GPU 总带宽 1.8   TB/s (18 条链路)

NPU: x72 UB 通道，CPU: x32 UB   IO，LRS: x72 UB IO，HRS: x512 UB IO。机架内 64 NPU 2D 全网格，高 NPU-NPU 带宽

通信模式

单播，不支持交换机互连

GPU 全互连 (all-to-all)，SHARP 引擎   加速聚合/归约/组播

分层局部化 nD 全网格，优先短距离直接互连，全路径路由   (APR)

延迟目标

64 字节写入（4 线路非分叉，启用 FEC）：128 线路   <200ns，256 线路 <250ns，512 线路 <300ns


通过最小化跳数和优化距离降低延迟

限制

不支持交换机间互连

最大 576 块 GPU (分层拓扑)

UB-Mesh-Pod 为 4D 全网格 (1024   NPU)，更高维度仍用 Clos


5\. 扩展性与容错

特性

UALink 1.0

NVLink 5.0

UB-Mesh

最大设备数

1024个加速器

576个GPU

高达 8K 个 NPU (UB-Mesh-Pod)

跨节点访问

支持，可访问远程节点加速器及主机内存

支持，通过 NVLink 交换机和光模块扩展

支持，采用分层局部 nD-FullMesh 拓扑互连

容错机制

链路级重传，掉线/隔离模式

RAS引擎，AI预测性维护

自愈系统，链路故障自动切换路径 (APR)，NPU 故障激活备份   NPU (64+1)，链路故障直接通知快速恢复

可用性

链路级重传，链路故障和交换机故障处理，PHY 通知 TL 进入   Drop Mode

RAS 引擎，支持系统内自检和 AI 预测性维护

98.8% (优化后可达 99.78%)

MTBF

未提供数据


98.5 小时 (8K NPU 集群)


6\. 安全性与管理

特性

UALink 1.0

NVLink 5.0

UB-Mesh

安全性

UALinkSec：事务级加密，完整性可选，主密钥管理

64+1 备份设计. RAS 引擎: 自测 + AI 预测维护   (Blackwell GPU)

高级加密协议. RAS 引擎: 自测 + AI 预测维护.   硬件隔离租户与管理软件

密钥管理

密钥派生、交换、保护配置. 主密钥维护端口通信


可管理性

Pod 控制器管理加速器. 交换机路由 + 虚拟 Pod.   故障恢复 + 遥测支持

576 GPU 全互连. 分层拓扑. 100 GB/s 端口.   SHARP 协议加速

nD-FullMesh 拓扑. 全路径路由 (APR).   自愈容错. UB 技术池化资源


\----------

参考资料：

1\. Liao, H., & et al. (2025). UB-Mesh: A hierarchically localized nD-FullMesh datacenter network architecture. arXiv. https://arxiv.org/abs/2503.20377

2\. UALink Consortium. (2025). Ultra Accelerator Link Consortium, Inc.™ UALink\_200 Rev 1.0 Specification. UALink Consortium. https://ualinkconsortium.org/specification/

3\. NVIDIA Corporation. (2025). NVLink & NVSwitch: Fastest HPC data center platform. NVIDIA. https://www.nvidia.com/en-us/data-center/nvlink/


\---【本文完】\---

近期受欢迎的文章：

1.  [HPC/AI存储：VDURA V5000 存储平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502843&idx=1&sn=2a21db3fb6531689e86be109e801ee82&scene=21#wechat_redirect)

2.  [Pure Storage FlashBlade//EXA技术分析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503011&idx=1&sn=2d5ee0a52908fc9bda63b260715445f5&scene=21#wechat_redirect)

3.  [Pliops与vLLM集成技术分析：提升LLM推理性能](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503072&idx=1&sn=8dd9555bb53abec1104337974a50c189&scene=21#wechat_redirect)

4.  [IBM FlashSystem C200：技术解析与评估](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502915&idx=1&sn=535a30aba91bae49d408a61acda1a8d5&scene=21#wechat_redirect)

5.  [SanDisk：技术、产品和战略全面分解](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502719&idx=1&sn=199e374f3598b99f9774ce7865314cd6&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
