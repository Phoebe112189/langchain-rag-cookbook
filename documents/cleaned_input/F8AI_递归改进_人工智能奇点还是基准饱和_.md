---
eid: 6bdcefcd5f1d
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ60UqCPBakjyWWMKR4wTVtpEZhN7BdsoRPF3TuxWLokiaaEicJmsPGnKO4bIaia10CwtMSfMSDv9GrQ/0?wx_fmt=jpeg)

递归改进：人工智能奇点还是基准饱和？
==================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ60UqCPBakjyWWMKR4wTVtXphZ7M4WJONIzkPBmf5u0ESMHiczf0xNke61spWcOmVMY4nib2KO6BxA/640?wx_fmt=png&from=appmsg)

一篇引人入胜的新论文（https://arxiv.org/abs/2502.01612）表明，LLM 可以递归地自我改进。它们可以用自己的旧版本进行训练，并不断进步。这让我立刻想到，“就是这样，这就是人工智能奇点”，那一刻人工智能能够永远自主地自我改进，成为...... _（好吧，这句话可以有很多种结尾）_

即兴地，我不认为这是奇点，但如果这个想法成功了，那么它看起来会很像奇点。稍后会详细介绍。

自我完善
====

这个想法是：

1.  从**基线**模型开始
2.  使用它来生成**问题**和答案
3.  使用_多数投票_来**过滤**掉不好的答案或低质量的问题
4.  在新语料库上进行训练
5.  转到 2

是的，它将永远存在。

这是一个例子，将数字相乘，并且数字逐渐变大。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ60UqCPBakjyWWMKR4wTVtrOV0P6WrWE3VEMdhj3Iff732blaZpaleWUOZRhAEia6JUsfhmtmCSEQ/640?wx_fmt=png&from=appmsg)

黄线（第 1 轮）表示基本性能。顶部紫线（第 10 轮）是在盲目训练后**没有过滤的结果**。第 10 轮的悬崖就是模型崩溃的样子。他们称之为_错误雪崩_。

但性能不会立即下降，它会在下降之前保持几轮完美状态。这是关键的见解。如果你生成的问题稍微**困难一些**，那么你就可以轻松过滤并继续提高性能。

当单个 LLM 评估正确性时，出错的概率会相当高。但是通过多数投票，随着投票者的增加，这种概率会降至零。在某种程度上，它足够低，使其成为一种具有**成本效益的**策略。

_（不，他们没有明确说明需要多少选民）_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ60UqCPBakjyWWMKR4wTVtQiaELYBOTVVpac3fdvV6lV92pBIS8yZU6uYRlSUsM4veCB4xZrd9SRw/640?wx_fmt=png&from=appmsg)

限制
==

好吧，这有什么不能做的呢？

问题必须具有**渐进**性。例如，它们将数字相乘，或调整迷宫路径以使其_稍微_复杂一些。如果你不能将问题分解，它们可能就无法解决这个问题。

此外，问题必须有明确的答案。或者至少，投票者应该能够**明确地**对答案的正确性进行投票。

所以这可能不适用于创意写作，因为故事并没有明确的对错。即使有对错之分，让故事稍微复杂_一点_也不容易。

另一个不容忽视的问题—— **成本**。回想一下，R1竭尽全力避免在 RL 训练期间使用外部 LLM，主要是为了控制成本。但也回想一下，公司正在扩展到超大规模数据中心。这笔成本肯定已被考虑在内。

基准饱和度
=====

据我所知，大多数基准测试都符合这些限制，因此**会饱和**。它们通常很清晰，而且毫无疑问是正确的，否则这些问题就不能用作基准。我的感觉是，它们通常是可分解的问题，可以稍微调整一下，使其变得更复杂。

如果这种递归改进成为现实，我想大多数基准测试很快就会饱和。饱和的基准测试和**没有基准测试**一样好。

这看起来会是一次疯狂的进步，但我不认为这是奇点。这篇论文根本没有谈到**突发行为**。事实上，它假设一种行为已经出现，以便引导这一过程。但一旦出现，这个过程就可以最大限度地发挥它的潜力。

看起来**代理**可能是寻找适合此模型的问题的好地方。问题在于如何快速创建基准。

我的直觉是，展望未来，我们将依靠**强化学习**(RL) 来强制行为的出现，然后使用某种形式的递归自我改进微调来最大限度地发挥这种行为。

今年的情况就更加疯狂了……