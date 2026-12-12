---
eid: dcaa76b72580
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6Vd2SEMASDpH1DMwpPiaLpRQpKgiaoq4ibuSuLPwv9T4QuDGCsDFdyl7hA/0?wx_fmt=jpeg)

理解 LLM 中的注意力机制
==============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6OvicNRz0Wx6CmZdHKmlJcdYU9UN9q7MwNjl9QMLCaX7H0Tos3LvZ72Q/640?wx_fmt=png&from=appmsg)

有许多优秀的 AI论文和教程解释了大型语言模型中的注意力模式。但这种本质上简单的模式经常被实现细节和优化所掩盖。在这篇文章中，我将尝试切中要点。

简而言之，注意力机制试图理解一个词（更准确地说，一个标记）的含义。这在原则上应该很容易：我们可以在字典中查找。例如，“triskaidekaphobia”这个词的意思是“对数字十三的极端迷信”。很简单。但请考虑这个问题：“查字典”这句话中的“it”是什么意思_？_你可以在字典中查找“it”这个词，但这没有多大帮助。更多的时候，我们会根据上下文猜测单词的含义，有时还会根据整个对话来猜测。

注意力机制是一种训练语言模型的方法，使其能够从上下文中推断出单词的含义。 

第一步是将单词（token）粗略地编码为多维向量。GPT-3 有 12,288 个维度。这是一个巨大的语义空间。这意味着您可以通过将单词在数千个不同的方向上以不同的量（通常是 32 位浮点数）微调来调整单词的含义。这种“微调”就像给单词添加小脚注，解释它在特定情况下的确切含义。 

（注意：在实践中，处理如此巨大的向量成本过高，因此它们被分成多个注意力头并并行处理。例如，GPT-3 有 96 个注意力头，每个注意力头在 128 维向量空间内工作。）

我们将输入词_嵌入_为 12,288 维向量![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)，将![否](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx657o7mEyxgJaNPvw6MldpbicwIdnesiaosKTRAwrd9ggT1PoH2fzS3ibew/640?wx_fmt=png&from=appmsg)上下文词嵌入为 12,288 维向量![\vec E_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6HDicOf9ibMK8VmwXZNbzuujfIjWs5ZRvh3ibOKW7xiaVVd5G2KGDQ4nRKQ/640?wx_fmt=png&from=appmsg)（![i = 1..N](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6lR4IuUg7AgNJbptTc38AS9o1rYq5pTXA4mYJ17FwJcZm5RNoVdg6og/640?wx_fmt=png&from=appmsg)对于 GPT-3，为![数据=2048](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6xicojLeyscHEukKxnARJxkv4a9IMR2evSqVicqVPHXiaTr9YYTlZCZAjA/640?wx_fmt=png&from=appmsg)token）。最初，从单词到嵌入的映射是纯随机的，但随着训练的进行，它会逐渐使用反向传播进行完善。

（注意：在大多数描述中，您会看到一整批单词同时开始嵌入，并且上下文通常与同一批单词相同 - 但这只是一种优化。）

目标是![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)通过添加![\Delta \vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6ZaSfcks68kvGice8PWAiaH5e9qrqwj7vOUCYmAkLJPRuqF8kbumJzIQg/640?wx_fmt=png&from=appmsg)从上下文中得出的小增量来细化嵌入![\vec E_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6HDicOf9ibMK8VmwXZNbzuujfIjWs5ZRvh3ibOKW7xiaVVd5G2KGDQ4nRKQ/640?wx_fmt=png&from=appmsg)。

这通常被描述为 ![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)_查询_上下文的向量，以及响应该查询的上下文。

首先，我们将一个巨大的可训练的 12,288 x 12,288 矩阵应用于![韋斯特](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6dUEjGT1ZDDn5nlhIG8jmqgxTDoBI0iaXY0oeKPV9spleOYwvIfwXNBQ/640?wx_fmt=png&from=appmsg)嵌入![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)，以获得_查询向量_：

![\vec Q = W_Q \vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6IOEkpdFicicHPVmLHk1QuN0SMlsic3a8BOHKzEXWLhj4qO4mDXREt490w/640?wx_fmt=png&from=appmsg)

你可能会想到![\vec Q](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6KVDk6HTSHbaPuwY4kEicial2qYtZwxIlCvH1D4rhVoNib6UszeJ6kPlAg/640?wx_fmt=png&from=appmsg)这样一个问题：“相对于宇宙，我是谁？”矩阵中的条目![韋斯特](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6dUEjGT1ZDDn5nlhIG8jmqgxTDoBI0iaXY0oeKPV9spleOYwvIfwXNBQ/640?wx_fmt=png&from=appmsg)是通过运行通常的反向传播学习到的_权重。_

然后，我们将另一个可训练矩阵应用于上下文的![韋克](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6Ncj9unkLJM54MVRdr9HAayCZqLSciarv2Picuicib4Aa0FibWMtLpEMiaVzg/640?wx_fmt=png&from=appmsg)每个向量![\vec E_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6HDicOf9ibMK8VmwXZNbzuujfIjWs5ZRvh3ibOKW7xiaVVd5G2KGDQ4nRKQ/640?wx_fmt=png&from=appmsg)，以获得一批_关键向量_：

![\vec K_i = W_K \vec E_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6Quj0jVuXzeMLnElzmlcyBLEibhvbUd6hytdDxHzuicsxiabWwTSYrUM5g/640?wx_fmt=png&from=appmsg)

您可以将其视为上下文第'个组成部分对各种问题的![\vec K_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6NymcmUTQ1xu84PJnwrk2mF1wnLxgOv9tpulfcefFNx7k9ASEyOrDmA/640?wx_fmt=png&from=appmsg)可能回应。![我](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6EphpqYV3icVJOrm8jRvX959QYvt5wHMEtJMZTxlnWW15ib6oCLUPL6cQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx676bVOPJgTLFGDe9CwlKn2RTLeI2VHBeJ5AbVnibnqUEMjEExpicKhdhw/640?wx_fmt=png&from=appmsg)

下一步至关重要：我们计算上下文中每个元素与单词的相关程度。换句话说，我们将_注意力_集中在上下文中的特定元素上。我们通过取![否](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx657o7mEyxgJaNPvw6MldpbicwIdnesiaosKTRAwrd9ggT1PoH2fzS3ibew/640?wx_fmt=png&from=appmsg)标量积来实现这一点![\vec K_i \cdot \vec Q](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6ofGicjMaW2zHl5bIW5KUoeIQ10SpmkFbhQzKPKS5HHQV6q8vaDulgBQ/640?wx_fmt=png&from=appmsg)。

标量积可以变化很大。较大的正数表示![我](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6EphpqYV3icVJOrm8jRvX959QYvt5wHMEtJMZTxlnWW15ib6oCLUPL6cQ/640?wx_fmt=png&from=appmsg)上下文的第 ' 个元素与 的含义高度相关![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)。另一方面，较大的负数表示它几乎没有贡献。

我们真正需要的是将这些数字标准化为 0（不相关）和 1（极其相关）之间的范围，并确保它们加起来都为 1。这通常使用_softmax_过程完成：我们首先![埃](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6tOxGibL8iajZom6BSSNxX0pjfy1NXeoJeHG8dfu80udabbE6maMlENfw/640?wx_fmt=png&from=appmsg)对给定数字进行幂运算，使结果为非负数：

![a_i = exp(\vec K_i \cdot \vec Q) 复制代码](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6IzFYDF8re2BTJrRdxAfMfXDtTLViblXLtjMh7LQ7b7xw2q4r3IZcp3Q/640?wx_fmt=png&from=appmsg)

然后我们将其除以总和，以使其标准化：

![A_i = \dfrac {a_i}{ \sum_{i = 1}^N a_i}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6SdgiaEicJU2bYFzTJK0J663JLFBDh4iaebicZibU6GtEgjYPmr31z8Zw78Q/640?wx_fmt=png&from=appmsg)

这些是我们的_注意力权重_。（注意：为了提高效率，在执行 softmax 之前，我们将所有数字除以向量空间维度的平方根![\sqrt{d_k}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6vQHxyoexeF9rHtMRR1yoWHgwSnhibiaxLkA0VT8JDaicDPBxL3hGSQcLg/640?wx_fmt=png&from=appmsg)。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6jpHib4eqfKG2ssAibwaJyC1b8ko9TJEmR6yP3WSrnh9exZY87vchuwlQ/640?wx_fmt=png&from=appmsg)

注意力权重告诉我们上下文中的每个元素对 的含义有_多大_![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)贡献，但我们仍然不知道它贡献了_什么_。我们通过将上下文的每个元素乘以另一个可训练矩阵 来解决这个问题。![韓文](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6p8lzh2ge3Sgs5VuNkIUBWKXtVMHLqnD6gKpzibGOEpWdVBsFOMhHohA/640?wx_fmt=png&from=appmsg)结果是一批_值向量_ ![\vec V_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6wuD4WIzkw69RMbZnvN7PXUbRLvicibwSb8bdIibiacMgiaO3zrk1meSOTkw/640?wx_fmt=png&from=appmsg)：

![\vec V_i = W_V \vec E_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx68Kzexibk1ic7dicaCA36rzp6WQwpUibic1SwZZL2rIXNL5QLvJDZzybBTzQ/640?wx_fmt=png&from=appmsg)

现在，我们将所有这些贡献累加起来，并根据它们的注意力权重对它们进行加权![人工智能](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6tOriaWPs4SEOXqVemfMSaibaGJpB6W8wYxIvR77vlnacqBkanSnlAoDQ/640?wx_fmt=png&from=appmsg)。我们得到了原始嵌入的调整后的含义![\vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6TFYO0I3kzvuIEdW34fmT7ROvvc5sibNOoqmM1VEkH70xszbDrOGeW7Q/640?wx_fmt=png&from=appmsg)（此步骤称为_残差连接_）：

![\vec E' = \vec E + \sum_{i = 1}^N A_i \vec V_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6673Pq8ltOZuelHyrFw576A6veDod89F0yC4JlOWaJrr7Hd1sPj4F2g/640?wx_fmt=png&from=appmsg)

结果![\vec E'](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6EGjKJBvRIzfMKGibLQl3S0OVSfs5ibYM6t4pP2vlgxU1GlQiasFf5U25Q/640?wx_fmt=png&from=appmsg)融合了从更大背景中获得的附加信息。它更接近实际含义。例如，“it”这个词将被推向它所代表的名词。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6tibaD3h9wDtX9YZmxPib7pGEIKibEic6uDcjv49W22dbFcSTjsDA3FH0Gg/640?wx_fmt=png&from=appmsg)

这基本上就是注意力系统的基本模块。剩下的只是优化和组合。

一次处理整个标记_窗口（GPT-3 为 2048 个标记）可实现一项重大优化。具体而言，在__自注意力_模式中，我们对输入和上下文使用同一批标记。但一般而言，上下文可以与输入不同。例如，它可以是另一种语言的句子。

另一个优化是将所有三个向量 、 和 划分到![\vec Q](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6KVDk6HTSHbaPuwY4kEicial2qYtZwxIlCvH1D4rhVoNib6UszeJ6kPlAg/640?wx_fmt=png&from=appmsg)注意力![\vec K_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6NymcmUTQ1xu84PJnwrk2mF1wnLxgOv9tpulfcefFNx7k9ASEyOrDmA/640?wx_fmt=png&from=appmsg)头_之间_![\vec V_i](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6wuD4WIzkw69RMbZnvN7PXUbRLvicibwSb8bdIibiacMgiaO3zrk1meSOTkw/640?wx_fmt=png&from=appmsg)。每个注意力头都在向量空间的一个较小子空间内运行。对于 GPT-3，这些子空间是 128 维。注意力头产生较小维度的增量 ，它们被连接成更大的向量，然后通过残差连接添加到原始嵌入中。![\Delta \vec E](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIYrhHlq2t0BMU0hmIsXLx6ZaSfcks68kvGice8PWAiaH5e9qrqwj7vOUCYmAkLJPRuqF8kbumJzIQg/640?wx_fmt=png&from=appmsg)

在 GPT-3 中，每个多头注意力模块后面都有一个多层感知器 (MLP)，这种转换重复 96 次。LLM 中的大多数步骤只是线性代数；除了 softmax 和 MLP 中的激活函数是非线性的。

所有这些工作只是为了产生句子中的下一个单词。