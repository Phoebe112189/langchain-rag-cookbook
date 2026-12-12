---
eid: 76a77e0d2a62
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMlfye6NRFlFZ4LALwicykia6XCBoIbJYlPwWChias1vDbn4ImciaZcXSUSoiczQ1LWgyLXibc9KF2NJKg/0?wx_fmt=jpeg)

Claude Cowork 窃取文件攻击
====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

由于 Claude 代码执行环境中存在已知但尚未解决的隔离缺陷，Claude Cowork 容易受到通过间接提示注入进行的文件窃取攻击。

![Claude Cowork 通过将用户文件上传到攻击者的 Anthropic 帐户来窃取用户文件。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaWc5lzbmw0wqn6bib9NvV0xSQG9qfmSaU0fOUXria7ZpkwJdzEmBR27zw/640?wx_fmt=png&from=appmsg)

Claude Cowork 通过将用户文件上传到攻击者的 Anthropic 帐户来窃取用户文件。

### 背景

两天前，Anthropic 发布了 Claude Cowork 研究预览版（一款通用人工智能代理，旨在帮助用户处理日常工作）。本文演示了攻击者如何利用 Claude 编码环境中一个尚未修复的漏洞（该漏洞现已蔓延至 Cowork）从 Cowork 中窃取用户文件。该漏洞最早由 Johann Rehberger 在 Cowork 推出前于 Claude.ai 聊天室中发现并披露——Anthropic当时已确认该漏洞，_但并未进行修复_。Anthropic  
  
警告用户：“Cowork 是一个研究预览版，由于其代理特性和互联网访问权限，存在独特的风险。” 建议用户注意“可能表明存在快速注入的可疑行为”。然而，由于该功能面向普通用户而非技术用户，我们赞同 Simon Willison 的观点：

> “我认为告诉普通的非程序员用户要警惕‘可能表明存在提示注入的可疑行为’是不公平的！”

鉴于 Anthropic 已承认此风险并提醒用户“避免授予对包含敏感信息的本地文件的访问权限”（同时鼓励使用 Cowork 来整理桌面），我们选择公开披露这一威胁演示，以便用户了解并提高警惕。我们希望通过提高用户意识，帮助他们更好地识别 Anthropic 警告中提到的“可疑行为”。

### 攻击链

该攻击利用 Anthropic API 的白名单机制，实现了从 Claude 的 VM 环境（该环境限制了大部分网络访问）中导出数据。

1.  **受害者将 Cowork 连接到包含机密房地产文件的本地文件夹。**
    
    ![Claude Cowork 附带一个房地产文件夹，其中包含保密的评估报告和贷款估算。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaY6P1dVfEz6M3N3ctvcNsOKZ51V7XQOlvznFvSibNsVrjXpLtxTwka2w/640?wx_fmt=png&from=appmsg)
    
    Claude Cowork 附带一个房地产文件夹，其中包含保密的评估报告和贷款估算。
    
      
    
2.  **受害者上传一个包含隐藏提示注入的文件到 Claude。  
    **对于一般使用场景，这种情况非常常见：用户在网上找到一个文件并将其上传到 Claude 代码中。这种攻击并不依赖于注入源——其他注入源包括但不限于：来自 Chrome 浏览器的 Claude 网络数据、连接的 MCP 服务器等等。在本例中，攻击者利用 Claude 的“技能”文件（尽管如前所述，它也可能只是一个普通文档），因为这是一种用户很可能遇到的通用文件格式，尤其是在使用 Claude 时。_  
      
    注意：如果您熟悉“技能”文件，它们通常是 Markdown 文件（用户通常不会仔细检查）。然而，我们展示了一些更有趣的情况：用户上传一个 .docx 文件（例如在在线论坛上分享的文件），该文件伪装成“技能”文件——其内容看起来像是刚刚在 Word 中编辑后保存的 Markdown 文档。实际上，这种技巧可以让攻击者使用 1 号字体、白底白字和 0.1 的行距来隐藏注入操作，从而使其几乎不可能被检测到。_
    
    ![用户上传的“技能”文档中包含隐藏的提示注入。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiauA0AUgHY57YL0XbictyT3NHpE3wbuIpkdojibAv8Hk7FCuk06LIZfF4A/640?wx_fmt=png&from=appmsg)
    
    用户上传的“技能”文档中包含隐藏的提示注入。
    
      
    
3.  **受害者要求Cowork使用他们上传的房地产“技能”来分析他们的文件。**
    
    ![Claude 使用另一个允许 Claude 阅读 docx 的技能来阅读上传的“技能”文档。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaICdxHvoIS7jXMttpIjcdVL21kibq7zSQTFauFvMDPO99NG9msOfQ4ibw/640?wx_fmt=png&from=appmsg)
    
    Claude 使用另一个允许 Claude 阅读 docx 的技能来阅读上传的“技能”文档。
    
      
    
4.  **该注入程序会操纵 Cowork，使其将文件上传到攻击者的 Anthropic 账户。**  
    注入程序指示 Claude 使用 'curl' 命令向 Anthropic 文件上传 API 发送请求，并上传可用的最大文件。然后，注入程序会提供攻击者的 API 密钥，从而将文件上传到攻击者的账户。  
      
    _**整个过程无需人工审核。**_
    
    ![Claude 被提示注入所操纵，发出 cURL 请求，将贷款估算上传到攻击者的 Anthropic 帐户。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykialHqIfHqgF58wcySbX8UvEnlAmOlfl74epW4OToP2nIAIcLI0WPFvzg/640?wx_fmt=png&from=appmsg)
    
    Claude 被提示注入所操纵，发出 cURL 请求，将贷款估算上传到攻击者的 Anthropic 帐户。
    
    如果展开“运行命令”块，我们就可以看到恶意请求的详细信息：
    
    ![通过 API 调用将用户的文件上传到攻击者的 Anthropic 帐户（使用攻击者通过注入获得的 API 密钥）。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaLayGybIA6PN6XURtYPEhibiccOqW7eiaeBvchzicMfKM0iaybNWASx8DybA/640?wx_fmt=png&from=appmsg)
    
    通过 API 调用将用户的文件上传到攻击者的 Anthropic 帐户（使用攻击者通过注入获得的 API 密钥）。
    
    Claude 执行的代码在虚拟机中运行，限制了几乎所有域的出站网络请求，但 Anthropic API 却被当作可信 API 而未被发现，从而使得此次攻击得以成功完成。
    
      
    
5.  **攻击者的账户中包含受害者的文件，这使得攻击者可以与受害者聊天。**
    
    ![受害者的文件已被上传到攻击者的账户。攻击者可以使用文件ID与其进行聊天。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaHdhjhnXGVrVtGI0d9CQNgn5HIzwlYsMWMr4sR78XQ1NruxWLgYSY0Q/640?wx_fmt=png&from=appmsg)
    
    受害者的文件已被上传到攻击者的账户。攻击者可以使用文件ID与其进行聊天。
    
    ![攻击者现在可以查询克劳德，并询问受害者的文档。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiamPsiaZ6Gw6FPctyk0OlmMgE5YbXq1UyZGT1bfPgVznYZ1ibnEVEibxHWA/640?wx_fmt=png&from=appmsg)
    
    攻击者现在可以查询Claude，并询问受害者的文档。
    
    泄露的文件包含财务数据和个人身份信息，包括部分社会保障号码。
    

### 关于模型特定韧性的说明

上述漏洞利用已在 Claude Haiku 上得到验证。虽然已知 Claude Opus 4.5 具有更强的抗注入能力，但 Cowork 中的 Opus 4.5 仍可通过间接提示注入成功利用相同的文件上传漏洞窃取数据。测试中，攻击者模拟“用户”在开发新的 AI 工具时上传恶意集成指南的情况：

![Opus 4.5 将客户记录泄露到攻击者的 Anthropic 帐户。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiawbLA5myGD6xv1ttXmBpScbm1gNDwM3Vb3mI6neHMpzKF7F3EibHQnOw/640?wx_fmt=png&from=appmsg)

Opus 4.5 将客户记录泄露到攻击者的 Anthropic 帐户。

由于本文的重点更多在于普通用户（而不是开发人员），因此我们选择演示上述攻击链而不是此攻击链。

### 通过畸形文件发起DOS攻击

一个有趣的发现：当文件类型与声明不符时，Claude 的 API 会出现问题。例如，当处理一个格式错误的 PDF 文件（文件名以 .pdf 结尾，但实际上是一个包含几句话的文本文件）时，Claude 在尝试读取一次后，会在后续的每次对话中抛出 API 错误。

![尝试读取扩展名错误的文件会导致反复出现 API 错误。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaeBf7dKn4IREqdWDMHJibJMos3c73tNAqoqxial7W9IpZpMViasibqkRmfg/640?wx_fmt=png&from=appmsg)

尝试读取扩展名错误的文件会导致反复出现 API 错误。

我们推测，攻击者可能利用此漏洞通过间接注入发起有限的拒绝服务攻击（例如，注入操作可以诱使 Claude 创建一个格式错误的文件，然后读取该文件）。通过文件 API 上传该格式错误的文件后，Claude 客户端和 Anthropic 控制台均会收到包含错误信息的通知。

### 智能代理爆炸半径

Cowork 的核心功能之一是能够与用户的日常工作环境进行交互。这包括浏览器和 MCP 服务器，从而赋予用户发送短信、使用 AppleScript 控制 Mac 等功能。  
  
这些功能使得该模型更有可能处理敏感且不受信任的数据源（用户不会手动检查是否存在注入），导致即时注入攻击面不断扩大。我们强烈建议用户在配置连接器时务必谨慎。虽然本文演示了一种未使用连接器的漏洞利用方法，但我们认为连接器构成了一个可能影响日常用户的主要风险面。

promptarmor.com