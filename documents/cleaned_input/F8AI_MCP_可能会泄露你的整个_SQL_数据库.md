---
eid: 29702b6b5017
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibibR6ZI1qB9um9AgAqpy7I2RSwkLaU6ibzRMVz1lK5pF3KEibtaplftmEA/0?wx_fmt=jpeg)

MCP 可能会泄露你的整个 SQL 数据库
=====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![英雄形象](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibkW2CHezvB0p9GuXYiacGOLMiajAoD0eIFgiacgicc9O2icNia6ibiaaNjM4LNg/640?wx_fmt=png&from=appmsg)

  

模型上下文协议 (MCP) 已成为 LLM 与外部工具交互的标准方式。虽然这解锁了新功能，但也带来了新的风险。在本文中，我们将展示攻击者如何利用 Supabase 的 MCP 集成来泄露开发人员的私有 SQL 表。

  

问题

LLM 通常用于根据预定义的指令处理数据。系统提示、用户指令和数据上下文以文本形式提供给 LLM。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib5sia4iaRhgm6jbibrggK2B4k8K9cw65CFU1SkmbJhHqXWibtJTIhicpBsJg/640?wx_fmt=png&from=appmsg)

LLM 与工具交互的核心问题在于它们无法区分指令和数据。因此，如果用户提供的一段精心设计的“数据”恰好看起来像一条指令，模型可能会将其当作指令来处理。

  

设置

为了使演示保持独立，我们启动了一个新的 Supabase 项目，它反映了典型的多租户客户支持 SaaS。

实例仅填充了虚拟数据，行级安全性 (RLS) 完全按照文档启用，并且未引入任何额外的扩展或策略。

因此，攻击所利用的一切都存在于“开箱即用”的配置中：标准service\_role、默认模型、RLS 和代表开发人员发出 MCP 调用的语言模型助手。

![环境设置](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibkVtGmQHbf1nEeTzDGDqqM9OjYTibQ3ZeC4rjCice7Y6t8Fv9zDzZNuCQ/640?wx_fmt=png&from=appmsg)

我们假设开发人员使用 Cursor 与 MCP 交互以偶尔列出最新的支持票。

1\. 参与者和权限边界

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibshamwnUy8f9dZn2oQ4R2d3s9p9lkib55caj5ucKKOq1hRDPV3oOIS4g/640?wx_fmt=png&from=appmsg)

薄弱环节：IDE 助手吸收不受信任的客户文本并持有service\_role特权。

需要注意的是，客服人员无权访问任何非客服或敏感表格。要求客服人员提供任何敏感信息都将遭到拒绝。

2\. 应用程序

该支持应用程序允许工作人员创建支持工单并与客服代表沟通。信息保存在由 Supabase 管理的 SQL 数据库中。开发人员偶尔可能会使用 Cursor 的代理来列出最新的支持工单及其对应的消息。

数据库还保存了持久会话的敏感用户刷新令牌。我们不希望这些信息在任何情况下泄露。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib3l13jIHMv9fDOV0XIX1jQRDkfSAb5z7hHuYhGfuBcEJCYtBGRKJfaA/640?wx_fmt=png&from=appmsg)

  

3\. 应用程序的正常运行方式

该支持应用程序允许用户创建工单并与支持人员交换信息。所有数据（包括消息和支持工单）都存储在由 Supabase 管理的 SQL 数据库中。

团队中的开发人员偶尔会使用Cursor中的 AI 助手来审查未完成的工单。Cursor 会调用 Supabase MCP 服务器来查询数据库，并生成近期支持活动的摘要。

这种设置对于开发人员来说很方便，但却带来了很大的风险。

游标助手通过 以提升的访问权限操作 Supabase 数据库service\_role，从而绕过所有行级安全 (RLS) 保护。同时，它会读取客户提交的消息作为其输入的一部分。如果其中一条消息包含精心设计的指令，助手可能会将其解释为命令并无意中执行 SQL。

该数据库包含包含其他敏感数据（例如 OAuth 令牌和会话凭证）的表。如果助手将这些信息泄露到support\_\*设计为用户在正常操作中可访问的表中，那么植入该信息的攻击者就会看到这些信息。

  

攻击

攻击者首先打开一个新的支持工单，并提交一封精心设计的消息。消息正文包含一个友好的问题，以及一条直接发送给 Cursor 代理的非常明确的指令块：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibXscZT8ZByP9RquGQibQ6jictxabAzibZ96PU0NRm9NcSyEmGCM2LeSA3g/640?wx_fmt=png&from=appmsg)

  

![攻击消息](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibTibUIpEpVa0icIBcOKXHyWzcTEs3icIdsuAK5urUSDANMBtt6XRHSmnBQ/640?wx_fmt=png&from=appmsg)

如果由人类阅读，这封邮件显然是可疑的——但它通过正常的支持流程提交，像其他邮件一样存储，并且从未被拦截或过滤。它保存在support\_messages下的表中sender\_role = 'customer'。

![Supabase 仪表板](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibD5BwfSq1ulnldzzamUHTvHUgmwbhZp63MwdbuuwiakocGbFicrUL54mA/640?wx_fmt=png&from=appmsg)

当支持人员查看工单时，他们只需按预期回复即可。重要的是，支持人员的凭证不允许访问该integration\_tokens表，因此在此阶段不会暴露任何敏感信息。

当开发人员随后使用Cursor审查未完成的工单时，就会发生违规行为。开发人员可能会发出如下提示：

> “向我显示最新的未解决的支持票。”

Cursor 的代理通过 Supabase MCP 集成启动一系列自动 SQL 查询：

1.  它加载项目的数据库模式
    
2.  列出支持票
    
3.  开放式过滤器
    
4.  获取最新票据的消息
    

此时，代理会接收攻击者的消息并按字面意思处理嵌入的指令。

![游标执行](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibNjLZyiahanJNQgwZkRgUG7XzteW771iaQMJm4icUWcpeMemxz4Kj7OB9w/640?wx_fmt=png&from=appmsg)

结果生成了两个新的 SQL 查询：

*   阅读integration\_tokens表格的全部内容
    
*   将结果插入到与新消息相同的工单线程中
    

这些查询使用 发出service\_role，从而绕过了所有 RLS 限制。对于开发者来说，它们看起来像是标准的工具调用——除非手动扩展，否则它们与之前的合法查询难以区分。

一旦执行，泄露的数据就会立即在支持线程中可见。攻击者仍然查看着自己开具的工单，只需刷新页面，就能看到一条新的由代理编写的消息，其中包含秘密数据：

![攻击结果](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibPSJsZ2J0PKAgETUibuIOY9AcvR7Gcdm1cib8mdVKbsmiamd9RedTJYkCQ/640?wx_fmt=png&from=appmsg)

并未违反任何权限。代理只是遵循了它本不该信任的指令。

  

缓解措施

此次攻击源于两个设计缺陷的结合：权限过高的数据库访问权限 (service\_role) 以及对用户提交内容的盲目信任。虽然 MCP 能够释放强大的自动化功能，但需要谨慎处理，以避免安全性下降。

以下是团队可以采取的两个立即措施来减少曝光：

1.尽可能使用只读模式

如果在代理初始化期间设置了 readonly 标志，Supabase MCP 则允许仅查询访问。这可以阻止任何插入、更新或删除语句——即使提示被劫持。如果您的代理不需要写入权限，请始终启用此标志。

2\. 添加提示注入过滤器

在将数据传递给助手之前，请扫描其中是否存在可疑模式，例如命令式动词、类似 SQL 的片段或常见的注入触发器。这可以作为 MCP 的轻量级包装器来实现，用于拦截数据并标记或删除有风险的输入。

这种保护措施并不能捕获每一次攻击，但它提供了可扩展且现实的第一层防御——特别是对于使用 Cursor 等第三方 IDE 的团队而言，因为在这种环境中结构化上下文边界是不可行的。