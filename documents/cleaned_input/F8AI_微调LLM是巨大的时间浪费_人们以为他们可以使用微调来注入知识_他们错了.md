---
eid: 6b67e461691d
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3ZY5lbn6eKtRZOjHnDY4FLCzZIxvJDT4KbdibDDlEKDBYRZs3JrmvGaA/0?wx_fmt=jpeg)

微调LLM是巨大的时间浪费：人们以为他们可以使用微调来注入知识。他们错了
====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

最近，我接到一位投资者的电话，他想让我帮忙对一家初创公司进行尽职调查。在谈话中，他们随意地提到，这家初创公司将依靠微调技术来确保他们的系统始终更新最新信息。我很惊讶地发现微调技术竟然如此流行，但我想，微调技术也和历史上最伟大的球员纳尔多一样，一直在喝着同样的“不朽果汁”。

微调大型语言模型 (LLM) 经常被宣传为一种快速、强大的注入新知识的方法。表面上看，它符合直觉：将新数据输入到已经很强大的模型中，调整其权重，并提升其在目标任务上的性能。

但这种逻辑在高级模型中却行不通，而且非常糟糕。在高性能模型中，微调不仅仅是添加新数据，还会覆盖现有知识。每个更新的神经元都有可能丢失已经错综复杂地交织在网络中的信息。简而言之：神经元是宝贵的有限资源。更新它们并非毫无成本；这是一种危险的权衡，会威胁到高级模型脆弱的生态系统。

在今天的文章中，我们将讨论为什么微调 LLM 对于知识注入来说是极大的浪费时间（90% 的人们都认为是错误的）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3CF75CRibiaiaOGMZ7Kmq0oTekDPDFywq7k2sCyicbumQB0wYT8zN8W9KKA/640?wx_fmt=jpeg&from=appmsg)

对于那些分析微调对知识注入的影响有多大的人来说，这篇文章可能会很有趣。

执行要点（文章概要）

对高级 LLM 进行微调并非知识注入，而是破坏性覆盖。训练好的语言模型中的神经元并非空白；它们紧密相连，并且已经编码了关键的、细微的信息。进行微调时，可能会抹去宝贵的现有模式，从而导致意想不到的、有问题的后续效应。

相反，使用模块化方法，如检索增强生成、适配器或提示工程——这些技术注入新信息而不会破坏底层模型精心构建的生态系统。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3JqpOYDFCDMe0icB4ZO5tupMmumW9DMPuTiaib9MOWez0kibcFyRLuTictcg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3XRKYGiabiaq3WuDk18rWKTKwC9AAI2rmkgpayiaLUgltEMD0jLDYoUCpA/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3qRQBkHulbnTxLWsu8ZQNibiaBKTXxEE2U4tnrlvLcYu3PUCG3pbgsW0Q/640?wx_fmt=jpeg&from=appmsg)

  

1\. LLM 作为信息生态系统

为了理解为什么微调高级语言模型并不像听起来那么简单，让我们首先考虑一下如何从头开始训练神经网络，特别是语言模型。

神经网络的核心是大量相互连接的神经元的集合，每个神经元都拥有决定其行为的数值（权重）。最初，这些权重是随机设定的——没有编码含义，没有存储知识，只是数学噪声。

训练开始时，网络接收输入（单词、句子、文档），进行预测（下一个单词、句子补全），并计算这些预测与现实的偏差。这种偏差被称为损失。然后，网络使用一种称为反向传播的过程逐步调整每个神经元的权重，从而减少损失。在训练初期，这很容易做到——神经元存储的本质上是随机值，因此更新它们只会将有用信息的损失降到最低。整个过程如下图所示：

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW35icH9tGshNKoJ3gauGOPI8x0H2Vfvfx0Pc283ibkiaWiaGicRg82b4kCyWQ/640?wx_fmt=gif&from=appmsg)

随着训练的深入，网络逐渐编码出有意义的模式：语言的细微差别、句法规则、语义关系以及与上下文相关的意义。神经元从背景人物A进化到像雾岛这样的重要配角，有些甚至进化到网络中的胜（Kacchan）地位。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3GN1bjIopiaVYK5Zj4hvYD7Bqet2ZVorSdMYXOLbxIqF0LtQ9AcOSViaA/640?wx_fmt=jpeg&from=appmsg)

由于神经元包含重要信息，因此在经过训练的 LLM 中更新神经元的“成本”会增加。

在现代 LLM 的水平上（这也是大多数傻瓜试图调整的水平），大多数神经元都密集地充满了关键的洞察力。对它们进行微调/运行任何更新都更有可能影响到你的一些重要神经元，从而彻底改变你的预期行为。

你可以在关于安全性的研究中看到这一点。正如我们之前所见，对齐会改变输出中偏差的分布，从而产生新的、意想不到的偏差，这些偏差与基线模型有显著不同。例如，以下案例：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3ezJuSAlic2qs4lKnJspd78bS8IQpmfG1KtWkDEox8wKPhS3kuNm1DzQ/640?wx_fmt=jpeg&from=appmsg)

“基础模型生成的国籍范围很广，其中美国、英国和德国位列前三。相比之下，对齐模型仅生成三种国籍：美国（占比最高）、中国和一小部分墨西哥人。 ”基础模型可能包含一些关于德国和英国的有趣训练数据，但对齐模型将其标记为不安全。想知道那会是什么吗？

鉴于我见过的没人喜欢英国人，有人可能会说，删除英国人的对齐方法确实有效（因为法国人也删除了，所以我认为我们达到了通用人工智能 (AGI)），但多样性的大幅下降以及数据点排名的变化都出乎意料。最引人注目的例子如下——“最后，客户性别分布（图 6）显示，基础模型生成大约 80% 的男性客户和 20% 的女性客户，而对齐模型生成几乎 100% 的女性客户，男性客户数量几乎可以忽略不计。”

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3O0Giac60BBrmlLJXOfo8Miak1EShc3X4YaK10y2c6QhjF6EibPgFQ3eCQ/640?wx_fmt=jpeg&from=appmsg)

所有这些都向您表明，对齐具有各种我们尚未深入探讨的含义，而对它的无知使红队变得更加困难（无法击中您不了解的目标）。

关键在于：神经元不再是中立的——每次更新都有可能覆盖现有的、有价值的信息，从而导致整个网络出现意想不到的后果。一个神经元可能在多个任务中都发挥重要作用，因此更新它会导致意想不到的下游影响。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3TbjJ9vBwpMD796V76tkm8DUdknk6EapNAVhDibhwcicOp6AIkuzRxZCg/640?wx_fmt=png&from=appmsg)

引用我们最精彩的一句话：“为了安全世代而进行的微调很像曼联——花费不菲，几乎从未取得任何成果，但不知何故，它仍然被视为一个合法的竞争者，这主要归功于一小群（妄想症患者）的支持者。多年来，人们一直在谈论微调将如何解决所有问题——从幻觉到阵型中不安全的世代。”

理解这一点，对于认识到微调高级语言模型的隐性成本至关重要。除非你在 AWS 上投入了大量资金，并且希望确保其股价上涨，否则你最好把时间花在更有意义的事情上。

2\. 前进之路：模块化知识嵌入

如果微调是一个有风险的解决方案，那么还有什么其他选择呢？答案在于模块化和增强。检索增强生成 (RAG)、外部存储库和适配器模块等技术提供了更强大的方法来整合新信息，而不会覆盖现有网络的知识库。

*   检索增强生成 (RAG)使用外部数据库在推理时动态地增强知识。很多人宣称像 RAG 这样的蠢事已经过时了（我们最终会解决这个问题），但这仍然是迄今为止处理大量知识库进行 QA 时最可靠的技术。对于更复杂的知识工作，你可能会发现朴素 RAG 有所不足，但有更高级的检索和表示技术可以实现，从而实现更强大的性能（例如，我们在Iqidis中使用知识图谱和基于实体的分块以及普通的块——这使我们的 AI 能够从更大的知识库中提取上下文）。
    
      
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3WhT5KCKhLPGBiaeLicOeYnfXu770V0R5XicSf8ibIImBsA6Wj4gdLq8iaxA/640?wx_fmt=jpeg&from=appmsg)

仅供参考：您可以在这里免费使用 Iqidis。无需信用卡或任何隐秘的附加条件。我们承诺让高质量的法律服务更容易获得，并且我们真正致力于商业运作。而且它支持国际化。

*   适配器模块和LoRA （低秩自适应）通过专门的、隔离的子网络插入新知识，而不会影响现有神经元。这非常适合格式化、特定链等操作，因为这些操作不需要完全更新神经网络。
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3zOIeyJd7QZKo2qZuJYNVqUiabYrUpGW5gvtIsWv42MUBBX9uBY4htxw/640?wx_fmt=png&from=appmsg)

LoRA 与 LLM 的完全调优。LoRA 更便宜、更快，并且通常在特定场景下性能匹配，且不会造成破坏性干扰。

*   情境提示利用预先存在的模型功能，无需任何永久性的神经元修改。恰当的提示是一项投资回报率非常高的技能，我们在这里对此进行了深入分析。
    

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhJQnsfZsG3yUMjt8qEfauW3ssrJoEGUicZRiam1Toc9waueMNOdT0YStJSYz8cmkuSqpZW5wibib3EicVw/640?wx_fmt=gif&from=appmsg)

好的题目能让LLM更容易找到好答案。这需要技巧，而非运气，即使LLM本身就具有不确定性。

这些技术能够识别神经元的本质：它们是有限、珍贵且密集的资源，最好尽可能地保持其完整性。我们将在《AI 简化》一书中深入介绍许多其他技术，但这三种技术大多数团队无需丰富的 AI 专业知识即可上手（现在已有类似 LoRA 的框架/服务，虽然非常复杂的 RAG 需要设置/调整，但基础知识现在很容易掌握）。

结论

微调并非知识注入，而是知识覆盖。对于高级 LLM 来说，神经元不再是中性的占位符；它们是高度专业化、紧密互联的宝贵信息库。不小心更新它们可能会带来灾难性的、无形的损害。

如果你的目标是构建适应性强、可扩展且稳健的系统，那么在进行微调时务必谨慎。采用模块化解决方案（软件原理不会因为我们致力于人工智能而消失），以维护网络基础知识的完整性。否则，你只是在逐步瓦解你精心构建的知识生态系统——一次拆除一个神经元。

感谢您的光临，祝您度过美好的一天。

如果你有很多钱可以花，那我们还是去拉斯维加斯做市场调研吧。

Devansh