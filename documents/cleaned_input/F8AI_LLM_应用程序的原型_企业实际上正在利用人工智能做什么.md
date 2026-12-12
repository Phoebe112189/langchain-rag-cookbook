---
eid: 67c3983f9f3f
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhopkVzjAUMicibPvOhQfiae6UPsA7e65MeG95XMIwBQlPyn6aVAXe0rSY7Q/0?wx_fmt=jpeg)

LLM 应用程序的原型：企业实际上正在利用人工智能做什么
============================

原创 a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoREWt6uiafma0ibe2JyqTvNqUh8j6Pz0gohkrEQFsHFpx64Nrg1EOduSg/640?wx_fmt=jpeg&from=appmsg)

我最近刚从旧金山回来。在那里，我向一家大型保险公司的创新团队介绍了初创公司如何应用人工智能。

这篇文章分享了我所做的演讲。

* * *

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoyNBNMc6N5ia4SzzMkpCtia7MicKxcKZ6rExuicvMGW8bUEibWyicUwwrGkDg/640?wx_fmt=png&from=appmsg)

我们都知道 ChatGPT 可以写论文、建议旅行行程和起草电子邮件。这些任务很强大，但只是 LLM 能力的冰山一角。

过去一年，一大批初创公司涌现，它们利用人工智能重新思考软件开发、运营和营销等各个行业。这些公司正在打造全新类别的人工智能驱动工具，力图颠覆现有业务。

在本次演讲中，我将探讨 LLM 驱动的应用程序的新兴原型：塑造下一代产品的核心技术、架构和方法。

我是 Philip，我写了一个博客，名字叫 Contraption Company。过去两年，我一直担任Find AI的首席技术官，这是一家为个人和公司构建搜索引擎的初创公司。我们正在将 OpenAI 的技术推向极致——仅今年一年就发出了超过一亿个请求——并发现了应用其功能的创新方法。今天，我将与大家分享一些经验和想法。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhogUY5c6TNib38JCdTRm7e1jOkaD8XbF7dYWibeqB55Zn8RiaQcoP9dwTzA/640?wx_fmt=png&from=appmsg)

在本演讲结束时，我的目标是让您了解企业如何在实践中应用 LLM。借助此模式工具包，您将能够在自己的公司中发现利用 LLM 提高效率的机会，并决定是自行构建还是购买解决方案。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho0x4lXXH62js7teo6CuFCwq6JR9dhNiakPzCX8Dkcghv6K2YUrkagPQg/640?wx_fmt=png&from=appmsg)

本次演示将涵盖从基础到高级的三个部分。

在第一部分中，我们将回顾构建块技术 - 例如聊天、嵌入、语义搜索、微调和一些非 LLM 工具。

在第二部分中，我们将介绍为大多数初创企业提供支持的 LLM 的基本应用 - 例如代码生成、文本到 SQL、摘要、高级审核、文本生成、分析、意图检测和数据标记。

在第三部分中，我们将回顾代表更多前沿应用的 LLM 的高级应用：检索增强生成 (RAG)、代理和群体。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoTeNeK2Uf3pWPIWt03yuGT6mHsIQR6uiczn66kPFgia1Dic1mtngSOxhKg/640?wx_fmt=png&from=appmsg)

首先，让我们回顾一下支持 LLM 应用程序的基础“构建块”技术。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho615cyawGlUj4Emgibrx7wHHJv9zick8YcOwA24Xt1icugJ0knCSp8sq7w/640?wx_fmt=png&from=appmsg)

聊天是大多数 LLM 应用程序的核心。当我们回顾“意图检测”和“检索增强生成”等高级技术时，底层界面仍然是聊天：输入文本由 LLM 处理，然后生成输出文本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho509bwh2BXzfjIvdjmjMdrgSarBplO7vqibyYgFFCibTiaDKsP3y9Ufz7g/640?wx_fmt=png&from=appmsg)

输入文本通常由指令和用户提供的数据组成。OpenAI 和 Anthropic 等托管模型提供商会根据输入文本的长度收费，以“token”为单位。输入文本的大小因模型而异。

目前，谷歌的 Gemini 1.5 Pro 模型提供了最大的输入容量，最多可处理 200 万个词条，大约相当于 10 本书的文本。例如，它可以在输入中处理整个《哈利波特》系列，并执行生成所用咒语的逐章摘要等任务。然而，需要注意的是，回忆并不完美，包含大量上下文有时会降低性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoWTmr4elfLCpsZy2qvwhmdcKiaPfXvqYvbYLkU4GL4DBSEU83vtQVvqA/640?wx_fmt=png&from=appmsg)

目前使用的主要模型是 OpenAI 的 GPT-4o、Anthropic 的 Claude 和 Meta 的 LLaMA。所有这些模型通常都提供相当的性能。

也有更小、更经济高效的模型可供选择，例如 GPT-4o-mini。这些模型需要的计算能力更少，因此在相同硬件上可以实现更高的吞吐量。根据经验，这些“迷你”模型的成本通常约为标准模型的十分之一，但准确度较低。

LLM 包含一个“温度”参数，开发人员可以根据每个请求进行调整。此参数控制输出的随机性：温度越高，响应越有创意，温度越低，结果越可预测。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoFYIib23yIXVK7DwDoLwlcUwbOH84HASgzlicvKgcZr8xQTSiaSFWFia1ug/640?wx_fmt=png&from=appmsg)

LLM 输出文本。托管提供商根据输出文本的长度收费。但大多数输出文本限制在 14 页左右。因此，输出长度对总成本的影响往往远小于输入长度。

虽然我们通常认为 LLM 的输出是纯文本句子，但它们也可以使用 JSON 等格式返回结构化数据。OpenAI 等提供商已推出工具来强制执行特定的输出格式，以确保可靠性和准确性。此功能允许您将非结构化数据转换为结构化格式或在一次调用中请求多个数据点，从而简化原本需要单独查询的任务。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhomBUCSgesQ62wATcylVAYTmexqs7LN2icQQ9yvQ2y0kicxyvCq4Pnfb7A/640?wx_fmt=png&from=appmsg)

在当今的主要模型构建者中，OpenAI 和 Anthropic 提供托管解决方案，即公司管理基础设施，您按请求付费。相比之下，Meta 的 LLaMA 是开源的，让您可以灵活地在自己的服务器上运行它。

根据我们在 Find AI 使用 OpenAI 的 GPT-4o 的经验，一个有用的心理模型是，假设标准输入和输出大小，典型的 LLM 调用成本约为 1 美分。但是，如果你处理大量数据（例如所有《哈利波特》书籍的全文），则每次调用的成本可能会上升到约 2.50 美元。

托管模型提供商提供企业级支持。例如，Microsoft 可以为您部署 OpenAI 模型的专用实例，确保隐私、HIPAA 合规性和其他企业要求。

自托管模式涉及相当大的复杂性，需要您预测容量、部署和管理服务器以及优化请求路由。由于这些挑战，许多企业依赖供应商来处理这些任务，这进一步模糊了托管和自托管模式之间的界限。

举个例子，一个 H-100 GPU 通常被认为是高性能 AI 工作负载的主力，推荐用于 LLaMA 等模型，在云提供商上通常每月花费约 2,500 美元。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoibyuR7KReXHfQEbnt2OGSVCiaTibd1AZzmzC3IPjgyYPmUTGRX8j9rF1w/640?wx_fmt=png&from=appmsg)

下一个构建块是_嵌入_。嵌入是 LLM 应用程序中使用的算法，尽管它们本身不是 LLM。它们将文本转换为捕捉其基本含义的数字表示，使我们能够使用数学来衡量文本的相关性。

嵌入算法将文本转换为向量，向量本质上是多维空间中的点。这些向量将含义编码为一系列数字，使我们能够根据两段文本在此空间中的接近程度来确定它们的相似程度。

OpenAI 提供了当今最先进的一些嵌入算法。其最先进的模型可返回 3,072 维向量，可以处理多种语言的输入，并广泛用于提取和比较文本含义。但是，嵌入算法有很多种，因此，为了获得准确的结果，在整个文本中始终使用相同的算法至关重要。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhomib9q8Wiabhj6YoP96q02noyhgoK5JfZ9iaYrAE4LhyITQiaEaBGEqU0iaw/640?wx_fmt=png&from=appmsg)

通过测量点之间的距离，我们可以确定不同概念之间的密切关系。例如，“猫”和“狗”之间的距离比“三明治”更近，这反映了它们的含义更相似。LLM 应用程序利用嵌入来实现基于语义而不仅仅是关键字的搜索。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhobhHQagMiblTW12qibM9PGRwQsf5FB4DnOVL9sePbwW5ia9RRc2pxcbEhQ/640?wx_fmt=png&from=appmsg)

从历史上看，搜索应用程序一直依赖基于关键字的方法来查找相关文本。Elasticsearch和Algolia等工具使用这种传统方法，通常采用诸如Levenshtein 距离之类的算法来衡量相关性。这种方法非常适合查找精确或相似的关键字 - 例如，搜索“狗品种”可能会返回“狗品种列表”。但是，它可能会错过“贵宾犬”等相关结果，并错误地包含“热狗配料”等不相关的结果。

语义搜索代表了新一代搜索技术，广泛应用于 LLM 应用中。它不关注关键词，而是通过测量嵌入向量之间的余弦距离来评估含义。借助语义搜索，“狗品种”之类的查询可以正确识别“贵宾犬”的相关内容，同时排除“热狗配料”。

在探索 LLM 应用程序时，重要的是要了解语义搜索是支持其中许多应用程序的基础技术。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho2SDwkP3OYtnDfspSWOBKpNsL5iaicQWIGV0saQ9HAwTpGoYKXms90ibIQ/640?wx_fmt=png&from=appmsg)

随着语义搜索成为许多 LLM 应用程序不可或缺的一部分，用于存储和搜索向量的专用数据库也越来越受欢迎。一些选项（如 pgvector）是免费且开源的，可作为广泛使用的 PostgreSQL 数据库的扩展。其他选项（如 Pinecone 和 Milvus）是专门为此目的设计的独立向量数据库。

存储向量可能会耗费大量资源，因为它们的压缩效果不佳，而保持快速的搜索速度需要计算成本昂贵的算法。

在 Find AI，我们最初使用 pgvector 和应用程序数据来实现语义搜索。但是，我们发现 90% 的磁盘空间和 99% 的 CPU 都被矢量计算占用，导致性能下降。最终，我们过渡到针对此工作负载优化的 Pinecone 托管矢量数据库。虽然它显著提高了性能，但也比我们的主要应用程序数据库更昂贵。

需要注意的是，除了 LLM 本身之外，运行 LLM 应用程序还需要基础设施成本，而且这些成本可能相当高。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoz1hTVIbbhbn4StG1a2RxJ3QjsRPMc3JibdUbtfyD4HVUBCqBBp1Sgcw/640?wx_fmt=png&from=appmsg)

微调是使用 LLM 的一个重要概念。它允许您采用预先训练的模型并针对您的特定用例对其进行进一步训练。这可以使用托管和自托管模型来完成。一种常见的方法是微调较便宜的模型，使其以与更昂贵的模型相当的水平执行特定任务。

然而，微调会带来重大的权衡。这个过程通常很慢而且成本高昂，而且很难评估微调是否对模型在其他领域的表现产生了负面影响。出于这些原因，我通常建议在拥有成熟的人工智能程序之前避免进行微调。最好将其视为一种扩展工具，而不是开发人工智能应用程序的起点。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhooBIZMoAg3Rjx5Qu8DDp8vkZKKPSIIcHkDhUxfF7JLxIyw1FTLqPgWg/640?wx_fmt=png&from=appmsg)

作为“构建模块”部分的最后一部分，我想重点介绍一下 Anthropic 和 OpenAI 提供的一些工具，虽然它们本身不是 LLM，但可以在 LLM 应用中发挥重要作用。

_审核_：OpenAI 和 Anthropic 都提供高级审核 API，可以审查文本并标记潜在的安全问题。这些工具足够复杂，可以区分细微的短语，例如“我希望你杀死这个演示”和“我希望你杀死演示者”。许多 LLM 应用程序在执行应用程序逻辑之前将这些审核端点集成为初步步骤。

_语音：_语音转文本和文本转语音技术已经变得快速可靠，使大多数基于文本的应用程序能够无缝地适应基于语音的应用程序。然而，值得注意的是，大多数语音驱动的 LLM 应用程序的工作方式是先将语音转换为文本，然后使用此处讨论的基于文本的 LLM 工具。本质上，它只是一个不同的用户界面。

_图像生成：_图像生成已取得显著进展，是一种经常与 LLM 一起使用的强大工具。虽然它不是由 LLM 直接支持的，但它补充了许多 AI 驱动的应用程序，扩展了它们的功能。

_批处理：_如果您允许 24 小时内处理请求，而不是要求立即响应，OpenAI 等托管模型提供商会提供高达 50% 的折扣。这对于后台任务（例如数据分析）特别有用。通过利用批处理，您可以大幅降低成本，尤其是对于不需要实时结果的任务。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhorzA7Fb59j2jmVN38XtAS6kybUqFfJ0vI7JoTwwdiaV1bXkmYRVPTqHg/640?wx_fmt=png&from=appmsg)

接下来，我们将回顾一些基本的 LLM 应用程序。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoFqjpvepMnzU1mOntAp4ibwYq7D4s2red3V8t5Yrb70UibCRibsCQaariag/640?wx_fmt=png&from=appmsg)

LLM 应用的第一个主要原型是代码生成。LLM 擅长执行各种任务，从生成基本函数到跨多个文件进行上下文修改，甚至构建全栈功能。通过分析多个文件作为输入，这些模型可以保持一致性并简化开发工作流程。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoNsyVIgrvUQvUJ9sYEDXf1xlfXhwVI67BvkatLK9Tu0IeCkSnFyj7IA/640?wx_fmt=png&from=appmsg)

  

该领域最突出的工具是微软的GitHub Copilot，拥有超过一百万付费客户。另一个例子是Cursor，这是一款集成了 AI 功能的代码编写工具，可以生成代码、开发功能并跨代码库执行语义搜索。这真是令人难以置信。甚至谷歌也报告称，其 25% 的新代码已经由 AI 编写。

人工智能驱动的代码生成使生产力有了显著提高，使其成为开发人员必不可少的工具。正如一家市值数十亿美元的公司的首席技术官告诉我的那样，“现在，没有采用人工智能的开发人员被认为是低效的。”虽然我们将在本次演讲中探讨各种初创公司和工具，但我想强调的是，人工智能不再是软件开发的“未来”工具——它已经成为标准。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoa8Af7hlLgRSQKPt1R26WStoxexoaF3wrexGx93WHkxTqfCnj3EGB6A/640?wx_fmt=png&from=appmsg)

代码生成的一个值得注意的类别是文本到 SQL。人工智能擅长生成数据库查询，即使是非技术用户也可以轻松地从数据存储和仓库中提出问题。LLM 模型可以分析可用的数据结构（包括表和列），并生成复杂的高级查询。我非常依赖人工智能进行 SQL 查询，有些情况下它会产生我最初认为不可能的查询。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhosflPtFrOM5Q0Hrx70GO1CGJal3ODwyAqtwQtPD7YGYaO6jJWDdXpdw/640?wx_fmt=png&from=appmsg)

文本转 SQL 甚至可以改善面向客户的应用程序。传统的过滤器界面（通常用于通过下拉菜单、输入提示和标签缩小表中的数据）是 CRM、客户支持工具和类似平台的主要内容。这些界面通过在后台生成 SQL 查询来检索结果。

有了人工智能，这些繁琐的基于过滤器的用户界面将被自然语言输入所取代。用户现在可以输入诸如“美国拥有 50-100 名员工的公司”之类的查询，人工智能会自动生成相应的 SQL 查询，从而无需使用复杂而臃肿的界面。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoCmUGllAtErlbTjAOc0ycRtmL5OA1EQjwJsdCAEkEkic5b5FR8zlXUow/640?wx_fmt=png&from=appmsg)

摘要是 LLM 的核心优势之一。通过提供文本，您可以获得简洁、高质量的摘要。摘要也可以结构化，例如将新闻文章压缩为推文或将历史文章转换为时间轴。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoqkvxiaXdgaVNLumaWsbvS8ww2Bml5UgwDqwanVPqJpjVUq9vtVeIeQw/640?wx_fmt=png&from=appmsg)

以下是使用我的软件Booklet创建的电子邮件简报示例。它会分析社区中的新帖子和讨论，并自动生成所有内容。电子邮件中的主题行、标题和摘要均由 AI 生成。此简报每天发送给数千人 — 完全自动化，无需人工干预。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho3T18DODib8OO8fXetPcLxXngbseSTBcibfRWhyarJribxCHS6VFLWyibUg/640?wx_fmt=png&from=appmsg)

之前，我提到模型提供商提供免费的安全审核工具。但是，LLM 也可用于构建更高级的基于规则的审核系统。例如，在客户支持论坛中，您可以向 LLM 提供社区规则，并让其审核帖子以确保合规。这些自动化社区管理系统快速可靠。

有趣的是，大多数审核申请还会要求 LLM 提供其判断的理由。要求模型解释其决策不仅增加了透明度，而且通常还能提高其准确性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho1uWciahibht9YU1b6HfICn21VkX7jK4K6XdLY5qLQAFhaNJbf2z7PiavA/640?wx_fmt=png&from=appmsg)

下一个原型是文本生成，LLM 擅长创建新内容。一个特别有效的用例是将两个现有文档合并为一个连贯的新文档。例如，如果您有一份文档的标题为“如何申请报销”，另一份文档的标题为“如何将您的孩子添加到您的帐户”，您可以提示 LLM 生成一篇新文章，例如“如何代表孩子申请报销”。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoumLpMYVibC8Aqgv2uZBJbO5PnjZiaa49vodT8mQGYLiaS8aSGLRXM3NxQ/640?wx_fmt=png&from=appmsg)

文本生成是许多营销初创公司的关键功能。例如，  LoopGenius 利用 LLM 自动生成、测试和优化 Facebook 广告。Copy.ai  和 Jasper等工具 专注于为营销页面创建内容，帮助企业改进其 SEO 策略。

然而，人工智能生成的内容正在充斥互联网。现在，公司比以往任何时候都更容易在其网站上添加数百万个页面，导致内容过剩。因此，谷歌很可能会调整其算法来解决人工智能驱动内容的泛滥问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoyE0CVtU6PAwyphbAGSoBQktFHXhP1QJawtxjsys5bBfNKxefg6vpiaA/640?wx_fmt=png&from=appmsg)

下一个原型是分析，LLM 可以评估数据并提供决策。例如，您可以让 ChatGPT 比较职位描述和简历，以分析候选人是否适合该职位 - 而且它在这方面的表现非常出色。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho5rQuWGG3zr32v65XaVeSCHwujGJhwOKkQ5KtOdbiczjy7WFyZxJnawA/640?wx_fmt=png&from=appmsg)

在 Find AI，我们也利用了分析。当你搜索“养狗的创业公司创始人”时，系统会要求 OpenAI 逐一查看个人资料，并确定“这个人是不是养狗的创业公司创始人？”

目前，招聘是分析最常见的用例之一。许多公司依靠人工智能进行初步申请人筛选，大大简化了招聘流程。 申请人人工智能 就是一个例子，但该领域还出现了许多类似的工具。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoKTN4W412B2KiaTUm3w1WkTE4y3HD7oDFoquADAI6OFzDKojMae24oMQ/640?wx_fmt=png&from=appmsg)

意图检测是我最喜欢的 LLM 应用之一。我们都遇到过传统的电话菜单，上面写着“按 1 登记新客户，按 2 结算，按 3 销售”，等等。人工智能可以通过简单地询问“您为什么打电话？”来取代这个过程，然后将呼叫者路由到相应的部门。这种技术被称为意图检测，即人工智能将用户的输入映射到一组预定义的选项中。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBholsFgrnhxZmwQDNLmGENznibzhtUrIEuf4CQxUkANYXbf0of2jnkdbqg/640?wx_fmt=png&from=appmsg)

意图检测是一种基础技术，广泛应用于更高级的 AI 应用中，因为它使系统能够浏览决策树。许多客户互动本质上是一系列决策，而 LLM 可以通过将这些流程转换为自然语言交流，让这些流程变得无缝衔接。例如，在 Find AI，每次搜索都从意图检测步骤开始，我们会问 LLM，“这个查询是关于个人还是公司？”

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho3dAKGiblpj6ogx2SVDNGQiaOTV9rIKxvgwVUgfRyY4suMtx8PUoV6KoA/640?wx_fmt=png&from=appmsg)

呼叫中心是意图检测的早期采用者，将其集成到客户支持和销售工作流程中。Observe  AI 和 PolyAI等公司 正在利用融合 LLM 和人工代理优势的解决方案重新构想这些功能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhos0j2OcGicSL9cWw7f8ichXx6lmDKlnDqQcHiabSWnwsSWe3y37SQbIAmg/640?wx_fmt=png&from=appmsg)

  

LLM 越来越多地用于数据标记分析，这是客户支持和销售系统等工具中的一项关键任务。标记和标签有助于跟踪功能请求或异议等内容，这些任务以前需要客户支持代理花费大量时间手动标记对话。现在，LLM 可以完全自动化此过程。

此功能对于分析历史数据特别有用。例如，您可以指示 LLM 审查所有过去与客户的对话，并确定公司请求 API 的实例。

在 Find AI，我们使用 LLM 在每次搜索运行后对其进行标记，应用诸如“特定公司人员”或“基于位置的搜索”之类的标签。

数据标记也与前面讨论的批处理功能完美匹配。通过允许最多 24 小时的响应时间，您可以显著降低成本，同时高效处理大量数据。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhog97yfh11tubKSH440huibQMCo7Fgag2OLKWGeeia1LLMbTkZSkXAXySQ/640?wx_fmt=png&from=appmsg)

构建 LLM 需要大量人工标记的数据，这导致过去十年中专门从事数据标记的公司（例如 Scale AI 和 Snorkel AI）的崛起。有趣的是，许多这些工具曾经完全由人类驱动，现在已经发展到同时包含人工智能和基于人类的标记系统。因此，现在有一个强大的生态系统，其中包含可用于数据标记的可靠工具，将人工智能的效率与人工输入的精确度相结合。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoEUyFSia6K9ucGaY0iaglYDf4RKhwB9aEiacD1PkHP6Eah2lJPvicXlLVTw/640?wx_fmt=png&from=appmsg)

在最后一部分，我们将探索 LLM 的高级应用，重点关注 AI 开发前沿的复杂和尖端技术。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoPCMHVutkUKUXrerltPoV5Du9MT2AbPQHbchCa9cbksdtlYL7OaQRkA/640?wx_fmt=png&from=appmsg)

我们将介绍的第一种先进技术是 检索增强生成 (RAG)。这种方法使 LLM 能够检索相关信息以改进其响应。用户输入查询后，LLM 会检索特定数据，将其输入模型，并生成更准确的输出。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhohiaZEWu56jTjveLUnrno2SSDehKKlbpCOUCjgrtpImcicQotc1sGtKSA/640?wx_fmt=png&from=appmsg)

RAG 的一个常见用例是改进帮助文档。例如，如果用户询问“如何提交费用报告？”我们希望 LLM 能够访问有关费用报告的相关文档以提供正确答案。但是，在每个查询中包含所有帮助文档的成本会过高，而过多的信息会降低准确性。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhomiabUwIw9s4SlhxHEIgaejlRJbE5LnZz0xUoNm8ic9cq3aRqM9ibMxYXQ/640?wx_fmt=png&from=appmsg)

RAG 的目标是检索并仅包含最相关的文档（可能是两三个）以协助查询。这是使用嵌入和矢量数据库的基础技术实现的

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoBP6RoyWss6F2qLcI0g4JAN7ByBoJol6KJT4yIrOS9FvK5qkDXmcvwg/640?wx_fmt=png&from=appmsg)

大多数 RAG 应用程序的工作方式如下：事先，所有数据（例如帮助文档）都被分解成较小的块，例如段落。每个块都嵌入并存储在矢量数据库中。当用户问“如何提交费用报告？”之类的问题时，系统只会从数据库中检索最相关的文章。通过将这些有针对性的信息输入 LLM，RAG 可以增强响应能力。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoaibrbQEnGaP9dAWvvmibibvRy9V0jfIYA9Uuic3fZ84bD9rQhp8vSLsIdg/640?wx_fmt=png&from=appmsg)

RAG 是当今许多 LLM 应用程序的基础，因为它允许公司将独特的、特定于业务的信息纳入响应中，同时保持成本可控。该技术已广泛应用于客户支持工具，例如 Intercom 的聊天机器人，并为其他 AI 驱动的应用程序（如 Perplexity AI）提供支持。

在许多方面，RAG 是企业用来根据其特定逻辑和需求定制 AI 系统的核心方法。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoHTl4vQ4Jfsibph7iakh69KETUkRyrUjtK1u9ksbYVOZrK6ZDInNOzoxA/640?wx_fmt=png&from=appmsg)

下一个先进技术是代理，这已成为人工智能领域的热门话题。如果您今天访问创业加速器，您可能会发现十几家初创公司正在宣传其基于代理的解决方案，其中许多公司筹集了数百万美元的资金。

_代理的定义仍然有些不确定，但我喜欢《大型语言模型快速入门指南》_中的说法 ：代理是可以访问工具的 LLM。这些工具定义了代理的功能，理论上可以是任何东西。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoWgWtkYh92tlduc5f93xKv2gscicblicFkoibTkx0wKibk9Slz0GFQwASeg/640?wx_fmt=png&from=appmsg)

目前最流行的代理是 ChatGPT。如果你向 ChatGPT 询问它可以访问的工具，它会列出：  用于记忆的 _Bio_ 、 用于图像生成的 _DALL-E 、用于执行代码的__Python_ 和 用于互联网搜索的_Web_ 。这也是 ChatGPT 与 OpenAI API 之间的关键区别：这四个工具不向 API 用户提供。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoJmRhft8VRvzs1fYF5Zp2YaENOlnoZ5bB7ndXTpRZtmBTjfCxjt5yLg/640?wx_fmt=png&from=appmsg)

开发人员可以使用代码为代理商创建工具，实现从检索数据、提交表单到处理退款等各种功能。这些工具可以结合用户特定的上下文，并包含保护措施和限制，以确保正确使用。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho34B5cX8oLHOKfiamsESc2MfExMzBTxCpME9ZjoVMavCsZZDhJWwtZJA/640?wx_fmt=png&from=appmsg)

LLMS 现在甚至可以与计算机交互，将其功能扩展到传统任务之外。机器人流程自动化 (RPA) 长期以来一直允许开发人员自动执行浏览网站或执行操作等操作。然而，代理正在进一步发展。例如，Anthropic 的新计算机使用 功能为 LLM 提供了一台计算机，使他们可以执行诸如网页浏览、单击按钮和响应错误消息等任务。

这一进步具有重大意义。与传统的 RPA 工具相比，代理更可靠，适应性更强，更适合动态和复杂的工作流程。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoziaJ9lmLicrx6LClCiagqEkmK90uhkpBib0gsyLNG7hkFpnbXoaJSkQictg/640?wx_fmt=png&from=appmsg)

代理代表着当今人工智能的前沿，初创公司为 LLM 配备了各种工具来处理复杂任务。Veritas  Labs 正在开发代理，以实现医疗保健运营和客户支持的自动化。AiSDR  创建了一个虚拟销售员，可以自主寻找潜在客户、发送电子邮件、回复客户询问和安排会议。与此同时，  Cognition AI 推出了 Devin，他被誉为“世界上第一位人工智能软件工程师”，能够接受任务并编写完成任务所需的代码。

代理商正在不断突破 LLM 技术的界限，实现一些首批完全自主的 LLM 应用程序。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoR73qHVMiclibJWsvAKGCFSwlRBCaRPkKqVRjqwfzwD2j4T3OORBnLecw/640?wx_fmt=png&from=appmsg)

我要讨论的最后一个高级应用是 Swarm 的概念——协作实现共同目标的 AI 代理。OpenAI 通过一个名为“ Swarm ”的开源项目引入了这个想法以及这个名字。其核心概念是拥有一支由专门的 AI 代理组成的团队，它们共同工作，每个代理都专注于特定任务。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoCGL97jcFdzljJSos25icbKvp6DDXa0KXV76RIdI8Sq9TIu0hdTs6WBg/640?wx_fmt=png&from=appmsg)

例如，想象一下一个专门用于处理费用报告的集群。一个代理可以指导用户提交费用报告，另一个代理可以通过访问相关数据（如过去的报告或向团队成员发送消息）来审查和批准这些报告，第三个代理可以处理报销，包括发送付款和更新簿记。通过将任务分配给多个代理，您可以增强安全性和控制力 - 例如确保费用审查代理仅处理文档，而不会访问提交者的主观信息。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoASj1ZicRXkgcf7hBUOw0tkA55U3QtEKbyHuuEehpNNsNvXuzQe6RmgA/640?wx_fmt=png&from=appmsg)

群体代表着生成式 AI 应用的近期未来。随着代理平台的成熟和代理协作标准的出现，群体的采用可能会得到广泛推广，为 AI 驱动的工作流程带来新的可能性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBho4xzHJKZIU2RPvtnOV3fnSJeOkaACpicQWRp2icKRicnz4RibQxnWyXaYJw/640?wx_fmt=png&from=appmsg)

本次演示的目的是帮助您了解人们实际上是如何使用 LLM 的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoSahbyEac3rGo91czHrFIBr1yDC2nrr7PjaMySSUF7IKv7EpkxZxolA/640?wx_fmt=png&from=appmsg)

我们介绍了聊天、嵌入和语义搜索等构建块。然后，我们探索了代码生成、摘要、审核、分析、意图检测和数据标记等基本应用。最后，我们探索了高级应用 - 例如 RAG、代理和群集。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ5zI8V9Ctibia4BCJqxSjBhoyNBNMc6N5ia4SzzMkpCtia7MicKxcKZ6rExuicvMGW8bUEibWyicUwwrGkDg/640?wx_fmt=png&from=appmsg)

了解 LLM 应用程序的原型可以帮助您发现利用 AI 改进业务流程和工作流的机会。此外，关于托管与自托管解决方案以及潜在供应商的讨论应该可以帮助您做出明智的决定，确定何时构建还是购买以及如何评估各种工具的复杂程度。

在软件工程领域，人工智能已经成为现实，而非未来，我相信我们将看到这种变革性影响扩展到许多其他职能和行业。感谢您今天抽出时间与我探讨这些想法。