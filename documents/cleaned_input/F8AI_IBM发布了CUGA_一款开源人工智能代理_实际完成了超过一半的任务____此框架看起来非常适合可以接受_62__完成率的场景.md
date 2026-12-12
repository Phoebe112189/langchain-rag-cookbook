---
eid: 630018b8c0c0
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJT95t6wNsjhfD6IFKia1hLXoVZEWliciaeLuyD5LA0tvp6N8MWdHWcy1nverBuwyOgPtZC98FSztk0Q/0?wx_fmt=jpeg)

IBM发布了CUGA，一款开源人工智能代理，实际完成了超过一半的任务 —— 此框架看起来非常适合可以接受 62% 完成率的场景
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJT95t6wNsjhfD6IFKia1hLXYRxbFAbqQyAeIZCBhCfwiafGqUGibgf5RloqRvQYIhDMvOIvSsKIib9xQ/640?wx_fmt=jpeg&from=appmsg)

IBM 研究人员发布了一款名为 CUGA 的开源 AI 代理，旨在自动化复杂的企业工作流程，并且根据任务的不同，大约有一半的时间能够成功完成任务。

CUGA代表可配置通用代理（Configurable Generalist Agent， https://github.com/cuga-project/cuga-agent）。根据其在人工智能平台 HuggingFace 上的介绍，该软件提供“通过多代理编排、API 集成和企业演示应用程序的代码生成来实现智能任务自动化”。

IBM 的作者 Sami Marreed、Alon Oved、Avi Yaeli、Segev Shlomov、Ido Levy、Offer Akrabi、Aviad Sela、Asaf Adi 和 Nir Mashkif 在 7 月份发布的一篇论文\[https://arxiv.org/pdf/2503.01861\] 中写道：“我们对 IBM CUGA 的愿景是开发一个通用代理，知识工作者可以对其进行调整和配置，以安全可靠的方式执行其工作的常规或复杂方面。”

并非所有人都相信智能代理是安全可靠的。IT咨询公司Gartner最近建议屏蔽所有智能代理浏览器，此前该公司几个月前曾警告称，到2027年，约40%的智能代理企业项目将因缺乏商业价值而被取消。

然而，自动化的诱惑依然强大，IBM 也热衷于助其实现。IBM 的研究人员引用了 CUGA 在WebArena和AppWorld基准测试中的表现——完成 Web 任务的成功率为 61.7%，评估 API 任务的场景完成率为 48.2%——并指出，该智能体的得分虽然低到足以让人工员工被解雇，但目前却代表了智能体中的顶尖水平。

令人费解的是，IBM 似乎并没有使用其自主研发的企业级基准测试工具WebAgentBench来评估 CUGA。该公司研究人员撰写的一篇关于该自研测试套件的论文，描述了对三个代理——AgentWorkflowMemory ( AWM )、WorkArena-Legacy（https://arxiv.org/abs/2403.07718）和WebVoyager（https://arxiv.org/abs/2401.13919）——完成提示任务表现的评估。

这些代理的平均原始完成率为 24.4%，而符合政策的完成率仅为 15%。当实施五项或更多政策时，符合政策的平均完成率仅为 7.1%。而企业通常会有超过五项政策适用于业务流程。

“企业工作流程通常会叠加数十个并发策略，这表明现实世界的不足之处会更加明显，因此，策略稳健的优化（而不仅仅是原始完成）必须成为重点目标，”基准论文\[https://arxiv.org/pdf/2410.06703\] 指出。

在 WebArena 基准测试中，CUGA 的成功率为 61.7%，而 AWM 的成功率仅为 35.5%。

IBM 科学家今年早些时候指出了各种 AI 基准测试的不足之处，但至少 CUGA 的得分表明智能体正在进步。

CUGA 采用 Apache 2.0 许可证，其核心是一个聊天层，旨在从提示信息中识别用户的意图。例如，“获取数字销售收入最高的客户，然后将其添加到当前页面”，或者 HuggingFace 演示中包含的其他示例提示。HuggingFace 演示模拟了一个小型 CRM 系统，其中包含 20 个预配置工具，用于执行与销售相关的查询和 API 调用。

作者解释说，任务规划和控制组件会分析输入到 CUGA 中的提示，并将目标分解成一系列结构化的子任务，这些子任务会在任务账簿中进行跟踪。该账簿是动态的，可以在第一次执行不顺利时重新规划。

研究人员在一篇博客文章（https://huggingface.co/blog/ibm-research/cuga-on-hugging-face）中解释说：“子任务被委派给专门的代理，例如 API 代理，它使用内部推理循环在安全沙箱中调用代码之前生成伪代码指令。该系统利用超越 MCP 协议的工具注册表来解析和理解工具功能，从而实现精确的编排。”

最后，系统会向用户返回一个符合策略的响应。

IBM 的开发人员将 CUGA 设计为与低代码 AI 代理设计平台Langflow配合使用，并支持各种开源模型，例如 gpt-oss-120b 和 Llama-4-Maverick-17B-128E-Instruct-fp8。巧合的是，据报道，Llama 的开发商 Meta 正在开发一款名为 Avocado 的后续模型，该模型可能不会开源。

CUGA 似乎仍然存在一些问题。例如，最近报告的一个错误表明，该代理有时可能无法退出其运行循环。但是，如果您正在部署 AI 代理软件，并期望它能够无缝地自动化多步骤业务任务，那么您可能需要降低一些预期。

theregister.com

修改于