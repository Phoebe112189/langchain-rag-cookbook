---
eid: 6d6a724f7756
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEDVhOzTiaiatVCkOFYyaJaKsQFJIBgzgj9XmqS4RWuAjJqzwAXD7UUPww/0?wx_fmt=jpeg)

如果 MCP 是 AI 代理的 USB-C，那么 A2A 就是它们的以太网
=====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEGnibDWibNIyTQib22aIdN6aaaaMpp1FH6icmsTXAfibdKhOpiaML7WwM0I6w/640?wx_fmt=jpeg&from=appmsg)

我们几乎对所有事物都有协议和标准。如果我们能就技术之间如何沟通达成一致，通常就会很有帮助。所以，第一批管理代理人工智能的协议的出现只是时间问题。

Anthropic 的模型上下文协议 (MCP)，无论好坏，都是这些协议中比较知名的。MCP 于去年推出，它使得模型更容易连接到外部数据存储、API 以及其他功能和工具；但它也为新一波安全威胁打开了大门。

然而，MCP 并非唯一一个发展势头迅猛的以 AI 为中心的协议。在今年 4 月的 Google I/O 开发者大会上，巧克力工厂发布了其代理到代理 (A2A) 协议。从表面上看，MCP 和 A2A 听起来确实很相似。它们共享类似的客户端-服务器架构，使用许多相同的底层消息传递和传输协议，而且尽管相对不成熟，却获得了业界的大力支持。

你可能会以为这又是一场 VHS 和 Betamax 标准之争，两大 AI 巨头争夺谁的协议将占据主导地位。但实际上，MCP 和 A2A 解决的问题截然不同，围绕它们的许多困惑都源于对 AI 代理究竟是什么的模糊定义。所以，让我们来理清一下这个问题。

从高层次来看，代理通常非常简单：它们通常具有某种模型，负责解释信息并做出如何处理信息的决定。该模型可以访问各种函数或工具来检索或执行这些任务。 

例如，日志代理可能会使用某个工具定期轮询 API 端点以获取日志。如果检测到异常，它可能会使用另一个工具生成支持工单，供人工操作员审核。如果这些代理足够可靠，或许就能通过工资、医疗保健和病假等措施淘汰掉一些令人讨厌的员工。虽然早期试验表明代理还有很长的路要走，但各大科技公司已经在制定优先裁员计划。

制定更完善的智能体间通信协议或许能帮助他们实现这一目标。而这正是 MCP 和 A2A 发挥作用的地方。早在四月份，我们就深入探讨过MCP，简而言之，该协议是“一个用于连接 AI 系统和数据源的通用开放标准”。

换句话说，MCP 为模型提供了一种与现有资源（例如 SQL 数据库、Kubernetes 集群或现有 API）交互的标准化方式。该协议遵循标准的客户端-服务器架构，信息使用 JSON-RPC 进行交换，并根据具体用例通过 Stdio、HTTP 或 SSE 进行传输。

![以下是 MCP 架构的概览。图片来源：modelcontextprotocol.io](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEsG5VakfGOALOVaYw2yM09lWgZfBQNkTia2zAI72GlOLFdNSxINHcLZA/640?wx_fmt=jpeg&from=appmsg "以下是 MCP 架构的概览。图片来源：modelcontextprotocol.io")

这是 MCP 架构的概览。图片来源：modelcontextprotocol.io 

这里重点在于，MCP 旨在通过以标准化方式公开模型和工具的功能，从而促进它们之间的通信。正因如此，Anthropic 将 MCP 描述为 AI 版 USB-C。但正如我们之前所探讨的，它只是众多实现方式之一。例如，LangChain 中就可以实现类似的功能。

如果说 MCP 类似于 USB，那么 A2A 则有点像以太网。A2A 也使用 JSON-RPC、HTTP 和 SSE，但它的目的是促进代理之间的通信。

![以下是 Google A2A 协议工作原理的详细说明。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJe6ibO4juW5ZQJWS7gSLsWEAwFGg0WOpRedkRcmrn5Qcb89EuETN1j22eDy0AXerQicXevN8rZficsQ/640?wx_fmt=png&from=appmsg "以下是 Google A2A 协议工作原理的详细说明。")

这是 Google A2A 协议工作原理的详细说明

这些通信遵循着相当可预测的路径，始于发现阶段，系统中的代理实质上会交换名片，其中包含他们的姓名、职责、联系地址以及如何进行身份验证。这些代理卡片还包含可选功能的详细信息，例如通过 SSE 进行流式传输数据，以及他们可以提取或返回的格式类型（例如文本、图像、音频或视频）。

现在代理彼此感知，它们可以互相发送任务，其中一个代理充当客户端，另一个代理充当服务器。然而，需要注意的是，这些角色并非固定不变，代理可以根据具体情况充当客户端或服务器。

任务创建后，代理服务器会返回一条消息，其中包含任务 ID，用于跟踪任务进度，这对于运行时间较长的作业来说非常重要。客户端可以定期轮询服务器，或者，如果两者都支持 SSE，服务器可以自动提供进度更新。

这使得任务能够标记缺失的信息，例如用户的电子邮件地址或支持工单的严重性，这些信息可能需要继续进行。任务完成后，结果将以工件的形式从服务器发送到客户端，工件可能包含各种部分，包括文本、图像和结构化 JSON 等。

回到我们之前的例子，日志代理可能会通过 A2A 向另一个可以执行诊断并评估是否可以自动解决或需要人工输入的代理发送支持票。

A2A 背后的一个关键推动力是，真正有用的代理系统将由多个更专业的代理组成，其中一些可能是内部开发的，而另一些则由软件供应商提供。 

就协议而言，A2A 并不关心代理是否使用 MCP 来实现其目标；只关心所有代理是否都使用相同的语言，并清楚地传达其能力、局限性和进度，因为某些任务可能无法实时完成。

自从谷歌今年春季在 I/O 大会上公布 A2A 以来，该协议得到了模型构建者、云提供商和软件供应商的广泛支持，其中包括埃森哲、Arize、Atlassian、Workday 和 Intuit 等。 

在亚马逊、微软、思科、Salesforce、SAP 和 ServiceNow 的支持下，谷歌于 6 月宣布有意将 A2A 协议捐赠给 Linux 基金会。

尽管MCP和A2A迄今为止都得到了科技巨头的大力支持，但人工智能生态系统仍处于起步阶段，而且这项技术的发展丝毫没有放缓的迹象。与此同时，标准机构在快速行动方面缺乏良好的记录，尤其是在对某件事应该如何做或应该定义哪些功能存在分歧时。因此，随着对代理系统的理解加深，新的标准和协议完全有可能出现。

theregister.com