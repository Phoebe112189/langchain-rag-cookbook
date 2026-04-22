---
eid: c7145365d5a0
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJPibXdK3jCk6nGf1R9MVg7pnLuG9BKFUcLR3ibia76jywxCUiaQiaGNnmpVicP3VXY7vOlBLbZBuJJtfgA/0?wx_fmt=jpeg)

构建代理互联网：IoA 需要互操作性，而不是更多孤岛
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJPibXdK3jCk6nGf1R9MVg7picbWNXNYjMG7ibLhr6DXhmAl0Y0WVJlo42xyANib8ubjmyWhT79fD1x3Q/640?wx_fmt=jpeg&from=appmsg)

代理互联网堆栈参考架构

Agentic AI 的快速发展可能并不令人意外，但如果没有用于通信、工具使用、内存和信任的共享协议，这些系统将保持孤立状态。为了充分发挥它们的潜力，我们必须构建一个开放、可互操作的堆栈——代理互联网。

当今的代理可以在有限的环境中自主推理、规划和行动。但现实世界的任务跨越平台和领域。这就要求代理能够跨组织和技术边界进行协作、委派和共享知识。就像早期的互联网一样，我们缺少协议，没有协议，规模和可组合性就会停滞不前。

互操作问题：封闭的代理、分散的生态系统

AI 代理在其原生生态系统（如 Microsoft、NVIDIA、OpenAI、Meta、Google、ServiceNow、Salesforce 或 LangChain、PydanticAI 或 LlamaIndex 等框架）内高效运行，但它们在生态系统和平台之间的集成仍然成本高昂、脆弱且不可扩展。它们的工具链、内存模型、通信协议和访问层与其执行环境紧密耦合。代理没有共享语法来委派任务、调用工具或跨边界共享内存。

我们正处于代理的 TCP/IP 时代之前：强大的本地节点，没有可扩展的网络。

实现跨代理协作：核心互操作维度

互操作性不是单一的规范，而是一个堆栈。以下是我们需要标准或共享模式的关键架构维度：

1\. 工具使用和调用

基于现有协议（如 OpenAPI、JSON-RPC 或 GraphQL）构建的标准化、代理感知工具接口。这可能涉及以代理为中心的增强功能，以便在运行时推理工具语义、功能描述和动态绑定。

示例：模型上下文协议(Anthropic)、代理通信协议(IBM/BeeAI)

2\. 代理通信和消息传递

用于代理间消息传递、任务委派和协商的协议层。需要标准消息架构、状态代码和握手模式。

示例：AGNTCY （思科、LangChain、LlamaIndex、glean、Galileo）、Open Voice Interoperability （Linux AI 和数据基金会）

3\. 身份验证、身份和信任

去中心化身份（例如 W3C 的DID 标准）可以提供签名声明、强大的访问控制机制和零信任启发的框架。该领域仍处于高度实验阶段，但至关重要。

4\. 内存和上下文共享

共享嵌入、向量内存格式和跨代理上下文窗口。可能涉及可移植上下文对象或标准化情景记忆 API。

示例：Letta 的状态代理

5\. 知识交换和推理 API

协议扩展超越了 RAG，可实现多智能体协作推理，其中智能体可以透明地查询彼此的知识库，交换推理步骤和出处细节。

6\. 经济交易

代理将需要标准化的经济互动框架，例如小额支付系统、计量计费 API、托管服务和代理信誉评分。

示例：Stripe 的代理工具包是一个很好的原型。

7\. 治理与政策合规性

可嵌入的策略引擎（例如Rego/OPA风格），允许代理推理合规性约束、许可和法规。对于跨域代理来说至关重要。

8\. 发现和功能匹配

注册表、模式和语义匹配，以便代理动态查找和协作。考虑代理的 DNS + 服务元数据。

9\. 错误恢复和冲突解决

回退、重试语义、冲突解决（例如跨代理的乐观并发控制）和升级路径的共享模式。

仍处于高度实验性阶段。

为什么这很重要

如果没有共享的抽象，代理生态系统将保持碎片化。人工智能工程师将陷入编写脆弱集成的困境，代理将达到能力上限，通用自主系统的愿景将停滞不前。

构建这个堆栈不是可选的 - 它是可扩展、可组合、自主系统的先决条件。

一些基础工作正在奠定。但真正的工作——定义代理原生协议、运行时边界、状态管理模型和信任层——才刚刚开始。

代理互联网不会偶然诞生。

它将由我们来设计。