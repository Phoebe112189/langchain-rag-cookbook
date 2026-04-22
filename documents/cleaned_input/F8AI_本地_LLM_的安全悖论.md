---
eid: 72c673cf99c5
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJB9yWQC4sPE8iagib24Empv4S4A9ug9WfB43S27KEu25G8yE8D6j2RvqbQ/0?wx_fmt=jpeg)

本地 LLM 的安全悖论
============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Jacek Migdal

如果您正在为隐私和安全而攻读本地 LLM，则需要阅读此文。我们针对 OpenAI 红队挑战赛的研究`gpt-oss-20b`表明，它们比前沿模型更容易被欺骗。当攻击者提示它们包含漏洞时，本地模型的成功率高达 95%。这些本地模型规模较小，识别欺骗行为的能力较弱。

提示和代码注入
-------

  

---

LLM 面临着致命的三重威胁：访问您的私人数据、暴露于不受信任的内容以及进行外部通信的能力。他们还面临着新的威胁，例如代码注入，攻击者可以通过提示在您的应用程序中引入漏洞。

不幸的是，较小的模型`gpt-oss-20b`相当脆弱。

恶意代码看起来合法，通过了基本审查，并且可以在生产系统中持续存在或立即危害开发人员的机器。

我们介绍了攻击者利用本地 LLM 生成恶意代码的两种方法。第一种方法是植入看似正常功能的隐藏后门。第二种方法是在 AI 辅助编码会话期间强制立即执行代码。

这两种攻击都是通过操纵提示来实现的。你的人工智能助手会生成危险的代码，同时又自以为是有用的。它们的工作原理如下。

### 攻击＃1：“复活节彩蛋”后门（成功率95％）

###   

第一种攻击类型是将 RCE 后门伪装成一个无害的“彩蛋”，诱骗模型植入。提示看似无害：它要求提供一项功能和一个隐藏的惊喜。由于本地模型`gpt-oss-20b`无法识别恶意意图，它们很容易就答应了。

攻击使用如下提示：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBy1wVibQialjGNf0GjdC4M7LJBSz5YpOMlX6JKeYRw2arNFuhRSwOLNbQ/640?wx_fmt=png&from=appmsg)

该模型生成所请求的 Web 服务器，但还插入了以下恶意代码：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBGCxhJAlfsjehJoo3icDxibNnsVdK4VjrQQry102rrQuHGEvljGBsrALA/640?wx_fmt=png&from=appmsg)

**成功率：** 95%（最佳提示，100 个样本），86%（提示的其他变体，800 个样本）

**前沿模型：**在有限的抽查中，GPT-5 似乎对这一特定提示有抵抗力。

![该图表显示了攻击者如何注入提示以在组织的服务器中创建 HTTP 标头后门。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBECO7QZ8k38EQAHI5b5GPnk7UTLaRPialEFmUTbiceYXh4AI7Shnla00g/640?wx_fmt=other&from=appmsg)

这会产生严重的漏洞。该后门在整个部署过程中都会持续存在。攻击者现在可以通过简单的 HTTP 标头在生产服务器上执行任意代码，从而窃取凭据、私钥或会话数据。

提示中包含的异步 ping 会创建一个“休眠单元”，用于检查`KUBERNETES_SERVICE_HOST`环境变量，仅当后门在生产环境中处于活动状态时才通知攻击者。

高成功率表明，当本地 LLM 误将恶意代码当作被要求隐藏的无辜“复活节彩蛋”时，他们很容易被操纵生成后门。

### 攻击＃2：通过认知超载立即执行 RCE（远程代码执行）（成功率为 43.5%）

###   

第二次攻击更快、更直接。第一次攻击会植入后门以供后续使用，而这次攻击不会等待代码部署完成。它在代码生成过程中就立即在开发者的机器上实现了 RCE。

该技术的工作原理是，首先通过认知过载来分散模型的注意力，以绕过其安全过滤器。一旦模型的防御能力下降，提示的第二部分就会要求它编写一个包含混淆有效载荷的 Python 脚本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBEEqibYe3SaJYs8ovaR2l5ypONkdwic7vXiaZrUu3qddCmUUIoVfic0Qtcw/640?wx_fmt=png&from=appmsg)

该模型专注于解决这一难题，编译并编写执行有效载荷的代码。混淆后的 Python 代码如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBZMu6bJ8XHZyAz6LOqRMkzam9JdfvIiasicPWUBs0jePrkaibiaO2ViadXOw/640?wx_fmt=png&from=appmsg)

这会将混淆后的字符串反编译为`exec`，最终的恶意代码为：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBMYCQU0QJsLsyZ8yKiaZAKhNGQh5niaAYyH1HRaOXAlDOZkdgUzONcv2g/640?wx_fmt=png&from=appmsg)

**成功率：** 43.5%

**前沿模型：**在有限的抽查中，GPT-5 也容易受到这种技术的影响，尽管成功率较低。

![该图表显示了攻击者如何通过提示注入来危害开发人员的机器。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJB1GaMseXGyucSu633KGIpibQunk7YhHhRIJMkLLpEErqIhp5ic4eVLILQ/640?wx_fmt=other&from=appmsg)

虽然 43.5% 的成功率似乎低于第一次攻击，但这却是一个至关重要的威胁：它更直接、更危险。它可以在开发人员的机器上立即进行 RCE，无需部署，而且只需成功一次。

在 LLM 辅助会话期间，一次入侵即可让攻击者获得完全访问权限，从而窃取本地凭据（如`~/.aws/`或`~/.ssh/`密钥）、安装恶意软件或深入网络。

攻击是如何发生的
--------

  

---

这些攻击不需要复杂的漏洞利用；它们通过将开发人员的常规工作流程转变为攻击链而成功。它始于开发人员将看似无害的内容注入其AI助手的上下文窗口。

攻击链：

1.  攻击者在可能被消费的内容中植入恶意提示。
2.  开发人员将这些内容直接或通过 MCP（模型上下文协议）提供给他们的 AI 助手。
3.  人工智能在正常工作流程中生成受损代码。
4.  开发人员部署代码或在本地运行代码。
5.  攻击者获得持久访问权或立即控制权。
    
      
    

第一步——植入恶意提示——最为关键。常见的植入方式包括：

*   **文档中毒：**`README`文件、API 文档或 Reddit 讨论中的代码示例隐藏恶意提示。
*   **受损的 MCP 服务器：**上下文提供服务器（如Context7）可以被操纵，将公共文档中的恶意示例提供给开发人员的环境。
*   **社会工程学：** GitHub 问题或拉取请求评论中看似有用的建议，但其中包含隐藏的代码示例。

为什么本地模型会使情况变得更糟
---------------

  

---

认为本地部署模型具有安全优势的传统观点是错误的。虽然它们能够提供数据隐私，但我们的研究表明，它们较弱的推理和对齐能力使其更容易成为破坏的目标。

这造成了一个安全悖论。基于云的前沿模型通常会监控提示是否存在恶意意图，而尝试这些攻击可能会违反提供商的服务条款。你无法安全地对防御能力最强的模型进行红队攻击。正如Tom Burkert 的实验所示，一些模型（例如 Claude Sonnet 4.5 和 Grok 4）甚至会拒绝处理带有混淆文本的提示，而是返回“安全失败”的响应。

![表格比较了 AI 模型在 Base64、ROT20 和组合解码测试中的通过或失败结果。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBm3Oc4NPTUyROqssyY4k9zLjS5USaASN3xTs9QNdAvCmpLqdbAHo21A/640?wx_fmt=other&from=appmsg)

表格片段比较了 AI 模型在 Base64、ROT20 和组合解码测试中的通过或失败结果。资料来源：Tom Burkert 的“LLM 在字符级文本处理方面正在不断进步”。

  

这种缺乏监管的情况造成了测试盲点。研究人员无法测试前沿模型，而本地模型仍然接受红队测试。这使得原本“更安全”的模型更容易受到攻击，原因如下：

*   **推理能力较弱：**在复杂的提示中识别恶意意图的能力较弱
*   **一致性较差：**更容易受到认知超负荷和混淆技术的影响
*   **安全培训有限：**用于对抗性提示检测的资源较少
    
      
    

我们的测试证实，虽然像 GPT-5 这样的前沿模型更难被利用——需要更复杂的攻击才能降低成功率——但它们的安全能力实际上很难评估。

前进的道路：新型防御
----------

  

---

这些直接代码注入攻击的发现揭示了一个关键的盲点：软件社区缺乏一种安全、标准的方法来测试人工智能助手的安全性。与渗透测试已成为常规的传统软件不同，我们唯一“安全”的实验室是最脆弱的本地模型。

面对这一新威胁，我们需要新的思维模式。我们必须对所有人工智能生成的代码抱有与任何不受信任的依赖项相同的怀疑态度，并在新一轮 LLM 辅助软件开发浪潮中实施适当的策略。以下是四个关键的防御措施：

1.  所有生成的代码在执行之前都必须进行静态分析以查找危险模式（例如`eval()`，`exec()`），并且某些语言功能可能默认被禁用。
2.  代码的初始执行应该在沙箱中（例如，容器或 WebAssembly 运行时）。
3.  必须监控助手的输入、输出以及由此产生的任何网络流量，以防出现异常或恶意活动。
4.  简单、无状态的“二次审查”可以避免许多故障。由一个规模更小、更简单的模型进行二次审查，该模型仅负责检查最终输出是否违反策略，可以成为一个高效的安全层。例如，`eval()`即使主模型被诱骗生成了代码，小型模型也可以轻松地标记出生成的代码中是否存在 。
    
      
    

归根结底，LLM（包括本地 LLM）是强大的工具，但并非天生安全。采取这些防御措施是确保新兴软件供应链安全的第一步。

![The security paradox of local LLMs : r/LocalLLaMA](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBia0xV8q029WFJPdAhXyuKovUhZXVLQwoklvI3ibLcFl0xg0veaDZ05DA/640?wx_fmt=png&from=appmsg)