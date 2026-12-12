---
eid: 353a6b597869
is_stale: false
matched_chains:
- core:H200
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:19'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL3fqu0UJIaicx0riah3bqyqV0VMVRMicUSQGniaeCfXCKjFI6brBrpYS93A/0?wx_fmt=jpeg)

BERT 只是一个单一的文本扩散步骤
==================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Nathan Barry

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLtogUxUYXTyu8ZmXVJhXyIBdJ6Z3icvY2xaVn6YQJeG7qc0TruDWpdnw/640?wx_fmt=gif&from=appmsg)

不久前，谷歌 DeepMind 发布了Gemini Diffusion，这是一个利用扩散技术生成文本的实验性语言模型。与传统的 GPT 式模型（一次生成一个单词）不同，Gemini Diffusion 通过逐步细化随机噪声来创建整段文本。

我读了论文《大型语言扩散模型》（https://arxiv.org/abs/2502.09992），惊讶地发现离散语言扩散模型其实只是掩蔽语言模型（MLM）的泛化，而我们自2018 年（https://arxiv.org/abs/1810.04805）以来一直在做这件事。我的第一个想法是：“我们能不能微调一个类似 BERT 的模型来做文本生成？” 出于好奇，我决定尝试一下这个概念的快速验证。

> 注意：写完这篇文章后，我偶然发现了一篇名为DiffusionBERT 的论文（https://arxiv.org/abs/2211.15029），它本质上做了同样的事情，但测试更加严格！如果你对这篇文章感兴趣，可以去看看。

Transformer简史
-------------

* * *

最初的 Transformer 架构于2017 年（https://arxiv.org/abs/1706.03762）推出，是一个编码器-解码器模型。2018 年，研究人员意识到该模型的编码器和解码器组件可以分离（随着BERT（https://arxiv.org/abs/1810.04805）和GPT（https://cdn.openai.com/research-covers/language-unsupervised/language\_understanding\_paper.pdf）的出现），并创建了两个不同的模型系列：

1.  **仅编码器模型（BERT 风格，双向）**

编码器模型使用掩码语言模型 (MLM) 作为训练目标：随机屏蔽每个输入的标记子集，并训练编码器重建缺失的标记（填补空白）。该模型一次性查看整个（部分屏蔽的）上下文，并学习双向表征。该架构在需要完整句子（或段落）表征的任务（例如分类和检索）中表现出色。

2.  **仅解码器模型（GPT 风格，自回归）**

解码器模型使用下一个标记预测作为训练目标：在每个位置 t，预测位置处的标记t+1 给予所有token 直到 t 作为上下文。仅使用左侧上下文来预测未来值（单向）。该架构在生成任务中表现出色，这些任务需要一次生成一个标记，例如开放式生成、摘要和翻译。

最初，BERT 在分类等任务中迅速得到应用，而 GPT 类模型直到后来才开始流行（由于最初功能有限）。最终，自回归（解码器）Transformer 的生成能力得到了显著提升。“下一个 token 预测”这一通用训练目标意味着，与编码器模型相比，BERT 拥有更大的用例空间。

离散语言传播模型
--------

* * *

扩散模型最初在图像生成中流行。在图像生成过程中，扩散模型逐渐向图像添加高斯噪声（正向过程），然后训练神经网络迭代地对其进行去噪（逆向过程）。图像连续扩散的高级总结如下：

1.  **前向过程**：从干净的图像_x₀_开始，然后在每个时间步添加少量（通常是高斯）噪声，直到最终得到接近纯噪声。
2.  **逆向过程**：训练模型（通常是 U-Net）来预测每个时间步的噪声，并通过离散的去噪步骤逐渐恢复原始图像。
    
      
    

将这个想法应用于语言意味着我们需要一种方法来向文本中添加噪声，然后逐步将其去除。最简单的方法是**基于掩蔽的噪声处理**：

1.  **前向（掩蔽）过程**：
    

*   在时间步长_t = 0 时_，您有一个完全未损坏的文本序列。
*   在每个后续时间步_t > 0_`<MASK>` ，根据预定义的时间表随机用特殊标记替换一部分标记（例如，逐渐将屏蔽比例从 0% 增加到 100%）。
*   到最后的时间步_T_时，整个序列可能会被屏蔽（所有标记都是`<MASK>`）。

3.  **逆向（去噪）过程**：
    

*   _训练一个模型（通常是标准的 Transformer 编码器）来预测在时间步t_处给定部分掩码序列的原始标记 ID 。
*   这类似于以不同的掩蔽率执行掩蔽语言建模：在早期时间步骤中，只有少数标记被掩蔽（易于预测）；在后期时间步骤中，许多标记被掩蔽（更难）。
*   通过将高掩码率的预测链接在一起回到零，您可以恢复（或生成）完整的序列。  
    

  

在这个离散文本扩散框架中，模型通过优化所有时间步长的去噪损失总和来学习数据分布的似然边界，而不是固定掩码概率的单个 MLM 目标。

由此可见，BERT 的掩蔽语言模型目标**与文本扩散的训练目标相同，但仅针对掩蔽率的一个子集**。通过引入可变的掩蔽率（从 0 到 1）和一系列预定的去噪步骤（受扩散理论的启发），我们可以将 BERT 的掩蔽语言模型目标转变为完整的生成过程。

RoBERTa 扩散
----------

* * *

2019 年，RoBERTa发布（https://arxiv.org/abs/1907.11692）。它本质上只是原始 BERT 模型的增强，具有更好的超参数、数据训练规模和更简单的训练目标（仅限 MLM，删除了下一句预测）。

在这里，我们使用 HuggingFace`transformers`和`dataset`库来引入原始的 RoBERTa 权重、分词器和 Trainer 类，以便在 WikiText 数据集上轻松微调模型。主要代码（完整代码在此 https://github.com/nathan-barry/RoBERTaDiffusion）如下所示：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLm9w1rsJsPCiavQkSlz6ibf8wH3KDHF30gWUicyadyiaFFOtCoSQNOVUDxA/640?wx_fmt=png&from=appmsg)

目前我们有 10 个扩散步骤，因此我们随机抽取一定比例页页在 (1.0, 0.9, 0.9, …, 0.1)中取值`mask_probs`，并在每批中屏蔽该百分比的标记。自定义`diffusion_collator`函数（参见此处的代码 https://github.com/nathan-barry/RoBERTaDiffusion/blob/main/finetune.py#L77）从`mask_probs`每批中采样一个掩码概率`p`，并将每个标记设置`<MASK>`为该`p`概率。

为了能够根据“提示”来调节生成过程，我们目前不会屏蔽前 16 个 token。这意味着在训练过程中，每个步骤都会始终以前 16 个 token 作为生成的上下文。

简化的代码`diffusion_collator`如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLFr8Rbrycb1oL5UlY2v80lzia5V0oMiaEbAYkz3TOuVqYaqpzNoRYsR5g/640?wx_fmt=png&from=appmsg)

为了进行推理，我们从一个大小为 256 的张量输入开始（因为我们要生成 256 个 token 的块）。前 16 个位置是与提示对应的 token ID，后 240 个位置只是`<MASK>`token。我们迭代去噪方案，每一步都会生成一个预测，然后再次对序列进行重新屏蔽。整个过程如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLUJQaRjIGmjUerd8taR550EdpDv8m4hyYlPa7WtQjibRhgGj8ia96MuvQ/640?wx_fmt=png&from=appmsg)

生成的简化代码如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLPd7Jryp7WVnLBB6jMSUniccM4oruvKogwJB9lqesaU1zmgdjvFN6dDA/640?wx_fmt=png&from=appmsg)

以下是在 H200 上训练 30 分钟后微调模型的示例输出生成（第一行是初始提示）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLUUFVDHWEWLg1ibyKriab9avo3A7atd2csIgMDXERM3q7wrFUexNyh4qw/640?wx_fmt=png&from=appmsg)

输出结果看起来出奇地一致！大部分问题其实只是 WikiText 格式的问题（标点符号 周围的空格`"`，连字符变成`-`）`@-@`。

以下是我们的扩散模型与 GPT-2 的比较：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLPvtRKialbeibJ7JRQcqrwf5EhiahHia8qOFAhu7iblNUabXabtzcyCWlR8Q/640?wx_fmt=png&from=appmsg)

我们看到 GPT-2 的输出更加连贯，速度也略快一些（约 9 秒 vs 约 13 秒），但我对自己的简单实现效果感到惊喜。这是一个很好的概念验证，借助 AR-Diffusion 和 Skip-Step Diffusion 等新方法（以及更优化的实现），质量和速度可以得到显著提升。

结论
--

* * *

我们已经看到，像 RoBERTa 这样的掩码语言模型最初是为填空任务设计的，可以通过将可变速率掩码解释为离散扩散过程，重新用于完全生成引擎。通过逐渐用`<MASK>`标记破坏文本，并训练模型以增加掩码强度的方式迭代去噪，我们有效地将标准的 MLM 目标转变为逐步生成的过程。

即使没有架构上的变化，经过微调的 RoBERTa 也可以在稍微修改训练目标后生成看起来连贯的文本，这验证了 BERT 风格模型本质上只是在一个掩蔽率上训练的文本扩散模型的想法。