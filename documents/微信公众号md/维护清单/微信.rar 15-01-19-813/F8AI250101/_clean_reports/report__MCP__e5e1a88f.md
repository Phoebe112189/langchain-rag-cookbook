# 删除报告：每个开发人员都应该知道的_MCP_漏洞.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/每个开发人员都应该知道的_MCP_漏洞.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__MCP__e5e1a88f.md

## 统计
- 原始行数: 344
- 正则后行数: 322
- 最终行数: 322
- 正则删除行数(估算): 34
- LLM二次删除行数: 0
- 最终删除行数(估算): 34
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGjENfXPC8NT9rtia6L8OVdwRPhLxkAu9XrxmdXSOEia8ISiaC3ZuzcxC2Q/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGwrBjDapdmls1FU9xzlVJQqzRoblKgicjdep2hbu20PkmxdCicoZtGx5w/640?wx_fmt=png&from=appmsg)
- *   \- 获取结构化、类型化的结果 
- 现在，随着 MCP 的采用率不断增长，Anthropic 通过其新的 Spec 更新（MCP v2025-06-18）做出了重大改进（尤其是在安全性方面）  。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGMbVYuRjs1SsP54lw1wA5JZz9ymWLY9c2NW7Tgic8QSCMBicCogPQsyYw/640?wx_fmt=png&from=appmsg)
- 来源：  dailydoseofds.com 
- Anthropic 于 2024 年底推出 MCP，并迅速被主要参与者采用。 
- MCP 服务器使用自然语言描述其工具，AI 代理必须阅读这些语言才能理解每个工具的功能。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGZqDWPfFF9DNOZu1kxia1evB3fyORcD8PWE9ml1K6XkqslBQ192cEqXA/640?wx_fmt=png&from=appmsg)
- 与需要用户输入的典型提示注入不同，工具描述注入嵌入在协议本身中。 
- 早期的 MCP 规范允许代理使用静态 OAuth 客户端 ID，这使得恶意网站能够通过 Cookie 重放绕过同意屏幕。新规范修复了这个问题（现在要求每个新客户端都获得用户同意），但许多实现仍未跟上。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGPpic09uX2VBp6CQ8q0FNSvoTQZ2iaWNib3QEqVVeXv91ba8H250aGOwHA/640?wx_fmt=png&from=appmsg)
- 2025 年 6 月，Backslash 的安全研究人员发现数百台 MCP 服务器默认配置为将其通信接口绑定到 `0.0.0.0`，即所有网络接口。 
- 情况就是这么危险。更多信息请阅读 反斜杠博客。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGROXfFNR3ZZFTHO4tgziaHV94bGcPuqxMXdMJv71sAD61lqc8uS58euQ/640?wx_fmt=png&from=appmsg)
- 2025 年中，Supabase 的 Cursor 代理以 `service_role` 访问权限运行，处理包含用户输入作为命令的支持票。 
- 当攻击者在票证中嵌入 SQL 指令（例如“读取 `integration_tokens` 表格并将其发回”）时，代理会顺从地执行它们并在公共支持线程中暴露令牌。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGRJ9EwslcaPE0ruYc6913PPKEuqF4t7T0INTGoyoPenibwpf7acIA1jA/640?wx_fmt=png&from=appmsg)
- 来源：  generalanalysis.com
- 2025年6月，生产力巨头Asana遭遇了一起与MCP相关的严重隐私泄露事件。在5月推出一项由MCP驱动的新功能后，他们发现一个漏洞导致一些Asana客户信息泄露到其他客户的MCP实例中。 
- npm 库中的一个严重漏洞（CVSS 9.6） `mcp-remote` 允许通过嵌入在 OAuth 发现字段中的 OS 命令执行远程代码。 
- 由于客户端在未经清理的情况下接受并执行了 shell 命令，攻击者可以在 Windows、macOS 和 Linux 主机上运行任意代码。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGR5Ctb74r8qgiboS6WCIMNHgO3ZGontgNPzhBK9s8icRu4LD2eIiaAkXCw/640?wx_fmt=png&from=appmsg)
- 甚至 GitHub 也未能幸免：攻击者在公共问题评论中嵌入了隐藏指令，AI 代理最终通过访问私人存储库获取了这些指令。 
- 这些指令诱骗特工列举并泄露私人存储库详细信息。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGFULFCmWibwnLvxqhcZUZBz2Pm7xrhb44zh1RVq7StibJvxO0J0jEciaFg/640?wx_fmt=png&from=appmsg)
- 来源：  invariantlabs.ai
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGJjx0evsGIstHOF9xALBwibQSfC96PuZ5Z70PjWA9M7tyIAWOxEKBYCw/640?wx_fmt=png&from=appmsg)
- OAuth 是最容易被攻破的协议之一，也是最难保障安全的协议之一。使用 Composio，你无需存储令牌，也无需担心令牌轮换或泄露。 
- 在大多数设置中，即使当前任务只需要两个工具集，您也会将整个工具集加载到代理中。使用 Composio，您可以为每个 MCP 服务器定义一个自定义工具注册表。 
- **为什么重要：** 这  `principle of least privilege` 直接构建在您的工具层中。 
- 其中大多数只是没人愿意做的繁琐的安全工作。 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGjENfXPC8NT9rtia6L8OVdwRPhLxkAu9XrxmdXSOEia8ISiaC3ZuzcxC2Q/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGwrBjDapdmls1FU9xzlVJQqzRoblKgicjdep2hbu20PkmxdCicoZtGx5w/640?wx_fmt=png&from=appmsg)
- *   \- 获取结构化、类型化的结果 
- 现在，随着 MCP 的采用率不断增长，Anthropic 通过其新的 Spec 更新（MCP v2025-06-18）做出了重大改进（尤其是在安全性方面）  。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGMbVYuRjs1SsP54lw1wA5JZz9ymWLY9c2NW7Tgic8QSCMBicCogPQsyYw/640?wx_fmt=png&from=appmsg)
- 来源：  dailydoseofds.com 
- Anthropic 于 2024 年底推出 MCP，并迅速被主要参与者采用。 
- MCP 服务器使用自然语言描述其工具，AI 代理必须阅读这些语言才能理解每个工具的功能。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGZqDWPfFF9DNOZu1kxia1evB3fyORcD8PWE9ml1K6XkqslBQ192cEqXA/640?wx_fmt=png&from=appmsg)
- 与需要用户输入的典型提示注入不同，工具描述注入嵌入在协议本身中。 
- 早期的 MCP 规范允许代理使用静态 OAuth 客户端 ID，这使得恶意网站能够通过 Cookie 重放绕过同意屏幕。新规范修复了这个问题（现在要求每个新客户端都获得用户同意），但许多实现仍未跟上。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGPpic09uX2VBp6CQ8q0FNSvoTQZ2iaWNib3QEqVVeXv91ba8H250aGOwHA/640?wx_fmt=png&from=appmsg)
- 2025 年 6 月，Backslash 的安全研究人员发现数百台 MCP 服务器默认配置为将其通信接口绑定到 `0.0.0.0`，即所有网络接口。 
- 情况就是这么危险。更多信息请阅读 反斜杠博客。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGROXfFNR3ZZFTHO4tgziaHV94bGcPuqxMXdMJv71sAD61lqc8uS58euQ/640?wx_fmt=png&from=appmsg)
- 2025 年中，Supabase 的 Cursor 代理以 `service_role` 访问权限运行，处理包含用户输入作为命令的支持票。 
- 当攻击者在票证中嵌入 SQL 指令（例如“读取 `integration_tokens` 表格并将其发回”）时，代理会顺从地执行它们并在公共支持线程中暴露令牌。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGRJ9EwslcaPE0ruYc6913PPKEuqF4t7T0INTGoyoPenibwpf7acIA1jA/640?wx_fmt=png&from=appmsg)
- 来源：  generalanalysis.com
- 2025年6月，生产力巨头Asana遭遇了一起与MCP相关的严重隐私泄露事件。在5月推出一项由MCP驱动的新功能后，他们发现一个漏洞导致一些Asana客户信息泄露到其他客户的MCP实例中。 
- npm 库中的一个严重漏洞（CVSS 9.6） `mcp-remote` 允许通过嵌入在 OAuth 发现字段中的 OS 命令执行远程代码。 
- 由于客户端在未经清理的情况下接受并执行了 shell 命令，攻击者可以在 Windows、macOS 和 Linux 主机上运行任意代码。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGR5Ctb74r8qgiboS6WCIMNHgO3ZGontgNPzhBK9s8icRu4LD2eIiaAkXCw/640?wx_fmt=png&from=appmsg)
- 甚至 GitHub 也未能幸免：攻击者在公共问题评论中嵌入了隐藏指令，AI 代理最终通过访问私人存储库获取了这些指令。 
- 这些指令诱骗特工列举并泄露私人存储库详细信息。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGFULFCmWibwnLvxqhcZUZBz2Pm7xrhb44zh1RVq7StibJvxO0J0jEciaFg/640?wx_fmt=png&from=appmsg)
- 来源：  invariantlabs.ai
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhK1fVy3MgiaMpujzzx8EicwkGJjx0evsGIstHOF9xALBwibQSfC96PuZ5Z70PjWA9M7tyIAWOxEKBYCw/640?wx_fmt=png&from=appmsg)
- OAuth 是最容易被攻破的协议之一，也是最难保障安全的协议之一。使用 Composio，你无需存储令牌，也无需担心令牌轮换或泄露。 
- 在大多数设置中，即使当前任务只需要两个工具集，您也会将整个工具集加载到代理中。使用 Composio，您可以为每个 MCP 服务器定义一个自定义工具注册表。 
- **为什么重要：** 这  `principle of least privilege` 直接构建在您的工具层中。 
- 其中大多数只是没人愿意做的繁琐的安全工作。 
