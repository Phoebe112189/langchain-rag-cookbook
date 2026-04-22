---
eid: de89465f54ed
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDly7Bt17TKjOE8NvyQrsIgqhweQ9AGBUOTvyK84SXeRibaL6c3ibTfeJRg/0?wx_fmt=jpeg)

揭秘Transformer：现代人工智能背后的大脑
=========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

了解 Transformers 的初学者指南，了解 BERT、GPT 和 T5 等模型背后的架构
------------------------------------------------

Transformer**架构**是现代 AI 系统的支柱，为 ChatGPT 等聊天机器人和 DALL·E 等图像生成器等应用程序提供支持。Transformer 在 2017 年的论文_《Attention is All You Need》_**中首次亮相，彻底改变了 AI 处理语言和数据的方式，为生成式 AI**和其他尖端技术奠定了基础。

本文旨在将变压器架构分解为简单、直接的部分，以帮助您理解其关键组件和重要性。

神经网络简史
======

在深入研究 Transformer 及其组件之前，有必要重新了解一下什么是神经网络以及它们如何彻底改变了 AI。神经网络是一种旨在从数据中学习复杂模式的架构。它们通常被称为**通用函数逼近器，**因为它们可以在给定足够的数据和参数的情况下对任何函数进行建模，而无需对数据中的关系进行明确的数学公式化。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlsBsiaZ1aRTIL3K6iaMdKLa7iadZspvORGqCp22zg5H5j6VSCaVxUDZKcQ/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlsBsiaZ1aRTIL3K6iaMdKLa7iadZspvORGqCp22zg5H5j6VSCaVxUDZKcQ/640?wx_fmt=png&from=appmsg)

神经网络的简化架构图。图片来源。

然而，不同类型的数据会构建不同类型的神经网络。例如，图像可以通过**卷积神经网络 (CNN)**进行分析，该网络的设计考虑到了图像数据的二维结构。从 2012 年到 2018 年，CNN 架构在视觉任务（如物体检测、识别和分割）方面取得了巨大进展。然而，我们还没有针对文本数据的突破性进展。这是一个问题，因为作为人类，我们通过语言或文本进行交流。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlltt8w7bwKg4Hz3lOczuwBJJicHRib9weKiaOGqhAXNicxiau3DEmrkUKGEQ/640?wx_fmt=jpeg&from=appmsg)

CNN 的工作原理。图片来源。

那么，在 Transformer 出现之前，我们对文本数据做了什么处理？**循环神经网络 (RNN)**和**长短期记忆 (LSTM)**等模型通常用于序列数据，例如文本和音频。这些模型专为序列到序列任务而设计，例如翻译。例如，RNN 可以将英语句子作为输入，并按顺序处理每个单词以生成法语翻译。

语言的一个关键方面是单词的**顺序**非常重要，因为打乱单词顺序可能会完全改变其含义。例如，**一只猫坐在垫子上与****一只垫子坐在猫身上**是截然不同的_。_任何处理语言的模型都必须考虑这种顺序。RNN 通过按顺序一次处理一个单词来实现这一点，并保持内部状态以捕捉单词的顺序和上下文。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlNKzKRuu5NiahR6dAwhHk9gAAGgC5aSHiapxQvSYRsF6S4mQkibs444P8A/640?wx_fmt=png&from=appmsg)

循环神经网络架构。图片来源。

  

为什么是 Transformer？
=================

RNN 存在很多问题，但主要问题是其**顺序处理**和处理**长距离依赖关系**的困难。

*   **顺序处理：**训练的顺序性意味着我们无法并行化。这带来了挑战，因为我们不能仅仅通过添加更多 GPU 来加快速度。这也意味着训练速度难题会随着数据量的增加而加剧。
*   **长期依赖问题**：他们很难在长序列中保留信息。当他们读完一个长句子时，他们很可能已经忘记了一开始学到的东西。这也是在训练这些模型时，梯度消失等问题变得特别成问题的地方。

Transformer 能够解决顺序处理和长距离依赖的问题。Transformer 的训练可以并行化，这意味着我们可以使用大量数据。GPT-3（一种 Transformer 模型）在 45 TB 的数据上进行了训练！Transformer 通过一些关键创新实现了这一目标，其中最值得注意的是**注意力**机制，这使它们能够同时处理整个序列并专注于数据中最相关的部分。在下一节中，我们将更详细地讨论这些创新。

Transformer 架构
==============

Transformer 由两部分主要组成：**编码器**和**解码器**。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDl6FS796wow4sXFGibKUxUZQOzbDo8njMmHgwR5CD2O4wJiaKdn9tgndSQ/640?wx_fmt=png&from=appmsg)

Transformer 架构的编码器-解码器结构。图片来源。

编码器
---

编码器的工作是接收输入（例如一个句子）并创建有意义的表示。可以说，编码器块的主要任务是从训练数据中创建有意义的语言表示。编码器有多个层，每个层由以下部分组成：

*   **多头自注意力**
*   **前馈神经网络**

解码器
---

解码器根据编码器的表示和其自身的过去输出生成输出（例如，翻译文本或完成句子）。与编码器一样，解码器也有多个层，但具有额外的**交叉注意机制**来链接输入和输出。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlERX7hwpicmN7PcYibIUo3JEHuhZRwQOVrn27IU7qicYzicZyJicNP7Wu5Nw/640?wx_fmt=png&from=appmsg)

编码器和解码器可视化。图片来源。

变压器的关键创新
========

Transformer 架构引入了一些非常强大的概念。让我们一一介绍一下。

位置编码
----

Transformer 不会逐步处理序列，因此需要一种方法来理解单词的顺序。这是使用**位置编码来实现的，**它根据每个单词在序列中的位置为其向量添加一个数值。

例如：

*   第 1 个词：`[Embedding + Positional Encoding]`
*   单词 2：`[Embedding + Positional Encoding]`

这确保了对**“The cat sat”的**处理方式与对“Sat the cat”的处理方式不同**。**

您可以看到，我们将有关词序的信息存储在数据本身中，而不是网络结构中。由于网络是在大量数据上进行训练的，因此它会从数据本身中学习词序的重要性。这一创新使得 Transformer 比 RNN 更容易训练。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlbiaZyic8iaPCZEumfFiamiayD6gf3yFva7cIte6yJlrpw4G8gSKaEAgwJicg/640?wx_fmt=png&from=appmsg)

图片来源

自注意力机制
------

自注意力机制是 Transformer 架构带来的一项关键创新。它允许模型衡量并分配输入序列中每个单词相对于序列中所有其他单词的重要性。通过这样做，Transformer 可以学习语言的丰富表示。表示越好，解决不同的语言相关任务就越容易。例如，考虑以下句子：

**_猫坐在垫子上。_**

在处理单词**cat**时，模型应该关注**sat**（动作）和**mat**（位置），而不是像 这样的不相关的**词**。

自注意力机制通过为序列中的每个单词分配**注意力分数**来实现这一点。这些分数决定了每个单词相对于其他单词应该获得多少关注。

*   **输入表示**：首先使用嵌入层将每个单词转换为数字向量。
*   **注意力计算**：该模型使用三个矩阵计算注意力分数：
*   **查询（Q）：**代表当前单词。
*   **键（K）：**代表序列中的所有单词。
*   **价值（V）：**包含需要关注的信息。

查询、键和值矩阵是在训练过程中学习的。在推理或训练期间，使用这些矩阵和输入嵌入为每个单词计算查询、键和值向量。然后使用这些向量计算注意力，为相关单词分配更高的权重。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDl3NYD1VjDpqarM2H0Cg2vzejcOn26z8zLIbibToPo5KnxJSXibGMSdb0g/640?wx_fmt=png&from=appmsg)

图片来源

多头注意力机制
-------

Transformer 的另一个关键创新是**多头注意力**机制，它允许模型并行计算注意力多次，而不仅仅是一次。这使得模型能够同时从多个角度分析输入。

每个注意力头以不同的方式处理输入，捕获不同类型的关系，例如：

*   句法（例如主谓一致）
*   上下文（例如，句子中单词之间的关系）

交叉注意力
-----

解码器具有额外的**交叉注意机制**，可将编码器的输出与其自己的输入联系起来。这在翻译等任务中至关重要，因为输出必须与输入紧密一致。

例如，在将**The cat sat**翻译成法语（**_Le chat s'est assis_**）时，解码器确保**cat与****_chat_**对齐，而**sat与****_assis_**对齐。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIggP3Ldox9YUq2vQ8tlzDlIWu4wnQsiakNYaa5ibwXpUAibPqBnBCYC0qge8ZhrImk87niaUYz7aknjw/640?wx_fmt=png&from=appmsg)

图片来源

从 Transformer 到今天：人工智能模型的演变
===========================

Transformer 架构为 AI 的新时代奠定了基础，推动了针对不同任务定制的各种模型的开发。这些模型可以根据其架构大致分为：**仅编码器**、**仅解码器**或两者结合。

仅编码器型号
------

基于编码器的模型专注于理解和处理输入数据。它们擅长需要深度理解的任务，例如分类、情绪分析和实体识别。

*   **示例**：BERT（来自 Transformers 的双向编码器表示）是一个具有里程碑意义的仅编码器模型，专为问答和句子分类等任务而设计。

仅解码器模型
------

基于解码器的模型针对生成文本或序列进行了优化。这些模型通常用于语言建模和生成任务。

*   **示例**：GPT（生成式预训练 Transformer）、Gemini 和 Claude 是仅解码器模型，因其生成相关文本的能力而广为人知。

编码器-解码器模型
---------

有些任务既需要理解输入，又需要生成输出，例如翻译或摘要。编码器-解码器模型通过编码器处理输入并通过解码器生成输出来处理这些任务。

*   **示例**：T5（文本到文本传输转换器）和 BART 是突出的编码器-解码器模型，旨在有效地处理一系列文本到文本的任务。

更多资源
====

为了进一步了解变压器架构，我鼓励您阅读以下精彩资源：

1.  https://arxiv.org/abs/1706.03762
2.  https://jalammar.github.io/illusterated-transformer/
3.  https://www.mislavjuric.com/transformer-from-scratch-in-pytorch/