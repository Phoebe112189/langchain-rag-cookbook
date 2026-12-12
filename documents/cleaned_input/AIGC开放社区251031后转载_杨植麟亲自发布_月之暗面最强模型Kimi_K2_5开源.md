---
eid: 9f951cfccd5d
is_stale: false
matched_chains:
- core:DGX
priority: 4
research_type: T2
source_account: AIGC开放社区251031后转载
strategic_alert: false
triage_date: '2026-02-01 19:48:31'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDFHRYaPwzWhcCvNzxaOZLm4s3CpGrqt9jFe2c9w4zbSALticklK87XOg/0?wx_fmt=jpeg)

杨植麟亲自发布，月之暗面最强模型Kimi K2.5开源
===========================

suani suani [AIGC开放社区](javascript:void\(0\);)

在小说阅读器中沉浸阅读

_专注AIGC领域的专业社区，关注微软&OpenAI、百度文心一言、讯飞星火等大语言模型（LLM）的发展和_应用_落地，聚焦LLM的市场研究和AIGC开发者生态，欢迎关注！_

杨植麟亲自出镜，发布月之暗面迄今为止最强模型Kimi K2.5。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDgxuvclMKxurHDMRVD2JmdxTL1QicrG28LCE4xDpX74WJ6HldMQnTOtg/640?wx_fmt=png&from=appmsg)

Kimi K2.5 在 Kimi K2 的基础上，经过了约15万亿视觉与文本混合数据的持续预训练，原生的多模态模型，带来了顶尖的编程与视觉能力，以及一种能够自我指导的智能体蜂群（agent swarm）范式。

对于复杂的任务，Kimi K2.5 可以自我指导一个由多达100个子智能体组成的蜂群，以并行工作流的方式，执行跨越多达1500个工具调用的并行工作流。

这种模式由 Kimi K2.5 自动创建和协调，无需任何预定义的子智能体或工作流程。

在三个智能体基准测试上，包括 HLE（Humanity's Last Exam，人类最终考试）、BrowseComp（浏览器综合能力测试）和 SWE-Verified（软件工程验证测试），Kimi K2.5 以远低于竞争对手的成本实现了强劲的性能表现。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDIbiaB4LEl74xU3RpvA9BFjmfpDQbIfWqJgib9Xqiacprw1shY80gicvkjQ/640?wx_fmt=png&from=appmsg)

与 GPT-5.2（xhigh）相比，Kimi K2.5 在 SWE-Verified 上节省了5.1倍的成本，在 BrowseComp 上节省了21.1倍，在 HLE 上节省了10.1倍。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmD6REvIrW7rI3dUS2APrG0najiaZUPLJS7ryWNkxhjUUnib3PlmQSJh9iag/640?wx_fmt=png&from=appmsg)

用户可以用更少的开销获得相近甚至更优的结果。

### 代码获得了视觉

Kimi K2.5 是目前开源模型中编程能力最强的之一，尤其擅长前端开发。

它可以将简单的对话转化为完整的前端界面，实现交互式布局和丰富的动画效果，例如滚动触发的特效。

除了文本提示，Kimi K2.5 更擅长利用视觉进行编程。

通过对图像和视频的推理，它提升了从图像或视频生成代码以及进行视觉调试的能力，降低了用户通过视觉来表达意图的门槛。

例如，Kimi K2.5 可以通过观看一段视频来重建一个网站。

这种能力源于大规模的视觉与文本联合预训练。当训练规模足够大时，视觉和文本能力之间的权衡便不复存在，它们会协同提升。

一个有趣的例子是 Kimi K2.5 对一个迷宫谜题的解答。

找到从左上角到右下角的最短路径，其中黑色代表道路，看起来太恐怖了！！！

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDDDRbtvIzS2XdTTkMHNrqV68ty20SenSCiccEiapte57t1JABkyic2frUA/640?wx_fmt=png&from=appmsg)

模型首先分析图像，确认这是一个在网格上寻找路径的问题。

它将每个黑色像素视为一个节点，相邻的黑色像素之间有边相连。

解决这类问题的标准算法是 A\*（A-star）或戴克斯特拉（Dijkstra）算法，但考虑到这是一个所有边权重相等的网格，广度优先搜索（BFS, Breadth-First Search）同样有效且能保证找到最短路径。

模型制定了解决步骤：加载图像，将其转换为二进制迷宫以识别通路，找到起点和终点，然后实施广度优先搜索算法寻找最短路径，最后将路径可视化地呈现在图像上。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDLicRpPakAaYibliau7JdZqRlbPwtm15qowrdhas46LicwxMIbUTO6XOEicw/640?wx_fmt=png&from=appmsg)

这个过程完整地展示了 Kimi K2.5 的视觉推理和代码执行能力。

它不仅理解了任务的视觉内容，还能自主规划并执行一系列复杂的代码操作来解决问题，最终给出了一个经过验证的、可视化的完美答案。

在真实的软件工程任务中，Kimi K2.5 同样表现出色。

Kimi Code Bench 内部编程基准测试，涵盖了从构建、调试、重构到测试和编写脚本等多种端到端任务，并支持多种编程语言。

在这个基准测试上，Kimi K2.5 在所有任务类型上都显示出比前代模型 K2 更为一致和显著的进步。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDLpibiaF5GWkiaAyvbwXgpev06SMdiasyAwOzIdOYHX3vjACrYXtMIDsPvw/640?wx_fmt=png&from=appmsg)

K2.5 的得分为57.4（±1.9），而 K2 Thinking 为43.7（±3.6），K2 0905 为38.6（±3.1）。从 K2 0905 到 K2.5，性能提升了约49%。

为了方便用户体验 Kimi K2.5 的智能体编程能力，官方提供了一个名为 K2.5 Agent 的模式，其中预设了一系列工具。

而对于更专业的软件工程应用场景，官方推荐将 Kimi K2.5 与其新的编程产品 Kimi Code 结合使用。

Kimi Code 可以在用户的终端环境中运行，并能与多种集成开发环境（IDE）如 VSCode、Cursor、Zed 等集成。

它是一个开源工具，支持图像和视频作为输入，并且能够自动发现和迁移用户已有的技能和模型上下文协议（MCP）到其工作环境中。

一个展示 Kimi Code 能力的例子是，它接受了将艺术家 Matisse 的名画《舞蹈》的美学风格转化为 Kimi 应用程序界面的任务。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDyNdU0k5aNicIlpNia9PibPmJPFicCjdnVQwNYwyGMK86Y6QiaIOFWn1Wgpg/640?wx_fmt=png&from=appmsg)

利用视觉输入和查阅文档，K2.5 能够以视觉方式检查自己的输出，并自主进行迭代，最终端到端地创建了一个充满艺术感的网页。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDiczQicia1MYhK70nzaaeRmw7DptqzG45AgcHgpfiaVLbJsPloJV07HmmQA/640?wx_fmt=png&from=appmsg)

这种能力被称为自主视觉调试（autonomous visual debugging），它让模型能够像一个有经验的前端开发者一样，反复查看自己的作品，发现问题，然后修正，直到满意为止。

### 智能体实现了蜂群协作

Kimi K2.5 Agent Swarm（智能体蜂群），则展示了从单个智能体向上扩展（Scaling Up）到自我指导、协调一致的蜂群式执行（Scaling Out）的转变。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDDJ4oar38F1oZbTXeNjyowwAqRC7Aiat0eE56DYfwKCW0E6a1zicHlxkg/640?wx_fmt=png&from=appmsg)

通过并行智能体强化学习（PARL, Parallel-Agent Reinforcement Learning）的技术进行训练，Kimi K2.5 学会了如何自我指导一个由多达100个子智能体组成的蜂群，执行跨越多达1500个协调步骤的并行工作流，而这一切都无需预设角色或手动编排工作流程。

并行智能体强化学习使用一个可训练的编排器智能体（orchestrator agent）来将复杂任务分解为可并行的子任务。

每个子任务都由动态实例化且参数固定的子智能体（frozen subagents）来执行。

通过并行运行这些子任务，相比于按顺序执行的单个智能体，端到端的延迟时间得到了显著降低。

训练一个可靠的并行编排器充满挑战，因为它从独立运行的子智能体那里收到的反馈是延迟的、稀疏的且不稳定的。

一个常见的失败模式是串行坍塌（serial collapse），即编排器虽然拥有并行的能力，却退化为单智能体执行模式。

为了解决这个问题，并行智能体强化学习采用了一种分阶段奖励塑造（staged reward shaping）的策略。

在训练初期，该策略通过奖励来鼓励并行行为，随着训练的深入，逐渐将重点转移到任务的最终成功率上。

奖励函数的设计是这样的：总奖励等于一个辅助奖励（鼓励并行实例化）和一个任务级结果奖励的加权和。

辅助奖励的权重从训练开始时的0.1逐渐退火到0.0。

在训练早期，辅助奖励激励子智能体的实例化和并发执行，促进对并行调度空间的探索。

随着训练的进行，优化目标转向端到端的任务质量，防止出现那种名义上并行但实际上无效的退化解决方案。

为了进一步促使并行策略的出现，研究人员引入了一个计算瓶颈，使得串行执行变得不切实际。

他们不再计算总步数，而是使用一个名为关键步骤（Critical Steps）的指标来评估性能，这个指标的灵感来源于并行计算中的关键路径概念。

关键步骤的计算方式是：对于每个时间步，将主智能体的步数与所有子智能体中最慢那个的步数相加，然后对所有时间步求和。

主智能体的步数捕捉了编排的开销，而最慢子智能体的步数则反映了每个阶段的瓶颈。

在这个度量标准下，衍生出更多的子任务只有在能够缩短关键路径时才是有益的。

在并行智能体强化学习环境中，训练过程呈现出两个有趣的趋势。

随着训练的进行，奖励值平滑地增加，从约35%提升到约65%。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDvQtZH5XVnf2y8PTMmtH60kIqia1QSiahzbSdBYEjKFawibpNmH3E9P8tQ/640?wx_fmt=png&from=appmsg)

与此同时，训练期间的平均并行度也逐渐增加，从约8提升到约14。这说明模型在学习过程中，逐渐掌握了如何更有效地利用并行能力来完成任务。

一个智能体蜂群的工作方式是这样的：编排器智能体动态地创建专业化的子智能体，例如人工智能研究员、物理学研究员、生命科学研究员、人类学研究员、事实核查员、网页开发者等。

编排器将复杂任务分解为可并行的子任务，分配给这些子智能体执行。

每个子智能体独立工作，完成后将结果返回给编排器。

编排器收集所有结果，进行整合，最终输出最终结果。

这个过程中，编排器拥有一系列工具，包括创建子智能体、分配任务、搜索、浏览器等。

在一个具体的例子中，任务是找出100个不同细分领域中排名前三的油管（YouTube）创作者。

Kimi K2.5 智能体蜂群首先研究并定义了每个领域，然后自主创建了100个子智能体来进行并行搜索。

每个子智能体在其被分配的领域内识别出领先的创作者，最终，300个创作者的资料被汇总到一个结构化的电子表格中。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDkeRwEB8EA4SXlEAOfEoj1u9dvdewwJj8NpgvrPAXTDJCmT2qib7HxSw/640?wx_fmt=png&from=appmsg)

这个电子表格详细记录了每个领域的信息，包括领域名称、创作者姓名、频道名称、订阅者数量、国家、语言等。

智能体蜂群通过并行化和专业化的执行方式，提升了在复杂任务上的表现。

在内部评估中，它使得端到端的运行时间减少了80%，同时能够处理更复杂、更长周期的工作负载。

与单智能体执行相比，智能体蜂群在广泛搜索场景中，将达到目标性能所需的最小关键步骤减少了3到4.5倍，并且这种节省会随着目标数量的增加而扩大，最终通过并行化转化为高达4.5倍的实际时间缩短。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDGcOIoHcfGibXxf6OuiaDDqFQ1Z7KgUJicChGoHhChuPkhNffKiaA7xn2JA/640?wx_fmt=png&from=appmsg)

### 办公生产力提升

Kimi K2.5 将智能体带入了真实的知识工作领域。

K2.5 Agent 能够端到端地处理高密度、大规模的办公任务。

它能够对海量、高密度的输入信息进行推理，协调多步骤的工具使用，并直接通过对话交付专家级别的输出，包括文档、电子表格、PDF 文件和幻灯片。

为了衡量其在真实世界专业任务中的表现，官方设计了两个内部的专家生产力基准测试。

其中，人工智能办公室基准测试（AI Office Benchmark）评估端到端的办公软件输出质量，而通用智能体基准测试（General Agent Benchmark）则将多步骤、生产级别的工作流程与人类专家的表现进行比较。

在这两个基准测试中，Kimi K2.5 相较于其前代 K2 Thinking 模型，分别取得了59.3%和24.3%的性能提升，这反映了其在真实世界任务中更强的端到端执行能力。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDCm9l88ZnQGURibYwePLgXU2NpW8Xe6UyRNZpKZP32XR111bwSCUibO1w/640?wx_fmt=png&from=appmsg)

在 AI Office Bench 的详细数据中，Kimi K2.5 表现更优的情况占71.2%，两者表现相当的情况占16.9%，K2 Thinking 表现更优的情况仅占11.9%。

在 General-Agent Bench 中，Kimi K2.5 表现更优的情况占39.0%，两者表现相当的情况占46.3%，K2 Thinking 表现更优的情况占14.7%。

这些数据清晰地展示了 Kimi K2.5 在办公生产力方面的显著进步。

K2.5 Agent 支持多种高级任务，例如在 Word 文档中添加注释，使用数据透视表（Pivot Tables）构建财务模型，以及在 PDF 文件中编写 LaTeX 数学公式。

同时，它还能扩展到长篇内容的输出，比如撰写长达一万字的论文或生成一百页的文档。

过去需要数小时甚至数天才能完成的任务，现在可以在几分钟内完成。

一个具体的例子是，Kimi K2.5 能够在一个电子表格中，根据简单的指令创建包含100个镜头的带有图像的故事板。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDibiahldssfMqgaLWQObLgNGTXWxgpIDAKufctAt2jAGdc57m0ryx8Y4A/640?wx_fmt=png&from=appmsg)

除了电子表格，K2.5 Agent 还能处理文档、PDF 和幻灯片等多种办公格式。

在文档处理方面，它可以生成结构完整、格式规范的长篇报告，包含标题、段落、列表、表格等元素。

在 PDF 处理方面，它可以生成包含复杂数学公式的学术文档，这些公式使用 LaTeX 语法编写，渲染后清晰美观。

在幻灯片处理方面，它可以生成专业的演示文稿，包含文字、图表、图像等多种元素，适合商务汇报或学术演讲。

### 基准测试数据

官方在多个维度上进行了广泛的基准测试，涵盖了推理与知识、图像与视频、编程、长上下文处理和智能体搜索等领域。

以下表格汇总了 Kimi K2.5 与其他业界领先模型的性能对比数据。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDYb8lCtxJkfDTXGsLWOg9aRY8IibKj0aicX10C2HG1dwzcgaZ5GnzhQlA/640?wx_fmt=png&from=appmsg)

在推理与知识领域，Kimi K2.5 展现了强劲的竞争力。

在 HLE-Full 配合工具使用的测试中，Kimi K2.5 以50.2分领先于所有竞争对手，包括 GPT-5.2 的45.5分、Claude 4.5 Opus 的43.2分和 Gemini 3 Pro 的45.8分。

在数学竞赛类测试中，如 AIME 2025 和 HMMT 2025，Kimi K2.5 的表现也十分出色，分别达到96.1分和95.4分，仅略低于 GPT-5.2。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDvEMfWEnSHKeO6AVAql1PqDHqiaDe4hbyOujqCl92vxR2brHUYa6HLzg/640?wx_fmt=png&from=appmsg)

在图像与视频领域，Kimi K2.5 的表现尤为突出。

MathVision 测试中，Kimi K2.5 以84.2分超越了 GPT-5.2 的83.0分。

OmniDocBench 1.5 文档理解测试中，Kimi K2.5 以88.8分位居前列。

OCRBench 光学字符识别测试中，Kimi K2.5 以92.3分大幅领先于 GPT-5.2 的80.7分。

InfoVQA 信息视觉问答测试中，Kimi K2.5 以92.6分同样遥遥领先。

SimpleVQA 测试中，Kimi K2.5 以71.2分超越了所有竞争对手。

VideoMMMU 测试中得分86.6，在 LongVideoBench 长视频理解测试中得分79.8，均处于领先水平。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDl3MNYfickoz8pwiae9jSmPXG1Crudibk4YDQy1ruYZpX31rzjXBJibKicFg/640?wx_fmt=png&from=appmsg)

在编程领域，Kimi K2.5 展现了作为开源模型的强大竞争力。

SWE-Bench Multilingual 多语言软件工程测试中，Kimi K2.5 以73.0分超越了 GPT-5.2 的72.0分和 Gemini 3 Pro 的65.0分。

LiveCodeBench 实时编程测试中，Kimi K2.5 以85.0分超越了 Claude 4.5 Opus 的82.2分和 DeepSeek V3.2 的83.3分。

在长上下文处理方面，Kimi K2.5 同样表现出色。

AA-LCR 测试中，Kimi K2.5 以70.0分超越了 Gemini 3 Pro 的65.3分和 DeepSeek V3.2 的64.3分。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxlW1csXibrRwcuXLJkRzMmDJXbyCVXoCibCvlpicQzLy8DQNUICYYlibd2roLwicttnak1Y1FE03IBT9g/640?wx_fmt=png&from=appmsg)

在智能体搜索领域，Kimi K2.5 的优势最为明显。

BrowseComp 浏览器综合能力测试中，Kimi K2.5 以60.6分大幅领先于 Claude 4.5 Opus 的37.0分和 Gemini 3 Pro 的37.8分。

在配合上下文管理的 BrowseComp 测试中，Kimi K2.5 以74.9分领先于 GPT-5.2 的65.8分。

而在智能体蜂群模式下，Kimi K2.5 更是达到了78.4分的最高水平。

DeepSearchQA 深度搜索问答测试中，Kimi K2.5 以77.1分领先于所有竞争对手。

Seal-0 测试中，Kimi K2.5 以57.4分同样位居榜首。

WideSearch 广泛搜索测试中，智能体蜂群模式将 Kimi K2.5 的得分从72.7分提升到了79.0分，提升了8.7%。

Kimi K2.5 在编码、智能体蜂群和办公生产力方面的进步，为开源社区迈向通用人工智能提供了强大的地基。

参考资料：

https://www.kimi.com/blog/kimi-k2-5.html

https://huggingface.co/moonshotai/Kimi-K2.5

END

点击图片立即报名👇️

  

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=11)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=12)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=13)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=14)