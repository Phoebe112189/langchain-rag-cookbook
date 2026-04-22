---
eid: 5ac04a6f325a
is_stale: false
matched_chains:
- core:英伟达
- storage:三星
- M7:苹果
- M7:英伟达
- M7:GOOGL
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPBvNyebI64su1poP78MktrhPbnlKib0PEAurLm4vPfYtGsOZoibkVh7lg/0?wx_fmt=jpeg)

浪费一万亿美元是件非常糟糕的事情 —— 机器学习界终于意识到问题的严重性，但过去几年的迂回做法代价惨重
===================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Gary Marcus

著名机器学习研究员伊利亚·苏茨克维尔发布最新消息：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPEMr444Y0JyDbnEVwQSvN1KmtNVHTMnQlibWuFug7N6ZBf9iaeaGQd2ZQ/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPQ1I3LvDR4oyhp7953yJRicUr6RH1JaFCEzAbEWgEKia6eY0v9cudiaLuw/640?wx_fmt=png&from=appmsg)

  

以下是苏茨克维尔近期发表的一篇引发热议的采访的另一篇摘要，内容更偏技术性。苏茨克维尔主要指出，人工智能的扩展性（通过增加芯片数量和数据量来提升性能）正在趋于平缓，我们需要新的技术；他甚至对神经符号技术和先天性表示开放态度。显然，他并不看好纯粹的大语言模型的前景。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPlUicia4pfhwEzlrI1U4Kfvhz0gOpVpQjTMk4EGVsRYAhoh48KVuM5E7A/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPnmPdQO8ntuswHcSAkibpQgzMcg9R0hzp28icbBHmee4A7iaj3Fr9JFTHQ/640?wx_fmt=png&from=appmsg)

  

Sutskever还表示：“_我认为最根本的一点是，这些模型的泛化能力远不如人类。这一点显而易见。这似乎是一个非常根本的问题。_”

对于机器学习领域的许多从业者来说，这些内容或许会让他们感到意外；而这些观点出自苏茨克维尔之口，着实令人惊讶。苏茨克维尔是深度学习领域的标志性人物，他曾参与撰写了2012年那篇至关重要的论文，该论文展示了GPU在实践中如何显著提升深度学习（机器学习的基础）的性能。他也是OpenAI的联合创始人，在试图罢免萨姆·奥特曼失败后离开公司之前，许多人认为他是OpenAI的首席研究员。

但苏茨克维尔所说的其实都不应该让人感到意外，尤其是对于本Substack的读者，或者多年来一直关注我的人来说。基本上，_这些_内容都出现在我2018年发表的GPT之前的文章《_深度学习：批判性评估_》中，该文章论证了神经符号方法可以补充神经网络（正如苏茨克维尔现在所做的那样），以及更内在的（即内置的，而非学习到的）约束（苏茨克维尔称之为“新的归纳约束”）；此外，这些内容也出现在我2022年发表的《_深度学习遇到了瓶颈_》一文中，该文评估了大语言模型（LLM），明确指出卡普兰缩放定律最终会达到收益递减的临界点（正如苏茨克维尔刚刚指出的那样），并且即使模型规模扩大，幻觉、真值、泛化和推理方面的问题仍然会持续存在，而苏茨克维尔也承认了其中的大部分问题。

与此同时，Subbarao Kambhampati 多年来一直在争论大语言模型（LLM）在规划方面的局限性。Emily Bender 也一直指出，过度关注 LLM 会“抢占先机”，使其无法与其他研究方法相提并论。那篇被不公正地驳回的苹果公司推理论文暴露了 LLM 的泛化问题；另一篇题为《LLM 的思维链推理是幻象吗？数据分布视角》的论文则进一步否定了 LLM 的推理和泛化能力。

_Sutskever 所说的一切都不_应该让人感到意外。三星的机器学习研究员 Alexia Jolicoeur-Martineau 在 Sutskever 的采访发布后，于周二在 X 网站上对情况进行了很好的总结：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPU6yzRAjhUBXs7RiaSubnV7k9KqQ3zKo00Aqg6ib7RWl8lOCEcVwa1I2w/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPYEMVK3DfFmC32DDmb6DX7ByZlBhLUTOfH3MFqgEA0BbuJpjA6E5TIg/640?wx_fmt=png&from=appmsg)

  

§

当然，不到最后一刻，一切都还没有结束。或许纯粹的扩展（在不进行根本性架构改变的情况下增加数据和计算能力）_能够_以某种神奇的方式解决像Sutskever、LeCun、Sutton、Chollet和我这样的研究人员不再认为能够解决的问题。

投资者可能不愿放弃这种习惯。正如菲尔·利宾去年富有远见地指出，投资者最擅长的是规模化，而不是产生新想法。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPK7bwdCzbQPH2PApibpBBwFsicShziaVPMRQnYZlaWC31iaicn1sYYmPfs0Q/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LPnjYicD5qLXxMNPrRZI3tC80ibpbCeEFIpwwDCRdhcg9gfhtxYlgbdBKQ/640?wx_fmt=png&from=appmsg)

  

风险投资家不仅更擅长企业规模化而非创新，更重要的是，对于那些主导整个行业发展的风险投资家而言，即便规模化最终失败，也是一笔丰厚的利润：他们可以利用他人的资金，投资那些看似合理但规模巨大的项目，赚取2%的管理费，无论结果如何，都能让自己暴富。当然，如果投资成功，风险投资家的财富会更加丰厚。但无论结果如何，他们都能稳赚不赔；即使最终失败，仅凭管理费，风险投资家也能赚得盆满钵满。（真正遭受损失的是他们的客户，例如养老基金）。因此，至少在一段时间内，风险投资家可能会继续助长 LLM 热潮。

但为了论证起见，我们假设 Sutskever 和我们其他人是对的，通用人工智能永远不会直接从 LLM 中产生，并且在某种程度上，LLM 已经走到了尽头，我们确实需要新的想法。

那么问题就变成了，机器学习主流花了这么长时间才弄明白我们中的一些人（包括几乎整个神经符号人工智能社区）多年来一直在说的话，这给该领域和社会带来了什么代价？

§

第一个也是最显而易见的答案是钱，我粗略估计（大约）高达一万亿美元，其中大部分都花在了英伟达芯片和巨额薪水上。（扎克伯格显然已经聘请了一些机器学习专家，年薪高达1亿美元）。

根据埃德·齐特龙的计算，“大型科技公司到2030年需要2万亿美元的人工智能收入，否则他们的资本支出就白费了”。如果我和苏茨克维尔对 LLM 局限性的判断是正确的，那么实现2万亿美元目标的唯一途径就是发明新的想法。

如果疯狂的定义是反复做同一件事却期待不同的结果，那么斥资万亿美元进行越来越昂贵的实验，旨在实现通用人工智能，这可能是一种极其妄想的行为。

从第一印象来看，从 OpenAI 到 Google 到 Meta 到 xAI 到 Anthropic 再到几家中国公司，所有的大型科技公司都在不断地重复同样的实验：构建越来越大的 LLM，希望最终实现 AGI。

它从来就没成功过。每一个更大、更昂贵的新模型都能带来可衡量的改进，但收益似乎在递减（这就是苏茨克维尔对卡普兰定律的评价），而且正如苏茨克维尔现在也认识到的那样，这些实验都没有解决幻觉、概括、计划和推理等核心问题。

  

但问题不仅仅在于可能损失一万亿美元甚至更多，还可能对社会其他方面造成相当大的附带损害，包括经济方面和其他方面（例如，LLM 如何削弱了大学教育）。正如罗格·卡玛在最近发表于《大西洋月刊》的一篇文章中所言，“整个美国经济都靠着生产力提升的承诺支撑，而这些承诺似乎还遥遥无期。”

平心而论，没人能确切知道冲击波会波及多远。如果LLM驱动的AI未能达到预期，估值缩水，谁将首当其冲？仅仅是那些将资金委托给风险投资公司的“有限合伙人”，例如养老基金吗？还是后果会更加广泛？银行会不会也像2008年那样陷入流动性危机，最终可能不得不由纳税人出手救助？最糟糕的情况下，AI泡沫破裂的影响可能是巨大的。（消费支出，尤其是那些可能冲击股市的富人消费支出，也可能随之下降，从而引发经济衰退。）

就连白宫也承认对此感到担忧。正如白宫人工智能和加密货币事务主管大卫·萨克斯本周早些时候援引《华尔街日报》的一篇分析文章所说，“人工智能相关投资占GDP增长的一半。如果这种情况发生逆转，将有引发经济衰退的风险。”

引自卡尔玛发表在《大西洋月刊》上的文章：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInezYFgM1zBCYZ9w2Bx3LP3LFMFugQDvA3MRFGBPiaCTyQSNOssefOiaGugssYNhEbgLMxxAAzBkSg/640?wx_fmt=png&from=appmsg)

  

整个东西看起来非常脆弱。

§

坦率地说，全世界都“全力投入”了 LLM 项目，但正如苏茨克维尔的采访所强调的那样，有很多理由让人怀疑 LLM 是否真的能够带来许多人所期望的回报。

令人悲哀的是，大多数原因其实早已为人所知——尽管并未被广泛接受。这一切原本都可以避免。但机器学习界傲慢地排斥了其他声音，甚至排斥了认知科学等其他领域。而我们现在可能都要为此付出代价。

关于这类愚蠢行为，有一句老话说：“在实验室里待六个月，就能省去在图书馆待一个下午的时间”；而我们可能已经浪费了一万亿美元和数年时间，重新发现了认知科学早已知道的事情。

万亿美元或许是一笔巨款，白白浪费了，实在令人痛心。如果爆炸范围更广，损失可能更大。这一切越来越像希腊悲剧的情节，傲慢与权力交织在一起，本可避免，却最终可能导致经济崩溃。