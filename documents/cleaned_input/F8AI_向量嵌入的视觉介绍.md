---
eid: ed496165038a
is_stale: false
matched_chains:
- optical:LPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDn5vHBu54P1c4cMBJia2ymaGicYYYYaRCBNicdGrSHIwUXyJT1uic8a9Miag/0?wx_fmt=jpeg)

向量嵌入的视觉介绍
=========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

向量嵌入
----

  

---

向量**嵌入**是指将输入（例如单词、单词列表或图像）映射到浮点数列表。该数字列表在模型的多维嵌入空间中表示该输入。我们将列表的长度称为其**维度**，因此，包含 1024 个数字的列表将具有 1024 个维度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDxt81NERiaSrRiaPgzqAzfpoIL3oC9hXPlopoXKyjA7rRcpe6ReZib4C5A/640?wx_fmt=png&from=appmsg)

  

嵌入模型
----

  

---

每个嵌入模型都有自己的维度长度、允许的输入类型、相似空间和其他特征。

### word2vec

长期以来，word2vec 是最著名的嵌入模型。它只能接受单个单词，但易于在任何机器上训练，并且非常擅长表示单词的语义。一个典型的 word2vec 模型输出 300 维的向量，不过你可以在训练过程中自定义维度。下图展示了在 Google 新闻数据集上训练的 word2vec 模型中，单词“queen”的 300 个维度：  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1owSAdicEkpv1hB7uzkU3HBgI6KldtdQH55sibC1gJmQGphrqgxeKegA/640?wx_fmt=png&from=appmsg)

  

### text-embedding-ada-002

OpenAI 在推出聊天模型时，也提供了嵌入模型，例如2022 年发布的text-embedding-ada-002 。该模型功能强大、速度快，而且比之前的模型便宜得多，至今仍被许多开发者使用。text-embedding-ada-002 模型最多接受 8192 个“token”，每个“token”是模型的计量单位（通常对应一个单词或音节），并输出 1536 个维度。以下是单词“queen”的 1536 个维度：  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDXRWCCvKFFdFncEKWaQj8wHC4O8WNU1N957vRL8nelHZlic741KMxNlA/640?wx_fmt=png&from=appmsg)

注意到在 196 维处向下的奇怪尖峰了吗？我发现这个尖峰出现在该模型生成的每个向量嵌入中——短向量、长向量、英语向量、西班牙语向量等等。不知何故，这个模型总是会生成一个带有这个尖峰的向量。非常奇怪！

### text-embedding-3-small

2024 年，OpenAI宣布了两个新的嵌入模型：text-embedding-3-small 和 text-embedding-3-large，它们再次比之前的模型更快、更便宜。在本文中，我们将以 text-embedding-3-small 模型为例。与之前的模型一样，它接受 8192 个 token，默认输出 1536 个维度。正如我们稍后将看到的，它允许您选择输出更少的维度。以下是单词“queen”的 1536 个维度：![图表显示 x 轴上有 1536 个维度，y 值从 -0.1 到 0.1](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDz1Y0iaq8iaf6LjELOZaN9BSQwjtcYqUt24xrp1dLDwdrgvRlk7MJxp9Q/640?wx_fmt=png&from=appmsg)这次，没有向下的峰值，所有值看起来都均匀地分布在正值和负值之间。

相似空间
----

  

---

为什么要费尽心思将输入转化为嵌入？一旦我们获得了来自同一嵌入模型的不同输入的嵌入，我们就可以使用距离度量比较这些向量，并确定输入的相对相似度。每个模型都有自己的“相似度空间”，因此不同模型的相似度排名会有所不同（有时差别很小，有时差别很大）。选择模型时，您需要确保其相似度排名与人工排名保持一致。

例如，让我们使用余弦相似度度量，比较每个模型中“dog”的嵌入与 1000 个常见英语单词的嵌入。

### word2vec相似度

对于 word2vec 模型，以下是与“dog”最接近的单词，以及所有 1000 个单词的相似度分布：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDy6kEozNwrg1M8doqNPkRlApHpe1JftoDG8VJoCwEW9XIVxGlRbAZpg/640?wx_fmt=png&from=appmsg)

如您所见，余弦相似度值范围从 0 到 0.76，大多数值聚集在 0 到 0.2 之间。

### text-embedding-ada-002相似度

对于text-embedding-ada-002模型，最接近的单词和相似度分布有很大不同：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1hXZXhNrCZJpzeyrwdaDPuWUF4M7fn1jFSx4d7icv6FOicMnyyLr09ibg/640?wx_fmt=png&from=appmsg)

奇怪的是，该模型认为“god”和“dog”非常相似。我的理论是，OpenAI 训练这个模型的方式让它关注拼写相似性，因为这是“dog”和“god”相似的主要方式。另一个奇怪的现象是，相似度值的范围非常窄，在 0.75 到 0.88 之间。许多开发人员觉得这很不直观，因为我们最初看到 0.75 的值时，可能会认为它表示非常相似，但实际上，对于这个模型来说，情况恰恰相反。这就是为什么查看_相对_相似度值而不是绝对相似度如此重要的原因。或者，如果您要查看绝对值，则必须首先根据每个模型的标准相似度范围来校准您的预期。

### text-embedding-3-small相似度

就最接近的单词和相似度分布而言，text-embedding-3-small 模型看起来与 word2vec 更相似：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDDGWm7aQN4YpAxMtz2wFSIDfcm6Qic6vZa5JuzMVVCkytRQOmXCf0yPg/640?wx_fmt=png&from=appmsg)

最相似的词都只在语义上相似，没有拼写上的相似，相似度值峰值为 0.68，大多数值在 0.2 到 0.4 之间。我的理论是，OpenAI 发现了 text-embedding-ada-002 模型中的异常，并在 text-embedding-3 模型中进行了修复。

向量相似性度量
-------

  

---

我们可以使用多个指标来判断两个向量的“相似度”。我们需要更多的数学知识来理解这些指标，但我发现，了解这些指标很有帮助，这样我才能根据不同的场景选择合适的指标。

### 余弦相似度

余弦**相似度**度量是衡量两个向量相似度的最著名方法，即取两个向量之间角度的余弦。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDichLQVgd8U5btARz6839Jm6rLZftkS9IqCn9mSd13Lr1icV3RYUP7hRw/640?wx_fmt=png&from=appmsg)

对于余弦相似度，最高值为 1.0，表示两个向量尽可能相似（完全重叠，之间没有角度）。最低理论值为 -1.0，但正如我们之前所见，现代嵌入模型的角度分布更窄，因此所有余弦相似度值最终都大于 0。

这是余弦相似度的正式定义：  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDd6GFkebIgbu1Bh2Cap7icB4Qejywo7RlQpFD0GgT27KyHxaicrMkFDkg/640?wx_fmt=png&from=appmsg)

该公式将向量的点积除以它们幅度的乘积。

### 点积

点**积**是一种可以单独用来衡量相似度的指标。点积是将对应向量元素的乘积相加：  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDcHqR5sicic8uIicWbFfrCcKzcbxiaFy2BTjcGayV1ia1GJOlgOBCCqlIiapw/640?wx_fmt=png&from=appmsg)

有趣的是：对于单位向量，余弦相似度和点积会产生_完全相同的值_。这是怎么回事？单位向量的幅值为 1，因此两个单位向量幅值的乘积也为 1，这意味着在这种特殊情况下，余弦相似度公式可以简化为点积公式。

许多流行的嵌入模型确实输出单位向量，例如 text-embedding-ada-002 和 text-embedding-3-small。对于这类模型，我们有时可以通过使用更简单的点积度量而不是余弦相似度来从向量数据库中获得性能提升，因为数据库可以跳过计算分母的额外步骤。

向量距离度量
------

  

---

大多数向量数据库也支持**距离度量**，其值_越小_，相似度越高。其中两个与我们刚刚讨论的相似度度量相关：**余弦距离**是余弦相似度的补集，而**负内积**是点积的负集。

**两个向量之间的欧几里得距离**是多维空间中向量之间的直线距离 - 鸟从向量 A 直接到达向量 B 所走的路径。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDlgy3jYJY5tHf9DN5DgPZCh5OuIcl7K4LcFsIOicRHd4sedxApMWPFMw/640?wx_fmt=png&from=appmsg)

欧氏距离计算公式：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDg3jRkKu75JNZlW1sydKdvfrMBEO46XiceBYGnwvNDFRgzWHvDlhgfbA/640?wx_fmt=png&from=appmsg)

曼哈顿距离是向量之间的“出租车距离”，即汽车在空间每个维度上需要行驶的路径。由于无法走捷径，这个距离会比欧氏距离更长。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDYiaGW28CUrLxxLz6ZeqyTsibMhQnWlbPZElL6ylvZEicpnicEF2lpvnSyg/640?wx_fmt=png&from=appmsg)

曼哈距离的公式：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD6FTvwMgeT7rYM0sG6cjTZibKC4lLI4PQjhr0jLiboVIMVicBMgXzqfEOQ/640?wx_fmt=png&from=appmsg)

什么时候会使用欧几里得或曼哈顿距离？我们通常不会在文本嵌入模型中使用这些指标，就像我们在那些文章中探讨的所有模型一样。但是，如果你处理的向量每个维度都有非常特定的含义，并且是故意为每个维度都赋予含义的，那么这些距离指标可能是最适合这项工作的。

向量搜索
----

  

---

一旦我们能够计算两个向量之间的相似度，我们就可以计算任意输入向量与数据库中现有向量之间的相似度。这被称为向量搜索，也是当今向量嵌入的主要用例。使用向量搜索，我们可以找到任何语义上相似的，而不仅仅是字典顺序上的相似。我们还可以跨语言使用向量搜索，因为嵌入模型通常不仅仅在英语数据上进行训练，而且如果我们使用在文本和图像上都进行过训练的多模态嵌入模型，我们也可以在图像上使用向量搜索。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDUZ3nQM4jaNorJLibbnHqsWV4ma0oab58zvByiaE05jwkVZnd6bCJQPmQ/640?wx_fmt=png&from=appmsg)

当我们有少量向量时，我们可以进行**详尽的搜索**，测量输入向量和每个存储向量之间的相似性，并返回完整的排序列表。

然而，一旦向量数据库的大小开始增长，我们通常需要使用**近似最近邻 (ANN) 算法来**启发式地搜索嵌入空间。一种流行的算法是 HNSW，但也可以使用其他算法，具体取决于您的向量数据库支持的功能和应用程序需求。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDZpCuT1vRFPlM3Hu3qz4Gl9VB2fRBSVoOHQiaPA3aMwqusE0gDJjt4icA/640?wx_fmt=png&from=appmsg)

矢量压缩
----

  

---

当我们的数据库增长到包含数百万甚至数十亿个向量时，我们开始感受到向量大小的影响。存储数千个浮点数需要大量空间，并且计算它们的相似度也需要大量的计算时间。我们可以使用两种技术来减小向量大小：量化和降维。

### 标量量化

浮点数需要大量的存储空间，要么是 32 位，要么是 64 位。**标量量化**的过程将每个浮点数转换为 8 位有符号整数。首先，根据当前已知值或给定嵌入模型的硬编码最小值/最大值确定最小值和最大值。然后，将每个浮点数重新映射到 -127 到 128 之间的数字。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDLicutJcNmuEYgRx7KI35bGFzhGtzZYlY7yNLpo126OR4HkpzXQEialXw/640?wx_fmt=png&from=appmsg)

生成的整数列表占用原始存储空间的约 13%，但仍可用于相似度计算和搜索，并输出类似的结果。例如，比较原始浮点向量和标量量化向量中与《海洋奇缘》最相似的电影名称：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDuibNrRRIxDRtVFcYzRIOSia6v8T0opVsIgpeFytga2xX35AcrerAe7ag/640?wx_fmt=png&from=appmsg)

  

### 二进制量化

一种更极端的压缩形式是**二进制量化**：将每个浮点数转换为单个位，0 或 1。对于此过程，确定最小值和最大值之间的质心，任何较低的值变为 0，而任何较高的值变为 1。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDPtYDIzaIjudEOmwIz3icKl1yXbK0pSQHoWYb2PlFGibjjYicgN2UkkRtg/640?wx_fmt=png&from=appmsg)

理论上，生成的位列表仅需标量量化所需存储空间的 13%，但这只有在矢量数据库支持**位打包**（即能够将多个位存储到单个字节内存中）的情况下才适用。令人难以置信的是，位列表仍然保留了大量原始语义信息。以下再次对比了《海洋奇缘》的标量和二进制量化矢量：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDVgMVrU00G4gbcMxCXSx5SC04L2E4AOMMCnOPN0R9mEyC63bhAhAaSQ/640?wx_fmt=png&from=appmsg)

### 降维

压缩向量的另一种方法是降低其维度——缩短列表的长度。这只有在经过Matryoska 表征学习 (MRL)训练的模型中才有可能实现。幸运的是，许多较新的模型（例如 text-embedding-3）都经过 MRL 训练，因此支持降维。对于 text-embedding-3-small 来说，其默认/最大维度数为 1536，但模型可以一直降维到 256。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD1RJUSKq2P4SyFIfTEefI7KCa2r7cibluZ6GzMiaF6Nb61otibF9FZgrPw/640?wx_fmt=png&from=appmsg)

您可以通过 API 调用来缩减向量的维度，也可以自行操作，例如对向量进行切片并对结果进行归一化。以下是针对 text-embedding-3-small 函数，对完整的 1536 维向量及其缩减后的 256维向量的数值进行比较：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibDviaYxPWciaiaiciazMVHXC5PRndw566ApKoc5Ip2rpGiaQ22XIv1arSrNv1g/640?wx_fmt=png&from=appmsg)

  

### 压缩并重新评分

为了获得最佳压缩效果，您可以结合量化和降维：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtGRNjibs5xU0VaZaBPq3ibD2VDE9Ufic0POeyJNCuOGdUrxWK4cJiaFzqH1MMB94Hjia2gMHvcolVLIA/640?wx_fmt=png&from=appmsg)

但是，您肯定会看到矢量搜索结果的质量下降。不过，有一种方法可以既节省存储空间，又能获得高质量的结果：

1.  对于向量索引，使用压缩向量
2.  也存储原始向量，但不对其进行索引
3.  执行向量搜索时，进行过采样：请求实际需要的 N 的 10 倍
4.  对于返回的每个结果，将其压缩向量与原始向量交换
5.  使用原始向量重新评分每个结果
6.  仅使用重新评分结果的前 N 个
    
      
    

这听起来像是需要自己实现的一项相当大的工作，但是像 Azure AI Search 这样的数据库提供了重新评分作为内置功能，因此您可能会发现矢量数据库可以使您轻松完成此操作。

pamela fox