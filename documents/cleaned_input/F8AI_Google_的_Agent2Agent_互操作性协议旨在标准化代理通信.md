---
eid: 7fadc64d7228
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJkE9PelnQA6Sfp5iaVXicw5GK0O0vfrt5IF4JV7Zia5fcZajMbY6DLsaicCH0Eqib4IXE0Swemw2AYC8Q/0?wx_fmt=jpeg)

Google 的 Agent2Agent 互操作性协议旨在标准化代理通信
====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![图片来源：VentureBeat 与 Midjourney 合作制作](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJkE9PelnQA6Sfp5iaVXicw5GnfaFGBHsUECgFR2fjr1zED0LA4MarX2Cz7KZUfq41L3eRZ91Jl2iaBw/640?wx_fmt=png&from=appmsg)随着组织开始构建代理网络，人工智能代理之间的互操作性正在逐渐获得关注。 

在过去的几个月里，至少出现了两种代理互操作性标准：  Anthropic 的 模型上下文协议 (MCP) 和 由思科牵头的集体制定的 AGNTCY。随着代理（尤其是那些建立在不同框架和大型语言模型 (LLM) 上的代理）相互通信并更全面地了解企业数据的重要性日益凸显，另一种新的协议正在争夺采用。

今天， 谷歌 推出了一种名为 Agent2Agent（或 A2A）的新型互操作协议，希望该协议能够成为行业标准。

Agent2Agent 与 Atlassian、Box、Cohere、Intuit、LangChain、MongoDB、Salesforce、SAP、ServiceNow、UKG 和 Workday 等 50 多家公司合作，旨在成为代理和 AI 应用程序的 互操作性语言。

Google Cloud 商业应用平台副总裁兼总经理 Rao Surapaneni 在接受 VentureBeat 独家采访时表示，A2A 让不同专业和数据节点的代理更容易获得所需的上下文。 

Surapaneni 表示：“每个人都有特定的专长，因为他们拥有一个数据节点或逻辑节点，或者当前的用户群专注于该特定任务。你期望这些框架能够以非常专业的重点发展。如果我是客户，并且正在部署这些多个平台和多个框架，我不希望在它们之间做旋转椅式切换。”

Surapaneni 表示，谷歌与 50 多个合作伙伴和客户合作的部分原因是希望 A2A 能够“以企业级、安全和可信赖的方式进行互操作”。

基于现有标准
------

A2A 促进了 Google 所谓的客户端代理和远程代理之间的通信。客户端代理制定并传达来自最终用户的任务，远程代理则根据该任务采取行动。 

谷歌在另一篇博客文章中表示，A2A 依赖于基于该协议构建的几个关键功能。

*   **能力发现**：代理可以通过 JSON 格式的代理卡“宣传其能力”，以便客户端代理可以确定最佳的远程代理来完成任务。
*   **任务管理**：确保代理之间的通信仅面向完成请求并定义任务的生命周期。
*   **协作**：围绕上下文回复、工件（任务输出）或指令发送消息。
*   **用户体验协商**：指定代理正在读取的内容类型和格式。 

Surapaneni 表示，谷歌将 A2A 设计为一种开放协议，这意味着更大的开源社区可以为 A2A 项目做出贡献并提出代码更新建议。 

“我们将其作为一项由社区驱动的、真正开源的项目开放，”他说。“虽然它有一个治理委员会，但我们确实希望它真正开放，并由社区驱动。”

在开发 A2A 的过程中，谷歌专注于让代理能够“以自然、非结构化的模式工作，即使它们不共享内存、工具和上下文”。该协议还建立在 HTTP 和 JSON 等现有标准之上，因此更容易与现有技术栈集成，并且默认情况下是安全的。 

互操作性协议的兴起
---------

当然，A2A 并非市场上唯一的互操作性协议。AGNTCY 由思科、LangChain、Galileo、LlamaIndex 和 Glean 联合开发，旨在创建代理之间的标准通信方式。LangChain 也是 Agent2Agent 的合作伙伴，它开发了代理协议。微软更新了其 AutoGen 框架，以帮助创建可互操作的代理。 

另一方面，包括微软在内的许多公司已经接受了MCP。甚至谷歌也通过其新的代理开发工具包（Agent Development Kit）增加了对MCP的支持。Surapanenin保证A2A将与MCP并行运行。 

“我们认为 MCP 和 A2A 是互补的功能，”Surapaneni 说道。“我们看待 Agent2Agent 的方式是将其置于更高的抽象层，以使应用程序和代理能够相互通信。因此，可以将其视为一个分层堆栈，其中 MCP 与 LLM 协同工作，处理工具和数据。” 

Surapaneni 并未拒绝与其他致力于代理互操作性协议的联盟合作。他表示，A2A 始终欢迎新成员加入，并且该协议将是一个动态代码，会根据社区的建议和需求不断更新。 

“我们将研究如何与所有协议保持一致，”苏拉帕尼说。“总会有一些协议包含好的想法，我们想弄清楚如何将这些好的想法都纳入进来。”

互操作性需求出现 
---------

组织和人工智能公司一致认为，世界将运行在多种人工智能模型上，而不是由一种模型统治所有模型，因此代理也将建立在不同的语言和框架上，这是有道理的。 

然而，一个全面实现的代理商生态系统需要代理商与其他公司的代理商沟通。但这说起来容易做起来难。行业标准的制定通常需要时间，并且需要得到大量公司的认可。 

如果 A2A、MCP 或 AGNTCY 希望成功地为所有 AI 代理创建一种标准方式，无论它们是谁构建的或它们建立在哪个框架上，都必须进行大规模采用和部署。 

Surapaneni 承认，即使有超过 50 个合作伙伴致力于 A2A，但采用率仍未达到临界点。

他说：“所有这些协议都会不断发展，尤其是速率 AI 的变化方式，我们会找到新的用例和场景来解决，以便它能够继续发展。”