# 删除报告：圣诞节我只想要你的秘密_LangGrinch_攻击_LangChain_Core_(CVE_2025_68664).md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/圣诞节我只想要你的秘密_LangGrinch_攻击_LangChain_Core_(CVE_2025_68664).md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__LangGrinch___LangChain_Core__CVE_2025_68664__97ec6fd9.md

## 统计
- 原始行数: 259
- 正则后行数: 247
- 最终行数: 247
- 正则删除行数(估算): 27
- LLM二次删除行数: 0
- 最终删除行数(估算): 27
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8oSVMEichjvzAf4LcMFjdIzqsUkia1T3BgHtoiaN692VFq4rpak38q82jw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 昨天，LangChain 发布了一篇关键咨询针对我在 langchain-core 中报告的漏洞：**CVE-2025-68664 / GHSA-c67j-w6g6-q2cm**。 
- 3.  **一条提示信息就能触发一系列复杂的机制。**最常见的实际路径并非“攻击者发送一个序列化的数据块，然后你调用 load() 函数”。它更为隐蔽：LLM 的输出可以影响诸如 additional\_kwargs 或 response\_metadata 之类的字段，而这些字段可以通过流式日志/事件等框架常规功能进行序列化和反序列化。简而言之，这意味着**一个漏洞利用程序可能由一条简单的文本提示信息触发**，并逐步展开一个极其复杂的内部流程。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8y4UX73XbqjpMpRoQRVBe4AGnrhhOrYr1ZrqH8GDhAhE3DGw67BDEfw/640?wx_fmt=png&from=appmsg)
- *   **从环境变量中提取密钥**。该安全公告指出，当反序列化时使用 \`secrets\_from\_env=True\` 参数时会发生这种情况。值得注意的是，**直到昨天，这还是默认设置**。🙂 
- *   在预先批准的命名空间（包括_langchain\_core_、_langchain\_openai、langchain\_aws、langchain\_anthropic 等）内_**实例化对象**，可能会在构造函数中触发副作用（网络调用、文件操作等）。 
- 这属于**CWE-502：反序列化不受信任的数据**，CNA CVSS 评分为**9.3（严重）**。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U85gwHd4hyXXg2O13hkib8gm1BmXqBoG4pzaYCvfqqh8aWBnLNCLI96PQ/640?wx_fmt=png&from=appmsg)
- 回顾之前的研究，虽然已经有很多关于 LangChain 工具和集成方面的研究，但关于核心库的研究却寥寥无几。  
- 我采取了反向研究的方法，先找到一些有趣的位置（目标点），然后弄清楚攻击者可能如何到达这些位置。反序列化显然是一个目标。  
- 我花了相当长的时间才找到一些有意义的线索。但最终，我发现，假设攻击者控制了一个反序列化原语，我可以触发一个盲目的 SSRF 攻击，并利用该攻击窃取环境变量（稍后会详细介绍）。由于最终结果仅限于窃取机密信息，而不是我的主要远程代码执行 (RCE) 目标，所以我继续审计反序列化过程，并仔细研究。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8BsFHsPeWfldL02oj7qlkoem8DASSKGmUMGH3XfLtqP5oQvzHJiaYPHg/640?wx_fmt=png&from=appmsg)
- 当时，核心发现已经足够清晰和可操作，可以负责任地进行报告：围绕“lc”键字典的 dumps() / dumpd() 存在逃逸间隙。 
- 该建议后来捕捉到了我们在实践中经常看到的情况：诸如 additional\_kwargs 和 response\_metadata 之类的字段可能会受到 LLM 输出和提示注入的影响，并且这些字段可能会在许多流程中被序列化-反序列化。 
- 值得称赞的是，LangChain 团队的反应和后续行动非常果断，不仅修复了漏洞，还加强了对我们现在所处的世界来说过于宽松的默认设置。 
- LangChain 使用结构化字典格式序列化某些对象。内部使用键“lc”来指示“这是一个 LangChain 序列化的结构”，而不仅仅是任意用户数据。 
- 该补丁在更新的文档中明确表达了意图：在序列化期间，**包含“lc”键的普通字典会**通过包装它们来进行转义。 
- 这样可以防止这些字典在反序列化过程中与实际的 LangChain 序列化对象混淆。 
- 如果反序列化的对象（例如 LLM 上下文中的消息历史记录）返回给攻击者，则可能泄露环境变量。  
- 但更有趣的途径是间接提示注入。即使攻击者无法看到任何 LLM 响应，也可以通过实例化正确的类来窃取密钥。langchain\_aws中的_ChatBedrockConverse__类既在默认的__加载_允许列表中，又会在构造时发出 GET 请求。该 GET 端点由攻击者控制，并且可以通过_secrets\_from\_env_功能 将环境变量填充到特定的 HTTP 标头中。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8NqoNsZCZMkQ3VHsMmNiaiaDNL8vHtDcyNUAtM4W4aZVgkib14t2P9frng/640?wx_fmt=png&from=appmsg)
- 最常见的攻击途径是通过 LLM 响应字段，如 additional\_kwargs 或 response\_metadata，这些字段可以通过提示注入进行控制，然后在流式操作中进行序列化/反序列化。 
- 即使升级后，也请遵循以下原则：除非您信任序列化的输入，否则不要启用从环境变量解析密钥。项目更改默认设置是有原因的。 
- 根据我的报告，LangChainJS 中有一个密切相关的安全建议（GHSA-r399-636x-v7f6 / CVE-2025-68665），其机制类似：序列化期间的“lc”标记混淆，导致在某些配置下出现秘密提取和不安全实例化。 
- 经 LangChain 维护者确认 – 2025 年 12 月 5 日 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8oSVMEichjvzAf4LcMFjdIzqsUkia1T3BgHtoiaN692VFq4rpak38q82jw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 昨天，LangChain 发布了一篇关键咨询针对我在 langchain-core 中报告的漏洞：**CVE-2025-68664 / GHSA-c67j-w6g6-q2cm**。 
- 3.  **一条提示信息就能触发一系列复杂的机制。**最常见的实际路径并非“攻击者发送一个序列化的数据块，然后你调用 load() 函数”。它更为隐蔽：LLM 的输出可以影响诸如 additional\_kwargs 或 response\_metadata 之类的字段，而这些字段可以通过流式日志/事件等框架常规功能进行序列化和反序列化。简而言之，这意味着**一个漏洞利用程序可能由一条简单的文本提示信息触发**，并逐步展开一个极其复杂的内部流程。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8y4UX73XbqjpMpRoQRVBe4AGnrhhOrYr1ZrqH8GDhAhE3DGw67BDEfw/640?wx_fmt=png&from=appmsg)
- *   **从环境变量中提取密钥**。该安全公告指出，当反序列化时使用 \`secrets\_from\_env=True\` 参数时会发生这种情况。值得注意的是，**直到昨天，这还是默认设置**。🙂 
- *   在预先批准的命名空间（包括_langchain\_core_、_langchain\_openai、langchain\_aws、langchain\_anthropic 等）内_**实例化对象**，可能会在构造函数中触发副作用（网络调用、文件操作等）。 
- 这属于**CWE-502：反序列化不受信任的数据**，CNA CVSS 评分为**9.3（严重）**。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U85gwHd4hyXXg2O13hkib8gm1BmXqBoG4pzaYCvfqqh8aWBnLNCLI96PQ/640?wx_fmt=png&from=appmsg)
- 回顾之前的研究，虽然已经有很多关于 LangChain 工具和集成方面的研究，但关于核心库的研究却寥寥无几。  
- 我采取了反向研究的方法，先找到一些有趣的位置（目标点），然后弄清楚攻击者可能如何到达这些位置。反序列化显然是一个目标。  
- 我花了相当长的时间才找到一些有意义的线索。但最终，我发现，假设攻击者控制了一个反序列化原语，我可以触发一个盲目的 SSRF 攻击，并利用该攻击窃取环境变量（稍后会详细介绍）。由于最终结果仅限于窃取机密信息，而不是我的主要远程代码执行 (RCE) 目标，所以我继续审计反序列化过程，并仔细研究。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8BsFHsPeWfldL02oj7qlkoem8DASSKGmUMGH3XfLtqP5oQvzHJiaYPHg/640?wx_fmt=png&from=appmsg)
- 当时，核心发现已经足够清晰和可操作，可以负责任地进行报告：围绕“lc”键字典的 dumps() / dumpd() 存在逃逸间隙。 
- 该建议后来捕捉到了我们在实践中经常看到的情况：诸如 additional\_kwargs 和 response\_metadata 之类的字段可能会受到 LLM 输出和提示注入的影响，并且这些字段可能会在许多流程中被序列化-反序列化。 
- 值得称赞的是，LangChain 团队的反应和后续行动非常果断，不仅修复了漏洞，还加强了对我们现在所处的世界来说过于宽松的默认设置。 
- LangChain 使用结构化字典格式序列化某些对象。内部使用键“lc”来指示“这是一个 LangChain 序列化的结构”，而不仅仅是任意用户数据。 
- 该补丁在更新的文档中明确表达了意图：在序列化期间，**包含“lc”键的普通字典会**通过包装它们来进行转义。 
- 这样可以防止这些字典在反序列化过程中与实际的 LangChain 序列化对象混淆。 
- 如果反序列化的对象（例如 LLM 上下文中的消息历史记录）返回给攻击者，则可能泄露环境变量。  
- 但更有趣的途径是间接提示注入。即使攻击者无法看到任何 LLM 响应，也可以通过实例化正确的类来窃取密钥。langchain\_aws中的_ChatBedrockConverse__类既在默认的__加载_允许列表中，又会在构造时发出 GET 请求。该 GET 端点由攻击者控制，并且可以通过_secrets\_from\_env_功能 将环境变量填充到特定的 HTTP 标头中。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJN4MsFZ1hErNK14DyXX1U8NqoNsZCZMkQ3VHsMmNiaiaDNL8vHtDcyNUAtM4W4aZVgkib14t2P9frng/640?wx_fmt=png&from=appmsg)
- 最常见的攻击途径是通过 LLM 响应字段，如 additional\_kwargs 或 response\_metadata，这些字段可以通过提示注入进行控制，然后在流式操作中进行序列化/反序列化。 
- 即使升级后，也请遵循以下原则：除非您信任序列化的输入，否则不要启用从环境变量解析密钥。项目更改默认设置是有原因的。 
- 根据我的报告，LangChainJS 中有一个密切相关的安全建议（GHSA-r399-636x-v7f6 / CVE-2025-68665），其机制类似：序列化期间的“lc”标记混淆，导致在某些配置下出现秘密提取和不安全实例化。 
- 经 LangChain 维护者确认 – 2025 年 12 月 5 日 
