---
eid: 35141ae294ba
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhItxFoFcR5pmfhRQ23icICVjc78H202VIYRibsPdyZwrEXFHU2FrmDKH9523Vf3g6OUqBW966ZFV6lg/0?wx_fmt=jpeg)

LLM 可扩展性 - 生态系统竞赛
=================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

在过去的几天里，我有机会深入了解了 Anthropic 的新模型上下文协议。这是我喜欢称之为_LLM 可扩展性_领域的最新发展。这个领域的重点是，通过创建自己的代理/应用程序，使第三方能够增强和改进 LLM，这些代理/应用程序在特定领域知识方面更加专业。

以一家名为Stripe的小型支付处理公司为例。他们希望让开发人员能够非常轻松地安装他们的产品，因此他们决定构建一个 AI 代理，该代理将：

1.  1\. 获取 Github 存储库的上下文
2.  2\. 更改文件
3.  3\. 根据 Stripe API 日志进行测试，查看安装是否成功
4.    
    

现在 Stripe 希望在任何使用 LLM 的地方都能实现这一点。这可能包括 openai.com、claude.ai、VSCode、cursor、girlfriend.ai、github.com、codium，这个列表还在继续。这些都是 Stripe 需要集成的不同客户端。Stripe 仅有 7000 名员工，当然没有足够的带宽来单独处理与所有平台的集成。即使他们可以，他们也是一家支付处理商，不想转移他们的核心重点。

MCP 拯救了小型初创公司 Stripe！ 
======================

在做出草率决定将 Stripe 的 100% 员工重新分配到为这些客户构建代理之前，Stripe 的一名管理员发现了新颖的模型上下文协议。很快，Stripe 意识到，他们不必为每个客户构建代理，而是可以构建一个可以在任何地方工作的代理。太好了！Stripe 得救了！

现实 
===

MCP 是全新的（在我写这篇文章的时候，它两周前才发布）。因此它的采用有限。以下是目前支持 MCP 的客户端（截至 12/10/24）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhItxFoFcR5pmfhRQ23icICVjxefRXOLKLREbFVZbmjj9V3LNBtzH4tq2Vtdrl9cA57LfPLGDjc1j6Q/640?wx_fmt=png&from=appmsg)

这是一个好的开始，但是 Stripe 要想被拯救还需要一段时间。

生态系统化 
======

归根结底，Anthropic 发布此协议是因为他们希望 Claude 能够从专业代理中受益。话虽如此，在 Claude 之前，已经有人多次尝试引入 LLM 扩展的想法，让我们来看看其中的一些。

通用技术 
-----

2023 年 11 月 6 日，OpenAI 推出了 GPT。它被誉为 OpenAI 的“应用商店”，是首批支持 LLM 可扩展性的提供商之一。GPT 很酷，在某些情况下，它提供了一个稍微更有用的 ChatGPT 版本。例如，徽标制作器 GPT比基础 ChatGPT 提供了很好的实用性。还有成千上万个其他 GPT，但_我猜测_这不是他们想要的赚钱市场。他们承诺采用收入分享模式，但据我所知，这似乎并没有取得很好的效果。

无论如何，让我们来看看这个 LLM 可扩展性尝试的优缺点。

**优点**

**缺点**

做法很简单，只需 5 分钟

严重缺乏可定制性

基本工具调用（OpenAPI 规范）

可发现性/可见性有限

内置默认功能（代码解释器、Dalle 等）

仅支持 chatgpt.com (1 个客户端)

免费使用（不创建）

与常规 ChatGPT 并没有什么不同

因此，OpenAI 的可扩展性平台在易用性方面做出了一些扎实的尝试，但并没有在其生态系统中提供足够的灵活性来使其值得构建很酷的东西。

Github Copilot/VSCode 
----------------------

Github Copilot / VSCode 或许是目前世界上绝对最有能力构建强大生态系统的公司。他们的用户群是一群开发人员（非常愿意尝试新事物），他们实际上拥有从运行推理的模型到人们编写代码的 IDE 的整个堆栈。不幸的是，他们仍然作为微软旗下的独立实体运营，这意味着他们分别开发功能。尽管如此，他们在 LLM 可扩展性游戏中仍然是一个强有力的竞争者！

_注意：Github Copilot扩展和VSCode Chat扩展是两个单独的 LLM 扩展路径，但为了简单起见，我采用了它们功能的结合。_

**优点**

**缺点**

VSCode 和 Github 市场自然安装量稳定

挑战创造

高度可定制

安装体验不直观

扩展可以在 copilot 所在的任何地方工作（即 VSCode、Jetbrains、VIM、Github.com 等）

可发现性/可见性有限

强大的社区支持

Github 扩展和 VSCode 聊天扩展之间缺乏流畅性

Github / VSCode / Azure 生态系统非常强大。 像这样的命令`"create me a PR with this fix"`更容易构建

需要 Copilot 订阅才能使用

与模型无关（支持 Azure 的大多数模型）

  

自由创建（而非使用）

  

强大的客户支持

  

Github / VSCode 在 LLM 扩展领域做出了非常有趣且强大的贡献。这些扩展似乎正在获得一些坚实的发展势头，但在被广泛采用之前仍需要进行一些改进。

MCP 
----

将此协议作为人择协议的“扩展”有点不公平。但我想制作一个关于 MCP 的利弊表，所以它如下：

**优点**

**缺点**

理论上，任何人都可以采用（例如Replit）

挑战创造

高度可定制且可通用

安装体验非常不直观

适用于上面列出的几个不同的客户端^^

可发现性/可见性非常有限

强大的社区支持（但社区很新）

中等客户支持

免费创建和使用（有限制）

  

与模型无关

  

现在，本文不讨论协议本身的优缺点，而是讨论构建 MCP 服务器的好处。正如您所见，它是一款非常强大的产品。在接下来的几个月到几年里，我们将看到该协议能够实现多少承诺，但看到经过深思熟虑的尝试统一和推广 LLM 可扩展性令人兴奋。

后记 
===

如果您不知道的话，我对 LLM 可扩展性领域非常看好。我希望它成为一种新的“应用商店”，Stripe、Sentry、Twillio 等公司都受到激励，将代理构建到这些 LLM 客户端中。我相信这些尝试将在未来改变应用程序。我不知道它们会变成什么样子，但我确信 LLM 将发挥重要作用。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhItxFoFcR5pmfhRQ23icICVj24GyfibKrFIrPGYkUHhCHlE8CMWRmBlvSw5a4VheoIacibHwGh2Q8TbQ/640?wx_fmt=png&from=appmsg)