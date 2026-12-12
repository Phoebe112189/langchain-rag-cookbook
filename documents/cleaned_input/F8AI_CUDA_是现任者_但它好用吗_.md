---
eid: ce22d1a4b45d
is_stale: false
matched_chains:
- core:NVIDIA
- core:黄仁勋
- core:CUDA
- M7:NVIDIA
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPUx9CibDu1L38mbEaUG5MXuftKicct8cLUM3b1KaQIGwBMPzonJfPZdIw/0?wx_fmt=jpeg)

CUDA 是现任者，但它好用吗？
================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPJuxaib5gTchbBlMgE3T23dsniaUo4fUlYOx8F2Ew0Gew71SCIfAibngFQ/640?wx_fmt=jpeg&from=appmsg)

回答 CUDA 是否“好”的问题比听起来要棘手得多。我们是在谈论它的原始性能？它的功能集？还是它在 AI 开发领域的更广泛影响？CUDA 是否“好”取决于你问的是谁以及他们需要什么。在这篇文章中，我们将从日复一日使用它的人（在 GenAI 生态系统中工作的人）的角度来评估 CUDA：

1.  对于基于 CUDA 进行构建的 AI 工程师来说，它是一个必不可少的工具，但它也伴随着版本控制方面的麻烦、不透明的驱动程序行为以及深度的平台依赖性。
    
2.  对于为 NVIDIA 硬件编写 GPU 代码的AI 工程师来说，CUDA 提供了强大的优化，但必须接受实现最佳性能所必需的痛苦。
    
3.  对于那些希望他们的AI 工作负载能够在来自多个供应商的 GPU 上运行的人来说，CUDA 是一个障碍，而不是解决方案。
    
4.  然后就是NVIDIA 本身——这家公司依靠 CUDA 积累了财富，带来了巨额利润，并巩固了其在 AI 计算领域的主导地位。
    
      
    

那么，CUDA 真的“好”吗？让我们从各个角度来一探究竟吧！🤿

  

人工智能工程师

如今，许多工程师都在AI 框架（如LlamaIndex、LangChain和AutoGen等代理库）之上构建应用程序，而无需深入研究底层硬件细节。对于这些工程师来说，CUDA 是一个强大的盟友。它的成熟度和在行业中的主导地位带来了显着的优势：大多数 AI 库都旨在与 NVIDIA 硬件无缝协作，而对单一平台的集体关注促进了整个行业的协作。

然而，CUDA 的主导地位也伴随着一系列持续的挑战。最大的障碍之一是管理不同 CUDA 版本的复杂性，这可能是一场噩梦。这种挫败感是许多模因的主题：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPicPe7uGAGiaML2UVraVjoawcawiaPpjnHu1Tm81S0icVPYCfuTaxwrZ9zA/640?wx_fmt=other&from=appmsg)

来源：  x.com/ordax

这不仅仅是一个梗，而是许多工程师的真实生活体验。这些 AI 从业者需要不断确保 CUDA 工具包、NVIDIA 驱动程序和 AI 框架之间的兼容性。不匹配可能会导致令人沮丧的构建失败或运行时错误，正如无数开发人员亲身经历过的那样：

> “我无法使用最新的 NVIDIA PyTorch docker 镜像构建系统。原因是 pip 安装的 PyTorch 是使用 CUDA 11.7 构建的，而容器使用的是 CUDA 12.1。”（github.com）

  

或者：

> “浏览 Nvidia GPU 驱动程序和 CUDA 开发软件可能具有挑战性。升级 CUDA 版本或更新 Linux 系统可能会导致 GPU 驱动程序损坏等问题。”（dev.to）

  

遗憾的是，这样的问题并不少见。修复这些问题通常需要深厚的专业知识和耗时的故障排除。NVIDIA 对不透明工具和复杂设置流程的依赖阻碍了新手的加入，并减缓了创新。

为了应对这些挑战，NVIDIA 历来都是向上发展，解决个别的点解决方案，而不是解决根本问题：CUDA 层本身。例如，它最近推出了NIM（NVIDIA 推理微服务），这是一套旨在简化 AI 模型部署的容器化微服务。虽然这可能会简化一个用例，但 NIM 也抽象了底层操作，增加了锁定并限制了对 CUDA 价值主张关键的低级优化和创新的访问。

虽然基于 CUDA 进行构建的 AI 工程师面临着兼容性和部署方面的挑战，但那些更接近实际工作的AI 模型开发人员和性能工程师则面临着完全不同的权衡。

AI 模型开发人员和性能工程师

对于不断突破 AI 模型极限的研究人员和工程师来说，CUDA 既是不可或缺的工具，也是令人沮丧的限制。对他们来说，CUDA 不是一个 API；它是他们编写的每个性能关键操作的基础。这些工程师在最低级别的优化上工作，编写自定义 CUDA 内核，调整内存访问模式，并充分利用 NVIDIA 硬件的性能。GenAI 的规模和成本要求这样做。但 CUDA 是否赋予了他们权力，还是限制了他们的创新能力？

尽管占据主导地位，但 CUDA 也显露出了它的老态。它是在2007 年设计的，远早于深度学习——更不用说 GenAI 了。从那时起，GPU 已经发生了巨大的变化，Tensor Cores和稀疏性特征成为 AI 加速的核心。CUDA 的早期贡献是让 GPU 编程变得简单，但它还没有发展出实现 Transformer 和 GenAI 性能所必需的现代 GPU 功能。这迫使工程师们不得不绕过它的局限性，才能获得他们的工作负载所需的性能。

CUDA 并不能完成现代 GPU 所能做的一切

FlashAttention-3（示例代码）和DeepSeek的创新等尖端技术要求开发人员将 CUDA 降至PTX（NVIDIA 的低级汇编语言）。PTX 仅部分记录，在硬件代际之间不断变化，对开发人员来说实际上是一个黑匣子。

更成问题的是，PTX 比 CUDA 更依赖 NVIDIA，可用性更差。然而，对于追求尖端性能的团队来说，别无选择——他们被迫绕过 CUDA，并承受巨大的痛苦。

Tensor Cores：性能所需，但隐藏在黑魔法背后

如今，AI 模型的大部分 FLOP 来自“ Tensor Core ”，而非传统的 CUDA Core。然而，直接对 Tensor Core 进行编程绝非易事。虽然 NVIDIA 提供了一些抽象概念（如 cuBLAS 和 CUTLASS），但要充分利用 GPU 仍然需要深奥的知识、反复试验，并且通常需要对未记录的行为进行逆向工程。随着每一代新 GPU 的出现，Tensor Core 都会发生变化，但文档却已过时。这使得工程师的资源有限，无法充分释放硬件的潜力。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPxBMk9D6KSSvoU4icWoBx5GPFcPe1NVMt84SD10yNzpqTnZT3sqOMa5Q/640?wx_fmt=jpeg&from=appmsg)

图片来源：NVIDIA

‍

AI 是 Python，但 CUDA 是 C++

另一个主要限制是，编写CUDA从根本上需要使用 C++，而现代 AI 开发绝大多数是用Python完成的。在 PyTorch 中开发 AI 模型和性能的工程师不想在 Python 和 C++ 之间来回切换——这两种语言的思维方式截然不同。这种不匹配会减慢迭代速度，产生不必要的摩擦，并迫使 AI 工程师在应该专注于模型改进时考虑低级性能细节。此外，CUDA 对C++ 模板的依赖导致编译时间非常缓慢，并且经常出现难以理解的错误消息。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuP69d1oItlC7PiaiaEd2uicAtickoibpSNPEqzjgZKYE1icm7BGA0lW2MZZxwA/640?wx_fmt=png&from=appmsg)

图片来源：XKCD

如果您乐意专门针对 NVIDIA 硬件进行开发，那么您将面临这些挑战。但是，如果您关心的不仅仅是 NVIDIA，该怎么办？

开发便携式软件的工程师和研究人员

并非所有人都乐意开发锁定在 NVIDIA 硬件上的软件，而挑战也显而易见。CUDA无法在其他供应商的硬件上运行（例如我们口袋里的超级计算机），而且没有其他产品能够提供 CUDA 在 NVIDIA 硬件上提供的全部性能和功能。这迫使开发人员多次为多个平台编写 AI 代码。

实际上，许多跨平台 AI 工作都举步维艰。TensorFlow 和 PyTorch 的早期版本有 OpenCL 后端，但它们在功能和速度方面都远远落后于 CUDA 后端，导致大多数用户坚持使用 NVIDIA。维护多个代码路径（NVIDIA 使用 CUDA，其他平台使用其他代码路径）成本高昂，而且随着 AI 的快速发展，只有大型组织才有资源进行此类工作。

CUDA 造成的分歧形成了一个自我强化的循环：由于 NVIDIA 拥有最大的用户群和最强大的硬件，大多数开发人员首先瞄准 CUDA，并希望其他人最终赶上来。这进一步巩固了 CUDA 作为 AI 默认平台的主导地位。

👉 我们将在下一篇文章中探讨 OpenCL、TritonLang 和 MLIR 编译器等替代方案，并了解为什么这些选项没有对 CUDA 的主导地位造成影响。

CUDA 对 NVIDIA 本身有好处吗？

当然，答案是肯定的： “CUDA 护城河”实现了赢家通吃的局面。到 2023 年，NVIDIA 将占据数据中心 GPU 市场份额的约 98%，巩固其在 AI 领域的主导地位。正如我们在之前的文章中所讨论的那样，CUDA 是NVIDIA 过去和未来产品之间的桥梁，推动了 Blackwell 等新架构的采用，并保持了 NVIDIA 在 AI 计算领域的领先地位。

然而，像Jim Keller这样的传奇硬件专家认为“ CUDA 是一片沼泽，而不是护城河”，这与让英特尔陷入困境的 X86 架构类似。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPBqwLBtcmiatIQtSrl2UMiaxGbnVYoh3WTmrElvYeYUVicshrLIHOba7vA/640?wx_fmt=jpeg&from=appmsg)

Jim Keller认为， “ CUDA 是一片沼泽，而不是护城河”

CUDA 怎么会成为 NVIDIA 的问题呢？有几个挑战。

CUDA 的可用性对 NVIDIA 影响最大

黄仁勋曾说过，NVIDIA 雇用的软件工程师比硬件工程师多，其中很大一部分专门负责编写 CUDA。但CUDA 的可用性和可扩展性挑战减缓了创新，迫使 NVIDIA 积极聘请工程师来解决这些问题。

CUDA 的重量减缓了新硬件的推出

CUDA 无法在 NVIDIA 自己的硬件版本之间提供性能可移植性，而且其库的庞大规模也是一把双刃剑。在推出像 Blackwell 这样的新一代 GPU 时，NVIDIA 面临着一个选择：重写 CUDA 或发布无法充分发挥新架构性能的硬件。这解释了为什么每次推出新一代时性能都不是最佳的。这种 CUDA 表面积的扩展成本高昂且耗时。

创新者的窘境

NVIDIA 对向后兼容性的承诺（CUDA 的早期卖点之一）现在已成为“技术债务”，阻碍了他们自身的快速创新能力。虽然维持对老一代 GPU 的支持对于他们的开发者群体来说至关重要，但它迫使 NVIDIA 优先考虑稳定性而不是革命性的变化。这种长期支持需要花费时间和资源，并可能限制他们未来的灵活性。

尽管 NVIDIA 已向开发人员承诺将保持连续性，但 Blackwell 无法在不破坏与 Hopper PTX 兼容性的情况下实现其性能目标——现在，一些Hopper PTX 操作无法在 Blackwell 上运行。这意味着那些绕过 CUDA 而选择 PTX 的高级开发人员可能会发现自己需要为下一代硬件重写代码。

尽管面临这些挑战，但NVIDIA 在软件方面的强大执行力和早期的战略决策为其未来发展奠定了良好的基础。随着 GenAI 的崛起和基于 CUDA 构建的生态系统的不断发展，NVIDIA 有望继续保持 AI 计算领域的领先地位，并迅速成长为全球最有价值的公司之一。

CUDA 的替代品在哪里？

总而言之，CUDA 既是福音，也是负担，这取决于你处于生态系统的哪一边。它的巨大成功推动了 NVIDIA 的主导地位，但它的复杂性、技术债务和供应商锁定给开发人员和 AI 计算的未来带来了重大挑战。

随着人工智能硬件的快速发展，一个自然而然的问题出现了：CUDA 的替代品在哪里？为什么还没有其他方法解决这些问题？在第 5 部分中，我们将探索最突出的替代方案，研究阻止它们突破 CUDA 护城河的技术和战略问题。🚀  

Chris Lattner