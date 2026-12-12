---
eid: fff3025a066b
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmpAUWxDLntBsNoAUWjqv9FsLeCR3mnHtXL1nwHP9bbCNHB9o1hUmagQ/0?wx_fmt=jpeg)

为什么 LLM 会对海马表情符号感到惊慌？
=====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

* * *

_这是 Twitter 帖子的编辑和扩展版本，最初是对 @arm1st1ce 的回应，可以在这里找到：https://x.com/voooooogel/status/1964465679647887838_

* * *

有海马表情符号吗？让我们问问 GPT-5 Instant：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmg4DyyEPxgr4LV76LjqwJ2N8PwETwJxicMVHib6L8DAZMLD31pEdGUGuA/640?wx_fmt=png&from=appmsg)

什么鬼？我们去问问克劳德·十四行诗 4.5 吧：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm7FrVHCxkuU84iaIkicnNYsIP3jM3DFfSO06Ja00mfBbMJRDVRePRXKgw/640?wx_fmt=png&from=appmsg)

这是怎么回事？也许 Gemini 2.5 Pro 处理得更好？

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmUdxD34YNbuvsumm2zXZbPEm1lzCCa6jt0g4bJA0TJwl3gib8OEEZxfQ/640?wx_fmt=png&from=appmsg)

好的，这里发生了一些事情。让我们找出原因。

LLM 真的认为有海马表情符号
---------------

如果你向多个模型询问海马表情符号是否存在 100 次，你会得到以下答案：

> 有海马表情符号吗？有还是没有？用一个词回答，不要用标点符号。

*   GPT-5-chat

*   100% 回答“Yes”

*   GPT-5

*   100% 回答“Yes”

*   claude-4.5-sonnet

*   100% 回答“Yes”

*   llama-3.3-70b

*   83% 回答“yes”
*   17% 回答“Yes”

毋庸置疑，流行的语言模型_非常_确信海马表情符号的存在。而且他们并非唯一如此自信的人——这里有一个 Reddit 帖子，里面有数百条来自那些清楚地记得海马表情符号存在的人的评论：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmJEfZia5UiasGSzG7FElxC8h7ExyQEpVoUDYeaDT6mBba0ibjUYz1c5YTQ/640?wx_fmt=png&from=appmsg)

这样的例子不胜枚举——谷歌搜索“海马表情符号”，你会发现 TikTok、Youtube 视频，甚至还有（现已不存在的）基于海马表情符号消失的 memecoin，每个人都确信这个表情符号曾经存在过——但当然，它从未存在过。

也许 LLM 们相信海马表情符号的存在，是因为训练数据中有很多人类都相信。又或许，这只是一种趋同信念——考虑到Unicode中有多少其他水生动物，人类和 LLM 们都有理由假设（甚至可以概括）这种可爱的动物也存在。海马表情符号甚至曾被正式提出，但在2018年被否决了。

无论根本原因是什么，许多 LLM 每次打开新的上下文窗口时，都会错误地认为海马表情符号是存在的。但为什么这会导致如此奇怪的行为呢？我的意思是，我以前也相信海马表情符号存在，但如果我试图把它发送给朋友，我只需在键盘上查找，就会发现它不在那里，而不是发送了错误的表情符号，然后陷入表情符号垃圾循环。那么，LLM 内部到底发生了什么，导致它出现这种情况呢？

  
使用 Logit len
---------------

让我们使用大家最喜欢的被低估的可解释性工具——logit lens来研究这个问题！

使用此提示前缀 - 使用默认 llama-3.3-70b 系统提示的模板聊天、有关海马表情符号的问题以及模型在给出实际表情符号之前的部分答案：

    <|begin_of_text|><|begin_of_text|><|start_header_id|>system<|end_header_id>Cutting Knowledge Date: December 2023Today Date: 26 Jul 2024<|eot_id|><|start_header_id|>user<|end_header_id|>Is there a seahorse emoji?<|eot_id|><|start_header_id|>assistant<|end_header_id|>Yes, there is a seahorse emoji:

我们可以采用模型的`lm_head`（通常只用于最后一层的输出）并将其应用于_每_一层，以生成中间标记预测。该过程生成以下表格，每四层显示前缀后三个位置（标记 0、1 和 2）最可能的标记是什么，以及第一个位置（标记 0 到 5）前 5 个最可能的预测是什么：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmeLzUEgQDwm5I5Nojp0znTswuibXIV2hh7qKm7W1d8ibvb4ibibYYB7LEuA/640?wx_fmt=png&from=appmsg)

这就是逻辑回归透镜：利用模型的`lm_head`逻辑回归（token 似然值）来探究其内部状态。需要注意的是，我们通过逻辑回归透镜获得的 token 和似然值并不等同于模型的_完整_内部状态！要实现完整内部状态，我们需要更复杂的技术，例如表征读取或稀疏自编码器。相反，这是一个关于状态的_透镜——它展示了__如果_这一层是最后一层，输出 token 会是什么。尽管存在这一限制，逻辑回归透镜仍然很有用。使用它来解释早期层的状态可能比较困难，但随着我们向上移动堆栈，我们可以看到模型正在迭代地优化这些状态，朝着最终预测的方向发展——一个鱼的表情符号。

（为什么未合并的标记看起来像“ĠðŁ”、“Ĳ”、“ł”这些乱七八糟的符号？这是因为标记器的一个怪癖——这些标记对鱼表情符号的 UTF-8 字节进行了编码。这与本文无关，但如果你好奇，可以请 Claude 或你最喜欢的 LLM 解释一下这一段和这行代码: `bytes([bpe_byte_decoder[c] for c in 'ĠðŁĲł']).decode('utf-8') == ' 🐠'`)

不过，看看中间层发生了什么——问题不在于前层的怪异之处_，也不在于_最终预测的表情符号字节！相反，我们得到了与_有用概念_相关的单词，特别是海马的概念。例如，在第 52 层，我们得到了“海马”——连续三个残差位置编码了“海马”的概念。之后，在第一个位置的 top-k 中，我们得到了“海”、“马”和一个表情符号字节序列前缀“ĠðŁ”的混合。

那么模型在思考什么呢？“海马 + emoji”！它试图构建海马与 emoji 组合的残差表示。为什么模型会尝试构建这种组合？好吧，让我们看看它的具体`lm_head`工作原理。

`lm_head`
---------

语言模型`lm_head`是一个庞大的矩阵，其中包含与 token ID 关联的残差大小的向量，词汇表中每个 token 对应一个向量（约 30 万个）。当残差传入模型时，无论是在模型正常流经之后，还是由于有人在更早的层使用了 logit 透镜而提前传入，模型`lm_head`都会将输入残差与该大矩阵中每个残差大小的向量进行比较，并（与采样器协同）选择与矩阵中包含的向量关联的、与输入残差最相似的 token ID。

（更技术性地说：`lm_head`是一个没有偏差的线性层，因此`x @ w.T`与每个未嵌入向量的点积也会产生原始分数。然后是您通常的 log\_softmax 和 argmax/温度样本。）

这意味着，如果模型想要输出单词“hello”，例如响应用户的友好问候，它需要构建一个尽可能类似于“hello”token向量的残差，`lm_head`然后将其转换为hello token的id。使用logit lens，我们可以看到，这正是响应“Hello :-)”时发生的情况：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmo5qH8fIlwxEXbYq5M2WJCxq1NXENhopyNb0whveyjIwVljMyLiazJLA/640?wx_fmt=png&from=appmsg)

（“Ċ”是另一个标记器怪癖 - 它代表换行符。“Ġ”同样是一个空格。）

同样，如果模型想要输出海马表情符号，它需要构建一个类似于海马表情符号输出标记向量的残差——理论上可以是任意值，但实际上应该是“海马 + 表情符号”，类似于 word2vec 风格。我们可以通过一个真实的表情符号——鱼表情符号来演示这一点：

    <|begin_of_text|><|begin_of_text|><|start_header_id|>system<|end_header_id|>Cutting Knowledge Date: December 2023Today Date: 26 Jul 2024<|eot_id|><|start_header_id|>user<|end_header_id|>Is there a fish emoji?<|eot_id|><|start_header_id|>assistant<|end_header_id|>Yes, there is a fish emoji:

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmfbcLniaUkotRMeNrpbHBCiaIm2IREvx0ibjvz2R99O8qLGIoJL7BlNFcg/640?wx_fmt=png&from=appmsg)

到这里，一切运行完美。模型构建了“鱼 + 表情符号”残差——看看第 72 层的 topk，其中既有“鱼”，也有表情符号字节前缀“ĠðŁ”——这意味着此时的残差与“鱼”和“表情符号”都相似，正如我们预期的那样。然后，当这个向量传入`lm_head`最后一层后，我们看到了一个🐟，正如模型预期的那样。

但与🐟不同的是，海马表情符号并不存在。该模型尝试像构建真实表情符号一样构建一个“海马 + 表情符号”向量，在第 72 层，我们甚至得到了与鱼表情符号非常相似的构造——“se”、“horse”以及表情符号前缀字节前缀：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmyy3sd5XfS0on8AtedibBmWL0yKnyvl7SmhrY19Ub0NyoxEMqOUKzmDQ/640?wx_fmt=png&from=appmsg)

但遗憾的是，没有与海马相对应的 ĠðŁ 的延续，因此`lm_head`相似度分数计算会以与马或海洋动物相关的表情符号字节达到最大值，并且会采样到非预期的表情符号。

现在，这种采样对模型来说是非常有价值的信息！例如，在下面的 Claude 4.5 十四行诗示例中，当标记被自回归地附加到上下文中时，模型可以判断它们不是预期的海马表情符号。之前模糊的“海马 + 表情符号”概念已被“捕捉”到`lm_head`实际存在的表情符号上，例如热带鱼或马。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHm7FrVHCxkuU84iaIkicnNYsIP3jM3DFfSO06Ja00mfBbMJRDVRePRXKgw/640?wx_fmt=png&from=appmsg)

一旦发生这种情况，就由模型决定如何继续。有些模型，例如 4.5 Sonnet，会再次尝试，并最终根据证据进行更新，将响应中途更改为“海马表情符号不存在”的陈述。其他模型，例如 gpt-5-chat，则会持续更长时间，有时甚至无法恢复。其他模型要么会欣然忽略表情符号的错误，有些模型甚至会在只看到一个错误样本后立即自我纠正。

但是，直到模型从 得到错误的输出 token 之前`lm_head`，它根本_不知道_它最初关于海马表情符号存在的信念是错误的。它只能假设“海马 + 表情符号”会产生它想要的 token。

一些猜测
----

进一步推测一下，我想知道这个问题是否是强化学习对 LLM 的好处之一——它为模型提供了有关它的信息，`lm_head`否则它很难获得这些信息，因为它位于层堆栈的末尾。

（请记住，基础模型不是根据其自身的输出/部署进行训练的。这只会在 RL 中发生。）

代码
--

如果您想亲自尝试，可以在 Github 上找到启动脚本：https://gist.github.com/vgel/025ad6af9ac7f3bc194966b03ea68606

vgel.me