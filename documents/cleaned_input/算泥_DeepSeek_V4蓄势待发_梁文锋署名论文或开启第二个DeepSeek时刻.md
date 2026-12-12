---
eid: 450f6260434f
is_stale: false
matched_chains:
- storage:HBM
- packaging:ASE
- breakthrough:architecture:DeepSeek.?V4
- breakthrough:architecture:MoE.*架构
- M7:Apple
priority: 10
research_type: T3
source_account: 算泥
strategic_alert: true
triage_date: '2026-02-01 19:48:05'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86ia25FPTyhO46P1uQOR1mOprkFZIqvNRQDA5nR1ke15VjkhTntNTvURw/0?wx_fmt=jpeg)

DeepSeek-V4蓄势待发！梁文锋署名论文或开启第二个DeepSeek时刻
=======================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

元旦前一天，DeepSeek发了篇[梁文锋署名论文，开启2026宏观架构新篇章，破解梯度爆炸与显存墙](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247489402&idx=1&sn=8a4938e069b98bf0a2367106268d8077&scene=21#wechat_redirect)。

刚刚，DeepSeek与北京大学联合再发梁文锋署名论文。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86DfbK81UZIdgPQicQyYCleSwvANLqoO79PEeaDia1aicMDsZCheOMchL7Q/640?wx_fmt=png&from=appmsg)

这基本上展示了下一代模型DeepSeek-V4的架构基础。

据权威媒体The Information报道，DeepSeek将于2月（春节）发布新一代旗舰模型DeepSeek V4，该模型具备强大的编程能力，预计将对当前的AI竞争格局产生重大影响。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86ZbfxEQEvy8d7aeqjgQfTUibgzibPw0loVGribubCpuy6IvicUxrBffRMVQ/640?wx_fmt=png&from=appmsg)

报道援引两位知情人士称，DeepSeek内部的初步测试表明，V4在编程能力上超过了目前市场上的其他顶级模型，如Anthropic的Claude和OpenAI的GPT系列。

如果消息属实，这无疑将是第二个DeepSeek时刻。

这篇最新论文，DeepSeek提出了Engram条件记忆机制，将大模型的死记硬背与逻辑推理在架构上分离，能以更低的成本实现更强的性能。

论文挑战了Transformer模型传统的知识存储方式，揭示了一种全新的稀疏性分配定律。

### 条件记忆重构大模型稀疏性架构

语言模型的本质是处理异质性的信号。

人类语言中既包含需要深度逻辑推理的复杂结构，也包含大量诸如人名、地名、固定短语等静态知识。

现有的Transformer架构并没有为这两种任务设计独立的通道，而是强行让神经网络通过深层的计算去模拟记忆检索的过程。

这就像是为了知道巴黎在法国，大脑需要重新推导一遍地理学原理，既浪费算力又占用宝贵的注意力资源。

目前主流的混合专家模型（MoE）通过条件计算（Conditional Computation）极大地扩展了模型的容量。

MoE允许模型在处理不同Token时激活不同的参数子集，实现了参数规模的扩张而不显著增加计算量。

这种机制主要优化了模型的逻辑处理能力，但对于静态知识的查阅效率并未做到极致。

DeepSeek团队敏锐地捕捉到了这一点，提出了一种名为条件记忆（Conditional Memory）的新稀疏轴，并将其具象化为Engram模块。

Engram的设计灵感源自经典的N-gram模型，但对其进行了现代化的深度学习改造。

它不再依赖简单的统计概率，而是构建了一个可学习的、巨大的静态嵌入表。

当模型遇到某个词汇或短语时，Engram模块会通过哈希索引直接在表中找到对应的向量表示，并通过门控机制将其融入主干网络。

这一过程是O(1)复杂度的查表操作，几乎不消耗计算资源，却能精准地提供背景知识。

传统的Transformer在处理多Token实体时，往往需要在前几层消耗大量的注意力和前馈网络（FFN）容量来逐步构建实体的语义表示。

例如识别Diana, Princess of Wales这个短语，模型通常需要经过数层的计算才能确定这是一个单一的实体概念。

Engram的引入彻底改变了这一局面。它允许模型在极早的层级通过查表直接获得Diana, Princess of Wales的完整语义嵌入，从而将后续的层级解放出来，专注于更复杂的推理任务。

为了实现这一构想，DeepSeek在架构设计上进行了多项创新。

他们引入了分词器压缩（Tokenizer Compression）技术。

标准的分词器为了保证无损重构，往往将语义相同的词（如"Apple"和" apple"）赋予不同的ID。

Engram通过预计算一个投影层，将这些语义等价的Token映射到统一的规范ID上，从而将有效词汇表大小压缩了23%，极大地提高了语义密度。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86IhfZ11jCSlVZ1Yfu3PPGgU8mu7SX6sbicW47JWa6OTYDFdEDedztjxA/640?wx_fmt=png&from=appmsg)

图中展示了Engram的整体架构。

该模块作为一个旁路插件，并未应用在所有层，而是策略性地插入到特定的Transformer层中。

它包含两个核心阶段：检索和融合。

在检索阶段，模型根据当前的上下文历史构建后缀N-gram，并通过多头哈希（Multi-Head Hashing）映射到嵌入表中的索引。

为了解决哈希冲突问题，系统采用了K个独立的哈希头，并将检索到的多个嵌入向量拼接。

融合阶段则是Engram智能化的关键。

检索到的静态向量毕竟是上下文无关的，如果直接使用可能会引入噪声或歧义。

DeepSeek设计了一种上下文感知的门控机制（Context-aware Gating）。它利用当前层经过注意力机制处理后的隐藏状态作为查询（Query），去评估检索到的记忆向量（作为Key和Value）的相关性。

如果检索内容与当前语境不符，门控值会趋向于0，从而抑制噪声；反之则会高亮激活，将外部知识注入流中。

这种设计使得Engram不仅是一个静态数据库，更是一个能够根据语境动态调整的智能记忆体。

它通过轻量级的深度卷积进一步扩大了感受野，确保了局部模式与全局上下文的有机结合。

整个过程通过残差连接并入主干，与现有的MoE架构完美共存。

### 稀疏分配定律与无限内存的演进

在确立了MoE和Engram作为两种互补的稀疏性原语后，一个关键的科学问题随之产生：在给定的参数预算下，应该分配多少容量给MoE专家，又该分配多少给Engram内存？

为了量化这一权衡，研究团队定义了稀疏分配问题（Sparsity Allocation），并进行了严谨的实证研究。

实验设定在固定的训练计算量（Iso-FLOPs）和固定的总参数量下进行。

研究人员引入了分配比率ρ这一概念，代表分配给MoE专家的非激活参数比例。ρ=1意味着纯MoE模型，而ρ<1则意味着减少专家的数量，将节省下来的参数预算投入到Engram的嵌入表中。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86l0bfibNWHHurOUJ1V02w4bwf4DgsXcmgO3H8CeutPJaxicoGQz296D7w/640?wx_fmt=png&from=appmsg)

图3左侧展示了这一研究的核心发现：一条清晰的U型曲线。

无论是2e20 FLOPs还是6e20 FLOPs的计算预算，纯MoE模型（最右端）都不是最优解。

随着ρ的减小，即引入Engram并增加其占比，验证集损失（Validation Loss）显著下降。

数据表明，将大约20%-25%的稀疏参数预算分配给Engram，能获得最佳的模型性能。这一黄金分割点在不同的规模下表现出惊人的稳定性。

这一结果深刻揭示了语言建模的双重性。

当ρ接近100%时，模型缺乏专门的静态记忆模块，被迫用昂贵的计算去重构静态模式，效率低下。

而当ρ过低时，模型失去了足够的动态计算能力（专家数量不足），无法处理复杂的上下文依赖。

只有在两者之间取得平衡，让Engram负责博闻强记，让MoE负责深思熟虑，才能实现整体效率的最大化。

研究并未止步于固定预算。考虑到Engram的查表操作具有O(1)的时间复杂度，增加内存槽位几乎不增加推理延迟。

因此，研究人员进一步探索了无限内存机制（Infinite Memory Regime）。

如图3右侧所示，在保持MoE主干不变的情况下，单纯增加Engram的嵌入槽位数量（从25万增加到1000万），模型的Loss呈现出严格的对数线性下降趋势。

这意味着，Engram提供了一种无需增加计算成本即可持续扩展模型能力的有效路径。只要硬件内存允许，我们可以不断地扩大模型的知识库，而不会拖慢其思考速度。

为了验证这些理论在真实大规模场景下的有效性，DeepSeek训练了四个不同配置的模型进行对比：Dense-4B（稠密基线）、MoE-27B（纯MoE基线）、Engram-27B（遵循最佳分配比率）以及Engram-40B（进一步扩展内存）。所有模型均在2620亿Token的数据上进行了预训练。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ863zBL4E2lU9CX1x3lRzOb86rhejxtrCQtGd9ZQuRgteibiaHDjyOYvXkA/640?wx_fmt=png&from=appmsg)

在同等计算预算下，Engram-27B在绝大多数基准测试中击败了参数量相同的MoE-27B。

这种优势不仅体现在MMLU（+3.0）、CMMLU（+4.0）等知识密集型任务上，更令人惊讶的是，它在一般性推理任务（BBH +5.0）、代码（HumanEval +3.0）和数学（MATH +2.4）领域也取得了显著的提升。

这一反直觉的现象有力地证明了，通过将静态知识的负担卸载给Engram，模型的主干网络能够腾出更多的深度和注意力去处理高阶逻辑。

### Engram如何改变模型的思考方式

Engram带来的性能提升并非魔法，而是源于其对模型内部信息流的深刻改变。

为了揭示这一机制，研究人员利用LogitLens和CKA（Centered Kernel Alignment）等工具进行了细致的机械可解释性分析。

LogitLens技术允许我们将模型中间层的隐藏状态直接映射到词汇表空间，从而观察模型在每一层的预测信心。

分析结果显示，Engram模型在极早的层级就展现出了极低的KL散度，意味着它比纯MoE模型更早地确定了预测结果。

这表明Engram成功地在网络浅层解决了大量确定性的预测任务。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86DUiad6z50Cv6o97Y19l87NKA6l7AOYJ5YUDYDMOiaeW0gXtlXQet6WrQ/640?wx_fmt=png&from=appmsg)

CKA热力图显示，Engram模型的浅层表示与MoE模型的深层表示具有极高的相似性。

具体来说，Engram-27B第5层的特征表示，其语义丰富度相当于MoE基线第12层的水平。

这种层级加速效应实际上增加了模型的有效深度，使得后续层级可以在更高的起点上进行复杂的特征组合和推理。

为了直观地展示Engram的工作原理，研究人员对门控机制的激活模式进行了可视化。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86zeLiagZic1HVibTTsZNHyg5qoiapTiaLPAHNAGN9KgTor4IvTHb7aY0tIRQ/640?wx_fmt=png&from=appmsg)

图7生动地描绘了Engram的注意力焦点。

红色越深代表门控值越高。我们可以清晰地看到，当遇到Alexander the Great（亚历山大大帝）、the Milky Way（银河系）等专有名词，或者Princess of Wales（威尔士王妃）等固定称谓时，Engram会被强烈激活。

同样的情况也发生在中文语境下，如四大发明、张仲景等实体和成语。

这种选择性的激活机制证明了Engram精准地承担了知识查阅的职责，避免了主干网络去死记硬背这些固定搭配。

Engram架构的另一个巨大优势在于长上下文处理能力。

由于大量的局部依赖（如短语、实体）都被Engram通过查表解决，注意力机制（Attention）得以从繁琐的局部关注中解脱出来，专注于全局信息的整合。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86zIRcOGoDqEo0IJGNxI5aIVNwjuiabGicSb9zCXVd0nw72hJeNmJW7gQA/640?wx_fmt=png&from=appmsg)

在相同的长文训练设置下，Engram-27B在大海捞针（NIAH）等多项指标上碾压了MoE基线。

特别是在多查询NIAH任务中，得分从84.2飙升至97.0。

这表明，拥有了外挂记忆的大模型，其注意力带宽被更有效地利用在了跨度极大的信息关联上，从而在处理长文本、复杂文档分析时表现出质的飞跃。

为了彻底验证Engram模块的功能独立性，研究人员还进行了一项极端的消融实验：在推理阶段直接关掉Engram模块，只保留主干网络。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86V3pgnFNFz52vgduREf7XMtvunSicocI7QRtMEH7duxMbwCwuSW6CtoQ/640?wx_fmt=png&from=appmsg)

结果令人震惊又在情理之中：涉及事实知识的任务（如TriviaQA）性能瞬间崩塌，仅保留了原性能的29%；而阅读理解类任务（如C3）则保持了93%的性能。

这一功能性的二分法（Functional Dichotomy）无可辩驳地证明了：Engram确实成为了存储模型参数化知识的主要容器，而主干网络则保留了通用的语言理解和推理能力。

这种架构上的解耦不仅提升了效率，更为未来的模型更新提供了新思路：也许我们只需要更新外挂的Engram表，就能让模型学到新知识，而无需重训整个昂贵的主干网络。

在系统工程层面，Engram的设计充分考虑了现代硬件的特性。

与MoE的动态路由不同，Engram的查表索引完全取决于输入的Token序列，这意味着它是确定性的。

这种确定性使得系统可以在计算当前层之前，预先知道后续层需要哪些嵌入向量。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86o8KQHAHb8EIibmJC3LBALd3aZtwnlU7F59I4Oic8I8zTQtzQicsPNp7Ww/640?wx_fmt=png&from=appmsg)

在推理阶段，巨大的Engram嵌入表可以被卸载到CPU内存（Host Memory）中，而不需要占用昂贵的GPU显存（HBM）。

系统利用预取-重叠（Prefetch-and-Overlap）策略，在GPU计算前序Transformer层的同时，异步地通过PCIe总线将所需的嵌入向量从CPU内存传输到GPU。

由于前序层的计算提供了充足的时间窗口，这种数据传输的延迟几乎被完全掩盖。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ86VFQKf6e6yvnibQuP5o2NaUmOyjPE6OLIowh80Bl8qL70h8SNaEQqGFQ/640?wx_fmt=png&from=appmsg)

即便挂载了一个高达1000亿参数的巨大Engram表，并完全将其放在CPU内存中，端到端的推理吞吐量下降也不到3%。

这彻底打破了GPU显存对模型参数规模的限制。只要服务器的内存足够大（这比显存便宜得多），我们就可以运行拥有海量知识参数的模型，且几乎不牺牲推理速度。

这一特性对于受限于显存容量的边缘设备或云端推理服务具有革命性的意义。

DeepSeek的这项研究，不仅在算法层面提出了稀疏分配定律这一理论基石，更在工程层面给出了一套高效、可扩展的解决方案。

Engram通过将知识检索与逻辑推理解耦，不仅提升了模型在知识密集型任务上的表现，更通过解放计算资源，反向促进了模型在数学、代码等逻辑领域的推理能力。

这种架构上的创新，或许预示着下一代大语言模型将不再是单纯的神经网络，而是神经网络 + 智能检索引擎的有机结合体。

参考资料：

https://github.com/deepseek-ai/Engram

https://github.com/deepseek-ai/Engram/blob/main/Engram\_paper.pdf

https://www.theinformation.com/articles/deepseek-release-next-flagship-ai-model-strong-coding-ability

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)