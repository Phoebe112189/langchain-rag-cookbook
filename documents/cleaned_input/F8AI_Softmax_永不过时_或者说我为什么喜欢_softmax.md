---
eid: 369f3456c009
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlGjWSVMAOThaV0tq44Fhox2I2KIyUL7O4BQ4QHTx2ARUh0zic6cPFDAW8pNGRXIgtED1Z5aJLOvg/0?wx_fmt=jpeg)

Softmax 永不过时，或者说我为什么喜欢 softmax
==============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我在 2015 年秋季教授了我的第一门全学期课程《分布式表示的自然语言处理》（哇，十年前！），你可以在 https://arxiv.org/abs/1511.07916 找到这门课程的讲义。

在一次讲座中，当时在纽约大学教授机器学习的David Rosenberg问我，为什么我们要使用 softmax，以及这是否是将非规范化实数值转换为分类分布的唯一方法。他完全是出于好心才来听我的课。就在我向全班介绍了 softmax 之后，他告诉我，softmax 只是_一种_将实数向量转换为满足 (1) 非负性和 (2) 规范化的方法......遗憾的是，我完全陷入了困境，胡言乱语了一会儿，然后继续前进。

虽然我无法当场给出答案（你得对年轻 10 岁的我宽容一点；这是我的第一门完整课程，），但我们喜欢 softmax 的原因有很多。我经常提起的第一个原因是最大熵原理，这也是我这学期在《机器学习》上向学生介绍 softmax 的原因。简单地说，我们可以通过最大化预期负能量和香农熵的加权和来推导出 softmax。后者（熵）对应于最大熵原理。这非常好，并且可以扩展到处理不同的归纳偏差，例如稀疏性（查看Andre Martins和Ramon Astudillo的这项精美作品https://arxiv.org/abs/1602.02068，以及 Andre 在这次精彩演讲中总结的广泛后续研究；https://andre-martins.github.io/docs/taln2021.pdf）

第二个原因，也是我最喜欢的，是我们从 softmax 获得的学习信号非常直观且易于解释。log softmax 相对于每个输入实值的偏导数可以写成

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoaGlPQR87wyQBKhen4E0IaILms7IIMPib09OVYMGyzD5kYR244wRiaICg/640?wx_fmt=png&from=appmsg)

在哪里 i 是目标类别。

为什么这是直观且易于解释的？这个梯度表明，使用 softmax 定义的分类分布应该逐渐匹配极端分类分布，其中整个概率质量集中在目标类上（正确答案）。当它越来越接近这个极端分布时，即单纯形的顶点之一，梯度范数会缩小并最终收敛到零。我们可以从下面的图中轻松看到这一点。随着学习的进展，梯度范数会收缩至 0。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoV6IQcduUtlwgnfYDCcRHZGGPLPBS9VLiboX5XwIrlYHabeMP6ic2kPJw/640?wx_fmt=png&from=appmsg)

对于目标类（蓝色）和非目标类（橙色），log-softmax 相对于 softmax 输入的偏导数。是不是很漂亮？

在过去的几天里，arXiv 上发表了一篇论文，声称在训练神经网络方面，所谓的谐波公式比 softmax 更好。\*当我注意到他们“_对 MLP 模型进行了 7000 个 epoch 的训练，对 Transformer 进行了 10000 个 epoch 的训练”时，我几乎停止阅读这篇论文。对于所有四个模型，我们使用了 AdamW 优化器，学习率为 2×10 −3，权重衰减为 10 −2，对嵌入进行 L2 正则化，强度为 0.01。_ ”实际上，选择任意超参数配置并实证比较不同的学习算法是不可能的。

无论如何，我离题了。我没有继续阅读这篇论文，只是想看看这个谐波公式是什么。结果是

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44Fhorkbyg9JLyickCqwsJ10xbMMXDuQjjeL7WNY5ibcH8sWzqqM2FNicIy8Jw/640?wx_fmt=png&from=appmsg)

在哪里 n≥1是一个超参数。这正是 David Rosenberg 近 10 年前问我的问题；“_为什么不使用平方而是指数？_ ”（根据我的记忆转述）

不用多想，很容易看出这个公式对于基于梯度的优化并不友好。让我们看一下对数谐波的偏导数，类似于上面的对数softmax的偏导数，

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoD8ggU4R3hsIy2yPQSiamjbNWNOXHMichF2CS3ic9oszK30lkibzCrUWQBg/640?wx_fmt=png&from=appmsg)

与之前一样，让我们分别考虑目标类别和非目标类别。首先是目标类别：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhopiaF6m7vH90EjUCDRTtWgHrk8bEf5LljLxPLdS1qicyDEIA8szzFYyWw/640?wx_fmt=png&from=appmsg)

在哪里 q(ai) 是概率 i 在谐波公式下，导数的方向（符号）完全由 ai，并且指向相反的方向。也就是说，它总是驱动 ai 朝向 0。

脱靶类别则相反：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhosvfFibAQXiaDGrJJXDmFFSuBAa9LUxuMXZyfG4kpINpibRoQniclDFqe4w/640?wx_fmt=png&from=appmsg)

取决于原点的哪一侧 ai 也就是说，它被推向负面极端（要么∞或者−∞）在原点处有一个退化，因为这个决定（是否去∞或者−∞) 无法自行破坏。

有两件事让我感到有些不舒服。首先，目标类的最小值是奇异的，因为它可能会振荡，不像上面的softmax。其次，偏离目标logit的导数的幅度在原点附近非常大（事实上，它会发散），并且当它偏离原点时会迅速收敛到0。事实上，幅度实际上已经为零了−1和1，除非非常仔细地初始化，否则不会有太多的学习信号（即消失梯度）。早期的一大步（当|ak|≈0）将立即导致学习信号为零。这些观察结果总结在下图中：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoicIRMaY6Ky2jaSFFlun69GicG5lokicklqPSpW2hhpXADeZWvm35x9YRg/640?wx_fmt=png&from=appmsg)

目标类（蓝色）和非目标类（橙色）的对数谐波相对于谐波输入的偏导数。对于目标类，我们看到最小值恰好为 0。对于非目标类，导数幅度实际上取两个极值；∞或者0. 忽略原点处的垂直橙色线，因为它只是我的绘图代码中的产物。相当可怕！

为什么它在原点会表现出如此极端的行为？这是因为绝对函数的对称性，|ak|. 减少或增加都是完全可以的 ak 使与...相关的概率 k 减少。增加概率的唯一方法是 ak 接近 0 从原点的_任一侧。这样的对称性使学习非常具有挑战性。_

但是……这真的很重要吗？正如我上周在课上告诉学生们的那样，学习不是优化，也许只要我们能够通过迭代优化一次取得一点进展，这真的不重要。特别是有了反向模式自动微分、Adam 等强大的工具，我们可能不必太担心损失的梯度。

无论如何，为了结束这篇文章，我不得不想知道是否有任何方法可以挽救这种方法。我能想到的一种方法是引入边距 m， 例如

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlGjWSVMAOThaV0tq44FhoqLNHs1GvBxDXmX1icCdjAIaiazrDt0wTphDjACUkuzbBiaAr7eyEAdTVg/640?wx_fmt=png&from=appmsg)

并开始听起来像Yann LeCun。也许另一种方式就是干脆放弃，享受周五晚上在办公室的欢乐时光饮品。

kyunghyuncho