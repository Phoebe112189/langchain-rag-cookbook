---
eid: ab87a6839334
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:19'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8u0YFia6d852rRMfy7xqkwSt7LaVNoqW0JvXrODNhGtGRbL7oLQdoSvg/0?wx_fmt=jpeg)

不要再失去语境了！后期分块如何增强你的检索系统
=======================

原创 巴尔胡米·莫斯贝 巴尔胡米·莫斯贝 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKJmPgRo88XfCJYPyALI3X87zGhcdgIGicLjvEqQAxNNPA1Ar3uRNBElCRohdBFEqcaZCmI4ypBbvA/640?wx_fmt=jpeg&from=appmsg)

来源

  

在之前的文章中，我们研究了Anthropic 的上下文检索，这是他们用于改进 RAG 系统的上下文增强技术。但还有另一种技术称为长上下文嵌入模型中的后期分块，我认为这更有趣并且意义重大。  
嵌入是任何检索系统中最关键的组件之一，但经常被忽略或误用。选择嵌入模型时，需要考虑两个非常重要的参数。一个是最大标记数，基本上是上下文窗口；第二个是嵌入维度，即嵌入向量的输出大小。  
您可能已经看到过一些最新嵌入模型的巨大最大标记大小，但这些模型存在一个主要问题。在标准 RAG 管道中，无论块的大小如何，嵌入向量的输出大小都将保持不变。因此，无论嵌入 5 个标记还是 5,000 个标记，输出都将完全相同。这意味着这些嵌入模型将压缩大量信息以用于较长的输入块。  
在大多数情况下，您希望使用较小的块，但这有其自身的问题。为了理解这一点，让我们看这个例子：这是一段关于突尼斯的小段落：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X82xtfzcB2A9qkJrG8Y3rQRxWicmuCaHibpa13X5VfNWw58FRSJkicVMZicw/640?wx_fmt=png&from=appmsg)

图片来自作者

  

如果您使用句子级分块策略，那么本质上每个句子都会成为其自己的不同块。您会发现，如果您单独嵌入这些不同的块，您将丢失上下文信息。例如，“国家”指的是突尼斯，但如果这个块是孤立的，它将丢失该上下文。  
_上下文检索方法试图总结文档并向每个块添加上下文信息_，但有一种更好的方法，那就是后期分块。

首先让我们看一下“正常”分块的工作原理。

正常的分块和嵌入过程
==========

在传统的分块方法中，首先将文本分成较小的块，然后将每个块通过神经网络，即 Transformer 模型。此过程的输出是块内每个单独标记的嵌入。这些标记中的上下文信息仅限于它们所属的块。生成标记嵌入后，执行均值池化以计算最终输出。这保留了上下文信息，但它仅存在于单个块内，并且与同一文档中的其他块无关。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8KY7EGicv5fJx7rmvYVljKHnMJaaZMvkgJ30waSgZHEzpuY4Fyiabmmlw/640?wx_fmt=png&from=appmsg)

来源

  

后期组块方法
======

后期分块方法逆转了这个过程。它不是将文档分成块然后计算嵌入，而是首先将整个文档文本通过 Transformer 模型。这会为每个标记生成一个嵌入表示，这些标记现在包含的上下文信息不仅限于单个块，还涵盖了整个文档。在此步骤之后，将执行分块过程，其中将原始文本分成块，并使用相应的标记来计算均值池，从而得到最终的表示。

> 由于分块过程是在后期完成的，因此这种方法被称为“后期分块”。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8bpxuP9Dtck20EWSR6r5YNllNky3MVy0WD0ylibNq0AFibYanLJgV1pxA/640?wx_fmt=png&from=appmsg)

来源

  

最佳检索方法
======

后期分块方法与另一种称为后期交互的方法直接相关，后者是一种基于 COBERT 的方法，这可能是检索的最佳方法，但它需要付出存储成本。在这种情况下，在最后一步中，您不执行池化步骤，而是采用单个标记嵌入并存储这些标记嵌入。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8wePu31wsk2ELVSxkRKXibicsT4w8qQ5iaUGxtT5Rq0kns5sTtx2MpnKLA/640?wx_fmt=png&from=appmsg)

来源

  

_weaviate_团队的一篇博客文章显示，如果您使用相同数量的嵌入来嵌入大约 100,000 个文档，则对于简单的分块方法，您将需要大约 160 万个向量，大约 5 GB。但是，如果您要进行后期交互或基于 COBERT 的多向量表示，您将需要大约 2.5 TB，这非常庞大。原因是您要为每个标记单独存储这些嵌入。

另一方面，后期分块方法可以兼顾两方面的优势。它不仅可以在最终的分块过程中保留上下文，而且存储需求与简单分块方法大致相同。与需要更多存储空间的后期交互或基于 COBERT 的方法相比，这使得后期分块方法成为一种更高效、更实用的解决方案。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8BibxzxyNXlMAxicYIlVyO3tFIibYtg1tAlQWRM48ZYvT6Bz8KRdz2kcBQ/640?wx_fmt=png&from=appmsg)

来源

  

结果
==

Jina引入了后期分块，他们有自己的嵌入模型。根据表中显示的结果，后期分块方法与其他方法结合使用时，在各种基准测试中都表现出良好的性能。

> 嵌入模型的选择起着至关重要的作用，这里提出的结果可能需要独立来源的进一步验证。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKJmPgRo88XfCJYPyALI3X8cKneXwp7jzNugx6wQKKCwjIhSlSbWBbke6VZHiaDBAwHl8novRRQ6Hg/640?wx_fmt=png&from=appmsg)

  

实用实施指南
======

这一新想法的支持者整理了一份非常简单的笔记本，其中介绍了如何在您自己的应用程序和管道中实现这种后期分块方法。尽管我们不会深入研究笔记本本身，但让我为您提供有关结果的想法。

在笔记本中，他们计算了“柏林”作为单个标记与某些嵌入的相似度。如果你看第一句话，它直接谈到柏林并提到“柏林”，那么传统和后期分块输出都会给你非常相似的相似度。

> similarity\_new → 后期分块给出 → 0.849546
> 
> similarity\_trad → 正常分块 → 0.84862185

similarity\_new（“柏林”，“无论按面积还是按人口计算，柏林都是德国的首都和最大城市。”）：0.849546   
similarity\_trad（“柏林”，“无论按面积还是按人口计算，柏林都是德国的首都和最大城市。”）：0.84862185

然而，在第二句中，“其居民超过 385 万……”间接提到了柏林，但并未直接提及。在这种情况下，使用后期分块方法，相似度约为 82，而使用传统分块方法，相似度下降到约 70。

similarity\_new ("柏林", " 柏林人口超过385万，是欧盟人口最多的城市，以城市范围内的人口来衡量。"): 0.82489026   
similarity\_trad ( "柏林" , " 柏林人口超过 385 万，是欧盟人口最多的城市，以城市范围内的人口来衡量。" ): 0.7084338

类似地，在第三句中，将柏林称为“这座城市”，后期分块方法的相似度很高（0.84），但传统分块方法的相似度则低得多（0.75）。

similarity\_new ("柏林", " 该城市也是德国的一个州，按面积计算，是德国第三小的州。"): 0.84980094   
similarity\_trad ( "柏林" , " 该城市也是德国的一个州，按面积计算，是德国第三小的州。" ): 0.7534553

现在，这是一个简单的例子，但如果块大得多，与他们提出的后期分块方法相比，简单的分块方法将会导致大量信息丢失。另一点需要指出的是，后期分块是双向的。如果某些信息在特定块之前，它仍然可以保留该信息。由于它是双向的，在嵌入期间查看整个文档，块仍将保留与其相关的信息，无论它是在该块之前还是之后。

这种双向性使其更加强大，表明长上下文模型对于 LLM 和这些嵌入都至关重要。

结论
==

你知道，在了解了本文中的所有细节和示例之后，我不得不说，长上下文嵌入模型的后期分块方法确实令人着迷，而且似乎很有前景。

这里的关键见解是，传统的将文档分块然后分别嵌入每个块的方式可能会导致上下文和重要信息的大量丢失。相反，通过获取整个文档，首先将其嵌入以捕获广泛的上下文，然后将其分块，您可以保留更多相关细节。

正如示例所示，当您处理可能直接或间接提及的实体（如“柏林”）时，与传统的分块和嵌入管道相比，后期分块方法能够保持对含义的更强理解。而且它是双向的，能够从每个分块之前和之后提取上下文，这一事实使其更加强大。