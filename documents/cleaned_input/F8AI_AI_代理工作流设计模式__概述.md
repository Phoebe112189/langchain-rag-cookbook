---
eid: 86c2157d290a
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9yuJVe9friclS5UMKVib19hNA3YVKnIxxE65JuS9nYz8wkCYKG2Kj1w6g/0?wx_fmt=jpeg)

AI 代理工作流设计模式——概述
================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9BX9rKwibrr81aSBCxlE3ozwykQsOohY3rCsHhG5icAHrBDk46j6wwia1Q/640?wx_fmt=png&from=appmsg)

在深入探讨之前，让我们重新回顾一下基于 LLM 的 AI 代理的概念。正如nvidia 博客所述，基于 LLM 的代理是利用大型语言模型 (LLM) 推理问题、制定可行计划并使用一组工具执行这些计划的系统。简而言之，这些代理结合了高级推理能力、内存和任务执行。

基于 LLM 的 AI 代理工作流设计模式的演变始于 2022 年末，并不断发展和创新。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9t7mY9ibofx6qFdouxnpQKW0c5IE8FuNIhQk5bVLicNZuEEYibJVaXJERQ/640?wx_fmt=png&from=appmsg)

本文介绍了2022年10月发布的ReAct模式。该模式通过整合工具的使用来增强Agent的实力。

这是最早关于 LLM Agents 的论文之一。虽然以今天的标准来看，这可能看起来很基础，但当时 ChatGPT 尚未发布，而教授 LLM 使用工具的想法是开创性的。

在下一节中，我们总结了我们所学到的并相信将适用于现实世界的业务需求的模式。

介绍
==

目前，工作流设计有很多种。为了根据它们的侧重点进行总结，我们将迄今为止学习到的工作流设计模式分为两类：**以反射为重点**和**以规划为重点**。

**注重反思**
--------

**反思**使代理能够从经验中学习，提高适应性和弹性。这些代理强调自省和从过去的经验中学习。他们分析以前的行动和结果以改进未来的行为。通过评估他们的表现，他们可以发现错误和成功，从而实现持续改进。这种反思过程使代理能够随着时间的推移调整其策略，从而更有效地解决问题。\[ LangChain 博客\]

*   **基本反思**：反思并学习各个步骤。
*   **反思**：通过强化学习来增强代理的下一步行动。
*   **树搜索**：TOT+基于强化学习的反射。
*   **自我发现**：在任务中进行推理。

**以规划为重点**
----------

**规划**使代理能够有条不紊地处理任务，从而提高效率和效力。这些代理在采取行动之前会优先制定结构化计划。它们将复杂的任务分解为可管理的子任务，并按逻辑顺序排列以实现特定目标。通过制定详细的计划，这些代理可以预测潜在的挑战并有效分配资源，从而产生更有组织、更有目标的行为。\[ https://arxiv.org/pdf/2402.02716 \]

*   **计划与解决**：计划 → 任务列表 → 重新计划。
*   **LLM编译器**：计划→并行动作→联合执行。
*   **REWOO**：计划（包括依赖项）→行动（取决于上一步）。
*   **风暴**：搜索提纲→搜索提纲中的每个主题→总结为长文。

在回顾这些设计模式时，我们将工作流视为一个协调器。每个节点可以代表一个 LLM 任务、一个函数调用和其他任务，例如检索增强生成 (RAG) 任务，我们通常将其视为另一种类型的函数调用。这个概念是我们开发自己的代理的主要驱动力之一。我们将工作流设计为一个灵活的任务协调器，允许开发人员创建各种工作流来解决不同的问题。

在本文中，我们将探讨两种特定的工作流设计模式：_ReAct 模式_和_Plan-Solve 模式_。对于其余模式，我们将提供简短的摘要来解释它们的动机和用例。

反应模式
====

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9t7mY9ibofx6qFdouxnpQKW0c5IE8FuNIhQk5bVLicNZuEEYibJVaXJERQ/640?wx_fmt=png&from=appmsg)

ReAct 原则很简单，反映了人类智能的一个核心方面：“以言语推理为指导的行动”。每次行动之后，都会有一个内部“观察”或自我反思：“我刚才做了什么？我实现了我的目标吗？”这使代理能够保留短期记忆。在 ReAct 之前，推理和行动被视为独立的过程。

例如，想象一下你让某人在你的桌子上找一支笔，并且你给出逐步的说明（类似于思路链提示策略）：

1.  首先，检查笔筒。
2.  然后，看看抽屉。
3.  最后，检查一下电脑显示器后面。

如果没有 ReAct，无论笔在哪里，人们都会遵循所有步骤，检查每个位置（动作）。

使用 ReAct，该流程将如下所示：

1.  动作1：首先，检查笔筒；
2.  观察1：笔不在笔筒里，因此进入下一步；
3.  动作2：然后，检查抽屉；
4.  观察2：笔在抽屉里；
5.  动作3：从抽屉里拿出笔。

ReAct 实施
--------

回顾了几个开源代码之后，我们重点分析一下最简单的一个。随着对它的探索，你会发现，从本质上讲，所有的 Agent 设计模式都是_围绕着将人的思维和管理策略转化为结构化的提示而_展开的。这些提示引导着大型模型进行规划、调用工具执行，并通过迭代不断完善其方法。

代码逻辑概述如下图所示（仔细观察）：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu96LN5SgJ30PWO4onhyGvE9ejMnQO0JWhqCBsB9cB7g5TDC0Ciamp5icbg/640?wx_fmt=jpeg&from=appmsg)

*   **生成提示**：首先，将预定义的 ReAct 提示模板（格式为问题 -> 思考 -> 行动 -> 观察）与用户的问题合并。生成的提示如下所示。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9gibJKMcCsQ5sRs5QWoIBOyp4BS4ibAwxkK30jCokIAv3u4DSmKly42FQ/640?wx_fmt=jpeg&from=appmsg)

*   **调用大型模型来生成“思考 + 行动”**：接下来，将少样本提示发送给大型模型。如果按原样发送，模型将生成“思考”、“行动”和“观察”响应。但是，由于“行动”尚未完全定义，我们使用 Stop.Observation 阻止模型生成“观察”，确保它在“思考”和“行动”之后停止。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9zicq5YHL2NHOvibP2mCsPDMkCjdISsvG5Bllu2gDvbsJ4IVCicHYLib9mg/640?wx_fmt=jpeg&from=appmsg)

*   **调用外部工具**：获取 Action 后，模型可以调用外部工具。首先，检查 Action 是否为“Finish”。如果不是，模型将使用其函数调用功能将 Action 转换为与 API 兼容的格式。这会微调模型以进行语言到 API 的转换，但并非所有大型模型都支持函数调用。
*   **生成 Observation**：API 接口返回结果后，转换成自然语言输出，生成 Observation。然后将 Observation 连同之前生成的 Thought 和 Action 一起输入回模型，重复第 2 步和第 3 步，直到 Action 为“Finish”。
*   **最终输出**：最终的观察结果被转换成自然语言并输出给用户。

由此我们可以看出，实现特定场景的Agent需要定制两个关键组件：

1.  提示模板中的少样本示例
2.  函数调用外部工具的定义

少量样本本质上反映了结构化的人类思维模式。查看不同设计模式的提示模板是理解 Agent 设计的好方法。一旦掌握了这种方法，就可以将其类似地应用于其他设计模式。

规划和解决模式
=======

顾名思义，这种设计模式涉及先规划，然后执行。如果 ReAct 更适合“从桌子上拿笔”这样的任务，那么 Plan & Solve 更适合“泡一杯白咖啡”这样的任务。你需要规划，并且计划可能会在此过程中发生变化（例如，如果你打开冰箱发现没有牛奶，你会在计划中添加“买牛奶”作为新步骤）。

关于提示模板，论文标题就说得很清楚了：_Plan-and-Solve Prompting: Improving Zero-Shot Chain-of-Thought Reasoning by Large Language Models_。简单来说就是提升零样本推理能力。下图是作者代码中提供的一些 PS-Plan 和 Solve 提示。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9sKmQQQwG0GC0k4wzMSUUs5BXIWyib4SV51dxMrHoMY4oo2fSVEib1xEQ/640?wx_fmt=png&from=appmsg)

关联

其架构组成如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu92vcYZ7Mlms4nRy9icSiczGK0tlAdXCvjcI6rZeqcn5f9FyWpvBy5GNtA/640?wx_fmt=png&from=appmsg)

*   Planner：负责使 LLM 生成多步骤计划来完成大型任务。代码中既有 Planner，也有 Replanner。Planner 负责初始生成计划；而 Replanner 则在每个单独的任务完成后开始发挥作用，根据当前进度调整计划。因此，Replanner 的提示不仅包括零次输入，还包括目标、原始计划和已完成步骤的状态。
*   执行器：接收用户的查询和计划中的步骤，然后调用一个或多个工具来完成任务。

其他工作流设计模式
=========

这里我们对上面列出的其他设计模式进行简单的介绍。

无需观察的推理（REWOO）
--------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9xb5bcCGauq5ibHO379g01uPPEgVvnktrLrFox1r6UAUMYYySzFko1UA/640?wx_fmt=png&from=appmsg)

REWOO（无需观察的推理）是 ReAct 中观察过程的一种变体。ReAct 遵循以下结构：思考 → 行动 → 观察，而 REWOO 通过删除显式观察步骤简化了这一结构。相反，它将观察隐式嵌入到下一个执行单元中。实际上，下一个执行者会自动观察上一步的结果，从而简化流程。

LLM编译器
------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9tygo0TUFosfbuOoza7LkCJKGm8nSmaG10pnOOoVUTQPuvWXylRjbIA/640?wx_fmt=png&from=appmsg)

在计算机科学中，编译器是指为优化计算效率而对任务进行编排。正如原始论文中概述的那样，《用于并行函数调用的 LLM 编译器》背后的概念简单而有效：它旨在通过启用并行函数调用来提高效率。例如，如果用户问“AWS Glue 和 MWAA 有什么区别？”，编译器会同时搜索 AWS 服务定义并合并结果，而不是按顺序处理每个查询。

基本反射
----

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9FkGBQbUmv0E9LQvKLksiaGYUOvDIbZDv35jfvShvAsDiawwonKzhI9Bw/640?wx_fmt=png&from=appmsg)

基本反思可以比作学生（生成器）和老师（反射器）之间的反馈循环。学生完成作业，老师提供反馈，学生根据反馈修改作业，重复该循环，直到任务圆满完成。

反射
--

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9PT6HUzicwYoApaSTQbHIReib6dacylOu5Hq3UGibqbG4Z5U1RFicIFY53g/640?wx_fmt=png&from=appmsg)

Reflexion 以 Basic Reflection 为基础，融合了强化学习的原理。论文《Reflexion：具有言语强化学习的语言代理》中描述了这种方法，它超越了简单的反馈。它使用外部数据评估响应，并迫使模型解决任何冗余或遗漏，从而使反射过程更加稳健，输出更加精致。

语言代理树搜索 (LATS)
--------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9ibez9zZjmtq5iaPdswUv3Dy5xRjem0icNqqLvaUBJ4icWbJNS9dV6AzeCQ/640?wx_fmt=png&from=appmsg)

LATS 在论文_《语言代理树搜索统一语言模型中的推理、动作和规划》中进行了详细介绍。_它结合了多种技术，包括树搜索、ReAct 和 Plan & Solve。LATS 使用树搜索来评估结果（借鉴强化学习），同时还整合了反思以实现最佳结果。本质上，LATS 可以用以下公式表示：

_LATS = 树搜索 + ReAct + 计划和解决 + 反思 + 强化学习。_

在提示设计方面，LATS 与 Reflection、Plan & Solve 和 ReAct 等早期方法之间的差异很小。关键的新增功能是树搜索评估步骤以及在任务上下文中返回这些评估结果。从架构上讲，LATS 涉及多轮基本反射，其中多个生成器和反射器协同工作。

自我发现
----

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9EicJ9ekIic9Y2nOXibozn9xtJYp7wXm9fB4jBY8rN9QGs1nBoic6q80pibQ/640?wx_fmt=png&from=appmsg)

自我发现的核心是让大型模型在更细微的层面上进行反思。虽然计划和解决侧重于任务是否需要额外的步骤或调整，但自我发现更进一步，鼓励反思任务本身。这涉及评估任务的每个组成部分以及这些组成部分的执行情况。

风暴
--

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9yPbKJibMN0eMeopxp2ILibWnnYLliaLIOdEQ8Ydpat3iasbB3Sj74kOicibg/640?wx_fmt=png&from=appmsg)

Storm 在论文《_使用大型语言模型协助从头编写类似维基百科的文章》_中进行了概述，它引入了一种从头生成综合文章的工作流程，类似于维基百科条目。代理首先使用外部工具搜索信息并生成大纲。然后，它根据大纲为每个部分生成内容，从而使流程结构化且高效。

结论
==

在这篇文章中，我们探讨了各种 AI 代理工作流设计模式，我们将这些模式分为以反射为中心和以规划为中心，展示了 ReAct 和 Plan-Solve 模式等示例。出于开发目的，这些工作流模式强调工作流充当代理内任务的协调器。工作流中的每个节点都代表诸如 LLM 任务、函数调用或检索增强生成 (RAG) 之类的操作。这种结构使代理能够规划、执行任务和迭代，模拟人类推理。

  

Craig Li, Ph.D