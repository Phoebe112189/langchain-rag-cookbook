---
eid: d56d28ddcde2
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:H100
- core:B200
- M7:Apple
- M7:NVIDIA
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gzv28YehjjWF08PHS2WibyudrFsKicuXw75A6dbPajHNco1cOnMPcWgVg/0?wx_fmt=jpeg)

HipKittens：速度与激情 AMD 内核
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

William Hu, Drew Wadsworth, Chris Ré, Simran Arora

**人工智能的发展受限于硬件。我们认为，开放人工智能的计算领域是当前最重要的任务之一。**为了实现这一目标，我们推出了 HipKittens：最先进的 AMD 内核以及一系列预设的编程原语，旨在简化 AMD 内核的开发！

_以 AMD 的 CUDA 等效技术HIP命名。_

### 构建多硅人工智能系统

尽管人工智能发展至今主要依赖于单一硬件供应商，但AMD的GPU硬件如今已能提供最先进的峰值计算和内存带宽。然而，由于AMD软件的成熟度不足，这种性能尚未应用于人工智能工作流程。

规格

NVIDIA B200 SXM5

AMD MI355X OAM

BF16 矩阵/张量

2.2 浮点运算/秒

2.5 浮点运算/秒

MXFP8 矩阵/张量

4.5 浮点运算/秒

5.0 浮点运算/秒

MXFP6 矩阵/张量

4.5 浮点运算/秒

10.1 浮点运算/秒

MXFP4 矩阵/张量

9.0 浮点运算/秒

10.1 浮点运算/秒

内存容量

180 GB

288 GB

内存带宽

8.0 TB/s

8.0 TB/s

表1：**硬件概览。**最新一代GPU平台的峰值内存和计算速度。

AMD 的软件生态系统包括高性能 AI 内核库AITER ；PyTorch 和一些编译器（ Triton、Mojo、TileLang）；以及AMD 基于 C++ 的内核编程模型Composable Kernel (CK) 。然而，尽管AMD 的部署规模已达千兆瓦级，但其软件仍然十分脆弱。

1.  **现有的软件产品无法持续达到最佳性能。CK**内核经常表现不佳（参见下文的评估）。AITER和PyTorch的性能不稳定；例如，AITER和PyTorch的SDPA Llama GQA反向内核在AMD MI355X GPU上分别仅达到当前最先进水平（SoTA）的30%和24%。而且，目前的编译器在性能上存在显著妥协，并且尚未展示出适用于AMD的可重用编程原语。此外，我们发现CDNA指令集架构（ISA）中缺少一些关于避免库冲突的关键硬件功能方面的文档，这在我们的技术深度分析博客中有所讨论。
    
      
    

我们进一步阐述对当前编译器的一些观察结果：

*   Mojo 的MHA 前向内核存在存储体冲突，在 MI355X 上仅能提供峰值性能的 50%（例如，在 B=16、H=16、N=2048、D=128 时为 430 TFLOPs）。
    
*   TileLang目前仅限于 CDNA3 内核，其 MHA 内核“与 PyTorch 性能相当”，而 PyTorch 是速度最慢的基准框架之一（见下方结果）。TileLang 缺少许多我们认为对 AMD 内核至关重要的功能，例如 32x32x16 等多种矩阵核心形状、buffer\_load\_dwordx4和 XCD 芯片交换等。此外，TileLang 还依赖于 Composable Kernel，这增加了库的复杂性。
    
*   在 AMD 平台上，Triton 在寄存器生命周期跟踪和降低内存访问次数方面存在问题，尤其是在使用性能最佳的内部函数时。例如，它可能无法回收寄存器或降低向量化加载次数。在我们的评估中，我们发现来自 AMD ROCm/Triton的 Triton 内核往往性能不佳（即使在标准的 BF16 GEMM 上也是如此）。
    

虽然此类编译器的 Pythonic 接口和可移植性很有帮助，但我们的目标是找出实现最佳性能的原则。

2.  **因此，AMD 性能最强的 AI 内核需要由**精通原始汇编语言**的专家进行手工优化。**这很难扩展到各种 AI 工作负载，因此，大多数广泛使用的 AI 工作负载在 AMD 上都不受支持/优化不足（例如，我们在某些注意力问题模型、非因果 gqa 反向传播、内存密集型内核中看到了这种情况）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gsmskqLtxGb6kbqFXibgp1RicNu5FoTf3lnyadEmrZSRK8o1MKzClda2A/640?wx_fmt=png&from=appmsg)

图：什么是原始装配体？看不懂？这正是重点！

**尽管如此，多硅内核开发的最佳前进道路仍然悬而未决！**

因此，人工智能界表示，CUDA 在人工智能软件领域拥有护城河：推文 #1、推文 #2、推文 #3等等。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gGaUwO2mNc8czRTeUwbVIDT2rgSP0pfRMIISiaJ4YKfcYJpF7TRud58g/640?wx_fmt=png&from=appmsg)

但话说回来，几年前开发高性能的NVIDIA内核也极其繁琐。使用底层CUDA/CUTLASS，从H100 GPU发布到开源注意力机制内核达到巅峰性能，耗时两年。NVIDIA的编译器和用于内核开发的LLM（底层逻辑模块）迄今为止为了简化而牺牲了性能，难以快速支持新的硬件特性。

**带有明确规范的原语正在简化编写高性能 NVIDIA 内核的过程！** 令人惊叹的是，得益于社区在所有这些 DSL 和 AI 助手方面的努力，NVIDIA 内核开发正变得越来越容易！去年，我们分享了我们对内核 DSL 的规范——保留熟悉的 PyTorch 风格，但将原语嵌入 C++，以获得最佳性能、简洁性和对硬件平台和 AI 工作负载的可扩展性。2024 年 5 月，我们发布了ThunderKittens (TK)，并很高兴地看到它的理念在今年被应用于一系列框架中，例如2025 年 9 月发布的 CuTe DSL、 2025 年 4 月发布的Tiny Grad “tinykittens”、2025 年 4 月发布的 TileLang以及2025 年 6 月发布的 Gluon 。看到 TK 被Together AI、Jump Trading 和Cursor等公司以及学术研究机构所采用，也令人欣喜。

**因此，我们好奇的是，是否需要全新的编程原语来简化 AMD 内核的开发，还是现有的原语就足够了。**我们并不清楚这项探索最终会走向何方；大多数 现代 内核都是围绕 NVIDIA 特有的硬件特性设计的。AMD 硬件与 NVIDIA 硬件存在显著差异（例如，没有_wgmma/tcgen05_流水线异步矩阵乘法、没有_tma_、没有_mbarriers_、没有寄存器重分配、共享内存更小、采用芯片组而非单芯片等等），我们不确定性能最终会如何，也不确定这些原语与 NVIDIA 框架相比会有多大的差异。

我们的探索最终催生了 HipKittens，这是一个精简且具有鲜明风格的 C++ 嵌入式编程原语集合，专为快速 AMD 内核而设计。我们发现：

1.  **这种分块抽象方法可以跨架构通用。**我们发现，在 NVIDIA GPU 上有效的基于分块的核心原语——包括分块类型、类似 PyTorch 的基于分块的批量计算运算符以及可组合的加载/存储接口——可以自然地移植到 AMD 架构上。
2.  **后端实现与架构密切相关。**由于硬件差异，AMD 和 NVIDIA 实现 tile 接口的底层内存访问模式（例如，内存交换方案、寄存器调度）有所不同。
3.  **调度策略会根据硬件限制进行调整。AMD**和 NVIDIA 的处理器内部以及处理器之间的调度模式有所不同，这反映了架构上的根本差异。Wave 专用化在 CDNA3 和 CDNA4 上的性能较差。然而，在 tile 粒度（而非单个寄存器或内存事务）上进行调度推理，仍然能够简化开发、保持代码可读性并实现最佳性能。

最终，我们发现基于图块的抽象在各种架构中都具有通用性，这证明了为人工智能加速器构建统一、高性能的编程模型是可行的。关键在于将接口（图块及其操作）与实现（图块如何映射到硬件）分离，从而使同一高级编程模型能够面向不同的GPU架构。

### 走出CUDA的护城河：HipKittens简介

我们首先探索了适用于 NVIDIA 的 ThunderKittens，然后是适用于 Apple Silicon 的 ThunderMittens，现在我们很高兴地与大家分享适用于 AMD 的 HipKittens (HK)！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0g69KwIxaZZLonuiaom7fXbXiaqKQzxiaUM7T9GHNbOyI52G3kCrB0lgPeQ/640?wx_fmt=png&from=appmsg)

图：小猫咪电影宇宙！迈向多硅人工智能！

HK内核性能优异，同时又易于阅读和修改！我们或许不再需要原始汇编代码来获得AMD内核的巅峰性能了！真是太好了！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gYoTwhmwTOhSkwSDJZvTMj6nlHUk7mCCsNswEVuJAs2eyHGYT9pW4Pw/640?wx_fmt=png&from=appmsg)

图：HipKittens 乘着 ~wave~（不是扭曲）。

我们来看一下结果：

1.  我们开发的前向内核仅用约 500 行代码编写，平均性能优于 AMD 的所有基准内核，包括用手工优化汇编语言编写的 AITER 内核！我们展示了不同的磁头尺寸（DD）和序列长度NN适用于因果关系和非因果关系。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gYEZwWsUn9DFyAdXdJ5mnteOaa027oduicEfU6uaEKXKtH2FtNY4KugA/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gwiaMu0cYfJaBwmqeP04uibicg4iaeHsXOJTuDxG1J1tIE0MzahlRdm6KcQ/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gqv6SsryIqH8Pia8kDgST6iahXjz3zXClK1nuu2I5PVUj4jiaEt136FTtA/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0goSmXrquWk2lAfzohKzJzzVWccsicTIySic5KGkoDP9AfcicyHfiao4dZrQ/640?wx_fmt=png&from=appmsg)

2.  我们的 GEMM 内核具有一个热循环，该热循环是<100<100代码行数少，性能却达到了巅峰。再次强调，AITER 和 HipBLASLT 内核是用……原始汇编语言编写的！

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0g9icpMAQgo7f7diaJ8O6GcBicyUmD8wibRVmbMLoEUqe5UbTFibnJs9kG6iaw/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gsIZyJqtVVW4KznXLOwswicYPE3ZViaE0C8L4VibQrV4OTdyD2OCC7g1EQ/640?wx_fmt=png&from=appmsg)

3.  与目前最强的基线方法相比，我们还获得了速度更快的反向传播、旋转和融合dropout残差层范数核！这些结果使用了头部维度128128我们改变序列长度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gJm5cNAEXWxic83uPN6oEicrchoN2mvVibYVOibjSqSIKm8Ikf9VWWyoAEw/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0glu46zaK8LAenQ5qDian4WCEYLekAdwMMA71gibicWMpmVuNqpK0onc7sA/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0gwxfVLtLFNA1IAX93xtVY7zWEKSeG0NBhmdaN3LpbvkTBicqZibfAyTkQ/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJliceTNG82f8oNiaJxRr9X0g5f04yTb0I3cH3vfqIrSWnrSv1nHJCroBCqw1v2oJQn67fMDo0oNflA/640?wx_fmt=png&from=appmsg)

### 多芯片人工智能时代即将到来！

要充分发挥人工智能的潜力，需要多样化的开放硬件。¹如今，这意味着要让 AMD GPU 真正普及。

我们希望人工智能在世界范围内得到更广泛的应用。人工智能的发展一直以来都依赖于单一的硬件供应商，但我们需要能够使用和试验各种类型的计算能力。我们需要能够使用目前最快的硬件。我们很高兴能通过 HipKittens 来帮助解决这些问题！

  

链接：

Arxiv :  https://arxiv.org/abs/2511.08083

代码 :  https://github.com/HazyResearch/HipKittens