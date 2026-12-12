---
eid: 6ba1b6ace4b5
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyXDnA8h6ribekDP2y24fuko3DErL4gz3DZDIHdT3LNiccgy8uz6JSmHgw/0?wx_fmt=jpeg)

你只需要 Python 就可以制作 AI 代理
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

2022 年，ChatGPT发布，LLM 成为几乎所有技术相关新闻、活动、YouTube 视频等的热门话题。这就像找到了可以让你长生不老的药水的秘密成分。

但Meta并没有让 OpenAI 成为唯一的一家。他们还通过发布我们熟知 和喜爱的_大型语言模型 Meta AI_ 或 _LLaMA_ 开启了游戏。不仅是 Meta，我们在Mistral AI 的朋友也没有闲着，他们还发布了一大堆开源模型，他们的工作成果甚至激励了我制作波斯语LLM, Maral。

但如今，好的 LLM 已经不是什么大问题了。只要在网上随便搜索一下，我们就能轻松找到好的 LLM。为通用或特定目的而制作的基础模型和微调模型、带有推理能力的模型、为程序员制作的模型等。

我们有文本输出，现在我们需要采取行动。这就是我将在这篇文章中讨论的内容，我也很乐意听到你的反馈。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyKSKagaVyUOialcqY8DPwwKocgkzyKagEfx6icVHWiaVrEHO6zuic9IwPwQ/640?wx_fmt=png&from=appmsg)

  

AI 代理为 LLM 增添行动
===============

_嗯，我记得当 iPod touch 或简称为Rabbit R1_ 的临时 Android 仿制品 推出时，他们只是宣传该设备可以在 _Large Action Model_ 或 LAM 上运行。我一直在思考如何修改其中一个开放的 LLM 以使其具有动作？然后我得到了答案。

我们能想到的最简单的事情是针对具有不同音调的不同 API 调整 JSON 输入的 LLM。我认为这就是 _函数调用_ 或 _工具调用_ 。但它仍然有缺点。

假设我使用 AirBnB、Shopify、Amazon、Uber 和 Spotify 的 API 训练 LLaMA 3.2。如果您要求提供 YouTube 视频，会发生什么？您甚至不会遇到麻烦，这对 Rabbit R1（或任何其他竞争对手）等产品来说不是一个好兆头。

后来我熟悉了 _Crew AI_ ，这是一个制作代理的框架。但说实话，我从来不理解这些 _AI 框架_。它们中的大多数都让制作简单应用程序的过程变得过于复杂。但多亏了 Crew AI，我终于明白了什么是 AI 代理。

人工智能代理以 _人类可理解的方式_ 向 LLM 添加操作。例如，当您要求 ChatGPT 创建图片时，它会调用运行 Dall-E 的 API，然后为您提供图像。这就是代理……！（至少在它不叫 Smith 之前）。

无需框架即可制作 AI 代理！
===============

嗯，这是可能的。你只需要 Python 和 OpenAI 的库就可以制作一个代理。首先让我们看看代理是做什么的。代理只是从你那里得到一个提示。比如 _给 John Doe 发一封电子邮件，解释我明天为什么会迟到。_人工智能模型必须理解这里的一些步骤。

首先，它必须调用一个函数来搜索你的联系人列表并找到 _John Doe_ ，然后它必须生成一个文本来解释你迟到的原因。最后一步是通过电子邮件服务器发送电子邮件（可以是私人邮件服务器或 Google 的 Gmail 等提供商）。

另外，您可以使您自己的代理更难一步，并要求它在 GUI 中执行这些操作（基本上您需要使用 Vision 模型来完成此任务）。

让我们用 Python 来实现它。它会很容易，而且你会更好地理解它。

Python 示例
---------

**免责声明：** 由于我在 github 上有一个完整的工作代码示例，因此本博客的这一部分只是一个简单的示例。

第一步是找到一个 LLM。我个人认为任何具有 OpenAI 兼容 API 的提供商都可以完美工作，对于这个特定项目，我使用自己的 LLM，即Jabir 项目。

Jabir 项目是在 LLaMA 3.1 405B 上进行的微调，并在许多不同的任务中证明了自己。如果您不想使用 Jabir LLM，也没关系。您可能更喜欢 OpenAI、DeepInfra或OpenRouter。此外，您可能想要本地化，那么为什么不使用Ollama呢？

好吧，假设您想使用 Jabir 的 API，您需要像这样设置一个 OpenAI 客户端：

    from openai import OpenAI

这就像输入一行代码一样简单！您可能想知道为什么我使用“FAKE”作为 API 密钥？那是在我尝试将 Ollama 的 API 添加到我的代码时，我了解到 OpenAI 库需要 API 密钥的值。

然后，我们需要建立一个简单的代理类：

    class Agent:

这个代理类非常重要。因为它有发生过的事情的记忆。

您可以像这样运行代理：

    sample_agent = Agent("You are a helpful assistant")

现在主要问题是我们如何向该代理添加动作？

具有实际行动的样本代理
-----------

当我研究如何制作没有框架的代理时，我想到将每个动作变成一个 Python 函数，然后让 AI 为我生成一些东西，然后可以将其解析为这些输入。

我将其制作成 jupyter 笔记本的形式，可通过我的Github 帐户获取。您可以编写这样的代理，并且完全独立于框架。

结论
==

大约三年前，我在这里发表了一篇博客文章，名为“我太抠门了，不愿意每月花 10 美元购买 Github 的 copilot，所以我自己做了一个”，这是我生成式 AI 之旅的一个良好开端。虽然我放弃了文本生成很长时间并开始了Mann-E，但我还是通过 Maral 模型回到了 NLP 的世界。

由于我的个人生活变得有些艰难，Maral 被抛弃了，然后我决定启动一个名为Atelier AI 的个性化平台。它可以让您为 Mann-E 模型创建自己的 LoRA。

但当我重启 Jabir 项目时，我觉得 LLM 还不够。这个模型应该是更大项目的基础。这就是为什么我对人工智能代理进行了大量研究，现在我完全清楚自己要做什么。

我很高兴收到博客读者的反馈，了解我们可以使用 LLM 和代理实现哪些可能的想法，因此我礼貌地请求大家参与讨论，让我们共同建设未来。

Muhammadreza Haghiri