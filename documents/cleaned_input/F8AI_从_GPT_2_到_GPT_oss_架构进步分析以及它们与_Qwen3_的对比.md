---
eid: 0a50dc413043
is_stale: false
matched_chains:
- alibaba
- breakthrough:architecture:DeepSeek.?V3
- breakthrough:architecture:新架构
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNB6HhGjriaElVVjTlh1G3nmov9TLibScwonqlQtwLiaQms0icg3hmdq05Ww/0?wx_fmt=jpeg)

从 GPT-2 到 GPT-oss：架构进步分析以及它们与 Qwen3 的对比
=======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

OpenAI 本周刚刚发布了他们的新开放权重 LLM：gpt-oss-120b 和 gpt-oss-20b，这是自 2019 年 GPT-2 以来的首批开放权重模型。是的，由于一些巧妙的优化，它们可以在本地运行（稍后会详细介绍）。

这是自 GPT-2 以来，OpenAI 首次分享大型、完全开放权重的模型。早期的 GPT 模型展示了 Transformer 架构的可扩展性。2022 年发布的 ChatGPT 版本通过展示其在写作和知识（以及之后的编码）任务中的具体实用性，使这些模型成为主流。现在，他们分享了一些期待已久的权重模型，该架构包含一些有趣的细节。

过去几天，我仔细阅读了代码和技术报告，总结出其中最有趣的细节。（几天后，OpenAI 也发布了 GPT-5，我将在本文末尾结合 gpt-oss 模型进行简要讨论。）

以下是本文内容的简要预览。为了方便浏览，我建议使用文章页面左侧的目录。

*   与 GPT-2 的模型架构比较
    
*   MXFP4 优化，使 gpt-oss 模型适合单个 GPU
    
*   宽度与深度的权衡（gpt-oss vs Qwen3）
    
*   注意力偏差和注意力下降
    
*   基准测试以及与 GPT-5 的比较
    

我希望您觉得它有用！

**1\. 模型架构概述**


------------------

在我们更详细地讨论架构之前，让我们先概述一下 gpt-oss-20b 和 gpt-oss-120b 这两个模型，如下图 1 所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNEvE3kmxwTrZanU7krl4cVR8icfFRXTEzic46Bq7HFCufSzg2wu2wsuCg/640?wx_fmt=jpeg&from=appmsg)图 1：两个 gpt-oss 模型并排放置。

  

如果您之前看过最近的 LLM 架构图，或者读过我之前的“大架构比较”文章，您可能会注意到乍一看并没有什么新颖或不寻常的东西。

这并不奇怪，因为领先的 LLM 开发人员倾向于使用相同的基础架构，然后进行一些较小的调整。这纯粹是我的猜测，但我认为这是因为

*   这些实验室之间的员工轮换非常频繁。
    
*   我们仍然没有找到比 Transformer 架构更好的模型。尽管存在状态空间模型和文本扩散模型，但据我所知，还没有人证明它们在这种规模下能与 Transformer 表现得一样好。（我发现的大多数比较都只关注基准性能。目前尚不清楚这些模型在处理现实世界中的多轮写作和编码任务时表现如何。在撰写本文时，LM Arena上排名最高的非纯 Transformer 模型是 Jamba，它是一个 Transformer 与状态空间模型的混合模型，排名 96 位。编辑：有人好心指出，还有一个排名更高的混合模型：Hunyuan-TurboS，排名 22 位。）
    
*   大部分收益可能来自数据和算法的调整，而不是重大的架构变化。
    
      
    

话虽如此，它们的设计选择仍然有很多有趣的方面。其中一些在上图中有所体现（而另一些则没有，但我们稍后也会讨论）。在本文的其余部分，我将逐一重点介绍这些特性，并将它们与其他架构进行比较。

我还应该声明，我与 OpenAI 没有任何关联。我的信息来源于审查已发布的模型代码和阅读他们的技术报告。如果您想学习如何在本地使用这些模型，最好的起点是 OpenAI 的官方模型中心页面：

*   https://huggingface.co/openai/gpt-oss-20b
    
*   https://huggingface.co/openai/gpt-oss-120b
    
      
    

20B 型号可在配备高达 16 GB RAM 的消费级 GPU 上运行。120B 型号可在配备 80 GB RAM 或更高配置的单块 H100 上运行。由于有一些重要的注意事项，我稍后会再讨论这一点。

**2\. 来自 GPT-2**


--------------------

在我们将 gpt-oss 与更新的架构进行比较之前，让我们先进入时光机，并排看看 GPT-2（图 2），看看事情已经发展到什么程度。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYN0FcgsvyxxEpwRqKTYbZw5SWBhkHxzzTRoDmA3XBvrZhK8IakCdIerg/640?wx_fmt=jpeg&from=appmsg)图 2：gpt-oss-20b 和 GPT-2 XL 1.5B 的并排比较。

  

GPT-oss 和 GPT-2 都是基于《Attention Is All You Need》（2017 年）论文中提出的 Transformer 架构构建的仅包含解码器的 LLM。多年来，许多细节已得到改进。

然而，这些变化并非 GPT-OSS 独有。正如我们稍后将看到的，它们也出现在许多其他 LLM 中。由于我在上一篇“大型架构比较”文章中讨论过许多此类方面，因此我将尽量使每个小节简短而有重点。

### 

**1.1 移除 Dropout**

Dropout（2012）是一种传统的防止过拟合的技术，通过在训练过程中随机“丢弃”（即将其设置为零）一部分层激活值或注意力分数（图 3）来实现。然而，Dropout 在现代 LLM 中很少使用，GPT-2 之后的大多数模型都已将其丢弃（此处无意双关）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNof9bC23oIiaanwYsoicSBkO9or4LFG1icuaN8ouxTRN9aIjkEqzaBkBsA/640?wx_fmt=png&from=appmsg)图 3：将 Dropout 应用于注意力得分矩阵的示意图。

  

我推测 Dropout 最初在 GPT-2 中使用，是因为它继承自原始的 Transformer 架构。研究人员可能注意到，它并没有真正提升 LLM 的性能（我在小规模的 GPT-2 复制运行中也观察到了同样的情况）。这可能是因为 LLM 通常只在海量数据集上进行单轮训练，这与 Dropout 最初引入时使用的数百轮训练方案形成了鲜明对比。因此，由于 LLM 在训练过程中每个 token 只被识别一次，因此过拟合的风险很小。

有趣的是，虽然 Dropout 在 LLM 架构设计中多年来一直被忽视，但我发现了一篇2025 年的研究论文，其中包含小规模 LLM 实验（Pythia 1.4B），证实了 Dropout 在这些单 epoch 机制中会导致下游性能变差。

### 

**1.2 RoPE 取代绝对位置嵌入**

在基于 Transformer 的 LLM 中，由于注意力机制的存在，位置编码必不可少。默认情况下，注意力机制会将输入 token 视为无序的。在原始 GPT 架构中，绝对位置嵌入通过为序列中的每个位置添加一个学习到的嵌入向量（图 4）来解决这个问题，然后将该向量添加到 token 嵌入中。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNYxcmxHAticQOzg9SriazyErdAkAKflAxkYUNtLibPBx0icPJEgwl2GjibCg/640?wx_fmt=jpeg&from=appmsg)图 4：绝对位置嵌入的说明。

  

RoPE（旋转位置嵌入）引入了一种不同的方法：它不是将位置信息添加为单独的嵌入，而是通过根据每个标记的位置旋转查询和键向量来编码位置。（RoPE 是一个优雅的想法，但解释起来也有点棘手。我计划以后单独更详细地介绍。）

RoPE 于 2021 年首次推出，但随着 2023 年原始 Llama 模型的发布而得到广泛采用，并从此成为现代 LLM 的主要内容。

### 

**1.3 Swish/SwiGLU 取代 GELU**

早期的 GPT 架构使用 GELU。为什么现在使用 Swish 而不是 GELU？我认为 Swish 的计算成本略低，这就是它的全部优势。根据你参考的论文，你会发现其中一种在建模性能方面略胜一筹。在我看来，这些细微的差异可能在标准误差范围内，具体数值会根据超参数敏感度而有所不同。

激活函数曾经是一个热门的争论话题，直到十多年前深度学习社区基本确定了 ReLU 函数。从那时起，研究人员提出并尝试了许多类似 ReLU 且曲线更平滑的变体，其中 GELU 和 Swish（图 5）是其中最受青睐的。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNwGMdvCMGr9oZCF5b5PGpk2sVDD64SHD080hpFOo6F3zB1bbia6ZVuuA/640?wx_fmt=jpeg&from=appmsg)图 5：Swish 和 GELU 激活的比较，它们都是 ReLU 的更平滑版本。

  

早期的 GPT 架构使用 GELU，其定义为`0.5x * [1 + erf(x / sqrt(2))]`。这里，`erf`（误差函数的缩写）是高斯积分，它使用高斯积分的多项式近似来计算，这使得它的计算成本比 Swish 中使用的 S 形函数（其中 Swish 只是 ）更高`x * sigmoid(x)`。

实际上，Swish 的计算成本略低于 GELU，这可能是它在大多数新模型中取代 GELU 的主要原因。根据我们所参考的论文，其中一种算法的建模性能可能会略胜一筹。但我认为这些改进通常在标准误差范围内，最终胜出者将很大程度上取决于超参数的调优。

如今，大多数架构都使用 Swish。然而，GELU 并未被完全遗忘；例如，谷歌的 Gemma 模型仍然使用 GELU。

更值得注意的是，前馈模块（一个小型多层感知器）被门控“GLU”模块取代。GLU 是门控线性单元的缩写，是在2020 年的一篇论文中提出的。具体来说，2 个全连接层被 3 个全连接层取代，如下图 6 所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNcNFZ0sp5XYTBdjbcm9VCicmhc5anydOaiap9C5ZFlYWKffichHUQ19vnQ/640?wx_fmt=jpeg&from=appmsg)图 6：Swish 和 GELU 及其门控对应物 SwiGLU 和 GEGLU 的比较。

  

乍一看，GEGLU/SwiGLU 变体似乎比常规前馈层更好，因为额外的层带来了更多的参数。但这具有欺骗性，因为在实践中，SwiGLU/GEGLU 中的层`W`和权重层通常被选择为传统前馈层中`V`每个层大小的一半。`W_1`

为了更好地说明这一点，请考虑常规和 GLU 变体的具体代码实现：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNn2SSgwcjUwVEwkkUSmbpP8Q2zMHJ7LAfdfvfAq8Op9uKCYjMLZtYgg/640?wx_fmt=jpeg&from=appmsg)图 7：常规前馈模块（顶部）和 SwiGLU 变体（底部）彼此相邻。

  

因此，假设我们的嵌入维度为 1024。在常规前馈情况下，这将是

*   fc1：1024×4096 = 4,194,304
    
*   fc2：1024×4096 = 4,194,304
    
      
    

即 fc1 + fc2 = 8,388,608 个参数。

对于 GLU 变体，我们有

*   fc1：1024×1024=1,048,576
    
*   fc2：1024×1024=1,048,576
    
*   fc3：1024×1024=1,048,576
    
      
    

即 3×1,048,576=3,145,728 个权重参数。

因此，总体而言，使用 GLU 变体可以减少参数，同时性能也更好。性能更佳的原因是这些 GLU 变体提供了额外的乘法交互，从而提高了表达能力（同样的原因，如果训练得当，深层细长神经网络的性能会优于浅层宽广神经网络）。

### 

**1.4 混合专家取代单一前馈模块**

除了将前馈模块升级为 SwiGLU（如上文所述）之外，gpt-oss 还将单个前馈模块替换为多个前馈模块，每个 token 生成步骤仅使用一个子集。这种方法被称为混合专家 (MoE)，如下图 8 所示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYN9UZXeuW9azyXrzmcYaNFeQ9F0crk1QBHG4IOo1R5VrXsx0XpQJRfWg/640?wx_fmt=png&from=appmsg)图 8：前馈模块被混合专家 (MoE) 模块取代。

  

因此，用_多个前馈模块_替换_单个前馈模块_（就像在 MoE 设置中所做的那样）会显著增加模型的总参数数量。然而，关键在于我们不会为每个 token 使用（“激活”）所有专家。相反，路由器只会为每个 token 选择一小部分专家。

由于每次只有少数专家处于活跃状态，因此 MoE 模块通常被称为_稀疏模块，这与始终使用完整参数集的__密集模块_形成对比。然而，通过 MoE 获得的大量参数增加了 LLM 的容量，这意味着它可以在训练期间吸收更多知识。然而，稀疏性保持了推理的高效性，因为我们不会同时使用所有参数。

（有趣的是：在大多数 MoE 模型中，专家权重占模型总参数的 90% 以上。）

### 

**1.5 分组查询注意力机制取代多头注意力机制**

正如我在之前的文章中提到的，分组查询注意力（GQA）近年来已成为多头注意力（MHA）更高效的计算和参数替代方案。

在 MHA 中，每个 head 都有自己的一组键和值。GQA 通过将多个 head 分组以共享相同的键和值投影来减少内存使用量。

例如，如图 9 所示，如果有 2 个键值组和 4 个注意力头，则注意力头 1 和 2 可能共享一组键值对，而注意力头 3 和 4 则共享另一组键值对。这种分组减少了键值对的计算总量，从而降低了内存使用量并提高了效率——根据消融研究，这不会显著影响建模性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYN4mribomXYABWgomgXqOm3J1MfogpJk7cKLd3ThicENM2yDXWaApmMkgQ/640?wx_fmt=png&from=appmsg)图 9：MHA 与 GQA 的比较。此处，组大小为 2，其中两个查询共享一个键值对。

  

因此，GQA 的核心思想是通过在多个查询头之间共享键值头来减少键值头的数量。这 (1) 可以降低模型的参数数量，(2) 还可以减少推理过程中键值张量的内存带宽占用，因为需要存储和从键值缓存中检索的键值更少。

（如果您好奇 GQA 在代码中的样子，请参阅我的GPT-2 到 Llama 3 转换指南，其中有一个没有 KV 缓存的版本，以及我的 KV 缓存变体。）

虽然 GQA 主要是 MHA 的一种计算效率解决方法，但消融研究（例如原始 GQA 论文和Llama 2 论文中的研究）表明，就 LLM 建模性能而言，它的表现与标准 MHA 相当。

### 

**1.6 滑动窗口注意力**

滑动窗口注意力机制（如下图 10 所示）最早在LongFormer 论文（2020 年）中提出，后来由 Mistral 推广。有趣的是，GPT-OSS 每隔一层就应用一次滑动窗口注意力机制。你可以将其视为多头注意力机制（在本例中为分组查询注意力机制 (GQA)）的一种变体，其中注意力上下文被限制在一个较小的窗口中，从而同时降低了内存使用量和计算成本。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNKSzIRbvic6q1pYeDez6erKjtqXFXYrCwa5XAzuAFU7hpFIgiaayUbqVA/640?wx_fmt=jpeg&from=appmsg)图 10：常规注意力（左）和滑动窗口注意力（右）的比较。

  

具体来说，gpt-oss 在关注完整上下文的 GQA 层和滑动窗口限制为 128 个标记的 GQA 层之间交替。

正如我在上一篇文章中所讨论的，Gemma 2 (2024)采用了类似的 1:1 比例。今年早些时候发布的Gemma 3则更进一步，改为 5:1 的比例，这意味着每五个滑动窗口（局部）注意力层对应一个全注意力层。

根据 Gemma 的消融研究，滑动窗口注意力机制对建模性能的影响微乎其微，如下图所示。需要注意的是，Gemma 2 中的窗口大小为 4096 个 token，而 Gemma 3 中将其缩减至 1024 个。在 GPT-OSS 中，窗口大小仅为 128 个 token，非常小。

有趣的是，官方公告文章指出，滑动窗口注意力显然已经在 GPT-3 中使用：

> 该模型使用交替的密集和局部带状稀疏注意力模式，类似于 GPT-3

谁知道呢！我回去看了GPT-3 的原始论文，那里确实提到了这一点：

> 我们使用与 GPT-2 \[ RWC+19 \] 相同的模型和架构，包括其中所述的修改后的初始化、预规范化和可逆标记化，不同之处在于我们在 Transformer 的各个层中使用交替的密集和局部带状稀疏注意模式，类似于稀疏 Transformer \[ CGRS19 \]。

### 

**1.7 RMSNorm取代LayerNorm**

最后，GPT-2 做出的最后一个小调整是用RMSNorm (2019)取代了LayerNorm (2016) ，这是近年来的普遍趋势。

类似于用 Swish 和 SwiGLU 替换 GELU，RMSNorm 是这些较小但有效的效率改进之一。RMSNorm 与 LayerNorm 类似，其目的都是对层激活进行归一化，如下图 11 所示。

你可能还记得，不久前，BatchNorm 还是这项任务的首选。但后来它逐渐失宠，主要是因为它难以有效地并行化（由于均值和方差的批次统计数据），并且在小批量下表现不佳。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNMC7iaDSgokN6ZAjYuGYzfSOWfRVREEPrpB2fJjOXEiaCpqlBAOu2zByQ/640?wx_fmt=jpeg&from=appmsg)图 11：小型线性层的 LayerNorm（左）和 RMSNorm（右）的比较。

  

如上图 11 所示，LayerNorm 和 RMNSNorm 都将层输出缩放到合理范围内。

LayerNorm 减去平均值并除以标准差，使得层输出具有零平均值和单位方差（方差为 1，标准差为 1）。

RMSNorm 将输入除以均方根。这不会强制要求均值为零且方差为单位，但均值和方差应处于合理范围内：均值为 -1 到 1，方差为 0 到 1。在图 11 所示的特定示例中，均值为 0.77，方差为 0.41。

LayerNorm 和 RMSNorm 都能稳定激活尺度并提升优化效果，但 RMSNorm 通常在大规模 LLM 中更受青睐，因为它的计算成本更低。与 LayerNorm 不同，RMSNorm 没有偏差（移位）项，并将昂贵的均值和方差计算简化为单个均方根运算。这将跨特征约简的次数从两次减少到一次，从而降低了 GPU 的通信开销并提高了训练效率。

图 12 显示了其代码：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNibvoFdicGICcclVicOo3FsibsHlJBmJlhZu9RpPowHlTHHqjCCePMLeVLg/640?wx_fmt=jpeg&from=appmsg)图 12：LayerNorm 和 RMNSorm 的代码实现表明 RMNSorm 在计算上更简单。

  

### 

**1.8 GPT-2 的遗产**

我仍然认为，在学习 LLM 时，GPT-2 是一个优秀的入门架构。它足够简单易懂，不会迷失在层层优化技巧中，但又足够复杂，能够让你扎实掌握现代 Transformer 模型的工作原理。

从 GPT-2 开始，您可以专注于基础知识（注意力机制、位置嵌入、规范化和整体训练流程），而不会被新架构中的额外功能和调整所淹没。

事实上，我认为在尝试叠加新的改进之前，先花时间了解甚至实现 GPT-2 是值得的。这样你不仅能更容易理解这些改进，而且可能会更加欣赏它们，因为你将更好地理解它们试图解决的局限性或问题。

例如，从我的 GPT-2 代码开始，我最近从头开始实现了 Qwen3 架构，它与 gpt-oss 非常相似，这将我们带到下一个主题：将 gpt-oss 与更新的架构进行比较。

**3\. 将 gpt-oss 与最近的架构（Qwen3）进行比较**


---------------------------------------

现在我们已经了解了从 GPT-2 到 GPT OSS 的演变过程，我们可以进行下一步，将 GPT OSS 与三个月前（2025 年 5 月）发布的较新的架构 Qwen3 进行比较。

我之所以选择 Qwen3，是因为截至撰写本文时，它是顶级的开放权重模型之一。此外，Qwen3 的 MoE 模型之一，由于其可训练参数的整体规模相对接近，几乎可以直接与 GPT OSS 进行比较。

下图 13 将 gpt-oss-20b 与大小相当的 Qwen3 模型进行了比较。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNqY3LDylSCw0ApfJZ9T2OC50AXVNZdhPr0tgkZvicNHAiaCyxLicjgjl2A/640?wx_fmt=jpeg&from=appmsg)图 13：并排放置大小相当的 gpt-oss 和 Qwen3 模型。

  

我们可以看到，GPT-OSS 20B 和 Qwen3 30B-A3B 在架构组件上非常相似。除了尺寸之外，主要的区别在于 GPT-OSS 采用了滑动窗口注意力机制（如前文 1.6 节所述）（图中未显示），而 Qwen3 则没有。

在下面的小节中，我们将逐一介绍值得注意的细节。

### 

**3.1 宽度与深度**

如果我们仔细观察这两个模型，我们会发现 Qwen3 是一个更深的架构，它有 48 个变压器块而不是 24 个（图 14）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNhukIaAicicOmZcEhSWV7vZddVAvYhWZM1FtmEicDvYwboGd4Q8Fia0D2Bw/640?wx_fmt=jpeg&from=appmsg)图 14：Qwen3 的变压器块数量是 gpt-oss-20b 的两倍。

  

另一方面，gpt-oss 是一个更广泛的架构：

*   嵌入维度为 2880，而不是 2048
    
*   中级专家（前馈）投影维度也是 2880，而不是 768
    
      
    

值得注意的是，gpt-oss 使用了两倍的注意力头，但这并不会直接增加模型的宽度。宽度由嵌入维度决定。

在参数数量固定的情况下，哪种方法更有优势？根据经验，更深层的模型灵活性更高，但由于梯度爆炸和梯度消失等不稳定因素（RMSNorm 和快捷连接旨在缓解这些问题），训练起来可能更困难。

更宽的架构具有推理速度更快的优势（具有更高的令牌/秒吞吐量），因为可以在更高的内存成本下实现更好的并行化。

说到建模性能，遗憾的是，据我所知，除了Gemma 2 论文（表 9）中的一项消融研究（ablation study）外，目前尚无很好的同类比较（在参数大小和数据集保持不变的情况下） ，该研究发现，对于 9B 参数架构，较宽的设置略优于较深的设置。在 4 个基准测试中，较宽的模型获得了 52.0 的平均分数，而较深的模型获得了 50.8 的平均分数。

### 

**3.2 少数大型专家与众多小型专家**

如上图 14 所示，值得注意的是，gpt-oss 的专家数量出奇地少（32 个而不是 128 个），并且每个 token 仅使用 4 个而不是 8 个活跃专家。然而，每个专家的数量比 Qwen3 中的专家数量要大得多。

这很有意思，因为最近的趋势和发展表明，更多、更小的模型是有益的。在总参数大小不变的情况下，这种变化在 DeepSeekMoE 论文的图 15 中得到了很好的说明。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNFjl7X1bF3vwzDJq7ia5jibKuqaquHtjdklu0r8IAoiaSMseNJCtRNrRPQ/640?wx_fmt=jpeg&from=appmsg)图 15：来自“DeepSeekMoE：迈向混合专家语言模型中的终极专家专业化”的注释图，https://arxiv.org/abs/2401.06066

  

值得注意的是，与 DeepSeek 的模型不同，gpt-oss 和 Qwen3 都没有使用共享专家。

公平地说，gpt-oss 中 Expert 数量较少可能是 20B 大小的一个副作用。看看下面的 120B 模式，他们确实增加了 Expert（以及 Transformer 模块）的数量，同时保持其他所有参数不变，如下图 16 所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNlpibUccSzaEh0QysbUwlLuUcPhPUsIJQxQwo0h4zefTVSOMIHXc6xTw/640?wx_fmt=jpeg&from=appmsg)图 16：两个 gpt-oss 架构并排放置，其中较大的 120B 模型仅扩展了 Transformer 块的数量和专家的数量。

  

20B 和 120B 模型如此相似的一个无聊解释可能是因为 120B 模型是主要关注点。而创建较小模型最简单的方法是使其更短一些（更少的 Transformer 模块）并减少专家模型的数量，因为大多数参数都存储在这些模型中。然而，有人可能会猜测，他们是否先训练 120B 模型，然后砍掉一些 Transformer 模块和专家模型，用于继续预训练（而不是从随机权重开始）。

无论如何，这是因为仅缩放这两个（Transformer 模块和专家数量）的情况相当罕见。例如，当查看多种尺寸的 Qwen3 MoE 模型（下图 17）时，它们在更多方面彼此之间进行了更均衡的缩放。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYN2hxqbE2lCvIMd8EsP07GhpwbxuDwdSCcS8icAkuC38woib2lsUxKMAnQ/640?wx_fmt=jpeg&from=appmsg)图 17：不同 Qwen3 型号的架构差异。

  

### 

**3.3 注意力偏差和注意力下降**

gpt-oss 和 Qwen3 都使用了分组查询注意力机制。主要区别在于，如前所述，gpt-oss 通过每秒一层的滑动窗口注意力机制来限制上下文的大小。

然而，有一个有趣的细节引起了我的注意。gpt-oss 似乎使用了偏差单元作为注意力权重，如下图所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNzkNCfH38icicqCmtniaAhgAq3M3TUOej5L2bP1oNv8BhbOeQu3uVb8yGw/640?wx_fmt=jpeg&from=appmsg)图 18：GPT-OSS 模型在注意层中使用了偏差单元。代码示例请见此处。

  

自 GPT-2 时代以来，我就没见过有人使用这些偏差单元，它们通常被认为是多余的。事实上，我发现了一篇最近的论文，它从数学上证明了至少对于密钥变换 (k\_proj) 来说，这确实成立。此外，实证结果表明，使用和不使用偏差单元之间几乎没有差异（见下图 19）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNBHgFCj7FIzyMIjzlKSJCwBfHT1H5o2f6LrFWRmibChEWecfYlcd6bVQ/640?wx_fmt=jpeg&from=appmsg)图 19：来自https://arxiv.org/pdf/2302.08626的表格，显示了使用和不使用偏差单元从头开始训练模型时的平均测试损失。

  

您可能注意到的另一个细节是图 18 代码截图中的 的定义。`sinks`在一般模型中，注意力接收器是放置在序列开头的特殊“始终关注”标记，用于稳定注意力，这在长上下文场景中尤其有用。也就是说，如果上下文变得很长，开头的这个特殊关注标记仍然会受到关注，并且它可以学习存储一些关于整个序列的普遍有用的信息。（我认为它最初是在《基于注意力接收器的高效流语言模型》论文中提出的。）

在 GPT-OSS 实现中，_注意力接收器_并非输入序列中的实际标记。相反，它们是学习到的每人头偏差逻辑，并附加到注意力分数上（图 20）。其目标与上述注意力接收器相同，但不修改标记化的输入。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNcsedK6FIzoNUUuOSPXCLWTWoKKlPOIQVsDwRbIwwNaBVeUyJ6FMThA/640?wx_fmt=jpeg&from=appmsg)图 20：gpt-oss 中注意力池的使用；基于此处的Hugging Face 代码。

  

### 

**3.4 许可证**

最后，与 Qwen3 类似，gpt-oss 模型采用 Apache 2.0 开源许可证，这很棒（我自己的开源项目也倾向于使用相同的许可证）。这意味着这些模型可以不受限制地提炼成其他模型或用于商业产品。

**开放权重与开源 LLM。**多年来，这种区别一直备受争议，但为了避免与本次发布及其相关构件产生混淆，有必要进行澄清。一些模型开发者仅发布模型权重和推理代码（例如 Llama、Gemma、gpt-oss），而其他一些模型开发者（例如 OLMo）则将所有内容（包括训练代码、数据集和权重）以真正的开源形式发布。

按照更严格的定义，gpt-oss 是一个_开放权重_模型（就像 Qwen3 一样），因为它包含权重和推理代码，但不包含训练代码或数据集。然而，业界对该术语的使用并不一致。

我假设“gpt-oss”中的“oss”代表_开源软件_；然而，令我惊喜的是，OpenAI 本身在其官方公告文章中明确将 gpt-oss 描述为开放权重模型。

**4\. 其他有趣的趣闻**


-------------------

虽然前面几节描述了该架构自 GPT-2 以来的演变，并讨论了它与 Qwen3（以及大多数其他近期模型）的相似之处，但还有一些值得注意的细节我尚未提及。这些要点与前面几节的内容并不完全契合，但仍然值得一提。

### 

**4.1 训练概述**

遗憾的是，关于训练集大小和算法的信息并不多。我从模型卡报告(1) 和公告帖(2) 中整理了一些最有趣的信息，如下所示：

> gpt-oss 模型采用我们最先进的预训练和后训练技术进行训练 \[...\] (1)
> 
> \[...\] 需要 210 万个 H100 小时才能完成，而 gpt-oss-20b 所需的时间几乎减少了 10 倍。(1)
> 
> \[...\] 包括一个监督微调阶段和一个高计算 RL 阶段 \[...\] (2)
> 
> 我们在一个主要由英语和纯文本组成的数据集上训练了模型，重点关注 STEM、编码和常识。(2)

因此，我们知道 gpt-oss 模型是推理模型。210 万个 H100 GPU 小时的训练计算量大致相当于训练规模约 5.6 倍的DeepSeek V3模型所需的 278.8 万个 H800 GPU 小时。遗憾的是，目前还没有关于 Qwen3 训练时间的信息。

有趣的是，GPT-oss 的训练时间估计包括了用于遵循指令的监督学习和用于推理的强化学习，而 DeepSeek V3 只是一个预先训练的基础模型，DeepSeek R1 是在此基础上单独训练的。

### 

**4.2 推理努力**

如上一节所述，GPT-OSS 模型是推理模型。然而，特别有趣的是，它们的训练方式使得用户可以通过推理时间缩放轻松控制推理程度。

具体来说，gpt-oss 模型可以接收“推理努力：低/中/高”指令作为其系统提示的一部分，这直接影响响应长度和准确性，如图 21 所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNpGfjicFiaIr7XXibznYXBibgz76RcmxUwHUbmBCFyrULfLe7mCVwk3pdhA/640?wx_fmt=jpeg&from=appmsg)图21：不同推理力度下GPT-OSS模型的响应长度和质量（模型卡中的注释图）

  

这种程度的可调整性非常有用，因为它使我们能够平衡成本、计算量和准确性。例如，如果任务很简单，例如回答一个简单的知识问题或纠正一个小拼写错误，我们可以跳过扩展推理。这节省了时间和资源，同时避免了不必要的冗长响应和冗长的推理痕迹。

与 Qwen3 或 OLMo 不同，OpenAI 没有在基于强化学习的推理训练之前发布基础模型，这多少有些遗憾。基础模型对于研究推理方法的研究人员来说，是极其宝贵的起点（这也是我目前喜欢使用 Qwen3 Base 的原因之一）。我猜测，OpenAI 的决定更多是出于行业和生产用例的考虑，而非出于研究方面的考虑。

请注意，原始 Qwen3 模型也有一个用于启用/禁用思考（推理）模式的开关（通过`enable_thinking=True/False`在标记器中添加 <think></think> 标签即可禁用推理行为）。然而，Qwen3 团队在过去几周更新了他们的模型，并从混合模型转向了专用的 Instruct/Thinking/Coder 变体。

原因是混合模式与单个模型相比性能较低：

> 经过与社区的讨论和反思，我们决定放弃混合思维模式。现在，我们将分别训练 Instruct 和 Thinking 模型，以达到最佳质量。来源

### 

**4.3 MXFP4 优化：一个小而重要的细节**

一个有趣的惊喜是，OpenAI 为 MoE 专家发布了采用 MXFP4 量化方案的 gpt-oss 模型。

量化格式曾经是一个小众话题，主要与移动或嵌入式 AI 相关，但随着模型规模的扩大，这种情况发生了变化。在这种情况下，MXFP4 优化允许模型在单 GPU 设备上运行。

实际情况如下：

*   大型模型（例如 120B）可安装在单个 80GB H100 或更新的 GPU 上。虽然不是消费级硬件，但租用一台配备 1 个 H100 的机器比租用多台 H100 的机器便宜得多。此外，我们不必担心在 GPU 之间分配模型并增加通信开销。AMD MI300X 显卡从第一天起就支持，真是太好了！
    
*   较小的 20B 型号甚至可以装入 16 GB 的 VRAM；需要注意的是，它必须是 RTX 50 系列 GPU 或更新版本才能支持 MXFP4。
    
      
    

请注意，这些模型也可以在不支持 MXFP4 的旧硬件上运行，因此会消耗更多 RAM。如果没有 MXFP4 优化，bfloat16 模型的内存消耗会更大，例如 48 GB (gpt-oss-20b) 和 240 GB (gpt-oss-120b)。

顺便说一句，我可以在 Mac Mini 上使用 ollama 轻松运行 gpt-oss-20b 模型。它占用大约 13.5 GB 内存，这确实很合理。

### 

**4.4 基准**

这些模型对于独立基准测试来说仍然有点太新了。查看LM Arena 排行榜后，我发现 gpt-oss 尚未上榜。因此，根据 LM Arena 用户的反馈，Qwen3-Instruct 目前仍然是最高权重的模型（图 22）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNoJxoyLicRrZq7Wg5vkW8Rd27SFMPJpcgvwPwKsndYjGRJWjdUdLyWibA/640?wx_fmt=png&from=appmsg)图 22： LM Arena 排行榜当前视图（截至 2025 年 8 月 8 日）

  

查看 gpt-oss 公告帖中提供的推理基准，我们可以看到 gpt-ossmodels 与 OpenAI 的专有模型以及 Qwen3 相当（图 23）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNaFwRVGXcoqHWIYzQWKYZv21bCJTcfqqKLSD1En9KxRW5mR097CfzZA/640?wx_fmt=png&from=appmsg)图 23：主要基准测试图表来自官方 gpt-oss公告帖。“无工具” gpt-oss-120b 数据取自官方模型卡论文，Qwen3 数字取自官方Qwen3 存储库。

  

然而，需要注意的是，gpt-oss-120b 的大小几乎是 Qwen3 A235B-A22B-Thinking-2507 型号的一半，并且可以在单个 GPU 上运行。

然而，基准测试性能并不总是反映实际可用性。在过去几天有限的使用中，我发现 gpt-oss 相当强大。不过，正如其他人所观察到的，它似乎确实有较高的幻觉倾向（这一点在其模型卡中也提到了）。

这可能源于其训练侧重于数学、谜题和代码等推理任务，这可能导致一些“常识遗忘”。不过，由于 gpt-oss 在设计时就考虑到了工具的使用，因此这种限制随着时间的推移可能会逐渐减弱。开源 LLM 中的工具集成仍处于早期阶段，但随着其逐渐成熟，我预计我们会越来越多地让模型在回答事实或基于知识的查询时参考外部资源（例如搜索引擎）。

如果发生这种情况，那么优先考虑推理能力而非记忆力或许是明智之举。这很像人类在学校（或生活中）的学习，解决问题的能力通常比记忆事实更重要。

**5 gpt-oss 和 GPT-5**


-------------------------

OpenAI 度过了忙碌的一周，在 gpt-oss 发布后不久，就发布了期待已久的 GPT-5 模型。GPT-5 的发布非常引人注目。如果说有什么要说的，那就是他们的开源模型在基准性能方面的表现，与其最佳产品相比，确实非常出色，这让我感到非常惊讶（图 24）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKQ9rjlpjh8XKibKjlavdHYNxMCKIBia8wSjMFfRTW4iaHI2tWmQqjhiagbsZHekCaYXXZcSVsIeeFNzQ/640?wx_fmt=jpeg&from=appmsg)图 24：主要基准图表来自 GPT-5 官方公告帖。gpt-oss 数据取自官方模型卡论文和公告帖，Qwen3 数字取自官方Qwen3-Coder 存储库。

  

总而言之，尽管有些人认为该版本被过度炒作，但我很高兴我们拥有了一套真正强大的开放权重模型，它们与最好的专有模型并无太大差距。当然，基准测试通常不能准确反映实际使用情况，而且由于使用情况有限，现在下结论还为时过早。但我认为，对于喜欢使用开放权重和本地（或私人托管）模型的人来说，这是一个好时机。

  

Sebastian Raschka, PhD