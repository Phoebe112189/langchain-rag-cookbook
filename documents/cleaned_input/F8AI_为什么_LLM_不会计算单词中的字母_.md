---
eid: 0ea9891ae5bc
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJGsmVjadNFPCoAotWsTE90xeamibibMvCgBlgbuh6gicNz3yZGsYbYAXawegzK6nDG9kKnO3ZM2KzRw/0?wx_fmt=jpeg)

为什么 LLM 不会计算单词中的字母？
===================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![/assets/images/tokenizing.drawio.png](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJGsmVjadNFPCoAotWsTE90Wb08picmmcdMHTv4En6c0lPxLZ0fKKRFFIAdxdZAjg7fPn9Wz7o6Wmw/640?wx_fmt=png&from=appmsg)

为什么 LLM 不会计算单词中的字母数？这里有一个容易理解的方法。但我们不要做著名的“草莓”测试。

因为，现在大多数 LLM 都能正确回答这个问题（可能记住了？）。相反，使用拼写略有错误的单词 - “strawberi” 或 “strayberi” 等。

问“strawberi 中有多少个 r？”会给出 1 个而不是 2 个。让我们来了解一下原因。

首先要明白的是，LLM 看不到单词。他们根据训练方式看到子单词（标记）。

例如，LLM 可能会将“strawberry”视为一个单词，但根据 OpenAI 的标记器“strawberi”，拼写错误的单词会被拆分为两个标记：“straw”和“beri”。

好吧，让我们问一个著名的问题：“草莓中有多少个 r？”

注意力机制将焦点放在神经网络可能熟悉的单词“how”、“many”、“r”、“strawberry”上，从而对预测 3 有更高的置信度。（这可以被认为相当于人类不假思索地记住答案）

但当我们问：“strawberi 中有多少个 r？”（拼写错误的单词）

现在注意力可能集中在“straw”上，而不是“strawberi”。为什么？因为“strawberi”被分成两个词，所以模型可能会将这些词视为 -

“如何”、“许多” “r” “在” “straw” “beri” 中。因此，它可能试图通过更多地关注所有标记来预测下一个标记，但 beri 除外，因为“beri”似乎没有关联。这导致下一个标记概率不太自信，最终为 1 或 0（取决于 LLM 如何猜测标记 - “straw” 中 r 的数量）。-> 这里要注意的一件重要事情是，LLM 仍然无法“计数”。

现在，让我们尝试另一种变化：

“strawberi 中有多少个 r？把‘straw’后面的单词也数一下。”这次，模型正确回答了 2。

为什么？我不确定具体的原因，但可能是因为我们通过添加一些其他词语将注意力从“straw”转移到了“straw”+“beri”。

类似的结果出现在：“句子‘strawberi’中有多少个 r？” → 它回答 2。

在这个例子中，我们也改变了下一个标记预测的概率，以同时考虑“straw”和“beri”。

我们将“strawberi”视为一个单词，但 LLM 将其视为“straw”+“beri”，或“str”+“awb”+“eri”，这取决于标记化以及如何学习注意力机制来关联标记。

许多类似的例子表明，标记化是 LLM 中这种行为背后的“原因之一”。

但是，如果你让模型通过写下每个字母来“思考”，并写下诸如“发现 1r、2r 等”之类的内容，它很可能会得出正确答案。这就是我们所说的“思考”，这是另一回事。

另一个实验：

我提供了问题的图片，而不是输入问题，现在模型对大多数样本都给出了正确的答案。为什么？可能是因为它没有经过相同的子词标记过程。在这种情况下，每个字母可能都得到了单独的关注。