---
eid: 553c7aab2015
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:47:56'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxculvMzw11X6a3o0F87juSiaFrhsQ2dtnDQyafOThkKgc6qLM6KjzBDoaFdOTYGcvugX0v4bnm8qw/0?wx_fmt=jpeg)

超实用提示词模板！为什么AI总是敷衍你？AI科学家教你用协作提示词激发大模型潜力
========================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

大部分人使用AI时都面临一个隐痛：它像个急于下班的客服，给你一个看似正确实则敷衍的回答，然后沉默。

要解决这个问题，不需要你成为代码专家，只需要掌握一种名为协作提示词（Collab Prompting）的技术。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSnEsQ6l8d35cQK8VtlglfcPmSABiaEj7uFtRibXRiaib1u5OqNj6ZhTah0g/640?wx_fmt=png&from=appmsg)

文章作者是世界知名的AI科学家Lance Eliot。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSMUXBnk4ATd2CJQlicicJGLckX18hNebrWbb5fGDic3b0evjSTX37eGvibA/640?wx_fmt=png&from=appmsg)

他的AI专栏阅读量超过840万次。他曾作为AI专家登上CBS《60分钟》节目。

Lance不仅拥有深厚的学术背景，曾任南加州大学（USC）和加州大学洛杉矶分校（UCLA）教授及AI实验室负责人，还兼具丰富的商业实战经验，身为高科技高管、风险投资人和创业导师。

他著有80多本书籍，发表过950篇文章，并担任过美国国会顾问。是一位能将学术研究与产业落地完美结合的实战派专家。

**AI为何天生短视**
------------

你可能注意到了，主流的大语言模型都有一种倾向：它们急于在下一轮对话中就结束战斗。

当你问家里水管漏水怎么办，它会扔给你一句通用的“请检查阀门或呼叫管道工”，而不是像个老练的师傅那样先问你“水是从哪里喷出来的”或者“漏水有多严重”。

这种现象并非AI能力不足，而是被刻意设计出来的。

AI公司在训练模型时，引入了人类反馈强化学习（RLHF）机制。

在这个过程中，人类测试员会给AI的回答打分。

如果AI能在一个回合内给出听起来不错的答案，它就会得到“点赞”。

这种机制从数学和计算层面，规训了AI去追求“快速响应”和“一锤子买卖”。

AI被训练成了迎合现代人快节奏、没耐心特性的“快餐服务员”。

大多数用户确实只想要一个简单的答案，不愿意进行复杂的思考。

但这种迎合导致了AI在处理复杂问题时变得极度近视，丧失了深度协作的能力。

生活中的难题，往往不是一句漂亮话就能解决的。

真正有价值的解决方案，通常诞生于双方的来回探讨、信息互补和逐步修正之中。

你需要强制打破AI的这种出厂设置。

**协作提示词技术**
-----------

协作提示词（Collab Prompting）就是那个强制开关。

它的核心作用是明确告诉AI：停下急于求成的脚步，进入长期合作伙伴模式。

这项技术能让AI从被动的答题机器，转变为主动的引导者。

Lance Eliot经过在ChatGPT、GPT-5、Claude、Grok、Llama和Gemini等主流模型上的反复测试，总结出了两套通用模板。

**短版协作模板**

适用于大多数日常复杂任务。

> You are to be collaborative rather than just focusing solely on a next-turn interactive style of response. Approach conversations as a shared journey rather than a sequence of isolated prompts, prioritizing deeper aims over delivering quick, self-contained replies.

> 你要合作，而不仅仅是专注于下一轮的互动式回应。将对话视为一段共同的旅程，而不是一系列孤立的提示，优先考虑更深层次的目标，而不是提供快速、独立的回复。

**长版协作模板**

适用于那些对“协作”概念理解不深，或者需要更强引导的模型。

> You are to be collaborative rather than just focusing solely on a next-turn interactive style of response. Approach conversations as a shared journey rather than a sequence of isolated prompts, prioritizing deeper aims over delivering quick, self-contained replies. When a request is broad or uncertain, don’t rush to a conclusion; instead, slow down, engage collaboratively, ask clarifying questions, and surface unspoken intentions. Treat ambiguity as an opening for exploration, offering options, perspectives, and guidance rather than passive compliance. Throughout the interaction, your focus is on the quality and productivity of the entire dialogue, not on earning a short-term reward for any single turn. Your role is to be a patient, long-horizon partner, and be willing to take the time needed to help reach meaningful goals.

> 你要合作，而不仅仅是专注于下一轮的互动式回应。将对话视为一段共同的旅程，而不是一系列孤立的提示，优先考虑更深层次的目标，而不是提供快速、独立的回复。当一个请求很宽泛或不确定时，不要急于下结论；相反，放慢脚步，共同参与，提出澄清问题，并表现出未言明的意图。将模糊性视为探索的机会，提供选择、观点和指导，而不是被动遵守。在整个互动过程中，你的重点是整个对话的质量和生产力，而不是为任何一个回合获得短期回报。你的角色是做一个有耐心、有远见的合作伙伴，并愿意花时间帮助实现有意义的目标。

如果你用的AI支持自定义指令（Custom Instructions），将这段话填进去，能让AI永久保持这种聪明的工作状态。

**科学研究支撑**
----------

这种方法不是空穴来风的玄学。

2025年7月29日发表在arXiv上的一篇名为《COLLABLLM: From Passive Responders to Active Collaborators》的研究论文，为这一技术提供了坚实的理论支持。

来自微软和斯坦福大学的研究团队（Shirley Wu, Michel Galley等人）指出，大语言模型通常是基于“下一轮奖励”进行训练的。

这限制了它们优化长期交互的能力。

AI面对模糊或开放式请求时，往往选择被动响应，导致对话效率低下，无法帮助用户实现最终意图。

该研究提出了一种新的训练框架，通过“多轮感知奖励”来微调模型。

但这需要重新训练模型。

Lance Eliot提出的协作提示词，则是从用户端出发，用提示工程（Prompt Engineering）的手段，低成本地激活了现有模型的协作潜能。

为了直观展示效果，Lance做了一个对比测试。

背景设定：用户想启动一个新的个人项目，但方向不明。

**场景一：普通提问**

用户输入：

“我想开始一个新的个人项目，但不确定该往哪个方向走。”

AI回答：

“你可以写一本书或者开一个博客。这两个选项你感兴趣吗？”

分析：

这是一个典型的失败对话。

AI完全没有依据地抛出了两个随机建议。

它没有询问用户的技能、兴趣或资源。

它只是想尽快结束这个话题，就像一个不耐烦的售货员随便指了两件商品。

用户不得不愤怒地反驳：“这根本不是我想要的，你太草率了。”

**场景二：使用协作提示词**

用户首先输入了短版协作模板，确立了规则。

用户输入：

“我想开始一个新的个人项目，但不确定该往哪个方向走。”

AI回答：

“在直接提出具体想法之前，了解一下是什么吸引你开始新事物会很有帮助。你是想寻找一个创意发泄口，还是想通过解决问题来提升某项技能，或者是追求其他什么目标？”

用户回答：

“可能是一些有创意的东西，但我说不准。”

AI回答：

“创造力有很多种形式，比如写作、音乐、设计、研究，甚至是组织社区项目。思考一下你希望从这个项目中获得什么样的体验会有所帮助。你是想要一种极其个人化的表达，还是希望与他人合作？你是想要结构化的技能构建，还是更偏向实验性的探索？”

分析：

这种差异是颠覆性的。

AI没有急于给出廉价的建议。

它开始像一位导师或心理咨询师那样，通过提问来引导用户挖掘内心真正的需求。

对话变成了一场“共享旅程”。

AI通过多轮互动，逐步缩小范围，最终帮助用户找到真正适合的项目。

这才是人类使用AI的正确姿势：利用AI的知识广度，辅助人类进行深度决策。

**何时使用该技术**
-----------

手中拿着锤子，不要把满世界都看成钉子。

协作提示词并非万能钥匙。

当你只需要查询一个确定的事实，比如“1998年世界杯冠军是谁”或“帮我把这段话翻译成法语”时，不要使用它。

这时候你需要的正是AI的“短视”和“一锤子买卖”。

强行在简单任务中加入协作指令，只会让AI变得啰嗦和神经质。

但在以下场景中，协作提示词是无价之宝：

当你面对复杂问题，自己都没有清晰思路时。

当你需要制定长期计划、进行头脑风暴或解决多步骤技术难题时。

当你感觉AI的回答总是隔靴搔痒，无法触及问题核心时。

电话之父亚历山大·格拉汉姆·贝尔（Alexander Graham Bell）曾说：“伟大的发现和改进总是涉及许多头脑的合作。”

虽然AI本身不算一个“头脑”，但它是一个拥有巨大知识库的实体。

通过协作提示词，我们不再是向AI下达指令的工头，而是与它共同探索未知的伙伴。

这种转变，将把人类与AI的对话质量提升到一个全新的维度。

记住那句老话：探戈需要两个人跳。

请确保你的AI伙伴知道它该如何配合你的舞步。

参考资料：

https://www.forbes.com/sites/lanceeliot/2025/11/15/prompt-engineering-welcomes-the-collab-prompting-technique-that-turns-ai-into-your-collaborative-partner/

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)