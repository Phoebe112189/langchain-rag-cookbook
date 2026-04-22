---
eid: 8636eaf9ede3
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKTDBKEX7bhMPb5UOSqIZEtmibvxGMbB18Lic4TDDA4VVQYfVnSk8w2v2q9z7eP1na5KfiarX6lVTBIw/0?wx_fmt=jpeg)

在传闻双方将合作推出Meta处理器后，英伟达对谷歌TPU的威胁不屑一顾——对于社交网络来说，采用TPU说起来容易做起来难
============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKTDBKEX7bhMPb5UOSqIZEtKqX9HhRmia3ia2WPoAWqczUXLLtr24pwibXzOW44ic4lOcMFIr0WJuBUUg/640?wx_fmt=jpeg&from=appmsg)

有报道称，谷歌自主研发的 AI 加速器需求不断增长，这似乎让英伟达感到不安，这家 GPU 巨头最忠实的客户之一可能会采用谷歌的张量处理单元 (TPU)。

周二，英伟达股价下跌，此前The Information报道称，Meta 正在洽谈从 2027 年开始在其自己的数据中心部署谷歌的 TPU。

作为回应，英伟达在以前被称为 Twitter 的社交网络上，对谷歌的 TPU 的成功给予了略带讽刺的赞扬。

“我们对谷歌的成功感到非常高兴——他们在人工智能领域取得了巨大进步，我们将继续为谷歌提供技术支持，”英伟达新闻中心在X平台上发布消息称。“英伟达领先业界一代——它是唯一能够运行所有人工智能模型，并能应用于任何计算环境的平台。与专为特定人工智能框架或功能设计的专用集成电路（ASIC）相比，英伟达提供了更高的性能、更强的通用性和更强的兼容性。”

正如我们之前报道的，谷歌第七代TPU（代号Ironwood）不仅能与英伟达Blackwell加速器一较高下，而且其规模远超英伟达的72GPU机架，可容纳256到9216个芯片。英伟达的下一代Vera Rubin加速器速度更快，但谷歌的优势在于规模。

_谷歌在一份声明中告诉El Reg_：“我们定制的 TPU 和 Nvidia GPU 的需求都在加速增长；我们将继续支持这两者，就像我们多年来一直做的那样。” 声明巧妙地避开了 Meta 的话题。

从表面上看，谷歌的 TPU 的广泛应用可能会对英伟达的利润构成威胁，但目前还不清楚 Meta 是否会选择它们，甚至是否能够选择它们而不是竞争平台。

首先，谷歌需要打破常规，将TPU（线程处理单元）放到公开市场上出售。此前，这些加速器只能通过谷歌云租赁获得。 

但即便谷歌同意将芯片出售给 Meta，Zuckercorp 仍将面临重大的整合挑战。

TPU 的部署方式与 Meta 以往使用的基于 AMD 和 Nvidia 的集群截然不同。TPU 并非使用数据包交换机将成百上千个 AMD 或 Nvidia GPU 连接成大规模横向扩展的计算架构，而是利用光路交换 (OCS) 技术将 TPU 连接成大型环形网状结构。

我们过去 讨论过OCS 的重要性，但重要的是，这些设备的运行原理与分组交换机完全不同，通常需要不同的编程模型。

然而，更大的挑战在于PyTorch，这是Meta开发的深度学习库，旨在使机器学习工作负载能够在CPU和GPU硬件上无缝运行。PyTorch可以在TPU上运行，但TPU本身并不原生支持该框架，这意味着Meta需要使用一个名为PyTorch/XLA的转换层。

鉴于大型科技公司拥有庞大的软件开发人员队伍，Meta 和 Google 当然可以克服这一挑战。但他们为什么要这么做呢？如果会谈真如报道所说，更可能的情况是 Meta 只是在讨论针对 Google TPU 的推理优化方案，以优化其 Llama 模型系列。

对模型进行推理所需的计算资源比训练模型所需的计算资源少一个数量级。推理工作负载还能受益于与最终用户的距离，从而降低延迟并提高交互性。

历史上，Meta 一直将其大型语言模型 (LLM) 系列发布在 Hugging Face 等开源平台上，用户可以从中下载并在包括 Google TPU 在内的各种加速器上运行。因此，Meta 需要确保 Llama 在 TPU 上运行良好，才能吸引企业采用。但如果目标仅仅是推理，Meta 无需拥有芯片——企业可以直接从 Google 租用 TPU 来运行 Llama。

尽管如此，谷歌的TPU技术确实引起了包括Anthropic在内的竞争对手模型构建者的浓厚兴趣。Claude的开发商Anthropic此前一直严重依赖亚马逊网络服务（AWS）的定制Trainium AI加速器，但如今正在寻求多元化发展。

10 月份，Anthropic宣布计划使用多达一百万个 TPU 来训练和运行其下一代 Claude 模型。这比从 GPU 过渡要容易得多——正如我们本月早些时候报道的那样，谷歌的 TPU 和亚马逊的 Trainium 都在其计算集群中使用了网状拓扑结构，从而降低了过渡成本。 

但Anthropic的行动并未止步于此。上周，Anthropic宣布与微软和英伟达达成战略合作，购买价值300亿美元的Azure计算资源，并签订额外高达1吉瓦的计算资源合同。作为交换，英伟达和微软同意分别向这家人工智能初创公司投资高达100亿美元和50亿美元。

换句话说，所有的大型人工智能玩家都在分散风险，并与其他所有玩家结盟。

theregister.com