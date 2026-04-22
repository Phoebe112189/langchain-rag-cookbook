---
eid: d29f67014287
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJcWOhkbicQtJGbW9FcufPPiamaPzDUz1Qb03SmTweFemEmBXl480RQDHffQfnAylicLc0eEeMiaia35KA/0?wx_fmt=jpeg)

Claude 的记忆：一种不同的哲学 —— Claude 记忆如何运作，它与 ChatGPT 有何不同，以及这些方法揭示了什么。
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

本周早些时候，我剖析了ChatGPT 的记忆系统。从那时起，我也对 Claude 做了同样的研究，并意识到一些非凡的事情：这两个领先的 AI 助手构建了完全相反的记忆系统。

在这篇文章中，我将首先详细剖析 Claude 的记忆是如何运作的——它存储什么以及如何检索信息。然后，我们将探讨一些有趣的内容。为什么这些架构会有如此巨大的差异，这又能揭示哪些人在使用每个助手，以及驱动每个产品开发的理念，以及 AI 记忆设计空间究竟有多广阔。

工作原理
----

  

---

Claude 的记忆系统有两个基本特点。首先，它每次对话都从一张白纸开始，没有任何预先加载的用户资料或对话历史记录。只有当你明确调用记忆时，它才会激活。其次，Claude 的回忆只参考你的原始对话历史记录。没有 AI 生成的摘要或压缩的个人资料——只是实时搜索你过去的聊天记录。

当 Claude 通过诸如“我们讨论了什么”、“继续上次的话题”或“记得我们什么时候讨论过”之类的短语检测到记忆调用时，它会部署两个类似网页搜索或代码执行的检索工具——你会看到它们实时激活，并等待 Claude 搜索你的历史记录。搜索完成后，Claude 会综合检索到的对话来回答你的问题或继续讨论。

### 对话搜索

###   

这款`conversation_search`工具可以帮助你在整个对话历史记录中进行基于关键词和主题的搜索。当我问“嘿，你还记得我们以前关于月光集市（德里的一个历史街区）的对话吗？”时，克劳德找到了 9 个相关的对话——从我探索 1650 年贾哈娜拉·贝古姆公主创建月光集市的对话，到我询问卡里姆餐厅 (Karim's) 的嘎鲁蒂烤肉串 (galouti kebab) 最好吃，以及帕兰特·瓦利·加利 (Paranthe Wali Gali) 的馅饼。克劳德将这些零散的讨论整合成一份关于我探索月光集市的连贯摘要。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJcWOhkbicQtJGbW9FcufPPiaoB27uQLKoO2eBSTPBialdDT6WgCiaia8GUanjrqO7cDqiaicHrjF6qOnKnw/640?wx_fmt=png&from=appmsg)

  

当你询问多个主题时，Claude 会按顺序进行单独的搜索。在我过去担任加密货币研究员期间，我经常使用 Claude 作为编辑器。当我问“请告诉我我们关于米开朗基罗、Chainflip 或 Solana 的所有对话”时，Claude 进行了三次单独的搜索——一次搜索我关于神经网络的米开朗基罗类比，一次搜索 Chainflip 的跨链协议工作，第三次搜索 Solana 的技术架构。它在这些搜索中找到了 22 个对话，并提供了统一的回复，其中包含每个对话的直接链接。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJcWOhkbicQtJGbW9FcufPPiag80R4WICmzs06bgMGKHArtDWlqwbYxibaQgSyhboGibX0jUK0cUaSVHw/640?wx_fmt=png&from=appmsg)

  

conversation\_search 工具定义

    {

###   

### 临时聊天记录检索

###   

该`recent_chats`工具提供基于时间的对话历史记录访问功能。当我问“你能告诉我我们在过去10次对话中都聊了些什么吗？”时，Claude 按时间顺序检索了我最近的聊天记录，并提供了我近期使用情况的摘要。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJcWOhkbicQtJGbW9FcufPPiaMgatziaXb8p3ncukHLzhiaviby0YL9SlVAkrUFXw32TPPPoSdibLjD4msw/640?wx_fmt=png&from=appmsg)

  

该工具还能处理特定时间段的对话。当我问“我们在2024年11月的最后一周讨论了什么？”时，Claude检索到了该时间段内的16条对话。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJcWOhkbicQtJGbW9FcufPPiaDNZJWd1YXKZ5x6VDuRJCTzkoh01wbCX6lONA4SxJlxkCNCRNvW69Ow/640?wx_fmt=png&from=appmsg)

  

recent\_chats 工具定义

    {

  

---

ChatGPT 与 Claude 对比
-------------------

  

---

一年前，ChatGPT 和 Claude 的助手应用在功能上互相匹配——多模型、文件附件和项目。从那时起，它们的发展路径发生了巨大的变化。ChatGPT 已经发展成为一款大众消费产品，而 Claude 则刻意选择了一条不同的发展轨迹。Anthropic 首席产品官 Mike Krieger承认，OpenAI 在消费者采用方面“抓住了机会”。Anthropic 没有追逐这个市场，而是专注于 Claude 最擅长的领域：开发者工具、编程和专业的工作流程。

内存实现完美地反映了这种分歧。

ChatGPT 每周数亿活跃用户来自各行各业——学生、家长、爱好者——他们只想要一款好用、能记住他们的产品，无需费心思考具体操作。所有记忆组件都会自动加载，无需等待即可实现即时个性化。该系统会构建详细的用户档案、学习偏好和模式，最终可能支持特定功能或实现盈利。这体现了典型的消费科技策略：打造神奇体验，提升用户粘性，然后再探索不同的盈利方式。

Claude 的用户代表着完全不同的群体。Anthropic 的技术型用户天生就理解 LLM 的工作原理。他们乐于在各个层面进行明确的控制。就像他们选择何时触发网页搜索或启用扩展思维一样，他们也决定何时调用记忆。他们明白记忆调用会增加延迟，但他们是故意做出这种权衡的。记忆只是他们武器库中的一种工具，而不是一个始终在线的功能。这类用户不需要也不想要进行广泛的分析——他们需要一个强大、可预测的专业工作工具。更不用说，他们也更加注重隐私。

记忆设计空间
------

  

---

ChatGPT 和 Claude 这两大顶尖的 AI 助手竟然构建了截然相反的记忆系统，这至今仍让我感到惊讶。这恰恰表明，AI 的记忆系统拥有巨大的设计空间，没有正确答案或放之四海而皆准的技术。你必须先从用户是谁以及他们的需求入手，然后从基本原则出发进行构建。

我们正处在未知领域。这些工具问世还不到三年，没有人知道当人们使用同一个人工智能助手十年后会发生什么。它应该记住多少信息？它该如何处理多年积累的信息？与此同时，我们正目睹人工智能应用的“寒武纪大爆发”，每个应用都在尝试自己的记忆方法，而底层模型每周都在变得更加强大。没有既定的剧本，也没有固定的最佳实践——只是每个人都在尝试不同的方法，看看哪些方法有效。

Shlok Khemani

![Philosophers and Anthropic's Claude - Daily Nous](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJcWOhkbicQtJGbW9FcufPPiaoQib9LeP99XuiakkptLX1wxc3NAVqNS6NqrVumA1IcialO1hxetjsc1sg/640?wx_fmt=jpeg&from=appmsg)