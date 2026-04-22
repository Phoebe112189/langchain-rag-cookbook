---
eid: 5c640b362fc2
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9W4YnMs3iaW6AovA8pFh1QeMCglTh9UdbvTn1ibbqonxqZac1OicFRSWrVw/0?wx_fmt=jpeg)

Qwen3-Next：迈向更极致的训练推理性价比
========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIppQnB9VoaekcKm6bGWu9W3iaMErke6dnsjgdqxTJOjSmcUWaVVDpU7icjx7RBF1woPjT5W7icjiaoUw/640?wx_fmt=png&from=appmsg)

引言

我们认为，Context Length Scaling和Total Parameter Scaling将是未来大模型发展的主要趋势。为了进一步提高模型在长上下文和大规模总参数下的训练和推理效率，我们设计了全新的Qwen3-Next模型结构。相比Qwen3的MoE模型结构，Qwen3-Next进行了以下核心改进：混合注意力机制、高稀疏度的MoE结构、一系列有利于训练稳定的优化措施，以及提升推理效率的多token预测机制。

基于Qwen3-Next的模型结构，我们训练了Qwen3-Next-80B-A3B-Base模型，该模型拥有800亿参数，但在实际使用中仅激活了30亿参数。该Base模型在性能上与Qwen3-32B密集模型相近甚至略优，但其训练成本（GPU小时）仅为Qwen3-32B的十分之一不到，在32k以上上下文下的推理吞吐量则是Qwen3-32B的十倍以上，实现了极致的训练和推理性价比。

基于Qwen3-Next-80B-A3B-Base模型，我们同步开发并发布了Qwen3-Next-80B-A3B-Instruct与Qwen3-Next-80B-A3B-Thinking。我们解决了混合注意力机制与高稀疏度MoE架构在强化学习训练中长期存在的稳定性与效率问题，实现了RL训练效率与最终效果的双重提升。Qwen3-Next-80B-A3B-Instruct与旗舰模型Qwen3-235B-A22B-Instruct-2507表现相当，同时在256K超长上下文处理任务中展现出显著优势。Qwen3-Next-80B-A3B-Thinking在复杂推理任务上表现出色，不仅优于预训练成本更高的Qwen3-30B-A3B-Thinking-2507与Qwen3-32B-Thinking，还在多项基准测试中超越了闭源模型Gemini-2.5-Flash-Thinking，部分关键指标已接近我们的Qwen3-235B-A22B-Thinking-2507。

  

模型结构


--------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WSfcatuboibY3V2Bc3kWm3HiaEN36oUZC4JyvsJLVCIXNtMAuU37jctmg/640?wx_fmt=png&from=appmsg)

*   **混合架构：Gated DeltaNet + Gated Attention**
    

线性注意力打破了标准注意力的二次复杂度限制，使其在处理长上下文时更加高效。然而，我们发现仅使用线性注意力或标准注意力都存在局限性：前者在处理长序列时效率较高，但召回能力较弱；后者计算成本高且不利于推理。通过系统实验，我们发现Gated DeltaNet相比常用的滑动窗口注意力（Sliding Window Attention）和Mamba2，在上下文学习方面表现更佳。在3:1的混合比例下（即75%的层使用Gated DeltaNet，25%的层保留标准注意力），Gated DeltaNet能够持续超越单一架构，实现性能和效率的双重优化。

在保留的标准注意力中，我们进一步引入了多项增强设计：（1）沿用了我们先前工作中的输出门控机制，以缓解注意力中的低秩问题。（2）将单个注意力头的维度从128扩展至256。（3）仅对注意力头前25%的位置维度添加旋转位置编码，以提高长度外推效果。

*   **极致稀疏 MoE：仅激活 3.7% 参数**
    

Qwen3-Next 采用了高稀疏度的 Mixture-of-Experts (MoE) 架构，总参数量达到800亿。每次推理仅激活约30亿参数。实验表明，在使用全局负载均衡后，当激活的专家数量固定时，持续增加专家的总参数量可以稳定降低训练损失。相比Qwen3 MoE的128个总专家和8个路由专家，Qwen3-Next 扩展到了512个总专家，10个路由专家和1个共享专家，从而在不牺牲效果的前提下最大化资源利用率。

*   **训练稳定性友好设计**
    

我们发现，通过引入注意力输出门控机制，可以有效消除注意力池中的极大激活现象，从而确保模型各部分数值的稳定性。在Qwen3中，我们采用了QK-Norm技术，但观察到部分层的norm weight值异常偏高。为了进一步提高模型的稳定性，我们在Qwen3-Next中引入了Zero-Centered RMSNorm，并对norm weight施加了weight decay，以防止权重无限制增长。此外，我们在初始化阶段对MoE路由器的参数进行了归一化处理，确保每个专家在训练初期能够被公平选择，从而减少初始化对实验结果的影响。

*   **Multi-Token Prediction**
    

Qwen3-Next 引入了原生的 Multi-Token Prediction (MTP) 机制，不仅获得了高接受率的 Speculative Decoding 模块，还提升了主干模型的整体性能。此外，Qwen3-Next 还特别优化了 MTP 的多步推理能力，通过训练和推理的一致性，进一步提高了实际应用中 Speculative Decoding 的接受率。

预训练

  



------------

*   **训练效率及推理效率**
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WHN7h1RyWOnwl1ibEu9TEGk7DSJribv7sxAmFHxBF9ibM4f3tcbosojjVQ/640?wx_fmt=png&from=appmsg)

Qwen3-Next 使用的是 Qwen3 36T 预训练语料的一个均匀采样子集，包含 15T tokens。其训练所消耗的 GPU 时间不到 Qwen3-30A-3B 的 80%，而与 Qwen3-32B 相比，仅需 9.3% 的 GPU 计算资源，即可实现更优的模型性能，展现出极高的训练效率和性价比。得益于创新的混合模型架构，Qwen3-Next 在推理效率方面表现出显著优势。在预填充阶段，Qwen3-Next-80B-A3B 在 4k tokens 的上下文长度下，吞吐量接近 Qwen3-32B 的七倍；当上下文长度超过 32k 时，吞吐量提升更是达到十倍以上。在解码阶段，该模型同样表现出色——在 4k 上下文下实现近四倍的吞吐提升，而在超过 32k 的长上下文场景中，仍能保持十倍以上的吞吐优势。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WwznAOXmicfB5KPEiaRUneumjMSPKxM9Z1P1SqWGibVIbSEibMBcwnACib0Q/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WP4hXicXs9YIyW3Uhy5O7iapKxlaSjiaKcuxuDvuMhNRYY7LqC6ibGq42rQ/640?wx_fmt=jpeg&from=appmsg)

*   **Base模型表现**
    

Qwen3-Next-80B-A3B-Base 模型仅使用了 Qwen3-32B-Base 十分之一的 Non-Embedding 激活参数，在大多数基准测试中已经超越了 Qwen3-32B-Base，并且显著优于 Qwen3-30B-A3B，展现了卓越的模型效率和性能优势。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9Wxia5x65eZsNU7rgYeoAZk5n3QspRQ2tHcaYuq8hh23OJKDjJMq3diaoQ/640?wx_fmt=jpeg&from=appmsg)

  

后训练

  



----------------

*   **Instruct模型表现**
    

Qwen3-Next-80B-A3B-Instruct 在性能上显著优于 Qwen3-30B-A3B-Instruct-2507 和 Qwen3-32B-Non-thinking，并且其表现接近于 Qwen3-235B-A22B-Instruct-2507。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WIiciadtaviccTXsGZYIzrU0rKZQqmjBGrGmvsl5GqVrSLynDOLvqRSocg/640?wx_fmt=jpeg&from=appmsg)

在RULER评估中，Qwen3-Next-80B-A3B-Instruct 在所有长度上的表现均优于具有相同层数但注意力层更多的Qwen3-30B-A3B-Instruct-2507。甚至在256k范围内的测试中，它也超过了层数更多的Qwen3-235B-A22B-Instruct-2507。这表明，Gated DeltaNet与Gated Attention的混合模型在处理长文本时具有显著优势。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WHa0kmgJEU8LI5Flru5s3GgBLiajuuYdOuDaGIByV6sGryBG4ibyPQyiaQ/640?wx_fmt=jpeg&from=appmsg)

*   **Thinking模型表现**
    

Qwen3-Next-80B-A3B-Thinking 在性能上优于预训练成本更高的 Qwen3-30B-A3B-Thinking-2507 和 Qwen3-32B-Thinking 模型，同时在某些方面也超过了闭源模型 Gemini-2.5-Flash-Thinking，并在部分指标上接近了我们的旗舰模型 Qwen3-235B-A22B-Thinking-2507。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WX7o4L5oudTib7Z7NJjjPonkMB1UzOialapEhT4Em4ZaibshGCdHsTbKyA/640?wx_fmt=jpeg&from=appmsg)

qwen.ai