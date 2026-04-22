---
eid: de0fbd737e15
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQmUhylYo1bfiaibgB3u48lU3A3bwauCJ2AiaicrRyEOkaZ0VToucnY614be2k76uiccElmFuHDsIEOxw/0?wx_fmt=jpeg)

AMD 声称 RX 7900 XTX 在 DeepSeek 基准测试中优于 RTX 4090
==============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Nvidia 通常具有更好的 AI 性能，但随着 DeepSeek AI 的出现，情况发生了逆转（据 AMD 称）

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQmUhylYo1bfiaibgB3u48lUrWmodXr85xibEGt26vag5erIkxPMcIpQGWLtjpd8gfbrTyVctyia788w/640?wx_fmt=jpeg&from=appmsg)

(Image credit: AMD)

AMD 提供了其旗舰产品 RX 7900 XTX 的基准测试，使用 DeepSeek 的 AI 模型与Nvidia RTX 4090和RTX 4080 Super进行对比。据X 上的 David McAfee称，基于 RDNA3 的 GPU 的性能比 RTX 4090 高出 13%，比 RTX 4080 Super 高出 34%。

AMD 使用 DeepSeek R1 测试了这三款 GPU 的多个 LLM 和各种参数。RX 7900 XTX使用 DeepSeek R1 Distill Qwen 7B 击败了 RTX 4090，其性能比 Ada Lovelace GPU 高出 13%。AMD 还测试了其他三种 LLM 配置与 RTX 4090。RX 7900 XTX 在三种配置中的两种配置中都优于 RX 4090 — 使用 Distill Llama 8B 时快 11%，使用 Distill Qwen 14B 时快 2%。在一种配置中使用 Distill Qwen 32B 时，RX 4090 比 RX 7900 XTX 快 4%。

> DeepSeek 在 @AMDRadeon 7900 XTX 上表现非常出色。在此处了解如何在 Radeon GPU 和 Ryzen AI APU 上运行：https://t.co/FVLDLJ18Ov pic.twitter.com/5OKEkyJjh3 

AMD 针对 RTX 4080 Super 测试了三种配置。使用 DeepSeek R1 Distill Qwen 7B 时，RX 7900 XTX 的性能比 RTX 4080 Super 高出 34%。使用 Distill Llama 8B 时，这一领先优势下降至 27%，使用 Distill Qwen 14B 时，这一领先优势下降至 22%。

当然，这一切都应该持保留态度，因为我们无法确定 Nvidia GPU 是如何为测试配置的（同样，测试由 AMD 运行）。并非所有 AI 工作负载都能充分利用 GPU 的全部计算吞吐量。我们在稳定扩散测试中看到了这一点，其中稳定扩散未使用 FP8 计算或 TensorRT 代码进行处理。

RX 7900 XTX 很少被用作专用 AI 处理器，但该架构足以处理 AI 工作负载。RX 7900 XTX 所基于的RDNA 3架构能够进行矩阵运算，支持 BF16 和 INT8。AMD 正式在 RDNA 3 中加入了“AI 加速器”一词，以展示其 AI 处理能力。RX 7900 XTX 具有 192 个 AI 加速器。

AMD 最近发布了一份教程，介绍其客户如何让 DeepSeek R1 在兼容的 AMD 消费级硬件（包括 RX 7900 XTX）上运行。DeepSeek R1 是一种新型 AI 模型，其性能可与西方领先的 AI 模型相媲美，但计算成本却仅为后者的一小部分。DeepSeek R1 使用各种基于硬件的优化，使其模型的运行速度比竞争对手快 11 倍，包括使用 Nvidia 的类似汇编的PTX编程语言。

Aaron Klotz