---
eid: 560ff1c61a2c
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:H100
- core:A100
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5VolBKOttAvrRZkFt1ZvFNwAHgvqFqeCTGMn7XDfmXU5xnxict91RSKA/0?wx_fmt=jpeg)

让 AMD GPU 在 LLM 推理方面更具竞争力
=========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

总结
--

MLC-LLM 使得编译 LLM 并使用**ROCm**将其部署到 AMD GPU 上成为可能，并且性能极具竞争力。更具体地说，对于 Llama2-7B/13B，AMD Radeon™ RX 7900 XTX的速度为 NVIDIA® GeForce RTX™ 4090 的**80% ，为 NVIDIA® GeForce RTX™ 3090Ti 的****94%**。除了 ROCm 之外，我们的 Vulkan 支持还使我们能够将 LLM 部署推广到其他 AMD 设备，例如带有 AMD APU 的 SteamDeck。

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKeojr7JroRhp6LfPgibuBV0hwh58ucBHWXN0LmnZZH0YgCIRyLqianBJibl2pPxKwTGD9bTsq7dDnvjU/640?wx_fmt=svg&from=appmsg)

背景
--

自开源 LLM 蓬勃发展以来，出现了许多 LLM 推理解决方案。大多数高性能推理解决方案都基于 CUDA 并针对 NVIDIA GPU 进行了优化。与此同时，由于对计算可用性的需求很高，为更广泛的硬件加速器提供支持很有用。AMD 是一个潜在的候选者。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5WfvMic7QyNV6HyLoQnhMVM1SUvleRLQtCQypuwdx43L8hzS0JWZqBUg/640?wx_fmt=png&from=appmsg)

### 硬件和软件讨论

从规格比较中，我们可以看到 AMD 的 RX 7900 XTX 与 NVIDIA 的 RTX 4090 和 RTX 3090 Ti 表现良好。

*   所有机型均配备 24GB 内存，这意味着它们可以适合相同尺寸的型号。
*   所有都具有相似的内存带宽。
*   4090 的 FP16 性能比 7900 XTX 高 2 倍，而 3090 Ti 的 FP16 性能比 7900 XTX 高 1.3 倍。延迟敏感的 LLM 推理主要受内存限制，因此 FP16 性能在这里不是瓶颈。
*   RX 7900 XTX 比 RTX 4090 便宜 40%。

由于 3090Ti 是上一代产品，因此很难比较其价格。我们将其放在这里作为参考点，以提供更多信息。从高层次来看，我们可以发现 AMD 7900 XTX 从硬件规格角度来看与 RTX 3090 Ti 相当。

硬件不一定是 AMD 过去落后的原因。主要的差距是由于缺乏对相关型号的软件支持和优化。生态系统中有两个因素开始给情况带来变化：

*   AMD 正在努力赶上对 ROCm 堆栈的投资。
*   机器学习编译等新兴技术有助于降低跨后端更通用软件支持的总体成本。

在这篇文章中，我们将深入研究 AMD GPU 与 NVIDIA GPU 上的高性能 CUDA 解决方案相比的表现如何。

ROCm 的机器学习编译
------------

**什么是机器学习编译 (MLC)。**机器学习编译是一种新兴技术，可编译和自动优化机器学习工作负载。MLC 解决方案不会像 ROCm 或 CUDA 那样为每个后端制作特定的内核，而是自动为不同的后端生成代码。在这里，我们利用 MLC-LLM，这是一种基于 ML 编译的解决方案，可为 LLM 提供**高性能通用部署**。MLC-LLM 建立在 Apache TVM Unity 之上，Apache TVM Unity 是一种机器学习编译堆栈，可提供高效的 Python 优先开发和通用部署。MLC-LLM 为各种后端带来了最先进的性能，包括 CUDA、Metal、ROCm、Vulkan 和 OpenCL，涵盖服务器级 GPU 和移动设备（iPhone 和 Android）。从高层次上讲，该框架允许用户采用开放语言模型并使用基于 Python 的工作流程对其进行编译，包括用于转换计算图、优化 GPU 内核的布局和调度的 API，并将其本地部署在感兴趣的平台上。

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKeojr7JroRhp65ag1yCsxYZle6yibpgV1gCFrjeyXiaAoLv7iaaNMjdjF101vYOBmqgRMWR1GxibXAn6z/640?wx_fmt=svg&from=appmsg)

**适用于 AMD GPU 和 APU 的 MLC。**有几种可能的方式可以支持 AMD GPU：ROCm、OpenCL、Vulkan 和 WebGPU。ROCm 堆栈是 AMD 最近推动的，并且具有许多与 CUDA 堆栈类似的相应构建块。Vulkan 是最新的图形标准，为 GPU 设备提供最广泛的支持。WebGPU 是最新的 Web 标准，允许在 Web 浏览器上运行计算。虽然有很多可能的方式，但很少有 ML 软件解决方案为 CUDA 以外的解决方案构建，这主要是因为为新硬件或 GPU 编程模型复制堆栈的工程成本很高。我们支持自动代码生成，而无需为每个 GPU 内核重新制作 GPU 内核，并为所有这些方式提供支持。话虽如此，性能仍然取决于低级 GPU 运行时的质量及其在每个平台上的可用性。我们为 Radeon 7900 XTX 选择 ROCm，为 Steamdeck 的 APU 选择 Vulkan。我们发现 ROCm 堆栈开箱即用。得益于 TVM unity 中高效的基于 Python 的开发流程，我们花了几个小时进一步带来了优化版本。我们做了以下事情来带来 ROCm 支持：

*   对现有目标（如 CUDA 和 Metal）重用整个 MLC 管道，包括内存规划、运算符融合等。
*   重复使用用 TVM TensorIR 编写的通用 GPU 内核优化空间并将其重新定位到 AMD GPU。
*   重用 TVM 的 ROCm 代码生成流程，通过 LLVM 生成低级 ROCm 内核。
*   最后，将生成的代码导出为可由 CLI、Python 和 REST API 调用的共享或静态库。

使用 MLC Python 包进行基准测试
---------------------

我们对 Llama 2 7B 和 13B 进行了 4 位量化基准测试。我们通过设置单个提示标记并生成 512 个标记来测量解码性能。所有结果都是针对单批次推理测量的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5y7eENoWt5ia43dPGUm7xN3UERiatP6ziaEp4vyeTIAV7KZr9ibicugRtc4Q/640?wx_fmt=png&from=appmsg)

对于单批次推理性能，随着 ROCm 5.6 的发布，其速度可达到 NVIDIA 4090 的 80%。

**注意比较**：我们的 CUDA 基线有多强？据我们所知，它是这项任务的最新技术。我们相信仍有改进的空间，例如通过更好的注意力优化。一旦这些优化在 MLC 中实现，我们预计 AMD 和 NVIDIA 的数字都会有所改善。如果仅在 NVIDIA 方面实施此类优化，差距将从 20% 扩大到 30%。因此，我们建议在查看此处的数字时设置 10% 的误差线

### 亲自尝试一下

我们提供预构建的轮子和说明，以便在您自己的设备上重现我们的结果。要运行这些基准测试，请确保您拥有在 Linux 中运行 ROCm 5.6 或更高版本的 AMD GPU。按照此处的说明安装启用了 ROCm 的预构建 MLC 包：运行下面的 Python 脚本，该脚本使用我们的 MLC 包来重现性能数字：

    from mlc_chat import ChatModule

MLC-LLM 还提供了一个 CLI，允许您与模型进行交互。对于 ROCm，需要从源代码构建 CLI。请按照此处的说明从源代码构建 CLI。

使用 Vulkan 和统一内存在 SteamDeck 上运行
------------------------------

让我们再看看更广泛的 AMD 设备，更具体地说，配备 AMD APU 的 SteamDeck。虽然 ROCm 中可用的 GPU VRAM 在 BIOS 中上限为 4GB，但 Mesa Vulkan 驱动程序具有强大的支持，允许缓冲区使用高达 16GB 的统一内存超越上限，这足以运行 4 位量化的 Llama-7B。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5uZkNPzQdibpmR1xP2901GYf6ATgqL1J4UD4qJpRHUZq51GQ3Goc9nrQ/640?wx_fmt=png&from=appmsg)

这些结果揭示了如何为更多样化的消费者提供更广泛的 AMD 设备支持。

讨论和未来工作
-------

硬件可用性已成为生成式 AI 时代的一个紧迫问题。ML 编译可以通过跨硬件后端实现高性能通用部署来提供帮助。鉴于目前的证据，如果价格合适且可用性高，我们认为 AMD GPU 可以开始用于 LLM 推理。

目前，我们的研究主要关注消费级 GPU。根据我们过去的经验，针对消费级 GPU 模型的 MLC 优化通常可以推广到云 GPU（例如从 RTX 4090 到 A100 和 A10g）。我们相信该解决方案可以推广到云和消费级 AMD 和 NVIDIA GPU，并且一旦我们能够访问更多 GPU，我们也会更新我们的研究。我们还鼓励社区在 MLC 通用部署流程的基础上构建解决方案。

这篇文章是正在进行的工作的一部分，旨在通过 MLC 实现高性能通用部署。我们还在积极研究可以推广我们研究的几个领域。

*   启用批处理和多 GPU 支持；
*   与 PyTorch 生态系统集成；
*   支持更多量化和模型架构；
*   在更多硬件后端引入更多自动优化。

我们最后的结论是，机器学习系统工程是一个持续的问题。NVIDIA 仍然凭借持续创新引领该领域，我们预计，随着 H100 等新硬件以及更重要的是软件演进的出现，这一格局将发生变化。因此，关键问题不仅在于现在构建正确的解决方案，还在于如何迎头赶上并不断将 ML 工程引入新平台。机器学习工程的生产力是这里的关键。得益于 Python-first ML 编译开发流程，我们在几个小时内获得了 ROCm 优化的支持。我们预计，随着我们探索更多实现通用部署和解决硬件可用性问题的想法，相关方法将变得更加有用。

  

MLC LLM 的源代码：https://github.com/mlc-ai/mlc-llm/