---
eid: 54ef06d0fa4f
is_stale: false
matched_chains:
- alibaba
- breakthrough:architecture:DeepSeek.?V3
- breakthrough:embodied:World.*Model
- breakthrough:embodied:世界模型
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfrDM6uRG0cwtGYoFYCDuOlWb6lG9MdlC1C3f2qCiarBibHL8hmO2eqPag/0?wx_fmt=jpeg)

超越标准LLM —— 线性注意力混合模型、文本扩散模型、代码世界模型和小递归Transformer模型
===================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Sebastian Raschka, PhD

从 DeepSeek R1 到 MiniMax-M2，如今最大、功能最强大的开放式 LLM 仍然是自回归解码器式变压器，它们建立在原始多头注意力机制的各种变体之上。

然而，近年来我们也看到了标准线性模型（LLM）的替代方案涌现，从文本扩散模型到最新的线性注意力混合架构。其中一些旨在提高效率，而另一些，例如代码世界模型，则旨在提升建模性能。

几个月前，我分享了一篇关于大型 LLM 架构对比的文章，主要关注基于 Transformer 的 LLM。之后，我收到了很多关于我对其他方法的看法的问题。（最近，我在 PyTorch 2025 大会上也做了一个简短的演讲，并承诺会向与会者撰写一篇关于这些替代方法的文章。）所以，这篇文章来了！

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfEVHtjY05XWVqn1y7nMGRf0QIa5ib42EQGLlk8WeucJiaxXKlGVG2Gn2A/640?wx_fmt=jpeg&from=appmsg)图 1：LLM 架构概览。本文主要介绍图中黑色方框内的架构。解码器式 Transformer 架构已在我的文章《架构大对比》中介绍。其他非框架式架构可能会在以后的文章中进行介绍。

  

请注意，理想情况下，上图所示的每个主题都至少值得单独撰写一篇文章（希望将来能够实现）。因此，为了控制本文篇幅，许多章节都比较简短。不过，我希望本文仍然能够作为近年来涌现的各种有趣的 LLM 替代方案的入门介绍。

PS：上述 PyTorch 大会演讲将上传至 PyTorch 官方 YouTube 频道。在此期间，如果您感兴趣，可以观看下方的练习录像版本。

Could not load video.

（这里还有一个 YouTube 版本。）

1\. 基于Transformer的LLM
=====================

基于经典_“注意力机制”（Attention Is All You Need， arxiv.org/abs/1706.03762）_架构的Transformer型大语言模型（LLM）在文本和代码领域仍然处于领先地位。如果我们只关注2024年末至今的一些亮点，值得关注的模型包括：

*   DeepSeek V3/R1
    
*   OLMo 2
    
*   Gemma 3
    
*   Mistral Small 3.1
    
*   Llama 4
    
*   Qwen3
    
*   SmolLM3
    
*   Kimi K2
    
*   gpt-oss
    
*   GLM-4.5
    
*   GLM-4.6
    
*   MiniMax-M2
    
      
    

还有更多。

（以上列表主要针对开源型号；还有一些专有型号，例如 GPT-5、Grok 4、Gemini 2.5 等，也属于此类。）

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfJhzzrhCDRc7zRFicicUS2KCk7RskufeiajUfToljGpJLVj1jz3B9VS0UA/640?wx_fmt=jpeg&from=appmsg)图 2：过去一年中发布的最值得关注的解码器式变压器概览。

  

由于我多次讨论和撰写过基于Transformer的LLM，我假设您已经熟悉其基本概念和架构。如果您想了解更多，我在《LLM架构大比较》一文中对上述架构（如下图所示）进行了比较。

（旁注：我本可以将 Qwen3-Next 和 Kimi Linear 与其他 Transformer-状态空间模型 (SSM) 混合模型归为一类，放在概览图中。就我个人而言，我认为其他 Transformer-SSM 混合模型是带有 Transformer 组件的 SSM，而这里讨论的模型（Qwen3-Next 和 Kimi Linear）则是带有 SSM 组件的 Transformer。但是，既然我已经将 IBM Granite 4.0 和 NVIDIA Nemotron Nano 2 列入 Transformer-SSM 的类别中，那么将它们归为同一类也是合理的。）

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPf9pSUtfBOLrlSRlwJVE0IX2ibYPYWlZ8GOxHCQ1q2ajVtjHnVY2bK3zA/640?wx_fmt=jpeg&from=appmsg)图 3. 我在《大型架构比较》（https://magazine.sebastianraschka.com/p/the-big-llm-architecture-comparison）一文中讨论的架构子集。

  

如果您正在使用或研究逻辑学习模型（LLM），例如构建应用程序、微调模型或尝试新算法，我会优先选择这些模型。它们经过测试和验证，性能优异。

此外，正如_《大型架构比较》_一文中所讨论的，还有许多效率改进方法，包括分组查询注意力、滑动窗口注意力、多头潜在注意力等等。

然而，如果研究人员和工程师不去尝试其他替代方案，那就太无趣（也太短视了）。因此，接下来的章节将介绍近年来涌现的一些有趣的替代方案。

2.（线性）注意力混合模型
=============

在讨论“更多不同”的方法之前，我们先来看看那些采用了更高效注意力机制的基于Transformer的LLM模型。特别是，我们关注的是那些性能随输入词元数量呈线性而非二次方增长的模型。

最近，线性注意力机制重新兴起，以提高 LLM 的效率。

在《Attention Is All You Need》论文（2017）中提出的注意力机制，又称缩放点积注意力，仍然是当今LLM中最流行的注意力机制变体。除了传统的多头注意力之外，它还被用于更高效的变体，例如分组查询注意力、滑动窗口注意力和多头潜在注意力，正如我在演讲中讨论的那样。

**2.1 传统注意力机制和二次成本**
--------------------

原始注意力机制的复杂度与序列长度呈二次方关系：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfnZe3R0rNchXu3oYVzBibWXMuicmVQ14WicBykzIJMpmBb8uZpxbttajDw/640?wx_fmt=png&from=appmsg)

这是因为查询 (Q)、键 (K) 和值 (V) 是_n_乘_d 的_矩阵，其中_d_是嵌入维度（一个超参数），_n_是序列长度（即标记的数量）。

（更多详情请参阅我的文章《理解和编码LLM中的自注意力、多头注意力、因果注意力和交叉注意力》）

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfZnM2WzLHgGPqlcS9IibA8oBYPH3LASbOBNO4X5QHydSziciapwYlKkgyA/640?wx_fmt=jpeg&from=appmsg)图 4：多头注意力中传统的缩放点积注意力机制的示意图；由于序列长度 n 引起的注意力的二次方成本。

  

  

**2.2 线性注意力**
-------------

线性注意力机制的变体已经存在很长时间了，我记得在 2020 年代看过很多相关的论文。例如，我记得最早的论文之一是 2020 年发表的《Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention 》（arxiv.org/abs/2006.16236），其中研究人员对注意力机制进行了近似：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfqKbFo3ebcvlFBLxp3hukkN9P2ewrcUNKVoZHibEC2JsMdFXaIFEDkeQ/640?wx_fmt=png&from=appmsg)

这里，ϕ(⋅) 是一个核特征函数，设置为 ϕ(x) = elu(x)+1。

这种近似是有效的，因为它避免了显式计算 n×n 注意力矩阵QK T。

我不想过多赘述这些早期的尝试。但关键在于，它们将时间和内存复杂度都从 O(n²) 降低到了 O(n)，从而大大提高了注意力机制处理长序列的效率。

然而，由于降低了模型精度，这些方法从未真正得到应用，而且我从未真正见过这些变体应用于开放权重最先进的LLM中。

**2.3 线性注意力复兴**
---------------

今年下半年，线性注意力机制的变体有所复兴，一些模型开发者也出现了一些反复，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfpUkIU8EqJwSdrAczG5NzlJhqtPJ5tsUhqYOVgibRlBn4HocuVkatGbw/640?wx_fmt=jpeg&from=appmsg)图 5：线性注意力混合架构概述。

  

第一款引人注目的机型是MiniMax-M1（arxiv.org/abs/2506.13585） ，它迅速引起了广泛关注。

MiniMax-M1 是一个 456B 参数的混合专家 (MoE) 模型，其中 46B 为有效参数，该模型于 6 月份发布。

随后，在八月份，Qwen3 团队推出了 Qwen3-Next，我在上文中对此进行了更详细的讨论。九月份，DeepSeek 团队发布了DeepSeek V3.2 。（DeepSeek V3.2 的稀疏注意力机制并非严格线性，但其计算成本至少是亚二次方的，因此我认为将其与 MiniMax-M1、Qwen3-Next 和 Kimi Linear 归为同一类是合理的。）

这三个模型（MiniMax-M1、Qwen3-Next、DeepSeek V3.2）在其大部分或全部层中用高效的线性变体替换了传统的二次注意力变体。

有趣的是，最近剧情出现了转折，MiniMax 团队发布了他们全新的 230B 参数 M2 模型，该模型没有采用线性注意力机制，而是回归了常规注意力机制。团队表示，线性注意力机制在生产级 LLM 中难以应用。它在处理常规提示时似乎表现良好，但在推理和多轮任务中准确率很低，而这些任务不仅对常规聊天会话至关重要，对智能体应用也同样重要。

这原本可能是一个转折点，表明线性注意力机制或许最终并不值得继续研究。然而，事情变得更加有趣了。10 月，Kimi 团队发布了他们采用线性注意力机制的全新Kimi Linear模型（arxiv.org/abs/2510.26692）。

对于这种线性注意力方面，Qwen3-Next 和 Kimi Linear 都采用了门控 DeltaNet，我将在接下来的几节中讨论它，作为混合注意力架构的一个例子。

**2.4 Qwen3-Next**
------------------

我们先来看 Qwen3-Next，它用门控 DeltaNet +门控注意力机制的混合体（arxiv.org/abs/2412.06464， arxiv.org/abs/2505.06708）取代了常规的注意力机制，这有助于在内存使用方面实现原生 262k 的 token 上下文长度（之前的 235B-A22B 模型原生支持 32k，通过YaRN扩展支持 131k， arxiv.org/abs/2309.00071）。

他们的混合机制将门控 DeltaNet 模块与门控注意力模块以 3:1 的比例混合，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfTab3bSH0lRs3zlY9PiciaPN48fd92u1OMt5vFXXmvMGG2s51qIDYFs0Q/640?wx_fmt=jpeg&from=appmsg)图 6：带有门控注意力和门控 DeltaNet 的 Qwen3-Next。

  

如上图所示，注意力机制可以实现为门控注意力（Gated Attention）或门控DeltaNet（Gated DeltaNet）。这意味着该架构中的48个Transformer模块（层）会在这两种机制之间交替使用。具体来说，如前所述，它们以3:1的比例交替使用。例如，Transformer模块如下所示：

    ──────────────────────────────────Layer 1 : Linear attention → MoELayer 2 : Linear attention → MoELayer 3 : Linear attention → MoELayer 4 : Full attention → MoE──────────────────────────────────Layer 5 : Linear attention → MoELayer 6 : Linear attention → MoELayer 7 : Linear attention → MoELayer 8 : Full attention → MoE──────────────────────────────────...

除此之外，架构相当标准，与Qwen3类似：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfvo92leqoibMcqrPPcmDlYbJ0WYL5xOTEn31gNYLA7aaSicavqybYkNQw/640?wx_fmt=png&from=appmsg)图 7：之前的“常规”Qwen3 模型（左）与 Qwen3-Next（右）并排显示。

  

那么，什么是门控注意力机制和门控DeltaNet机制？

**2.5 门控注意力**
-------------

在深入探讨 Gated DeltaNet 本身之前，我们先简单了解一下“门控”。正如您在上图中 Qwen3-Next 架构的上半部分所看到的，Qwen3-Next 使用了“门控注意力”。这本质上是在常规的完全注意力机制基础上增加了一个 sigmoid 门控。

为了便于说明，我在下面的`MultiHeadAttention`示例代码（基于我的《LLM 从零开始》一书第三章的代码）中添加了一个简单的门控机制：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfT4OCEoayL5nicbJYVaeiaZOibyAzJYK0CMRLNLwVbW4Jy5qBFddW8Yic7w/640?wx_fmt=jpeg&from=appmsg)

  

正如我们所见，在像往常一样计算注意力之后，该模型使用来自同一输入的另一个门控信号，应用 sigmoid 函数将其值保持在 0 到 1 之间，并将其与注意力输出相乘。这使得模型能够动态地放大或缩小某些特征。Qwen3-Next 的开发者表示，这有助于提高训练稳定性：

> \[...\] 注意力输出门控机制有助于消除注意力汇聚和大量激活等问题，从而确保模型的数值稳定性。

简而言之，门控注意力机制调节标准注意力机制的_输出_。下一节我们将讨论门控DeltaNet，它用循环的delta规则记忆更新取代了注意力机制本身。

**2.6 门控 DeltaNet**
-------------------

那么，什么是 Gated DeltaNet 呢？Gated DeltaNet（全称为_Gated Delta Network_ ）是 Qwen3-Next 的线性注意力层，旨在替代标准的 softmax 注意力机制。正如前文所述，它源自论文《Gated Delta Networks: Improving Mamba2 with Delta Rule》 （arxiv.org/abs/2412.06464）。

Gated DeltaNet 最初被提出作为 Mamba2 的改进版本，它将 Mamba2 的门控衰减机制与 delta 规则相结合。

Mamba 是一种状态空间模型（Transformer 的替代方案），这是一个值得在未来单独介绍的大话题。

delta 规则部分指的是计算新值和预测值之间的差异（delta，Δ），以更新用作记忆状态的隐藏状态（稍后会详细介绍）。

（旁注：熟悉经典机器学习文献的读者可以将其视为受生物学启发的赫布学习：“同时激活的细胞会相互连接。”它本质上是感知器更新规则和基于梯度下降的学习的先驱，但无需监督。）

门控 DeltaNet 的门控机制与之前讨论的门控注意力机制类似，不同之处在于它使用 SiLU 激活函数代替逻辑 sigmoid 激活函数，如下图所示。（选择 SiLU 激活函数可能比标准 sigmoid 激活函数更能改善梯度流动和稳定性。）

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfBdPukdIyvsGT4vez1j5pjRKHRBC2Gcp4JtweRtRNRMVW1ibSqzlF0WQ/640?wx_fmt=jpeg&from=appmsg)图 8：门控注意力与门控 DeltaNet 的比较。

  

然而，如上图所示，除了输出门之外，“门控 DeltaNet”中的“门控”还指代几个额外的门：

*   α（衰减门）控制着记忆随时间衰减或重置的速度。
    
*   β（更新门）控制新输入对状态的修改强度。
    
      
    

在代码中，上面所示的门控 DeltaNet 的简化版本（不包含卷积混合）可以按如下方式实现（该代码的灵感来自Qwen3 团队的官方实现）：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPf9LKKYwo72iaGpTw7haIAjk5zmTU7OnVkvjeF2jpajcJGrqaLic4Zk0QQ/640?wx_fmt=png&from=appmsg)

（为了简化代码，我省略了 Qwen3-Next 和 Kimi Linear 中使用的卷积混合部分，以使代码更易读，并专注于循环部分。）

所以，正如我们上面看到的，它与标准（或门控）注意力有很多不同之处。

在门控注意力机制中，模型首先计算所有词元之间的正常注意力（每个词元都会关注或查看其他所有词元）。然后，在获得注意力输出后，一个门（通常是 sigmoid 函数）决定保留多少输出。关键在于，它仍然是常规的缩放点积注意力机制，其复杂度随上下文长度呈二次方增长。

作为回顾，缩放点积注意力计算为softmax(QKᵀ)V，其中Q和K是_n_ × _d_矩阵，_n_是输入词元数，_d_是嵌入维度。因此，QKᵀ产生一个_n_ × _n的注意力矩阵，该_矩阵乘以一个_n_ × _d_维的值矩阵_V。_

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfy6Uno843iaYdQr0NUC0ibS2ExTJEkhuEfaP21MlCzZd8BuWvULRr6Bhw/640?wx_fmt=jpeg&from=appmsg)图 9：传统的注意力机制（再次），其规模随标记数_n的增加而扩大_。

  

在门控 DeltaNet 中，没有_n_ × _n 的注意力矩阵。相反，模型逐个处理 token。它维护一个运行内存（状态），并随着每个新 token 的到来而更新。其实现方式如下：其中 S 是每个时间步__t_都会循环更新的状态。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPftWO4hkyYXBjq1iceRDibeVjkQgWqcspZ3Oc6dmF3noobWBAUbv2tu7yw/640?wx_fmt=jpeg&from=appmsg)

  

而这些闸门控制着记忆如何变化：

*   α（α）调节有多少旧记忆会被遗忘（衰退）。
    
*   _β（beta）调节当前标记在时间步t_更新内存的程度。
    
      
    

（最后一个输出门，上面代码片段中未显示，类似于门控注意力；它控制着保留多少输出。）

因此，从某种意义上说，门控DeltaNet中的这种状态更新方式类似于循环神经网络（RNN）的工作方式。其优势在于，它通过for循环实现线性扩展，而不是像RNN那样随上下文长度呈二次方扩展。

这种循环状态更新的缺点是，与常规（或门控）注意力相比，它牺牲了完全成对注意力所带来的全局上下文建模能力。

门控 DeltaNet 在一定程度上仍然可以捕获上下文信息，但它必须克服内存（_S_ ）瓶颈。该内存大小固定，因此效率更高，但它会将过去的上下文信息压缩到一个类似于 RNN 的单个隐藏状态中。

这就是为什么 Qwen3-Next 和 Kimi Linear 架构没有用 DeltaNet 层替换所有注意力层，而是使用了前面提到的 3:1 比例。

**2.7 DeltaNet 内存节省**
---------------------

在上一节中，我们讨论了 DeltaNet 相对于完全注意力机制的优势，即相对于上下文长度而言，其计算复杂度是线性的而不是二次的。

除了线性计算复杂度之外，DeltaNet 的另一个巨大优势在于内存节省，因为 DeltaNet 模块不会扩展键值缓存。（有关键值缓存的更多信息，请参阅我的文章《从零开始理解和编写 LLM 中的键值缓存》）。相反，如前所述，它们维护一个固定大小的循环状态，因此内存占用不会随上下文长度而变化。

对于常规的多头注意力（MHA）层，我们可以按如下方式计算KV缓存大小：

    KV_cache_MHA ≈ batch_size × n_tokens × n_heads × d_head × 2 × bytes

（之所以有 2 这个乘数，是因为我们在缓存中同时存储了键和值。）

对于上面实现的简化版 DeltaNet，我们有：

    KV_cache_DeltaNet = batch_size × n_heads × d_head × d_head × bytes

请注意，`KV_cache_DeltaNet`内存大小与上下文长度无关`n_tokens`。此外，我们只存储内存状态 S，而不是单独的键和值，因此内存大小`2 × bytes`仅为字节。但是，请注意，`d_head × d_head`这里现在有一个二次函数。这是由状态引起的：

    S = x.new_zeros(b, self.num_heads, self.head_dim, self.head_dim)

但这通常无需担心，因为头部尺寸通常比较小。例如，Qwen3-Next 的头部尺寸为 128。

包含卷积混合的完整版本稍微复杂一些，包括内核大小等等，但上面的公式应该能说明 Gated DeltaNet 背后的主要趋势和动机。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfj3VibojF51IDiaJDyWVdVibCT7jkM7luzTFYefjk9haqln1EUqxAibAIfw/640?wx_fmt=jpeg&from=appmsg)图 10：KV 缓存大小增长的比较。3:1 的比例指的是门控 DeltaNet 与完整注意力层的比例。计算假设 emb\_dim=2048，n\_heads=16，n\_layers=48，bf16。您可以在这里找到重现此问题的代码：https://github.com/rasbt/LLMs-from-scratch/tree/main/ch04/08\_deltanet。

  

**2.8 Kimi Linear 对比 Qwen3-Next**
---------------------------------

Kimi Linear 与 Qwen3-Next 在结构上有几个相似之处。这两个模型都采用了混合注意力策略。具体来说，它们将轻量级的线性注意力层与更复杂的全注意力层相结合。更准确地说，两者都采用了 3:1 的比例，这意味着每三个使用线性 Gated DeltaNet 变体的 Transformer 模块中，就有一个模块使用全注意力层，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfRwibyIS08xqG3j4a4nXwjpbmUERRlJkmXBGPtyHl1BCnEOKAicFwBwaA/640?wx_fmt=png&from=appmsg)图 11：Qwen3-Next 和 Kimi Linear 并排显示。

  

Gated DeltaNet 是一种线性注意力机制的变体，其灵感来源于循环神经网络，并引入了来自论文《Gated Delta Networks: Improving Mamba2 with Delta Rule》（arxiv.org/abs/2412.06464）的门控机制。从某种意义上说，Gated DeltaNet 是具有 Mamba 式门控的 DeltaNet，而 DeltaNet 本身是一种线性注意力机制（下一节将详细介绍）。

如图 11 右上角方框所示，Kimi Linear 中的 MLA 没有使用 sigmoid 门。这种省略是故意的，以便作者能够更直接地将该架构与标准 MLA 进行比较，但他们表示计划将来添加 sigmoid 门。

另请注意，上图中 Kimi Linear 部分省略 RoPE 框也是有意为之。Kimi 在多头潜在注意力 (MLA) 层（全局注意力）中应用了 NoPE（无位置嵌入）。正如作者所述，这使得 MLA 在推理阶段可以作为纯粹的多查询注意力运行，并避免了在长上下文缩放时进行 RoPE 重新调整（位置偏差据称由 Kimi Delta 注意力模块处理）。有关 MLA 和多查询注意力（它是分组查询注意力的一种特殊情况）的更多信息，请参阅我的文章《大型 LLM 架构比较》 。

**2.9 Kimi Delta 注意力**
----------------------

Kimi Linear 通过 Kimi Delta Attention (KDA) 机制改进了 Qwen3-Next 的线性注意力机制，而 KDA 本质上是 Gated DeltaNet 的改进版。Qwen3  
\-Next 使用标量门（每个注意力头一个值）来控制记忆衰减率，而 Kimi Linear 则用针对每个特征维度的通道级门控来替代它。作者认为，这可以更好地控制记忆，从而提高长上下文推理能力。

此外，对于完整的注意力层，Kimi Linear 将 Qwen3-Next 的门控注意力层（本质上是带有输出门控的标准多头注意力层）替换为多头潜在注意力（MLA）。这与 DeepSeek V3/R1 使用的 MLA 机制相同（我在《大型 LLM 架构比较》一文中讨论过），但增加了一个额外的门控。（简而言之，MLA 压缩键值空间以减小 KV 缓存的大小。）

虽然无法与 Qwen3-Next 直接比较，但与 Gated DeltaNet 论文中的 Gated DeltaNet-H1 模型（本质上是带有滑动窗口注意力的 Gated DeltaNet）相比，Kimi Linear 在保持相同标记生成速度的同时，实现了更高的建模精度。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPflKrsX0BWMOuR9p5iboeCMIewZDnjsjzicFAiaBSnVgO90ibbhQuzbwAxqQ/640?wx_fmt=jpeg&from=appmsg)图 12：来自 Kimi Linear 论文 (arxiv.org/abs/2510.26692) 的带注释的图，显示 Kimi Linear 与 GatedDeltaNet 一样快，并且比具有多头潜在注意力的架构（如 DeepSeek V3/R1）快得多，同时具有更高的基准性能。

  

此外，根据DeepSeek-V2 论文（arxiv.org/abs/2405.04434）中的消融研究，当超参数经过仔细选择时，MLA 与常规的全注意力机制相当。

Kimi Linear 在长上下文和推理基准测试中表现优于 MLA，这一事实再次表明，线性注意力机制的变体有望应用于更大规模的先进模型。尽管如此，Kimi Linear 的参数量高达 480 亿，但其规模仅为 Kimi K2 的 1/20。Kimi 团队是否会在即将推出的 K3 模型中采用这种方法，值得我们关注。

**2.10 注意力混合体的未来**
------------------

线性注意力机制并非新概念，但混合方法的近期复兴表明，研究人员再次认真寻求提高Transformer模型效率的实用方法。例如，与常规的完全注意力机制相比，Kimi Linear的键值缓存减少了75%，解码吞吐量提高了6倍。

新一代线性注意力机制与早期尝试的不同之处在于，它们现在是与标准注意力机制一起使用，而不是完全取代标准注意力机制。

展望未来，我预计下一波注意力混合算法将专注于进一步提高长上下文稳定性和推理准确性，以便更接近完全注意力算法的先进水平。

3\. 文本扩散模型
==========

与标准自回归 LLM 架构相比，文本扩散模型系列具有更彻底的突破性意义。

您可能熟悉扩散模型，它基于2020 年发表的《去噪扩散概率模型》论文，用于生成图像（作为生成对抗网络的后继者），后来由 Stable Diffusion 等人实现、扩展和推广。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPftXrdX77sMTM2frwZ917JU35PwIvlrDobjwB47oJ6VQEhZOQqXaCFnQ/640?wx_fmt=jpeg&from=appmsg)图 13：这是我在 2022 年发表的第一篇 Substack 文章中的图像扩散过程示意图。在这里，高斯噪声从左到右添加，模型的任务是学习如何去除噪声（从右到左）。

  

**3.1 为什么要研究文本传播？**
-------------------

随着2022年Diffusion-LM Improves Controllable Text Generation论文（arxiv.org/abs/2006.11239）的发表，我们开始看到一种趋势的萌芽，即研究人员开始采用扩散模型来生成文本。2025年，我看到了大量关于文本扩散的论文。我刚刚查看了我的论文收藏列表，上面竟然有39个文本扩散模型！鉴于这些模型的日益普及，我认为现在是时候好好谈谈它们了。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPf1zt4dnLFC6gffWialp6KwqBolJQSW1cr4z7krV957kLfJn90GvE12LQ/640?wx_fmt=jpeg&from=appmsg)图 14：本节介绍文本扩散模型。

  

那么，扩散模型的优势是什么？为什么研究人员正在研究它，将其作为传统自回归线性线性模型的替代方案？

传统的基于Transformer的（自回归）LLM每次只能生成一个词元。为简洁起见，我们将其简称为_自回归LLM 。而__基于文本扩散的LLM （我们称之为“扩散LLM”）_的主要优势在于，它们可以并行生成多个词元，而不是顺序生成。

需要注意的是，扩散型LLM仍然需要多个去噪步骤。然而，即使扩散模型需要例如64个去噪步骤才能在每个步骤中并行生成所有标记，这仍然比执行2000个顺序生成步骤来生成2000个标记的响应在计算上更高效。

**3.2 去噪过程**
------------

扩散型 LLM 中的去噪过程与常规图像扩散模型中的去噪过程类似，如下图 GIF 所示。（主要区别在于，文本扩散不是向像素添加高斯噪声，而是通过概率性地掩蔽标记来破坏序列。）

在这个实验中，我运行了今年早些时候发表的《大型语言扩散模型(LLaDA)》论文（arxiv.org/abs/2502.09992）中的 8B 指令模型。

  

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhIUh507BdBQSz19ciawe3TPf5Rugqn5pguibMExya0r5poicRXzsr31wly9jmAxbNTS5O4ic5jVLwYaLw/640?wx_fmt=gif&from=appmsg)图 15：使用 8B LLaDA 模型的去噪过程示意图。

  

如上图动画所示，文本扩散过程会依次将 \[MASK\] 标记替换为文本标记，从而生成答案。如果您熟悉BERT（arxiv.org/abs/1810.04805）和掩码语言模型，可以将此扩散过程视为 BERT 前向传播的迭代应用（其中 BERT 使用不同的掩码率）。

从架构上看，扩散型LLM通常是解码器式Transformer，但没有因果注意力掩码。例如，前面提到的LLaDA模型使用了Llama 3架构。我们将这些没有因果掩码的架构称为“双向”架构，因为它们可以同时访问所有序列元素。（请注意，这与BERT架构类似，BERT架构由于历史原因被称为“编码器式”。）

因此，自回归LLM和扩散LLM的主要区别（除了移除因果掩码之外）在于训练目标。像LLaDA这样的扩散LLM使用生成式扩散目标，而不是下一个词元预测目标。

在图像模型中，生成扩散目标很容易理解，因为我们拥有连续的像素空间。例如，添加高斯噪声和学习去噪都是数学上很自然的操作。然而，文本由离散的标记组成，因此我们无法以同样连续的方式直接添加或去除“噪声”。

因此，这些扩散型LLM并非扰动像素强度，而是通过逐步随机掩蔽文本标记来破坏文本，其中每个标记都以指定的概率被一个特殊的掩蔽标记替换。然后，模型学习一个逆向过程，预测每一步中缺失的标记，从而有效地将序列“去噪”（或“去掩蔽”）回原始文本，如前面图15的动画所示。

解释其背后的数学原理更适合单独开设一个教程，但粗略地说，我们可以将其视为 BERT 扩展到概率最大似然框架中。

**3.3 自回归线性模型与扩散线性模型**
----------------------

我之前说过，扩散型LLM的吸引力在于，它并行生成（或去噪）词元，而不是像传统的自回归LLM那样顺序生成。这使得扩散型模型比自回归LLM更高效。

尽管如此，传统LLM的自回归特性也是其关键优势之一。而纯粹并行解码的问题可以通过最近发表的论文《ParallelBench：理解扩散LLM中并行解码的权衡》（arxiv.org/abs/2510.04767）中的一个绝佳例子来说明。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfvNUpGXRNBpkpa1hHDzylhf9M2ibMw49TtgIgcH0tBJ0f7vHX1FyMDEQ/640?wx_fmt=jpeg&from=appmsg)图 16：来自 ParallelBench：理解扩散 LLM 中并行解码的权衡论文（arxiv.org/abs/2510.04767）的带注释的图，显示了并行解码的问题。

  

例如，考虑以下提示：

“随机选择一个城市旅行：纽约、新奥尔良、墨西哥城或巴拿马

\> 城市？”

假设我们要求 LLM 生成一个包含两个标记的答案。它可能首先根据条件概率 p(y t \= ”New” | X 对标记“New”进行采样。

在下一次迭代中，它将根据先前生成的标记进行条件判断，并可能选择“约克”或“奥尔良”，因为这两个条件概率都较高。

p(y t+1 \= ”York” | X, y t \= ”New”) 和 p(y t+1 \= ”Orleans” | X, y t \= ”New”)

相对较高（因为“New”在训练集中经常与这些延续词同时出现）。但如果两个词元并行采样，模型可能会独立地

选择概率最高的两个标记 p(y t \= “New” | X) 和 p(y {t+1} \= “City” | X)，导致输出结果像“New City”这样奇怪。（这是因为该模型缺乏自回归条件，无法捕捉标记之间的依赖关系。）

总之，以上描述过于简化，让人误以为扩散层级模型（Diffuse LLM）中完全不存在条件依赖关系。事实并非如此。如前所述，扩散层级模型并行预测所有词元，但这些预测结果在迭代细化（去噪）步骤中是相互依赖的。

在这里，每个扩散步骤都基于当前整个噪声文本。并且，在每个步骤中，标记之间通过交叉注意力和自注意力相互影响。因此，即使所有位置同时更新，这些更新也会通过共享注意力层相互影响。

然而，如前所述，理论上，在生成 2000 个标记的答案时，自回归 LLM 中的 2000 个推理步骤可能比 2000 个扩散步骤更便宜。

**3.4 今日文本传播**
--------------

视觉模型采用 LLM 的组件（如注意力机制和 Transformer 架构本身）是一个有趣的趋势，而基于文本的 LLM 则受到纯视觉模型的启发，实现了文本扩散。

就我个人而言，除了尝试过一些演示模型之外，我还没有真正使用过很多扩散模型，但我认为这是一种权衡。如果我们使用较少的扩散步骤，虽然可以更快地生成答案，但答案质量可能会下降。如果我们增加扩散步骤以生成更好的答案，最终得到的模型成本可能与自回归模型相差无几。

引用ParallelBench: Understanding the Trade-offs in Diffusion LLMs论文（arxiv.org/abs/2510.04767）的作者的话：

> \[...\] 我们系统地分析了\[扩散LLM\]和自回归LLM，结果表明：（i）在并行解码下，\[扩散LLM\]在实际场景中可能会遭受严重的质量下降，（ii）当前的并行解码策略难以根据任务难度调整其并行度，因此无法在不牺牲质量的情况下实现有意义的加速。

此外，我看到的另一个缺点是，扩散型LLM无法在其链中使用工具，因为根本没有链。或许可以在扩散步骤之间穿插使用工具，但我认为这并非易事。（如果我说错了，请指正。）

简而言之，扩散型LLM似乎是一个值得探索的方向，但就目前而言，它们可能无法取代自回归LLM。然而，我认为它们可以作为规模更小的设备端LLM的有趣替代方案，或者取代规模更小的精简版自回归LLM。

例如，谷歌宣布正在开发一种用于文本的Gemini 扩散模型，他们表示：

> 快速响应：内容生成速度比我们目前最快的型号还要快得多。

虽然速度更快，但基准测试结果似乎与他们速度很快的 Gemini 2.0 Flash-Lite 型号基本持平。这款产品正式发布后，用户在不同任务和领域进行测试，其市场接受度和反馈如何，值得我们拭目以待。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfP2kbP3xr8icZyyxAhgvunTg3Hia8RFwPJvCmdz3ic0wY8wxtAtl7RFnlw/640?wx_fmt=png&from=appmsg)图 17：（更快的）扩散 LLM（Gemini Diffusion）与快速自回归 LLM（Gemini 2.0 Flash-Lite）的基准性能比较。数据来自 https://deepmind.google/models/gemini-diffusion/#capabilities。

  

4\. 世界模型
========

到目前为止，我们讨论的方法主要集中在提高效率、加快模型运行速度或增强模型可扩展性上。而这些方法通常会略微降低建模性能。

本节将换个角度，着重探讨如何提升模型的性能（而非效率）。这种性能的提升是通过教会模型“理解世界”来实现的。

世界模型传统上是独立于语言建模而开发的，但 2025 年 9 月发表的《代码世界模型》论文（arxiv.org/abs/2510.02387）首次使它们与此背景直接相关。

理想情况下，就像本文的其他主题一样，世界模型本身就足以写成一篇完整的文章（或一本书）。不过，在深入探讨代码世界模型（CWM）论文之前，让我先简要介绍一下世界模型。

**4.1 世界模型背后的主要思想**
-------------------

世界模型的最初理念是隐式地模拟结果，即预测接下来可能发生的事情，而无需这些结果实际发生（如下图所示）。这类似于人脑如何根据过往经验不断预测即将发生的事件。例如，当我们伸手去拿一杯咖啡或茶时，我们的大脑已经预测了它的重量，因此在接触或拿起杯子之前，我们就已经调整了握法。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfb6vSJ3wGzTicmNJGeEXozxQ1MeP5sPuYYHec1GfeoEkepl6iahhvy7Og/640?wx_fmt=jpeg&from=appmsg)图 18：世界模型系统的概念概述。智能体通过观察其当前状态 (t) 并采取行动 (t) 来实现既定目标，从而与环境进行交互。同时，智能体学习一个内部世界模型**l** ，该模型作为环境的心理模拟，使其能够预测结果并在现实世界中执行行动之前进行规划。

  

据我所知，“世界模型”这个术语是由Ha和Schmidhuber在2018年发表的同名论文《世界模型》（World Models， arxiv.org/abs/1803.10122）中推广开来的。该论文使用VAE加RNN架构来学习强化学习智能体的内部环境模拟器。（但这个术语或概念本身本质上是指对世界或环境的概念进行建模，因此它可以追溯到20世纪80年代的强化学习和机器人研究。）

说实话，直到 Yann LeCun 2022 年发表文章《迈向自主机器智能之路》之前，我都没注意到世界模型的新解读。这篇文章主要探讨的是，除了逻辑逻辑模型之外，通往人工智能的另一种路径。

**4.2 从愿景到代码**
--------------

也就是说，世界模型论文都集中在视觉领域，涵盖了广泛的架构：从早期的基于 VAE 和 RNN 的模型到 Transformer、扩散模型，甚至是 Mamba 层混合模型。

作为一名目前更专注于大语言模型（LLM）的研究者，《代码世界模型》论文（2025年9月30日， arxiv.org/abs/2510.02387）是第一篇真正吸引我全部注意力的论文（绝非双关）。据我所知，这是第一个能够将文本映射到文本（或者更准确地说，是从代码映射到代码）的世界模型。

CWM 是一个拥有 320 亿参数的开放权重模型，其上下文窗口大小为 13.1 万个词元。从架构上看，它仍然是一个仅包含密集解码器的 Transformer 模型，并加入了滑动窗口注意力机制。与其他 LLM 模型类似，CWM 也经历了预训练、中期训练、监督微调 (SFT) 和强化学习阶段，但中期训练阶段引入了世界建模组件。

**4.3 代码世界模型与常规代码学习模型的比较**
--------------------------

那么，这与Qwen3-Coder等常规代码 LLM 有何不同？

像 Qwen3-Coder 这样的常规模型完全通过下一个词元预测进行训练。它们学习语法和逻辑模式来生成合理的代码补全，这使得它们对编程的理解仅限于静态的文本层面。

相比之下，CWM 学习模拟代码运行时发生的情况。它经过训练，可以预测执行诸如修改一行代码之类的操作后程序的最终状态，例如变量的值，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfHzt7lygNC5s4cfjLHqKzfogkCjlA7kz3KLKvXicoyDdL4e0W5xXUtzg/640?wx_fmt=png&from=appmsg)图 19：代码世界模型 (CWM) 中的代码执行跟踪示例。该模型预测变量状态如何随着每行代码的执行而逐步演变。在此，该模型有效地模拟了代码的行为。_注释图来自 arxiv.org/abs/2510.02387。_

  

在推理阶段，CWM 仍然是一个自回归 Transformer 模型，每次生成一个 token，就像 GPT 类型的模型一样。关键区别在于，这些 token 可以编码结构化的执行轨迹，而不是纯文本。

所以，我可能不会称它为世界模型，而是称其为世界模型增强的LLM。

作为第一次尝试，它的表现出乎意料地好，在大小大致相同的情况下，其性能与 gpt-oss-20b（中等推理难度）相当。

如果采用测试时缩放，它的性能甚至比 gpt-oss-120b（推理工作量高）还要略好一些，而体积却小 4 倍。

需要注意的是，他们的测试时扩展采用了 best@k 算法，并生成了单元测试（可以理解为一种高级的多数投票机制）。如果能看到 CWM 和 gpt-oss 的每秒令牌数或求解时间对比，那就很有意思了，因为它们使用了不同的测试时扩展策略（best@k 与每次推理产生更多令牌）。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfZezkh3XibvHp2U7qaYQ2B3oc5icQcR8HYYz1Oiag8I6mCw8AL332dtibJw/640?wx_fmt=jpeg&from=appmsg)图 20：代码世界模型 (CWM) 与其他流行的 LLM 在编码基准测试 (SWE-bench) 上的性能比较。注释图来自 arxiv.org/abs/2510.02387。

  

5\. 小型递归转换器
===========

您可能已经注意到，之前所有的方法仍然基于Transformer架构。最后一节的主题也不例外，但与我们之前讨论的模型不同，这些是专为推理而设计的小型专用Transformer模型。

是的，以推理为中心的架构并非总是需要很大。事实上，层级推理模型（HRM，arxiv.org/abs/2506.21734）作为一种新的小型递归Transformer架构，最近在研究界引起了广泛关注。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfyr539zC9QI0rUP5OQjNQLRPj79wpBsEibHMbHCOMuLWJOibtVf9Nia8aQ/640?wx_fmt=jpeg&from=appmsg)图 21：LLM 概览；本节为小型递归转换器。

  

更具体地说，HRM 开发人员证明，即使是规模很小的 Transformer 模型（只有 4 个模块），经过逐步训练以完善答案后，也能在特定问题上展现出令人印象深刻的推理能力。这使得他们在 ARC 挑战赛中名列前茅。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfnpxhtwtl8KwlcUibXhOLtUCMuDibzDsmmotoC1EIiacnJEMGUAg61QHNA/640?wx_fmt=jpeg&from=appmsg)图 22：来自 arcprize.org/arc-agi/1 的示例 ARC-AGI 1 任务（上）和来自 arcprize.org/blog/hrm-analysis 的排行榜上的层次推理模型 (HRM)（下）。

  

像HRM这样的递归模型背后的理念是，它不是通过一次前向传播就得出答案，而是以递归的方式反复改进自身的输出。（在这个过程中，每次迭代都会改进一个潜在表征，作者将其视为模型的“思考”或“推理”过程。）

第一个主要例子是今年夏天早些时候的 HRM，随后是Mixture-of-Recursions (MoR) 论文（arxiv.org/abs/2507.10524）。

最近，《少即是多：使用微型网络进行递归推理》（2025 年 10 月， arxiv.org/abs/2510.04871）提出了微型递归模型（TRM，如下图所示），这是一个更简单、更小的模型（700 万个参数，比 HRM 小约 4 倍），在 ARC 基准测试中表现得更好。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIUh507BdBQSz19ciawe3TPfeh55L4BvIPtEDWVLZPcxLPWIX5bdRNHnZWuBr3icQlWsKnibiaA2D3r7A/640?wx_fmt=png&from=appmsg)图 23：微型递归模型 (TRM)。注释图来自 arxiv.org/abs/2510.04871。

  

在本节的剩余部分，让我们更详细地了解一下TRM。

**5.1 这里的递归是什么意思？**
-------------------

TRM 通过两次交替更新来完善其答案：

1.  它根据当前的问题和答案计算出一个潜在的推理状态。
    
2.  然后，它会根据该潜在状态更新答案。
    
      
    

每个批次的训练最多进行 16 个迭代步骤。每个步骤执行若干次无梯度循环，以迭代地优化答案。之后，进行梯度循环，反向传播整个推理序列以更新模型权重。

需要注意的是，TRM 并非一种处理文本的语言模型。然而，由于 (a) 它基于 Transformer 架构，(b) 推理目前是语言模型研究的核心，而该模型代表了一种截然不同的推理方式，(c) 许多读者要求我介绍 HRM（TRM 是其更先进的后续模型），因此我决定在此将其纳入讨论范围。

虽然TRM未来可以扩展到文本问答任务，但目前TRM处理的是基于网格的输入和输出。换句话说，“问题”和“答案”都是离散标记的网格（例如，9×9数独或30×30 ARC/迷宫谜题），而不是文本序列。

**5.2 TRM 与 HRM 有何不同？**
-----------------------

HRM 由两个小型 Transformer 模块（每个模块 4 个块）组成，它们在递归层级之间进行通信。TRM 仅使用一个两层 Transformer。（请注意，前面的 TRM 图在 Transformer 块旁边显示了一个 4×，但这可能是为了便于与 HRM 进行比较。）

TRM 会反向传播所有递归步骤，而 HRM 只会反向传播最后几个步骤。

HRM 包含一个显式的停止机制来确定何时停止迭代。TRM 则用一个简单的二元交叉熵损失函数取代了该机制，该函数能够学习何时停止迭代。

从性能上看，TRM 与 HRM 相比表现非常出色，如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIUh507BdBQSz19ciawe3TPfO8bzSHpBXjiaLQOprXiauHxDxH7A45Sib6aB6UZj3c9trzuZ2JF5wXlTw/640?wx_fmt=jpeg&from=appmsg)

_图 24：层次推理模型 (HRM) 和微型递归模型 (TRM) 的性能比较。_

这篇论文收录了数量惊人的消融研究，从中得出了一些有趣的额外见解。以下两点尤其令我印象深刻：

1.  减少层数可以提高泛化能力。将层数从 4 层减少到 2 层，数独准确率从 79.5% 提高到 87.4%。
    
2.  无需注意力机制**。**用纯多层感知器（MLP）层替换自注意力机制也能提高准确率（从 74.7% 提高到 87.4%）。但这仅适用于上下文较小且长度固定的情况。
    

**5.3 大局观**
-----------

虽然HRM和TRM在这些基准测试中取得了非常出色的推理性能，但将它们与大型LLM模型进行比较并不完全公平。HRM和TRM是专门针对ARC、数独和迷宫寻路等任务的模型，而LLM模型则是通用型模型。当然，HRM和TRM也可以用于其他任务，但它们必须针对每个任务进行专门训练。因此，从这个意义上讲，我们可以将HRM和TRM视为高效的袖珍计算器，而LLM则更像是计算机，可以执行许多其他任务。

尽管如此，这些递归架构仍然是令人兴奋的概念验证，它们突显了小型高效模型如何通过迭代自我改进进行“推理”。或许在未来，这类模型可以作为推理或规划模块嵌入到更大型的工具型生命周期管理（LLM）系统中。

目前，LLM 仍然是处理通用任务的理想选择，但一旦对目标领域有了充分的了解，就可以开发出像 TRM 这样的领域特定递归模型，以更高效地解决某些问题。除了数独、迷宫寻找和 ARC 概念验证基准测试之外，物理和生物学领域可能还有许多此类模型的应用场景。

值得一提的是，作者透露，训练这个模型只花费了不到 500 美元，用了 4 台 H100 服务器，耗时约两天。我很高兴看到，即使没有数据中心，也能做出有趣的成果。

  

6\. 结论
======

我原本计划在概览图中涵盖所有模型类别，但由于文章最终比我预期的要长，我不得不将 xLSTM、Liquid Foundation 模型、Transformer-RNN 混合模型和状态空间模型留到以后再讲（尽管 Gated DeltaNet 已经让大家初步了解了状态空间模型和循环设计）。

作为本文的结论，我想重申前面的观点，即标准的自回归Transformer线性模型（LART-LLM）已被证明是有效的，并且经受住了时间的考验。此外，如果效率不是主要考虑因素，它们也是目前我们所拥有的最佳选择。

**传统解码器式自回归变压器**

\+ 成熟可靠的工具  
\+ “易于理解”  
\+ 可扩展性规律+ 最先进技术\- 昂贵的训练  
成本\- 昂贵的推理成本（上述技巧除外）  
  

如果我今天要启动一个基于 LLM 的新项目，那么基于自回归 Transformer 的 LLM 将是我的首选。

我个人认为即将推出的注意力混合技术非常有前景，尤其是在处理较长的上下文时，效率是主要考虑因素，这些技术就显得尤为有趣。

**线性注意力混合**

\+ 与解码器式转换器相同  
\+ 降低长上下文任务的浮点运算/KV内存消耗  
\- 增加了复杂性  
\- 以牺牲部分精度为代价来提高效率

从更极端的角度来看，文本扩散模型是一个有趣的发展方向。我仍然对它们在日常使用中的表现持怀疑态度，因为我只尝试过一些简单的演示。希望我们很快就能看到谷歌的 Gemini Diffusion 进行大规模生产部署，以便我们可以在日常任务和编码任务中进行测试，然后了解人们的真实感受。

**文本扩散模型**

\+ 迭代去噪是文本处理领域的新思路  
\+ 更好的并行性（不依赖下一个标记）  
\- 无法流式处理结果  
\- 无法从CoT中受益？  
\- 工具调用复杂？  
\- 模型可靠，但并非SOTA（最先进技术）

文本扩散模型的主要卖点在于提高效率，而代码世界模型则恰恰相反，它们旨在提升建模性能。截至目前，基于标准逻辑层级模型（LLM）的代码模型主要通过推理技术进行改进，但如果您在更复杂的挑战中尝试过，您可能会注意到它们（或多或少）仍然存在不足，无法很好地解决许多棘手的编码问题。

我发现代码世界模型特别有趣，并且相信它们可能是开发更强大的编码系统的重要一步。

**代码世界模型**

\+ 提高代码理解能力的有效方法  
\+ 可验证的中间状态  
\- 包含可执行代码跟踪会使训练复杂化  
\- 代码运行会增加延迟

最后，我们介绍了一些小型递归Transformer模型，例如层级模型和微型推理模型。这些都是非常有趣的验证概念模型。然而，就目前而言，它们主要用于解谜，而非通用的文本或编码模型。因此，它们与本文中介绍的其他非标准LLM替代方案并不属于同一类别。尽管如此，它们仍然是非常有趣的验证概念模型，我很高兴看到研究人员正在致力于此。

目前，像 GPT-5、DeepSeek R1、Kimi K2 等大语言模型（LLM）都是作为专门的模型开发的，用于处理自由文本、代码、数学问题等等。它们给人的感觉就像是一种蛮力型的万能模型，我们用它们来处理各种各样的任务，从常识问题到数学和代码问题。

然而，当我们重复执行同一任务时，这种蛮力方法效率低下，甚至在专业化方面可能并不理想。这时，小型递归Transformer模型就显得很有意思了：它们可以作为轻量级的、特定任务的模型，既高效又专为重复性或结构化推理任务而设计。

此外，我认为它们可以作为其他调用工具的 LLM 的潜在“工具”；例如，当 LLM 使用 Python 或计算器 API 来解决数学问题时，特殊的微型推理模型可以填补这一空白，解决其他类型的谜题或类似推理的问题。

**小型递归转换器**

\+ 架构非常小巧  
\+ 对谜题具有良好的泛化能力  
\- 特殊用途模型  
\- 目前仅限于谜题

这篇文章很长，但我希望您能从中发现一些引人入胜的方法，这些方法往往不在主流大语言模型的关注范围内。

如果你对比较传统的LLM发布感到有些厌倦，我希望这篇文章能重新燃起你对人工智能的热情，因为现在有很多有趣的研究正在进行！