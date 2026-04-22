---
eid: e27e49c1d987
is_stale: false
matched_chains:
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMUtksZa3ricGdDXHTFblulEB21lGQdctjf8WpgStCrYCB4Oz34rgibQIA/0?wx_fmt=jpeg)

图解 DeepSeek-R1：推理LLM 的秘诀
========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOM7rg0iaaziaiatQGaaaCI4BHp7QJchCL4NIeTVwFLXcvFic1iaw9YLwMsWQg/640?wx_fmt=png&from=appmsg)

DeepSeek-R1 是人工智能稳步发展的最新亮点。对于机器学习研发社区来说，这是一个重要的版本，原因如下：

  

1.  它是一个开放权重模型，具有更小、更精简的版本，并且
    
2.  它分享并反思了一种训练方法，以重现像 OpenAI O1 这样的推理模型。
    

在这篇文章中，我们将了解它是如何构建的。

内容：

*   回顾：LLM 的训练方式
    
*   DeepSeek-R1 训练秘诀
    
*   1- 长链推理 SFT 数据
    
*   2- 中期高质量推理 LLM（但非推理任务表现较差）。
    
*   3- 使用大规模强化学习（RL）创建推理模型
    

*   3.1- 大规模推理导向强化学习（R1-Zero）
    
*   3.2- 使用临时推理模型创建 SFT 推理数据
    
*   3.3- 一般 RL 训练阶段
    

*   架构
    

  

回顾：LLM 的训练方式
------------

与大多数现有的 LLM 一样，DeepSeek-R1 每次生成一个 token，但它擅长解决数学和推理问题，因为它能够花更多时间通过生成解释其思路链的思考 token 来处理问题。
------------------------------------------------------------------------------------------

  

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMTrGj8mw40xIkyXibiaUrQZ9SXDw7tvT9Vib6dymT6I53F1Lnh9bibwKGOg/640?wx_fmt=gif&from=appmsg)

  

下图展示了通过三个步骤创建高质量 LLM 的一般方法：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMN0VBk2FbxLJrslgkL0W624sIxicmJ7UIxz4E1aNQpvQwAz2vhLGXYLA/640?wx_fmt=jpeg&from=appmsg)

1) 语言建模步骤，我们使用大量网络数据训练模型来预测下一个单词。此步骤会生成一个基础模型。

2) 监督微调步骤，使模型更适合遵循指令和回答问题。此步骤产生指令调整模型或监督微调/SFT 模型。

3) 最后是偏好调整步骤，进一步完善其行为并符合人类偏好，最终得到您在游乐场和应用程序上与之交互的经过偏好调整的 LLM。

  

DeepSeek-R1 训练秘诀
----------------

DeepSeek-R1 遵循这个通用方法。第一步的细节来自前一篇关于 DeepSeek-V3 模型的论文。R1 使用前一篇论文中的_基础_模型（而不是最终的 DeepSeek-v3 模型），并且仍然经过 SFT 和偏好调整步骤，但具体执行细节有所不同。
------------------------------------------------------------------------------------------------------------------------------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMA3YUQQLpFyjWnibGn7B2q92EAw8e2FNM8k5qaDibbzV4H7W1u3w15Amw/640?wx_fmt=png&from=appmsg)

  

  

R1 的创建过程中有三件特别值得强调的事情。

### 1- 长链推理 SFT 数据

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMhA2xvndEYPQnKCbgxic3eVGUMDRNcSwNzWEzfYge05Rpyf7NSp67LoA/640?wx_fmt=png&from=appmsg)

  

这是大量的长链思维推理示例（60 万个）。这些示例很难获得，而且在这种规模下用人类进行标记的成本非常高。这就是为什么创建它们的过程是第二个需要强调的特殊之处

### 2- 中期高质量推理 LLM（但非推理任务表现较差）。

### 这些数据是由 R1 的前身创建的，R1 是一个未命名的兄弟模型，专门用于推理。这个兄弟模型的灵感来自第三个模型_R1-Zero_ （我们将很快讨论）。它之所以重要，不是因为它是一个很棒的 LLM，而是因为创建它只需要很少的标记数据以及大规模强化学习，从而形成一个擅长解决推理问题的模型。

然后，可以使用这个未命名的专家推理模型的输出来训练一个更通用的模型，该模型也可以执行其他非推理任务，达到用户对 LLM 的期望水平。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMM4zUsRJIWN0p589mFwjWb8hkVt4vlBl5JIYFFdL9UK6ztQcwVrLF1Q/640?wx_fmt=png&from=appmsg)

  

### 3- 使用大规模强化学习（RL）创建推理模型

### 这分两个步骤进行：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMIcx7gX6qxu3QQ6hOtiapic0WO5hdnV99dCTf701KrWPNoibaqIr2cX7Wg/640?wx_fmt=jpeg&from=appmsg)

#### **3.1 大规模推理导向强化学习（R1-Zero）**

在这里，RL 用于创建临时推理模型。然后使用该模型生成 SFT 推理示例。但创建此模型的前提是早期的实验创建了一个名为_DeepSeek-R1-Zero 的早期模型_。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMMHqPeOpE3yRsvmBTuWWT7mNqXpQgtEA625Vd2ZUiauCQpRpwRr8PVJg/640?wx_fmt=jpeg&from=appmsg)

R1-Zero 之所以如此特别，是因为它能够在没有标记的 SFT 训练集的情况下出色地完成推理任务。它的训练直接从预先训练的基础模型开始，经过 RL 训练过程（无 SFT 步骤）。它在这方面做得非常好，以至于可以与 o1 相媲美。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMibD6xf7jOORzSobHbCWwjWL45MW26eAiaTicxQox2lUTZTtiauxY9EA4zg/640?wx_fmt=jpeg&from=appmsg)

这很重要，因为数据一直是机器学习模型能力的推动力。这个模型如何摆脱这一历史？这指向两点：

1-现代基础模型已经跨越了一定的质量和能力阈值（该基础模型是在 14.8 万亿个高质量标记上进行训练的）。

2- 与一般聊天或写作请求不同，推理问题可以自动验证或标记。让我们用一个例子来说明这一点。这可以是作为此 RL 训练步骤一部分的提示/问题：

> 编写 Python 代码，获取数字列表，按排序顺序返回它们，但也在开头添加 42。

像这样的问题有很多种自动验证的方法。假设我们将这个输入给正在训练的模型，它会生成一个完成的结果：

*   软件 linter 可以检查补全的 Python 代码是否正确
    
*   我们可以执行 Python 代码，看看它是否能运行
    
*   其他现代编码 LLM 可以创建单元测试来验证所需的行为（无需自己是推理专家）。
    
*   我们甚至可以更进一步，测量执行时间，并使训练过程优先选择性能更高的解决方案而不是其他解决方案——即使它们是解决问题的正确 Python 程序。
    

  

我们可以在训练步骤中向模型提出这样的问题，并生成多种可能的解决方案。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMjHSvUk2yuvLib9DePM16T5VBLk7PrFVY14NahFMQ3FuohKRDv46wI4A/640?wx_fmt=png&from=appmsg)

我们可以自动检查（无需人工干预）并发现第一个补全甚至不是代码。第二个补全确实是 Python 代码，但并没有解决问题。第三个补全是一个可能的解决方案，但未通过单元测试，第四个补全是一个正确的解决方案。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMkExu87MUQy4GPeVjQHcibvibbI0cUzaCXNe7RNk9K5rbhWAibMuib9qjFQ/640?wx_fmt=png&from=appmsg)这些都是可以直接用于改进模型的信号。这当然是通过许多示例（小批量）和连续的训练步骤来完成的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMC5szVch3F7AdNf2y5PHL5W482sgunH6t0yqllzgjgGTqcz8mqhgzXA/640?wx_fmt=png&from=appmsg)这些奖励信号和模型更新是模型在 RL 训练过程中不断改进任务的方式，如论文中的图 2 所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMSmRv7yy5crNoUh5QjZRdo4b3LGCGHRwhdMuKrR1KuTmhFX4aIBk7Jw/640?wx_fmt=jpeg&from=appmsg)

与这种能力的提升相对应的是生成响应的长度，其中模型生成更多的思考标记来处理问题。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMEgxzAiamLT7RRoRMlziapG2ufFCkX6gulN0loO4brJA4aEVefL7TljNQ/640?wx_fmt=jpeg&from=appmsg)

这个过程很有用，但是尽管 R1-Zero 模型在这些推理问题上得分很高，但它还面临着其他问题，使得它的可用性不如预期。

> 虽然 DeepSeek-R1-Zero 表现出强大的推理能力，并自主开发出意想不到的强大推理行为，但它也面临一些问题。例如，DeepSeek-R1-Zero 面临着可读性差、语言混合等挑战。

  

R1 旨在成为更实用的模型。因此，它不是完全依赖 RL 过程，而是在本节前面提到的两个地方使用：

1-创建一个临时推理模型来生成SFT数据点

2-训练 R1 模型以改进推理和非推理问题（使用其他类型的验证器）

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMIcx7gX6qxu3QQ6hOtiapic0WO5hdnV99dCTf701KrWPNoibaqIr2cX7Wg/640?wx_fmt=jpeg&from=appmsg)

#### 3.2 使用临时推理模型创建SFT推理数据

为了使临时推理模型更加有用，它对几千个推理问题示例（其中一些是从 R1-Zero 生成和过滤的）进行了监督微调 (SFT) 训练步骤。本文将其称为“冷启动数据”

> **2.3.1. 冷启动**  
> 与 DeepSeek-R1-Zero 不同，为了防止基础模型在强化学习训练早期出现不稳定的冷启动阶段，对于 DeepSeek-R1，我们构建并收集少量的长 CoT 数据，以作为初始强化学习参与者对模型进行微调。为了收集此类数据，我们探索了几种方法：以长 CoT 的少样本提示为例，直接提示模型通过反思和验证生成详细答案，以可读格式收集 DeepSeek-R1-Zero 输出，并通过人工注释者的后期处理来完善结果。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMUobJpBqRR3po2hAfpDTjjm1JdU8uZtSibylR3A9YqB3cY45FWl79uCQ/640?wx_fmt=jpeg&from=appmsg)

但是，如果我们有这些数据，那我们为什么要依赖强化学习过程呢？这是因为数据的规模。这个数据集可能有 5,000 个示例（可以找到），但要训练 R1，需要 600,000 个示例。这个临时模型弥补了这一差距，并允许合成生成这些极其有价值的数据。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMhiaPmgibj8iboTRblQia5t6r98mRtvjiajrJVR1r7ssICNG9yOS6hXPN6VA/640?wx_fmt=png&from=appmsg)

如果您不熟悉监督微调 (SFT) 的概念，那么这是一个以快速和正确完成的形式向模型提供训练示例的过程。第 12 章中的这张图显示了几个 SFT 训练示例：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMlnO7cp4bklIVuTVq2CtOGHfpsicx8GqBsHTYc8j8j5HaVTsxXj0WbLQ/640?wx_fmt=jpeg&from=appmsg)

#### 3.3 通用 RL 训练阶段

这使得 R1 能够出色地完成推理以及其他非推理任务。这个过程与我们之前见过的 RL 过程类似。但由于它扩展到非推理应用程序，因此它利用了有用性和安全性奖励模型（与 Llama 模型类似）来处理属于这些应用程序的提示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMat1zXMYLiaI1E6Wg7dGmsOPzVsZoSI6y7pmIZGbib53Ac06iaCMU0icvVg/640?wx_fmt=png&from=appmsg)

  

架构
--

就像GPT2和GPT 3诞生之初的先前模型一样，DeepSeek-R1 是Transformer解码器块的堆栈。它由 61 个 Transformer 解码器块组成。前三个是密集的，但其余的是混合专家层（请参阅我的合著者 Maarten 的精彩入门指南：混合专家 (MoE) 的可视化指南）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMhBI0Nv39icG8vYphga2NxicmuaiczBibk8qoy6V58eb4p1tgdia0kXoTsMA/640?wx_fmt=png&from=appmsg)

就模型尺寸大小和其他超参数而言，它们看起来像这样：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMDazyWwYgXbuluhqPSTGcSrfY5DibUMIb9QiaemHibmVn7S9GMdPBCQLiaw/640?wx_fmt=png&from=appmsg)

有关模型架构的更多细节在他们之前的两篇论文中有所介绍：

*   DeepSeek-V3 技术报告
    
*   DeepSeekMoE：迈向终极专家专业化
    
    混合专家语言模型
    

  

### 结论

有了这个，你现在应该对 DeepSeek-R1 模型有了基本的了解。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMpaLkYnozsMFoPWPnjFa2dwWnnps1b9LW9IicE56vcMzrU5AY7NqrMFg/640?wx_fmt=jpeg&from=appmsg)

  

如果您觉得需要更多基础信息来理解这篇文章，我建议您购买一本《动手操作大型语言模型》或在O'Reilly上在线阅读并在Github上查看。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMH2BqsyNwuBwyxhtNprakSy2NSESh2YRGxSzd3BSTDRSiaEUgNZwdeZw/640?wx_fmt=jpeg&from=appmsg "书籍封面")

  

其他建议资源包括：

*   DeepSeek R1 复制 o1 的方法和推理LM 的未来 内森·兰伯特
    

  

*   专家混合(MoE) 的视觉指南 马丁·格鲁滕多斯特
    

*   Sasha Rush 的 YouTube 视频《对测试时间扩展的推测》（o1）
    
*   Yannis Kilcher 的DeepSeekMath：突破开放语言模型中数学推理的极限（论文解析）
    
*   Open R1是 HuggingFace 项目公开复刻 DeepSeek-R1
    
*   将 RL 重新纳入 RLHF
    

  

Jay Alammar