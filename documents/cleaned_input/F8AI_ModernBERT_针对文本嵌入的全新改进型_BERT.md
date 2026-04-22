---
eid: d4b58d825a28
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5xtSV22EQeLt9icMSmuK7Wertt9IwThRKBeRZibot84t3h30qLmPPHx8g/0?wx_fmt=jpeg)

ModernBERT：针对文本嵌入的全新改进型 BERT
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5lnicdIRibnKtialVRQ10eibjgGMVAzNl4uH0UyX7S0nicdiaaTdr6wBVKfDQ/640?wx_fmt=jpeg&from=appmsg)

照片由Bradyn Trollip在Unsplash上拍摄

在整个 GenAI 革命中，有一件事一直让我很好奇，为什么没有人想到改进 BERT，这是几乎每个人都在某个时间点使用过的最重要的文本嵌入模型。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5X0orgvIzAmtXYN8W2aMiap7M4UaXzazqjrTfKDeIr9gc5cmMd7kQDuw/640?wx_fmt=png&from=appmsg)

https://youtu.be/d1ubgL6YkzE

最后，备受期待的 BERT 进化版本 ModernBERT 已经发布，并且看起来和以往一样强大。

> ModernBERT 是一个尖端的**仅编码器模型**系列，其各个方面的性能都远远优于上一代编码器。
> 
> 它支持**8192的扩展序列长度**（一般编码器为512），增强下游任务性能，并以更高的速度运行。
> 
> 该模型**旨在无缝替代任何类似 BERT**的架构
> 
> 它有**两种配置**：一个具有 1.39 亿个参数的基本模型和一个具有 3.95 亿个参数的大型模型。

  

指标和绩效
=====

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5fTVDOicw0D4OAn2NUyn8w3Dkf99oFxyfBlbT1dNfvH0Radb2z1Rw59A/640?wx_fmt=png&from=appmsg)

ModernBERT 凭借其在各种任务和基准上的优异表现，成为 BERT 系列中同类最佳的模型，如下表所示：

1.  **信息检索（IR）性能**：

> **BEIR（DPR）**：ModernBERT 在 Base（41.6）和 Large（44.0）类别中均获得最高分，表现优于其他基于 BERT 的模型，如 GTE-en-MLM 和 RoBERTa。
> 
> **MLDR\_OOD 和 MLDR\_ID**：ModernBERT 在处理信息检索的分布外 (OOD) 和分布内 (ID) 数据集方面表现出色。其大型模型得分尤其令人印象深刻，分别为 48.6（MLDR\_OOD）和 52.4（MLDR\_ID），表明其稳健性和适应性。

**2.自然语言理解（NLU）**：

> 在 GLUE 基准测试中，ModernBERT 取得了顶级成绩：88.5（Base）和 90.4（Large）。这些分数高于 RoBERTa 和 GTE-en-MLM 等竞争对手，展现了其掌握复杂语言语义的能力。

**3.代码理解任务**：

> ModernBERT 在 CSN 和 SQA 等编程相关基准测试中表现出色。其 Base 模型以 56.4（CSN）和 73.6（SQA）领先，而 Large 模型则分别达到 59.5 和 83.9。这凸显了其适用于与代码相关的任务。

**4\. 持续的最佳表现**：

> 在所有测试领域（IR、NLU 和代码）中，ModernBERT 始终名列前茅。这凸显了其多功能性和尖端技术。

总结一下这些指标，
---------

ModernBERT 为仅使用编码器的模型树立了新标杆，兼具速度、效率和多功能性。它在 GLUE 基准测试中的表现优于 DeBERTaV3，同时只占用一小部分内存，并且在混合长度输入中速度最高可提高 4 倍。ModernBERT 具有无与伦比的 8,192 个 token 上下文长度，在检索和 RAG 管道等长上下文任务中表现出色，优于 GTE-en-MLM 等专用模型。它还彻底改变了代码检索，在 SQA 数据集上得分超过 80，并支持 AI 驱动的 IDE 和企业范围的代码索引等应用程序。ModernBERT 在检索、NLU 和代码任务中的表现使其成为各种 NLP 应用程序的游戏规则改变者。

  

ModernBERT 为什么被称为 Modern？
=========================

ModernBERT 打破了编码器模型的长期停滞状态，赢得了“现代”称号。自 2018 年 BERT 发布以来，编码器模型只取得了零星的改进——某些领域的更好性能往往是以效率或多功能性为代价的。与前辈不同，ModernBERT 实现了平衡的、全方位的进步（“帕累托改进”），没有任何权衡。通过应用从解码器模型和大型语言模型中吸取的工程经验，ModernBERT 为编码器带来了同样的持续、平衡的进步，使其成为该领域的真正飞跃。

ModernBERT 与 BERT 有何不同？
=======================

虽然解释所有内容会使这篇博客非常冗长，但我会尝试总结一下，因为已经做了很多更改：

*   **Transformers 架构的更新**：ModernBERT 通过旋转位置嵌入和 GeGLU 层等升级改进了 Transformer 架构，提高了效率、可扩展性和训练稳定性。
*   **使用 Flash Attention 实现更快的处理**：通过利用 Flash Attention 2 和交替注意和取消填充等高效技术，ModernBERT 可确保更快的处理速度，同时保持对实际应用的实用性。

*   **全局和局部注意力**：ModernBERT 在局部和全局注意力之间交替，平衡计算效率和上下文理解，实现更快的长序列处理。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB51L3icv9H6t8TOEUvMKzmib2baeaWunDXCO24j6Dm4Aw35icHgkCYAHibZw/640?wx_fmt=png&from=appmsg)

https://huggingface.co/blog/modernbert

*   **取消填充和序列打包**：ModernBERT 通过取消填充和序列打包消除了计算浪费，简化了批处理，显著提高了速度。**在取消填充时**，我们不会保留这些填充标记，而是将它们全部删除，并将它们连接成批大小为 1 的小批，从而避免所有不必要的计算。
*   **关注硬件**：ModernBERT 针对常见的 GPU 进行了优化，精心调整了层尺寸和深度，平衡了性能和跨设备兼容性。
*   **训练**：ModernBERT 采用三阶段方法对多样化数据（文本、代码和科学文章）进行训练，确保跨任务的广泛能力，包括长上下文处理。
*   **过程**：通过简化目标、提高掩蔽率和提供中间检查点，ModernBERT 提高了训练效率并支持进一步的研究。
*   **其他一些技巧**：ModernBERT 使用批量大小预热和创新的权重初始化来加速训练，从而提高早期学习和可扩展性。

如何使用ModernBERT？
===============

非常简单，只需按照代码片段操作即可

!pip install flash-attn git+https://github.com/huggingface/transformers.git  
  
from transformers import AutoTokenizer, AutoModelForMaskedLM  
  
model\_id = "answerdotai/ModernBERT-base"  
tokenizer = AutoTokenizer.from\_pretrained(model\_id)  
model = AutoModelForMaskedLM.from\_pretrained(model\_id)  
  
text = "The capital of France is \[MASK\]."  
inputs = tokenizer(text, return\_tensors="pt")  
outputs = model(\*\*inputs)  
  
\# To get predictions for the mask:  
masked\_index = inputs\["input\_ids"\]\[0\].tolist().index(tokenizer.mask\_token\_id)  
predicted\_token\_id = outputs.logits\[0, masked\_index\].argmax(axis=-1)  
predicted\_token = tokenizer.decode(predicted\_token\_id)  
print("Predicted token:", predicted\_token)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDs8ddiblgSBRIrLWuuMJB5YOnDIREEictP251iaibICkXjxiaHfCYYo1nibyOvkhWAIlCBX2maric8Unxw/640?wx_fmt=png&from=appmsg)

简单来说，ModernBERT 是原始 BERT 的升级版，速度更快、更智能、更高效。它可以处理更长的文本，在各种任务中表现更佳，并且更易于与现代硬件配合使用。无论您是分析文本、搜索信息还是处理代码，ModernBERT 都能胜任，为 AI 文本模型树立了新标准。