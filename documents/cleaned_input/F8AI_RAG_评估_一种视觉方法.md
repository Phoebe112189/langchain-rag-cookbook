---
eid: 15c179517d86
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJywS4uHnkgD5fL8hVodXhq2TnlkKDF05FMTVx61S2wQucyibhr3haRVicg/0?wx_fmt=jpeg)

RAG 评估：一种视觉方法
=============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyHJciaWDe4u5zXKKbiajITI4HO94E77xwcicMfibs19ILACvvWBmDibic3YJg/640?wx_fmt=jpeg&from=appmsg)

  

  

检索增强生成 (RAG) 应用程序只有在响应查询而检索到的信息与查询的目的相关且一致时才有价值。

查询经常会产生语义相关但无法解决特定问题的结果。在某些情况下，还可能会返回不相关的信息，从而可能分散语言模型的注意力并产生不正确的结果。

在本文中，我将描述开发 RAG 应用程序时常见的挑战以及评估和改进检索到的上下文的可视化方法。

RAG 挑战
======

要理解为什么检索增强生成 (RAG) 应用程序的性能不如利益相关者预期，有几个关键方面需要考虑。首先，让我们概述开发 RAG 应用程序的常用方法。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyqV2EhoYl5jqf1vUS5NrCZia1eoPSXC8SEZoicZaibSITTDOGwVtKKmIWQ/640?wx_fmt=jpeg&from=appmsg)

RAG 概述。来源： https: //medium.com/@luizhsalazar/rag-e-llm-local-prompt-aumentado-26f6580019a0。

  

如上图所示，RAG 应用程序中的标准流程如下：

1.  **用户输入**：用户向应用程序提交查询（提示）。
2.  **文档检索**：应用程序搜索知识库以检索相关文档。
3.  **上下文集成**：检索到的文档用作语言模型的上下文。
4.  **提示模型**：查询和上下文被传递给模型。
5.  **模型生成**：模型处理输入并生成答案。
6.  **输出**：生成的答案返回给用户。

然而，当我们使用 RAG 应用程序时，可能会出现几个挑战，分为**检索问题**和**生成**问题。以下是概述：

检索挑战
----

*   **不相关的结果**：检索步骤可能会返回与查询上下文不相关的文档。
*   **不完整检索**：由于索引不完整或数据分块不当而丢失关键上下文。
*   **嵌入质量**：较差的嵌入会导致检索效果不佳，尤其是对于特定领域的数据。
*   **查询歧义**：不清楚或过于宽泛的用户查询会导致检索效果不佳和生成效果较弱。

世代挑战
----

*   **幻觉**：语言模型可能会生成检索到的上下文不支持的不正确或虚构的信息。
*   **上下文过载**：检索到的数据过多会使模型混乱，从而导致响应不太准确。
*   **提示灵敏度**：提示中的微小变化可能会导致输出的显著变化。
*   **令牌限制**：大型输入（查询 + 上下文）可能会超出模型的令牌限制，从而截断重要信息。
*   **错误传播**：检索中的错误可能会导致有缺陷的生成输出。

为简单起见，在本文中，我将重点关注**检索挑战**以及如何改进知识库返回的结果。

当简单的向量搜索失败时！
============

让我们举一个例子，当仅信任知识库不足以获得准确的结果时。让我们将“Thoughtworks 技术雷达 2024”视为我们的知识库，并尝试使用 RAG 策略从中提取有价值且值得信赖的信息。

> Thoughtworks 技术雷达每年两次发布，内容涵盖工具、技术、平台、语言和框架。此知识共享工具基于我们全球团队的经验，并突出显示您可能希望在项目中探索的内容 — https://www.thoughtworks.com/radar。

为了运行此示例，选择的向量数据库是ChromaDB，因为它简单且易于本地使用。为了避免开发过程中的高昂成本，分别选择了 OpenAI 的`text-embedding-3-small`和`gpt-3.5-turbo`作为嵌入和输出模型。

由于本文的重点是演示**如何评估**而不是如何从头开始构建 RAG 应用程序，因此我将跳过有关如何从文件创建嵌入以及如何将数据存储在向量存储中的详细信息。也就是说，考虑一下要求，我们已经有一个名为`techonology_radar`ChromaDB 的集合，并且所有嵌入数据都使用所选的嵌入模型存储在我们的向量存储中。

无需多言，要开始评估数据与用户查询的相关性，事先考虑一些问题很重要。因此，让我们重点讨论涵盖文档关键部分的三种不同类型的问题：

1.  **贡献者是谁？**
2.  **对于检索增强生成 (RAG) 有哪些建议？**
3.  **应采用哪些工具？**

请注意，第一个问题更**准确**，也更容易在文档中找到答案。另一方面，最后两个问题相当**宽泛和开放**，可能会导致大型语言模型出错。下面的脚本说明了如何查询文档并根据问题检索最相似的块。在此示例中，仅检索了 5 个最相关的块（`n_results=5`）。

  

    query = "Who are the contributors?"

  

结果如下（为了简单起见，仅显示**第一个块）：**

© Thoughtworks, Inc. All Rights Reserved.5  
Contributors  
The Technology Advisory Board (TAB) is a group of 20 senior technologists at Thoughtworks.    
The TAB meets twice a year face-to-face and biweekly virtually. Its primary role is to be an    
advisory group for Thoughtworks CTO Rachel Laycock.  
The TAB acts as a broad body that can look at topics that affect technology and technologists    
at Thoughtworks. This edition of the Thoughtworks Technology Radar is based on a virtual meeting    
of the TAB in September 2024.   
  
Rebecca Parsons (CTO Emerita)  
Camilla Falconi Crispim  
James Lewis  
Ken Mugrage  
Scott Shaw  
Rachel Laycock (CTO)  
Martin Fowler (Chief Scientist)  
Erik Dörnenburg  
Selvakumar Natesan  
Shangqi Liu  
Sofia Tania  
Vanya Seth  
Will Amaral  
Bharani Subramaniam  
Mike Mason  
Maya Ormaza  
Birgitta Böckeler  
Neal Ford  
Thomas Squeo  
Pawan Shah

我们可以看到，结果相当不错，而且看起来有正确的上下文来回答用户的查询。请注意，我们在检索到的块中拥有 20 位贡献者，就像我们在原始文档中一样（下图）。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyMLJlx2O5y5uEyaSs2JRibTHz1SmQRvgcu4Nq80iciaFUFzwXWrqia3o0Ew/640?wx_fmt=png&from=appmsg)

原始文档的贡献者部分。来源： https: //www.thoughtworks.com/en-br/radar

  

遵循 RAG 策略，下一个“自然”步骤是将从知识库中检索到的上下文包含在提示中。对于此步骤，开发了一个简单的提示以实现公平的结果。下面的脚本说明了这一点（请注意`temperature=0`在输出答案中实现尽可能多的确定性）。

def query\_answer(query, context, model="gpt-3.5-turbo"):  
    messages = \[  
        {  
            "role": "system",  
            "content": "Use the provided context to generate an answer that strictly adheres to the given information without adding any extraneous details. "  
            "Make sure that your response is fully supported by the provided context. Do not make assumptions or add information not explicitly contained within. "  
            f"# Context: {context}"  
            "# Output Format: "  
            "Respond in a concise paragraph, clearly answering the question or addressing the prompt using only the context provided. Do not include any information that is not present in the context."  
        },  
        {"role": "user", "content": query}  
    \]  
  
    response = openai\_client.chat.completions.create(  
        model=model,  
        messages=messages,  
        temperature=0  
    )  
    content = response.choices\[0\].message.content  
    return content

输出答案如下：

**查询**：贡献者是谁？  
**回答**：本版 Thoughtworks 技术雷达的贡献者  
包括 Rebecca Parsons、Camilla Falconi Crispim、James Lewis、Ken Mugrage、  
Scott Shaw、Rachel Laycock、Martin Fowler、Erik Dörnenburg、Selvakumar  
Natesan、Shangqi Liu、Sofia Tania、Vanya Seth、Will Amaral、Bharani  
Subramaniam、Mike Mason、Maya Ormaza、Birgitta Böckeler、Neal Ford、  
Thomas Squeo 和 Pawan Shah。

答案是**正确的**......太棒了！

> **但是……等等！**我们定义的其他更广泛、更开放的问题怎么办？让我们也这样做。

对于其他问题，我们将重点关注第三个问题—— **“应采用哪些工具？”——**然后让我们检查输出答案：

> **问题**：应采用哪些工具？  
> **答案**：根据提供的内容，应采用的工具是**用于视觉回归测试的 Applitools Eyes 和用于云安全的 Wiz。Applitools** Eyes 已被证明是测试工具箱的宝贵补充，特别是对于 UI 测试策略，而 Wiz 因其在云安全管理早期检测风险和威胁的能力而受到称赞。这两种工具都得到了团队的积极评价，并建议采用。

答案是**错误的**......虽然很接近正确答案，但却很不完整！

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyrSd2rByEDLbDqxXTwJ4govXIRh10MAibBIu1BRjYdIBR4s9EAUFZGQQ/640?wx_fmt=jpeg&from=appmsg)

工具部分改编自原始文档。来源：作者。

  

上图显示，LLM 输出答案仅突出显示了列表中 5 个项目中的 2 个。让我们深入了解发生这种情况的原因（或尝试了解 🙃）以及如何改进它。

相关性和干扰
======

在 RAG 系统中，**相关性是指特定****文本块直接解决查询的**概率。此概念是特定于任务的，因为确定相关性的标准可能因问题的性质和期望结果而异。

另一方面，**干扰项是****与查询实际上不相关的**结果。如果将此信息传递给大型语言模型，模型往往会受到此信息的干扰并输出次优结果。

这一点很重要，因为对于用户以及构建此类系统的开发人员和工程师来说，由于干扰而导致的模型不良行为**非常难以诊断和调试**。因此，让检索系统变得强大并返回相关结果且不会分散模型注意力的结果非常重要。

嵌入投影
====

UMAP（均匀流形近似和投影）是一种强大的降维工具，在处理 RAG 应用中的高维嵌入时特别有效。通过降低嵌入向量的维数，同时保留其局部和全局结构，UMAP 可以实现更快的相似性搜索和更高效的聚类。

UMAP 不仅提高了计算效率，还有助于**可视化数据中的关系**，从而更容易解释嵌入的分布方式以及检索特定结果的原因。然后，我们要采取的第一步是使用 UMAP 技术投影存储在二维中的数据。

> 重要的是要记住，我们的集合中存储了 147 个向量，每个向量有 1536 个维度 - 这是`text-embedding-3-small`嵌入模型的默认维度。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyWXvqMkvuuibLHzOTeNcgsP2hP6zn3Gib7MBmqcmh6XWH5bqm0YdiceySw/640?wx_fmt=png&from=appmsg)

嵌入投影。来源：作者。

  

在上图中，每个点代表向量存储中的一个向量。现在，为了可视化用户的查询及其与从我们的集合中检索到的文本块的关系，我们需要对用户的查询和检索到的块进行矢量化。考虑到查询**“谁是贡献者？”**，嵌入投影如下所示：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyS3QSuAB38vtqnGcyBGibBzf8TYH1vibCVpaQrSibVZz21MkPVlWqk5oiaA/640?wx_fmt=png&from=appmsg)

针对用户查询“贡献者是谁？”的嵌入投影。来源：作者。

  

> **“X”代表**用户的查询，“绿色圆圈”代表检索到的块。

请注意，即使在此查询中，检索到的块包含准确的上下文并导致 LLM 输出正确的答案（参见上一节），在视觉表示中，“绿色圆圈”也不太接近用户的查询。对此的一个可能的答案是，语言模型可以将检索到的第一个块视为最相关的，并专注于它来完成输出答案。

现在，让我们探索另一个例子——一个最棘手的例子🧐。如前所述，用户的查询越开放、越广泛，知识库就越难以检索有意义的块以准确地引导 LLM 找到答案。因此，让我们以**“采用什么工具？”**这个问题为例，并将检索到的块可视化到投影中。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyMeeZWiaDLqeRBak9ktDVo4elOiaKNcJic1OIp6EqWsjR2Yo4kSHz1KPXQ/640?wx_fmt=png&from=appmsg)

针对用户查询“要采用哪些工具？”嵌入投影。来源：作者。

  

请注意，我们有一个向量靠近用户的查询，但其中两个向量非常远，这可能表示结果分散了注意力。而且，正如我们从之前的 LLM 输出中看到的那样，答案是不完整的——输出答案仅突出显示了列表中 5 个工具中的 2 个。

现在可能出现的一个问题是：“为什么在上一个问题中，点距离的投影看起来非常相似，但语言模型可以提供准确的答案？”正如OP-RAG上的研究论文所示，即使通过向量搜索检索到 400 个块，在最简单的基准测试中， **LLM 也有超过 50% 的时间无法找到相关信息**。

但是..让我们用一些魔法来处理这些结果！

查询扩展
====

提高检索到的块的相关性的一种方法是使用一种称为**查询扩展**的技术。简而言之，它接受用户查询并将其转换为强大、精炼的提示，从而提高从检索系统中提取正确数据的机会。让我们探索两种强大的策略：**使用生成的答案进行扩展**和**使用多个查询进行扩展**。

使用生成的答案进行扩展
-----------

让我们关注最容易忽略相关上下文的问题：“要采用哪些工具？”。想象一下，我们可以对这个问题给出一个**假设的答案**，为原始用户的查询提供更多背景信息。这就是**基于生成的答案的查询扩展的**用武之地。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJy9c7P4NFBb3yafNu3Nj6Z6p7n88Dlzp1R8rMDKX4ZBsT1MaQyPzKhMw/640?wx_fmt=png&from=appmsg)

扩展并生成答案。来源：AI 高级检索（深度学习 AI 短期课程）

  

为了实现这一点，请考虑一个专门针对此领域完成工作的简单 LLM 提示：

> “您是一位乐于助人的专家技术研究助理。请为给定的问题提供一个示例答案，该答案可能在技术雷达报告等文档中找到。”

然后，根据原始查询运行此提示，我们得到以下答案：

> **扩展查询**：要采用哪些工具？可以考虑采用的一个工具是**Kubernetes。Kubernetes**是一个开源容器编排系统，可帮助自动部署、扩展和管理容器化应用程序。它提供了一个平台，可以轻松高效地管理容器化工作负载，从而更容易以一致的方式部署和扩展应用程序。Kubernetes 因其能够提高开发人员的工作效率和简化云原生环境中的操作而广受欢迎。希望采用  
> 微服务架构或大规模运营容器化应用程序的组织可能会发现 Kubernetes 是一个值得采用的宝贵工具。

这次，原始查询配备了生成的信息，并**通过一些上下文增强了查询**。有了这个丰富的查询，系统可以定位更多有用的结果以作为上下文进行检索。接下来的步骤，我们遵循之前运行的相同方法：运行查询（使用生成的答案）以搜索类似的块并绘制项目嵌入以检查结果。将“橙色 X”视为扩展查询，“红色 X”视为初始查询。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJymMH15gyGkUxnysMicsaUNI8q54U3NiaUyOprlXIn9p5g3uHeAFiaPnhoQ/640?wx_fmt=jpeg&from=appmsg)

使用生成的答案对扩展查询进行嵌入投影。来源：作者。

  

太棒了！这种技术确保我们**深入挖掘**而不是广泛挖掘。可以想象，我们检索到的上下文更接近用户的查询，并且返回的结果不会分散太多注意力。看起来，与运行原始用户的查询（没有改进）相比，我们的输出答案会更好。让我们检查一下！

> **查询**：应采用哪些工具？  
> **回答**：建议采用**SOPS**、**Testcontainers**和**CAP**工具。  
> 建议使用 SOPS 进行加密文件编辑，使用 Testcontainers 创建具有 Dockerized 依赖项的可靠测试环境，使用 CAP 在 RabbitMQ 或 Kafka 等分布式消息传递系统中实现 Outbox 模式。这些工具在机密管理、测试环境创建以及确保数据库更新和事件发布中的原子操作方面具有优势。

再次，答案是**错误的**......虽然很接近但仍然不**完整**！

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyvGBgZ4aGYXofQfN1xnPOo2NzP5OPhL2VfWvwspzGYLDWmIlf4kJEVw/640?wx_fmt=jpeg&from=appmsg)

工具和语言框架部分改编自原始文档。来源：作者。

  

然而，让我们关注好的一面：正如本次评估实验所预期的那样，语言模型生成的答案与之前的答案不同。值得注意的是，由于我们的扩展查询提到“Kubernetes”和“容器”是要采用的工具，因此该模型很可能也采用了这种上下文来支持其答案。

使用多个查询进行扩展
----------

最初，该技术采用原始查询，将其传递给 LLM 以生成几个新的相关查询，然后将这些新查询与原始查询一起传递给矢量数据库。多查询扩展采用散弹式方法，创建原始查询的多种变体，以**在知识库中撒下更大的网**。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyJKfR97LaSwUQ66Ksn5875yPpFahS598CiapgERGnGTjsfeTMxucyDgQ/640?wx_fmt=png&from=appmsg)

使用多个查询进行扩展。来源：AI 高级检索（DeepLearning AI 短期课程）

  

考虑以下提示以从大型语言模型中获取我们的附加查询：

> “你是一位乐于助人的专家技术研究助理。请为给定的问题提供一个示例答案，该答案可能在技术雷达报告等文档中找到。针对**所提供问题，建议最多五个其他相关问题，以帮助他们找到所需的信息**。  
> 仅建议简短的问题，不包含复合句。建议涵盖主题不同方面的各种问题。确保它们是完整的问题，并且与原始问题相关。每行输出一个问题。不要给问题编号。”

因此，我们提出以下建议：

*   **市场上有哪些新兴技术？**
*   **这些工具在易用性方面如何比较？**
*   **采用这些工具可能面临哪些挑战？**
*   **有哪些公司实施这些工具并取得成功的显著案例？**
*   **这些工具如何解决安全和数据隐私问题？**

值得注意的是，每个变体都强调了原始问题的一个略微不同的方面，从而帮助检索系统探索主题的各个方面。现在，让我们可视化嵌入投影，包括相关查询和原始查询以及检索到的所有块。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyjicqjcibbK3gBM5ya5bTM0XZibzia5GtdfJItDQ23qCWAH9ibnXVWs2pBpw/640?wx_fmt=png&from=appmsg)

针对具有多个查询的扩展查询的嵌入投影。来源：作者。

  

**太棒了！**我们可以在图中看到，从知识库的不同部分检索到了大量不同的块。检索到的块（绿色圆圈）与查询（橙色和红色 X）的接近度表明系统检索的是上下文相关的信息。

将此图与上一个图（生成的答案）进行比较，可以清楚地看出该方法可以检索知识库中许多不同部分的上下文，而不是仅关注一个特定主题。当原始查询不能包含用户想要表达的所有含义时，这一点尤其重要。如果应用程序能够包含更多与原始查询相关的问题，则检索系统在查询适当的上下文时可以更加准确。

最后但同样重要的一点是，让我们运行原始用户的查询，包括检索到 LLM 提示中的所有块，并检查输出答案。

> **问题**：要采用哪些工具？  
> **回答**：要采用的工具是**Bruno**、**K9s**、**SOPS**、**可视化回归测试  
> 工具**、**Wiz**和**LinearB**。这些工具因其有效性而得到认可  
> ，并建议在项目中采用。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIO6HibYDMV03yrUFYhHvHJyuIwTcU0vTiaJEeziaDPgqct5zGy1OCqLrjLvMkTboCo9scjbzqEmq3fA/640?wx_fmt=jpeg&from=appmsg)

工具部分改编自原始文档。来源：作者。

  

**做得好！**这次我们取得了更好的结果！可以检查原始文档中建议采用的所有工具是否都在 LLM 答案中列出。但是，仍然包含一个不正确的工具（LinearB），出于某种原因，语言模型无法理解它属于“试用”部分，而不是用于采用。

结论
==

检索增强生成 (RAG) 代表了检索机制与生成式 AI 相结合的重大进步，使系统能够更准确地生成事实和上下文相关的输出。本文展示了视觉方法如何增强评估过程，为分析系统性能提供了清晰的视角。

主要要点包括：

1.  **可视化作为评估工具**：视觉方法可以更直观地了解 RAG 的性能，有助于确定优势和改进领域。
2.  **相关性和干扰**：相关性是有效表现的关键，而干扰可能导致输出不理想且难以调试。确保仅返回相关结果的强大检索系统对于优化输出准确性和用户体验至关重要。
3.  **查询扩展**：查询扩展是提高检索相关性的关键技术，因为它增加了提取准确且有意义的数据的可能性。通过生成答案或多个查询等策略优化查询可确保检索系统提供更精确的结果，从而提高 RAG 系统的整体性能和可靠性。

RAG 系统中检索机制与生成式 AI 的集成为创建更准确、更可靠的输出开辟了新的可能性。通过采用查询扩展等技术并利用视觉评估方法，我们可以改进这些系统，以提供始终相关的结果，同时最大限度地减少干扰。随着 RAG 的不断发展，优先考虑强大的检索和创新的评估方法对于最大限度地发挥其潜力并推进其在现实场景中的应用至关重要。

参考
==

*   DeepLearning.ai 的“使用 Chroma 进行 AI 高级检索”短期课程  https://www.deeplearning.ai/short-courses/advanced-retrieval-for-ai/。
*   “通过提示大型语言模型进行查询扩展” https: //arxiv.org/abs/2305.03653。
*   “RAG e LLM 本地：提示 Aumentado”  https://medium.com/@luizhsalazar/rag-e-llm-local-prompt-aumentado-26f6580019a0。
*   “Thoughtworks 技术雷达” https: //www.thoughtworks.com/radar。