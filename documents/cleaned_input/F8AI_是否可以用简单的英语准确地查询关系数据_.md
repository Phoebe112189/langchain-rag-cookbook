---
eid: 88bfb05c1f55
is_stale: false
matched_chains:
- optical:TFC
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLKia7qicldXHW4FkicebaePgRgJYPTUmzVwqKux10YFQvBHUD2j0OqjEk5FRW5tfcNjkcCQK1RIpmwA/0?wx_fmt=jpeg)

是否可以用简单的英语准确地查询关系数据？
====================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRbxmic8icgpTo5zONgySL1k956VtBujaI2wBjTNIwHEZUscmcfPHRshTA/640?wx_fmt=png&from=appmsg)

为什么人工智能在指标框中表现更好

在之前的一篇文章中，我谈到了文本转 SQL，ChatGPT 的推出引发了人们的兴奋，随后用户、创始人和投资者也感到失望。假设人们真的想用自然语言与软件互动（我认为这是不言而喻的），那么接下来的问题是，这些界面是否有可能用今天的技术来构建。但首先：一个好的自然语言数据界面是什么样的？

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRgdDbygefIibplMGtrgv3wGN1XYfiaIia0wG4e1uU4eBUA1EB0Jpelvkzg/640?wx_fmt=png&from=appmsg)

谁能设计一个好的自然语言界面？

  

在谈论某项_技术_的技术可行性之前，我们应该先看看开发人员试图用它构建的_产品_。当前使用的主要自然语言界面是人工智能助手（即可以采取行动的聊天机器人）。构建人工智能助手的一个首要挑战是，与具有面包屑和可视队列来排队可能的交互的 GUI 不同，用户通常不知道他们可以提示助手做什么。因此，设计良好的人工智能助手必须能够识别其领域中无法回答的案例，并引导用户处理它经过训练可以处理的项目。此外，它通常需要根据问题将问题路由到它所连接的不同数据源。

让我们以某个通用人力资源软件的 AI 助手为例。AI 助手需要针对以下每种类型的问题对来自不同数据源的数据进行分类和检索：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRk7ciaMichB7lKetkibZPDN8syCJI0frq5DC33IPico7iaps1wDX0RKBovZg/640?wx_fmt=png&from=appmsg)

  

检测“无法回答”的问题的能力对于建立用户和人工智能助手之间的信任非常重要。如果助手对无法从数据源获得答案的问题产生幻觉，用户将停止使用它。在现实世界中，公司往往会随着时间的推移为他们的人工智能助手推出新的数据连接，通常首先从非结构化来源开始（类似于上述示例中的 #2）。在这种情况下，如果助手收到任何其他问题，它应该避免回答并建议它目前可以涵盖的主题。随着我们深入研究将关系数据源连接到聊天机器人，可回答性问题将再次出现。

连接关系数据
======

回到这篇文章的主题：假设我们的 AI 助手涵盖了回答能力和路由方面的基础知识，是否可以为其构建一个工具来可靠地处理来自关系数据的问题？我们在本博客系列的第 1 部分中看到，允许 LLM 代理编写原始 SQL 是行不通的，因为自然语言含糊不清，可能的 SQL 语句的解决方案空间太大了。

最近，一种广受关注的方法是使用语义层（或指标层）。这种方法引入了一个中间步骤，将自然语言用户输入与一组预定义的指标进行匹配，然后将该指标编译成 SQL。数据堆栈中的指标层的想法并不新鲜。在 2021 年的一篇关于自助分析的热门博客文章中，Benn Stancil（Mode 前首席技术官）通过以下观点推广了指标层的概念：

> 自助服务 \[分析\] 是一个被误解（或至少被曲解）的问题。因为人们最常见的问题是“这种事情发生的频率是多少？”，有效的自助服务与复杂的分析无关，而与指标提取有关。人们“希望从一组可理解的 KPI 列表中进行选择，将其应用于一组经过筛选的记录，然后按特定维度进行聚合。这是分析 Mad Libs — 显示按月使用礼品卡的订单的平均订单大小。”

上述观察与 SQL 数据的自然语言接口无关。然而，在产品层面，任何与 AI 助手交互以检索数据的人都在进行自助分析。我们通过分析Dataherald的文本到 SQL 引擎的实际使用情况来验证这一假设，事实证明这一假设是正确的。

在一个案例中，一家 B 轮会计软件供应商向其内部会计支持团队推出了一款 AI 助手，该助手可根据数据回答客户问题。他们的关联数据集包含 71 个表格，共 574 列。在 674 个用户提示中，有 650 个（约 96.5%）可回答，14 个（约 2%）由于过于规范而无法回答，还有 10 个（约 1.5%）与数据无关。

然后，我们使用 LLM 基于 DDL 和 92 个示例自然语言提示生成一个指标层。建议的指标层总共有 5 个指标，但仅引用了底层数据中 574 个列中的 28 个（不到 5%）。运行 674 个提示的测试集时，使用建议的指标层准确回答了 75% 的问题。通过手动添加两个未捕获的指标，这个数字增加到了 95%，因此几乎所有可回答的问题都用 7 个指标捕获，其中引用了 574 个总列中的 35 个列。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRljlH2ohzOLbUWyHhhotibv8uGDyrpND9doCogE3Tic7weib0KeYWFnXyQ/640?wx_fmt=png&from=appmsg)

  

重新表述问题
======

因此，为了构建准确的自然语言界面，我们需要一个能够：

1.  从底层数据源设置初始指标层和一些示例问题
    
2.  将问题与指标层进行匹配，以确定可回答、不可回答和不相关的问题
    
3.  向开发人员建议可部署的新指标
    

我们将上述学习（加上构建 Dataherald 时的数据隐私）运用到 Relta 上。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLKia7qicldXHW4FkicebaePgRfH7aia5DX3uvJndgec3APwdS5oVppnTibb29vMcBlzkHS8swhrFQKmTQ/640?wx_fmt=png&from=appmsg)