---
eid: 5883e7526ca5
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiayUof1ibSBianyWZ79pSxDbzcZ5TMH5UszFoeG3WicVrgKNug8vKiboeMoA/0?wx_fmt=jpeg)

现在，超过五分之一的 Show HN 帖子与 AI 相关，但获得的投票或评论却不到一半
===========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiaLQI6wwvjI3pAR4mqH15iboaGOu4YOyDicJKW034kmFLOpKJX4o35MxiaQ/640?wx_fmt=png&from=appmsg)

今天早上之前，我脑子里根本没想过写这篇文章。但当我翻看“新帖”页面时，我比平时更厌倦那些跟AI相关的Show HN帖子了。我确信这类帖子的数量正在成倍增长，想要找到证据。我的草坪上到底比去年多了多少AI垃圾？

坦白说：我不是数据专家。下面的所有内容都是我凭空想象的，没有经过仔细的组织和思考。当时我心情很不好，喝了咖啡，只想逃避工作。我最希望的就是有人能指出我的 SQL 查询中某个愚蠢的错误，正是这些错误让下面的所有内容都变得毫无意义。

我对讨论人工智能（LLM，随便什么）的价值不感兴趣。主要是因为我并不像这篇文章说的那么讨厌它！我用 Cursor + Claude 创建了这篇文章里的 Chartjs 可视化，该死。我讨厌的是，一篇 Show HN 帖子被用来展示某人的辛勤工作或热情项目。在我看来，这完全证明了这种自我推销是合理的。

但自从聊天机器人编程出现以来，新页面就越来越感觉像一堆低效垃圾。想用 PDF 聊天就用 PDF 聊天，想干嘛就干嘛，认真的！千万别发到 HN 上。

解决了这个问题后，我使用了Hacker News BigQuery 数据集和一些基本的 SQL 查询来回答一些简单的问题。

Show HN 帖子的数量是否有所增加？
--------------------

这是关于编程聊天机器人如何影响Show HN帖子频率的最广泛、最不具体的指标。编程机器人让编程变得简单，所以数量就上升了？没错，Show HN帖子的总数看起来呈上升趋势。

这是我运行的 SQL 查询：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiaXiaKQKQ58Xs3U236YiaeyqyogT2j2GWKvf7d47vtFRwfC1m9eBMtTsHQ/640?wx_fmt=png&from=appmsg)

以下是截至 2025 年 7 月 3 日曼谷时间上午 10 点的输出：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiaibZ0bLVklDJdZlCbghLGOGpyUbSpD5IoL8ff91EfIYUmboMhyaWb2eA/640?wx_fmt=png&from=appmsg)

显然，2025 年的数据仅代表了全年的 50.41%。如果我们估算 2025 年剩余时间的 Show HN 帖子数量（12,500\*.9837），则图表如下所示：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiasiav3DibQWsmP4J5TibJJAGdKT7VsJKguGsXDKoZDt2jcV57jVZtV88Cw/640?wx_fmt=png&from=appmsg)

趋势线确实更陡峭。但我原本预计2018年（11,130篇帖子）和2023年（14,062篇帖子）之间的差距会更大。

此外，可能是由于新冠疫情的外部因素，2020 年的帖子数量（16,899 个）超过了 2023 年的（14,062 个），几乎与 2024 年的（17,618 个）一样多。

所以我觉得2024年的情况还不足以让我去核实数据，而2025年的情况确实如此。也许不是因为疫情的双重打击。也许是最近情况变得更糟了。

Show HN 帖子中有多少百分比提到了 AI？
------------------------

此时此刻，我必须正视Show HN帖子泛滥成灾的真正困扰。对我来说，问题的核心在于，没有某种过滤功能（也就是说，拥有一个可用的工具就不再意味着需要付出大量劳动和努力）的自我推销是糟糕的。

我乐意接受有人构建一个新颖/有趣的 ChatGPT 包装器，它需要“实际”的工作（即不使用 AI 生成的代码）。但从 Show HN 的帖子来看，这很难判断，所以我只能做个大概的概括。

我大胆假设，标题中带有“AI”、“AI”或“GPT”以及 URL 中带有“.ai”或“gpt”的帖子，其人工成本比不包含这些关键词的帖子要低。以下是我使用的 SQL 查询：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiablc2P0Ym8Bjm71VykUKEIBV7DUlIERJ2Ldqyv7Q3hu0T8YzvztaDHg/640?wx_fmt=png&from=appmsg)

我对杰克一点也不惊讶：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiauIB8ibLWozakyVia1KL0TyX24ojwgORSQN3vFt6oajh3V1wSEBxEzhVw/640?wx_fmt=png&from=appmsg)

嗯，证明自己的观点感觉真好。

想要更多？以下或许是最能体现我烦恼的图表：\[AI 显示 HN 帖子数\] / \[显示 HN 帖子总数\] 的图表：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiaYw8391NVUqoebopWPPaoKNbx7sOQChe2Y4XzJVGiaic569x7HhXPRgEQ/640?wx_fmt=png&from=appmsg)

这不是我所说的洪水、暴雨或雪崩。这是一场地震，一次断裂。2022年平静，2023年五级火警。

2018年，每63篇Show HN帖子中就有一篇与AI相关。到2025年，这一比例预计将超过每4.6篇帖子中就有一篇。嗯嗯。

但社区的感受如何？也许有一大批 HN 用户希望 AI 能践踏他们的草地。

Show HN 帖子获得的投票是否越来越少？
----------------------

这个问题充满了各种盲点。我不清楚 Hacker News 上注册用户数量的任何公开数据，这意味着我们无法知道点赞数相对于总用户群或月活跃用户的数量。而且，似乎也没有任何关于点踩数的数据。

所以，如果“Show HN”帖子的平均得分更高，这可能意味着它们总体上比以前更受欢迎，或者说，它们比以前获得了更多踩，但由于大量新的、支持 AI 的 HN 账户涌入，它们仍然获得了更高的得分。或者完全是其他原因。咖啡因的药效已经消退，所以我打算继续用不完整的数据继续研究。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygiasX4OC43kGyMPMlrGzjGA6hu1rBvicQ0KfDM04Noz44q9cWcLNZd4mNg/640?wx_fmt=png&from=appmsg)

所有 Show HN 帖子的积分在 2022 年之前都比较平稳，之后一度飙升，随后又回落至 2017 年的水平。

标题/URL 中包含 AI/GPT 的 HN 帖子也遵循了类似的路径，但得分始终低于不包含 AI 的标题。除了 2017 年，那一年似乎是.ai 顶级域名商业化的年份。除非有人能找出任何漏洞，否则我的恼怒似乎都是有道理的。好极了！

AI Show HN 帖子会获得更多评论吗？
----------------------

平均评论数比净总分还要模糊，但这又有什么关系呢：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL5SFW9FMcuryHlL2zsqygia7eibLiaUjunpOVpgkMCw4iacAmRAicuzd4tO0ktsVwKiagoBNYRw1jvIvYg/640?wx_fmt=png&from=appmsg)

此处的数据与净总分相似。与 AI 相关的 Show HN 帖子平均评论较少。基本上没有口水战。这两个类别在 2022 年均有所上升，之后每年都在下降。不过，与净总分数据相比，还是存在一些细微的差异：

*   与积分不同，2017 年 AI Show HN 帖子在评论方面的表现比普通帖子更差
*   2020 年 AI 帖子比非 AI 帖子引发了更多讨论
*   2022 年 AI 帖子的评论比非 AI 帖子少
*   2024/2025 年的人工智能和非人工智能职位似乎都持续低于 2017/2018 年的基线。

基本上，自从 ChatGPT 以来，与人工智能相关的帖子就变得越来越少。

tl;dr 更多 AI Show HN 帖子，更少投票和评论
------------------------------

这些数据并不令人意外，当然也并非完美。这些统计中包括一些 Show HN 帖子，它们包含 AI 或 GPT 关键词，但实际上是反 AI 的。然而，反之亦然。

应该做点什么改变吗？我不知道。取消 Show HN 似乎解决不了任何问题。在我看来，禁止或限制与 AI 相关的推广并不能真正解决问题的根源。说到底，这只是一件让我恼火的事情。有数据可以参考，让我感觉没那么疯狂。这多少有点帮助。

  

ryanfarley.co