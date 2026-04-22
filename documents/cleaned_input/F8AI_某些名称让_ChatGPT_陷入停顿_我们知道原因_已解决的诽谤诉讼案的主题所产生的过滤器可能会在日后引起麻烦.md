---
eid: d4ffa946ae2a
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPclh1uuviaKxhaftprzV6SzhBdTJkzbhK4zAcibv1GxicfStq3EvmVJCzA/0?wx_fmt=jpeg)

某些名称让 ChatGPT 陷入停顿，我们知道原因：已解决的诽谤诉讼案的主题所产生的过滤器可能会在日后引起麻烦
=======================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPhHz6TibVeU8u8r81LEKOuAMaCTIF4tJ3GVN16L2X9F48r9zodZzFRDA/640?wx_fmt=jpeg&from=appmsg)

OpenAI 的ChatGPT不仅仅是一个带有精美界面的 AI 语言模型。它是一个由一堆 AI 模型和内容过滤器组成的系统，可确保其输出不会让 OpenAI 感到尴尬，也不会让公司陷入法律麻烦（当其机器人偶尔编造出可能对人有害的事实时）。

最近，人们发现“David Mayer”这个名字破坏了 ChatGPT，这一事实成了新闻。404 Media 还发现“Jonathan Zittrain”和“Jonathan Turley”这两个名字导致 ChatGPT 中断对话。我们还知道另一个名字，很可能是去年第一个开始这种做法的人：Brian Hood。下面将详细介绍。

当用户在任何情况下提及这些名称时，都会持续发生中断聊天的行为，这是由硬编码过滤器导致的，该过滤器会在将 AI 模型的输出返回给用户之前对其进行制动。

根据 Ars 的测试，当被问及这些名称时，ChatGPT 会回答“我无法生成响应”或“生成响应时出错”，然后终止聊天会话。这些名称不会影响使用 OpenAI 的 API 系统或 OpenAI Playground（开发人员测试的特殊网站）的输出。

以下是通过社交媒体和Reddit上的共同努力发现的 ChatGPT 破解名称列表。就在发布之前，Ars 注意到 OpenAI 解除了对“David Mayer”的封锁，允许其处理该名称，因此它没有被包括在内：

*   布赖恩·胡德
*   乔纳森·特利
*   乔纳森·齐特林
*   大卫·法伯
*   吉多·斯科扎

这些阻止功能增强了 ChatGPT 的已知限制，包括阻止用户要求其“永远”重复文本——这是谷歌研究人员在 2023 年 11 月用于提取训练数据的技术。

为什么是这些名字？
---------

OpenAI 没有回应我们对这些名字进行评论的请求，但我们知道过滤器的起源，因此，其他名字也可能被过滤，因为人们抱怨 ChatGPT在缺乏关于某人的足够信息时倾向于编造错误的回应。

我们首次发现 ChatGPT 在 2023 年年中撰写有关其诽谤诉讼的文章时，曾提到“Brian Hood”这个名字。在那起诉讼中，这位澳大利亚市长在发现 ChatGPT 谎称自己因受贿而入狱后威胁要起诉 OpenAI，而事实上，他是一名揭露公司不当行为的举报人。

该案最终于 2023 年 4 月得到解决，当时 OpenAI 同意在 Hood 的28 天最后通牒内过滤掉虚假陈述。那可能是第一个 ChatGPT 硬编码名称过滤器出现的时候。

至于乔治华盛顿大学法学院教授兼福克斯新闻撰稿人乔纳森·特利，404 Media指出，他曾在 2023 年 4 月撰写过一篇关于 ChatGPT 对他名字的错误处理的文章。该模型捏造了关于他的虚假指控，包括一个不存在的性骚扰丑闻，该丑闻引用了一篇从未存在过的《华盛顿邮报》文章。特利告诉 404 Media，他没有对 OpenAI 提起诉讼，并表示该公司从未就此事联系过他。

研究互联网治理的哈佛法学院教授乔纳森·齐特林 (Jonathan Zittrain) 最近在《大西洋月刊》上发表了一篇关于人工智能监管和 ChatGPT 的文章。虽然这两位教授的作品都出现在《纽约时报》针对 OpenAI 的版权诉讼的引文中，但使用其他引用作者姓名的测试并没有引发类似的错误。我们还测试了“马克·沃尔特斯”，他是另一个在 2023 年对 OpenAI提起诽谤诉讼的人，但这并没有阻止聊天机器人的输出。

尤其是“David Mayer”的封禁（现已解决）提出了更多问题，这些问题于 11 月 26 日首次在 Reddit 上提出，因为有多个用户都使用这个名字。Reddit 用户猜测与David Mayer de Rothschild有联系，但没有证据支持这些理论。周二，OpenAI告诉《卫报》，将 David Mayer 列入其封禁名单是一个小故障。

OpenAI 发言人告诉《卫报》：“我们的一个工具错误地标记了这个名字，并阻止它出现在回复中，而这本来是不应该的。我们正在努力修复这个问题。”

硬编码过滤器的问题
---------

允许某个名称或短语始终破坏 ChatGPT 输出可能会给某些 ChatGPT 用户带来很多麻烦，使他们容易受到对抗性攻击并限制系统的实用性。

Scale AI 的提示工程师 Riley Goodside 已经发现了攻击者如何通过视觉提示注入“David Mayer”这个名字来中断 ChatGPT 会话，该名字以浅色、几乎难以辨认的字体嵌入图像中。当 ChatGPT 看到图像（在本例中为数学等式）时，它会停止，但用户可能不明白为什么。

该过滤器还意味着，在浏览网页时，例如通过ChatGPT 进行搜索时， ChatGPT 可能无法回答有关本文的问题。如果有人在网站的文本中添加了禁止使用的名称，他们可能会利用这一点来阻止 ChatGPT 故意浏览和处理网站。

然后还有不便因素。阻止 ChatGPT 提及或处理某些名字，例如“David Mayer”，这可能是数百甚至数千人共享的流行名字，这意味着共享该名字的人在使用 ChatGPT 时会遇到更多困难。或者，如果你是一名教师，你有一个名叫 David Mayer 的学生，并且你需要帮助整理班级名单，ChatGPT 会拒绝这项任务。

人工智能助手、LLM 和聊天机器人仍处于早期阶段。它们的使用带来了许多机遇和漏洞，人们仍在每天探索这些机遇和漏洞。OpenAI 如何解决这些问题仍是一个悬而未决的问题。

Benj Edwards