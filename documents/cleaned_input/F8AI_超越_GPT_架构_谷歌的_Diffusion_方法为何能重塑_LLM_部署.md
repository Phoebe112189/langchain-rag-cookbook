---
eid: 00d1e7d9d55e
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSmhpqkT1I6RhvVXFvibiczNgj8gM8cxNMeic6YJAFI5el7Go08LJ3X58jw/0?wx_fmt=jpeg)

超越 GPT 架构：谷歌的 Diffusion 方法为何能重塑 LLM 部署
======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSyRlw0X2aTRJSM1yPOicNJxDIicddlbjY1e0dSe1F17rYLSvExSYe5UVQ/640?wx_fmt=png&from=appmsg)

上个月，谷歌 DeepMind推出了全套全新 AI 工具和创新技术，并发布了Gemini Diffusion。该实验性研究模型采用基于扩散的方法来生成文本。传统上，像 GPT 和 Gemini 这样的大型语言模型 (LLM) 依赖于自回归，这是一种循序渐进的方法，每个单词都是基于前一个单词生成的。扩散语言模型 (DLM)，也称为基于扩散的大型语言模型 (dLLM)，采用一种在图像生成中更常见的方法，从随机噪声开始，逐渐将其细化为连贯的输出。这种方法显著提高了生成速度，并可以提高连贯性和一致性。 

Gemini Diffusion 目前可作为实验演示使用；请在此处注册等候名单 以获取访问权限。 

> **_（编者注：我们将于6 月 24 日至 25 日在旧金山举行的_****_VB Transform_**_上与 Google DeepMind、LinkedIn 和其他企业 AI 领导者一起，解析基于扩散的语言模型等范式转变以及在生产中运行它们所需的_ _条件。）_

**理解扩散与自回归**
------------

扩散和自回归是两种截然不同的方法。自回归方法按顺序生成文本，每次预测一个标记。虽然这种方法能够确保文本的连贯性和上下文跟踪，但它计算量大且速度慢，尤其对于长篇内容而言。

相比之下，扩散模型始于随机噪声，逐渐将其去噪为相干输出。当应用于语言时，该技术具有诸多优势。文本块可以并行处理，从而有可能以更高的速率生成完整的片段或句子。 

据报道，Gemini Diffusion 每秒可生成 1,000-2,000 个代币。相比之下，Gemini 2.5 Flash 的平均输出速度为每秒 272.4 个代币。此外，生成过程中的错误可以在精炼过程中得到纠正，从而提高准确性并减少幻觉的数量。在细粒度准确性和代币级控制方面可能会有所取舍；然而，速度的提升将彻底改变众多应用的格局。 

**基于扩散的文本生成如何工作？**
------------------

在训练过程中，DLM 会通过多步逐步破坏句子中的噪声，直到原始句子完全无法识别。然后，模型会逐步进行逆向训练，从噪声不断增加的版本中重建原始句子。通过迭代改进，模型能够学习对训练数据中所有合理句子的分布进行建模。

虽然 Gemini Diffusion 的具体细节尚未披露，但扩散模型的典型训练方法涉及以下关键阶段：

**前向扩散：**对于训练数据集中的每个样本，噪声会在多个周期（通常为 500 到 1,000 个周期）内逐渐添加，直到与随机噪声无法区分。 

**逆向扩散：**模型学习逆转噪声过程的每个步骤，本质上学习如何一次一个阶段地“去噪”损坏的句子，最终恢复原始结构。

该过程使用不同的样本和噪声水平重复数百万次，使模型能够学习可靠的去噪函数。 

训练完成后，该模型能够生成全新的句子。DLM 通常需要一个条件或输入，例如提示、类别标签或嵌入，来引导生成过程达到预期结果。该条件会被注入到去噪过程的每个步骤中，从而将初始的噪声块塑造成结构化且连贯的文本。 

**基于扩散的模型的优点和缺点**
-----------------

在接受 VentureBeat 采访时，谷歌 DeepMind 研究科学家、Gemini Diffusion 项目负责人之一 Brendan O'Donoghue 详细阐述了基于扩散的技术与自回归相比的一些优势。O'Donoghue 认为，扩散技术的主要优势如下：

*   **更低的延迟：**扩散模型可以在比自回归模型更短的时间内产生一系列标记。
*   **自适应计算：**扩散模型将根据任务难度以不同的速率收敛到一系列标记。这使得模型在简单任务上消耗更少的资源（并降低延迟），而在较难任务上消耗更多资源。
*   **非因果推理：**由于降噪器中的双向注意力机制，标记可以关注同一生成块内的未来标记。这使得非因果推理得以进行，并允许模型在块内进行全局编辑，从而生成更连贯的文本。
*   **迭代细化/自校正：**去噪过程涉及采样，这可能会像自回归模型一样引入误差。然而，与自回归模型不同的是，这些标记会被传回去噪器，从而有机会纠正误差。

O'Donoghue 也指出了其主要缺点：“服务成本较高，且第一个标记出现时间 (TTFT) 略长，因为自回归模型会立即生成第一个标记。对于扩散而言，只有当整个标记序列都准备好后，第一个标记才会出现。”

**性能基准**
--------

Google 表示，Gemini Diffusion 的性能可与 Gemini 2.0 Flash-Lite 相媲美。

**基准**

**类型**

**双子扩散**

**Gemini 2.0 Flash-Lite**

LiveCodeBench（v6）

代码

30.9%

28.5%

BigCodeBench

代码

45.4%

45.8%

LBPP（v2）

代码

56.8%

56.0%

SWE-Bench 验证\*

代码

22.9%

28.5%

人力评估

代码

89.6%

90.2%

马来西亚公共服务部

代码

76.0%

75.8%

GPQA 钻石

科学

40.4%

56.5%

2025年国际医疗设备展览会

数学

23.3%

20.0%

BIG-Bench 超硬

推理

15.0%

21.0%

全球MMLU（精简版）

多种语言

69.1%

79.0%

_\* 非代理评估（仅限单次编辑），最大提示长度为 32K。_

研究人员使用多个基准测试对这两个模型进行了比较，并根据模型首次尝试得出正确答案的次数进行评分。Gemini Diffusion 在编码和数学测试中表现出色，而 Gemini 2.0 Flash-lite 在推理、科学知识和多语言能力方面则更具优势。 

随着 Gemini Diffusion 的不断发展，我们完全有理由相信它的性能不会赶上更成熟的模型。O'Donoghue 表示，两种技术之间的差距“在基准性能方面基本已经缩小，至少在我们扩展到的相对较小的规模下是如此。事实上，在一些非局部一致性至关重要的领域，例如编码和推理，扩散技术可能具有一定的性能优势。”

**测试 Gemini 扩散**

VentureBeat 获准访问实验演示。在测试 Gemini Diffusion 的性能时，我们首先注意到的是它的速度。在运行 Google 提供的建议提示时，包括构建 Xylophone 和 Planet Tac Toe 等交互式 HTML 应用，每个请求都在三秒内完成，速度在每秒 600 到 1,300 个令牌之间。

为了通过实际应用程序测试其性能，我们要求 Gemini Diffusion 构建一个视频聊天界面，提示如下：

    Build an interface for a video chat application. It should have a preview window that accesses the camera on my device and displays its output. The interface should also have a sound level meter that measures the output from the device's microphone in real time.

在不到两秒钟的时间内，Gemini Diffusion 创建了一个带有视频预览和音频计的工作界面。 

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUkeljS8Eryg100ibZpLNKSIHT3zliaJ8dr6hdjoe22JdOFOrwoGX5G1lAX4QRHCoCJOHySLXZRtwg/640?wx_fmt=png&from=appmsg)

  

虽然这并非一个复杂的实现，但它可以作为MVP的开端，只需一些进一步的提示就能完成。需要注意的是，Gemini 2.5 Flash也生成了一个可用的界面，尽管速度略慢（大约需要7秒）。

Gemini Diffusion 还具有“即时编辑”功能，该模式允许用户粘贴文本或代码并实时编辑，几乎无需任何提示。即时编辑功能适用于多种文本编辑，包括纠正语法、更新文本以适应不同的读者群体，以及添加 SEO 关键词。此外，它还适用于重构代码、为应用程序添加新功能或将现有代码库转换为其他语言等任务。 

**DLM 的企业用例**
-------------

可以肯定地说，任何需要快速响应时间的应用程序都将受益于 DLM 技术。这包括实时和低延迟应用程序，例如对话式 AI 和聊天机器人、实时转录和翻译，或 IDE 自动完成和编码助手。O'Donoghue  
  
表示，对于利用“内联编辑（例如，获取一段文本并进行一些更改）”的应用程序，扩散模型的适用性是自回归模型所不具备的。由于“双向注意力机制提供的非因果推理”，DLM 在推理、数学和编码问题方面也具有优势。DLM  
  
仍处于起步阶段；然而，这项技术有可能改变语言模型的构建方式。它们不仅能够以比自回归模型更高的速度生成文本，而且它们能够回溯并修复错误，这意味着最终它们也可能产生更准确的结果。

Gemini Diffusion 进入了不断发展的 DLM 生态系统，其中两个值得关注的例子是Inception Labs 开发的Mercury和 GSAI 的开源模型LLaDa。这些模型共同反映了基于扩散的语言生成背后的广泛发展势头，并提供了一种可扩展、可并行的传统自回归架构替代方案。

venturebeat.com