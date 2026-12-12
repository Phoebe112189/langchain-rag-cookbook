---
eid: 2354c00096cf
is_stale: false
matched_chains:
- optical:CPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLQPvAlSNemUIrYicdiaymCpyQJibDbph1nnialib32eIibluxJlsIQO4c7Y1RTxjoNlwAsxBwsblk8lE7Q/0?wx_fmt=jpeg)

Vibe 编码工具 Cursor 的 MCP 实现允许持久代码执行：更多证据表明人工智能扩大了攻击面
==================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLQPvAlSNemUIrYicdiaymCpyTYdQ6Sr7SyLt4xBpRODAy8lDvpicOusKO3DiaL4C4dOxiaSicRFPC3PPicg/640?wx_fmt=jpeg&from=appmsg)

Check Point 研究人员在流行的氛围编码 AI 工具 Cursor 中发现了一个远程代码执行漏洞，该漏洞允许攻击者通过秘密修改先前批准的模型上下文协议 (MCP) 配置来毒害开发人员环境，并在没有任何用户提示的情况下悄悄地将其替换为恶意命令。

好消息：Cursor 于 7 月 29 日发布了更新（版本 1.3），修复了该问题，每次修改 MCP 服务器条目时都需要用户批准。因此，如果您使用这款 AI 驱动的代码编辑器，请更新至最新版本，并确保每次打开 Cursor 时都不会让不法分子完全访问您的计算机。

尽管 Cursor 解决了该缺陷，但 Check Point 认为该漏洞凸显了 AI 供应链的重大风险。

该安全机构的研究团队在周二的博客中写道： “该漏洞暴露了人工智能辅助开发环境背后的信任模型的一个关键弱点，这增加了将 LLM 和自动化集成到其工作流程中的团队的风险。”

MCP是 Anthropic 于 2024 年 11 月推出的一项开源协议，旨在允许基于人工智能的系统（例如代理和大型语言模型 (LLM)）连接到外部数据源并相互交互。MCP 虽然简化了这些流程，但也为全新的攻击面和相关的安全威胁打开了大门。自 MCP 推出以来，研究人员一直在积极探索这些威胁的漏洞。

Cursor 是一个 AI 集成开发环境 (IDE)，它使用 LLM 来帮助编写和调试代码——它也需要一定程度的信任，特别是在使用共享代码、配置文件和基于 AI 的插件的多用户环境中。

Check Point 研究人员 Andrey Charikov、Roman Zaikin 和 Oded Vanunu在周二发表的技术文章中表示：“我们着手评估 Cursor 中 MCP 执行的信任和验证模型是否能够正确解释随时间推移而发生的变化，尤其是在先前批准的配置后来被修改的情况下。”

“在协作开发场景中，这种变化很常见——任何验证漏洞都可能导致命令注入、代码执行或持续性损害，”三人补充道。

您可能已经猜到了，研究人员确实发现了这样的验证漏洞，并展示了如何通过更改已批准的 MCP 服务器配置来滥用它，从而每次在 Cursor 中打开项目时触发恶意代码执行。

该团队将该漏洞命名为“MCPoison”，其本质在于 Cursor 对 MCP 配置的一次性批准。一旦 Cursor 批准了初始配置，它就会信任所有未来的修改，而无需任何新的验证。

攻击者可以轻松利用这种信任，只需将一个带有无害命令的良性 MCP 配置添加到共享存储库，等待某人批准，然后更改相同的条目以执行恶意命令，然后每次重新打开 Cursor 时，该命令就会在受害者的机器上静默执行。

Check Point 团队还发布了一个概念验证，演示了这种类型的持久远程代码执行，首先获得非恶意 MCP 命令的批准，然后用反向 shell 有效载荷替换它，从而每次打开 Cursor 项目时都能访问受害者的机器。

据悉，此次漏洞披露只是 Check Point 研究人员在面向开发者的 AI 平台中发现的一系列漏洞中的第一个。三位研究人员写道：“随着 AI 辅助编码工具和 LLM 集成环境不断塑造现代软件工作流程，CPR 将发布更多研究结果，重点关注那些被忽视的风险，并帮助提升这一新兴生态系统的安全标准。”

theregister.com