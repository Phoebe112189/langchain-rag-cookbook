---
eid: 4db810eb80ff
is_stale: false
matched_chains:
- core:NVIDIA
- core:DGX
- storage:HBM
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaphzYicYfTWSl2PVvAuaj9mAfAmWb6SUBgGzsoLiauTZIzmWd7ng5zOMg/0?wx_fmt=jpeg)

OpenAI 不讲忠诚，只顾计算 —— 谷歌的 TPU 可能还没有出现在Altman的菜单上，但他对硬件​​从来就不是那么挑剔
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhImzXvZ5DTdICSxqwwMGEtaiaibMcsJyt52lKPAooeIKvXVuHBNfELgKIDbOGia1wX5qz8yYialdQF9kg/640?wx_fmt=jpeg&from=appmsg)

OpenAI 不再受微软基础设施的束缚，而是寻求将其计算提供商网络扩展到 Oracle、CoreWeave 等公司，甚至显然还有竞争对手模型构建商谷歌。

不过，尽管 OpenAI 可能已经在巧克力工厂开设了店铺，但它不会很快使用谷歌自主研发的张量处理单元 (TPU) 来运行或训练其模型，这家人工智能领域的宠儿告诉路透社。

OpenAI 在周末向该出版物发表的声明中承认，它正在使用谷歌的 TPU，但目前还没有大规模部署它们的计划。

几天前，The Information报道称，谷歌已成功说服该模型构建器将其工作负载转移到自主研发的加速器上。

OpenAI 据称接受了谷歌的 TPU 技术，许多人认为这表明，由 Sam Altman 支持的模型构建者不仅希望结束对微软的依赖，而且还希望减少对 Nvidia 硬件的依赖。 

然而，如果你一直关注的话，就会知道 OpenAI 一直在使其硬件堆栈多样化。该公司最初可能使用 Nvidia 的 DGX 系统，但这从来都不是独家合作关系。

多年来，这家模型构建商的 GPT 集群已在各种各样的硬件上运行。你可能还记得，微软的 GPT-3.5 曾运行在其自主研发的 Maia 加速器上。 

微软——直到最近还是 OpenAI 的主要基础设施提供商——也是首批采用AMD Instinct MI300 系列加速器的公司之一，运行 GPT-4 等模型是其主要用例之一。 

AMD 的加速器历来提供更高的内存容量和带宽，这可能使其比 Nvidia 的 GPU 更适合模型服务。

即使 OpenAI 与微软的关系有所缓和，AMD 仍然是这家新兴 AI 巨头的关键硬件合作伙伴。上个月，Altman 在圣何塞 AMD 举办的 Advancing AI 活动上登台，强调了双方持续的合作。

如果这还不够的话，据报道，OpenAI 正在开发自己的人工智能芯片，以进一步优化其训练和推理管道的计算、内存、带宽和网络的比例。

考虑到所有这些，OpenAI 正在使用谷歌自主研发的芯片的想法并不令人意外。谷歌的 Gemini 模型已经证明，该架构完全有能力进行大规模训练。 

谷歌还提供了这些加速器的多种不同配置，每种配置都有不同的计算、内存和可扩展性比率，这将为 OpenAI 提供一定程度的灵活性，具体取决于它们是需要计算密集型的训练工作还是需要内存带宽限制的推理工作负载。

巧克力工厂的第 7 代 Ironwood TPU拥有高达 4.6 petaFLOPS 的密集 FP8 性能、192 GB 的高带宽内存 (HBM)（带宽为 7.4TB/s）和 1.2TB/s 的芯片间带宽，与 Nvidia 的 Blackwell 加速器处于同一水平。

TPUv7 有两种配置：一个 256 芯片的 Pod，或者 9,216 芯片的 Pod。据我们所知，多个 Pod 可以连接在一起，进一步将计算能力扩展到超过 40 万个加速器。如果说有什么能让 Sam Altman 兴奋的话，那就是海量的计算能力。

那么，OpenAI 为何决定不使用谷歌的 TPU 呢？这可能有几个因素。可能是因为性能不如预期，也可能是谷歌没有足够的 TPU 来满足 OpenAI 的需求，又或者仅仅是因为每个 token 的成本太高。

然而，最显而易见的答案是，OpenAI 的软件堆栈大部分都针对 GPU 进行了优化。要让该软件充分利用谷歌的 TPU 架构，需要时间和额外的资源，而且最终可能不会比坚持使用 GPU 带来太多（甚至根本没有）实际好处。

俗话说，别人家的草总是更绿。不去尝试，你永远无法确定。®

theregister.com