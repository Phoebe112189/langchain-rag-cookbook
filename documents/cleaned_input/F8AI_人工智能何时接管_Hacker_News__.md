---
eid: 907182d0fb53
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJOIEFfGCIdNEjdeJx1gflDm9HAiarib0gLHgk1ZQK5zdxKQFwciaHqvcMwVSmGLs8hb7HS10bqkgYLg/0?wx_fmt=jpeg)

人工智能何时接管 Hacker News ？
======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**![A Writer's Guide to Hacker News | Pith & Pip](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJOIEFfGCIdNEjdeJx1gflDiaatBgPNXfTQXYezcvSTmcMBYO9e8CjLgog0W8mw88icZ6xfPt0udibAA/640?wx_fmt=png&from=appmsg)**

**本月 Hacker News 十大热门帖子中，有三分之一与人工智能相关。**在 2025 年，这不足为奇，但却让我不禁思考，这种情况究竟是从什么时候开始的？是 ChatGPT 吗？还是 GPT-4？此外，随着时间的推移，情绪是积极还是消极？上个月 Hacker News 上这篇相当负面的帖子引发了这些问题，我决定用人工智能来寻找答案。

为了解决这个问题，我发现Hacker News Big Query 数据集维护得相当好，包含了每篇帖子的标题、URL、评分和评论。我决定从 2019 年开始分析，于是输入了几个快速查询，下载了数据（从 2019 年 1 月 1 日到 2025 年 8 月 15 日的 24,910 条热门 10 则新闻），然后开始工作。

我现在可以用简单的关键词分析来回答这些问题，但那样不太好玩。因此，我决定把 Hacker News 上每一篇排名前 10 的文章及其部分评论都输入到 GPT-5-mini 中，让它对它们进行分类。

首先，我需要每个附件网页的 LLM 可读版本。我使用了Jina.ai 阅读器来获取这些版本（由于抓取限制，我尽可能地使用了）。我还将所有顶级评论添加到分类中，以便提供额外的上下文。

下载完所有 Jina 阅读器页面后，我使用OpenAI Batch API处理了每篇 Hacker News 文章的结构化输出分类。我决定生成以下三个字段：

1.  **概括**
    

*   该帖子内容的简短摘要。
*   当标题不够描述时，这会有所帮助，并且可以支持未来低成本的 LLM 分类。

3.  **AI提及**
    

*   它谈论人工智能吗？
*   _（正确/错误）_

5.  **人工智能情绪**
    

*   如果提到人工智能，情绪是**积极的**、**中性的**还是**消极的**？

如果有人想使用我收集的数据进行自己的分析，我将在此处链接 GPT-5-mini 分类数据集，并在此处链接下载的 Jina 页面。

于是我从 Batch API 获取了数据，并开始进行尝试。我发现了一个重大发现——这大概不会让任何人感到惊讶——那就是**Hacker News 上关于 AI 的炒作热度达到了 2019 年以来的最高点**。以下是按季度划分的 AI 相关帖子总数的条形图。目前正处于 2025 年第三季度中期，但如果我们继续保持目前的速度，我们将拥有比以往任何时候都多的十大 AI 帖子：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJOIEFfGCIdNEjdeJx1gflDgU6EYI1LDVICKjay0O6unVRy46pTSzPmWOWcwreyQAXqaAQiaQdXzgg/640?wx_fmt=png&from=appmsg)

此外，如果你知道发布日期，就会注意到**第一次大幅增长并非发生在 2022 年第三季度 ChatGPT 发布时，而是发生在 2023 年第一季度 GPT-4 发布时。GPT** -4 是开发者首次接触高级语言模型，而 Hacker News 的受众主要是开发者，所以这很合理。以下是一张条形图，我们按周分组，并将时间范围缩小到 ChatGPT 和 GPT-4 发布的 52 周。我还在图表上标记了这两款产品发布的周数：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJOIEFfGCIdNEjdeJx1gflDcjoUGibkf4E6zoiasXUJN0x8ptTXZSc9TZQacL4tfnOSD28xquGrCEWw/640?wx_fmt=png&from=appmsg)

就情绪而言，只有一次明显的上涨，而且是在人工智能炒作周期之前。2021  
年第三季度，与人工智能相关的帖子大幅转向负面。本季度，**苹果宣布了名为 NeuralHash 的设备端 CSAM 扫描技术**，引发了人们对隐私的强烈不满。研究人员发现该模型存在碰撞，Hacker News 对此表示不满（看看Hacker News 历史上的这一天）。

但 NeuralHash 甚至还不是 2021 年第三季度的全部故事。在该季度早些时候，**GitHub Copilot 放弃了其第一个研究预览版**，并且其重新发布许可代码的片段广为流传（请查看该季度的这一天）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJOIEFfGCIdNEjdeJx1gflDXFXIVOqEHDtoBg5LaF6rkkx1TNF91Ghs5GJ9aN3j2boibuAHlSzgfdA/640?wx_fmt=png&from=appmsg)

总体而言，在**2816 条被归类为与人工智能相关的帖子**中，_52.13% 的帖子具有正面情绪，31.46% 的帖子具有负面情绪，16.41% 的帖子具有中性情绪。_

到目前为止，2025 年第三季度Hacker News 对人工智能的评价**略显**负面（与上一季度一样，两者差距不大），但我认为这还不足以形成一个主要趋势。不过，我很乐意在几个月后更新这篇文章。

**简而言之**：Hacker News 并没有通过 ChatGPT 或任何消费产品来支持人工智能，而是在 GPT-4 作为开发者工具开放后，人工智能的关注度才有所飙升。Hacker News 对人工智能的讨论比以往任何时候都多，这或许并不令人意外，但令人惊讶的是，自 2021 年苹果 NeuralHash 事件以来，人们对人工智能的情绪基本保持稳定。

Zach Perkel