---
eid: cca201bdc6a7
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJDVjy7b0SDxDr6lbecWzLWIT3kvGuD94jmDLveasDdwNhNTE9cen6yrvk0J485rO8CJcMp9KfUSg/0?wx_fmt=jpeg)

BitNet.cpp 与 Llama.cpp : 在 CPU 上运行 LLM
======================================

梅胡尔古普塔 梅胡尔古普塔 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

选择哪个框架在 CPU 上运行大型 LLM？
----------------------

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJDVjy7b0SDxDr6lbecWzLW6hicYv9JGZ3V4kCQQLYib6fl1aicZrUqecooDKsh6KF1O5r34ZNPwflUA/640?wx_fmt=jpeg&from=appmsg)

照片由Liam Briese在Unsplash上拍摄

微软的 BitNet.cpp 现已推出，用于在本地系统中运行 1 位 LLM（来自论文：1 位 LLM 时代），能够在最小硬件上运行 100B LLM。Llama.cpp 已经是该领域的王者，它还试图通过消除使用 GPU 来运行 LLM 来实现类似的目标。

> 那么您应该使用哪个框架？

我们将在这篇文章中讨论这个问题。

什么是 1 位 LLM？
============

1 位 LLM 是一种大型语言模型，其参数采用三元表示，允许每个权重采用以下三个值之一：-1、0 或 1。这种方法显著降低了内存需求和计算成本，同时保持了与传统全精度模型相当的性能，从而能够在性能较弱的硬件上部署。

  

至于 Llama.cpp，它是由 Georgi Gerganov 开发的开源 C++ 库，实现了 LLaMA（Meta AI）架构，可在各种硬件平台上进行高效推理。它允许开发人员在消费级硬件上本地运行大型语言模型。

但是为什么BitNet.cpp或Llama.cpp如此重要？
==============================

运行一个像样的大型语言模型 (LLM) 通常需要大量的 GPU 内存，这通常超出了许多开发人员的承受能力。例如，一个 10 亿参数的模型可能需要 16 到 24 GB 的 GPU RAM，而更大的模型则需要更多的内存。

这些框架通过使用可显著降低内存需求的技术来解决此问题。通过将模型转换为较低精度的格式，它们允许强大的 AI 应用程序在标准硬件上运行，而无需大量 GPU 资源。这种可访问性使小型团队和个人开发人员能够尝试先进的 AI 技术。最终，BitNet.cpp 和 Llama.cpp 使 AI 更具包容性，并适用于更广泛的应用。

比较
==

我们将从多个角度对这些框架进行比较

1.  速度优化： BitNet.cpp 速度较快，可以达到人读速度（5-7 个 token/s），Llama.cpp 有所提升，但总体上落后于 BitNet，特别是在低比特量化场景。
    
2.  内存优化： BitNet.cpp 通过使用 1 位和三元参数表示，显著减少了内存占用。Llama.cpp支持量化，但无法达到相同的效率水平。
    
3.  CPU 适用性：两个框架均可在 CPU 上高效运行，但BitNet.cpp 专门针对 CPU推理进行了优化，与 Llama.cpp 相比，在各种架构中均表现出更好的性能。
    
4.  易用性： Llama.cpp 总体来说更加用户友好，社区支持也更加广泛，开发者可以更轻松地实现。BitNet.cpp 虽然功能强大，但可能需要对低位架构有更深入的了解。
    
5.  开发者家族： BitNet.cpp 由微软和学术机构开发，专注于高效的 LLM 部署，而 Llama.cpp 则由 Meta AI 的 LLaMA 模型家族社区驱动。
    
6.  支持的模型： BitNet.cpp 支持特定的 1 位模型，如 BitNet b1.58（目前只有 3 个），而Llama.cpp 支持更广泛的模型，包括 LLaMA 系列的各种配置。
    
7.  其他重要标准：与传统框架相比，BitNet.cpp 可将能耗降低高达 82%，适合资源受限的环境。相比之下，Llama.cpp 更注重性能，而不太注重能效。
    
8.    
    

总而言之，BitNet.cpp 在各个方面都比 Llama.cpp 更好（除了少数几个），因此是一个重大的游戏规则改变者。

但是，最终，正如作者所提到的，BitNet.cpp 基于 Llama.cpp 框架，因此可以视为支持 1 位 LLM 的 Llama.cpp 的升级版本。

您可以探索以下两个框架

  

GitHub - microsoft/BitNet，1 位 LLM 的官方推理框架
-----------------------------------------

### 1 位 LLM 的官方推理框架。通过创建帐户为 Microsoft/BitNet 开发做出贡献……

github.com

  

  

llama.cpp,C/C++ 中的 LLM 推理,下载llama.cpp的源码\_GitHub\_帮酷
----------------------------------------------------

### C/C++ 中的 LLM 推理。通过在 GitHub 上创建帐户为 ggerganov/llama.cpp 开发做出贡献。

github.com

  

结论：您应该选择哪一个？
============

最终，BitNet.cpp和Llama.cpp都提供了一些很棒的功能，但选择取决于您的需求。如果您需要顶级速度、内存效率和大量 LLM 的节能效果， BitNet.cpp无疑是最佳选择 — 这就像使用 1 位魔法对 Llama.cpp 进行重大升级。另一方面，如果您需要更广泛的模型支持、更简单的设置和活跃的社区，Llama.cpp仍然是一个不错的选择。

如果您希望突破最小硬件所能实现的极限，又不想花太多钱购买 GPU，那么 BitNet.cpp 就是您的不二之选。但如果您需要灵活性，或者您刚刚起步并想要一个久经考验的框架，那么 Llama.cpp 就是您的不二之选。

> 底线：尝试这两种方法，看看哪种方法适合您的需求，然后做出选择。无论哪种方法，您都将步入在日常硬件上运行的 LLM 的未来 — 无需高端 GPU！