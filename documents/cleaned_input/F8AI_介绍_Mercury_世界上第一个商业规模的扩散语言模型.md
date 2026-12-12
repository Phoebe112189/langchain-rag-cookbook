---
eid: 423cab15b649
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- asic:定制芯片
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIMkw2Q898JPwh3Ejkz4WtF5vdEppjghrNX6DicRbgibLibVHuMRyz6ia5at6gKibOdlhpYUibXIGoIqOXA/0?wx_fmt=jpeg)

介绍 Mercury：世界上第一个商业规模的扩散语言模型
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

扩散语言模型比当前一代的 LLM 速度快 10 倍且更便宜，突破了语言模型智能和速度的前沿。

编码索引与输出速度：更小的模型

人工分析编码指数（代表 LiveCodeBench 和 SciCode 的平均值）；输出速度：每秒输出令牌；1,000 个输入令牌；以编码为中心的工作量

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIMkw2Q898JPwh3Ejkz4WtFHrn39zkgQycg0RRGPdibvbW9bcty1ficsm24qiammyibmnLzGpWiafXeHrQ/640?wx_fmt=png&from=appmsg)

  

小结

*   Mercury 系列扩散大型语言模型 (dLLM)是新一代 LLM，旨在突破快速、高质量文本生成领域的界限。
    
*   Mercury 的速度比针对前沿速度优化的 LLM 快 10 倍。在 NVIDIA H100 上以超过 1000 个 token/秒的速度运行，这一速度此前只有使用定制芯片才能实现。
    
*   代码生成模型 Mercury Coder 现已在 Playground 上提供测试。我们通过 API 和本地部署为企业客户提供代码和通用模型的访问。
    

  

Mercury 的愿景——由扩散驱动的下一代 LLM

当前的大型语言模型是自回归的，这意味着它们从左到右逐个生成文本，每次生成一个 token。生成本质上是连续的——一个 token 只有在生成之前的所有文本都完成后才能生成——并且生成每个 token 都需要评估一个包含数十亿个参数的神经网络。前沿 LLM 公司正押注于测试时间计算来提升推理和纠错能力，但生成长推理轨迹的代价是推理成本的膨胀和无法使用的延迟。要使高质量的 AI 解决方案真正触手可及，需要进行范式转变。

扩散模型提供了这样的范式转变。这些模型采用“由粗到精”的生成过程，其中输出通过几个“去噪”步骤从纯噪声中提炼出来，如上方视频所示。

由于扩散模型不局限于仅考虑先前的输出，因此它们在推理和构建响应方面更加出色。而且，由于扩散模型可以不断优化其输出，因此它们可以纠正错误和幻觉。正因如此，扩散模型为所有最杰出的视频、图像和音频生成 AI 解决方案提供支持，包括 Sora、Midjourney 和 Riffusion。然而，将扩散模型应用于文本和代码等离散数据从未取得成功。直到现在。

  

Mercury Coder — 每秒 1000+ 个令牌的前沿智能

我们很高兴地宣布推出 Mercury Coder，这是我们首款公开发布的 dLLM。

Mercury Coder 突破了 AI 能力的极限：它的速度比当前一代 LLM 快 5-10 倍，能够以低成本提供高质量的响应。我们的工作建立在我们创始人的突破性研究之上——他们开创了首个图像扩散模型，并共同发明了核心生成式 AI 技术，例如直接偏好优化 (Direct Preference Optimization)、Flash Attention 和决策转换器 (Decision Transformers)。

dLLM 是典型自回归 LLM 的直接替代品，支持其所有用例，包括 RAG、工具使用和代理工作流。当用户提出查询时，答案不是一次生成一个 token，而是以由粗到精的方式生成，如上图所示。改进措施由一个神经网络（在我们的例子中是 Transformer 模型）提出，该网络经过大量数据训练，通过并行修改多个 token 来全局提升答案的质量。

Mercury Coder 是一款专门针对代码生成进行优化的 dLLM。在标准编码基准测试中，Mercury Coder 在众多基准测试中均取得了优异的质量，其性能通常超越 GPT-4o Mini 和 Claude 3.5 Haiku 等速度优化的自回归模型，同时速度最高可达 10 倍。

  

编码模型对比结果

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIMkw2Q898JPwh3Ejkz4WtFVFrB3xVDuZsicsr2pIQVsEjibyrfQKBQcCKuug4YC1wxsyic9iaLyEF3Jg/640?wx_fmt=png&from=appmsg)

dLLM 的优势在于其速度。即使是速度优化的自回归模型，其运行速度也最多只有每秒 200 个 token，而我们能够在商用 NVIDIA H100 芯片上为 Mercury Coder 提供每秒超过 1000 个 token 的处理能力，速度提升了 5 倍。与某些每秒运行不到 50 个 token 的前沿模型相比，我们实现了超过 20 倍的加速。

dLLM 所达到的吞吐量此前只能通过 Groq、Cerebras 和 SambaNova 等专用硬件实现。我们的算法改进与硬件加速相互关联，在速度更快的芯片上，加速效果会叠加。

  

输出速度：更小的模型

每秒输出令牌数；越高越好；1,000 个输入令牌；以编码为中心的工作负载

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIMkw2Q898JPwh3Ejkz4WtFZvcQLvbnRxZM3fibtCesIjKiaCqCOs2Wxs9MyKgQXKaM11E8bpcuWyaA/640?wx_fmt=png&from=appmsg)

与现有的代码模型相比，开发者更喜欢 Mercury 的代码补全功能。在 Copilot Arena 上进行基准测试时，Mercury Coder Mini 并列第二，其性能超越了 GPT-4o Mini 和 Gemini-1.5-Flash 等速度优化模型，甚至超过了 GPT-4o 等更大型的模型。同时，它也是速度最快的模型，速度大约是 GPT-4o Mini 的 4 倍。

  

下一步是什么？

Mercury Coder 是即将推出的一系列 dLLM 中的第一款。其中一款专为聊天应用设计的模型目前处于封闭测试阶段。

扩散大型语言模型将为 LLM 解锁一系列新功能，包括：

*   改进的代理——dLLM 的速度和效率使其成为需要大量规划和长时间生成过程的代理应用的理想选择。
    
*   高级推理——dLLM 可以利用纠错功能来修复幻觉并改进答案，同时仍能在几秒钟内完成思考，而目前的自回归推理模型则需要几分钟的时间。
    
*   可控生成——dLLM 可以编辑其输出并以任意顺序生成 token，允许用户填充文本、使输出与安全等目标保持一致，或生成可靠地符合用户指定格式的输出。
    
*   边缘应用——鉴于其效率，dLLM 在资源受限的环境（例如手机和笔记本电脑上的边缘部署）中表现出色。