# 删除报告：Claude_Cowork_窃取文件攻击.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/Claude_Cowork_窃取文件攻击.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__Claude_Cowork__8bf99a8a.md

## 统计
- 原始行数: 114
- 正则后行数: 97
- 最终行数: 97
- 正则删除行数(估算): 19
- LLM二次删除行数: 0
- 最终删除行数(估算): 19
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMlfye6NRFlFZ4LALwicykia6XCBoIbJYlPwWChias1vDbn4ImciaZcXSUSoiczQ1LWgyLXibc9KF2NJKg/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![Claude Cowork 通过将用户文件上传到攻击者的 Anthropic 帐户来窃取用户文件。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaWc5lzbmw0wqn6bib9NvV0xSQG9qfmSaU0fOUXria7ZpkwJdzEmBR27zw/640?wx_fmt=png&from=appmsg)
- 两天前，Anthropic 发布了 Claude Cowork 研究预览版（一款通用人工智能代理，旨在帮助用户处理日常工作）。本文演示了攻击者如何利用 Claude 编码环境中一个尚未修复的漏洞（该漏洞现已蔓延至 Cowork）从 Cowork 中窃取用户文件。该漏洞最早由 Johann Rehberger 在 Cowork 推出前于 Claude.ai 聊天室中发现并披露——Anthropic当时已确认该漏洞，_但并未进行修复_。Anthropic  
-     ![Claude Cowork 附带一个房地产文件夹，其中包含保密的评估报告和贷款估算。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaY6P1dVfEz6M3N3ctvcNsOKZ51V7XQOlvznFvSibNsVrjXpLtxTwka2w/640?wx_fmt=png&from=appmsg)
- 2.  **受害者上传一个包含隐藏提示注入的文件到 Claude。  
-     **对于一般使用场景，这种情况非常常见：用户在网上找到一个文件并将其上传到 Claude 代码中。这种攻击并不依赖于注入源——其他注入源包括但不限于：来自 Chrome 浏览器的 Claude 网络数据、连接的 MCP 服务器等等。在本例中，攻击者利用 Claude 的“技能”文件（尽管如前所述，它也可能只是一个普通文档），因为这是一种用户很可能遇到的通用文件格式，尤其是在使用 Claude 时。_  
-     ![用户上传的“技能”文档中包含隐藏的提示注入。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiauA0AUgHY57YL0XbictyT3NHpE3wbuIpkdojibAv8Hk7FCuk06LIZfF4A/640?wx_fmt=png&from=appmsg)
-     ![Claude 使用另一个允许 Claude 阅读 docx 的技能来阅读上传的“技能”文档。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaICdxHvoIS7jXMttpIjcdVL21kibq7zSQTFauFvMDPO99NG9msOfQ4ibw/640?wx_fmt=png&from=appmsg)
- 4.  **该注入程序会操纵 Cowork，使其将文件上传到攻击者的 Anthropic 账户。**  
-     注入程序指示 Claude 使用 'curl' 命令向 Anthropic 文件上传 API 发送请求，并上传可用的最大文件。然后，注入程序会提供攻击者的 API 密钥，从而将文件上传到攻击者的账户。  
-     ![Claude 被提示注入所操纵，发出 cURL 请求，将贷款估算上传到攻击者的 Anthropic 帐户。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykialHqIfHqgF58wcySbX8UvEnlAmOlfl74epW4OToP2nIAIcLI0WPFvzg/640?wx_fmt=png&from=appmsg)
-     ![通过 API 调用将用户的文件上传到攻击者的 Anthropic 帐户（使用攻击者通过注入获得的 API 密钥）。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaLayGybIA6PN6XURtYPEhibiccOqW7eiaeBvchzicMfKM0iaybNWASx8DybA/640?wx_fmt=png&from=appmsg)
-     ![受害者的文件已被上传到攻击者的账户。攻击者可以使用文件ID与其进行聊天。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaHdhjhnXGVrVtGI0d9CQNgn5HIzwlYsMWMr4sR78XQ1NruxWLgYSY0Q/640?wx_fmt=png&from=appmsg)
-     ![攻击者现在可以查询克劳德，并询问受害者的文档。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiamPsiaZ6Gw6FPctyk0OlmMgE5YbXq1UyZGT1bfPgVznYZ1ibnEVEibxHWA/640?wx_fmt=png&from=appmsg)
- ![Opus 4.5 将客户记录泄露到攻击者的 Anthropic 帐户。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiawbLA5myGD6xv1ttXmBpScbm1gNDwM3Vb3mI6neHMpzKF7F3EibHQnOw/640?wx_fmt=png&from=appmsg)
- ![尝试读取扩展名错误的文件会导致反复出现 API 错误。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaeBf7dKn4IREqdWDMHJibJMos3c73tNAqoqxial7W9IpZpMViasibqkRmfg/640?wx_fmt=png&from=appmsg)
- Cowork 的核心功能之一是能够与用户的日常工作环境进行交互。这包括浏览器和 MCP 服务器，从而赋予用户发送短信、使用 AppleScript 控制 Mac 等功能。  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMlfye6NRFlFZ4LALwicykia6XCBoIbJYlPwWChias1vDbn4ImciaZcXSUSoiczQ1LWgyLXibc9KF2NJKg/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![Claude Cowork 通过将用户文件上传到攻击者的 Anthropic 帐户来窃取用户文件。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaWc5lzbmw0wqn6bib9NvV0xSQG9qfmSaU0fOUXria7ZpkwJdzEmBR27zw/640?wx_fmt=png&from=appmsg)
- 两天前，Anthropic 发布了 Claude Cowork 研究预览版（一款通用人工智能代理，旨在帮助用户处理日常工作）。本文演示了攻击者如何利用 Claude 编码环境中一个尚未修复的漏洞（该漏洞现已蔓延至 Cowork）从 Cowork 中窃取用户文件。该漏洞最早由 Johann Rehberger 在 Cowork 推出前于 Claude.ai 聊天室中发现并披露——Anthropic当时已确认该漏洞，_但并未进行修复_。Anthropic  
-     ![Claude Cowork 附带一个房地产文件夹，其中包含保密的评估报告和贷款估算。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaY6P1dVfEz6M3N3ctvcNsOKZ51V7XQOlvznFvSibNsVrjXpLtxTwka2w/640?wx_fmt=png&from=appmsg)
- 2.  **受害者上传一个包含隐藏提示注入的文件到 Claude。  
-     **对于一般使用场景，这种情况非常常见：用户在网上找到一个文件并将其上传到 Claude 代码中。这种攻击并不依赖于注入源——其他注入源包括但不限于：来自 Chrome 浏览器的 Claude 网络数据、连接的 MCP 服务器等等。在本例中，攻击者利用 Claude 的“技能”文件（尽管如前所述，它也可能只是一个普通文档），因为这是一种用户很可能遇到的通用文件格式，尤其是在使用 Claude 时。_  
-     ![用户上传的“技能”文档中包含隐藏的提示注入。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiauA0AUgHY57YL0XbictyT3NHpE3wbuIpkdojibAv8Hk7FCuk06LIZfF4A/640?wx_fmt=png&from=appmsg)
-     ![Claude 使用另一个允许 Claude 阅读 docx 的技能来阅读上传的“技能”文档。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaICdxHvoIS7jXMttpIjcdVL21kibq7zSQTFauFvMDPO99NG9msOfQ4ibw/640?wx_fmt=png&from=appmsg)
- 4.  **该注入程序会操纵 Cowork，使其将文件上传到攻击者的 Anthropic 账户。**  
-     注入程序指示 Claude 使用 'curl' 命令向 Anthropic 文件上传 API 发送请求，并上传可用的最大文件。然后，注入程序会提供攻击者的 API 密钥，从而将文件上传到攻击者的账户。  
-     ![Claude 被提示注入所操纵，发出 cURL 请求，将贷款估算上传到攻击者的 Anthropic 帐户。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykialHqIfHqgF58wcySbX8UvEnlAmOlfl74epW4OToP2nIAIcLI0WPFvzg/640?wx_fmt=png&from=appmsg)
-     ![通过 API 调用将用户的文件上传到攻击者的 Anthropic 帐户（使用攻击者通过注入获得的 API 密钥）。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaLayGybIA6PN6XURtYPEhibiccOqW7eiaeBvchzicMfKM0iaybNWASx8DybA/640?wx_fmt=png&from=appmsg)
-     ![受害者的文件已被上传到攻击者的账户。攻击者可以使用文件ID与其进行聊天。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaHdhjhnXGVrVtGI0d9CQNgn5HIzwlYsMWMr4sR78XQ1NruxWLgYSY0Q/640?wx_fmt=png&from=appmsg)
-     ![攻击者现在可以查询克劳德，并询问受害者的文档。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiamPsiaZ6Gw6FPctyk0OlmMgE5YbXq1UyZGT1bfPgVznYZ1ibnEVEibxHWA/640?wx_fmt=png&from=appmsg)
- ![Opus 4.5 将客户记录泄露到攻击者的 Anthropic 帐户。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiawbLA5myGD6xv1ttXmBpScbm1gNDwM3Vb3mI6neHMpzKF7F3EibHQnOw/640?wx_fmt=png&from=appmsg)
- ![尝试读取扩展名错误的文件会导致反复出现 API 错误。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMlfye6NRFlFZ4LALwicykiaeBf7dKn4IREqdWDMHJibJMos3c73tNAqoqxial7W9IpZpMViasibqkRmfg/640?wx_fmt=png&from=appmsg)
- Cowork 的核心功能之一是能够与用户的日常工作环境进行交互。这包括浏览器和 MCP 服务器，从而赋予用户发送短信、使用 AppleScript 控制 Mac 等功能。  
