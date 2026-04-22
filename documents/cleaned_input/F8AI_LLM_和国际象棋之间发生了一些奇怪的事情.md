---
eid: 69db947bdb23
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzoJqJiaRXMSQYuIPGXGibgB648mmd4GrKJYtdAheyKLbe4CahBeCicxtBg/0?wx_fmt=jpeg)

LLM 和国际象棋之间发生了一些奇怪的事情
=====================

原创 dynomight dynomight [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

一年前，人们热议大型语言模型 (LLM) 下棋。据说，如果你用足够多的文本训练一个足够大的模型，那么你可以给它发送一场部分比赛，让它预测下一步，它就能达到高级业余选手的水平。

这似乎很重要。毕竟，这些都是“语言”模型，旨在预测_语言_。

现在，现代 LLM 的训练基于有史以来创造的所有文本的很大一部分。这当然包括许多国际象棋游戏。但它们的_设计初衷并不是_擅长国际象棋。可用的游戏只是_动作列表_。然而，人们发现 LLM 可以一直玩到游戏结束，并且棋盘是从未见过的。

语言模型是否构建了某种棋盘状态的内部表示？如何从国际象棋极其混乱的符号中的一系列动作构建这种状态？不同的棋子和位置有多大价值？如何在残局中强制将死对手？他们这样做完全是“偶然的”，作为预测一般文本目标的一部分？

如果语言模型能够为国际象棋做到这一切，那么也许这也可以暗示它们如何处理其他情况。

那是一年前的事了，非常令人兴奋。

从那以后，大部分时间都没有任何动静。所以我决定去看看情况如何。现在我可以报告：很奇怪。

**我做了什么**
---------

为了让LLM下棋，我向他们发送了这样的提示：
----------------------

  

`You are a chess grandmaster.   Please choose your next move.   Use standard algebraic notation, e.g. "e4" or "Rdf8" or "R1a3".   NEVER give a turn number.   NEVER explain your choice.   Here is a representation of the position:      [Event "Shamkir Chess"]   [White "Anand, Viswanathan"]   [Black "Topalov, Veselin"]   [Result "1-0"]   [WhiteElo "2779"]   [BlackElo "2740"]      1. e4 e6 2. d3 c5 3. Nf3 Nc6 4. g3 Nf6 5.   `

我把输出当作一步棋。我总是让 LLM 在最低难度设置下以白棋对抗 Stockfish（标准国际象棋 AI）。

我尝试的第一个模型是`llama-3.2-3b`。这是一个“基础模型”，这意味着它主要被训练来输出文本，而不是与你聊天或服从指令。按照现代标准，它相当小，只有 30 亿个参数。作为参考，2019 年发布的 GPT-2 有 15 亿个参数，而 GPT-4 据说有大约 1.8 万亿个参数_。_

我让它玩了 50 局，然后让一个国际象棋引擎在每轮结束后用“分兵”来给每盘棋打分。这是一个以兵为 100 分的度量，但也考虑了位置。如果游戏结束了，如果 LLM 赢了，我会给它 +1500 分，如果平局，我会给它 0 分，如果输了，我会给它 -1500 分。

结果是：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzrWW4JG8WxoMeWBPsdySz7zY0Th9nQGxqb9I8c9fyhM7ib3ZLQafKgJQ/640?wx_fmt=jpeg&from=appmsg)

  

太糟糕了。

在上图中，每局游戏都有一条线，深色线表示每回合的中位数。LLM 可以下几步标准开局，但很快就会开始丢掉棋子。它每局都输，即使 Stockfish 的设置是最低的。

也许那个模型太小了？所以我得到了`llama-3.1-70b`，这是一个类似的模型，但有 700 亿个参数，而不是 30 亿个。结果是：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzXKgTicPibvvKicI9T3DvvBvXrZSp3RTnH7yGY81HpN9QfPSo77EeehFaQ/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

_稍微好一点_，但仍然非常糟糕。接下来我尝试了`llama-3.1-70b-instruct`一个类似的模型，但经过训练后，它能够更好地遵循指令。结果是：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzCn2R6prxic57WINQLnpujhnPCibwdQPAWHKj02bp6lHURjxgZIlSNX2w/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

也许 Llama 模型或数据集有问题？所以我尝试了`Qwen-2.5-72b`。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzUzbStFWFbfn41OxesyAiaAytlX48FQkHkNicHSMd1HqI6hOEfZNumlaQ/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

也许 Qwen 也有缺陷？所以我尝试了`command-r-v01`一个 350 亿参数的模型。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzxlXtNicb1NadVmKofEZJWSnX55VKFfsrTianm2rziatNdv1yRMicoSoBfQ/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

然后我尝试了`gemma-2-27b`。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzNPvqargTuhUEyl3icq3uvWzBxbnGwicfaIwGAOo3bBJ7EwR7TmBricBag/640?wx_fmt=jpeg&from=appmsg)

  

太糟糕了。

然后我尝试了`gpt-3.5-turbo-instruct`。这是一个封闭的 OpenAI 模型，因此细节非常模糊。我只进行了 10 次试验，因为 AI 公司莫名其妙地忽略了向我发送免费的 API 密钥，这让 The Automator损失了金钱。结果是：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzm4r6RsbsI4Qncia8e9vQ45bYn08icjTD5TYZ2PuchmEtOvO5oXdSUrDA/640?wx_fmt=jpeg&from=appmsg)

  

非常好。非常_非常_好。

即使你点击几次提高 Stockfish 的级别，该模型仍然会赢得每场比赛。

继续...我接下来尝试了`gpt-3.5-turbo`一个类似的模型，只是调整得更加健谈和对话。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzEceASsrPdQaZRic8Xh3Uk5UF3kgtSkMcKv2S9s0UoxGsbhnIdTyjo8w/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

然后我尝试了`gpt-4o-mini`，这是一种较新的聊天模型。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzgt2nWDDbh5cnfXLj1XHUtJ0UFWI5biaIicmp1YrnsS8Uf2unXBf1fa2w/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

然后我尝试了`gpt-4o`一个更大的聊天模型。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZznFEwb9CHicOveHr3qKgd9SeaA0AEICMS8umiaeRFuakGpqhZ1ibSTKo8g/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

它每场比赛都输，尽管输得稍微慢一些。

最后，我尝试了`o1-mini`一个应该能够解决复杂任务的模型。（我太穷了，买不起`o1`。）

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzzvg77NHaAKAKVeiaRDCicAnLMUibrdy1uIUmLjLQpV0NAyKaPxPqPqo4Q/640?wx_fmt=jpeg&from=appmsg)

  

糟糕的。

那么，嗯：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzuzwV9R12NC7wHIQOVGFDibLaDicwaOEZ0PIrY1rSFhwXV8YHHuYrw4AA/640?wx_fmt=jpeg&from=appmsg)

  

还有，呃：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzECMzyoyIgymHfAjiauBibKc1y3CssOnk8TsxBLk3iciaTO3FoOqvljzwtA/640?wx_fmt=jpeg&from=appmsg)

  

注意到什么了吗？有什么模式让你眼前一亮吗？

**讨论**
------

网上有很多人试图让LLM下棋。历史似乎是这样的：
------------------------

*   **2023 年 9 月之前**：哇，最近的LLM可以下棋了！他们在早期游戏后就崩溃了，但他们可以做点什么！太神奇了！
    
*   **2023 年 9 月至 10 月**：哇！LLM现在可以进行高级业余水平的国际象棋比赛了！太神奇了！
    
*   **（沉默的一年。）**
    
*   **最近：**哇，最近的LLM可以下棋了！他们在早期的比赛后就崩溃了，但他们可以做点什么！太神奇了！
    

我只能假设许多其他人正在试验最近的模型，结果很糟糕，然后大多数人什么也没说。我还没见过有人明确地说只有`gpt-3.5-turbo-instruct`国际象棋才好。没有其他LLM能与之相提并论。

公平地说，一年前许多人确实注意到了`gpt-3.5-turbo-instruct`比 好得多`gpt-3.5-turbo`。当时许多人猜测这是因为`gpt-3.5-turbo`经过了额外的调整才能更好地聊天。

这可能是真的。以下是三种型号的比较，其中有带或不带额外聊天调整的类似版本。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzpgAMBAYtfEsgV8JdfhfS29KNhF9SgNXRngCneW0LsFj3icWzUibwLaVQ/640?wx_fmt=jpeg&from=appmsg)

  

（再次强调，不要被名称所混淆`gpt-3.5-turbo-instruct`。我强调，这更像是一个基础模型，而不是`gpt-3.5-turbo`。这与其他所有人使用的命名方案相反，其中“ `instruct`”或“ `it`”表示需要进行更多调整才能更好地聊天。）

在所有情况下，额外的指令调整都会使模型变得更糟。但在两种情况下，差异非常小，而在另一种情况下，差异巨大。

**可能的理论**


-----------

我能想到四种可能的解释。

**理论 1：**_**足够规模的**_**基础模型可以下棋，但指令调整会摧毁它。**

这与我们的数据一致。但我确实玩了`llama-3.1-405b`几场游戏。尽管比 大`gpt-3.5-turbo`，但仍然很糟糕。

**理论 2：GPT-3.5-instruct 接受了更多棋类游戏的训练。**

显然，所有模型都经过了大量_棋局训练_。但很难知道具体有多少。

**理论 3：不同的变压器架构有一些特别之处。**

我对此表示怀疑，但可能是由于某种原因，骆驼型模型在下棋方面特别差。

**理论4：不同类型的数据之间存在“竞争”。**

我们知道，专门针对国际象棋比赛进行训练的 Transformer 可以非常擅长国际象棋。Maybe`gpt-3.5-turbo-instruct`恰好接受了更多国际象棋比赛的训练_，_因此它决定将更大比例的参数用于国际象棋。

也就是说，也许 LLM 内部隐藏着一些“国际象棋子网络”，但子网络的大小取决于国际象棋数据的比例。（如果这个理论是正确的，我们应该可以预期，只要经过足够多的国际象棋比赛训练，_足够大的_模型就应该擅长下国际象棋，即使国际象棋比赛的_比例_很低。）

**细节**


--------

我这样做事（即使用标准代数符号），因为这是两年前人们获得良好结果的方法，并且在初步实验中我也发现它效果最好。

如果你想知道我_到底_是怎么做的，这里有一些话：我自己使用量化运行了所有开放模型（任何_不是_来自 OpenAI 的模型，即任何不以`gpt`或开头的模型） ，不管它是什么。对于开放模型，我手动生成了一组合法的动作，然后使用语法来约束模型，因此它们总是生成合法的动作。由于 OpenAI 很差劲并且不支持完整的语法，对于封闭（OpenAI）模型，我尝试生成多达 10 次，如果它仍然无法想出合法的动作，我就随机选择一个。对于聊天模型、、和，我将系统提示改为“你是一位国际象棋大师。你将获得一场部分完成的比赛。看完之后，你应该选择下一步。” 因为无法更改的系统提示，所以我没有更改。我对所有开放模型使用了 0.7 的温度，对封闭（OpenAI）模型使用了默认值。OpenAI 的名称中包含“开放”一词，这一事实确实使这段话很难写。`o1``Q5_K_M``llama-3.1-70b-instruct``gpt-3.5-turbo``gpt-4o-mini``gpt-4o``o1-mini`

**怪异的token**


--------------

我注意到一件_非常_奇怪的事情是，如果我给出像“ `1. e4 e5 2.` ”这样的提示（末尾有一个空格），开放模型的运行效果会比我给出像“ ”这样的提示（没有空格）并让模型自己生成空格要差_得多。嗯？_`1 e4 e5 2.`

经过一番困惑之后，我确信这是由于 tokenizer 造成的。看看Llama tokenizer如何分解一系列动作：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzqgrrHBOKrOyBQLZhN5O9pHOonFXDA5BhQf3CfVRpWvETuxpFxqmtfQ/640?wx_fmt=png&from=appmsg)

  

在“ `1.`”之后，它会生成“ `e`”作为_单个标记_。这与空格后跟 不同`e`。因此，添加空格并要求模型生成标记会使模型陷入混乱的情况并导致错误的预测。

处理这个问题的正确方法是“标记修复”——删除输入的最后一个标记，然后对以删除的内容开头的所有字符串进行约束生成。但我想不出任何简单的方法来做到这一点。所以，我省去了空格，修改了语法，这样模型就可以生成一个空格（或不生成），然后是当前合法的移动之一，然后是另一个空格（或不生成）。好开心啊！