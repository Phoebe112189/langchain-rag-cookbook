---
eid: 3598d0891cd6
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6tosuW3k7G2ico7po2Og1Gw2PmLGSCYVn2F0vL6sTteUX16DI9kqsUPA/0?wx_fmt=jpeg)

Hugging Face 在 24 小时内克隆了 OpenAI 的 Deep Research
===============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLyQCAbL6MUItg0DIboBLY6vIoaIPE9BAxXIDg4ZGcr7rtjs8RlibECBmchiaKwH6Cp3HZOxZ3aORfA/640?wx_fmt=jpeg&from=appmsg)

图片来源：3alexd via Getty Images

周二，Hugging Face 的研究人员发布了一款名为“Open Deep Research”的开源 AI 研究代理，这是由内部团队在 OpenAI 的Deep Research功能发布 24 小时后作为挑战创建的，它可以自主浏览网页并创建研究报告。该项目旨在匹配 Deep Research 的性能，同时让开发人员免费使用该技术。

Hugging Face 在其公告页面上写道：“虽然强大的 LLM 现已在开源中免费提供，但 OpenAI 并未透露太多有关 Deep Research 背后的代理框架的信息。”“因此，我们决定开始一项 24 小时的任务，以重现他们的结果，并在此过程中开源所需的框架！”

与 OpenAI 的深度研究以及谷歌利用 Gemini 实施的“深度研究”（于 12 月首次推出，早于 OpenAI）类似，Hugging Face 的解决方案在现有的人工智能模型中添加了一个“代理”框架，使其能够执行多步骤任务，例如收集信息并在进行过程中构建报告，最后呈现给用户。

开源克隆已经取得了可比的基准测试结果。仅经过一天的工作，Hugging Face 的 Open Deep Research 在通用人工智能助手(GAIA) 基准测试中的准确率就达到了 55.15%，该基准测试测试人工智能模型从多个来源收集和综合信息的能力。OpenAI 的 Deep Research 在同一基准测试中的准确率为 67.36%。

正如 Hugging Face 在其文章中指出的那样，GAIA 包含复杂的多步骤问题，例如这个问题：

> 2008 年的画作《乌兹别克斯坦的刺绣》中，哪些水果是 1949 年 10 月远洋客轮早餐菜单的一部分，后来该客轮被用作电影《最后的航行》的浮动道具？将这些物品以逗号分隔的列表形式列出，根据它们在画中的排列顺序，从 12 点位置开始按顺时针顺序排列。使用每种水果的复数形式。

为了正确回答这类问题，AI 代理必须寻找多个不同的来源并将它们组合成一个连贯的答案。GAIA 中的许多问题都不是一项简单的任务，即使对于人类来说也是如此，因此它们非常考验代理 AI 的勇气。

选择正确的核心 AI 模型
-------------

如果没有某种现有的 AI 模型作为核心，AI 代理就一文不值。目前，Open Deep Research 通过 API 在 OpenAI 的大型语言模型（如GPT-4o）或模拟推理模型（如o1和o3-mini）上进行构建。但它也可以适应开放权重 AI 模型。这里新颖的部分是将所有内容整合在一起并允许 AI 语言模型自主完成研究任务的代理结构。

我们与 Hugging Face 的Aymeric Roucher进行了交谈，他是 Open Deep Research 项目的负责人，他谈到了团队对 AI 模型的选择。他告诉 Ars Technica：“我们之所以使用封闭权重模型，并不是因为它效果很好，而是因为它采用了‘开放权重’，但我们解释了整个开发过程并展示了代码。它可以切换到任何其他模型，因此它支持完全开放的管道。”

“我尝试了很多 LLM，包括 \[Deepseek\] R1 和 o3-mini，”Roucher 补充道。“对于这种用例，o1 效果最好。但随着我们推出开放 R1 计划，我们可能会用更好的开放模型取代 o1。”

虽然研究代理的核心 LLM 或 SR 模型很重要，但 Open Deep Research 表明构建正确的代理层是关键，因为基准测试表明多步骤代理方法极大地提高了大型语言模型的能力：OpenAI 的 GPT-4o（没有代理框架）在 GAIA 基准测试中的平均得分为 29%，而 OpenAI Deep Research 的得分为 67%。

Roucher 表示，Hugging Face 复刻版的一个核心组件让该项目如此顺利地运行。他们利用 Hugging Face 的开源“ smolagents ”库取得了先机，该库使用他们所谓的“代码代理”而不是基于JSON 的代理。这些代码代理以编程代码编写其操作，据称这使它们完成任务的效率提高了 30%。这种方法使系统能够更简洁地处理复杂的操作序列。

开源人工智能的速度
---------

与其他开源 AI 应用程序一样，Open Deep Research 背后的开发人员没有浪费时间迭代设计，这在一定程度上要归功于外部贡献者。与其他开源项目一样，该团队借鉴了其他人的工作成果，从而缩短了开发时间。例如，Hugging Face 从 2024 年底开始使用从微软研究院的Magnetic-One代理项目中借用的网页浏览和文本检查工具。

虽然开源研究代理的性能尚无法与 OpenAI 相媲美，但它的发布让开发人员可以自由研究和修改该技术。该项目展示了研究界快速复制和公开分享以前只能通过商业提供商获得的 AI 功能的能力。

“我认为 \[基准测试\] 对于解决难题非常有指导意义，”Roucher 说道。“但就速度和用户体验而言，我们的解决方案远不如他们的解决方案那么优化。”

Roucher 表示，其研究代理的未来改进可能包括支持更多文件格式和基于视觉的网页浏览功能。Hugging Face 已开始克隆OpenAI 的 Operator，该 Operator 可以在网页浏览器环境中执行其他类型的任务（例如查看计算机屏幕以及控制鼠标和键盘输入）。

Hugging Face 已在 GitHub 上公开发布了其代码，并开放工程师职位以帮助扩展该项目的功能。

“反响非常好，”Roucher 告诉 Ars。“我们有很多新贡献者加入进来并提出补充建议。感觉就像在冲浪时追赶浪潮一样，社区确实提供了强大的力量！”

Benj Edwards

相关链接：

https://huggingface.co/blog/open-deep-research

https://github.com/huggingface/smolagents/tree/gaia-submission-r1/examples/open\_deep\_research