---
eid: 4d5b77d70b0d
is_stale: false
matched_chains:
- core:DGX
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBICnYQYPiaxjn5gibiaibgo1Ktl7EPTBRjM2XLB9B4Em8QtoUIBXmcuib3GwQ/0?wx_fmt=jpeg)

我们的嵌入向量现在有多大？为什么？
=================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

几年前，我写了一篇关于嵌入的论文。当时我写道，200-300 维的嵌入在工业界相当常见，而在训练过程中添加更多维度会降低下游任务（分类、推荐、语义搜索、主题建模等）的效率。

我撰写这篇论文是为了适应行业的变化，因为它关注的是基本面和历史背景，而不是库或前沿架构，但这种关于嵌入大小的假设现在已经过时了，值得在不断增长的嵌入维度和嵌入访问模式的背景下重新审视。

简单回顾一下，嵌入是各种特征（文本、图像、音频）的压缩数值表示，可用于搜索、推荐、RAG 和分类等机器学习任务。嵌入的大小决定了项目包含的特征数量。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBIC2CfTicTfEeialPJbbp5DgxJ0lZibr8c2MzTcErjyu7EbeDI1CdzjDagQ/640?wx_fmt=png&from=appmsg)

比如说，假设我们有两只蝴蝶。我们可以从多个维度比较它们，包括翼展、翅膀颜色、触角数量。假设我们有一个蝴蝶的三维特征，它可能看起来像这样。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBIbWEyT9lBoGsgRmfYJmX0dsparOWL5lPN94Wl0UVxL3Cp3EvYJF5lHg/640?wx_fmt=png&from=appmsg)

通过视觉氛围扫描，我们可以目测数据并发现butterfly\_1和butterfly\_3彼此更相似，butterfly\_2因为它们的特征更接近。

但蝴蝶是三维动物，其中一些特征是数值化的。如今，当我们在工业界谈论嵌入时，通常是指尝试理解文本的属性，那么这个概念如何应用于文字呢？我们无法直接比较给定文本中的“鸟”和“蝴蝶”或“苍蝇”等词，但如果我们将它们映射到同一个共享空间，就可以比较它们的数值表示。我们可以通过数值表示看出，“鸟”和“飞翔”彼此之间的相似度比与“狗”的相似度更高。

直观地讲，我们知道这是真的，但我们如何人为地创建这些关系呢？

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBI0RLyTiaicK8wUku2JwX3scWP1BHC3HtoGZFo5IQz4eAJlPznj3LSrAicw/640?wx_fmt=png&from=appmsg)

从给定单词创建文本嵌入的方法有很多种，所有这些方法都依赖于分析该单词与给定语料库中其周围单词的关系。我们可以使用传统的基于计数的方法，例如基于文档词频的 TF-IDF，也可以使用统计方法，例如 PCA 或 LSA。

随着深度学习模型的出现，我们开始学习由 Word2Vec 等模型生成的表示，这些模型最大限度地提高了遗漏的单词在训练数据集中位于其他给定单词旁边的概率。

当我们使用概率模型学习给定单词的嵌入表示时，我们会比较这些单词与其他单词的相似度。每个特征并非像“翅膀颜色”那样的显性特征，而是基于氛围的潜在空间表示，且没有明确的解释。

例如，一个维度可能是“这个词是一个动作词”，或者“这个词与其他关于食物的词相关”，但我们通常不知道模型认为每个特征究竟代表什么。事实上，这是一个引人入胜的研究领域，我们才刚刚开始理解这些潜在表征是如何通过控制向量等概念发挥作用的。控制向量是 Anthropic 在著名的 Golden Gate Claude 论文中探讨的一个概念。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBIpItKyak7hceeiagWKT54YOD35FpngTcT2OVO8Ijq5GNUrU3r4rMN1lA/640?wx_fmt=png&from=appmsg)

当我们训练模型时，嵌入大小会在模型训练前初始化为超参数，并根据训练后的下游评估迭代该大小。选择合适的超参数（炼金术）是艺术与科学的结合，取决于优化训练吞吐量、最终嵌入存储大小以及嵌入在下游任务上的性能（包括定性和对不同大小嵌入执行搜索的延迟）。

由于前几代模型规模较小且在内部训练，超参数通常不会由公司公开，因此，对于嵌入大小并没有统一的标准。作为业内人士，我们通常认为，对于给定的嵌入模型，大约 300 个维度可能足以压缩给定文本数据集的所有细微差别。300 是早期模型（如 Word2Vec 和GloVE）通常使用的维度数。

在注意力机制论文发表后，BERT 于 2018 年发布。该模型的架构引入了 768 维的嵌入。尽管之前的RNN和 LSTM 模型已经在 GPU 上进行训练，但 BERT 是首批在 GPU（和 TPU）上训练的较大嵌入模型之一，这意味着 GPU 优化现在变得越来越重要。

高效训练 Transformer 模型的关键在于能够高效地将数据迁移到 GPU 上，并在多个流水线（也称为注意力头）之间并行执行矩阵乘法运算。每个注意力头可以专注于理解和定义嵌入特征空间的不同部分。因此，嵌入需要能够在多个注意力头之间均匀分配。

BERT 有 12 个注意力头，因此通过反复试验和高效的并行计算，最终选择了 768 个维度来“关注”特征空间的不同部分。这意味着，在模型训练中，每个注意力头都会对原始 768 维输入嵌入的 64 维子空间进行操作。这本身源自 Transformer 论文，其中每个注意力头的每个子嵌入大小通常选择为 64。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBIB1jku9Mmic3vSNTjcNj3ldYzCYia988mxad3R79iazFvZpa3KJhvzic1zw/640?wx_fmt=png&from=appmsg)

因此，许多 BERT 类模型以及相关模型系列都使用 768 作为嵌入维度的基准。尽管GPT-2 拥有更大的训练数据集，但它也实现了 768。此外，虽然 CLIP 使用的768嵌入维度源自CLIP 用于图像编码器的Vision Transformer架构，但为了保持一致性，文本编码器也使用这个维度大小\[^1\]。

尽管 BERT 的训练周期相当短（原始 BERT 模型仅需 4 天），而如今 LLM 所需的预训练过程却长达数月，但即使使用了 GPU 优化，从计算角度推断这些嵌入大小仍然非常困难。例如，对于 BERT，

> Finding the most similar pair in a collection of 10,000 sentences requires about 50 million inference computations (~65 hours).

因此，在 2019 年，UKP 创建并优化了模型 SBERT，专注于句子级表示，从而实现了更快的推理，而Minilm 则成为 384 维文档级块嵌入的标准基线模型，并且在许多任务中仍然表现非常出色。

另一个变化是开源 HuggingFace 平台的兴起，在这个平台上，模型制品可以共享。以前，它们要么托管在 GitHub 上难以发现的仓库中，要么被锁在缺少元数据的科学存储库中。HuggingFace 作为一个平台的兴起，以及transformers作为基于 PyTorch 模型训练和推理的集中式 API 库的兴起，开启了一定程度的标准化：现在，更多人可以轻松下载和复制现有模型，而无需从头开始重建晦涩难懂的研究代码。这导致了学术界和工业界使用的嵌入和架构尺寸更加标准化。

尽管 768 保持了相当长一段时间，但随着 GPT-2（ChatGPT 的骨干）的发布，市场竞争对模型尺寸带来了上行压力，我们开始看到标准嵌入尺寸的增加。

部分原因在于，企业不再需要自行推断嵌入。此前，嵌入是在实验室或公司中定制学习的，这些公司的核心竞争力是处理大量信息，这些信息可以通过搜索或推荐进行检索筛选。

但是现在，随着 ChatGPT 和基于 API 的模型可用性的出现，嵌入成为一种可通过 GET 请求获得的商品，最流行的嵌入是 OpenAI 的嵌入，它使用了 1536 个维度，与 GPT-3 一致，它使用的训练数据比任何以前的模型都要多得多。（570GB 对比 GPT-2 为 40GB，以及 96 个注意力头。）

过去，人们通常只学习或微调自己的嵌入，但现在所有主要的 AI 提供商都拥有自己托管的嵌入集。OpenAI 尤为常见，Cohere 和 Nomic 紧随其后。谷歌最近也发布了 Gemini 的嵌入，提供 API 版本和本地版本。

除了通过 HuggingFace 和 API 进行标准化之外，公开对嵌入进行基准测试的MTEB已经发展成为可以比较嵌入模型的资源。

如果我们看一下当今的嵌入基准MTEB ，我们可以看到嵌入大小从经典的 768 到 4096 甚至更大（请注意，它们都可以被 2 整除，符合架构约束）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIEbCL81dkHBrBIbbWiarNBIXHOLEhcYZOHqkPexUNI82cRSpTsRW9dUm10KXbe4EiazHKkSXwrB8aA/640?wx_fmt=png&from=appmsg)

最后，另一个考虑因素是矢量数据库格局的变化，矢量数据库曾经非常庞大，现在正成为Postgres、S3和Elasticsearch等软件和平台中更加商品化的功能，导致矢量存储和性能调整的开箱即用需求减少。

由于嵌入大小不断上升的压力不受内部训练模型的限制，我们不清楚在哪里会放慢速度：Qwen-3 和许多其他嵌入已经达到 4096。看起来我们正在开始减少增长。OpenAI 实现了一个称为matryoshka 表示学习的概念，它首先使用“最重要”的概念训练嵌入，然后使用额外的嵌入来增加增量增益，这意味着在 1024 维中学习的嵌入在 64 维中可能同样有用，只要前 64 个维度有效地压缩了大部分信息，并且确保我们重新规范化它们。还有研究表明，并非所有嵌入在检索 + 搜索任务中都是必要的，事实上，在某些情况下，我们可以截断其中的 50%。

观察维度的上升和在创建越来越大的模型与在推理和存储时执行嵌入大小的需求之间的不断权衡是件很有趣的事情，也就是说，不断遇到古老的机器学习中召回率与精确度的权衡，以及硬件限制与软件和商业考虑之间的工程权衡。

随着这些架构日趋成熟，内部模型也成为面向公众的付费 API 的推理点，嵌入已经从拥有大量数据的公司内部机器学习系统的神秘副产品，变成了众多应用程序堆栈中许多 AI 驱动应用程序使用的商品。

总而言之，观看这个领域的发展非常有趣，即使这意味着我不得不一次又一次地更新我的论文。

 Vicki Boykis