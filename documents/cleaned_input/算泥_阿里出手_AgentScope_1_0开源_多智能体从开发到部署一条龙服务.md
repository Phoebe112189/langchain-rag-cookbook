---
eid: 6c848fa98b53
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:48:06'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozCIWFnoo2K48s7nGsLm9Qy0L4H7dA1cQM5iaKvPNYOialAy648SJ19KBdfWkjJhYticd2XBGIDRkf2w/0?wx_fmt=jpeg)

阿里出手！AgentScope 1.0开源，多智能体从开发到部署一条龙服务
=====================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

大语言模型（LLM）越来越强，越来越多样而且专业化。对于一线的开发者和工程师来说，想把这些聪明的“大脑”组织起来，干点正经事，那叫一个头大。

架构复杂、工具调用低效、状态管理混乱、安全风险高……这些行业共性难题，就像一座座大山，挡在了多智能体系统从“实验室玩具”走向“生产力工具”的路上。

阿里通义实验室出手了，他们正式开源了AgentScope 1.0，一套专为多智能体开发打造的框架。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozCIWFnoo2K48s7nGsLm9QynGpiclGL87mdiaibzLN1ZfgflqaE2PxWH8BNxRFM02Cl7shLibHj3C3mHA/640?wx_fmt=png&from=appmsg)

> AgentScope 1.0是一款以开发者为核心，专注于多智能开发的开源框架。它的核心目标是解决智能体在构建、运行和管理中的难题，提供一套覆盖"开发、部署、监控"全生命周期的生产级解决方案。——阿里通义实验室官方介绍

它到底有什么不一样？

### **一个真正把开发者当“自己人”的框架**

市面上很多框架，为了让你快速上手，恨不得把所有东西都打包成一个黑盒子，你按个按钮，神奇的事情就发生了。这在做简单演示的时候很酷，可一旦进入需要深度定制的企业级场景，就抓瞎了。你想改点东西，却发现根本看不懂里面的“魔法”是怎么回事，调试起来更是想死的心都有了。

AgentScope 1.0（咱们后面就叫它AS 1.0）上来就表明了态度：咱们要做一个“开发者透明”的框架。它拒绝深度封装，拒绝搞那些让人云里雾里的“黑盒魔法”。从提示词工程、API (应用程序编程接口) 调用，到智能体的构建和工作流的编排，所有的一切都对开发者敞开，看得见、摸得着、改得了。这种设计哲学，对于那些不想被框架“绑架”，希望对自己的代码有绝对掌控权的开发者来说，简直是福音。

AS 1.0最亮眼的设计，就是它业界首创的三层解耦架构。你可以把它想象成一个可以自由组合的套餐，每一层都是一个独立的开源项目，既能单兵作战，也能合体出击，灵活得不行。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozCIWFnoo2K48s7nGsLm9Qy3bzETFjnYYaTfqXU4uYibOyR6rYAI2750bYdnW3ezRbO5vqlXTxeibLQ/640?wx_fmt=png&from=appmsg)

这么说可能有点抽象，我们打个比方：

*   核心框架，就是智能体的“大脑和灵魂”。你可以在这里设计智能体的性格、技能和思考方式，并安排它们如何协作。
    
*   AgentScope Runtime，就是智能体的“安全屋和动力引擎”。它提供了一个与世隔绝的沙箱环境，让智能体在里面安全地执行代码、操作文件，不用担心搞出什么乱子。同时，它还支持K8s (Kubernetes) 部署，想搞多大规模就搞多大规模。
    
*   AgentScope Studio，就是智能体的“指挥中心大屏”。你能实时看到每个智能体在干嘛、想什么、花了多少资源，还能回放它们的每一次互动，简直是调试和优化的神器。
    

最秀的是什么？AgentScope Runtime和AgentScope Studio这两层，并不“排外”。就算你现有的项目是用LangChain或者AutoGen写的，没关系，直接拿过来用AS 1.0的“安全屋”和“大屏”，无缝衔接，帮你省下了一大笔迁移成本。这种开放心态，格局一下就打开了。

### **像搭乐高一样，轻松构建你的智能体战队**

聊完架构，我们深入“灵魂”层，看看核心框架是怎么让智能体开发变得有趣的。AS 1.0把所有东西都做成了模块化、可插拔的组件，比如模型（model）、工具（tool）、智能体（agent）、记忆（memory）等等。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozCIWFnoo2K48s7nGsLm9QyGgPMOM066YsE4KsKa4yCQ4ic7w5vSZeYHIRdKZuAFaEcbCibM6Pl3Tlg/640?wx_fmt=png&from=appmsg)

这就像一个巨大的乐高零件库，你可以按需取用，自由组合，拼出你想要的任何智能体。官方说，这个核心框架就像一种面向智能体开发的“编程语言”，致力于高效构建应用，我觉得这个比喻相当到位。

为了让智能体之间的协作不再像一盘散沙，AS 1.0内置了ReAct（Reason+Act，思考+行动）范式，并从系统层面就采用了异步设计。这意味着什么？想象一下，在一个团队里，大家不再需要等一个人完全做完一件事后下一个人才能开始，而是可以同时思考和行动，效率瞬间拉满。

通过它的Pipeline (流水线) 和MsgHub (消息中心) 机制，管理一个智能体团队就像管理一个聊天群一样直观：

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozCIWFnoo2K48s7nGsLm9QybwWLulxFibOJ7meDGe11R2WxAgQ1icJtibZfqjmLnJibz5KDZHuumZp0oA/640?wx_fmt=png&from=appmsg)

你看，随时拉人进群、踢人出群，动态调整工作流，应对复杂任务时就显得游刃有余。

此外，它还解决了两个老大难问题：工具管理和记忆。AS 1.0支持智能体通过一个叫Meta Tool的东西自主管理工具，而不是傻乎乎地等着你喂给它。记忆方面，它通过短期记忆压缩和跨会话的长期记忆协同，让智能体告别“金鱼记忆”，终于能记住上次跟你聊了啥。

### **是时候给你的智能体穿上“安全防护服”了**

当智能体需要执行代码、操作文件时，安全问题就成了悬在头顶的达摩克利斯之剑。AgentScope Runtime就是来解决这个问题的。它基于容器技术，给每个高风险操作都套上了一个“安全沙箱”，确保万无一失。这就像给智能体穿上了一套顶级的安全防护服，让它在执行任务的同时，不会对外部系统造成任何威胁。

而AgentScope Studio则更像是为开发者配了一副“透视眼镜”。它提供了一个本地的可视化工具集，让你能清清楚楚地看到智能体执行的每一步、每一次工具调用、每一个Token的消耗。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozCIWFnoo2K48s7nGsLm9QygicicP7QV2BM831ia8KNcMjic41ZqMH9RUOOUhrEVyOSbeOB8anqprWMRQ/640?wx_fmt=png&from=appmsg)

有了它，调试多智能体系统不再是“玄学”，你可以随时回溯会话历史，打断点，效率大大提升。它内置的评测系统还能帮你快速验证整个系统的性能，简直是为生产级应用量身定做的“性能检测仪表盘”。

那么，说了这么多，AS 1.0和市面上已经很火的LangChain、AutoGen比起来，到底强在哪？我们不吹不黑，直接拉个表来看看：

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozCIWFnoo2K48s7nGsLm9QypVEKHEoibvZfrxjkZznuvT5kt2Aj047h5WyuDyNEDvmsPtv6Kpt8yDA/640?wx_fmt=png&from=appmsg)

从表格里不难看出，AS 1.0在实时介入、安全沙箱、可视化监控这些企业非常看重的“工程化”特性上，优势相当明显。这让它不仅仅是一个有趣的实验工具，更是一个能扛得住生产环境考验的重型武器。

AS 1.0的GitHub仓库目前星标8.2k，仓库里已经开源了文献研究助手、网页操作专家等好几个开箱即用的例子，让开发者能快速上手。它采用的Apache 2.0许可证，也摆明了广交朋友、共建生态的态度。

### 参考资料：

https://github.com/agentscope-ai/agentscope

https://github.com/agentscope-ai/agentscope-studio

https://arxiv.org/abs/2508.16279

https://startup.aliyun.com/live/video/253884

  

END

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)