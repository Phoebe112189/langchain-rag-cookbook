---
eid: f424ec64ec32
is_stale: false
matched_chains:
- alibaba
- M7:Apple
- M7:苹果
- M7:Microsoft
priority: 7
research_type: T3
source_account: AGI小咖
strategic_alert: false
triage_date: '2026-02-01 19:48:37'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOotqLIFkTTAgW78wF6mQdESrZpDlebusCqnZ0AV6ThO8IDKe3r8XVTPQ/0?wx_fmt=jpeg)

从 3.5 亿收购到万亿硅基帝国：AWS Annapurna 的十年造芯路与 Claude 的实战验证
===================================================

原创 AGI小咖 AGI小咖 [AGI小咖](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**AGI小咖  
**

  

  

  

如果说Google TPU 的辉煌源于 AlphaGo（算法验证）+ OCS 光交换 / ICI / 3D Torus（物理黑科技）的极致闭环，打造了媲美 GB200 的 TPUv7（Ironwood 9216 卡超节点）；那么 AWS  Trainium的崛起则归功于 Claude（顶级模型背书）+ Annapurna Labs 的 Nitro / EFA（媲美 Mellanox 的网络基石）的工程实用主义 。本文深度复盘 AWS 从 3.5 亿美元收购 Annapurna Labs 到构建 Project Rainier（50万卡集群） 的十年征程 ；解析从 Trn3（针对 MoE 的全互联架构）到 Trn4（拥抱 NVLink Fusion 的混合计算）的路线图演进 。揭秘 AWS 如何通过 P 系列（英伟达旗舰）与 Trn 系列（自研性价比）的“双轨算力供给”战略，构建起 AI 时代的“严选芯片旗舰超市”。

在硅谷，几乎每家AI 独角 兽都在给英伟达缴纳昂贵的“ 显卡税 ”， 而 Anthropic （主要竞争对手是微软投资的AI创业公司OpenAI ， 核心旗舰大模型是 Claude 3.5 等 ） 却是 个例外。AWS 与 Anthropic 的合作并非简单的投资关系，而是一场长达数年的“算力换模型”的深度绑定。继初期投资后，AWS 在 2024-2025 年间将总投资额追加至 80 亿美元 ，并成为 Anthropic 的首选云服务提供商。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOog6RkuNMkjfDTjYmJmhHX1CAuWzrskLkGtkdibhuRRDoY5dcLwT9p2vg/640?wx_fmt=png&from=appmsg)

图 1 ： AWS为 Anthropic 打造的 Project Rainier 超级集群

这笔巨资背后的核心对赌条款是：Anthropic 必须将其最强模型——包括 Claude 3.5 Sonnet/Opus 及其后续迭代版本，深度适配并运行在 AWS 自研的 Trainium 芯片上。这不仅是为了帮助 Anthropic 摆脱昂贵的 GPU 依赖（成本降低 40-50%），更是 AWS 用顶级模型来打磨自家芯片软件栈（Neuron SDK）的“实战练兵”。SemiAnalysis 评价道：“Anthropic 之于AWS Trainium，正如 OpenAI 之于 Nvidia GPU，是生态从 “ 可用 ” 走向 “ 好用 ” 的关键催化剂。”

  

  

**1**

皇冠上的明珠：Annapurna Labs 与千倍回报的豪赌

  

1.1 从一笔前瞻性的战略收购到万亿美金的基石

2019年3月，英伟达宣布以约 69亿美元的现金收购以色列网络设备公司 Mellanox Technologies （InfiniBand高速网络技术的绝对领导者），同时将GPU与Mellanox的网络技术深度整合进入数据中心业务板块，后来数据中心产品在市场上大放异彩，业绩屡创新高，成为AI巨擘中最具商业潜力、最璀璨夺目的皇冠上的明珠，2025年仅仅第三季度数据中心业务的利润就足以“回购”四个 Mellanox Technologies 。

亚马逊云科技（AWS）已不再满足于仅仅作为英伟达（NVIDIA）的顶级分销商，而是通过其十年前收购的 Annapurna Labs逐步建立起了硅基奇点与云计算的第二曲线。2015年拥有“杰出工程师”头衔的AWS高管詹姆斯·汉密尔顿 (James Hamilton)核心推动了以约3.5 亿至 3.7 亿美元的价格低调完成了对以色列芯片初创公司安娜普尔纳（Annapurna）的收购，而安娜普尔纳公司的名字源自创始团队成员计划攀登世界第十高峰，人类首座登顶的8000米以上山峰，尼泊尔神山安娜普尔纳的名字。有趣的是至今Annapurna 被收购时的员工中仍有 68% 的人在公司，原初创公司联合创始人纳菲娅·布沙拉 (Nafea Bshara) 形容自己的工作场所为计算机架构和芯片领域的迪士尼乐园，当然世界上最快乐的工作场所也为AWS带来了千倍的 投资回报率以及AWS 带来的是更具深远意义的云计算虚拟化底层架构定义权。

如今，在收购后的十年里Annapurna Labs交付了三个改变云计算历史的产品线：

*   AWS Nitro System：将虚拟化开销从 30% 降至 1% 的底层技术奇迹。
    

*   AWS Graviton：占据 AWS 新增算力半壁江山的 ARM 架构 CPU。
    

*   AWS Trainium & Inferentia：直面英伟达垄断的 AI 训练与推理芯片。
    

可以说，如今 AWS 每年超千亿美元营收的每一个比特都流淌在Annapurna Labs设计的硅片之上。

1.2 皇冠上的明珠：Annapurna Labs 与 Nitro 系统对摩尔定律的重构

Annapurna 团队加入 AWS 后的首个里程碑便是重新定义了云计算的虚拟化架构—— AWS Nitro System 。

在传统的云架构（如 Xen 或 KVM 时代）中，Hypervisor（虚拟机管理程序）负责拦截中断请求、管理内存页表转换，这通常会消耗服务器主 CPU 约 10% 到 30% 的算力资源。而这对于对延迟极度敏感的 AI 训练任务，尤其是涉及数万张卡进行 All-Reduce（全规约）操作时，这种微秒级的抖动是致命的。Annapurna Labs 的解决方案不是软件优化，而是通过 Nitro Controller (专用 ASIC)接管了 了所有的网络（VPC）、存储（EBS）和安全控制功能，中间无需经过主机内存的缓冲Nitro 卡即可通过 PCIe 通道直接将数据注入 Trainium 芯片的 HBM（高带宽内存）地址空间，真正实现服务器算力0损耗。

不管算力芯片怎么变（是 Trn3, Trn4 还是 H200），Nitro 卡和 EFA 网络协议永远是这一切的枢纽。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOoBOxrT83jjHcHnf98hfKTuuOTt2Usrw1KReX0tbicYD5oxnSygZPauvw/640?wx_fmt=png&from=appmsg)

图 2 ：AWS Nitro 系统架构图

1.3 Graviton：从备胎到主流占据50% 份额

Annapurna 的另一大成就是 Graviton 处理器，根据 AWS 2025 年公布的数据，2024年亚马逊AWS全球新增CPU（中央处理器） EC2 算力容量算力的50%以上都是基于Arm架构Graviton系列处理器驱动的。在 AWS 前 1000 名大客户中，有 98% 已经在使用 Graviton相比同代 x86 实例，Graviton 提供了 40% 的性价比（Price-Performance）提升，这直接推动了 Datadog 等云原生企业大规模迁移其底层算力。

  

  

**2**

演进史：双轨制与混合计算的野心

  

AWS 的芯片迭代充满了“小步快跑”的工程美学，采用独特的双轨机制尽可能的满足云上用户的个性化需求，有点类似于国内运营商以前的“合营资源池+自研资源池”双轨并行云战略：

*   引入最强外援 ：通过 P 系列实例 第一时间引入英伟达最新旗舰 GPU满足高端用户需求；
    
*   自研降本增效 ：通过 Trainium 系列 构建高性价比的自有防线，利用价格优势倒逼市场迁移。
    

2.1 P 系列：英伟达算力的“云端旗舰店”

AWS作为英伟达GPU最大的分销商之一，通过P系列实例将英伟达最强旗舰变成云上触手可及的服务。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOoWDmT4HpBQnHPib6fKibPKGqUrsXKcTUBiaD4nXOhE0z6mOriaMswXicrYzA/640?wx_fmt=png&from=appmsg)

图3：AWS与英伟达合作P系列产品

2.2 Trainium 系列：自研突围的“三部曲”

（一） Trn1 (2022)：初露锋芒与 800G 网络

Trn1n 实例是业界首个在云端支持 800Gbps 网络带宽的节点，直接对标英伟达 A100。虽然早期软件生态（Neuron SDK）尚显稚嫩，但凭借极高的网络带宽和性价比吸引了大量对成本敏感的客户。

（二） Trn2 (2024)：Project Rainier和50万颗芯片集群

Trainium 2 是 AWS 真正具备挑战 NVIDIA H100 统治地位的分水岭产品，其背后的推动力是 AWS 与 Anthropic（主要竞争对手是微软投资的AI创业公司OpenAI） 的深度对赌 —— 雷尼尔项目（Project Rainier），目前已经部署了规模接近 500,000 颗 Trainium2 芯片，而且预计到今年年底Claude将运行在超过100万卡Trainium2芯片集群上，支撑了 Claude 3/3.5等旗舰模型的训练与推理任务的需求，而 Project Rainier 的核心计算单元是 Trn2 UltraServer，这不仅仅是一台服务器，而是一个由 4 个物理节点通过定制背板熔合而成的逻辑巨兽。单台 UltraServer 集成了 64 颗 Trainium2 芯片，提供高达 83.2 PFLOPS 的 FP8 算力。其内部通过专有的 NeuronLink 实现芯片间互联，拥有惊人的 6.1 TB HBM 内存 和 185.6 TB/s 的聚合内存带宽。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOouO3QGiaQ5PdTIibXSLujibjGt5oCmR6MPibfBEJekOkZiaFic5jer6icQraHA/640?wx_fmt=png&from=appmsg)

图4：Trn2 UltraServer

（三） Trn3 (2025)：3nm 工艺与 UltraCluster

re:Invent 2025 上，亚马逊AWS CEO（首席执行官）马特·加曼（Matt Garman） 刚刚发布量产新一代AI训练芯片Trainium 3：采用了3纳米工艺制程，单芯片 FP8 算力比前代产品Trainium 2高出两倍，性价比可以提升40%，与性能/总拥有成本 (TCO) 极高的 Google TPUv7和性能/总拥有成本 (TCO) 强劲的AMD MI450X UALoE72 形成三足鼎立的竞争态势。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOofvGuonN43lx9SPRrOicPTDNXWnWo21GSuFEq2BHjZlJvMzdibkiaZRRxQ/640?wx_fmt=png&from=appmsg)

图 5 ：AWS Trainium 3 芯片架构示意图

（四） Trn4：拥抱 NVLink Fusion 的混合计算

在 re:Invent 2025 上也宣布推出了 Trainium 4，可能采用UALink 224G/英伟达的NVLink 448G BiDi协议两条不同的技术路线， 将不再寻求完全替代英伟达，而是寻求“物理级融合”。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOoR3qtkkearbJQD18ckUXDrhKj50DuvZFtINfaCeH84T582YWOHByibKw/640?wx_fmt=png&from=appmsg)

图6： AWS Trainium 4 产品发布

AWS选择在下一代自研芯片支持英伟达 的 NVLink Fusion 互联标准 和 兼容 Nvidia MGX 机架架构 ， 有木有一种可能是收到英伟达发布20年来CUDA最重大的一次更新有关呢？其中最核心也是最颠覆性的更新的就是CUDA Tile，让开发者可以用Python代替C++写内核代码。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG7QAKc5icA7wNjzLCz3oJGOokz6mqYvYGjlhjrIpzHP32XOXWvrwFNr9CTvMddo9nKmaBzu38icibCYA/640?wx_fmt=png&from=appmsg)

图7：20年来CUDA最重大的一次更新

  

  

**3**

真正的护城河：网络即计算机

  

如前序分享文章[《Google TPU前世今生：从AlphaGo到9216卡Ironwood超节点，媲美英伟达》](https://mp.weixin.qq.com/s?__biz=MzE5OTIxODMyNA==&mid=2247484207&idx=1&sn=495ffb56eb714e8c492b97fb05520d11&scene=21#wechat_redirect)同样作为英伟达的挑战者，AWS采用的是 “工程实用主义” ， 与Google的“训推一体 TPU 芯片 + PyTorch XLA/JAX 原生编译器 + TensorFlow/JAX 框架 + Gemini 模型 + Search/YouTube/Workspace 应用入口” 等软硬件全栈体系的从芯片、编译器、框架、模型以及应用的全产业链一条龙服务闭环生态逻辑不的本质区别：Google TPU凭借着 AlphaGo 人机对弈一鸣惊人，而又有 3D Torus + OCS 等一系列物理黑科技加持， 除了 Google 自己和极其深度的合作伙伴（如 Apple 部分业务）， 很少人有人能顾复用这套架构，容易让人产生高处不胜寒的感觉—— 早在 SDN 浪潮初期，Google B4 网络就利用 OpenFlow + GRE 实现了开创性的全球数据中心互联流量工程，但行业最终选择了更通用的 SR-TE 标准；同样，Google B2 (Espresso) 虽然开创了集中式广域网调度的先河，但业界主流最终倒向了更具互操作性的 BGP-EPE 方案。

AWS看起来像典型工程师思维逻辑，拼劲全力服务好战略大客户Anthropic家的顶级旗舰模型 Claude ， 借助明星代言效应引流客户上云体验亚马逊严选芯片超市（既有搭载英伟达A100/H100/H200/GB200/GB300的P4/P5/P6系列云服满足高端大客户的训练业务需求，又有追求性价比的搭载Trainium 系列自研芯片云服务产品供应大众客户的需求）。无论云服务搭载的是英伟达的旗舰GB 200/GB300,还是自研的 Trainium 3 / Trainium 4，均能够通过自家收购的Annapurna 团队发明的 EFA (Elastic Fabric Adapter) 和 SRD (Scalable Reliable Datagram) 协议 在现有以太网的基础上实现极致体验，同时通过 Nitro 系统 实现异构计算集群组网通信，这也是 AWS 区别于 Google（封闭极致）和 Microsoft Azure（深度绑定 OpenAI/Nvidia）的最大特色——用最低的成本实现最高的工程兼容性。

以下为全球四大科技巨头从基础设施到上层应用的 全栈架构横向对比 ：

**架构层级**

**AWS**

**Google**

**Nvidia**

**Alibaba**

**生态位类比**

亚马逊严选芯片超市

苹果iOS

Windows + Intel

安卓Android

**商业模式**

出租英伟达铲子+自造性价比铲子

既造铲子也挖金子

卖铲子

出租万能铲子也挖金子

**云基础架构OS**

AWS Nitro System

Borg /Jupiter

DGX Cloud /Base Command

飞天云操作系统

**核心算力芯片**

P系列 (Nvidia) + Trainium

TPU v5p/v6/v7

A100/H100/GB200/GB300

含光NPU/兼容异构算力

**互联与网络**

EFA + SRD + UltraCluster

OCS+ ICI + 3D Torus

NVLink + InfiniBand

洛神HPN高性能网络

**集群规模**

Project Rainier (50万到100卡)

TPUv3 Ironwood  (9216/Pod)

DGX SuperPOD

HPN8.0（十万卡）

**编译器/框架**

Neuron SDK

XLA /JAX /TensorFlow

CUDA / CuDNN

PAI / 兼容MindSpore

**核心大模型**

Titan / Claude (深度绑定) 

Gemini

Nemotron / Megatron

通义千问(Qwen)

**上层应用/入口**

Amazon.com / Alexa / Q

搜索/YouTube /Android

Omniverse（B端）

钉钉/夸克 /淘宝

  

  

**4**

结语

  

作为全球最大的云服务供应商，AWS 正在重新定义AI云原生 ， 我们即将见证AI时代的马太效应与飞轮效应的双重叠加：

AWS 利用其无处不在的云基础设施和Nitro/EFA 网络底座，构建了一个极具弹性的算力容器。算力成本的极致优化 (Trainium) 吸引了最顶级的模型生态 (Claude/Bedrock)，随之而来的海量企业级应用部署不仅增强了客户粘性，更沉淀了不可替代的数据引力 ， 这些数据和业务场景反过来驱动底层芯片与网络架构的持续迭代，形成了一个坚不可摧的正向飞轮。