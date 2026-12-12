---
eid: d09d1d26f2a6
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:19'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlXKupy0CYye1rmqWBmuEFVlPzCibbpU9NSeIibz3XLTBWxicfciaTSP32Hw/0?wx_fmt=jpeg)

在数据受限的环境中，扩散优于自回归
=================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**TLDR**：

_如果计算受限，请使用自回归模型；如果数据受限，请使用扩散模型。_

动机

过去十年，人工智能的进步很大程度上得益于计算和数据的扩展。从 GPT-1 到 GPT-5 的秘诀似乎很简单：在更多数据上训练更大的模型，最终得到一个功能更强大的系统。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOllDw9ONpGiaNf83p6Ydkk5EfIJ2oDaYeDVQmT4EPAUtyGyJHDtnPysYg/640?wx_fmt=png&from=appmsg)

Chinchilla 论文 的缩放图

但一个核心问题仍然存在：从 GPT-6 到 GPT-N，这个方法还会继续有效吗？

许多分析师和研究人员认为答案是否定的。例如，Ilya Sutskever 在其 NeurIPS 2024 时间考验奖演讲中指出：“计算在增长——更好的算法、更好的硬件、更大的集群——但数据却没有增长。我们只有一个互联网，那就是人工智能的化石燃料。” 

人工智能预测者也表达了同样的担忧，他们更系统地分析了计算和数据的增长，并得出结论：计算的增长速度正在加速超过数据的增长速度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlLaCpgtic3zfrysdSicyCJ1cKC7h90DcWtT6ibYFneVrdtcurxmRaN39MQ/640?wx_fmt=png&from=appmsg)

Epoch AI的研究推断了互联网数据（数据存量）、数据集使用量（数据集规模预测）和计算量（以 Chinchilla 最优代币衡量）的增长率。到 2028 年左右，计算量将超过互联网上可用的训练数据总量，标志着数据受限时代的开始。我更新了该图，叠加了他们论文中的图 4 和图 5。

上图通过叠加 EpochAI分析的预测，展现了这种紧张关系。他们的研究推断了计算能力、数据集使用情况和互联网规模数据可用性的历史趋势。预测表明，到 2028 年左右，我们将进入数据受限的时代：可用的计算能力将远远超过可供使用的训练代币数量。

本文通过提出以下问题来应对这一挑战：**我们如何才能在更多计算资源和更少数据之间做出权衡？**我们的中心思想是重新审视现代生成模型的基础，并比较两种用于扩展人工智能的主流范式。

总体而言，有两类算法影响了人工智能的最新进展：

*   自回归模型，于 2019 年通过GPT-2论文在文本领域流行起来。

*   扩散模型，于 2020 年通过DDPM论文在视觉领域流行起来。

两者都旨在最大化联合似然，但它们在如何分解联合分布方面有着根本的不同。

视觉中的扩散和语言中的自回归的成功既激发了人们的兴奋，也引发了人们的困惑——尤其是当每个社区都开始尝试对方的范式时。

例如，语言界已经探索了文本上的传播：

D3PM通过随机掩码引入离散扩散，而Diffusion-LM则通过将 token 投影到嵌入中，然后再添加高斯噪声，从而实现连续扩散。此后，许多研究扩展了这一研究方向。

相反，视觉领域也尝试过对图像进行自回归建模。PARTI和DALLE等模型就是一个很好的例子，并取得了显著的成果。

这种交叉融合导致了机器人技术领域更大的不确定性，因为扩散方法和自回归方法都被广泛采用。为了说明这一点，OpenAI Deep Research 整理了一份涵盖这两种范式的机器人研究成果清单，突显了该领域缺乏共识。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlS5lpNhRial73yldmia2DIxSDDC2EqLgm1hxrTx97PzRmmowibBf2uQhwQ/640?wx_fmt=png&from=appmsg)

这种模糊性提出了一个基本问题：我们应该训练扩散模型还是自回归模型？

背景简介：

**自回归语言模型：**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlNxmDn6XZYibg3LSrI6u3I6USnOfX9yuP9OB3rh9ogqcnsunjhwvLib7A/640?wx_fmt=png&from=appmsg)

它们以从左到右的方式对数据分布进行建模

**扩散语言模型：**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlvTjsU3h0Tu6G4JBMJrxPjOgyhwic5gribeVZz7RYE5kZAFA4dXpEskfQ/640?wx_fmt=png&from=appmsg)

想要更详细地了解，并观看精彩的动画，请观看 Jia-Bin Huang 的这段视频 – https://www.youtube.com/watch?v=8BTOoc0yDVA

扩散语言模型的先前结果

自 2021 年以来，扩散语言模型引起了人们的极大兴趣，许多研究都致力于改进其设计和性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlmYpoicsD5GzhhVRj5LicokaGAicyEdSdZgLluGkjUiaGibUKsDsx1jZT8mw/640?wx_fmt=png&from=appmsg)

数据来源：Sahoo 等人的“简单有效的掩蔽扩散语言模型”

在上表中，我们重点介绍了一项热门研究的代表性成果。  
要点如下：

*   离散扩散在文本上的表现优于连续扩散。
*   自回归模型总体上仍然取得了最强的效果。

一些研究也探索了基于扩散的语言模型的缩放行为。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlHb0CVEdntibx8qAhJ8D5LtlibaEuia90CGN6dNQ3A7LoqtwjUGBu52V3g/640?wx_fmt=png&from=appmsg)

Nie 等人报告称，离散扩散 LLM 需要比自回归 LLM 多 16 倍的计算量才能达到相同的负对数似然值。在多模态领域也观察到了类似的结果——例如，UniDisc发现，对于相当的似然值，离散扩散需要比自回归多 12 倍的计算量。

然而，这些结果混淆了_数据_和_计算_，因为它们是在单轮训练中测量的。这引发了一个重要的疑问：扩散模型真的需要 16 倍以上的计算量吗？还是它们实际上需要 16 倍以上的_数据_？

在这项工作中，我们明确地将数据与计算分离。我们的目标是研究数据受限环境下的扩散模型和自回归模型。

我们的动机

为了理解为什么扩散的行为会有所不同，让我们重新审视它的训练目标。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlWf7icVnDSNb9JoJAn5jIexWhbcauw21zeTficn55ZRQicdEgKbaeiaeyEA/640?wx_fmt=png&from=appmsg)

在扩散训练中，标记会被随机掩蔽，模型会学习恢复它们。重要的是，从左到右的掩蔽是该框架中的一个_特例。_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOltwDP7t0G1k7rAt3lftv64MmMSf3Z4ndLaO1ukM8oewTADHU08Fibx4w/640?wx_fmt=png&from=appmsg)

**从这个角度来看，扩散可以理解为自回归训练的一种隐式数据增强**形式。该模型不仅能从从左到右的序列中学习，还能从许多其他掩蔽策略中受益。

如果扩散本质上是数据增强，那么当训练受到数据瓶颈时，它的好处应该最为明显。

这种观点解释了为什么先前的研究报告的扩散结果较弱：它们主要在数据丰富的单周期环境中进行评估。相比之下，我们的研究侧重于数据有限且可以更有效地权衡计算能力的场景。

我们的实验

在本研究中，我们训练了数百个模型，这些模型的模型规模、数据量和训练周期数跨越了多个数量级，以拟合数据受限环境下扩散模型的缩放规律。以下总结了一些主要发现。

发现 #1:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlVPqqPRfEhcg0PwzlSMrgbLWAzhcasOp7LkfVOsibiaUq3cmIkzHib1ibWQ/640?wx_fmt=png&from=appmsg)

当训练计算量足够大（即训练次数和参数更多）时，扩散模型的表现优于自回归模型。在不同的独特数据尺度上，我们观察到：

*   在低计算量的情况下，自回归模型获胜。

*   经过一定量的计算后，性能匹配——我们称之为关键计算点。

*   除此之外，扩散不断改善，而自回归则停滞或过度拟合。

图中的每个点都表示一个训练至收敛的模型。x 轴表示该点的总训练 FLOP，y 轴表示该模型系列在该训练计算预算下实现的最佳验证损失。

发现 #2：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlHDGiaA1zUwYX3zrU06j4qX9qXfSIrnu2XwUtQgCyTKnQFNXzeynMJJQ/640?wx_fmt=png&from=appmsg)

自回归模型很快就会出现过拟合，而扩散模型即使在 10 倍迭代次数之后也未出现过拟合的迹象。上图表明，增加计算量最终有利于扩散。但计算量的扩展可以通过两种方式实现：(i) 增加模型规模 (ii) 增加迭代次数。下图中，我们将这两个坐标轴分开。

彩色星号标记了 1 个 epoch 点，此时自回归模型的表现优于扩散模型。星号 (★) 表示每个模型取得的最佳损失函数。

*   自回归在中间达到最佳效果，然后过度拟合。

*   扩散不断改善并在最右边达到最佳损失。

扩散不仅可以从更多的训练中受益，而且它还能实现比自回归更好的最终损失（3.51 对 3.71）。

  

发现 #3:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlPSDDBQu8r5u0DicryNHVx4gHQO9VnuVXc4GY4iaXmZuc39PIj7vjbmGw/640?wx_fmt=png&from=appmsg)

扩散模型对数据重复的稳健性明显高于自回归 (AR) 模型。

我们展示了使用相同的总计算量但在唯一数据和时期数之间进行不同权衡的模型的训练曲线。

这里的“epoch”意味着多次重复使用较小的数据子集（例如，4 Ep 表示使用 25% 唯一数据的 4 个 epoch，2 Ep 表示使用 50% 唯一数据的 2 个 epoch，等等）。

*   随着重复次数的增加，AR 模型开始过度拟合——它们的验证损失会恶化，并且在更高的时期数下会出现显著的分歧。

*   扩散模型在所有重复级别上保持稳定，即使在 100 个时期也没有出现过度拟合或发散的迹象。

发现 #4:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlIfsJL8chicrNBePtBpJWiauRWN6iat80Wibg9M6nJNFB72VpOZdfLibuGYQ/640?wx_fmt=png&from=appmsg)

扩散模型表现出更高的数据重用半衰期（R\_D\*）——即重复数据的回报开始显著减少的时期数。

我们采用了 Muennighoff 等人在其优秀的NeurIPS 论文中提出的数据约束缩放框架来拟合扩散模型的缩放规律。Muennighoff 等人发现自回归模型的 R\_D\* 约为 15，而我们发现扩散模型的 R\_D\* 值明显更高，约为 500，这凸显了扩散模型能够从更多数据重复中获益。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlMp0STkKcfEAib6C1Y0FIG61ZxNqA7zuNjjYDTCtVUPBdshycgX8nmbw/640?wx_fmt=png&from=appmsg)

上图研究了重复情况下数据值的衰减率：左边显示扩散，中间显示 AR，右边显示两者的平均衰减率。

图中点代表经验结果（颜色越深，FLOP 越高；颜色越浅，  
FLOP 越低；每条线代表固定计算量）。我们发现拟合曲线（以线表示）与经验点高度吻合，表明我们的缩放定律具有代表性。对于扩散模型，重复数据的价值衰减率较低，这反映了其对重复数据具有更高的鲁棒性。在本实验中，100% 的数据比例表示使用 100% 的唯一数据训练 1 个 epoch，而 50% 表示仅使用 50% 的唯一数据训练 2 个 epoch，以此类推。

发现 #5:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlkIcjMkia33Fg0EK2wvDCGObsvpazKXfIjLy2SOeYYEXpYLMmxNiaj7xA/640?wx_fmt=png&from=appmsg)

Muennighoff 等人表明，重复数据集最多 4 个时期几乎与使用自回归模型的新数据一样有效。

相比之下，我们发现扩散模型可以在重复数据上进行长达 100 个时期的训练，而重复数据的有效性几乎与新鲜数据一样。

  

发现 #6:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOllVtTMCdoHZ3zPVnLW0NH24P4sNuPxJO6vsArOibxibwc0zBGEicuELcRQ/640?wx_fmt=png&from=appmsg)

扩散算法要超越增强现实算法所需的计算量遵循可预测的幂律。上文中，我们将关键计算阈值定义为在给定特定数据集大小的情况下，扩散算法与增强现实算法性能匹配所需的 FLOP 数量。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlverzYjWwaAsb7laUSU7VUsGuyYkpnEaro9xY0GJgeZJ7RxYnpFs6jQ/640?wx_fmt=png&from=appmsg)

我们发现，可以推导出该阈值的一个简单的闭式解析表达式，这使我们能够预测在给定任意特定数据规模的情况下，扩散何时会超过AR。图中展示了拟合曲线和经验临界阈值点，它们高度吻合。

发现 #7:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOlHDXkWZbAczIF8kITR3HIvWcW7QYkKe1FiaGhfuQw4ruc5R3slPiczR0A/640?wx_fmt=png&from=appmsg)

扩散模型的数据效率转化为更好的下游性能。

最后，我们评估了一系列语言理解任务中表现最佳的扩散和 AR 模型（在相同的数据预算下训练）。

在大多数基准测试中，扩散模型的表现优于 AR 模型，证实了扩散的较低验证损失转化为更好的下游性能。

发现 #8:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIchAl5QDlEkXAdWNeLViaOl9hTwGVWJBoGHZdCfTEeWSibDv2oQYNauAwYZkvNwRnrdMcJlWoHZSYQ/640?wx_fmt=png&from=appmsg)

接触不同的 token 顺序有助于解释扩散模型的数据效率。通过在增强现实 (AR) 训练中添加显式数据增强，我们发现扩散模型的优势源于其接触到多样化的 token 顺序。

如上图所示，增加 N 值可以持续降低验证损失并延缓过拟合。当 N = 16 时，AR 模型的 100 个 epoch 验证损失接近扩散模型的损失，这表明不同的排序确实是扩散模型数据效率的关键驱动因素。这些结果支持了我们的解释：扩散模型在低数据环境下的表现优于 AR 模型，因为它们隐式地在更丰富的条件预测任务分布上进行训练。

最后，该分析表明两种范式之间存在自然的连续性：通过掩蔽或重新排序来控制任务多样性——我们可以设计在计算效率（类似 AR）和数据效率（类似扩散）之间进行插值的混合模型。

更多实验和细节请参阅原始论文 – https://arxiv.org/abs/2507.15857

结论

随着高质量数据的可用性趋于稳定，提高数据效率对于扩展深度学习至关重要。本文表明，在数据受限的情况下——训练涉及在有限数据集上重复传递——掩蔽扩散模型的表现始终优于自回归 (AR) 模型。我们为扩散模型建立了新的缩放定律，揭示了它们从重复数据中提取价值的能力，远超 AR 模型。

这些结果挑战了“增强现实模型普遍优越”的传统观念，并凸显了当数据（而非计算）成为主要瓶颈时，扩散模型是一个极具吸引力的替代方案。展望未来，有效利用有限数据或将成为深度学习模型扩展的下一个前沿。尽管这些研究是在语言模型的背景下进行的，但我们相信这些发现应该适用于任何类型的序列建模数据，例如机器人或医疗保健领域。对于从业者来说，我们的建议很简单：**_如果计算能力受限，请使用自回归模型；如果数据能力受限，请使用扩散模型_**。

Mihir Prabhudesai