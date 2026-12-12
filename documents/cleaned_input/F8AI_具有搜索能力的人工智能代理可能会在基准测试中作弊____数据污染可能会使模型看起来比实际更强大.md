---
eid: b3ed4156580b
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cSCWA7tgcKEicfleNuqxNtBD0ds9ICb3vs9ssmhVBcOhl8yibJEanL7icw/0?wx_fmt=jpeg)

具有搜索能力的人工智能代理可能会在基准测试中作弊 —— 数据污染可能会使模型看起来比实际更强大
===============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPszC5T6ov67RF9YYTIZ3cyqr0AicCGxM9Bic4vPEhVSmtFpXYTwa0X6noZFF1WN6haAMIcp0EoSRA/640?wx_fmt=jpeg&from=appmsg)

Scale AI 的研究人员发现，基于搜索的人工智能模型可能会在基准测试中作弊，直接从在线来源获取答案，而不是通过“推理”过程得出这些答案。

Scale AI 计算机科学家 Ziwen Han、Meher Mankikar、Julian Michael 和 Zifan Wang 将这种现象称为“搜索时间数据污染”，他们在发表于 AI 数据提供商网站的一篇论文(https://scale.com/research/stc)中对此进行了描述。

人工智能模型本身存在一个很大的局限性：它们是在特定时间点基于有限的数据集进行训练的，因此缺乏有关该训练数据截止日期之后的任何信息。

因此，为了更好地处理有关时事的询问，Anthropic、Google、OpenAI 和 Perplexity 等公司已将搜索功能集成到他们的 AI 模型中，使他们能够访问最新的在线信息。

Scale AI 的研究人员专门研究了 Perplexity 的代理——Sonar Pro、Sonar Reasoning Pro 和 Sonar Deep Research——以了解 AI 代理在进行能力评估时从 HuggingFace（一个 AI 模型和基准等相关事项的在线存储库）访问相关基准测试和答案的频率。

作者在论文中指出：“在三个常用的能力基准——人类的最后考试 (HLE)、SimpleQA 和 GPQA 上，我们证明，对于大约 3% 的问题，基于搜索的代理可以直接在 HuggingFace 上找到带有基本事实标签的数据集。”

这就是搜索时间污染 (STC) – 当基于搜索的 LLM 被评估时，其搜索检索过程会提供有关评估问题答案的线索。

当 Perplexity 代理被拒绝访问 HuggingFace 时，它们在受污染的基准问题子集上的准确率下降了约 15%。此外，Scale AI 的研究人员指出，进一步的实验表明，HuggingFace 可能并非测试模型中 STC 的唯一来源。

作者表示，虽然 3% 似乎只对 HLE 等前沿模型基准测试有意义，因为模型整体得分只要发生 1% 的变化就会影响其排名，但更重要的是要认识到，这些发现对所有在模型可以在线访问的情况下进行的评估都提出了质疑，并在更大范围内破坏了人工智能基准测试的完整性。

但人工智能基准测试可能从一开始就缺乏诚信。正如我们之前报道的那样，人工智能基准测试很糟糕。它们可能设计不当、存在偏见、受到污染或被操纵。 

中国研究人员最近对283个人工智能基准测试的调查(https://arxiv.org/abs/2508.15361)呼应了这一评估：“当前的基准测试存在数据污染导致的分数虚高、文化和语言偏见导致的评价不公平、缺乏对过程可信度和动态环境的评估等问题，为未来的基准测试创新提供了可参考的设计范例。”

theregister.com

修改于