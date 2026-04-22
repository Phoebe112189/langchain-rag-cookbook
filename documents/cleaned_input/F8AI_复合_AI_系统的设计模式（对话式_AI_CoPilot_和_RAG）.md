---
eid: b5edf7192c72
is_stale: false
matched_chains:
- optical:LPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfDeGAPkzRu8jB5GfUVgiajScibb5z00P86JU5ObyUSEX1XE6dTLC9HaRQ/0?wx_fmt=jpeg)

复合 AI 系统的设计模式（对话式 AI、CoPilot 和 RAG）
===================================

劳纳克·贾恩 劳纳克·贾恩 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如何使用开源工具构建可配置流程和复合 AI 系统。

什么是复合人工智能系统？
============

最近，伯克利的研究人员写了一篇文章——《从模型到复合人工智能系统的转变》，其中他们汇总了 LLM 应用程序的进展，并强调了组件的复杂管道协同工作以构建智能系统的不断发展性质，而不是封闭的单一模型。虽然最终的系统可能使用相同的底层模型（如 GPT4），但提示和上下文使其被称为不同的组件。

这些系统的一些常见部署模式：

1.  RAG（_检索_和理解是关键） ——通过访问思维生成、推理和上下文数据，这些系统会自我反思并尝试以高级方式理解用户的查询，然后再回复答案，理想的设置是agent辅助系统。当与面向用户的模型/系统（如对话模型）结合时，RAG 系统可以成为对话式 AI 或 CoPilot 系统的一部分。
    
2.  多agent问题解决器（_协作_角色扮演是关键） ——这些系统依靠协作和自动化解决方案构建，这些解决方案基于agent的输出，这些agent以明确的角色和目的相互输入。每个agent都可以访问自己的一套工具，并且可以在推理和规划其行动时承担非常具体的角色。
    
3.  对话式人工智能（_对话_是关键）自动化软件，如客户服务agent，可在应用程序/生态系统中与人类互动，并根据人类的输入和验证执行可重复的任务。这里最重要的方面是对话记忆和对话生成，让人感觉就像在与人交谈。对话模型可以访问底层 RAG 系统或多智能体问题求解器。
    
4.  CoPilots（_人机交互_界面是关键） ——通过访问工具、数据、推理和规划能力以及专业配置文件，这些系统可以独立与人类互动，同时解决封闭式解决方案的问题。成为 CoPilot 的关键区别在于了解人类的工作环境。例如MetaGPT 研究员：搜索网络和撰写报告、对 Devin 的慎重看法、让我们用 CrewAI 构建一些东西、Autogen Studio。
    

> 警告：根据我使用 LLM 部署多个系统后获得的证据，我可以肯定地说，这些系统并不是每个人都希望的灵丹妙药。就像任何其他 AI 系统一样，你需要围绕 LLM 进行大量工程设计才能让它们完成基本任务，即使这样，它们也无法保证性能的可靠性和可扩展性。
> 
> 有希望的道路：在您的生态系统中使用 LLM 的最大附加价值是启用机器学习，即了解您的产品或体验的薄弱之处，并将数据反馈到系统中，从而提高长期性能。想象一下取代或减少人工注释者的工作。但在封闭系统中，我们可以测试和评估 LLM 的输出，令人惊讶的是，它可以做很多事情！但成本很高……但同时也会生成数据以构建更好的 LLM :) 机器学习赖以生存的这种反馈效应是 LLM 的最大附加价值。

这些系统的组成部分以及它们如何相互作用以构建复杂的系统
===========================

复合人工智能系统通常使用相互连接的“模块”来部署，这些模块相互依赖来完成某些任务，并链接在一起执行设计模式。

这里的模块是指系统中的那些独立组件，它们可以在有或没有搜索引擎、LLM 等底层系统的帮助下执行明确定义的任务。一些常见的模块包括生成器、检索器、排序器、分类器等，传统上在 NLP 中称为任务。这些是特定于领域的概念抽象（例如，NLP 模块可能具有与计算机视觉或推荐系统不同的抽象模块，但它们可能都依赖于相同的底层模型服务或搜索提供程序）。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfqkegyFTNWiawPo6chCcR3uBbTgtgQzrpAIm1oL9aUTNk0pTSQNEzcjg/640?wx_fmt=png&from=appmsg)

模块的关键组件

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfvL9Z28XZJibStRnCnWddVwia6JP6ZdNgaGhHVpWcPk9gJGkt0qqklAHg/640?wx_fmt=png&from=appmsg)

一些其他通用模块

  

在流行的人工智能文化中，我们已经习惯了工具、agent、组件等术语，这些都可以被视为模块。

基于LLM的自主agent——复合人工智能系统中的关键模块
=============================

模块的一种形式是自主agent，它可以在 LLM 的帮助下以自主的方式进行推理和规划。自主agent可能依赖于子模块列表来决定如何在与环境交互时推理和规划动作。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfo4cC4pCics4qpad2FsYHE3UKialibN1XBrqKOQiaYPbYUJhnSicIDPFYbzw/640?wx_fmt=png&from=appmsg)

来源

  

自主agent模块的关键能力或技能：
------------------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfMLkQzw1mU3KZJahRpx4VuqID7icHDElVdjF72bKMVNlxS68MibjwYwCw/640?wx_fmt=png&from=appmsg)

推理能力，引发思路链，最终形成行动计划。

  

1.  推理——通过观察、提出假设和基于数据验证等来解决问题的逻辑方法。
    
2.  思想——推理的应用和连贯的因果关系的产生。
    
3.  思路链——将解决方案分解为一系列逻辑相连的推理的思维序列。
    
4.  规划——决策技能，用于制定子目标并构建从当前状态到未来状态的路径。这通常得益于能够访问底层环境以采取行动并从中学习。在此处阅读有关 LLM 规划的更多信息。
    
5.  工具——子模块，允许agent根据来自agent的指令与外部世界进行交互。
    
6.  行动— 顾名思义，这是agent通过计划追求目标时采取的决定性步骤。可以调用工具来触发行动。行动是在环境中进行的。
    
7.  环境——agent的动作和奖励源自的外部世界，例如自定义应用程序（如 Microsoft Word、编码环境）或游戏、模拟等。
    

我们正在与 Stochastic Parrots 合作吗？
-----------------------------

> 注意：尽管有很多理论研究围绕着 LLM 缺乏推理和规划能力展开，请参阅此文和此文，但很明显 LLM 可以熟练地模仿“解决方案方法”。这意味着，如果给出一个需要解决的问题，以及一些以前如何解决的示例，LLM 可以很好地复制逻辑思维过程，至于它是否具有普遍性，我们在这里不讨论，但正如 Yann Le Cunn 所说，自回归模型注定会失败！
> 
> 而在企业环境中，我们需要的只是可靠地重复任务并从以前的经验中学习，而不需要太有创造力。

这些鹦鹉究竟是如何计划的？
-------------

根据调查，大语言模型 (LLM) 似乎能够通过以下方式为自主agent提供支持：

1.  任务分解——现实生活中的任务通常很复杂且步骤很多，给规划带来很大困难。这种方法采用分而治之的思想，将复杂的任务分解为几个子任务，然后依次规划每个子任务，例如TDAG
    
2.  多计划选择——这种方法侧重于引导 LLM 更多地“思考”，为一项任务生成各种备选计划。然后使用与任务相关的搜索算法选择一个计划来执行。例如 ReWoo
    
3.  外部模块辅助规划——也计划检索。
    
4.  反思和改进——这种方法强调通过反思和改进来提高规划能力。它鼓励 LLM 反思失败，然后改进计划。例如自我批评和改进循环。
    
5.  记忆增强规划——这种方法通过额外的记忆模块来增强规划，其中存储了有价值的信息，例如常识性知识、过去的经验、特定领域的知识等。规划时会检索这些信息，作为辅助信号。
    

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfbialyCGpm8LtibXveOo6LxicbbzUoz2wibBDXvAJXLwJS8BibLZWAs4eluQ/640?wx_fmt=png&from=appmsg)

了解LLM agent的规划：一项调查

  

我们如何训练这些能力，特别是针对 RAG？请参阅《针对企业 RAG 微调 LLM — 设计视角》以深入了解。

有了这些模块抽象，让我们看看如何开发不同的设计模式来解决对话式 AI、RAG 和 CoPilot 系统中的复杂问题。

复合人工智能系统的设计模式
=============

一些明确的定义
-------

由于目前人工智能周围的“流行文化”环境，存在着误用和误解的术语，这迫使我在继续之前澄清一些事情：

1.  什么是“agent”模式？自主agent  
    的核心优势在于它可以自行决定采取哪些步骤。如果我们必须手动定义流程或决策，那么它就只是智能工作流程。但如果流程未定义，并且决策是通过使用上述功能以及工具和操作来实现的，那么它就是“agent”模式。例如，Agentic RAG 是一种模式，其中模块可以访问搜索工具，并且它会自动生成复杂的搜索流程，而无需任何预定义的步骤。
    
2.  什么是“工作流”？  
    简单来说，工作流是预先编码并手动声明的计划，以可预测和可重复的方式解决问题。
    
3.  什么是“多智能体”？  
    一个系统中，不同的模块承担不同的角色和职责，相互影响，根据彼此的输出进行工作，并协作解决问题。
    

构建agent时，需要优化的一些关键事项包括：

1.  agent分析——agent应如何行为，主要是提示驱动，并且高度依赖于“角色”分析。
    
2.  agent通信——这些模块之间的常见通信模式可以抽象如下图所示。
    
3.  agent环境接口——从执行环境收集反馈以学习、适应和巩固生成非常重要。
    
4.  agent学习和进化——agent系统从与环境（特别是对于编码助手）、其他agent、自我反思、人类反馈、工具反馈等的交互中学习。我们将探索每个架构在实时解决问题时使用的策略。
    

选择模式前的注意事项
----------

为了抽象并定义允许开发 RAG、会话式 AI、CoPilot 和复杂问题解决器的设计模式，我们需要提出以下问题：

1.  模块之间的流程是否定义明确或自主？_工程流程与agent系统。_
    
2.  流程是定向的还是“信息传递”启发的？是合作的还是竞争的？_agent模块__。_
    
3.  流程可以自我学习吗？自我反省和纠正重要吗？  
    \- 我们能有推理和行动循环吗？  
    \- 模块之间可以互相反馈吗？
    
4.  每个模块的输出是否可以在环境中测试？
    
5.  流程的执行是否有状态和/或随着用户输入而改变？
    

部署模式 1 — RAG / 对话式 RAG
======================

下图显示了 RAG/对话式 RAG 系统中模块的主要职责。传统上，这是一个 IR 领域，它首先通过神经搜索、知识图谱和使用 LLM 的基于生成循环的方法得到改进。当 IR 和对话系统合并时，对话式 IR是该系统的另一种视图，查询被视为在对话过程中转换的上下文对象。

对于 RAG 系统的成功，关键是要理解用户的查询并将其映射到底层知识（结构化或非结构化），并将其与适当的指令一起提供给生成器/对话管理器。所有这些都可以使用明确定义的工作流程或使用agent模块来执行，agent模块决定动态执行哪些步骤（将在下一节中详细说明）。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfjrgyzI0ibTR5M3xXibQAJmAcicdT0d13U1SQcW3u1H6mOiah1SqZcB4apg/640?wx_fmt=png&from=appmsg)

RAG 流程，移交给对话管理器——如果对话管理器是一个agent，那么 RAG 可以是一个工具

  

让我们看一些中间模块/工具，它们允许agent理导航这个复杂的 RAG 世界。查询理解和重构

查询扩展/多查询

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfZXLAVus46vnwR1N0ZzoPiaw7qHYj7MUV08ic5zYKxNwFQwFKBal9NWnA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfwOT3gMwNicQ8YicUuha2P7LXpibpLkc3FSeasgwDwNeLnNOylbyFZsleQ/640?wx_fmt=png&from=appmsg)

当使用稀疏和统计检索器时，使用 LLM扩展查询可以改善搜索结果。

  

查询重写/自我查询

_自查询检索器顾名思义，具有自我查询能力。具体来说，给定任何自然语言查询，检索器都会使用查询构造 LLM 链编写结构化查询，然后将该结构化查询应用于其底层 VectorStore。这使得检索器不仅可以使用用户输入的查询与存储文档的内容进行语义相似性比较，还可以从用户查询中提取存储文档元数据上的过滤器并执行这些过滤器。_

实体识别

查询丰富

知识或意图检索

多文档搜索

对话管理

响应生成

Agentic RAG
-----------

Agentic RAG 是一种设计模式，其中由 LLM 提供支持的模块会根据可用的工具集推理和规划如何回答问题。在高级场景中，我们还可以连接多个agent，以创造性的方式解决 RAG，其中agent不仅可以检索，还可以验证、总结等。有关更多信息，请参阅多agent部分。

需要完善的关键步骤和组件：

1.  根据推理、子任务制定和系统安排进行计划。
    
2.  基于自我一致性的自我修正，由于生成多条路径和推理，基于规划的 RAG 方法（ReWoo 和 Plan+）比仅基于推理的方法（ReAct）效果更好。
    
3.  能够根据执行情况进行调整，实现更多的多agent范式。
    

通常，这些是使用以下模式执行的：

基于推理的 RAG
---------

反应

  

ReAct：语言模型中的推理与行动协同
-------------------

### 虽然大型语言模型 (LLM) 在语言理解和……等任务中已经展现出令人印象深刻的能力。

arxiv.org

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfY0OYYmtdScdO942n9hEEDeQkPsSB10F49erzkibNwyHUYHQLn2gglKg/640?wx_fmt=png&from=appmsg)

使用搜索工具进行推理和行动

  

基于规划的 Agentic RAG
-----------------

https://blog.langchain.dev/planning-agents/

瑞沃

  

ReWOO：将推理与观察分离，实现高效的增强语言模型
--------------------------

### 增强语言模型 (ALM) 将大型语言模型 (LLM) 的推理能力与允许的工具相结合……

arxiv.org

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfO09ib8gMjNgQbyKXtZ4P9fMz5P4icwcYEWGezqpeKzTjZURoCjuNaw8w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfhiaoVjsicTqdxXibA41Q8f6ESRWjvaJFD2nSIhicLLnibHWDFuCpQI656Dg/640?wx_fmt=png&from=appmsg)

ReWoo——其代币生成量比 ReAct 低得多。

  

> 请参阅此处了解有关为什么 ReAct 比 ReWoo 差得多的更多详细信息。

计划RAG

它由两个部分组成：首先，制定计划，将整个任务划分为更小的子任务，然后根据计划执行子任务。

  

计划和解决提示：通过大型语言模型改进零样本思维链推理
--------------------------

### 最近，大型语言模型 (LLM) 在各种 NLP 任务中表现出色。为了解决…

arxiv.org

  

部署模式2——对话式人工智能
==============

传统上，对话流程是高度脚本化的交流，“机器人说”->“人说”->“机器人说”……表示不同的假设现实世界场景，对于 Rasa 开发人员来说，也称为“故事”。每个用户的意图都可以根据用户的状态和交互来表达为数百个“故事”，机器人会采取行动来执行定义的故事并用预设的响应进行回复。例如，如果用户想要订阅新闻通讯，则可能有两种路径：

1.  用户已经订阅。
    
2.  用户未订阅。
    

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfQtOsibZ1Gaa7Q1ORAwDF3ibZ7YsxkMgluwArr8VLTEThcOs6GfhEAhGA/640?wx_fmt=png&from=appmsg)

来源

  

如果用户通过说“我如何订阅新闻通讯”来触发意图，则机器人需要检查用户是否已订阅，然后采取适当的下一步。“下一步做什么”的决策是手动硬编码的路径。任何偏离路径的行为，机器人都应该说：“对不起，我还在学习，我可以帮你解决 xyz 问题……”。

构建和维护机器人的真正成本来自这些故事。之所以要采用上述这种繁琐的模式，是为了让机器人能够应对各种现实场景，并有组织地添加新路径。但是，路径编写者总是会考虑对话的一些“要检查的条件”、“要执行的操作”和“最终目标”，以构建一个有目的执行的脚本。

利用 LLM，我们尝试使用 LLM 的“推理”和“规划”功能（有关更多信息，请点击此处）以及强大的人机循环系统来自动化脚本编写或路径规划。

想象一下，你是一名客服人员，有一位用户向你提出了同样的请求，我如何订阅你的服务？你如何定义下一步该怎么做？这个问题可以完全开放吗？很可能不能，但为了管理成本，也不能像上面那样严格地编写脚本。如果我告诉你以下内容，你会怎么想：

> 条件 — 如果电子邮件存在，用户可以订阅
> 
> 工具——check\_subscription、add\_subscription

然后，作为一个有自尊心的人，你就能在脑海里构思出如下的故事：

1.  用户想要订阅，基于以下陈述——“我如何订阅？”
    
2.  _询问_用户电子邮件——“您的电子邮件是什么？”
    
3.  如果他提供了有效的电子邮件，_则触发_工具-check\_subscription
    
4.  如果用户尚未订阅，_则触发_add\_subscription
    
5.  _回应_成功或失败。
    

这正是我们希望 LLM 做的事情，即制定“计划”，它可以将其称为蓝图并在运行时采取行动。在此处查看有关规划和推理分解的更多信息。

> 回到模块模板，让我们看看规划器可能是什么样子的：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGffKLTcGY7Gtf3sCPicmP9wZqHSVTOG6tXvoMgYRCdZDxw07vDklyw1pg/640?wx_fmt=png&from=appmsg)

  

上面的规划器可以在设计或运行时使用工具和条件来构建计划或故事。让我们在研究中找到一个真实的例子：

  

KnowAgent：基于 LLM 的agent的知识增强规划
------------------------------

### 大型语言模型 (LLM) 在复杂的推理任务中表现出了巨大的潜力，但在以下情况下它们却存在不足……

arxiv.org

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfvbFoLGWY40Nicguh6VbclpozQ7JsFibBicWNaYUp4ugLdlMbUhzvxVMgg/640?wx_fmt=png&from=appmsg)

KnowAgent：基于 LLM 的agent的知识增强规划

  

有哪些工具可以帮助规划器在运行时通过可靠的推理来决定路径？

1.  先前的路径由类似的语句触发。
    
2.  企业行动图，以及行动之间的依赖关系。这将帮助规划者决定一个行动是否会导致正确的结果，然后可以导致下一个行动，依此类推，直到递归地解决问题。请参阅此内容，了解知识图谱和规划与 Neo4J 和 Langchain 的实际集成，不一定与规划路径相关。
    
3.  用户/对话的当前状态。
    

部署模式 3 — 多agent
---------------

在多agent设置中，目标是为 LLM 驱动的生成器定义角色和职责，这些生成器可以使用精确的工具协同工作以得出智能答案/解决方案。

由于角色和底层模型定义明确，每个agent可以将子目标或“计划”的一部分委托给“专家”，然后使用输出来决定下一步该做什么。有关更多详细信息，请参阅最后的 GPTPilot 示例。

  

探索基于大型语言模型的智能agent：定义、方法和前景
---------------------------

### 智能agent是实现通用人工智能 (AGI) 的潜在途径。因此，研究人员……

arxiv.org

  

此类模式使用以下通信模式来执行，这些模式控制定义执行链中后续步骤的权限。有关更多信息，请参阅协调agent系统。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfQiaFZxxXF1EWibvot0lUbBgLUHCoWwvibMcTXIVWHqGsicr3FFgMs1yxTw/640?wx_fmt=png&from=appmsg)

agent/模块如何通信以构建现实世界的 CoPilot — https://arxiv.org/pdf/2402.01680v1.pdf

  

多智能体设计的好处：

*   关注点分离：每个agent都可以拥有自己的指令和少量样本，由单独的微调语言模型提供支持，并由各种工具支持。在agent之间划分任务可获得更好的结果。每个agent都可以专注于特定任务，而不是从众多工具中进行选择。
    
*   模块化：多agent设计允许将复杂问题分解为可管理的工作单元，由专门的agent和语言模型来定位。多agent设计允许您独立评估和改进每个agent，而不会破坏整个应用程序。分组工具和职责可以带来更好的结果。专注于特定任务时，agent更有可能成功。
    
*   多样性：在agent团队中引入强大的多样性，以引入不同的观点并改进输出并避免幻觉和偏见。（就像一个典型的人类团队）。
    
*   可重用性：一旦构建了agent，就有机会将这些agent重用于不同的用例，并考虑一个agent生态系统，它们可以通过适当的编排/编排框架（如 AutoGen、Crew.ai 等）共同解决问题
    

部署模式 4— CoPilot
---------------

我认为 CoPilot 系统的唯一区别是它通过与用户交互和测试功能获得的学习。

接下来还有更多……

框架与实现
=====

_区分构建这些 CoPilot 的框架_和 CoPilot 的实际_实现_（如 GPT Pilot 和 aider）非常重要。在大多数情况下，没有一个开源 CoPilot 是基于框架开发的，而是所有实现都是从头开始开发的。

我们将回顾的热门实现：OpenDevin、GPT Pilot

我们将审查的热门研究论文：AutoDev、AgentCoder

流行的框架——Fabric 、 LangGraph 、 DSPy 、 Crew AI、AutoGen、Meta GPT、Super AGI 等。

我们将尽可能坚持以下基于 LLM 的多agent定义

深入探究 — 应用程序
===========

GPT 试点
------

GPT 试点项目是一个出色的示例，它通过创造性的提示工程和在“分层”流程中链接 LLM 响应来执行看似复杂的任务。

有几种配置文件以分层通信的方式工作，请参见下面的绿色框：

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfQjzZvCfxIpuvAoDDnCfl7O1THCTGXgxJg93xflvopzSJezS6I2omhA/640?wx_fmt=jpeg&from=appmsg)

https://www.reddit.com/r/MachineLearning/comments/165gqam/p\_i\_created\_gpt\_pilot\_a\_research\_project\_for\_a/

  

各个agent以分层的方式进行交互，其中agent从一个节点触发到下一个节点，而图中没有任何决策agent。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIia1BXMib2yGSpFiau7bB9NGfZmngTBSInx3aReRRYQFBHuxjVhiao61dzXQgTtQNfLxynR3ib8mcJbJA/640?wx_fmt=jpeg&from=appmsg)

  

该产品部署了一些出色的原则，使其运行良好：

1.  将任务分解为可实现的小模块，以便 LLM 生成代码。
    
2.  测试驱动开发，从人类那里收集好的用例，以便能够准确地验证和迭代。
    
3.  上下文回溯和代码总结。
    

尽管上述所有提示工程和流程设计都很复杂，但对每个agent进行微调的好处不容小觑，可以降低成本并提高准确性。