
英伟达Rubin：增Context Memory，减液冷？
=============================


英伟达新一代芯片Rubin 最大的增量是 Context Memory。

Rubin 平台的五大关键点，存储只是其中之一，Rubin/Vera Rubin 定义的是一个 “六芯极致协同的 AI 工厂平台”，而不仅仅是“只多了一层存储”：

*   Vera CPU：为 agentic reasoning 定制的 Armv9.2 CPU，88 核 Olympus，1.5TB LPDDR5X，配 NVLink-C2C 做 CPU-GPU 一致性内存。

*   Rubin GPU：第三代 Transformer Engine，50 PFLOPS NVFP4 推理，17.5 PFLOPS FP8 训练，显存 HBM4+带宽全面抬高。

*   NVLink 6：单 GPU 3.6TB/s，整柜 260TB/s，MoE/长上下文/多 Agent 推理靠它撑通信。

*   机柜级 Confidential Computing + RAS：整柜可信计算+健康管理。

*   AI-Native Storage：NVIDIA Inference Context Memory Storage Platform


英伟达从 Blackwell ‘算力+互联’ 升级到 Rubin 的 ‘算力+互联+存储+安全’ 四维一体 AI 工厂”，存储这一块是“新增维度里最贴合 agentic AI 的部分”。

Context Memory 平台到底解决了 Agent 什么问题？
==================================

Rubin 新增的NVIDIA Inference Context Memory Storage Platform，官方用词是 “AI-native storage infrastructure”：

面向的是长上下文、多轮、多 Agent 推理：

过去 KV cache 只在单 GPU 显存里短暂存在，Rubin 假定“推理状态的寿命已经远大于单次 GPU 执行窗口”——agent 要跨对话、跨工具、多 Agent 协作地读写上下文。

本质是一个“GPU 侧的 KV/Context 存储层”：基于 BlueField-4 做存储处理，把 KV cache/上下文状态在多 GPU、多节点之间共享和复用，目标是：降低重复 tokens 计算、提升吞吐、让 Agent 的“短期/中期记忆”在数据中心内可被多个会话高效访问。它的形态更接近“AI-Native context store + key-value cache fabric”，而不是传统意义上的OLTP/OLAP 数据库。

所以：Rubin 的 “Context Memory” 是 Agent 时代“短期&中期推理状态”的存储层，需要和传统/向量数据库一起组成一条从HBM → local context → global memory（DB/向量库）的记忆链条，而不是“把数据库变成 GPU-Native 就能一统天下”。

* * *

Agent 存储的真实需求：三层记忆
==================

对一个典型 Agent 工厂来说，大致有三层 memory：

L0/L1：瞬时 & 短期记忆（GPU/HBM → Context Memory）

KV cache、attention state、工具调用中间状态；每次推理 timeline 上的状态，需要在毫秒–秒级被反复访问；Rubin 的 Context Memory 平台 + Vera/Vera-Rubin coherent memory 就是为这层设计的。

L2：中期会话 & Agent 间共享上下文

跨多轮、多 Agent、跨会话的 session state、任务计划、workflow DAG 等；需要分钟–天级的寿命，Latency 要求高，但可以接受亚毫秒–毫秒级，这一层既可以落在 Rubin 的 context fabric，也可以落在某种GPU-Native KV/Document store上。

L3：长期知识与事实存储（数据库/向量库）

RAG 知识库、结构化业务数据、日志/事件流；对延迟的容忍度高一些，但容量需求是 TB–PB 级；非常适合向量数据库 + 通用数据库形态。在“以 GPU 为中心”的 Rubin/新架构下，这一层也面临被重写成 GPU-Native 数据库的压力。

从技术堆栈分层拆开讲：为什么需要它、硬件/软件怎么搭、和传统存储/数据库有什么本质差异，以及对未来 Agent 基础设施意味着什么。

* * *

一、为什么会突然冒出一个「Context Memory」这一层？
================================

1\. 负载变了：从一次性对话 → 长上下文、多 Agent、长期在线

NVIDIA 自己的 framing 很清楚：过去的大模型多是“一问一答 chatbot”，现在变成了：

多轮对话（multi-turn）

多 Agent 协作（agentic AI）

长上下文（hundreds of thousands ~ millions tokens）

长时间在线（session 可以持续数小时甚至数天）

这些能力背后，都有一个共性：“推理过程产生的大量中间状态（context）不能再随手丢掉。”

官方给的术语是：这些状态主要体现在KV cache（Key-Value 缓存），对“准确率、用户体验、连续性”至关重要。

问题来了：

*   KV cache 放 GPU HBM → 延迟最低，但容量极小、成本极贵；

*   KV cache 放 CPU 内存→ 单机容量有限，跨节点共享困难；

*   多 Agent + 长上下文 + 高并发后，KV cache 体量很快超过整机（甚至整集群的内存总量）。


所以 NVIDIA 在 BlueField-4 Press release 里直接写死：“KV cache 不能长期存放在 GPU 内存里，否则会成为多 Agent 实时推理的瓶颈；AI-native 应用需要一种新的、可扩展的基础设施来存储和共享这些数据。

Context Memory 的本质任务：把「KV cache / 会话上下文」从“GPU 一块附属缓存”升级为“跨机柜、跨集群的共享内存层”，并且要：

*   延迟尽量接近内存

*   容量接近存储

*   语义适配“可重算、短寿命、读多写少”的推理状态


* * *

二、Context Memory 的硬件堆栈：BlueField-4 + NVMe + Spectrum-X
======================================================

从硬件视角看，NVIDIA Inference Context Memory Storage Platform 是一个基于 BlueField-4 DPU 的 AI-Native 存储处理平台。

1\. BlueField-4：从「智能网卡」变成「推理上下文的存储处理器」

Press release 里写得非常直白：BlueField-4 是一个“AI-native storage processor”，是 Inference Context Memory Storage Platform 的核心。

它负责：Cluster 级 KV cache 容量管理，把 KV cache 从单机/单 GPU 扩展到 Rubin 集群/机柜级；硬件加速放置（placement）和访问控制，在 DPU 侧做元数据/路由/安全隔离，避免 CPU 参与 IO fast-path；KV cache 的读写 IO 加速，通过 DOCA/nvNIXL/Dynamo 框架，把 KV 的读写路径固化为零拷贝/低延迟的数据路径。

IBM 的技术博客里把这件事写得更工程化一点：

*   经典层次：G1=GPU 内存，G2=CPU 内存，G3=本地 NVMe，G4=共享网络存储。

*   G1/G2 延迟最低但容量有限，G3/G4 容量大但为“企业数据”优化，并不适合 KV cache。

*   Context Memory 平台在 Rubin 上做的是：利用 BlueField-4 把 KV cache 这类 AI-native 数据当作单独一类“轻语义、可重算、延迟敏感”的负载，在 G3/G4 上构建一层新的 KV cache 存储，专门为推理优化。


2\. 底层介质：RDMA 直连的 NVMe 存储

VAST Data 的博客描述了 Context Memory 的“物理落点”：“平台通过将推理上下文从 GPU/CPU 内存，迁移到 RDMA 连接的 NVMe 持久存储，使上下文尺寸不再受集群内存容量限制”。介质是 NVMe SSD，但访问方式不是传统 file server / NAS / 对象存储那种“CPU hop”链路，而是：BlueField-4 DPU 上跑 storage stack（VAST/IBM/Cloudian 等），通过 NVMe-oF + GPUDirect Storage，做GPU ↔ DPU ↔ NVMe 的零拷贝或单拷贝路径。

每个 GPU 节点本地的 BlueField-4 变成一个“嵌入式存储服务器”：本地 BlueField-4 上跑 CNode（VAST）或 Storage Scale 组件（IBM），自己就是一台小型 IO 服务器，通过 Spectrum-X Ethernet fabric 直接访问整个集群的 NVMe 设备。

3\. 网络层：Spectrum-X 以太网作为 KV cache 的 RDMA Fabric

NVIDIA 强调 Inference Context Memory 是建立在Spectrum-X 以太网之上的：

提供低延迟、高带宽且具拥塞控制的 RDMA 通道，用于访问 AI-native KV cache；通过 DOCA + NIXL + Dynamo 协同，保证在高并发、多节点场景下 KV cache 的服务质量（tokens/s、尾延迟）。

IBM 文章补充：Spectrum-X 提供 predictable transport 和 performance isolation，确保大规模 KV cache 集群在高并发下行为可预测。

* * *

三、软件堆栈：Dynamo + DOCA + Partner Storage OS
=========================================

硬件堆栈解决了“谁来处理 IO”，软件堆栈决定“上下文怎么组织和调度”。

1\. NVIDIA Dynamo：分层 KV Block Manager

VAST 文章里提到 NVIDIA Dynamo inference framework 自带hierarchical KV Block Manager：它把 KV cache 从 GPU 内存（G1）扩展到 CPU 内存（G2）再到新的持久层（G3/G4）；逻辑上就是一个多层 KV cache：热 KV：留在 HBM；温 KV：放到主机 DRAM；冷/超大 KV：spill 到 Context Memory 层（RDMA-NVMe）。

Context Memory 平台是Dynamo 的一个新层级：Dynamo 负责决策 KV block 在 G1/G2/G3/G4 的位置；BlueField-4 + 存储 OS 负责执行这些决策（placement/enforcement）。

2\. DOCA / NIXL：在 DPU 上把 KV cache 变成“原生数据类型”

NVIDIA 在 press release 里写：DOCA 框架 + NIXL 库，负责在 BlueField-4 上做：KV cache 加速共享，数据路径优化（少 Hop），与 Dynamo 的接口

BlueField-4 提供硬件加速的 KV cache placement：

*   消除 metadata 开销，

*   减少数据移动，

*   实现安全隔离（不同租户/Agent 之间的 KV 空间隔离）。


可以简单理解为：DOCA/NIXL 把“KV cache”变成 DPU 的一等公民，不再是挂在某个文件系统/对象存储之上的一堆 key/value 文件，而是专门的 KV 空间。

3\. Partner Storage OS：VAST / IBM / Cloudian 等在 BlueField 上跑自己的“KV 存储内核”

NVIDIA 列了一串合作伙伴：AIC、Cloudian、DDN、Dell、HPE、IBM、Nutanix、Pure、Supermicro、VAST、WEKA…，都在基于 BlueField-4 构建新一代 AI 存储平台。

以 VAST 和 IBM 为例：VAST AI OS + BlueField-4：把 VAST 的 CNode 直接部署在每个 GPU host 的 BlueField-4 上，每台 GPU 服务器都带一个“嵌入式 KV 存储服务器”，消灭一整层 x86 存储服务器，利用 GPUDirect Storage 做 GPU↔NVMe 零拷贝。

IBM Storage Scale + BlueField-4：用 Storage Scale 提供统一的 G3+G4 全局命名空间 + 数据局部性管理，BlueField-4 负责加速 KV cache 访问和跨节点共享，Dynamo 实例可以在不同 GPU 服务器上共享 KV cache，而无需显式复制。

所以软件堆栈大致是：

> Dynamo（KV 管理）
>
> → DOCA/NIXL（DPU KV 接口）
>
> → Partner Storage OS（VAST / IBM / Cloudian …）
>
> → NVMe + Spectrum-X Fabric

* * *

四、Context Memory 的语义设计：
=======================

“可重算、轻耐久、强共享”
=============

这块是和传统数据库/存储差异最大的地方。

1\. KV context 被视为「可重算的状态」而不是“业务真相”

IBM/VAST 都强调：KV cache 被当成stateless、recomputable context：即便丢失，可以通过重新推理部分 tokens 重算回来；所以不需要重度持久性（不必像账本/核心业务那样必须持久保存）。

这带来两个设计自由度：

可以牺牲一部分 durability 换取更低延迟/更少软硬件层；

可以用更轻量的元数据/一致性协议，避免类似分布式数据库的复杂事务与日志。

可以把 Context Memory 看成：“极高性能的 Ephemeral AI Storage（短期 AI 存储）”，它存的不是“银行流水”，而是“推理过程中的临时世界观”。

2\. Shared, not Private：从“每个 GPU 一套 KV”到“集群共享 KV 空间”

VAST/IBM 的文章反复强调一个词：shared KV cache namespace。

以前：每个 GPU/节点有自己的 KV cache，Session/Agent 在不同 GPU 上跑，无法重用彼此的 KV。

Context Memory：在 pod/cluster 级建一个共享 KV$ 空间（KV$ = KV cache 的缩写），每个节点上的 Dynamo/BlueField 可以访问整个集群的 KV$，多个 Agent / 多个模型实例可以共享相同的上下文（用户 profile、系统知识、长对话历史）。

这对于 Agent 场景很关键：

> 你可以把某个用户过去一年的互动、团队项目状态、代码库摘要都保存在 Context Memory 里，
>
> 在任意一次新会话、新 Agent 调用中都可以零拷贝加载，不必重新 RAG / 重新读 DB。

3\. 层级边界：Context Memory ≠ 向量数据库，也 ≠ 事务数据库

语义上，这一层负责的是：KV cache / session state / agent memory 的存放和共享；只做“快读快写 + 大容量 + 强并发”，不做传统 DB 的主键约束、事务、关系 join 等功能。

真正的“世界事实 / 业务数据 / 永久知识库”仍然应该放在：

*   事务数据库（OLTP）；

*   数仓/湖仓（OLAP）；

*   向量数据库（知识库 embedding）。


Context Memory 对这些系统更像一个L2 缓存层：把“经过 RAG/DB 查询+推理之后形成的上下文结果”放在 CM，让下一次类似问题可以直接用已有 context，而不是从底层再爬一遍。

* * *

五、性能轮廓：NVIDIA 自己宣称的 5× 指标到底指什么？
===============================

NVIDIA 在 CES 的新闻和 Blog 里给了几个具体数字：

*   tokens per second：提升最高 5×

*   TCO per token：提升最高 5×

*   功耗效率：提升最高 5×


结合 IBM/VAST 的数据路径描述，原因主要是三点：

*   所有拷贝路径都尽量在 DPU/GPU 端完成

*   消灭“CPU file server → host DRAM → GPU”的多次拷贝；

*   每个 GPU host 有自己的 DPU 存储服务


避免所有客户端争抢一小撮存储服务器；通过 DASE/DASE 类架构，把“服务器”分散在各个 DPU 上，减少 server contention。

KV cache 的冷热层次 + 重用率提升

通过 Dynamo 的 KV Block Manager，把常用上下文（用户/项目级）保持在集群级缓存里，多次会话重用同一 KV；这比每次都从向量库/DB 重建上下文便宜得多。

当然，这些 5× 都是“在对比传统存储路径的特定场景下的上限值”，并不保证所有 workload 都 5×。这是你做投资/架构判断时要保持冷静的点。


所以，内存股继续暴涨，但是液冷就没这么好运气了，集体暴跌！

Rubin “不要冷却”？

事实如此吗？不是不要冷却，而是把散热从“低温空调 + 冷机”变成“高温直液冷 + 海量存储带来的 I/O / 电力压力”。BOM 上，传统机房级 HVAC / 冷机 / 风冷服务器的权重在下滑，而 HBM4、NAND/SSD、DPU/NIC/光模块、电力和直液冷部件本身在显著上升。

Rubin 说的到底是什么冷却逻辑？

Jensen 在 CES 上的原话大意是：

> Rubin 机架的功率是 Grace-Blackwell 的 2 倍，但所需气流差不多，水的温度也是 45°C，不需要传统的冷水机组（chiller），本质上是“用热水给超级计算机降温”。

同时，NVIDIA 自己的技术资料明确：Vera Rubin NVL72 采用的是45°C 供水的单相直液冷，机架内部 100% 液冷、无风扇/无管线/预集成，靠暖水 + 干冷器把热量排到室外，几乎不再依赖传统冷冻水 + 机房空调。

所以：“不要水冷机”= 不需要大规模低温冷水机组与传统 CRAC/CRAH 空调系统；并不意味着“不需要冷却”，而是改成更高温、更简单的暖水直液冷 + 干冷器架构。这也是冷却股被情绪打击的来源：市场第一反应是“冷机 + 机房空调的 TAM 要被吃掉了”，但没有细看的是：总热负荷还在涨，只是热量处理路径变了。

* * *

Rubin 相比 Blackwell
==================

从“算力+冷却”到“算力+冷却+上下文存储”的三角变化
===========================

从架构上看，Rubin 平台是 6 芯片协同设计，几个关键变化：

算力密度继续提升，Rubin GPU + HBM4、Vera CPU 带来更高 FP4/FP8 性能和更大 HBM 带宽。

NVLink 6 大幅提高机架内互联带宽，单 GPU 3.6TB/s，整柜 260TB/s 级别。

BlueField-4 + Context Memory Storage Platform，把 DPU 变成 AI 原生存储/上下文内存层的核心，把 KV cache / 长上下文从 GPU/HBM 转移到独立的 NAND + DPU 层。

机架冷却完全预集成、100% 直液冷，不再依赖机房级冷水机和大风道。也就是说，Rubin 把 BOM 的重心，从“GPU + HBM + 冷机 + 大风扇”，迁移到“GPU + HBM4 + NAND/SSD + DPU + 直液冷 + 高压配电”。

* * *

BOM：哪些东西会“减少甚至不需要”？
===================

1\. 机房级 HVAC / 冷机侧，可能结构性下滑的 BOM 组件：

低温冷水机组（Chiller Plant）

Rubin 目标是用 45°C 的暖水冷却机架，不再需要把水降到 7–12°C 的传统冷冻水温度，自然削弱了离心机/螺杆机这类大型冷机的必要性。对以“楼宇 HVAC + 冷冻水机组”为主的厂商（JCI/TT/CARR 等），每 MW 算力对应的冷机吨数有被稀释的风险。

传统 CRAC/CRAH（风冷机房空调）与大规模风道/静压地板

Rubin NVL72 机架内部是 100% 液冷 + 预集成热交换器，GPU 的 90%+ 热量在机架内被水带走，只需要有限的房间空调做“舒适性”与少量 IT 杂项冷却。这压缩了高端 CRAC/CRAH、吊顶风管、地板送风系统在 AI 数据中心的增量空间。

机房级水处理、冷冻水管网的一部分复杂度

高温直液冷 + 干冷器架构，让水路更偏“闭式暖水循环 + 干冷器/冷却塔”，不再需要多级板换 + 冷水机的复杂系统。对传统楼宇水系统里那批专门服务“低温冷冻水机组”的配件（部分泵、阀门、换热器配置），BOM 权重会降低。

2\. 服务器 / 机架级传统部件

服务器内的高功率风扇、风道、散热片尺寸

Rubin NVL72 的目标形态是 fanless、tubeless（从节点视角），液冷板直接带走核心热源，风扇/风道从“核心冷却”变成“辅助手段或无需”。传统服务器厂商卖的“高功率风冷 GPU 服务器”在 Rubin 时代会越来越像“非主流形态”。

一部分“机架级线缆和铜缆”

NVLink 6 + 整机柜预集成，很多原本需要现场布的 GPU 间线缆、NVLink 线缆、部分内部光纤，被整合进 NVL72 一体化机架内。这对传统数据中心里那类“通用线缆/机柜内布线服务”的 BOM 是压缩的，但对高端光模块/有源铜缆的需求仍然强。

3\. 部分传统存储形态

通用型 SAN / NAS 用于 KV Cache / 上下文存储

Rubin + BlueField-4 提出的“Inference Context Memory Storage Platform”，就是要把长上下文 / KV cache 这种 workload，从“拼 SAN/NAS”变成“DPU+NAND 的专用 AI 存储层”。对以通用 SAN/NAS 划分出来的一部分“低延时 KV 用途”，BOM 会被 Rubin 自家方案抢走。

* * *

BOM：哪些是“显著增加 / 类 HBM 化”的部件？
===========================

①NAND / SSD：从可选变成“类 HBM”的必选层：

配置回顾（以 GB300 NVL72 为对比基线）：当前 GB300 NVL72 单柜：HBM 20TB、LPDDR5X 17TB、NAND 553–1106TB，取中值约 830TB。Rubin 方案：每 GPU 增加 16TB NAND，上下文内存池 150TB 级，按 NVL72 的配置，相当于每柜增加约 1152TB NAND。

简单量纲算一遍：

72 GPU × 16TB = 1152TB / 柜；若部署 10 万机柜：1152TB × 100,000 = 115,200,000TB ≈ 115.2EB。

对比2025 年全球 NAND 供给 931EB，相当于额外吃掉 ~12% 年供给，而且是高端企业级 SSD / QLC/TLC NAND。

BOM 层面的含义：

“每 GPU 标配 16TB NAND” 把 NAND 从“多一块盘”变成架构级必需品，叙事上很像当年 HBM 对高端 GPU 的改变。NAND 的位置从“冷数据存储”往上挪了一层，变成 GPU 的“长时上下文工作内存”，对延迟与可靠性要求都比传统冷存高。对 Micron / Samsung / SK hynix / Kioxia / WDC 这样的 NAND 厂而言，这是一个全新的结构性需求曲线，而且是“AI 带动的高 ASP、长期供给偏紧”的那种曲线。

从 BOM 角度可以直接写成一句：Rubin 把每 PFLOP 对 NAND 的需求，从“可忽略”提升到“和 HBM 同级别需要认真建模”的程度。

② HBM4 / DRAM / LPDDR：算力和带宽继续上台阶

Rubin 本身对 HBM/DRAM 也在加压：Rubin GPU：288GB HBM4，带宽约 13TB/s，比 Blackwell Ultra 的 HBM3e 带宽翻了 1.6 倍左右。Vera CPU：1.5TB LPDDR5X 系统内存，是 Grace 的 3 倍；加上更高的 NVLink-C2C 带宽，把 CPU 侧 DRAM 也变成带宽瓶颈的一部分。

这意味着：

HBM4 仍然是最核心 BOM 之一，并不会因为有 NAND 就被替代，反而因为总算力/带宽的提升而继续放大。但在“长上下文”场景里，一部分原本被硬塞进 HBM 的 KV cache，可以迁移到 BlueField-4 + NAND 上，缓和一点 HBM 的极端紧缺痛点，把“上下文容量的扩张”交给 NAND 来干。

3\. 网络 / DPU / BlueField-4 / 光模块

Rubin 把网络和 DPU 从“配角”变成“内存层的组成部分”。

BlueField-4 DPU 数量和重要性上升

官方定位：BlueField-4 是 AI 原生存储 / 上下文内存平台的核心处理器，负责长上下文系统的“长短期记忆”。架构图中，一个 Rubin NVL72 配备多颗 BlueField-4，外加独立的 Context Memory Storage 阵列，本质上是把 DPU 变成“Memory Controller + KV Cache Processor”。

NVLink 6 + ConnectX-9 + Quantum-X800 / Spectrum-X

NVLink 6：单 GPU 3.6TB/s，整柜 260TB/s；对应需要更多 NVLink Switch、SerDes、内部高速铜缆/有源线缆；机柜之间要靠 800G 级 InfiniBand / Spectrum-X 以太交换机 + 800G 光模块接出来。

BOM 上：高端光模块、光纤、ConnectX-9 网卡、Spectrum-X 交换机、BlueField-4 DPU 这些全部是新增/加重项。

4\. 电力与配电：每机柜功率更高、每 MW 算力更多

Rubin 路线图里已经公开谈到 600kW 等级机柜（NVL144 CPX 形态）。

虽然“每 PFLOP 的制冷功耗”下降，但“每机柜的总功率”和“整个 AI 工厂的 MW”仍然在上升。

对应 BOM：

高压配电（中压开关站、变压器、母线槽、配电柜）；

高功率 UPS / 电池系统；

机柜级 PDU、母线、电缆。

这部分对 ETN、NVT、POWL、SPXC 一类电力/配电厂是增量利好。

5\. 液冷本身的 BOM：少了冷机，多了直液冷+干冷器

虽然“不要冷机”这个表述伤到了情绪，但对直液冷自身的组件其实是加分：

高效冷板、流道、快接头、微通道热交换器；

机架级/列级 CDU（Coolant Distribution Unit）、泵、阀门；

室外干冷器/高温冷却塔；

直液冷系统的控制器、传感器（流量/温度/压力）。

像 Vertiv 这种已经跟 NVIDIA 合作 GB200 NVL72 参考架构的厂家，在 Rubin 上大概率会延续合作，在“高温直液冷 + 预集成机柜”这条链条上吃到更多 BOM。


所以，Rubin 不是“不要冷却”，而是把散热从“低温空调 + 冷机”变成“高温直液冷 + 海量存储带来的 I/O / 电力压力”。BOM 上，传统机房级 HVAC / 冷机 / 风冷服务器的权重在下滑，而 HBM4、NAND/SSD、DPU/NIC/光模块、电力和直液冷部件本身在显著上升。

全文完。
