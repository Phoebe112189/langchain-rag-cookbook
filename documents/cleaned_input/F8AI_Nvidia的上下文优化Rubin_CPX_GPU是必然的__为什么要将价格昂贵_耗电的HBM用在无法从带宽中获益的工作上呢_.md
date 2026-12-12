---
eid: bf87ef819e77
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:黄仁勋
- core:NVLink
- storage:HBM
- storage:HBM3
- storage:HBM3E
- storage:GDDR7
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:19'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXic7UvOIhCB7X7uV26pwPFW1xI52XZEPGAsWoPjkF3cBq3D19FLffTXvPH6B363CiaOupW3vLYN1A/0?wx_fmt=jpeg)

Nvidia的上下文优化Rubin CPX GPU是必然的——为什么要将价格昂贵、耗电的HBM用在无法从带宽中获益的工作上呢？
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Nvidia 周二推出了 Rubin CPX，这是一款专门设计用于加速超长上下文 AI 工作流程（例如微软的 GitHub Copilot 等代码助手中所见的工作流程）的 GPU，同时减少昂贵且耗电的高带宽内存 (HBM)。

英伟达首席执行官黄仁勋在今年春季的 GTC 主题演讲中发布了Dynamo，这标志着英伟达可能正朝着这个方向发展。该框架引起了主流对分解推理理念的关注。

您可能已经知道，大型语言模型 (LLM) 上的推理可以分为两类：计算密集型计算阶段和第二个内存带宽受限的解码阶段。

传统上，预填充和解码都在同一 GPU 上进行。分解服务允许将不同数量的 GPU 分配给流水线的每个阶段，从而避免在上下文规模增长时出现计算或带宽瓶颈——而上下文规模的增长确实非常迅速。

在过去的几年中，模型上下文窗口已经从 Llama 2 上仅有的 4,096 个标记（例如单词片段、数字和标点符号）跃升至今年早些时候发布的 Meta 的 Llama 4 Scout 上的 1000 万个标记。

这些较大的上下文窗口有点像模型的短期记忆，决定了它在处理和生成响应时可以跟踪多少个标记。对于普通的聊天机器人来说，这个窗口相对较小。ChatGPT Plus 计划支持大约 32,000 个标记的上下文长度。需要相当长的对话才能耗尽它。

然而，对于代码生成这样的代理工作负载，理解代码库可能需要处理数十万甚至数百万个 token 的代码。在这种情况下，所需的原始计算能力远远超过内存带宽。

将大量配备 HBM 的 GPU 专用于预填充阶段既昂贵又耗电，效率低下。因此，Nvidia 计划将其配备 HBM 的 GPU 保留用于解码，并推出了一款名为 Rubin CPX 的全新 GPU，它使用速度较慢、价格较低但更省电的 GDDR7 显存。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXic7UvOIhCB7X7uV26pwPFKzezZibFyEyP3DkYvho4kXd8w1Lj8ArFXolWB1n8XR5kXcEMrWbqfEg/640?wx_fmt=jpeg&from=appmsg)

Nvidia 的博客文章包含一张图表，很好地说明了这一策略

  

结果是，这种配置使您能够使用便宜得多的硬件完成同样多的工作。

### 预填充 Vera Rubin NVL144 CPX

据 Nvidia 称，每个Rubin CPX 加速器将能够提供 30 petaFLOPS 的 NVFP4 计算能力（目前尚不清楚该数字是否假设稀疏性），并配备 128 GB 的 GDDR7 内存，同时具有完整的硬件编码和解码功能。

GDDR7 的速度远不及 HBM。例如，基于 GDDR7 的 RTX Pro 6000 拥有 96 GB 内存，但最高速度仅为 1.6-1.7 TB/s。相比之下，B300 SXM 模块拥有 180 GB 的 HBM3E 内存，可为两个 Blackwell GPU 芯片分别提供 4 TB/s 的带宽。

虽然 Nvidia 大力宣传 NVFP4 的性能，但键值 (KV) 缓存传统上将上下文存储在 BF16 以保持模型精度，因此实际的预填充性能可能取决于键和值缓存的存储精度。据我们了解，与 GB300 超级芯片相比，该芯片还将为注意力机制（LLM 推理的关键机制）提供 3 倍加速。

相比之下，GTC 上发布的 Rubin 版本将在单个 SXM 模块上配备一对标线大小的 GPU 芯片，可提供 50 petaFLOPS 的 NVFP4、288 GB 的 HBM4 和 13 TB/s 的内存带宽。

Nvidia 尚未透露这些芯片将如何集成到其机架式 NVL 系统中，但我们知道这家 GPU 巨头将提供该机架的 CPX 版本，该版本每个计算托盘配备两个 Vera CPU 和 16 个 GPU、8 个 Rubin (HBM) 和 8 个 Rubin CPX (GDDR7)。总体而言，Nvidia 的 NVL144 CPX 机架每个机架将配备 36 个 CPU 插槽和 288 个 GPU。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXic7UvOIhCB7X7uV26pwPF9iagu4iaxhnuyQcKxhSicrCib182uRXgPNOCMVuia8YfkexLV1ceSBHxsfg/640?wx_fmt=jpeg&from=appmsg)

Nvidia 的 Vera Rubin NVL144 CPX 计算托盘现在将包含 16 个 GPU，其中 8 个带有 HBM，另外 8 个使用 GDDR7 进行上下文优化

  

目前尚不清楚 Nvidia 将如何将这些 CPX GPU 集成到其系统中，但 NVL144 的命名表明 Nvidia 不会使用其 1.8 TB/s NVLink-C2C 互连，而是使用 PCIe 6.0。

### 上下文中的问题

随着模型变得越来越先进，模型环境在过去一年中已成为基础设施和软件供应商的新战场。

除了使用 Nvidia Dynamo 或llm-d等框架进行分解服务之外，即时缓存和 KV 缓存卸载的概念也正在加速发展。

其背后的理念是，与其每次都重新计算键值缓存，不如将预填充阶段的计算输出缓存到系统内存中。这样，只有尚未处理的 token 才需要计算。

LMCache 的开发人员为 vLLM 等流行模型运行器提供 KV 缓存卸载和缓存功能，他们声称该方法可以将第一个令牌的时间缩短 10 倍。

这种方法可以与 CXL 内存扩展模块、Redis 等内存数据库甚至存储阵列进行分层，这样当用户结束聊天或 AI 编程会话时，键值缓存可以保存以备将来使用。即使 GPU 和系统内存已耗尽，也只需从速度较慢的 CXL 内存或存储中检索键值缓存，而无需重新计算。

Enfabrica 首席执行官 Rochan Sankar 的公司开发了一种旨在解决模型上下文问题的记忆区域网络，他将这种层次结构比作短期、中期和长期记忆。

正如我们之前提到的，更大的上下文会给加速器带来更大的计算负担，但它们也需要更多的内存。DeepSeek 的最新模型每 128,000 个令牌序列大约需要 104 GB 或 208 GB 的内存，具体取决于您将它们存储在 FP8 还是 BF16 上。这意味着，仅支持 10 个上下文长度为 128K 的并发请求，就需要 1-2 TB 的内存。

这是 Enfabrica 希望推动其 Emfasys CXL 内存设备采用的挑战之一，每个设备都可以将高达 18 TB 的内存作为 GPU 系统访问的 RDMA 目标。

Pliops XDP LightningAI 平台的概念与之类似，它使用 RDMA 来规避与 CXL 和 SSD（而非 DRAM）的兼容性问题。使用 NAND 闪存是一个有趣的选择。一方面，它的成本要低得多。另一方面，KV 缓存本质上是一种写入密集型操作，除非你恰好囤积了大量 Optane SSD，否则这可能会带来问题。

theregister.com