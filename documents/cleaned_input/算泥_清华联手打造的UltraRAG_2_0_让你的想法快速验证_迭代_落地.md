---
eid: 7580d509960c
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:48:02'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qHZc0msmpS6ibs1mn0YsMPoKLOPvqJXIDNLpeiaS0doOdENz5E4GtM8sA/0?wx_fmt=jpeg)

清华联手打造的UltraRAG 2.0，让你的想法快速验证、迭代、落地
===================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

你有没有体验过，问AI一个昨天刚发生的新闻，它一脸茫然，表示自己的知识库只更新到某某时间，无法回答？这就是大语言模型（LLM）面临的经典窘境：“知识截止”。

这就像一个学富五车但被关在密室里的“书呆子”，只能靠记忆里的知识来回答问题，一旦记忆过时或出现偏差，就容易出岔子。那怎么办呢？总不能每次出点新知识就花几百上千万美元重新训练一遍模型吧？于是，一个天才般的想法应运而生——给这个“书呆子”配一台可以随时上网、查资料的电脑。

这个想法，就是我们今天要聊的主角——检索增强生成（Retrieval-Augmented Generation），简称RAG。

RAG：让AI学会“开卷考试”的艺术
------------------

RAG这个概念最早是在2020年由Facebook AI（现在的Meta AI）的研究人员提出的。

一个RAG系统的工作流程通常是这样的：当你提出一个问题时，它不会直接让大模型去“瞎猜”，而是先拿着你的问题去一个庞大的知识库（比如维基百科、公司内部文档、最新的网络资讯）里进行一轮“检索”，找出最相关的几段信息。然后，它会把你的原始问题和这些新鲜出炉的参考资料，一股脑儿地“喂”给大模型，并对它说：“嘿，根据这些材料来回答这个问题。”

这样一来，大模型有了可靠的参考，回答问题的准确性、时效性和深度都得到了质的飞跃。它不仅能避免胡编乱造，还能引用资料来源，让答案有理有据，令人信服。RAG技术也因此成为了当前将大模型落地到实际应用中最主流、最靠谱的方案之一，无论是企业智能客服、法律医疗咨询，还是个人知识助手，背后几乎都有RAG的身影。

然而，故事到这里才刚刚开始。随着大家对AI能力的要求越来越高，最初那种简单的“先搜后答”模式很快就不够用了。我们发现，很多复杂问题根本不是搜一次就能解决的。于是，RAG技术开始了一场轰轰烈烈的“自我进化”，从一个简单的两步流程，演变成了一套包含多轮推理、动态检索、自我反思的复杂知识系统（典型代表如 DeepResearch、Search-o1）。

这就好比从“根据课本回答问题”，升级到了“为了写一篇论文，需要先查文献、再根据文献提炼观点、发现不足后再去查新文献、最后综合所有信息形成终稿”的博士级研究模式。这非常酷！但对于开发者和科研人员来说，一个巨大的挑战也随之而来——工程实现变得前所未有的复杂。

如果一个绝妙的idea在脑子里闪闪发光，但一想到要把它变成代码，快速验证、迭代，瞬间就有点头大。以IRCoT（Interleaving Retrieval with Chain-of-Thought）这一经典方法为例，它依赖基于模型生成的 CoT 进行多轮检索直至产出最终答案，整体流程相当复杂。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5q4IBVf63YfkDf5dYUxHs2ufZzqAhRQs4XjGDVeTBcqC7uLJPsribd02g/640?wx_fmt=png&from=appmsg)

为了解决这一痛点，一群来自清华大学THUNLP实验室、东北大学NEUIR实验室、OpenBMB与AI9Stars的大神们，联手推出——UltraRAG 2.0。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qbNRtANDla0BbibI1jMZCQV2lYFibPPvXs4rtTRDSpGK4JAZoDvMCicaKg/640?wx_fmt=png&from=appmsg)

IRCoT官方实现需要近900行手写逻辑，FlashRAG也需要超过110行代码。而UltraRAG 2.0仅用50行代码即可完成同等功能。更值得注意的是，其中约一半还是用于编排Pipeline的Yaml伪代码，这大幅降低了开发门槛与实现成本。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qVOEp2oHia3B8h80zHiaTSjibLBY3ldnhG55Dz9n9qRDlUzayia5wC2tViaA/640?wx_fmt=png&from=appmsg)

**RAG开发，终于等来了自己的“****USB-C****”**
---------------------------------

在USB-C出来之前，手机、电脑、平板各有各的充电口，桌上一堆线，乱七八糟。直到USB-C一统江湖，一根线搞定所有设备，世界瞬间清爽了。MCP（Model Context Protocol）协议干的也是类似的事。这是由Anthropic公司在2024年11月25日发布的一个开放协议，它的目标就是给AI模型和外部的各种数据、工具定一个统一的“插拔”标准。

UltraRAG 2.0是第一个把这个“USB-C”标准用到RAG框架里的。它通过MCP架构里的三个角色——Host（主机）、Client（客户端）和Server（服务器），把一个乱糟糟的RAG流程梳理得明明白白。Host就像项目经理，负责接收用户需求，统筹全局；Server就是各个职能部门，比如“检索部”、“生成部”、“评测部”，各司其职；而Client则是那个跑腿的联络员，确保经理的指令能准确传达给各部门，并把结果带回来。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qMsFbj8T5eIbUOykUwPWd92NNhGnAVORVw2Vib94Sj37Y2Z3icKVrYn0A/640?wx_fmt=png&from=appmsg)

这带来了“轻量流程编排”。

**从“码农”到“架构师”，你只需要一个****YAML****文件**
------------------------------------

UltraRAG 2.0最让人兴奋的地方：它把RAG系统的开发，从“编程”变成了“配置”。

过去，我们要实现一个RAG流程，得用代码去写各种串行、循环、条件判断，逻辑稍微复杂一点，代码就绕得像迷宫一样。而现在，有了UltraRAG 2.0，你只需要一个YAML文件。

想让几个工具按顺序执行？写个列表就行，清清楚楚，一目了然。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qXEia9bxXpptpxmpa4JfHSfy1IxcJMSRXTJuFRiaFJt3C6PIB5Iq1J7gQ/640?wx_fmt=png&from=appmsg)

想实现迭代检索那种需要循环好几次的骚操作？一个`loop`关键字就搞定了，想循环几次改个数字就行，再也不用手动写while循环和状态追踪了。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qcic63S0ibAqtOEIC94r4IkucuHdG52MRN1zvsRgcouLW98MlHT1QojEw/640?wx_fmt=png&from=appmsg)

更厉害的是，它还能处理需要智能决策的条件分支。比如，模型生成的内容到底是需要继续检索的“问题”，还是可以直接输出的“答案”？用`branch`和`router`组合一下，系统就能自己判断，然后走不同的流程。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qgrTfrm9BfhAibjCd4aJcBaib70lqGvXFFPFSfWbYFDAicZyXRHWFJ8wjQ/640?wx_fmt=png&from=appmsg)

你看，整个复杂的推理逻辑，就在这几行配置里被安排得明明白白。研究员们终于可以从繁琐的工程细节里解脱出来，把宝贵的精力真正投入到算法和实验设计这些核心创新上。这感觉，就像从一个吭哧吭哧写代码的“码农”，升级成了运筹帷幄的“架构师”。

当然，代码变少不代表功能缩水。官方测试数据显示，UltraRAG 2.0不仅是写起来爽，跑起来也猛。在复杂多跳问题上，它的性能比基础的Vanilla RAG提升了大约12%。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qzYRlPHsJcHsc4w1diazyibXjogMwXsZvuiciatgk85cJfx3ibIg1mTk7a2g/640?wx_fmt=png&from=appmsg)

开发周期，从3天缩短到2小时，性能还不打折。

**不只是科研玩具，它已在“真实世界”大展拳脚**
-------------------------

一个框架好不好，不能只看它在实验室里跑得怎么样，还得看它能不能解决实际问题。UltraRAG 2.0在这方面同样没让人失望。

它内置了对17个主流Benchmark任务的全面支持，从问答（QA）、多跳问答（Multi-hop QA）到事实核查（Fact-verification），应有尽有。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qfkDsO8CIJ7ukbgvVuMVXcyhYzgkv1Vlmbdco7DTnKcVOPOtM34pjkg/640?wx_fmt=png&from=appmsg)

它处理起真实世界里那些开放、复杂的咨询类问题，也是一把好手。

官方展示了他们构建的示例系统在小红书平台上针对两个真实用户提问所生成的案例：

有位同学在网上求助，说自己本科成绩烂，硕士又有点“水”，找技术岗很迷茫，求建议。UltraRAG 2.0生成的回答，不仅分析了求职现状，结合了2026届秋招的市场行情，还给出了非常具体的求职方向建议，从技术岗的细分领域到非技术岗的转型，条理清晰，有理有据。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qQ0t21TcY5LSGHic05PWK6E95e480srFRuH6JeBp9cicUZEiajm8YLcxjw/640?wx_fmt=png&from=appmsg)

还有一个关于高考报志愿的咨询，问“士官学校”和“大专走义务兵”哪个好。UltraRAG 2.0给出的回答，先是清晰地定义了两种选择，然后详细对比了它们的共同点、差异点以及各自的优劣势，为用户提供了全面的决策参考。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5q8GqDMzqj9MHqHzOTCbznaqHh3EW8uBSO6erXVTyDBeBxicy6rHDSwkA/640?wx_fmt=png&from=appmsg)

这些案例充分说明，UltraRAG 2.0不仅能做科研，更能快速落地到智能客服、教育辅导、医疗问答、法律咨询等各种实际应用场景中，潜力巨大。它正在构建一个开放、协作的技术生态，目前已经支持了多种主流的RAG基线方法和大规模语料库，并且还在不断壮大。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qAQo5sdjE5kSpdUdHmCV54kUicuJOConEpEjriaop6bMKnCjRL4onib7ow/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxdztMd7BPsdoicVZPdZRH5qEicXks11NXQSdjgm4kKPF9slhbDBJg3NDawuicz75ERn8dHia2icPzTjUg/640?wx_fmt=png&from=appmsg)

创新的想法，不应该被繁重的工程实现所束缚。它通过一种极其优雅的方式，极大地降低了RAG实验的门槛，让研究人员可以把更多的时间和精力，投入到最核心的思考与创造中去。

正如官方所言：“UltraRAG 2.0 让复杂推理系统的构建真正做到低代码、高性能、可落地。”

参考资料：

https://github.com/OpenBMB/UltraRAG

https://ultrarag.github.io/project/index.html

  

END

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)