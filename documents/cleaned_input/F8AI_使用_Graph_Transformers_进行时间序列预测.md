---
eid: dce02fccdd34
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1kYKg0RzskknntMXPCyLggW6e4JO0UQC3mrkM1jvp5Zic2lHyJtphemA/0?wx_fmt=jpeg)

使用 Graph Transformers 进行时间序列预测
==============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1cCkHYnVrvgDyTRYS9wT1XQkSL4gUIdAzqqaPicXpRI7Nr3r3VRVBcng/640?wx_fmt=png&from=appmsg)

  

时间序列预测是现代商业分析的基石，无论它是用于预测市场趋势、用户行为、优化资源配置，还是规划未来增长。因此，人们引入并研究了各种不同的预测方法，最近出现了使用机器学习和生成模型的数据驱动方法。

这篇博文将深入探讨如何对图结构实体（_例如_，从关系数据库中获取的）进行预测，不仅利用单个时间序列作为信号，还利用相关信息。由于世界上大多数数据都存储在关系结构中，因此该主题对于实际应用尤为重要。我们描述了一个使用图变换器进行预测的端到端流程，并特别讨论了预测范式与生成范式。

基于图结构数据的预测
----------

预测是根据历史数据和当前观察对未来事件进行预测的过程，需要检测模式、趋势和季节性变化。

传统的预测方法通常孤立地处理时间序列数据，仅关注单个序列内的时间模式。然而，在实际应用中，有价值的预测信号通常存在于相关的数据源中。例如，在预测产品销量时，营销活动、竞争对手的定价或区域经济指标等因素会显著影响预测的准确性。图是表示此类互连数据源的自然结构。它们表示一组由不同实体组成的互连节点，其中一些实体可能具有可预测的时间序列。每个节点都可能包含各种特征，这些特征为其他节点上的预测任务提供重要信号。此外，它们适用于各种机器学习方法，例如_Graph_ _Transformers_。

_关系深度学习 (RDL)_是一种直接从关系数据库中获取底层业务问题图表的主流方法，它可以自动发现并利用跨表关系以及关联表中的数据。RDL 方案能够自动从关系数据库中提取图表结构，从而让我们能够将时间序列预测视为一项图表学习任务。下文我们将以通过 RDL 获取的图表为例进行说明。然而，我们的图表预测技术并不局限于通过 RDL 获取的图表，还可以应用于需要针对图表节点子集进行时间序列预测的任意预测任务。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1uXjynGoWBFXTRmJtSxNPmGibYbrL7H48wRlnbWNKlLiaYdEkdkibSaDyQ/640?wx_fmt=png&from=appmsg)

**示例。**假设任务是预测产品表（黄色）中存储的所有产品的每日销售额。其他包含交易（蓝色）、客户（绿色）、产品营销（红色）的表可以提供额外的信号，帮助解决该任务。使用 RDL 方案，我们可以自动将关系表转换为具有节点特征的图。然后，任务是通过图机器学习对产品节点子集进行预测。

**符号。**我们将图形预测任务的输入表示为图形 G \=（V ，E）带有节点集V和边集E。此外，图节点可以用任意节点特征进行注释 X∈R∣ V ∣ × d_例如_，编码的行特征。

核心预测框架
------

我们制定单个时间序列的核心预测框架为

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1ib23A0kBLseHkFjCkUdjX2pyohyhllJuJIKcAmEdfI4yKiciadu8mbSEA/640?wx_fmt=png&from=appmsg)

其中函数f预测或生成下一个时间序列值 xt 给定一组条件信号ρ(t)，ze，Pe， 和c。 函数f，由多层感知器（MLP）建模，在调节信号有如下具体用途。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1icBzCLgplEGosQE3navviaAquoaRiaC0kiaws4sdbFASnMTnHyZ8hibP1Hg/640?wx_fmt=png&from=appmsg)

**架构概览。**图中展示了一个实体的数据流。 预测头整合了来自图表、过去时间序列、时间频率编码和日历特征的信息。虽然整个实体的过去时间序列和图表编码是给定的，但时间编码和日历特征对于每个未来预测都是独立的。

**日期时间编码**。为了向模型提供有关当前日期、当前时间、星期几、月份_等_信息，频率编码 ρ(t) 为模型提供了多个日期时间值。日期时间编码能够正确地模拟季节性影响。

**日历编码**. 嵌入c表示日历表中给出的指标。这些指标可以是特定节假日或其他特殊时间的指标，这些指标可能与模型相关。我们发现，提供此类信息可以明确提高模型捕捉特定特征的罕见异常日的能力。_嵌入_c由一维 CNN 处理，然后输入到ff让模型能够看到相邻日历信息的窗口。

**图实体编码。**嵌入ze 对实体周围的子图进行编码ee根据 RDL 公式，通过时间子图采样获得。在邻居采样之后，可以使用 Graph Transformer 或 Graph Neural Network 在G和X如下文专门章节所述。实体子图条件允许模型考虑关系数据中出现的丰富信号。

**过去的序列编码。**自回归信号对于任何预测模型都很重要。因此，过去的时间序列xe\=(xe1，。。。，xen)对于实体e被编码到嵌入中Pe使用序列编码器（_例如_Transformer）并将其提供给模型。过去的序列编码使模型能够对时间序列中的当前趋势做出反应。我们将在下面的专门章节中描述过去的编码器。

### 通过图变换器进行图编码

预测主管ff取决于节点嵌入ze对于每个实体e分别。时间邻域采样器可用于获取子图具有以下特点，从而将该方法扩展到现实世界的图。如果存在时间图（例如在 RDL 上下文中），则子图将被采样，以仅包含时间戳小于当前时间的节点t，防止给定图中未来信息的数据泄露。然后可以使用 Graph Transformer 对子图进行编码：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1icjbu2nBXGicV2G3ICiagu5bDECkPYX3Axgneq5mibNIyyhKTY7Nccic3nA/640?wx_fmt=png&from=appmsg)

图变换器采用给定图的图位置编码Ge，允许序列 Transformer 架构处理和理解单个节点特征背后的图结构Xe。有关 Graph Transformers 的深入讨论，请查看我们的Graph Transformer 博客文章(https://kumo.ai/research/introduction-to-graph-transformers/)。

### 过去序列编码器

过去嵌入 Pe 是功能的另一个重要条件ff自回归模型已被证明在预测任务中表现良好，它能够延续近期观察到的过去值的当前趋势。为此，我们对过去的序列进行编码xe\=（xe1，... ，xen)对于每个实体e使用过去的编码网络：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1FtYhI6bPMgwsicgCDcaVI53xaSX0bYFdiaKysK59MWN34GvsIRxy2oMw/640?wx_fmt=png&from=appmsg)

理论上，任何序列编码器都可以使用，例如 Transformer、卷积神经网络 (CNN) 或简单的多层感知器 (MLP)。我们发现，在时间维度上执行卷积的一维 CNN 在效率和准确率之间实现了良好的平衡。

### 训练

上述预测框架提供了一个深度学习架构，可以在现有的图上以端到端的方式进行训练，每个实体都有时间序列。简单来说，我们可以采样一个特定的时间n，对时间戳早于的样本子图进行时间采样n并训练网络预测未来时间的值t\>n通过最小化与真实时间序列值的 MSE 损失x^et：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1QQ9rHXwOib2kM9Fogp2ibj8klbgcBV14nU5tNIgQsSA6zNCl7hv3jOUQ/640?wx_fmt=png&from=appmsg)

回归与生成预测
-------

时间序列预测本质上是一项概率任务，因为从输入信号/特征到未来值的映射存在模糊性。因此，考虑一个比上述更高级的框架是合理的，在该框架中，我们对随机变量而非函数的分布进行建模：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1hLFTldXLUXlzY0Y1YTFFc3Xg5BA0oyI1kMNEyOePP8micwagGRMUugg/640?wx_fmt=png&from=appmsg)

这里假设未来值遵循某种条件分布，我们可以从中获得最可能的值或通过采样进行概率推断。

**通过回归进行预测。**在上述框架中，函数ff采用多层感知器 (MLP) 进行简单建模，并训练回归值 xt 通过最小化均方误差。该范式能够以有效的方式提供良好的预测。然而，基于均方误差的简单回归隐含地假设p （⋅∣ρ （t ），c ,ze，Pe)服从高斯分布，并训练模型预测该高斯分布的均值，这是给定框架的概念限制。结果导致上述朴素回归模型容易出现均值崩溃，可能会平滑高频预测，尤其是在实际分布远离高斯分布（_例如_多峰分布）的情况下。

过去，预测研究提出了一些替代方案，_例如_，优化给定参数化分布的样本的负对数似然，其中分布参数由模型预测。这种方法可以预测完整的分布，而不是单个点估计，并提供额外的输出，例如分位数带作为不确定性的度量。通常，这种方法用于对高斯分布或离散预测的替代方法（例如负二项分布）进行建模。然而，仍然存在一个关键的限制：给定的时间序列数据首先需要遵循参数化分布，并且需要先验地假设该分布。

**生成预测。**本文，我们基于连续生成模型的最新研究，探索一种替代的概率推理公式，具体来说，是条件扩散模型。我们不再使用简单的回归 MLP，而是使用f，我们使用一个扩散头，它以上述嵌入为条件，迭代地对随机初始化的未来时间序列进行去噪。

通过 CNN 建模的扩散头，采用上述条件ρ （t ），ze， Pe ，c 并迭代地对噪声时间序列进行去噪。在训练过程中，我们遵循去噪扩散概率模型 (DDPM) 的常见做法，该模型经过 1000 步的训练，将噪声添加到未来的时间序列中，并训练模型预测添加的噪声。在推理过程中，我们从高斯分布随机初始化的时间序列开始，并迭代地对其进行去噪，直到获得符合模型分布的样本。

以这种方式对时间序列预测任务进行建模可以实现一些有趣的特性。首先，经过训练的模型允许从p （⋅∣ρ （t ），c ,ze，Pe)不做任何形式的假设页页我们可以进行多次采样，并通过提取众数或提供分位数带，凭经验获得统计数据。我们可以获得经验均值和方差，这又需要对分布类型做出假设。然而，我们也可以通过经验提取众数或提供分位数带。

预测结果
----

接下来，我们将针对预测未来单个门店客流量的任务提供一些示例预测。我们观察到，生成模型能够预测更高频率的细节，并且对罕见事件的反应比预测基线模型更好。不过，在定量比较中，两者的表现同样出色。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T16yc2cVxPJyjFLKt1aia5RyELfO2oELRvzrvqESLkxTwEUceg2icjHv1A/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1QNaY9ktibZ5RZGWNA8P8bgzYFrcaWgsRjf3TfepEohiczb5Lree14ttw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1E0N0mGaqPQKibpRkhXEvWaO9bSwSKoQrNoicpmSoBDiciaOmwALNicWJrQg/640?wx_fmt=png&from=appmsg)

**生成预测比较。**我们比较了预测任务中三个实体的预测性和生成性预测结果，其中我们的模型每天对未来 90 天进行一次预测。虽然从量化角度来看，两个模型的表现相似，但生成性预测的均值崩溃更少，并且能够更好地捕捉一些高频细节。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1iaszfmicaQ3CJOQcULx42jhqAibjYljSU926iaXnq84R7cy2kick1QJlicicw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJljnbMl5fUV0q5ej90D8T1awLNACCFYZccHA9RtscVmEYicGNLdnRcwibnmzBPMgdnW4uHNgSEciaPw/640?wx_fmt=png&from=appmsg)

**与 Facebook Prophet 的比较。**我们将我们的预测结果与 Facebook Prophet 的预测结果进行比较。虽然 Prophet 也能准确捕捉趋势和季节性，但它表现出略大的差异和更明显的均值崩溃行为。

结论
--

时间序列预测一直是机器学习中一项重要的任务，并将继续在多个不同的应用中发挥作用。在这篇博文中，我们描述了如何设计一个端到端的图结构预测流程，该流程基于图节点的子集执行预测，同时使用来自整个图的输入信号（_例如_，将数据库中多个表的数据组合起来）。我们还讨论了点预测和使用生成公式的概率预测之间的区别，我们认为这将是未来值得研究的一个有趣领域。

Jan Eric Lenssen, Matthias Fey