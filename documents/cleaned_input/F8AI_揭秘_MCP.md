---
eid: adf2226cbae2
is_stale: false
matched_chains:
- core:HGX
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58gK8qNFETibhGXQTJvhaKIiaFUTYiaHto2pLKJB7bCMYPRbibp9YlLwMI3Q/0?wx_fmt=jpeg)

揭秘 MCP
======

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58071Mf4p1CR3TCklic7xNndsw1PGFDp46ZmhVfibiaqae2xkibVr7IcbYfw/640?wx_fmt=png&from=appmsg)

如今， MCP充斥着我的社交媒体，几乎每 4 篇帖子中就有一篇是关于它的。什么是 MCP？你为什么要关心它？在这里，我会列举一些类比，你可以选择适合你的，而_忽略其他的_。

类比：LLM 的 API 文档
---------------

_**工作原理：**_假设您有一个 API，每次调用时都会向 Liz 请求一份合同草稿。MCP 服务器会告诉 LLM 如何调用您的 API。它有名称、描述、使用时间以及参数，还有一般的提示工程问题，以引出可靠的工具调用。

_**缺陷：**_ MCP 还涵盖了如何调用 API 的细节

类比：这就是 GPT 商店应该有的样子
-------------------

_**工作原理：**_自定义 GPT 通常用于调用 API 和工具，但您只能使用一种工具。您必须打开“请求合同”GPT 才能调用您的 API。使用 MCP，您可以打开_**任何**_聊天并简单地连接“请求合同”MCP 服务器。在这两种情况下，LLM 仍然负责调用您的 API。它明显更好，因为现在 LLM 可以使用**您的所有 API**。

_**缺点：**_它相当不错。它是一种不同的模式，而且技术含量更高，所以很多人可能不喜欢它。

类比：LLM 的 LSP（语言服务器协议）
---------------------

_**工作原理：**_ LSP和 MCP 都解决了多对多问题。对于 LSP 来说，它是 IDE 与编程语言。对于 MCP 来说，它是 LLM 客户端（例如 ChatGPT、Cursor 或代理）与工具/API/应用程序/集成。

_**缺点**_：它相当不错。实际集成在 MCP 中感觉更流畅一些，因为其中很多都是自然语言，但这就是本质。

类比：人工智能的强大工具
------------

_**工作原理：**_电动工具有很多标准接口，比如你可以把任何钻头放入任何钻头中。此外，许多电动工具都有非常相似的用户界面，例如手钻和圆锯都有扳机。

_**突破之处：**_这个感觉有点夸张，但它确实传达了一种能够结合多种工具来完成一项工作的感觉，这很好。

MCP 服务器创意
=========

现有的MCP 服务器有很多，包括 Gitub、Google Maps、Slack、Spotify（播放歌曲）、PostgreSQL（查询数据库）和 Salesforce。其他一些可能是：

*   浏览器使用（加载页面并点击）
*   Microsoft 365（我很想在 LLM 中获得组织结构图）
*   维基百科和文档
*   YouTube
*   电子邮件（主要是搜索和阅读，但也可能发送，🤔也许）

常见问题解答：如何将 MCP 集成到我的企业中？
========================

您可以选择支持 MCP 的 LLM聊天工具，然后配置和连接MCP 服务器。我想您会想要连接您的 wiki、Salesforce 以及一些 CRM 系统。目前，繁重的企业集成需要您的 IT 部门编写一些代码来构建 MCP 服务器。

这是一个 Anthropic 项目，因此 Anthropic 工具都得到了大力支持，而 OpenAI 和 Microsoft 将尽可能长时间地避开它。但服务器很容易创建，预计社区服务器会突然出现。

常见问题解答：为什么？
===========

与 AI 的通用集成。要让您的公司参与进来，您所要做的就是将您的 API 包装在 MCP 服务器中，这样您的应用程序就可以被所有 MCP 客户端（Claude、Cursor、代理等）使用。

常见问题：如果 BIGCO X 出现竞争对手怎么办？谁会获胜？
===============================

拥有更多用户的那个。这是一个协议。哪个更好与它关系不大，关键在于哪个具有最大的网络效应。我押注 MCP，因为它几个月前才发布，而且仍然有很多人关注它。

常见问题解答：我不知道这看起来仍然很难
===================

好吧，也许图表能帮到你

左边是服务器，右边是客户端。您可以根据需要重新绘制箭头。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJUTC6ywu7wwlt9h0eNrk58tCVruiazXYzjzg8xvKYbz2icBEGh6aVwsAiaoNAPYvQFicLaQKOsx9fcJg/640?wx_fmt=png&from=appmsg)