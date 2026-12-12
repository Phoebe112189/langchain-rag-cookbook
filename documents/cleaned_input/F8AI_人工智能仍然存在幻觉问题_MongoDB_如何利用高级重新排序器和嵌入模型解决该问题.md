---
eid: aa5f7ddaf023
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJotnHNvAlv4PEyXs9icXibicTgictTCPIZ4GLuFZYdw6VWlEeFjMm3MPnC6IH0cM08nZ48RjxnCHM0SQ/0?wx_fmt=jpeg)

人工智能仍然存在幻觉问题：MongoDB 如何利用高级重新排序器和嵌入模型解决该问题
==========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![图片来源：VentureBeat 使用 Stable Diffusion 3.5 Large 生成](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJotnHNvAlv4PEyXs9icXibicTblY0ib4lcbLnwpvotCZj0ETa8ry3EJjLM1gA5lhwpRpMQUY3wibicEE3Q/640?wx_fmt=jpeg&from=appmsg)

为了从 AI 查询中获得最佳结果，组织需要最好的数据。

许多组织克服这一挑战的答案是检索增强生成(RAG)。使用 RAG，结果以数据库中的数据为基础。但事实证明，并非所有 RAG 都是一样的，实际上优化数据库以获得最佳结果可能具有挑战性。

数据库供应商MongoDB 对 AI 或 RAG 领域并不陌生。该公司的同名数据库已用于 RAG，MongoDB 还推出了AI 应用程序开发计划。虽然该公司及其用户（如医疗巨头Novo Nordisk）在 gen AI 方面取得了成功，但仍有更多工作要做。

具体来说，幻觉和准确性仍然是阻碍一些组织将人工智能投入生产的一个问题。为此，MongoDB 今天宣布收购私人控股的Voyage AI，该公司开发了先进的嵌入和检索模型。Voyage在 2024 年 10 月的一轮融资中筹集了2000 万美元，由云数据巨头 Snowflake 提供支持。此次收购将把 Voyage AI 在嵌入生成和重新排名方面的专业知识（人工智能搜索和检索的关键组件）直接带入 MongoDB 的数据库平台。

MongoDB 首席产品官 Sahir Azam 告诉 VentureBeat：“在过去的一年里，特别是当各大企业试图思考如何构建人工智能驱动的应用程序时，越来越明显的是，他们构建的应用程序的质量和信任度，或者说缺乏质量和信任，正在成为将人工智能应用于关键任务用例的障碍之一。”

幻觉的挑战是什么？RAG 不能解决这些问题吗？
-----------------------

RAG 背后的基本思想是，gen AI 引擎可以从数据库中获取基础数据，而不是简单地依赖来自训练数据的知识库。

创建高精度 RAG 非常复杂，而且仍然存在产生幻觉的潜在风险——这是 MongoDB 及其用户面临的挑战。虽然 Azam 拒绝提供任何 gen AI RAG 让用户失望的具体案例或事件，但他确实指出，准确性始终是一个问题。

提高准确度和减少幻觉需要多个步骤。第一步是提高检索质量（RAG 中的“R”）。

“在很多情况下，检索质量不够好，”Voyage AI 创始人兼首席执行官马腾宇告诉 VentureBeat。“在检索步骤中，如果他们没有检索到相关信息，那么检索就不是很有用，而大型语言模型 (LLM) 会产生幻觉，因为它必须猜测一些上下文。”

Voyage AI 模型现已成为 MongoDB 的一部分，有助于通过以下几个关键方式改进 RAG：

*   **特定领域的模型和重新排序器：**这些模型和重新排序器针对来自特定垂直领域的大量非结构化数据进行训练，从而使它们能够更好地理解这些领域的术语和语义。
*   **定制和微调：** 用户可以针对独特的数据集和用例微调检索机制。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJotnHNvAlv4PEyXs9icXibicTEApbsQ7eHBCibEjzFWAtqBU60LoQrtr3ibXCpn1FJMFJNQUcM9XicozfQ/640?wx_fmt=jpeg&from=appmsg)

  

MongoDB 的竞争对手
-------------

MongoDB 并不是第一个或唯一一个认识到高度优化的嵌入和重新排序技术的必要性和价值的供应商。毕竟，这是 Snowflake 投资 Voyage AI 并使用该公司模型的原因之一。 

值得注意的是，即使被 MongoDB 收购，Voyage AI 的模型仍将可供 Snowflake 和 Voyage AI 的其他用户使用。最大的区别在于，Voyage AI 现在将越来越多地集成到 MongoDB 的数据库平台中。 

将高级嵌入模型直接集成到数据库中也是其他竞争对手数据库供应商采用的方法。早在 2024 年 6 月，DataStax 就宣布了自己的RAGStack 技术，该技术结合了高级嵌入和检索模型。

不过，Azam 认为 MongoDB 有点不同。首先，它是一个操作数据库，而不是分析数据库。此外，与仅仅提供见解和分析不同，MongoDB 还有助于推动交易和实际操作。MongoDB 也被称为“文档模型数据库”，其结构与传统关系数据库不同。该结构不依赖于列和表，列和表并不擅长表示有关非结构化数据的信息（这是 AI 应用程序的关键元素）。

阿扎姆说：“我们是唯一一家将客户信息、操作和交易的元数据管理结合起来的数据库技术，这些是业务发生的核心，也是检索的基础——所有这些都通过单一系统实现。”

为什么 Voyage AI 对代理 AI 工作流程很重要
----------------------------

代理人工智能进一步加速了对高精度嵌入和检索模型的需求。

“代理 AI 仍然需要检索方法，因为代理不能脱离上下文做出决策，”马云说。“有时，实际上甚至一个决策都会用到多个检索组件。”

马云指出，Voyage AI 目前正在研究针对代理 AI 用例高度定制的特定模型。他解释说，代理 AI 可以使用不同类型的查询，这些查询仍可从进一步优化中受益。

随着新一代人工智能越来越多地进入运营用例，消除幻觉风险的需求显然至关重要。虽然 MongoDB 在新一代人工智能方面取得了成功，但 Azam 预计 Voyage AI 的整合将开辟新的关键任务用例。

“如果我们现在能够说，‘嘿，我们可以为你的应用程序提供 90% 以上的准确率，而今天在某些情况下，结果的准确率可能只能达到 30% 或 60%’，那么人们在其软件应用程序中应用人工智能的机会类型就会扩大，”阿扎姆说。