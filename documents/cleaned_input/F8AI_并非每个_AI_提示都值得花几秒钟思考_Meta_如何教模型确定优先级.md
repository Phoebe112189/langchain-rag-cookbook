---
eid: 5d9560260aa2
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah2DDhCB4VOBiasaOgLFfNtZlKPMBZy76x8FVfWwjfWRG11DEZ3XQo2yw/0?wx_fmt=jpeg)

并非每个 AI 提示都值得花几秒钟思考：Meta 如何教模型确定优先级
===================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahOuVu7yGAS0UXB87uz6AJbqVNK8lZ2AiaZb9ZZCwfXMUS7icAHktJ14NQ/640?wx_fmt=png&from=appmsg)

OpenAI o1和DeepSeek-R1等推理模型有一个问题：它们会想得太多。问它们一个简单的问题，比如“1+1 等于多少？”它们会思考几秒钟后再回答。

理想情况下，像人类一样，人工智能模型应该能够分辨何时直接回答问题，何时在回答之前花费额外的时间和资源进行推理。Meta AI和伊利诺伊大学芝加哥分校的研究人员提出了一项新技术，训练模型根据查询的难度分配推理预算。这可以加快响应速度、降低成本并更好地分配计算资源。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahjVehFqQp8dyj17s3vpHAJtlFUJYenCXiaomWSBvRu8NVBQ5pX5icgfgA/640?wx_fmt=png&from=appmsg)

DeepSeek 解决 1+1

代价高昂的推理
-------

大型语言模型 (LLM) 可以提高其在推理问题上的表现，因为它们可以生成更长的推理链，通常称为“思维链” (CoT)。CoT 的成功催生了一系列推理时间扩展技术，这些技术促使模型对问题进行更长时间的“思考”，生成和审查多个答案并选择最佳答案。

推理模型中使用的主要方法之一是生成多个答案，然后选择出现频率最高的答案，也称为“多数表决”（MV）。这种方法的问题在于，模型采取统一的行为，将每个提示都视为一个困难的推理问题，并花费不必要的资源来生成多个答案。

智能推理
----

新论文提出了一系列训练技术，使推理模型的响应效率更高。第一步是“顺序投票”（SV），其中一旦答案出现一定次数，模型就会中止推理过程。例如，提示模型生成最多八个答案，并选择出现至少三次的答案。如果给模型上述简单查询，前三个答案可能会相似，这将触发提前停止，从而节省时间和计算资源。

他们的实验表明，在生成相同数量的答案时，SV 在数学竞赛问题中的表现优于经典 MV。然而，SV 需要额外的指令和标记生成，这使得它在标记与准确率的比率方面与 MV 不相上下。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah2IibZCTDepbDjIicShcmtkpAft23C8FHJxuFPp2Q9HSCAUBYoQWXUSgg/640?wx_fmt=png&from=appmsg)

SV 在响应数量上优于 MV，但在标记数量上与 MV 相当（来源：arXiv）

  

第二种技术是“自适应顺序投票”（ASV），它通过提示模型检查问题并仅在问题困难时生成多个答案来改进 SV。对于简单的问题（例如 1+1 提示），模型只需生成一个答案而无需经过投票过程。这使得模型在处理简单和复杂问题时效率更高。 

强化学习
----

虽然 SV 和 ASV 都可以提高模型的效率，但它们需要大量手工标记的数据。为了缓解这个问题，研究人员提出了“推理预算约束策略优化”（IBPO），这是一种强化学习算法，可以教会模型根据查询的难度调整推理轨迹的长度。

IBPO 旨在让 LLM 在推理预算约束内优化响应。RL 算法通过不断生成 ASV 轨迹、评估响应并选择提供正确答案和最佳推理预算的结果，使模型能够超越通过手动标记数据进行训练所获得的收益。

他们的实验表明，IBPO 改善了帕累托前沿，这意味着对于固定的推理预算，在 IBPO 上训练的模型优于其他基线。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahv7icLhGwQFOXnlvssGMsINUS0RI0eicWyyMYlNuYbh2gVuO9anyUMFow/640?wx_fmt=png&from=appmsg)

IBPO（绿色圆圈）在帕累托前沿的表现优于其他基线（来源：arXiv）

  

这一发现的背景是，研究人员警告称，当前的人工智能模型正在遭遇瓶颈。各公司正在努力寻找高质量的训练数据，并正在探索改进模型的替代方法。

一个有前途的解决方案是强化学习，其中模型被赋予一个目标并允许它自己找到解决方案，而不是监督微调（SFT），其中模型在手动标记的示例上进行训练。

令人惊讶的是，该模型经常能找到人类没有想到的解决方案。这一公式似乎对 DeepSeek-R1 非常有效，它挑战了美国 AI 实验室的主导地位。

研究人员指出，“基于提示和基于 SFT 的方法在绝对改进和效率方面都存在困难，这支持了这样的推测：单靠 SFT 无法实现自我纠正能力。同时进行的研究也部分支持了这一观察结果，这表明这种自我纠正行为是在 RL 过程中自动出现的，而不是通过提示或 SFT 手动创建的。”