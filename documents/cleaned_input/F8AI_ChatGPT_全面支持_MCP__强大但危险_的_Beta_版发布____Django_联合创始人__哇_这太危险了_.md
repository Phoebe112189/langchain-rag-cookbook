---
eid: 74792dccee62
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ4bB8tt7DqrFsn9ybdNDpNm3eap9ibcAibjktOIwyeUItC1ndjj584iamK7Jy8kQvdBan3Dhib3eY5pA/0?wx_fmt=jpeg)

ChatGPT 全面支持 MCP，“强大但危险”的 Beta 版发布 —— Django 联合创始人：“哇，这太危险了”
============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ4bB8tt7DqrFsn9ybdNDpNcAIWXy4u20afkgiawrfYBZzcqpsVJdRRWWJn2MpynZxsNOYIN1GjFug/640?wx_fmt=jpeg&from=appmsg)

OpenAI 为 ChatGPT 添加了开发者模式的测试版，为 MCP（模型上下文协议）工具提供了完全的读写支持，尽管文档将该功能描述为危险的。

开发者社区负责人 Edwin Arbus表示：“在开发者模式下，开发者可以创建连接器，并在聊天中使用它们进行写入操作（而不仅仅是搜索/获取）。更新 Jira 工单、触发 Zapier 工作流或组合连接器以实现复杂的自动化。” 初始测试版的局限性在于，开发者模式无法在团队工作区或项目聊天中使用。

Arbus 演示了该功能如何将 ChatGPT 与 Stripe 连接起来，以便 AI 能够根据提示开具发票并发送。执行操作前会有一个“确认”按钮，但对于受信任的 MCP 服务器，可以通过勾选“记住本次对话”选项来禁用该按钮。

用户的反应总体来说非常热烈。“对 MCP 的全面支持将彻底改变开发者的现状。现在，直接在聊天中构建集成和自动化工作流程比以往任何时候都更加顺畅，”一位用户说道。其他用户在 X 上的评论则表示，这项功能“备受期待”，将使 ChatGPT 的“实用性提高 10 倍”，并且“将彻底改变生产工作流程”。 

一些用户遇到了一些 bug，要么是连接器无法正常工作，要么是返回了虚假信息。一位用户将 ChatGPT 连接到 Atlassian 的 Jira 问题跟踪工具，要求其汇总一个问题，并报告说该工具被调用并返回了数据，但“GPT 完全编造了汇总，与 Jira 问题中的内容完全不同。”

更严重的问题可能存在。文档指出，该功能“功能强大但危险，旨在供了解如何安全配置和测试连接器的开发人员使用。使用开发者模式时，请注意提示注入和其他风险、可能破坏数据的写入操作的模型错误，以及试图窃取信息的恶意 MPC”。

![ChatGPT 开发者模式附带安全警告](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ4bB8tt7DqrFsn9ybdNDpNzVoUJhYkZAePCANONgMv1eP96TDWlmFftEwEKVsL9Qa9HIpntm3VDQ/640?wx_fmt=jpeg&from=appmsg "ChatGPT 开发者模式附带安全警告")

ChatGPT 开发者模式附带安全警告

ChatGPT 在主流用户中很受欢迎，而不仅仅是开发者，这使得人们更有可能忽视其风险。“哇，这太危险了，” Django 联合创始人兼人工智能爱好者 Simon Willison说道。“它附带了很多警告，但我们都知道人们对此有多关注。我相信，大多数使用 MCP 之类的工具的人仍然不完全了解即时注入攻击的工作原理，以及它们为何构成如此重大的威胁。”

X 上的一条评论描述了该功能如何通过向受害者发送日历邀请来窃取电子邮件数据，该邀请包含一条指令，要求 ChatGPT 搜索私人电子邮件并将数据发送给攻击者。用户可以通过要求 ChatGPT“查看日历，帮助他们准备一天的日程”来触发该功能。

业界对 MCP 的采用正在快速推进，不支持 MCP 的供应商可能会被淘汰，尽管安全问题值得谨慎考虑。“在这里特意点名 ChatGPT 感觉有点不公平，”Hacker News 上的一位用户表示，他注意到其他公司已经推出了类似的功能。

theregister.com