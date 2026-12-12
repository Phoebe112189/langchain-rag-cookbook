---
eid: b65d42fbafbb
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:H100
- core:H200
- core:B200
- core:GB200
- core:H800
- core:DGX
- core:HGX
- core:NVLink
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcPKMdibYictKI23lPbDPOYwSU27ia88AIFEvOrwDJR9mYrdS8UFWMObkU4EXuOnRXNhTgkt2gWFrjw/0?wx_fmt=jpeg)

Perplexity 展示了如何在老旧的 GPU 和 AWS 网络上更高效地运行大型 AI 模型——一些巧妙的网络技巧打开了大门
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcPKMdibYictKI23lPbDPOYwib0byJLiaZ3cicVOA8AB63e3QnQyWH86jxXabQCORMSAeCuaSNtJo3wqA/640?wx_fmt=jpeg&from=appmsg)

AI 搜索提供商 Perplexity 的研究部门开发了一套新的软件优化方案，使拥有万亿参数或大型模型能够利用各种现有的网络技术（包括亚马逊专有的 Elastic Fabric Adapter）在较旧、较便宜的硬件上高效运行。

这些创新在本周发表的一篇论文（https://arxiv.org/abs/2510.27656）中进行了详细介绍，并在 GitHub 上发布以供进一步审查（https://github.com/perplexityai/pplx-garden）。这些创新提出了一种新颖的方法来解决大规模混合专家模型 (MoE) 服务面临的最大挑战之一：内存和网络延迟。

### Mo 参数，mo 问题

像 DeepSeek V3 和 R1 或 Moonshot AI 的 Kimi K2 这样的 MoE 模型规模庞大，参数量从 6710 亿到 1 万亿不等。这意味着它们体积过大，无法在配备八 GPU 的旧款 H100 或 H200 GPU 的系统上大规模运行。当然，在某些情况下，你或许可以勉强处理模型权重，但剩余内存将不足以满足键值缓存（模型的短期记忆）的需求，而键值缓存是模型以合理规模运行所必需的。

为了解决这个问题，要么需要更大的系统，要么将模型分片到多个较小的系统中。 

最简单的办法是将这些模型部署在英伟达的 GB200 或 GB300 NVL72 机架系统上，这些系统本质上就像一台巨大的服务器，板载 72 个 192GB 或 288GB 的 GPU，对于更大的数万亿参数 LLM 来说绰绰有余。

遗憾的是，这些系统价格昂贵，需求量极大，而且并非所有地区都能使用——咳咳，比如中国。相比之下，基于H100或H200的旧系统虽然数量众多且价格相对低廉，但需要将模型分布在多个节点上，这通常会造成严重的性能损失。

这些惩罚会因模型从密集模型（每次生成词元时都会从内存中读取所有权重）向稀疏MoE模型的转变而进一步加剧。在稀疏MoE模型中，请求会被路由到较小的权重子集，我们称之为专家。每个词元（例如单词片段或标点符号）都可能由不同的专家集生成。

这种架构的优点在于可以减少达到所需交互水平所需的内存带宽。但另一方面，从网络角度来看，它的通信量也明显更大。

对于单节点或机架系统，像 NVLink 或 AMD 的 Infinity Fabric 这样的高速互连可以轻松应对额外的流量。但对于分布在多个节点上的模型，模型专家可能需要在不同系统的 GPU 上运行模型，而这些系统之间的互连速度可能慢 7 到 14 倍。

为了解决这个问题，DeepSeek V3 背后的开发人员开发了 DeepEP——这里的 EP 代表专家并行性——这是一个软件框架，旨在最大限度地减少在多个基于 H800 的系统上运行其模型时，通过 Nvidia 的 ConnectX 网卡连接而带来的性能损失。

### 削减EFA开销

正如你可能已经猜到的，问题在于并非所有人的计算环境中都使用英伟达的网卡。亚马逊网络服务（AWS）就是一个典型的例子。

AWS 没有采用标准的以太网或英伟达的 InfiniBand 互连技术，而是开发了自己的网络协议，称为 Elastic Fabric Adapter (EFA)。

与英伟达在其 Hopper 系列 HGX 和 DGX 系统中常用的 ConnectX-7 网卡类似，EFA 也支持高达 400 Gbps 的聚合带宽。但正如 Perplexity 在其研究中指出的那样，这些网卡在几个显著方面存在不足。 

首先，AI 搜索提供商指出，EFA 在 MoE 分发和合并过程中交换的消息大小方面不及英伟达的网卡。其次，EFA 不支持 GPUDirect Async 技术，该技术允许网卡绕过主机 CPU 直接与 GPU 通信。因此，在某些工作负载下，由于数据必须先经过 CPU 代理，EFA 会产生延迟。

为了解决这个问题，Perplexity 开发了一套新的内核——用于处理 GPU 之间通信的优化软件例程——该公司声称，这套内核在 ConnectX-7 网卡上实现了比 DeepSeek 的 DeepEP 更低的延迟，使得使用 EFA 对 MoE 模型进行分布式推理成为可能。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcPKMdibYictKI23lPbDPOYwYP560m2Bdiate6GMZbNLq9KNZ7OVazZibziaNAIarcibtFkRia0X5o27DPA/640?wx_fmt=jpeg&from=appmsg)

与 DeepSeek 现有的 DeepEP 库相比，Perplexity 的内核在 Nvidia ConnectX-7 上运行时，某些指标的性能略有提升，同时还将 EFA 延迟降低到可接受的水平。

  

为了验证这些测试，Perplexity 使用 DeepSeek V3 和 Kimi K2 在其内部推理引擎上测试了内核，这些内核运行在一系列 AWS H200 p5en 实例上，并使用 EFA 进行节点间通信。

虽然 DeepSeek V3 不是一个拥有万亿个参数的模型（参数量略低于 7000 亿），但它足够小，可以安装在单个 H200 实例上，因此可以作为评估性能提升的基准。

在测试中，Perplexity 将单个八 GPU 系统的性能与分别使用 16 个 GPU（两个实例）或 32 个 GPU（四个实例）的多实例设置进行了比较。虽然低批处理大小和高批处理大小下的性能基本保持一致，但 Perplexity 观察到，多节点配置中更高程度的专家并行性使得中等批处理大小下的性能更高。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcPKMdibYictKI23lPbDPOYwyGj2nEf4HK6x2SOOI3CBD7JvfOgUMxPY7nia8gwdJ0AVBtY6GVSSJKg/640?wx_fmt=jpeg&from=appmsg)

与单节点基线模型相比，Perplexity 的优化内核在将模型分布到两节点和四节点配置中时，性能得到了显著提升。

  

这些性能优势也适用于像 Kimi K2 这样更大的模型，该模型体积过大，无法在单个实例上运行。尽管与 Nvidia 的 NVLink 或 AMD 的 Infinity Fabric（速度可达以太网的 14 倍）相比，Perplexity 的带宽存在限制，但它在中等批处理大小的多节点推理中仍然展现出了显著的性能提升。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcPKMdibYictKI23lPbDPOYwcE2UINMSxzhbwYX7ibZU2ACicXKcOsdT50PX24t2ElrNISznicibOVLk7w/640?wx_fmt=jpeg&from=appmsg)

Perplexity 优化的 EFA 内核在中等批处理大小下，在参数量更大的 1 万亿的 Kimi K2 模型中也展现出性能提升

  

Perplexity 正在持续优化其内核，以更好地支持亚马逊的 EFA 网络技术。这家人工智能搜索提供商表示，他们正密切关注亚马逊`libfabric`库的更新，以降低数据平面开销，并计划进行相关实验，`efa-direct`进一步降低延迟，提升整体性能。

然而，真正的受益者或许是那些能够更长时间使用现有硬件，或利用全球最大云服务提供商提供的折扣实例类型，同时又不错过下一代前沿机型的用户。

theregister.com