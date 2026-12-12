---
eid: fa1e1758b4b5
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- packaging:ASE
- optical:CPO
- asic:TPU
- breakthrough:architecture:MoE.*架构
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLKia7qicldXHW4FkicebaePgRH4T2f6DVP7iazXzJEKWmDTicPolYnzok9I5RumPS4PAd8eqXuuGz8pVg/0?wx_fmt=jpeg)

解锁混合专家 (MoE) LLM：你的 MoE 模型可以免费嵌入模型
==================================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

混合专家 (MoE) LLM 可以免费用作嵌入模型。
--------------------------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgR5wnBML5rlcgRXFIrvxYq9mEvCJx2IUiaKHFKT7pBqIR4A4k6NJM9K0Q/640?wx_fmt=png&from=appmsg)

混合专家 (MoE) 插图改编自NVIDIA 技术博客

  

我最近发现了一篇有趣的论文，题为“您的混合专家法学硕士其实是一个免费的嵌入模型”。\[1\] 最近的法学硕士架构趋势是解码器模型，由于其注意力方法，它不适合嵌入模型。然而，作者透露，混合专家 (MoE) 法学硕士可以作为嵌入模型，应用多种以嵌入为重点的任务，而无需进一步微调。在这篇博客中，首先，让我们回顾一下 MoE，我将介绍它的工作原理及其实际实现。

目录
==

1.  什么是混合专家 (MoE)？
    
2.  MoE 如何作为嵌入模型发挥作用？
    
3.  实际实施：利用 MoEE 和 BERTopic
    

1.什么是混合专家（MoE）？
===============

混合专家 (MoE) 是一种具有多个子网络（称为“专家”）的架构，每个子网络专门处理不同的任务或数据方面。MoE 的优势之一是，它使 AI 模型能够以比相同或更大的模型更少的计算量进行预训练，同时保持或提高质量。因此，如果我们的预算有限，我们可以使用 MoE 实现比密集、类似大小的传统模型更好的模型。就最近的成功而言，Mixtral 8 x 7B 在许多评估数据集上的表现优于 LLaMA 2 70B。

从现在开始，让我们研究一下 MoE 的架构。最近成功的 MoE 使用了 transformer 模型，因此我将重点介绍流行的 transformer MoE 架构。MoE 主要有两个组件，如下所述。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRFwUEzoBqhOuUTAfHMjHLZ7vBGhB3UwC9mhd4msW0OSrDdtAqUXgM5g/640?wx_fmt=png&from=appmsg)

MoE 与论文 \[3\] 中采用的 Transformer 架构的比较

  

*   MoE 层
    

MoE 在 Transformer 架构中用 MoE 层取代了前馈网络 (FFN) 层。每个 MoE 层都有一些专家（例如上图中的 4 个专家），每个专家由简单的 FFN 层组成。请注意，Transformer 中的其他组件（例如自注意力层）共享相同的权重。因此，MoE 的权重数量并不简单。例如，Mixtral 8 x 7B 权重不是 8 x 7 = 56B 而是 47B，因为 MoE 层以外的其他层共享相同的权重。

*   门控网络
    

门控网络或路由器是 MoE 中的关键组件。它接收输入标记并为每个标记选择最相关的专家。例如，在上图中，路由器的左侧选择第二个专家来处理单词“more”标记。同时，路由器确定第一个专家来处理单词“Parameters”标记。通常，门控网络选择与给定标记相关的前 k 个专家，并将标记发送给选定的专家；例如，Mixtral 8 x 7B 选择前 2 个专家。

我们如何选择前 k 名专家？我们使用 softmax 函数计算专家的重要性概率并保留前 k 名概率专家，如下所示。我提取了上图中的门控部分。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRsVXmHPDnCUiaXosC3RLic6IUqPGQxUiaZfO7ypXUuPTdF2dT2SFVmPiafw/640?wx_fmt=png&from=appmsg)

Top-k 专家选择流程图（作者提供）

  

门控网络有其权重。我们将 softmax 函数应用于输入单词 token 与门控网络权重之间的点积结果，然后得到专家与给定 token 相关的概率。根据该概率，我们可以选出前 k 个相关专家。具有这种门控网络的 MoE 称为稀疏 MoE。

这些是理解 MoE 作为嵌入模型如何工作所需的基础知识。为了进一步理解，我建议阅读这篇博客\[2\]。现在，让我们深入了解 MoE 作为嵌入模型的实际工作方式。

2\. MoE 如何作为嵌入模型发挥作用？
=====================

快速回顾一下嵌入
--------

在深入探讨本节主题之前，让我们快速回顾一下嵌入。最近，嵌入已成为深度学习模型中输入数据的内部表示，它具有语义和浓缩的数据信息。我们通常将神经网络的最后一个隐藏状态提取为嵌入，如下所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRgEvdthxRu0oyzNBoYHllz8D1uiaMKdPXm8akK6nbPM01cN7FBVll6TQ/640?wx_fmt=png&from=appmsg)

嵌入模型的工作原理（作者提供）

  

我们通常使用基于编码器的模型来提取嵌入，因为与仅使用解码器的模型相比，它们可以使用双向注意力来捕获语义。仅使用解码器的模型通常使用因果注意力来仅与前一个单词标记进行交互；因此，它们无法像编码器-解码器模型那样捕获丰富的语义，例如上下文信息。

MoE 如何作为嵌入模型发挥作用？
-----------------

以前人们普遍认为解码器模型不能用于嵌入提取。然而，作者发现 MoE 中的路由权重为解码器嵌入提供了补充信息。每层中的路由权重反映了对输入 token 的推理选择，因此它包含了隐藏状态嵌入可能丢失的输入语义信息。在数学公式中，我们可以将其描述为：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRGXGgGGbQGCCFgpN0ic9xgtk6zlJGK8miaia0qjwz4K4XhKicD7njCQRmaQ/640?wx_fmt=png&from=appmsg)

路由权重公式

  

_g_是 softmax 函数，_H_表示隐藏状态。我们将所有 MoE 层的路由权重连接起来，以避免丢失模型的推理选择。

为了充分利用路由权重和解码器嵌入，作者提出了一种称为 MoE 嵌入 (MoEE) 的方法来形成更全面的嵌入表示。MoEE 有两种类型。一种方法是基于连接的组合，如下所述。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRFkSCXk1e8HcLaLQCLCaH7WUJNQsdqVvK3ibKKAzTA9R17yUuPaW8bfw/640?wx_fmt=png&from=appmsg)

MoEE(concat) 公式

  

这种方法很简单，我们只需将路由权重和解码器嵌入连接起来即可。作者将此方法称为 MoEE(concat)。它可以保留每个路由权重捕获的不同信息，同时允许下游任务利用组合表示。

另一种方法是加权和积分。它对从路由权重和隐藏状态 (HS) 嵌入计算出的相似度得分进行加权和，表示为 MoEE (sum)。此方法用于比较两个句子的任务，例如语义文本相似度。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRTftGEkibgrYFwrITdgZukhfka6NjpkLzfeziaFSVwZiau0J313tJQhsKw/640?wx_fmt=png&from=appmsg)

MoEE(sum) 公式

  

𝛂 是控制路由权重贡献的超参数。计算每对的相似度得分后，我们计算计算出的相似度得分与真实相似度之间的秩相关性，例如 Spearman 秩相关性。

对于实际使用，我认为 MoEE(concat) 很容易使用。此外，作者利用 PromptEOL 技术 \[4\] 来增强 MoEE。此技术提示以下模板来约束 LLM 预测下一个标记中的语义信息。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRUfXZ28icymZ0yVV4wfs5M2UBfOCOfiacyuxQxIEHEaq7O0icDfqO3jP5g/640?wx_fmt=png&from=appmsg)

PromptEOL 针对嵌入任务的特定提示

  

现在，这是跨 MTEB 任务的性能表。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRqf3NlEbDV7QThibUHcdt41Mhp8HzK6xA9mTkDCu1zkj15oNnCpGQDvw/640?wx_fmt=png&from=appmsg)

性能表改编自 \[1\]

  

带有 PromptEOL 的 MoEE 比监督和自监督方法效果更好。请注意，此排行榜不是最新的，因此此结果不是 SOTA。此方法的价值在于我们可以获得不错的嵌入任务结果，并且无需进一步训练即可使用。

到目前为止，我们已经介绍了 MoEE 的工作原理。在下一节中，我们将使用 BERTopic 和聚类句子来实现 MoEE。

3\. 实际实施：利用 MoEE 和 BERTopic
===========================

在本节中，我们从预先训练的 MoE LLM 中提取嵌入，并使用 20 个新闻组数据集 \[5\] 将它们与BERTopic结合使用。供您参考，BERTopic 是一个超越传统统计主题建模的便捷主题建模库。它利用 Transformer 中的嵌入进行主题聚类，因此我认为它适合检查功能。首先，让我们准备一个环境。

环境设置
----

我使用了带有 Python 3.10 的 conda 环境。我在 Ubuntu 20.04 上进行了实验，使用的是 cuda 12.4、16 GB VRAM。您可能需要 32 GB RAM 来下载模型权重。

conda create -n moee python=3.10 -y  
conda activate moee

接下来，我们需要通过 pip 安装下面的库。

pip install transformers torch bitsandbytes bertopic accelerate

MoE 模型通常需要较高的 VRAM，因为我们需要提前将整个模型加载到 VRAM 中。因此，我们需要使用量化包 bitsandbytes 来节省 VRAM 内存。

我们需要克隆官方 GitHub 存储库。

git clone https://github.com/tianyi-lab/MoE-Embedding.git

所有准备工作都已完成。现在，让我们使用 MoEE 通过 BERTopic 实现主题聚类。

利用 MoEE 和 BERTopic
------------------

现在，我们将使用 MoEE 作为 BERTopic 的嵌入模型并尝试主题聚类。原始存储库允许我们使用小型 MoE 模型，例如 Qwen-1.5-MoE-A2.7B 或 OLMoE-1B-7B。在本博客中，我将使用 OLMoE-1B-7B，它适合在 16 GB VRAM 上运行推理。首先，我们需要加载 OLMoE-1B-7B。

kwargs = {  
        "base\_model": 'allenai/OLMoE-1B-7B-0924',  
        "normalized": False,  
        "torch\_dtype": torch.bfloat16,  
        "mode": "embedding",  
        "pooling\_method": "mean",  
        "attn\_implementation": "sdpa",  
        "attn": "bbcc",  
    }  
  
config = {  
    'embed\_method': 'prompteol',  
    'emb\_info': 'MoEE'  
    }  
  
embedding\_model = MOEE(model\_name\_or\_path='allenai/OLMoE-1B-7B-0924', \*\*kwargs)

接下来，我们需要计算 20 个新闻组数据集的嵌入以通过 BERTopic。（稍后我将附上完整的代码。）

from sklearn.datasets import fetch\_20newsgroups  
  
docs = fetch\_20newsgroups(subset='all', remove\=('headers', 'footers', 'quotes'))\['data'\]  
  
dataset = MyDataset(docs)  
dataloader = DataLoader(dataset=dataset, batch\_size=8)  
embeddings = None  
  
for batch in tqdm(dataloader):  
    with torch.no\_grad():        
        embedding = embedding\_model.encode(batch, \*\*config)  
          
        if embeddings is None:  
            embeddings = embedding\[0\]  
        else:  
            embeddings = np.vstack((embeddings, embedding\[0\]))  
      
    torch.cuda.empty\_cache()

为了提前计算嵌入，我们使用 torch.utils.data.DataLoader 作为迭代器，并对每个批处理文档进行编码。请注意，我们必须将嵌入作为 np.asarray 类型传递给 BERTopic。

当你想使用自己的 MoE 模型时，你必须实现从每个 MoE 层获取路由权重。对于隐藏状态嵌入，我们可以利用 HuggingFace 转换器函数。我们只需要在推理时传递 output\_hidden\_states=True 参数。

现在，我们可以运行主题建模。

\# Step 2 - Reduce dimensionality  
umap\_model = UMAP(n\_neighbors=15, n\_components=5, min\_dist=0.0, metric='cosine')  
  
\# Step 3 - Cluster reduced embeddings  
hdbscan\_model = HDBSCAN(min\_cluster\_size=15, metric='euclidean', cluster\_selection\_method='eom', prediction\_data=True)  
  
\# Step 4 - Tokenize topics  
vectorizer\_model = CountVectorizer(stop\_words="english")  
  
\# Step 5 - Create topic representation  
ctfidf\_model = ClassTfidfTransformer()  
  
\# Step 6 - (Optional) Fine-tune topic representations with   
\# a \`bertopic.representation\` model  
representation\_model = KeyBERTInspired()  
  
\# All steps together  
topic\_model = BERTopic(  
  embedding\_model=embedding\_model,          \# Step 1 - Extract embeddings  
  umap\_model=umap\_model,                    \# Step 2 - Reduce dimensionality  
  hdbscan\_model=hdbscan\_model,              \# Step 3 - Cluster reduced embeddings  
  vectorizer\_model=vectorizer\_model,        \# Step 4 - Tokenize topics  
  ctfidf\_model=ctfidf\_model,                \# Step 5 - Extract topic words  
  representation\_model=representation\_model \# Step 6 - (Optional) Fine-tune topic representations  
)  
  
\# topic modeling using BERTopic model  
topics, probs = topic\_model.fit\_transform(docs, embeddings)  
  

默认设置下我们得到了 42 个主题；下面是一些示例。虽然我随机挑选了主题，但它可以很好地捕捉语义。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRhRGxnpMSlL7xdOYI6ticdAibsPdJptq3Lg1chHYELOeVK3K3VSAWjk8A/640?wx_fmt=png&from=appmsg)

使用 MoEE 进行主题建模的随机结果

  

此外，这里是主题集群可视化。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRdwNZXyUF0InZuWicNqpQn7ppghJVhhjO8YHQKRknsaajUKyHUEoEEPQ/640?wx_fmt=png&from=appmsg)

作者制作的主题聚类可视化

  

请看主题聚类可视化中的红色圆圈。这个红色圆圈指的是主题 0，与计算机相关。更接近的主题也与机械词汇相关，例如图形、数字和打印机。

该方法向我们展示了我们可以在无需任何训练的情况下获得不错的嵌入。尽管仍有提升质量以达到与 SOTA 监督模型相当的质量的空间，但本文的发现为进一步改进无需训练的嵌入提取方法迈出了良好的一步。

参考
==

\[1\] Ziyue Li、Tianyi Zhou，《你的混合专家法学硕士是秘密的免费嵌入模型》（2024 年），_Arxiv_

\[2\] Omar S. 等，《混合专家解释》（2023 年），《拥抱脸》

\[3\] William Fedus、Barret Zoph 等人，《Switch Transformers：通过简单高效的稀疏性扩展到万亿参数模型》 (2021 年)，_Arxiv_

\[4\] Ting Jiang 等人，使用大型语言模型扩展句子嵌入(2023)，_Arxiv_

\[5\] 20个新闻组