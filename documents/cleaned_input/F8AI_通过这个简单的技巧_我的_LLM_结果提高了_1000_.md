---
eid: e1aa1d3a8a67
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPhZ4phvaiaEKXicca5UfTnsN9jp8G1Cv95AWG1Z0E3Kbh3yY5AHPxjdDA/0?wx_fmt=jpeg)

通过这个简单的技巧，我的 LLM 结果提高了 1000%
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPNygsgia0uAKlwxlQhr2Km33oiaRRh9ibVoDWjicIiaZ2vkWzQicJ4mrxcF2Q/640?wx_fmt=jpeg&from=appmsg)

  

去年夏天我在 Adobe Research 实习时，我的工作是让开源 LLM 更符合环境。这意味着无论提供的环境如何，LLM 都需要遵守。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPEmtibLMqoUw3K57O2spJXBT9ghhjF7krn6XkF9nicm0vq3IGYVfUWRrg/640?wx_fmt=png&from=appmsg)

即使上下文说“爱因斯坦发明了引力”

  

我尝试了一种方法，查看输入标记激活，并使用其中的一些现有模式来识别在上下文中看到的标记，并将它们提升到比其他标记更高的水平。这称为“logit 变换”。有时，logit 变换可能会出错，导致低概率标记超过所有其他标记。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPq60kaa6qsadE1H7YmByf4ibKeiapMjX0iabd8YjvFSF2FXRtnoA3qajew/640?wx_fmt=png&from=appmsg)

在上面的例子中，假设上下文说奥林匹亚是首都。

显然，如果不进行任何变换，输出就是西雅图。

经过转换后，输出为“eek”。

两个答案都不正确。

现在我们先不讨论转换的细节。您可以通过以下链接阅读更多详细信息：

利用 DoLa 让 LLM 更加真实：对比解码方法（第一部分）
-------------------------------

### https://ai.gopubby.com/making-llms-more-truthful-with-dola-a-contrastive-decoding-approach-part-i-1c2f90c91996

  

但你可能已经猜到了发生了什么：

我的输出最终变得完全混乱了。

> **示例输出**：“华盛顿的首都是iseekek0q3n ee”

我一时陷入困境，不知道该怎么办。

我尝试的第一件事是通过我尝试的方法减少标记被提升的幅度。虽然减少它有助于减少输出的混乱程度，但我试图实现的上下文对齐已经减少了。这几乎就像我必须平衡上下文对齐和输出的混乱程度。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxP3AlWZgHpdYQI4yV93pTiaZibqib1V4hPlZwz2QK4medcAX7CVu0J1zfww/640?wx_fmt=png&from=appmsg)

但经过我接下来的尝试，乱码问题已经完全解决，并且完全没有影响上下文对齐。

  

诀窍
--

我只是过滤掉了概率很低的词。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPuk7rFKYVosSbIMu5wKh9uJY1hJvSnj5UyXTDQibKjNLJTowoBKmhn7w/640?wx_fmt=png&from=appmsg)

事实证明，这完全消除了乱码输出，同时仍然允许我改进输出的上下文对齐。

最后，我的方法稍微改善了上下文对齐，同时保持了输出的流畅性和语法正确性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPia9JWFYnyRdHyTIVucrASK1H272sVe3F8zxJ20QJiat7nicaFdwzc1PdQ/640?wx_fmt=png&from=appmsg)

“eek” 标记未超过阈值，因此我们在进行转换之前删除了该标记。结果我们现在得到了正确答案：Olympia。

  

---

过滤功能
----

当您考虑到过滤和逻辑转换时，整体函数看起来就是这样的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPqlv51J3FdNic8rib4OYKUKAhVMNP35j1u97KUjEic3MMicVHicJ5CqIPQNA/640?wx_fmt=png&from=appmsg)

假设 qN(x) 是我们要修改的 logit 分布。在这种情况下，修改是 qN 对 qM 的对数。只需将其视为改变输出分布并使 LLM 更“真实”的函数即可。

现在，如果概率值小于阈值，则通过将 logit 设置为负无穷来解决过滤问题。因此，像“Washington”后面紧接着的“eek”这样不太可能出现的标记在这里被删除了。请记住，当我们对 logit 执行 softmax 以获得概率分布时，我们使用的是指数函数。因此，将任何 logit 设置为负无穷相当于将该标记的概率设置为零。

您可以在此处看到过滤阈值是如何定义的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPQpxSmrCtykhUoWOh8FgPYwkZzzQTpiau8wEiaZv5nWZs8nBTqK4b8iboQ/640?wx_fmt=png&from=appmsg)

本质上，阈值是下一个最有可能出现的标记概率的某个分数。这个分数可以是任意值，具体取决于下一个同样可能被预测的标记的数量。这就是为什么我们不能采用固定阈值，而是采用某个分数。

在实践中，这种特定形式的过滤函数非常重要，因为以下两种方式都不起作用：

*   固定数量的最高概率标记（例如，前 10 个概率标记）
    
*   *   固定阈值（例如 0.1）

  

  

---

总结和局限性
------

这是一个相当有趣的应用，它采用了一种相当简单的技术，对 LLM 的输出质量产生了深远的影响。具体来说，在应用某些转换时，这些转换通常只适用于高概率标记，而低概率标记则需要先消除，然后再转换分布。

我发现这些解码方法是改变 LLM 行为的令人兴奋的新方法，但尽管有这样的过滤方法，重要的是要意识到涉及逻辑转换的方法有局限性。虽然这种过滤方法可能总体上能很好地解决乱码输出问题，但使输出更流畅所需的过滤阈值可能因提示而异。这使得标准化过滤器难以开发。

即使过滤方法在大多数情况下都有效，也很难证明它在所有情况下都有效——如果它要在更商业化的应用中采用，我们可能需要对它有更多的信心。

如果您想了解使用此过滤功能的另一种方法，您可能会发现此博客很有趣：

借助 DoLa 让 LLM 更加真实：数学知识（第二部分）
-----------------------------

### https://ai.gopubby.com/making-llms-more-truthful-with-dola-the-math-stuff-part-ii-4b66a12d1197

  

Nikhil Anand