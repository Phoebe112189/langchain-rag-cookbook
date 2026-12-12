---
eid: 52784994097a
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6qyziamNlgrYMD2OPEFkr46Kc2xsmSdsaiblbN91OFZId3iaVTS3zVKSVQ/0?wx_fmt=jpeg)

Chain-of-Agents：大型语言模型协作完成长上下文任务
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我们提出了 Chain-of-Agents，这是一个无需训练、与任务无关、高度可解释的框架，它利用 LLM 协作来解决长上下文任务，其表现优于 RAG 和长上下文 LLM。

过去几年，大型语言模型 (LLM) 在各种任务（例如推理、知识检索和生成）上表现出色。然而，LLM 仍然难以解决需要长输入的任务，因为它们通常对输入长度有限制，因此无法利用完整的上下文。这个问题阻碍了长上下文任务，例如长摘要、问答和代码完成。

为了缓解这种情况，我们在NeurIPS 2024上引入了Chain-of-Agents (CoA)，这是一个新颖的框架，它通过自然语言利用多智能体协作，实现长上下文任务中各种 LLM 之间的信息聚合和上下文推理。我们对各种长上下文任务的 CoA 进行了全面评估，包括问答、摘要和代码补全。我们展示了比强基线显著的改进（高达 10%）：检索增强生成(RAG)、多智能体 LLM 和一旦上下文窗口已满就会截断输入的 LLM（称为“全上下文”）。

提高长上下文理解的简单而有效的方法
-----------------

先前的研究主要探索了两个主要方向：_输入减少_和_窗口扩展_。输入减少会减少输入上下文的长度（例如，通过直接截断输入），然后再馈送到下游 LLM。RAG 通过将输入分成块，然后根据嵌入相似性检索最相关块的答案来扩展此方向。但是，由于检索准确度低，LLM 可能会收到不完整的上下文来解决任务，从而影响性能。窗口扩展通过微调扩展了 LLM 的上下文窗口，训练模型以使用更长的输入。例如，Gemini能够直接处理每个输入的 2M 个 token。但是，当窗口变得比其扩展输入容量还长时，此类 LLM 仍然难以专注于解决任务所需的信息，并且会遭受上下文利用率低下的困扰。由于大多数 LLM 所基于的Transformer 架构的设计，成本会随着长度二次增加，这使得这种长上下文方法变得更加复杂。

受上述挑战的启发，我们设计了 CoA，灵感来自于人们在有限的工作记忆约束下交替阅读和处理长上下文的方式。输入减少方法需要从较短的输入开始处理（“先读后处理”），而 CoA 将输入分成块，然后指派工作人员按顺序处理每个块，然后再读取所有输入（“交叉读取处理”）。此外，与上下文扩展相比，CoA 利用 LLM 的能力在代理之间进行通信，而不是尝试将大量标记输入 LLM。CoA 还具有计算成本效益，与全上下文方法相比有显著改进，特别是通过将时间复杂度从_n2_降低到_nk_，其中_n_是输入标记的数量，_k_是 LLM 的上下文限制。

一种新的输入处理方法
----------

CoA 包含两个阶段。在第一阶段，负责不同长上下文块的一系列工作代理协作并汇总可用于回答给定查询的支持数据。为此，工作代理按顺序读取和处理，每个工作代理都从前一个工作代理接收消息，并将有用的更新信息传输给下一个工作代理。在第二阶段，管理代理从最后一个工作代理接收完整证据并生成最终响应。这是一个激励性的例子：

_问题：_“A 的孙子是谁？”

_源输入，分成几个块：_\[1\],\[2\],\[3\],\[4\]

_每个块的支持数据：_

\[1\] – A 的配偶是 D

\[2\] – A 的孩子是 B

\[3\] – 没有其他证据

\[4\] – B 的孩子是 C

**代理链：**

_问题：_ “A 的孙子是谁？”

_工人评估他们的工作块并执行相关任务：_

\[1\] – 话题探索：A的配偶是D

\[2\] – 回答第一跳：A 的孩子是 B

\[3\] – 前向证据：A 的孩子是 B

\[4\] – 完整推理：A 的孩子是 B，B 的孩子是 C。因此，A 的孙子是 C

_经理：_“是C。”

### 第一阶段：工作代理：段理解和链式通信

在第 1 阶段，CoA 包含一系列工作代理。每个工作代理都会收到来自源文本的启发式串联部分、查询、分配给该代理的特定任务的说明以及从上一个代理传递的消息。此通信链是单向的，按顺序从每个工作代理传递到下一个工作代理。工作代理处理每个串联块并为下一个工作代理输出一条消息。

### 第二阶段：管理代理：信息整合和响应生成

在第 2 阶段，经过工作者代理的多个信息提取和理解步骤，管理代理产生最终解决方案。工作者代理从长上下文源中提取相关信息，而管理代理则综合“工作者-代理链”末端积累的相关信息以生成最终答案。具体而言，给定管理者和查询的指令，管理代理评估上一位工作者积累的知识以生成最终答案。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6Zx5fAsAXJJ4bAy3KQwgYM9IpJub8yTBLicOe9WTyqCozpoq2ZCEW9Jg/640?wx_fmt=png&from=appmsg)

代理链的高级说明。它由多个工作代理组成，这些工作代理依次进行通信以处理文本的不同分段部分，然后由管理代理将这些贡献合成为连贯的最终输出。

实验
--

为了说明这种方法的实用性，我们针对九个数据集进行了密集实验，包括问答、摘要和代码完成任务，使用了六个 LLM、PaLM 2（Text Bison 和 Text Unicorn）、Gemini（Ultra）和Claude 3（Haiku、Sonnet 和 Opus）模型。我们将 CoA 与从输入减少和窗口扩展方法中选择的两个强基线进行了比较：(i) RAG，它使用最先进的检索器来获取最相关的信息以输入到 LLM 中；(ii) Full-Context，它将所有输入输入到 LLM 中，直到达到窗口限制。

### 与 RAG 模型的比较

图中展示了三种模型在八个不同数据集上进行问答、摘要和代码完成任务的结果，包括LongBench的 HotpotQA、MuSiQue、RepoBench-P（RepoB）以及SCROLLS的 NarrativeQA (NQA)、Qasper、QuALITY、QMSum、GovReport。CoA (8k)（其中“8k”表示 LLM 的输入长度）在所有数据集上的表现都远远优于 Full-Context (8k)。它在所有八个数据集上的表现也优于 RAG (8k) 模型。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY60rAOuQLlcOk95UFXeQgqSpycict17iaQsGplY1gcTickYniareIsN3PsmQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6ArKzSj4FtndS2vpwqYShF9Xu4uAKPRSEVSaia01sDQVxs10Fa9B8hjA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6rrDWn7iccxk31iaxs354sJLds2E3pyMpwhRkxkuKNiaWo6gZLu31uhmpQ/640?wx_fmt=png&from=appmsg)

### CoA 中的多智能体协作可实现长上下文复杂推理

下面我们对HotpotQA 数据集上一个问题的 RAG 和 CoA 输出进行了比较。为了找到正确答案，RAG 会检索与查询具有高度语义相似性的文本块。然而，进行多跳推理具有挑战性，因为关键的第一跳答案通常与查询缺乏语义相关性。相比之下，CoA 的运作方式不同：第一个代理在不知道查询答案的情况下探索相关主题，从而有助于后续推理。第二个代理也不知道答案，它通过整合新信息来拓宽主题范围。第三个代理最终发现答案，综合来自早期代理的信息和新数据以完成推理链。这种协作方法凸显了 CoA 在长上下文任务中促进复杂推理的能力。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY67IJm4icnF7ey3kFej8nx0qUmaR3ibs55FDGicgqaibJzWOclFlDlh7iaD0g/640?wx_fmt=png&from=appmsg)

### 与长上下文 LLM 的比较

下图展示了NarrativeQA和BookSum上与长上下文 LLM 的比较。以三个 Claude 3（Haiku、Sonnet 和 Opus）模型作为主干，CoA（8k）的表现明显优于 RAG（8k）和全上下文（200k）基线，尽管后者的上下文限制为 200k。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6cQwnOzakZ3KqMIk7GOicjibBkSXIkSNjM8oe5fVDFyQHYfbiayOJa3iaHg/640?wx_fmt=png&from=appmsg)

_与长上下文 LLM 进行比较：Claude 3 Haiku、Claude 3 Sonnet 和 Claude 3 Opus。条形图上的数字表示性能。“W”/“w/o Trun.”表示样本中的源文本多于/少于 200k 个标记，需要/不需要针对全上下文（200k）基线进行截断。“Avg.”是所有样本的平均值。_

### 具有较长输入的长上下文模型有更大的改进

我们将 CoA 和 Full-Context 与Claude 3在BookSum上的性能进行了比较。如图所示，CoA 在各种源长度上的表现都可以大大优于 Full-Context 基线。值得注意的是，当样本长度增加时，CoA 的性能甚至会提高，并且与 Full-Context (200k) 基线相比的改进变得更加显著。当长度大于 400k 时，CoA 的改进达到 100% 左右。因此，我们可以得出结论：1）即使模型具有非常长的上下文窗口限制，CoA 仍然可以增强 LLM 性能；2）当输入较长时，CoA 可提供更多的性能提升。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6RzYokUP1iaTP6WE8JL9D6ibZhJgZe9FA6zbP7gcNMAAPJgSQtJY3u5ibg/640?wx_fmt=png&from=appmsg)

结论
--

在本文中，我们提出了 Chain-of-Agents (CoA)，这是一种用于解决长上下文任务的多智能体 LLM 协作框架。它是一个无需训练、与任务和长度无关、可解释且经济高效的框架。实验表明，尽管 Chain-of-Agents 设计简单，但它的表现却远远优于 RAG 和长上下文 LLM。分析表明，通过整合信息聚合和上下文推理，CoA 在较长样本上的表现更佳。