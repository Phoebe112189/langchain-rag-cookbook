---
eid: efce540682fd
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhItkuobibZSXQEkGGBFdHQ0JJkTJ28Kbr4EAcwSyDy4L84XvmJew91ceSHXWVibHwccYCQZyxdEwCeQ/0?wx_fmt=jpeg)

代理时代的协议：A2A 和 MCP 如何构建可互操作 AI 代理的基础设施
=====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhItkuobibZSXQEkGGBFdHQ0J0UwMsxiche8BdlVO8BsFKldHFJlMqbkVxZhLk9TelVPdrJYKHwO2NNg/640?wx_fmt=jpeg&from=appmsg)

几周前，我撰写了一篇关于构建可互操作的“代理互联网”的架构挑战的文章。“代理互联网”是一个自治系统堆栈，能够跨组织和技术边界进行通信、协作和协调。在那篇文章中，我描述了当今的代理如何被孤立在封闭的生态系统中，缺乏用于任务委派、工具调用或上下文共享的共享语法。这使得协调代理工作流变得像胶水代码、RPC 和脆弱的假设一样脆弱。

现在，两种协议正在兴起，试图改变这一现状：**谷歌的Agent2Agent (A2A)**和**Anthropic 的模型上下文协议(MCP)**。它们分别解决不同的问题，但共同勾勒出真正可互操作的人工智能系统的蓝图。

让我们来探究一下它们是什么、它们不是什么，以及为什么您可能需要它们两者。

### 互操作性差距：为什么我们需要代理协议

想象一下构建一个多代理系统：一个日历代理，委托给旅行社，旅行社调用航班定价工具，更新 CRM。

听起来很简单，直到你意识到：

*   没有用于委派任务的共享语法。
    
*   没有标准方法来发现代理能力。
    
*   没有安全的上下文传递或错误处理。
    
*   工具 API 不一致且绑定到特定的运行时。
    

这就是 A2A 和 MCP 的用武之地。可以将它们视为 HTTP 和 gRPC 的代理原生等效协议 - 允许代理相互通信并安全地访问工具的协议。

  

协议基础：两层的故事
----------

  

---

### A2A vs MCP

Table with 3 columns and 6 rows.

Function

A2A

MCP

Primary focus

Agent ↔ Agent communication & coordination

Agent ↔ Tool & context/data integration

Pattern

Task-based dialogue

Function-style calls

Spec origin

Google

Anthropic

Transport

JSON-RPC over HTTP, SSE, webhooks

JSON-RPC over HTTP (SSE) or stdio

Streaming/events

Yes (SSE, push notifications)

Yes

Auth model

OAuth/OpenID, standard API security

Host-defined

Table:Created by Anup JadhavCreated withDatawrapper

  

---

A2A 专注于编排。它定义了代理如何交换任务、发现能力并共享结果。
---------------------------------

**MCP 专注于增强**。它标准化了代理访问工具、检索上下文和执行功能的方式。

以下是每个功能的功能：

### A2A：对话代理协议

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhItkuobibZSXQEkGGBFdHQ0Jk8RkJ7rnYn5O1ia2soHcu0icFuBicx1ITr8WBu4QlaDhsFT4L7UvEIOZA/640?wx_fmt=jpeg&from=appmsg)来源：https://google.github.io/A2A/#/documentation

  

**A2A 是 Google 提出的 AI 代理之间共享接口的方案，不受框架或供应商的限制。它基于“代理卡”**的概念构建，该卡会公布代理的功能、访问方式以及接受的格式。

A2A 的核心是`Task`抽象：

*   任务具有生命周期（、、、`submitted`等）`working`。`input-required``completed`
    
*   它包含消息（对话轮次）和工件（结果）。
    
*   代理可以暂停、请求输入、委托或流式传输结果。
    

至关重要的是，A2A 将代理视为不透明的黑匣子。它不假设内部状态共享或工具访问。它只处理跨边界的消息传递、协调和安全通信。

> **汽车修理店比喻：**  
> A2A 座席就像汽车修理厂的机械师。您（客户）说：“我的车子发出嘎嘎声。”机械师可能会提出后续问题，咨询供应商，或联系同事——所有这些都是通过结构化的来回对话进行的。

* * *

### MCP：工具协议

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhItkuobibZSXQEkGGBFdHQ0J3BR2CXr0kVAuhF7xyeR42TVOBOrLdSIo3ArwBefBpaWH11ib5TCp6Zg/640?wx_fmt=jpeg&from=appmsg)来源：https://modelcontextprotocol.io/introduction

  

相比之下，MCP 则注重**结构化集成**。它标准化了座席如何跨供应商调用工具、访问资源和编写提示。

它定义了如下原语：

*   **工具**：具有结构化输入/输出的可执行函数。
    
*   **资源**：代理可以访问的数据。
    
*   **提示**：基于模板的工作流程。
    

A2A 处理对话，而 MCP 处理**动作**。MCP 中的工具旨在由 LLM 调用——不仅仅是作为原始 HTTP 端点，而是以语义上有意义且可预测的方式。

  

### 协议相互作用：当您需要两者时

### 假设你的代理收到一个 A2A 任务：

> “我的车发出嘎嘎的噪音。”

使用 A2A，您的代理可以：

*   提出澄清问题。
    
*   与零件供应商代理商合作。
    

使用 MCP，它可以：

*   拨打电话`run_diagnostic_scan(engine)`检索故障代码。
    
*   用于`raise_vehicle_lift(2.0)`检查底盘。
    

可以将 A2A 视为信使，将 MCP 视为机械师的工具箱。

> 这些协议是**互补的**，而不是冗余的。A2A 帮助代理进行对话；MCP 帮助他们_做事_。

* * *

###   

### 设计模式：A2A 代理作为 MCP 资源

### Google 的文档提出了一种优雅的集成模式：将每个 A2A 代理建模为 MCP 资源。

这可让您：

*   通过 MCP 发现代理。
    
*   一旦选定，就将通信移交给 A2A。
    

这就像发现一个微服务，然后打开一个到它的持久通道。

* * *

###   

### 实施技巧

**保持边界清晰：**  
使用 A2A 进行代理通信；使用 MCP 作为工具。

**对齐内容类型：**  
A2A 使用灵活的内容部分（文本、文件、数据）；MCP 需要结构化模式。

**针对延迟和规模进行设计：**  
流式传输结果。批量 MCP 调用。使用推送机制实现容错流程。

**身份验证不匹配警告：**  
A2A 使用基于 OpenAPI 的方案；MCP 需要定制流程。请对齐标头和令牌。

**可观察性很重要：**  
跟踪关联 ID 并跨越两种协议的持续时间。

* * *

###   

### 展望未来

### 这些协议尚处于早期阶段，但前景光明。预期：

*   **使用 A2A 的代理市场**。
    
*   **由 MCP 提供支持的工具注册表**。
    
*   融合人类、代理和工具的**混合主动工作流程。**
    

这些协议正在悄悄地做着 TCP/IP 对网络所做的事情——抽象出痛苦的粘合剂，并使系统变得可组合。

* * *

  

人工智能的未来并非单一的，而是模块化、可组合、协作的。通过实施 A2A 和 MCP，您可以构建具有以下特点的系统：

*   跨组织界限对话
    
*   利用多家供应商的专业能力
    
*   提供对工具和数据的安全、集中访问
    
*   为用户创造无缝体验
    

协议看似枯燥的技术细节，却是生态系统的基础。正如 HTTP 赋能 Web 一样，A2A 和 MCP 将赋能下一代 AI 系统——它们将协同工作，而非竞争。

您最想构建哪些智能体之间的交互？这些互补的协议会如何改变您的 AI 系统设计方法？