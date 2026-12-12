---
eid: c7979a85e760
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsdheCgWysRTOCpibbibMiaWHJ1ic7V7sdqr8pDCJVgMhfZEmSdZVibOGZBxQ/0?wx_fmt=jpeg)

用于编程的人工智能仍然在下围棋，而不是玩星际争霸
========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Piotr Migdał

人工智能在编程方面越来越智能。Claude Code 擅长从零开始创建项目，OpenAI 在 2025 年国际信息学奥林匹克竞赛中取得了金牌级别的成绩。但即使是大型代码库中的普通项目，人工智能仍然难以胜任——更不用说在真实基础设施上运行的分布式系统了。

让我们探究其原因，从人工智能在游戏领域的两个成功案例——AlphaGo 和 AlphaStar——中汲取经验教训，并定义创建能够处理真实、复杂软件系统的人工智能的下一步。

软件工程的日常工作与《星际争霸2》这类复杂快节奏的策略游戏更为相似，而非与国际象棋或围棋这类简洁明了的游戏相似。尤其是在生产环境中出现多个故障，需要实时解决的时候。

那么，玩星际争霸2和软件工程有什么关系呢？

![虫族和神族军队在星际争霸 2 地图上展开激战，地图拥有色彩鲜艳的地形和用户界面叠加层。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsBjlmDOsjTAmhUDBtD4EZibA0ic6JcibN0fODhaNcIgl1OXEnoicBIHibyww/640?wx_fmt=other&from=appmsg)

由LowkoTV解说的芬兰虫族选手Serral与韩国神族选手Classic之间的顶级星际争霸2比赛。

  

两个方面的难度
-------

难度可以从两个方面来衡量，可以概括为聪明与博学，或者理论与实践。

对计算机科学专业的学生来说，编程关乎算法、数据结构、复杂度分类和范式——本质上是数学的一个分支。问题或许很巧妙，但用笔和纸就能解决。

对软件工程师来说，工作就是应对各种烂摊子：代码缺陷、库版本不匹配、文档过时、合并冲突，以及系统无故崩溃，所有这些都可能发生在关键云服务宕机的情况下。解决这些问题需要丰富的经验、知识、直觉，而且通常还需要与他人协作。

现实世界编程的大部分难点都在于这复杂而繁琐的部分。即使是最先进的系统也同样如此。当人工智能本身出现故障时，并非由于缺乏智能，而是由于其底层基础设施出现问题。

![API、ChatGPT 和 Sora 的系统状态图表显示正常运行时间百分比接近 99%。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsk8n868gDicxvMVI1jPHToM9nhhdtwGiaJELRF6T9fsAIhgDV6sI7wc0w/640?wx_fmt=other&from=appmsg)

最近，我们创建了 CompileBench，这是一个用于编译真实开源项目的基准测试——可以一窥构建系统的复杂性（它在一些地方获得了认可）。

本文将进一步探讨如何对分布式系统中的人工智能进行基准测试。我们将对比人工智能在软件开发和策略游戏中的应用现状，以了解未来发展的方向。

围棋和星际争霸2，哪个更难？
--------------

游戏对于训练人工智能模型至关重要。据报道，OpenAI 近期出价 5 亿美元收购游戏视频。但游戏的历史更加令人瞩目，强化学习已经取得了许多以前被认为不可能的成就。

《星际争霸2》是一款以太空为背景的即时战略游戏。它需要玩家同时处理多项任务：采集矿物、建造基地、生产单位、侦察、进攻、防御和升级。虽然这款游戏雄心勃勃，但传统上人们并不认为它像围棋（指游戏，而非编程语言）那样具有深度。然而，尽管AlphaGo在2016年击败了李世石，但直到2019年，AlphaStar才在《星际争霸2》中达到大师级水平，击败了波兰神族选手MaNa。

![折线图显示 AlphaGo Zero 的 Elo 等级在 21 天内迅速上升到 AlphaGo 大师级别。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsd8SxVdwFIuUegyAyIxicx4krpXoqXaCMIoAWANwb3zHIR05rp1ajrjA/640?wx_fmt=other&from=appmsg)

![图表显示了AlphaStar的技能增长情况](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsaZ64M4bmgr7h0L541FdwUQZOkHic14g9qiaJelROXGBMBT46UfL1s7Iw/640?wx_fmt=other&from=appmsg)

为什么一款热门多人电子游戏对人工智能来说反而更难玩？这又与软件工程有什么关系？

围棋的棋盘是一个 19x19 的方格，每个格子要么是空的，要么放着一枚黑棋或白棋。规则很简单——你可以用你喜欢的编程语言编写出来。星际争霸 2 的配置空间要大得多——数百个单位可以在连续的地图空间中移动。规则复杂而微妙——要运行它，你需要暴雪的引擎。

此外，围棋是完全信息游戏——你可以看到棋盘上的所有情况。《星际争霸2》则是不完全信息游戏。“战争迷雾”会隐藏侦察兵视野范围之外的地图区域。这款游戏很大程度上依赖于博弈论，需要预测对手的行动，并利用“石头剪刀布”式的单位克制关系。因此，人工智能并非针对单一的已知场景进行优化，而是必须不断权衡所有可能的情况，为它们分配概率，并执行平均而言最佳的策略。

星际争霸2并不比围棋更聪明——它只是复杂得多。

> 需要处理的事情太多了，同时进行的战斗也太多了，你必须`[...]`根据收集到的信息不断做出许多细小的决定——LowkoTV ，一位《星际争霸2》的解说员，在比赛截图中说道

  

---

软件工程中的人工智能
----------

![三个蓝色方框，分别标记为小、大、大，其中包含沿复杂程度轴的部分信息。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsdysC6NUvPhBuo1b2zGoI1kHbEmLhjVniatlbKJjr6Q3BITCVjbOQv0A/640?wx_fmt=other&from=appmsg)

在软件工程领域，我们正逐步接近AlphaGo的水平——参见前文提到的在2025年国际信息学奥林匹克竞赛中取得金牌级成绩的报道。人工智能现在能够以人类最聪明的水平解决小型、独立且定义明确的编程问题。

与此同时，我们的编码水平距离 AlphaStar 还相差甚远。即使在确定性场景下，人工智能工具在大型代码库中的作用也十分有限。普遍认为，它们更适用于规模较小、较新的项目。一项名为《衡量 2025 年初人工智能对经验丰富的开源开发者生产力的影响》的最新研究，在一项随机对照试验中发现，尽管开发者在使用人工智能后_感觉_效率更高，但实际上他们完成任务所需的时间却_更长。_

![条形图比较了人工智能带来的预期开发者速度提升与实际观察到的速度下降。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsuE0Dtn0QBnBANzv2NkonoZtWSpA6Qh1PQ2kOiboupKl8iaic0hYQhb5zQ/640?wx_fmt=other&from=appmsg)

这并不意味着人工智能对大型代码库毫无用处——在某些情况下，它可能非常有用。但它尚未成为人们所期望的那种通用工具。它就像早期用于自动纠错的语言模型，只有在你已经知道如何编写代码以及应该接受哪些建议的情况下才能提供帮助。

这还没考虑到“战争迷雾”的影响。现实世界的系统更加复杂。当你遇到一连串 API 宕机的错误时，可能是服务器过载、云服务提供商出现故障，或者其他上千种原因造成的。许多 bug 难以查找或重现，因为它们依赖于外部状态——其他库、API 调用或服务器状态。在软件领域，这被称为可观测性——日志、指标和追踪数据，通常使用OpenTelemetry收集，并在Grafana中可视化为仪表盘。我们需要从这些副产品中推断内部状态。今天发布的《实用工程师》调查报告指出，Datadog 和 Sentry 也被广泛使用。

![Grafana 标志 vs Zerg 标志 - 两个螺旋](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFps0R76r2fx7eBiciawtPLRsoVtBNK3J551hPA2LXEwSXOgXtSWEQrpwsgg/640?wx_fmt=other&from=appmsg)

Grafana 标志的有机螺旋和异形 Zerg 标志看似巧合，但可能源于在有机混乱中寻找控制的相同冲动——参见r/grafana 上的讨论。

  

呼吁建立沙箱、评估和基准测试
--------------

如果我们想要创建能够处理复杂、分布式、非确定性系统的AI，我们需要一个合适的学习和评估环境。

![图表显示，从 GPT-2 到 GPT-5，LLM 能力不断提升，能够随着时间的推移解决更长的编程任务。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLhrcvnGT6A0icpLWGA5nFpsicDibZOiaJGCr1Atch3I3IiaY9Kl3vBWnqz6Cm3TLtnBIRsVhUtoJ4QCEw/640?wx_fmt=other&from=appmsg)

测试**小型编程问题**很简单：编写程序，运行它，检查编译错误，然后查看结果是否符合预期。由于低级逻辑模型既可以用于解决问题，也可以用于创建问题，因此我们形成了一个良性循环。

测试**大型项目**更加复杂。我们通常无法仅使用纯粹的LLM（逻辑层模型），因为整个项目无法完全显示在上下文窗口中。这就需要具备工具调用能力的智能体AI，这也是它成为热门话题的原因。

测试**大型分布式系统**面临更多挑战，因为我们无法直接测量所有数据；我们需要从可观测性工具（日志、指标和追踪信息）中推断。通常情况下，不仅代码量过大无法直接导入我们的生命周期管理工具（LLM），甚至连日志本身也需要谨慎查询。一个最小的系统应该包含几个相互通信的服务、一个数据库以及实际的工作负载。所有这些都需要在生产环境中进行调查和解决。

如果没人接受这个挑战，我们就来。

驾驭这类系统远不止编程本身那么简单。现实世界中大多数复杂的挑战——从管理到医疗保健再到生物学——与简短的数学证明关系不大，而与复杂性、分布式系统和不完全信息息息相关。

> 你的人生就像俄罗斯方块，别把它当成国际象棋来玩。——托尔·贝尔

编程就像玩星际争霸2，别把它当围棋来玩。