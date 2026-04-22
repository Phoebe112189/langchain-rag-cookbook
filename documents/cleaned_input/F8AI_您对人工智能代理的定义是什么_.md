---
eid: ba437075a42b
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHq8Agjp9SPCjuDwmvenDPeLJY78icubnHcyLkPCGVzex3JWU5wIzy6ITCcNU4KwNQyRh0ojyT3uQ/0?wx_fmt=jpeg)

您对人工智能代理的定义是什么？
===============

Cobus Greyling Cobus Greyling [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

大约 18 个月前，我写了第一篇关于 AI 代理的文章。它基于 LangChain 创建的 AI 代理框架。快进到最近几周，AI 代理就像几个月前的 RAG 一样成为新闻热点。
----------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhJHq8Agjp9SPCjuDwmvenDPfVCZJXjqF2BrXLOa4GUrklTxqhB4tczk2LZKVNCA268briceTeHYfMg/640?wx_fmt=gif&from=appmsg)

这就引发了我的一个疑问：什么是人工智能代理？为企业提供代理实现需要什么？

AI 代理 101
=========

基础知识
----

考虑上面的图表，AI 代理可以定义为一个软件，以一个或多个语言模型作为其骨干。

为了使模型具有视觉功能，需要具有视觉功能的语言模型/基础模型。

任务分解
----

此阶段的代理主要采用对话输入方式，因此使用非结构化数据进行用户输入。

而且人工智能代理的响应通常也采用自然语言，利用语言模型的自然语言生成 (NLG)功能。

我经常使用这个例子，你应该能够向 AI Agent 提出以下问题：

`What is the square root of the year of birth of the man commonly regarded as the father of the iPhone.`

_对于任何传统的对话式用户界面_来说，这都是一个很难回答的问题，但对于人工智能代理来说，这很容易。

工作方式
----

AI 代理首先将这个复杂且略显模糊的问题分解为子步骤，然后针对每个子集或步骤制定解决方案。

每个步骤都可以被看作或被认为是一个动作。

代理利用 LLM 来决定下一步采取什么行动。

当一个动作完成后，代理进入观察步骤。

从观察步骤开始，AI 代理分享一个想法；如果没有得出最终答案，AI 代理将循环回到另一个动作，以便更接近最终答案。

自治程度
====

AI 代理的自主性水平取决于 AI 代理可以进行的迭代次数。从成本、开销和延迟的角度来看，这一点很重要。

其次，如果 AI 代理无法得出结论或解决任务，AI 代理可以使用的工具之一（我们稍后会介绍这些工具）就是可以向其寻求指导的人类。

人工智能代理可使用的工具数量是决定人工智能代理自主性的另一个因素。

工具
==

工具可以被视为外部系统或 API 的集成点或接触点。AI 代理可使用的工具的数量和性质真正决定了 AI 代理的功能。

工具以自然语言描述，可以是网络搜索 API、OS GUI 导航、数学库、天气 API、CRM 集成等等。

当 AI 代理将问题分解为子步骤或操作时，解决每个操作或步骤很可能需要使用工具。

可观察性
====

考虑下图，可以明显看出 AI 代理内部工作所能达到的可观察性水平。注意 AI 代理如何逐步完成思考、行动、观察等。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHq8Agjp9SPCjuDwmvenDPAFuxkMXKOGo7ZcVhrUVWa8ov09xUxD8t88gDq8eZPY7CVWwobeJ7Xg/640?wx_fmt=png&from=appmsg)

  

符号推理
====

一个很容易被忽视的元素是_符号推理_……

符号推理在语言模型中至关重要，特别是对于具有视觉能力的人工智能代理，因为它使这些系统能够理解和操纵抽象概念以及视觉输入。

通过整合符号推理，人工智能代理可以解释和链接符号、规则和逻辑关系，帮助它们执行需要更多简单模式识别的复杂任务。

例如，在视觉环境中，符号推理允许人工智能代理推断空间关系，理解对象属性，并根据图像和推断知识做出明智的决策。

这对于场景理解或解决问题等任务至关重要，在这些任务中，代理必须推理对象及其潜在的交互，而不仅仅是识别它们。

最终，符号推理增强了模型提供可靠、可解释结果的能力，使人工智能代理在动态的现实世界环境中更加灵活和有效。

生态系统
====

考虑下面的图片，人工智能代理需要一个生态系统，一个居住的地方。

理想情况下，这个地方是一个 AI 生产力套件，其中语言模型可以部署到私有实例中。

断言和护栏等元素可以托管在这个套件/生态系统中，模型微调也可以在这里进行。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHq8Agjp9SPCjuDwmvenDPgO4pGaKI3005iahEVKSKOJD73IjPC4I45Csc78hxyAnmzkcOziavVbxA/640?wx_fmt=png&from=appmsg)

  

编排
==

需要一定程度的编排，可以管理任务、模型、其他技术（如传统对话流和自动化数据）。

Agentic X
=========

尽管 AI 代理通常被视为独立实体，但Agentic X代表一种“AI Inside”方法，其中 AI 功能无缝嵌入到更广泛的系统中。

Agentic X 并非独立运行，而是为现有环境、设备或平台赋予智能功能，让人工智能在后台运行，同时增强用户交互。

这种方法将重点从直接与 AI 代理交互转移到自然地与 AI 增强环境交互。

Agentic X 通过在熟悉的界面中嵌入智能，为用户提供直观的增强体验，弥合传统工具与先进 AI 功能之间的差距。

下图展示了ACI（AI 代理作为计算机接口）的出现。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHq8Agjp9SPCjuDwmvenDPgEiamvPxcZLtJoAK1dPrjicwoNtpUjCrNOAibvTVoKIgichuTSfgEUXbzQ/640?wx_fmt=jpeg&from=appmsg)

  

最后
==

一个关键组件是 AI 代理构建器 UI，它目前支持以专业代码格式创建代理。

然而，要真正扩大人工智能代理的开发和管理，灵活、直观的无代码到低代码解决方案将具有变革性。