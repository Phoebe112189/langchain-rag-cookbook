---
eid: 8767569cfef4
is_stale: false
matched_chains:
- alibaba
- breakthrough:architecture:DeepSeek.?V3
- breakthrough:architecture:MoE.*架构
- breakthrough:architecture:Mixture.*of.*Experts
- breakthrough:architecture:新架构
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2fM9ccicGKPPRS2zefS6XQ9lgTEEdYmIfA0jRaeibmdarsG47kQJS9ebQ/0?wx_fmt=jpeg)

从DeepSeek V3到V3.2架构、稀疏注意力机制和强化学习更新——了解 DeepSeek 旗舰级开放权重模型的演变历程
==============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Sebastian Raschka, PhD

与 DeepSeek V3 类似，该团队选择在美国一个重要的长周末假期发布了他们的新旗舰型号。鉴于 DeepSeek V3.2 在 GPT-5 和 Gemini 3.0 Pro 上的出色性能，以及它同时也是一款开源型号，绝对值得仔细研究。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24oQAYjib05wI3MUngrU2UTZhz4IuKOIjY3LWv4gBiaqAe4Ewaq3YOYJw/640?wx_fmt=jpeg&from=appmsg)图1：DeepSeek V3.2与各厂商旗舰型号的基准测试对比。此图摘自DeepSeek V3.2报告，并附有注释。

  

我在《大型LLM架构对比》一文的开头就介绍了它的前身DeepSeek V3，之后随着新架构的发布，我不断扩充这篇文章。最初，由于我刚和家人一起度过感恩节假期，我计划只是在文章中添加一个章节来介绍新发布的DeepSeek V3.2，但后来我意识到其中包含的信息太多，所以我决定将其写成一篇更长的独立文章。

他们的技术报告涵盖了很多有趣的内容，也蕴含着很多值得学习的知识，让我们开始吧！

  

**1\. DeepSeek 发布时间表**
----------------------

虽然 DeepSeek V3 在 2024 年 12 月发布后并没有立即流行起来，但 DeepSeek R1 推理模型（基于相同的架构，以 DeepSeek V3 为基础模型）帮助 DeepSeek 成为最流行的开源权重模型之一，并成为 OpenAI、Google、xAI 和 Anthropic 等专有模型的合法替代品。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2LUARQoQaXgAhYic8cibvTvo55koZTuWsC0MqzEDvia24JiaOwa3PPIg4rg/640?wx_fmt=jpeg&from=appmsg)图 2：DeepSeek V3/R1 架构（2024 年 12 月）。我们将在后面的章节中重新审视并讨论架构细节。

  

那么，自 V3/R1 版本以来有什么新变化呢？我相信 DeepSeek 团队今年一定非常忙碌。然而，自 DeepSeek R1 版本发布以来，过去 10-11 个月里并没有发布任何重大版本。

就我个人而言，我认为开发一款大型LLM耗时一年左右是合理的，因为这需要大量的工作。然而，我在各种社交媒体平台上看到有人宣称这个团队“已经解散”（认为他们只是昙花一现）。

我相信DeepSeek团队也一直在忙于应对从NVIDIA芯片切换到华为芯片的问题。**顺便说一句，我与他们没有任何关联，也没有和他们联系过；这里的一切都基于公开信息**。据我所知，他们现在已经重新开始使用NVIDIA芯片了。

最后，也不是说他们什么都没发布。今年也陆续发布了一些小版本，例如 DeepSeek V3.1 和 V3.2-Exp。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2afGF6Itf0UFB4P6viawNpa1TkqygpIAvynQYkPzpD6mR6juxSvWxQNQ/640?wx_fmt=jpeg&from=appmsg)图 3：DeepSeek 自去年以来发布的产品。主要型号以红色标出。

  

正如我在 9 月份预测的那样，DeepSeek V3.2-Exp 版本旨在使生态系统和推理基础设施做好准备，以承载刚刚发布的 V3.2 模型。

V3.2-Exp 和 V3.2 使用了一种非标准的稀疏注意力机制变体，需要自定义代码，但稍后会详细介绍这种机制。（我原本打算在之前的《超越标准 LLM》文章中介绍它，但 Kimi Linear 正好在那时发布，所以我优先将其放在了本文关于新型注意力机制变体的章节中。）

  

**2\. 混合推理模型与专用推理模型**
---------------------

在深入探讨模型细节之前，不妨先了解一下模型的总体类型。最初，DeepSeek V3 作为基础模型发布，而 DeepSeek R1 则在此基础上增加了额外的后训练步骤，以开发专用的推理模型。下图总结了这一过程。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2l4ksa5nMHBKHxHsO9dzjqus6l6ysPebhgwmrBFeH5uicRJ79tPo9ynQ/640?wx_fmt=jpeg&from=appmsg)图 4：DeepSeek R1 训练流程概览。此图出自我的详细文章《理解推理LLM》。

  

您可以在我的文章《理解推理LLM》中阅读更多关于上图中训练流程的信息。

值得注意的是，DeepSeek V3 是一个基础模型，而 DeepSeek R1 是一个专用推理模型。

与 DeepSeek 并行，其他团队也发布了许多非常强大的开放权重推理模型。今年最强大的开放权重模型之一是 Qwen3。最初，它以混合推理模型的形式发布，这意味着用户可以在同一个模型中切换推理模式和非推理模式。（在 Qwen3 中，这种切换是通过分词器添加/省略`<think></think>`标签来实现的。）

从那时起，LLM 团队就发布了（在某些情况下还在两者之间来回切换）专用推理模型和指令/推理混合模型，如下面的时间线所示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2xjAjcA3IiaPBL1e64paSmEynBwZmiaF7tken2ehOtVF3jJbv2qtH9AJg/640?wx_fmt=jpeg&from=appmsg)图 5：今年发布的一些推理和混合模型的时间表。

  

例如，Qwen3 最初是一个混合模型，但 Qwen 团队后来发布了单独的指令模型和推理模型，因为它们更容易开发，并且在各自的用例中都产生了更好的性能。

一些模型，例如 OpenAI 的 gpt-oss，只有混合版本，用户可以通过系统提示选择推理强度（我怀疑 GPT-5 和 GPT-5.1 的处理方式类似）。

就 DeepSeek 而言，他们似乎走了相反的路，从专用推理模型（R1）转向了混合模型（V3.1 和 V3.2）。不过，我怀疑 R1 主要是一个研究项目，旨在开发推理方法以及当时最佳的推理模型。而 V3.2 版本可能更侧重于开发适用于不同用例的最佳通用模型。（在这种情况下，R1 更像是一个测试平台或原型模型。）

我还怀疑，虽然 DeepSeek 团队开发了具有推理能力的 V3.1 和 V3.2，但他们可能仍在开发专用的 R2 模型。

  

**3\. 从 DeepSeek V3 到 V3.1**
----------------------------

在更详细地讨论新的 DeepSeek V3.2 版本之前，我认为先概述一下从 V3 到 V3.1 的主要变化会很有帮助。

### **3.1 DeepSeek V3 概述和多头潜在注意力 (MLA)**

我在之前的几篇文章中已经详细讨论过 DeepSeek V3 和 R1。简单来说，DeepSeek V3 是一个基础模型，它采用了两个值得注意的架构特性：专家混合模型 (MoE) 和多头潜在注意力机制 (MLA)。

我想你现在应该对 MoE 比较熟悉了，所以我就不赘述了。不过，如果你想了解更多，我推荐你阅读我的文章《大型架构比较》中的简要概述，以便更好地理解相关背景。

另一个值得注意的亮点是 MLA 的使用。DeepSeek V2、V3 和 R1都采用了 MLA，它提供了一种节省内存的策略，与键值缓存配合使用效果尤佳。MLA 的基本思想是在将键值张量存储到键值缓存之前，先将其压缩到低维空间。

在推理阶段，这些压缩张量在使用前会被投影回其原始大小，如下图所示。这会增加一次矩阵乘法运算，但可以减少内存使用量。

（顺便一提，查询语句也会被压缩，但仅在训练阶段压缩，推理阶段不压缩。）

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq21ibib4tmv6ibFiaANKz9cNpy7gzasN7Bf7xnQzicmRBSYtuyB0CHvpJNoUA/640?wx_fmt=jpeg&from=appmsg)图 6：DeepSeek V3/R1 中的多头潜在注意力机制 (MLA)。（为简洁起见，未显示查询向量的压缩空间。）

  

上图展示了MLA背后的主要思想：首先将键和值投影到一个潜在向量中，然后将其存储在KV缓存中以减少内存需求。这需要在之后进行一次向上投影，还原到原始的键值空间，但总体而言，它提高了效率（可以类比LoRa中的向下投影和向上投影）。

请注意，查询语句也被投影到一个单独的压缩空间中，类似于键和值的处理方式。不过，为了简化起见，我在上图中省略了它。

顺便一提，正如前面提到的，MLA 在 DeepSeek V3 中并不是新事物，因为它的前身 DeepSeek V2也使用了它（甚至引入了它）。

### **3.2 DeepSeek R1 概述和基于可验证奖励的强化学习 (RLVR)**

DeepSeek R1 使用的架构与上述 DeepSeek V3 相同，区别在于训练方法。也就是说，DeepSeek R1 以 DeepSeek V3 为基础模型，并着重采用可验证奖励强化学习 (RLVR) 方法来提升模型的推理能力。

RLVR 的核心思想是让模型从可以通过符号或编程方式验证的响应中学习，例如数学和代码（当然，这也可以扩展到这两个领域之外）。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2GjANqfZBhleicqxDe547I5bia1eJxBdkWVvDJQcYAZrH3uvQcJX5xH4Q/640?wx_fmt=jpeg&from=appmsg)图 7：可验证任务的示例。

  

GRPO 算法（即 Group Relative Policy Optimization，群组相对策略优化）本质上是 Proximal Policy Optimization (PPO) 算法的简化版本，PPO 算法在强化学习与人类反馈 (RLHF) 中很流行，用于 LLM 对齐。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2SanNrd152hHxz5rGWTUa4y4yRR2k1ZJiavVp7jicns0b5TpTNQWTv5ibA/640?wx_fmt=jpeg&from=appmsg)图 8：_LLM 训练中强化学习设置的比较。传统的基于 PPO 的 RLHF 同时使用奖励模型（基于人类偏好训练）和评价模型（价值模型）来指导学习。GRPO 则消除了评价模型。基于 GRPO 的 RLVR 更进一步，移除了奖励模型，转而依赖于来自计算器或编译器等符号工具的可验证奖励。_

  

如果您对更多信息感兴趣，我在我的《LLM推理强化学习现状》一书中更详细地介绍了使用GRPO算法的RLVR训练（包括其背后的数学原理） 。

### **3.3 DeepSeek R1-0528 版本升级**

正如DeepSeek 团队自己所说，DeepSeek R1-0528 基本上是一个“小版本升级”。

架构与 DeepSeek V3/R1 相同，改进之处在于训练方面，使其与当时的 OpenAI o3 和 Gemini 2.5 Pro 相媲美。

遗憾的是，DeepSeek 团队并未公布具体实现细节；不过，他们表示部分原因在于训练后处理流程的优化。此外，根据已公布的信息，我认为托管版本的模型在推理阶段（推理时间更长）可能使用了更多计算资源。

### **3.4 DeepSeek V3.1 混合推理**

DeepSeek V3.1 是一款混合模型，兼具通用聊天（指令）和推理功能。也就是说，它不再需要开发两个独立的模型，而是使用一个模型，用户可以通过聊天提示模板切换模式（类似于最初的 Qwen3 模型）。

DeepSeek V3.1 基于 DeepSeek V3.1-Base，而 DeepSeek V3.1-Base 又基于 DeepSeek V3。它们都采用相同的架构。

  

**4\. DeepSeek V3.2-Exp 和稀疏注意力**
--------------------------------

DeepSeek V3.2-Exp（2025 年 9 月）版本更有意思。

最初，DeepSeek V3.2-Exp 在基准测试中并未名列前茅，因此发布之初并未引起太多关注。然而，正如我早在九月份就推测的那样，这很可能是一个早期实验版本，旨在为更大规模的版本做好基础设施（尤其是推理和部署工具）的准备，因为 DeepSeek V3.2-Exp 中包含一些架构上的改动。更大规模的版本是 DeepSeek V3.2（而非 V4），稍后会详细介绍。

那么，DeepSeek V3.2-Exp 有哪些新特性呢？首先，DeepSeek V3.2-Exp 是以 DeepSeek V3.1-Terminus 为基础模型进行训练的。DeepSeek V3.1-Terminus 是什么呢？它只是在上一节提到的 DeepSeek V3.1 的基础上进行了一些小的改进。

技术报告指出：

> DeepSeek-V3.2-Exp 是一个实验性的稀疏注意力模型，它  
> 通过持续训练为 DeepSeek-V3.1-Terminus 配备了 DeepSeek 稀疏注意力 (DSA) 机制。DSA 是一种由闪电索引器驱动的细粒度稀疏注意力机制，DeepSeek-V3.2-Exp 借助 DSA 显著提升了训练和推理效率，尤其是在长上下文场景下。

正如上文所述，这里的主要创新是 DeepSeek Sparse Attention (DSA) 机制，他们在对该检查点进行进一步训练之前，将其添加到 DeepSeek V3.1-Terminus 中。

该 DSA 由 (1) 闪电索引器和 (2) 标记选择器组成，其目标是选择性地减少上下文以提高效率。

为了解释其工作原理，我们先从滑动窗口注意力机制说起。例如，滑动窗口注意力机制（最近被 Gemma 和 Olmo 使用）是一种将注意力窗口限制在固定大小的技术，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2au92D8UkYvLhgfyB8YfMHHZQiaoUYqX2leibIE9a6OtVaraqMOViauHQg/640?wx_fmt=jpeg&from=appmsg)图 9：在滑动窗口注意力机制中，当前查询标记不会关注所有先前的标记，而只会关注其中的一个子集。

  

DSA 的思想与滑动窗口注意力机制类似：都只关注过去词元的一个子集。然而，DSA 并非通过固定宽度的滑动窗口来选择关注的词元，而是使用索引器和词元选择器来决定哪些过去的词元可以被关注。换句话说，DSA 关注的词元更加随机，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2ic8WdvkyBh130w1Bw3XP2nU7D0wCdpp5nUZjMBtEtXtqic4MrSuicbIWw/640?wx_fmt=jpeg&from=appmsg)图 10：在 DSA 中，当前标记可以关注过去选定数量的标记（而不是像常规因果注意力那样关注所有标记）。

  

然而，虽然我上面说的是“随机”，但过去标记的选择模式实际上并不是随机的，而是学习来的。

在实践中，DSA 使用其所谓的闪电索引器，基于所有先前的词元来计算每个新查询词元的关联度得分。为了进行此计算，闪电索引器使用 DeepSeek 的多头潜在注意力机制 (MLA) 中的压缩词元表示，并计算词元与其他词元的相似度。相似度得分本质上是查询向量和键向量经过 ReLU 函数处理后的缩放点积。

如果您对数学细节感兴趣，下面显示的是该闪电指数相似度评分的公式（摘自论文）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2JgibkWHJaXeKe0q55ibuO1jWc8LzXmH2I6TKLGW9dZymcuQibKSiadN5Gw/640?wx_fmt=png&from=appmsg)

这里，w 是一个学习得到的每个索引头权重系数，它决定了每个索引头对最终相似度得分的贡献程度。q_指_的是查询，_k_指的是键向量。以下是不同下标的列表：

*   _t_ ：当前查询标记的位置；
    
*   _s_ ：序列中前一个标记的位置（0 ≤ s < t）；
    
*   _j_ ：不同索引器头上的索引（为简单起见，上面的图 10 只显示了一个头），因此_q t, j_表示“索引器头_j中_当前标记_t的查询向量_”。
    
      
    

您可能会注意到，索引器只针对查询，而不是键。这是因为模型只需要决定每个新查询应该考虑哪些历史标记。键已经压缩并存储在 KV 缓存中，因此索引器无需针对不同的索引头再次对它们进行评分或压缩。

这里的 ReLU 函数，由于它是`f(x) = max(x, 0)`，会将负的点积位置置零，这在理论上可以实现稀疏性，但由于对不同的头部进行求和，索引器得分不太可能为 0。稀疏性实际上是来自单独的标记选择器。

独立的标记选择器仅保留少量高分标记（例如，前_k_个位置），并构建一个稀疏注意力掩码，屏蔽掉未包含在所选子集中的其他标记。（top- _k中的__k ，不要与_上述公式中用于键的_k_混淆，它是一个超参数，在 DeepSeek 团队分享的模型代码中设置为 2048。 ）

下图以流程图的形式展示了整个过程。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2mJd8jMIoj1O8woglNwgMh6AqLFSEHmr3jHO1D67CpeOXq7KQSW4XjQ/640?wx_fmt=jpeg&from=appmsg)图 11：DeepSeek V3.2 稀疏注意力机制的可视化总结。

  

总而言之，索引器和标记选择器使得每个标记关注模型学习到的最相关的几个过去的标记，而不是所有标记或固定的局部窗口。

这里的目标不是提高 DeepSeek V3.1-Terminus 的性能，而是减少性能下降（由于稀疏注意力机制），同时提高效率。

总体而言，DSA 将注意力机制的计算复杂度从二次方 O(𝐿 2 )（其中 L 是序列长度）降低到线性 O(𝐿𝑘)（其中 𝑘 (≪𝐿) 是选定标记的数量）。

  

**5\. 具有自验证和自改进功能的 DeepSeekMath V2**
------------------------------------

在讨论了 DeepSeek V3.2-Exp 之后，我们离本文的主题——DeepSeek V3.2——越来越近了。然而，在此之前，还有一个关键问题需要讨论。

2025 年 11 月 27 日（美国的感恩节），就在 DeepSeek V3.2 发布前 4 天，DeepSeek 团队发布了基于 DeepSeek V3.2-Exp-Base 的DeepSeekMath V2 。

该模型专为数学应用而开发，并在多项数学竞赛中取得了金牌成绩。本质上，我们可以将其视为 DeepSeek V3.2 的概念验证模型，引入了一项新的技术。

关键在于，推理模型（例如 DeepSeek R1 等）需要借助外部验证器进行训练，并且模型会自主学习如何在得出最终答案之前编写解释。然而，这些解释可能并不正确。

正如DeepSeek团队简洁明了地指出，常规RLVR的不足之处如下：

> \[...\] 正确答案并不保证推理正确。
> 
> \[...\] 模型可以通过有缺陷的逻辑或幸运的错误得出正确答案。

DeepSeek R1 RLVR 方法旨在解决的另一个局限性是：

> \[...\] 许多数学任务，如定理证明，需要严格的逐步推导，而不是数值答案，因此最终答案奖励并不适用。

因此，为了改进上述两个缺点，本文训练了两个模型：

1.  基于LLM的定理证明验证器。
    
2.  主要模型（证明生成器）使用基于 LLM 的验证器作为奖励模型（而不是符号验证器）。
    
      
    

除了上述通过 LLM 进行自我验证之外，他们还使用自我改进（将在我即将出版的《从零开始构建推理模型》一书的第 5 章中介绍）来让 LLM 迭代地改进自己的答案。

### **5.1 自我验证**

为中间步骤设置LLM评分并非新鲜事。关于所谓的过程奖励模型，已有一系列研究专门关注这一点。例如，《基于过程和结果反馈的数学应用题求解》（2022）或《让我们一步一步验证》（2023），还有许多其他相关研究。

过程奖励模型的挑战在于，很难检查中间奖励是否正确，而且还可能导致奖励作弊。

在2025年1月发表的DeepSeek R1论文中，他们没有使用过程奖励模型，因为他们发现：

> 在我们的实验中，与大规模强化学习过程中引入的额外计算开销相比，它的优势是有限的。

本文成功地以自验证的形式重现了这一问题。其动机在于，即使不存在参考解，人们在阅读证明和识别问题时也能进行自我纠错。

因此，为了开发更好的数学证明编写模型（下图中的 LLM 1），他们开发了下图中的证明验证器（LLM 2），它可以作为 LLM 作为评判器来对证明器（LLM 1）的输出进行评分。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2BmMG694sWcf8MmEA2rlDPiabut5L4Joo3gFT43hyqH2R0Dk6aic3tmMA/640?wx_fmt=jpeg&from=appmsg)图 12：通用数学证明生成器（LLM 1）和验证器（LLM 2）设置。

  

验证器 LLM（LLM 2）接受一个评分标准来对生成的证明进行评分，其中分数是

*   “1. 证明完整严谨，所有逻辑步骤均有清晰的论证；”
    
*   “0.5 分，适用于整体逻辑严密但存在少量错误或遗漏细节的证明；”
    
*   “对于存在致命逻辑错误或严重漏洞的根本性缺陷的证明，则判为 0 分。”
    
      
    

对于证明验证器模型，他们首先使用 DeepSeek V3.2-Exp-SFT，这是一个基于 DeepSeek V3.2-Exp 并通过对推理数据（包括数学和代码）进行监督式微调而创建的模型。然后，他们使用强化学习进一步训练该模型，奖励机制包括格式奖励（检查解决方案是否符合预期格式）和基于预测分数与实际分数（由数学专家标注）接近程度的分数奖励。

证明验证器（LLM 2）的目标是检查生成的证明（LLM 1），但谁来检查证明验证器本身呢？为了使证明验证器更加健壮，并防止其产生虚假问题，他们开发了第三个LLM，即元验证器。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2gLll4NfUM4Vhl3dkPgTyUosqlcNEH5Nmkn46EAdsR9edoQJNTL8bUQ/640?wx_fmt=jpeg&from=appmsg)图 13：元验证器（LLM 3）检查验证器（LLM 2）是否正确验证生成器（LLM 1）。

  

与 LLM 2 类似，元验证器 (LLM 3) 也采用强化学习技术开发。虽然并非必须使用元验证器，但 DeepSeek 团队报告称：

> 经元验证器评估，验证器证明分析的平均质量得分从 0.85 提高到 0.96，同时保持了证明得分预测的相同准确度。

这确实是一个很有意思的设置。如果你熟悉生成对抗网络（GAN），你可能会发现其中的相似之处。例如，证明验证器（可以把它想象成 GAN 中的判别器）可以改进证明生成器，而证明生成器又可以生成更好的证明，从而进一步推动证明验证器的发展。

元分数用于验证器（LLM 2）和生成器（LLM 1）的训练过程中。它不用于自改进循环的推理阶段，我们将在下一节中讨论这一点。

### **5.2 自我完善**

上一节我们讨论了自我验证，即分析解决方案的质量。其目的是为了实现自我改进，这意味着 LLM 可以根据反馈修改其答案。

传统上，在自改进（一种成熟且流行的推理扩展技术）中，我们会使用同一个 LLM 来生成和验证解，然后再进行改进。换句话说，在前面的图 12 和图 13 中，LLM 1 和 LLM 2 是同一个 LLM。因此，传统的自改进过程如下所示：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2A5Yh8C1CyK0x4WpuUchibY0gdBTY8Zjxkh4yICAFdQ51nb3t7fF0EcQ/640?wx_fmt=jpeg&from=appmsg)图 14：一个经典的自改进迭代，其中我们使用相同的 LLM 来生成初始响应（输出 1）、评估（Eval）和改进后的答案（输出 2）。

  

然而，DeepSeek 团队发现，在实践中，使用同一个 LLM 进行生成和验证存在一个关键问题：

> 当被要求一次性生成并分析自身的证明时，生成器往往会声称其正确，即使外部验证者能够轻易识别出缺陷。换句话说，虽然生成器可以根据外部反馈改进证明，但它无法像专门的验证者那样严谨地评估自身的工作。

由此可以推断，他们使用了独立的证明生成器（LLM 1）和证明验证器（LLM 2）。因此，这里使用的自精化循环与下图所示的循环类似。需要注意的是，我们省略了 LLM 3，它仅在验证器（LLM 2）的开发过程中使用。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2UTQzYrNCZYLkqsg3Eu6crS2BYBpmqLV8wSG4szqpFup8ZTlGpl8ytg/640?wx_fmt=jpeg&from=appmsg)图 15：使用单独的验证器 LLM（LLM 2）进行自改进。

  

然而，在实践中，与图 15 不同的是，DeepSeek 团队使用了与图 14 中经典自改进循环相同的生成器和验证器 LLM：

> “所有实验都使用同一个模型，即我们最终的证明生成器，它同时执行证明生成和验证。”

换句话说，独立的验证器对于训练至关重要，它能改进生成器，但在生成器足够强大之后，推理阶段就不再需要它了。与简单的单模型自改进相比，关键区别在于最终的证明器是在更强大的验证器和元验证器的指导下训练的，因此它已经学会将这些规则应用于自身的输出。

此外，在推理过程中使用这种二合一的 DeepSeekMath V2 验证器在资源和成本方面也很有益处，因为它比运行第二个 LLM 进行证明验证要减少复杂性和计算需求。

回到图 14 和图 15 所示的自改进概念，两图都展示了两次迭代的自改进过程（初始迭代和改进后的答案）。当然，我们可以增加迭代次数。这是一个经典的推理规模权衡：迭代次数越多，生成答案的成本就越高，但整体准确率也越高。

在论文中，DeepSeek 团队使用了多达 8 次迭代，但看起来准确率还没有达到饱和。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2sfbkdwFVlKtCeU4QiavngnW4icLSibRlJPZgWTR8YZjN0HhGlBiay6XL4g/640?wx_fmt=jpeg&from=appmsg)图 16：额外的自改进迭代提高了准确率。此图出自DeepSeekMath V2 论文。Best@32 准确率多数投票法也称为“自洽性”，在我的著作《从零开始构建推理模型》的第四章中有详细介绍。

  

**6\. DeepSeek V3.2（2025年12月1日）**
---------------------------------

我们在上一节中花了这么多时间讨论 DeepSeekMath V2 的原因是：a) 它是一个非常有趣的概念验证，通过自验证和自改进技术进一步推进了具有可验证奖励的强化学习 (RLVR) 的思想；b) 自验证和自改进技术也在 DeepSeek V3.2 中使用。

但在深入探讨这部分内容之前，我们先来对 DeepSeek V3.2 进行一个总体概述。这款型号意义重大，因为它与目前的旗舰型号相比性能非常出色。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24oQAYjib05wI3MUngrU2UTZhz4IuKOIjY3LWv4gBiaqAe4Ewaq3YOYJw/640?wx_fmt=jpeg&from=appmsg)图 17：DeepSeek V3.2 与各厂商旗舰型号的基准测试对比。此图摘自DeepSeek V3.2 报告，并附有注释。

  

与 DeepSeek 的其他几款型号类似，V3.2 附带了一份不错的技术报告，我将在接下来的章节中讨论这份报告。

### **6.1 DeepSeek V3.2 架构**

当然，该模型的主要动机是提升整体模型性能。例如，与 DeepSeekMath V2 一样，它在数学基准测试中达到了顶尖水平。此外，该模型在训练时也考虑到了工具的使用，并且在其他任务（例如代码和智能体任务）上也表现出色。

与此同时，DeepSeek 团队指出计算效率是其主要驱动因素。因此，他们将 V2 和 V3 中的多头潜在注意力 (MLA) 机制与 V3.2 中新增的 DeepSeek 稀疏注意力 (DSA) 机制结合使用。事实上，论文中提到“DeepSeek-V3.2 使用的架构与我们在前文中讨论过的 DeepSeek-V3.2-Exp 完全相同”。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2VZfyLIII9JNGp0Es8ibEjf5PWObq8NEC2njaBqbIkrVW5reIV2bu3Mg/640?wx_fmt=jpeg&from=appmsg)图 18：DeepSeek V3.2 架构。

  

正如我之前提到的，DeepSeek V3.2-Exp 的发布很可能是为了让生态系统和推理基础设施做好准备，以承载刚刚发布的 V3.2 模型。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq2gr13lhqNAXzFmmk3aSQWGQL6fKcrur1Phw3cibvqBA7aXe086HukcvA/640?wx_fmt=jpeg&from=appmsg)图 19：得益于 DeepSeek 稀疏注意力机制 (DSA) 的推理成本节省。图摘自DeepSeek V3.2 报告。

  

有趣的是，正如上面论文中的截图所示，DeepSeek 团队后来又改用了 NVIDIA 芯片（据称他们在尝试使用华为芯片进行模型训练之后）。

由于其架构与 DeepSeek V3.2-Exp 相同，因此有趣的细节在于训练方法，我们将在接下来的章节中讨论这些方法。

### **6.2 强化学习更新**

总体而言，DeepSeek 团队采用了与 DeepSeek R1 类似的基于组相对策略优化 (GRPO) 算法的强化学习与可验证奖励 (RLVR) 方法。不过，也有一些值得探讨的更新。

最初，DeepSeek R1 使用

*   格式奖励（以确保答案格式正确）；
    
*   语言一致性奖励（这样模型在编写响应时就不会在不同的语言之间交替）；
    
*   以及主要验证者奖励（无论数学或代码问题的答案是否正确）
    

DeepSeek V3.2 版本更改了奖励机制：

> 对于推理和智能体任务，我们采用基于规则的结果奖励、长度惩罚和语言一致性奖励。对于一般任务，我们采用生成式奖励模型，其中每个提示都有其自身的评估标准。

例如，他们取消了格式奖励，但为智能体任务增加了长度惩罚。然后，对于没有符号验证器（数学）或代码解释器来验证答案的一般任务，他们使用奖励模型（另一个训练用于输出奖励分数的LLM）。

所以，听起来该流程不再像 DeepSeek R1 那样完全基于验证器的 RLVR，而是 RLVR（用于可验证领域）和更标准的 LLM 作为评判者的奖励建模（用于其他所有领域）的混合体。

对于数学领域，他们表示还“采用了 DeepSeekMath-V2 的数据集和奖励方法”，我们在本文前面已经讨论过。

### **6.3 GRPO 更新**

关于 GRPO 本身，即 RLVR 管道中的学习算法，他们也对 DeepSeek R1 论文中的原始版本进行了一些更改。

过去几个月里，数十篇论文提出了对 GRPO 的改进方案，以提高其稳定性和效率。今年早些时候，我在《LLM 推理强化学习现状 》一文中介绍了其中两个比较流行的方案：DAPO 和 Dr. GRPO。

简而言之， DAPO 算法在GRPO 的基础上进行了改进，引入了非对称裁剪、动态采样、词元级损失以及基于长度的显式奖励塑造。而 Dr. GRPO 算法则直接修改了 GRPO 的目标函数，移除了长度和标准差归一化。

最近发表的Olmo 3 论文也采用了类似的修改，我将其摘录如下：

*   **零梯度信号滤波：**我们移除奖励完全相同的实例组（即优势标准差为零的批次），以避免在梯度为零的样本上进行训练，类似于 DAPO（Yu 等人，2025）。\[DAPO\]
    
*   **主动采样：**我们采用一种新颖且更高效的动态采样方法（Yu et al., 2025），在零梯度滤波的情况下保持一致的批次大小。详情请参见 OlmoRL 基础架构。\[DAPO\]
    
*   **词元级损失：**我们使用词元级损失来对批次内的词元总数进行归一化（Yu et al., 2025），而不是按样本进行归一化，以避免长度偏差。\[DAPO\]
    
*   **无 KL 损失：**我们移除 KL 损失，这是一种常见的做法（GLM-4.5 团队等，2025；Yu 等，2025；Liu 等，2025b），因为它允许策略更新的限制更少，并且移除它不会导致过度优化或训练不稳定。\[DAPO 和 GRPO 博士\]
    
*   **提高裁剪上限：**我们将损失函数中的裁剪上限值略高于裁剪下限值，以便对标记进行更大幅度的更新，正如 Yu 等人 (2025) 所提出的。\[DAPO\]
    
*   **截断重要性抽样：**为了调整推理引擎和训练引擎的对数概率之间的差异，我们按照 Yao 等人 (2025) 的方法，将损失乘以截断重要性抽样比率。
    
*   **不进行标准差归一化：**在计算优势时，我们不采用Liu等人（2025b）提出的方法，即不采用组标准差进行归一化。这消除了难度偏差，即奖励标准差较低的题目（例如，难度过高或过低的题目）的优势会因归一化项而显著增大。\[GRPO博士\]
    
      
    

DeepSeek V3.2 中的 GRPO 修改幅度稍小一些，我以与 Olmo 3 类似的方式进行了总结：

*   **针对特定领域的 KL 强度（包括数学领域的零强度）：**与 DAPO 和 Dr. GRPO 在数学类强化学习中总是移除 KL 项不同，DeepSeek V3.2 在目标函数中保留了 KL 项，但会根据不同的领域调整其权重。不过，他们也指出，对于数学领域，非常弱甚至零强度的 KL 项往往效果最佳。（但他们并没有完全移除 KL 项，而是将其作为超参数。）
    
*   **无偏KL估计：**如上所述，DeepSeek V3.2并未移除KL惩罚项。除了将其视为一个可调参数外，他们还提出了一种改进GRPO中KL惩罚项估计方式的方案：使用与主损失相同的权重比对KL项进行重新加权，从而使KL梯度能够真正反映样本来自旧策略而非当前策略的事实。
    
*   **离策略序列掩蔽：**当模型在多个梯度步骤中重复使用展开数据（展开数据是指模型生成的完整序列）时，DeepSeek V3.2 会测量当前策略与每个完整答案的展开策略之间的偏差程度，并直接丢弃那些既有负优势又“离策略过高”的序列。这样可以防止模型学习过于离策略或过时的数据。
    
*   **保持 MoE 模型的路由：**对于 Mixture-of-Experts 主干网络，它们会记录在部署期间激活了哪些专家，并在训练期间强制执行相同的路由模式，因此梯度更新是针对那些产生了采样答案的专家。
    
*   **保留 top-p / top-k 的采样掩码：**当 rollouts 使用 top-p 或 top-k 采样时，DeepSeek V3.2 会存储选择掩码，并在计算 GRPO 损失和 KL 损失时重新应用该掩码，以便训练时的动作空间与采样期间实际可用的动作空间相匹配。
    
*   **保留 GRPO 的原始优势归一化：**GRPO 博士指出，GRPO 的长度和每组标准差归一化项会使优化结果偏向于过长的错误答案，并过分强调非常简单或非常困难的问题。GRPO 博士通过移除这两个项并回归到无偏的 PPO 式目标函数来解决这个问题。相比之下，DAPO 转向了词元级损失，并且改变了长答案和短答案的权重。然而，DeepSeek V3.2 保留了 GRPO 的原始归一化，而是专注于其他修复，例如上述方法。
    
      
    

总的来说，DeepSeek V3.2 比其他一些最近的模型更接近原始的 GRPO 算法，但也添加了一些逻辑上的调整。

### **6.4 DeepSeek V3.2-特殊和扩展思维**

DeepSeek V3.2 还有一个名为 DeepSeek V3.2-Speciale 的极端扩展思维版本，它在强化学习阶段仅使用推理数据进行训练（更类似于 DeepSeek R1）。除了仅使用推理数据进行训练外，他们还降低了强化学习阶段的长度惩罚，使模型能够输出更长的响应。

生成更长的响应是一种推理缩放形式，响应由于长度增加而成本更高，但作为回报，可以获得更好的结果。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxNk3yvawUnAZvBMshLDq24FFgXIgw7RF4T7bMU6qewnKybdytR4BDY7wFk1GTicxJHXyAfOH5OUg/640?wx_fmt=jpeg&from=appmsg)图 20：“扩展思维”Speciale 模型实现了更高的准确率，但也生成了更多的标记。

  

**7\. 结论**
----------

在本文中，我没有涵盖 DeepSeek V3.2 训练方法的全部细节，但我希望与之前的 DeepSeek 模型进行比较，有助于阐明要点和创新之处。

总之，值得关注的要点有：

*   DeepSeek V3.2 采用了与 DeepSeek V3 以来所有前身类似的架构；
    
*   主要的架构调整是，他们添加了来自 DeepSeek V3.2-Exp 的稀疏注意力机制，以提高效率；
    
*   为了提高数学成绩，他们采用了 DeepSeekMath V2 的自验证方法；
    
*   训练流程有几项改进，例如 GRPO 稳定性更新（请注意，该论文还涉及蒸馏、长上下文训练、类似于 gpt-oss 的工具使用集成等其他几个方面，这些内容我们在本文中没有涵盖）。
    
      
    

无论 DeepSeek 模型与其他较小的开源模型或专有模型（如 GPT-5.1 或 Gemini 3.0 Pro）相比的市场份额如何，有一点是肯定的：DeepSeek 的发布总是很有趣的，而且从开源模型检查点附带的技术报告中总能学到很多东西。