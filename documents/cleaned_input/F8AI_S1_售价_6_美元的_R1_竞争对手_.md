---
eid: 4beb5d411568
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- optical:CPO
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJaezgsERSfBLiafNcUn0RuzrGDDk1eaRmJrqvibD82v90OtgbdtmC3iaOjfyMkCujaTmuvRTnfMEA4g/0?wx_fmt=jpeg)

S1：售价 6 美元的 R1 竞争对手？
====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJaezgsERSfBLiafNcUn0Ruzz1fqtZe5iah9h3BVictZ4TFvoEfGwcEIibrIWOowobqnxiao96fgeCgSHQ/640?wx_fmt=png&from=appmsg)

  

周五发布的一篇新论文（https://arxiv.org/abs/2501.19393）在人工智能界引起了轰动，这并不是因为它描述的模型，而是因为它表明我们距离人工智能的一些重大突破还有多远。该模型略低于最先进的水平，但它可以在我的笔记本电脑上运行。更重要的是，它揭示了所有这些事情是如何运作的，而且并不**复杂**。

推理扩展：“等”我一下！
============

OpenAI 是第一个提出推理时间缩放定律的公司。基本上，如果 LLM 可以在回答之前“思考”更长时间，它就能获得更高的性能。但是，**你该怎么做呢？**你如何让它思考更长时间？

OpenAI 和 R1 有很酷的图表，展示了性能随平均思考时间的变化（来自 s1 论文）：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJaezgsERSfBLiafNcUn0RuzKbNaXo548CpoxH2icxibolHj1RMUT3hL3292icTP6geAARfSZd6s3KiaQA/640?wx_fmt=jpeg&from=appmsg)

但是他们**如何**控制 LLM 答复的长度？每个人都跳过了这部分，但 s1 向我们展示了细节，_这很有趣_。

_上下文：当 LLM 在推理时“思考”时，它会将其想法放入 XML 标签中`<think>`。`</think>`一旦它越过结束标签，模型就会被教导将语气转变为自信而权威的语气，以给出最终答案。_

在 s1 中，当 LLM 试图停止思考时`"</think>"`，他们会用 代替 来强迫它继续思考`"Wait"`。然后它会开始猜测并仔细检查答案。他们这样做是为了缩短或延长思考时间（缩短就是突然插入`"</think>"`）。

这真的很蠢，我喜欢它。感觉就像我会尝试的那种黑客行为。

因此，对于`o3-mini-low`，`o3-mini-high`他们很可能就是这么做的。他们可能训练了 3 个模型，每个模型的平均思考时间都不同（在训练期间测量）。最终，训练过程开始将该行为编码到模型权重中。

Entropix 合作
-----------

这个技巧太蠢了，你也可以在推理时使用它。我很后悔自己没能早点理解这一点，因为这就是 entropix 的全部内容，而且我写了很多关于 entropix 的文章。

在entropix中，他们查看 logits（和注意力）的熵和 varentropy 来改变标记的选择方式。事实上，他们使用“等待”之类的标记来迫使 LLM 重新思考自己。尽管还有更多内容，但他们还调整了采样器设置，使其更具创造性，或者进入积极的探索模式，所有这些都取决于模型的内部状态。

我的直觉是，我们会**看到更多**entropix，或者直接受其启发的东西。不过，目前还不清楚它是否会主要出现在训练或推理时间中。

极度节约数据
======

为什么只花费 6 美元？因为他们使用的**模型很小**，而且几乎没有任何数据。

在将 56K 个示例的数据集筛选为最佳的 1K 后，他们发现核心的 1K 足以在 32B 模型上实现 o1-preview 性能。添加数据**_根本_****没有提高性能**。

32B 是一个小型模型，我可以在笔记本电脑上运行它。他们使用 16 个 NVIDIA H100，每次训练运行 26 分钟，相当于 6 美元左右。

低成本意味着你可以进行多次运行，他们也确实这么做了。正如我们所见，他们大量使用了一种称为消融的技术，重新运行整个训练过程，并在配置上做出**微小的变化**，以证明哪些方法有效，哪些方法无效。

例如，他们如何确定应该是“等一下”而不是“嗯”？**他们进行了测量！**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJaezgsERSfBLiafNcUn0Ruzmdp22ib6qACV90uJmmRtxB4RqOtMYgw05h6OZrwxdaRLeseataCaeVA/640?wx_fmt=png&from=appmsg)

他们还测量了训练数据集的属性，哪些例子提供了最多的信号：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJaezgsERSfBLiafNcUn0RuzzGSuoqKA6USicLuJ5Qgwv593nIXQqWr8o7pIfzzq9iaHaTypXA3jLWQQ/640?wx_fmt=png&from=appmsg)

他们做了大量的消融实验。这就是你**取得进展的**方式。

我们倾向于认为 OpenAI 或 DeepSeek 只是一群才华横溢的人，他们大胆猜测，花费 10,000,000.00 美元进行训练，然后 BAM！一项创新就诞生了。但事实并非如此，即使是最聪明的人也会进行数百次**微小的实验**。

像 s1 这样的创新可以大幅降低成本，这意味着研究人员可以更快地学习和理解这些模型。这直接意味着人工智能发展**速度**的加快。

地缘政治
====

再说一次，人工智能与政治密不可分，抱歉。

关于 OpenAI 和 Anthropic 的巨额资金存在争议。人们很容易看到像 s1 或 DeepSeek V3 这样的降低成本的创新，并认为 OpenAI 和 Anthropic 的庞大数据中心是浪费金钱。我认为不是，拥有 10,000 台 H100 只意味着你可以比 s1**多做 625 倍的实验**。

如果您认为人工智能发展是国家安全的主要优势，那么您绝对应该希望向人工智能发展投入更多资金，以使其发展得**更快**。

窃取
--

请注意，此 s1 数据集是**提炼的**。每个示例都是另一个模型 Qwen2.5 生成的思维轨迹，提示在回答之前进行思考。OpenAI 一直指责 DeepSeek 通过从 o1 中提炼来创建他们的V3 模型，这违反了他们的服务条款。目前还没有强有力的公开证据，因此指控大多是空洞的，但 s1 却给人很大的可信度。

展望未来，几乎不可能防止窃取数据（未经授权的提取）。一千个示例绝对属于一个人在正常使用情况下可能做的事情的范围，不会少于十个人或一百个人。我怀疑 OpenAI除了简单地不发布模型之外，是否有切实可行的方法来**防止**甚至**检测窃取数据。**

请注意，OpenAI 将其 o3 模型发布为深度研究，即代理，而不是直接访问模型 API。这可能是现在的一种趋势，“代理”是一种避免发布直接访问模型的方式。

结论
==

S1 很重要，因为它展示了当前开放领域的人工智能发展速度。当你考虑到 OpenAI 和 Anthropic 等公司拥有多少计算能力时，人工智能发展的潜在真正速度令人**难以置信**。

S1 不是 R1 或 o1 的复制品。这些是纯强化学习 (RL) 中的演示。S1 表明监督微调 (SFT) 显示出同样大的潜力。这意味着研究人员有多种途径可以研究以推动推理时间扩展。

我认为可以肯定地说，我们将在 2025 年看到一些大事。现在才二月……