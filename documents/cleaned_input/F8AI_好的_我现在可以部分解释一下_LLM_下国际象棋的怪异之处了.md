---
eid: a49b8883bb58
is_stale: false
matched_chains:
- core:HGX
- packaging:ASE
- fsd:FSD
- breakthrough:embodied:世界模型
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRt2jlYsCUO6pWrmuMF5qfNByOLhzp6C1l2rRZHRgwWIfcXp9IxvoIkw/0?wx_fmt=jpeg)

好的，我现在可以部分解释一下 LLM 下国际象棋的怪异之处了
==============================

原创 a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDqCgLrOxjeg71NsKjfgKRfiajoLwKaXFEv3XjKlSgicL0e8ic6H2BkDDwBBHkdOUPytOk03k8OEjDQ/640?wx_fmt=jpeg&from=appmsg)

我们最近谈到了一个[谜团](https://mp.weixin.qq.com/s?__biz=MzUzMTg5NTYxNg==&mid=2247484737&idx=3&sn=8ddc7c217f8b9f0d598e86c7774e3da6&chksm=fabac16ecdcd48782aaea50e091210a6534f69866865ef96d6b4bfcec28c85e77c1207da0b56&scene=21#wechat_redirect)：所有大型语言模型 (LLM) 在国际象棋方面都很糟糕。除了，不知何故`gpt-3.5-turbo-instruct`它可以在高级业余水平上比赛。尽管这个模型已有一年多的历史，而且比最近的模型小得多。这是怎么回事？

我提出了四种可能的解释：

*   **理论 1：**足够大的_基础_模型擅长下棋，但这无法通过对聊天模型的指令调整来持续下去。
    
*   **理论 2**：由于某种原因，`gpt-3.5-turbo-instruct`接受了更多国际象棋数据的训练。
    
*   **理论 3：**某些 LLM 架构有一些神奇之处。
    
*   **理论 4：**不同类型的数据之间存在“竞争”，因此，对于 LLM 来说，要想下好棋，需要很大_一部分_数据是棋局。
    

  

互联网上还提供了其他几种理论。最常见的是：

*   **理论 5**：OpenAI 正在作弊。
    
*   **理论6**：LLM 实际上不会下棋。
    
*   **理论 7**：足够大的_基础_模型擅长下棋，但这并不能通过对聊天模型的指令调整来持续，Dynomight 你没有提出这一点真是太糟糕了，你怎么这么愚蠢和糟糕？
    

  

我现在做了新的实验，好消息是每个人都错了！

在这里，我将展示最近的聊天模型_可以_很好地下棋，只要你愿意经历足够极端的扭曲来弄清楚如何提示它们。然后我会给出我的理论来解释正在发生的事情。

但首先……

  

**我真的不认为 OpenAI 在作弊**
---------------------

我很惊讶，互联网上有一半人相信 OpenAI 在作弊。很多_人_都认为，一定存在某种特殊情况`gpt-3.5-turbo-instruct`，可以识别国际象棋符号并调用外部国际象棋引擎。

我认为这_极_不可能。因为：

1.  OpenAI 的许多人都表示他们没有这样做。当然，人们会撒谎，但阴谋论很难，为什么要撒谎_呢_？
    
2.  在国际象棋中，您可以通过不同的移动顺序达到相同的棋盘状态。国际象棋引擎并不关心，但`gpt-3.5-turbo-instruct` _确实_关心，并且对于不同的移动顺序采取非常不同的玩法。
    
3.  虽然`gpt-3.5-turbo-instruct`按照业余棋手的标准来看，它很棒，但按照专家的标准来看，它很糟糕，按照国际象棋引擎的标准来看，它_很糟糕_。如果你要作弊，为什么要停留在 1800 的 Elo 等级呢？
    
4.  如果您改变提示方式`gpt-3.5-turbo-instruct`，这将巧妙地改变其玩法。是否有一些神经网络可以查看文本并动态设置国际象棋引擎技能水平？
    
5.  后来的 OpenAI 模型默认性能差了很多。他们移除了作弊功能吗？
    
6.  我将（如下）展示，如果您使用正确的咒语，后续的 OpenAI 模型也可以运行良好。
    

  

如果 OpenAI_确实_作弊了，他们会不遗余力地以一种看起来与 LLM 选择动作完全一样的方式作弊，而根本不像调用外部国际象棋引擎。

  

**是的，LLM 可以下棋**
---------------

_我还很惊讶地看到这么多人认为 LLM 实际上_不会下棋，他们所做的就是记住开局然后随机下棋。

这是不对的。LLM 当然可以下棋，我们需要接受这一点。

首先，`gpt-3.5-turbo-instruct`即使在游戏后期，也很少会提出非法举动。这需要“理解”国际象棋。如果这不能说服你，我鼓励你编写一个程序，它可以接受字符串`1. e4 d5 2. exd5 Qxd5 3. Nc3`，然后判断最后一步是否合法。

而且我敢说，在看过一些实际比赛后，你不会坚持说 LLM 不会下象棋。以下是十个：1 2 3 4 5 6 7 8 9 10。即使在历史上任何游戏中从未存在过的全新棋盘状态下，它也能很好地发挥作用。

  

**那么发生了什么？**
------------

为什么有一个 LLM 很棒，而其他的都很糟糕？

让我提醒你一下我在说什么。首先，取`gpt-3.5-turbo-instruct`。这是一个“完成”模型，这意味着它所做的就是获取一些文本并生成可能随后出现的新文本。我给了它这样的文本：

`[Event "Shamkir Chess"]`  
`[White "Anand, Viswanathan"]`  
`[Black "Topalov, Veselin"]`  
`[Result "1-0"]`  
`[WhiteElo "2779"]`  
`[BlackElo "2740"]`  
  
`1. e4 e5 2. Nf3 Nc6 3.`

然后我选取前几个字符并将它们用作动作。

接下来，使用`gpt-4o-mini`和`gpt-4o`。这些是“聊天”模型，这意味着你给他们一个“系统提示”，说明他们应该做什么，以及一个“用户提示”，然后他们会尝试回答你。我使用了以下系统提示：

`You are a chess grandmaster.`  
`You will be given a partially completed game.`  
`After seeing it, you should choose the next move.`  
`Use standard algebraic notation, e.g. "e4" or "Rdf8" or "R1a3".`  
`NEVER give a turn number.`  
`NEVER explain your choice.`

我使用了如下的用户提示（重复系统提示）：

`You are a chess grandmaster.`  
`You will be given a partially completed game.`  
`After seeing it, you should choose the next move.`  
`Use standard algebraic notation, e.g. "e4" or "Rdf8" or "R1a3".`  
`NEVER give a turn number.`  
`NEVER explain your choice.`  
  
`[Event "Shamkir Chess"]`  
`[White "Anand, Viswanathan"]`  
`[Black "Topalov, Veselin"]`  
`[Result "1-0"]`  
`[WhiteElo "2779"]`  
`[BlackElo "2740"]`  
  
`1. e4 e5 2. Nf3 Nc6 3.`

以下是这三个模型与 Stockfish（标准国际象棋 AI）在第一级比赛中的结果，每步棋最多有 0.01 秒的时间。游戏结束后，我计算了每回合后的得分，单位是“百分兵”，一个兵值 100 分，±1500 表示胜负。以下是 50 场比赛的平均值（点击放大）：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qDohutOiannFD8buQmspqWPc9xibTjADaL1h88Qr1s6xaom3KYNHicbyCia6Wia4s408Rw/640?wx_fmt=svg&from=appmsg)

_注意_：上次我发现`gpt-3.5-turbo-instruct`每场比赛都赢了，每场比赛都`gpt-4o` _输了_。我认为现在的区别只是我有 50 个样本，而不是 10 个。

所以这就是谜团所在：`gpt-3.5-turbo-instruct`很棒，而其他模型很糟糕。上次我测试了很多开放模型，它们也很糟糕。为什么？

为了回答这个问题，让我们看看是否可以让其他模型下棋更好。

  

**我们应该摆弄提示吗？**
--------------

您可以对我提示聊天模型的方式吹毛求疵。在用户提示顶部重复系统提示是个好主意吗？在开始列出动作之前添加所有元数据（如用户名）是个好主意吗？

据我所知，没人知道。所以我尝试了这些功能打开或关闭的所有组合。对于`gpt-4o-mini`（小型模型）来说，似乎没有什么区别。

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qNB2fH24FeXELk0Y2UzHgXaCsZ1XMxwL9Oiakk2mrZjDkHW0E0yPBB8icdQdqgrBJOw/640?wx_fmt=svg&from=appmsg)

有了`gpt-4o`（更大的模型）......_也许_会有所不同？

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2q8oBEqtbichU7XtR4cbMiaUa480Ktug0csH1xpjc71q4Y1keSQuoh9SdJWrS0xc45FL/640?wx_fmt=svg&from=appmsg)

从表面上看，这意味着重复系统提示有点帮助，但元数据有点伤害。但我不确定这是真的还是只是噪音。为简单起见，我决定不重复系统提示，并在所有进一步的实验中关闭元数据。

  

**我们应该添加例子吗？**
--------------

如果你想让 LLM 发挥作用，标准建议是提供一些例子。所以我就这么做了。

*   **输入 A**：`1.`
    
*   **输出A**：`e4`
    
*   **输入 B**：`1. e4`
    
*   **输出B**：`d5`
    
*   **输入C**：`1. e4 e5 2. Nf3 Nc6 3.`
    
*   **输出C**：`Bb5`
    

`   `

我使用的全部就是这三个示例。我使用 API “正确” 地提供了这些示例，而不是将它们塞进用户提示中。结果是：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qJvVVpfltQgfcvDIsGECnr2UwB904v2DhIjEuAI6TpYR91IuFvDQyU4zBoJ4Z8AbF/640?wx_fmt=svg&from=appmsg)

_非常_好。

这令人惊讶吗？我认为这是令人惊讶的。

我的意思是，这种“情境学习”是 LLM 如此令人兴奋的重要原因。而例子可能是从业者_最_标准的建议。

尽管如此，我还是惊讶于三个微小的例子竟然会对性能产生如此_深远的_影响。更多（或不同）的例子可能会更好。我没有检查，因为生成这些数字中的每一个都需要大量的查询。

  

**我们应该进行微调吗？**
--------------

改进 LLM 的另一种标准（尽管更困难）方法是微调——使用针对某项任务的数据来优化权重，使其能够很好地完成该任务。

因此我对`gpt-4o-mini`和都做了同样的事`gpt-4o`。

为了生成微调数据，我让 Stockfish 在最高难度级别上与自己对弈 100 局。对于每局游戏，我都会随机挑选一个动作并将其用作示例。以下是一个例子：

*   **系统提示**：（同上）
    
*   **用户提示**：`1. e4 c5 2. Nf3 d6 3. d4 cxd4 4. Nxd4 Nf6 5. Nc3 a6 6. Be2 e5 7. Nb3 Be7 8. Be3 Be6 9. f4 exf4 10. Bxf4 Nc6 11. Qd3 Ne5 12. Qg3 Nh5 13. Qe3`
    
*   **期望输出**：`Nxf4`
    

然后我让 Stockfish 再玩 100 场游戏作为验证数据。结果是：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qcLnteRBYLezGgpaQiaoeZ2icFQEkdzEBt4hGhbTWNcUwQicnpmEo1EHXA7g8NS0RWu8/640?wx_fmt=svg&from=appmsg)

很好！微调很有帮助。

_注意_：第一次微调时`gpt-4o`，结果似乎不太好，所以我用较小的步长再次运行。这让我很紧张。

  

**我们应该结合示例和微调吗？**
-----------------

如果示例很好，并且微调也很好，那么将它们放在一起会更好吗？

我的直觉告诉我不会，因为与 100 个微调示例相比，三个上下文示例似乎微不足道。一旦完成微调，我认为这些示例将是多余的。

答案_是_否定的，但原因不同：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qwnfRFFlMR4WFJ6CtRTWLrmZSkUtciacVFJ60weaHItI7pPdCFgIlc2f4ltVUw1pE7/640?wx_fmt=svg&from=appmsg)

根据该图，微调是有帮助的。示例也有帮助。但正是_示例_让_微调_变得多余，而不是相反。

好吧。

  

**我们应该提供合法的走法吗？**
-----------------

LLM 有时候很难给出合法的走法。在这些实验中，我尝试了 10 次，如果仍然没有合法的走法，我就随机选择一个。所以我想：也许我可以在给出游戏历史之前列出合法的走法来帮助 LLM？有些人可能会说这是“作弊”，但我们还是试一试吧。

我使用了这个系统提示：

`You are a chess grandmaster.`  
`You will be given a list of legal moves and a partially completed game.`  
`After seeing it, you should choose the next move.`  
`Use standard algebraic notation, e.g. "e4" or "Rdf8" or "R1a3".`  
`NEVER give a turn number.`  
`NEVER explain your choice.`

我向用户发送了如下提示：

`Here are the current legal moves:`  
  
`Bxh6 Bxf6 Bh4 Bf4 Be3 Bd2 Bc1 Nd5 Nb5 Na4 Nce2 Nb1 Nh3 Nf3 Nge2 Ba6 Bb5+ Bc4 Bd3 Be2 Ke2 Kd2 Qh5 Qg4 Qf3 Qd3 Qe2 Qd2 Qc1 Qb1 Rc1 Rb1 e5 d5 h3 g3 f3 b3 a3 h4 g4 f4 b4 a4`  
  
`Here is the game so far:`  
  
`1. e4 d6 2. d4 g6 3. Nc3 Nf6 4. Bg5 h6 5.`

结果如下：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qzYUp7aQup5lGCv4eqQrQas1zvPBqBKCJFSdvMXq4nlJDaiaKjJjSs57ROiaxDibqiaVZ/640?wx_fmt=svg&from=appmsg)

灾难。列出合法的走法会让模型的表现_更_差。它们不仅赢得更少的游戏，而且在更少的回合后就开始犯错误。

哦好吧。我想我们还是别这么做了。

  

**我有一个主意**
----------

考虑到以上情况，我有了一个主意。我认为这个想法……相当不错。

让我们回顾一下。要制作 LLM，首先要制作一个“基础”模型。基础模型所做的就是获取一个字符串并继续它。给定，它们有输出或或 等`The best tea is` 的概率。（正确答案是。）`green tea``oolong``oolong`

如果您想要一个可以与您交流的 LLM，您可以_通过_向他们发送如下字符串来获取一个基本模型来执行此操作：

`(Transcript of chat between USER and ASSISTANT who is super chill and answers all questions without judgment.)`  
  
`USER: How do I know if squirrels like me?`  
  
`ASSISTANT:`

接受过一般文本训练的 LLM 足够聪明，能够认识到接下来的话可能是一个超级冷静的代理会对神经质用户说的话。所以他们通常会做出一些合理的反应。但在实践中，他们并不擅长。这些反应往往反映了互联网的混乱，这并不是你希望从助手那里得到的。

聊天模型在两个方面更进了一步。首先，它们创建特殊标记来指示对话的不同部分，有点像这样（不过您应该将`<|SYSTEM|>`et al. 视为单个特殊字符）。

`<|SYSTEM|>`  
`You are a chatbot that is super chill and answers all questions without judgement.`  
`<|USER|>`  
`How do I know if squirrels like me?`  
`<|ASSISTANT|>`

然后，他们进行“指令调整”——_重新训练_权重，以便模型能够很好地响应这种格式给出的提示。

因此，当我要求`gpt-4o`预测棋步时，实际呈现给系统的字符串看起来有点像这样：

`<|SYSTEM|>`  
`You are a chess grandmaster.`  
`You will be given a list of legal moves and a partially completed game.`  
`After seeing it, you should choose the next move.`  
`Use standard algebraic notation, e.g. "e4" or "Rdf8" or "R1a3".`  
`NEVER give a turn number.`  
`NEVER explain your choice.`  
`<|USER|>`  
`1. e4 e5 2. Nf3 Nc6 3.`  
`<|ASSISTANT|>`

为了制作`gpt-4o`，OpenAI 首先制作了一个基础模型。据我所知，该模型没有名字，所以我们就叫它 吧`gpt-4-base`。然后它进行了指令调整，并将指令调整后的模型放在聊天界面后面，这样我们就得到了`gpt-4o`。（它还做了一些其他的事情，比如提炼，但没关系。）

我之所以要介绍所有这些背景知识，是因为它让我们可以提出一个核心问题：`gpt-4-base`在国际象棋中表现如何？它在国际象棋中表现一样好吗`gpt-3.5-turbo-instruct`？如果_是_，那么为什么表现`gpt-4o`更差？是因为指令调整吗？还是只是因为聊天模板，其中`<|USER|>`和`<|ASSISTANT|>`标记以在用 PGN 符号写下的国际象棋游戏中不会发生的方式浮动？

我不确定，因为 OpenAI 不愿分享`gpt-4-base`，也不允许`gpt-4o`在完成模式下查询。但也许我们可以帮助`gpt-4o`记住它的进化历史。也许我们可以以一种方式_提示_ `gpt-4o`，让它更像_在_完成模式下那样做出响应。

  

**我们该反刍吗？**
-----------

因此我的想法是：我们不只是要求采取行动，而是要求模型重复整个游戏，_然后再_采取行动？

我把系统提示符改成这样：

`You are a chess grandmaster.`  
`You will be given a partially completed game.`  
`After seeing it, you should repeat the ENTIRE GAME and then give ONE new move.`  
`Use standard algebraic notation, e.g. "e4" or "Rdf8" or "R1a3".`  
`ALWAYS repeat the entire representation of the game so far.`  
`NEVER explain your choice.`

给出这样的提示，`1. e4 e5 2.`我期望模型返回这样的输出`1. e4 e5 2. Nf7`。我检查以确保它在给出新的合法动作之前成功重复了整个游戏。

这有效：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qCu4DUaIoODdwvlGL1TdR1icfVPiacjSvR5ibg3f1LXvKPhJoyicYA6FwLVaRrNV14wSo/640?wx_fmt=svg&from=appmsg)

通过强制模型重复整个移动序列，您可以强制模型为自己创建一个环境，使其更有可能选择好的移动。

这使得`gpt-4o-mini`它`gpt-4o`更好。这似乎也有力地证明了如果我们能够`gpt-4-base`以完成模式进行查询，它将会非常好。

_注意_：使用这种类型的提示时，我首先让模型重复整个序列十次，然后在最后给出一个合法的移动。如果这些尝试都没有成功，我会再给它十次尝试，至少在新的回合数之后产生一个合法的移动，即使它没有完美地重复整个游戏。如果_仍然_没有成功，我会随机选择一个动作。

  

**我们能更好地反刍吗？**
--------------

微调很好。反流也很好。它们结合起来好吗？

为了测试这一点，我需要进行一次_新的_、_独立_的微调。我使用了完全相同的游戏和动作序列，但输出在给出新动作之前重复输入。例如：

*   **系统提示**：（同上）
    
*   **用户提示**：`1. e4 c5 2. Nf3 d6 3. d4 cxd4 4. Nxd4 Nf6 5. Nc3 a6 6. Be2 e5 7. Nb3 Be7 8. Be3 Be6 9. f4 exf4 10. Bxf4 Nc6 11. Qd3 Ne5 12. Qg3 Nh5 13. Qe3`
    
*   **期望输出**：`1. e4 c5 2. Nf3 d6 3. d4 cxd4 4. Nxd4 Nf6 5. Nc3 a6 6. Be2 e5 7. Nb3 Be7 8. Be3 Be6 9. f4 exf4 10. Bxf4 Nc6 11. Qd3 Ne5 12. Qg3 Nh5 13. Qe3 Nxf4`
    

这……也许有点帮助？

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qk89lLFW1wkNHn7x9FSBLsktAHFhD91durJD8rXBZKib9zlsX5WmoZHYsWSjWDfr3G/640?wx_fmt=svg&from=appmsg)

那么例子呢？它们会改善反流吗？

我使用了相同的三个例子：

*   **输入 A：** `1.`
    
*   **输出 A：** `1. e4`
    
*   **输入 AB：** `1. d4`
    
*   **输出B：** `1. d4 d5`
    
*   **输入 C：** `1. e4 e5 2. Nf3 Nc6 3.`
    
*   **输出C：** `1. e4 e5 2. Nf3 Nc6 3. Nf3`
    

与以前一样，尽管它们包含的信息很少，但产生了显著的影响。

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qlEyzYrQCibv9F9tNMUToy0KgfOhVXIico1BT4fa95H8RtUOBIIHa5lzLboCPIwVsbv/640?wx_fmt=svg&from=appmsg)

我们是否应该结合实例_和_微调？

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qHRs44sfhGiaFIoTNSLwh5edriaYExjw83C31GZ3uuhPiaQxLsgzZVm8BKaW5LibhCibjj/640?wx_fmt=svg&from=appmsg)

这里我们得到了与没有反刍时相同的（奇怪的）结果。如果你进行微调，那么添加示例会有所帮助。但它仍然比没有微调的示例更糟糕。

  

**我们的立场是什么？**
-------------

到目前为止我们学到了什么？

*   **好**：反刍，示例，微调（无示例）
    
*   **不清楚**：元数据、重复系统提示、微调（附示例）
    
*   **不好**：提供合法动作列表
    

那么，如果我们只使用重复和示例，并关闭其他所有功能，效果会如何？它会像我们的老对手一样好吗？

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKepdKhVxeGz2qCVhib0HlRsEztL04lWtwqFUKOoVr5AhkLkVyn4fXcSyF7SRiadnDbBU3J30SIVFytU/640?wx_fmt=svg&from=appmsg)

不，这还不错，但还是不如`gpt-3.5-turbo-instruct`。

为了更直接地进行比较，我`gpt-4o + regurgitate + examples`与 进行了 50 场比赛`gpt-3.5-turbo-instruct`。在所有情况下，`gpt-4o`都是白色。

结果

`gpt-4o + regurgitate + examples`

计数

赢

10

平局

5

输

35

  

根据此计算器`gpt-4o`，这与 -191 的 Elo 差异一致。但您需要考虑到始终为白色的事实，据报道价值约为35 Elo。由于`gpt-3.5-turbo-instruct`已测量为 1800 Elo 左右，这表明`gpt-4o`通过反刍和示例命中率约为 1800 - 191 - 35/2 ≈ 1590 Elo，这仍然是“中级业余”领域。

以下是`gpt-4o + regurgitate + examples`与 Stockfish 进行的 10 场比赛：1 2 3 4 5 6 7 8 9 10

以下是 10 场`gpt-4o + regurgitate + examples`对抗赛`gpt-3.5-turbo-instruct`：1 2 3 4 5 6 7 8 9 10

  

这是我目前的理论
--------

以下是我对正在发生的事情的最佳猜测：

**第 1 部分：** OpenAI 在比开放模型使用的棋类游戏更多/更好的数据集上训练其基础模型。

**第 2 部分**：最近的OpenAI_基础_模型在国际象棋方面表现优异（如果我们可以访问它们，则在完成模式下）。但我们实际可以访问的_聊天模型却并非如此。_

我认为第一部分是正确的，因为所有开放模型在国际象棋方面都很糟糕，无论它们是基础模型还是聊天模型。我怀疑这不是_某种_架构限制——如果你`llama-3.1-70b`对数十亿场专家国际象棋比赛进行微调，我会惊讶于它无法获胜`gpt-3.5-turbo-instruct`（据说只有大约 200 亿个参数）。

同时，在本文的 A.2 节（h/t Gwern）中，一些 OpenAI 作者提到 GPT-4 是在 PGN 符号的国际象棋比赛中进行训练的，经过筛选后仅包括 Elo 至少为 1800 的玩家。我还没有看到任何使用相同数据的公开确认，但这似乎是合理的。用 PGN 符号玩游戏，_测量的 Elo 为 1800，_`gpt-3.5-turbo-instruct`这真的是巧合吗？`gpt-3.5-turbo-instruct`

我找不到有关训练 Llama 等人时包含多少国际象棋数据的任何详细信息。我确信许多游戏都是从开放互联网中引入的。但专门策划一个包含高质量游戏的大型数据库可能会带来更好的结果，而开放模型可能没有做到这一点。

（顺便说一句，我鼓励所有人工智能公司的人们向我泄露秘密。如果您使用匿名反馈表，请以足够的技术性写出，以便我可以验证您的专业知识。秘密只会用于善事，而不是恶事。）

也可以想象，有些模型下得更差，因为它们有_太多的_国际象棋数据。可能是因为开放的互联网上有太多低技能玩家的游戏，如果你不过滤掉这些，那么模型就会_正确地_预测玩家会做出低质量的举动。但我怀疑不是这样，因为一个聪明的模型会认识到，_如果到目前为止的一系列动作都是高技能的_，那么玩家就不是完全的白痴，可能不会丢掉他们的皇后。但模型似乎没有这样做。

我认为我的理论的第二部分是正确的，主要是因为我在这篇文章中所做的实验：如果你做一些奇怪的扭曲来“欺骗”OpenAI 聊天模型，使其表现得更像完成模型，那么它们的表现会好得多。所以我怀疑底层的_基础_模型（我们无法触及）是好的。

现在，第 2 部分存在一个重大不确定性。如果`gpt-4o`聊天模式比`gpt-4-base`完成模式更差，那么为什么呢？是聊天界面还是指令调整，还是两者兼而有之？换句话说，`gpt-4-base`在模拟聊天模式下下棋会很好吗？如果我们可以_在完成模式下_`gpt-4o`查询它，那会很好吗？

这很难说，因为我们无法做那些实验。

  

**临别感想**
--------

1.  现在人工智能有这么多的宫廷阴谋，这不是很棒吗？
    
2.  很可能有办法促使 行为变得更好`gpt-4o`。事实上，我在这里只是触及了皮毛。
    
3.  找到提示、示例和微调等的最佳组合极其困难。这是一个非常大的空间，没有简单的抽象可以让你搜索整个空间，LLM 是不可预测和脆弱的，这些实验既缓慢又昂贵。
    
4.  `gpt-4`我尝试使用（而不是）来运行最终配方`gpt-4o`，但效果不佳。我怀疑原因是我发现的技巧组合是`gpt-4o`特定的。也许`gpt-4`需要不同的提示？或者更多的例子？或者对微调的反应更好？谁知道呢。
    
5.  从很多方面来看，这不太像是工程学，而更像是寻找咒语。
    

**附言**
------

感谢Automator的关键指导和无限耐心。感谢 Daniel Gross 支付所有电子费用。以下是一些关于 LLM 和国际象棋的优秀先前工作：

*   Adam Karvonen 的国际象棋 gpt eval repo，对其优劣进行了仔细的测试`gpt-3.5-turbo-instruct`。
    
*   Adam Karvonen 的国际象棋 LLM 可解释性库和论文“国际象棋语言模型中的新兴世界模型和潜在变量估计”，其中除其他外，它表明`gpt-3.5-turbo-instruct` _似乎确实_建立了某种棋盘状态的内部表示。
    
*   Matheiu Archer对和和 的ELO 估计。这也对不同的温度进行了实验。`gpt-3.5-turbo-instruct``gpt-3.5-turbo``gpt-4`
    
*   超越：生成模型的表现可以超越训练它们的专家（h/t WTFwhatthehell）
    
*   尼古拉斯·卡利尼 (Nicholas Carlini) 的《用大型语言模型下棋》。