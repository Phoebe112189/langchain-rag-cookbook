---
eid: e90b90846124
is_stale: false
matched_chains:
- core:NVIDIA
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJtupFgnAtF7SztwScljIickfXnc9iaWTFeKFblJwiczLnmicSCnYYb3CuOQgVXqt9Gia8hNib9NiaZrSIDQ/0?wx_fmt=jpeg)

NVIDIA Hymba：最好的小型 LLM？
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

基于Mamba x Attention混合机制，性能优于Llama3.2、SmolLM
-------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJtupFgnAtF7SztwScljIickpJhdQ9gbicJZOrsfG6pdmXz6tic3l6riaqoNfnEnIfmLHyII6O5Oickqzw/640?wx_fmt=jpeg&from=appmsg)

照片由Aditya Vyas在Unsplash上拍摄

NVIDIA 强势回归，这次他们推出了一种基于混合架构的 LLM，同时使用了 Transformers 和 Mamba。从结果来看，该模型的表现优于大多数小型 LLM，包括 Llama3.2 3B 和 HuggingFace 的 SmolLM。

退一步来说

> 通常，LLM 基于两种最流行的架构，即 Transformers 或 Mamba
> 
> Transformers 使用自注意力的思想，而 Mamba 使用状态空间模型。
> 
> Mamba 是一种相对较新的架构，与 Transformers 相比，它似乎更节省内存、速度更快，能够产生与 Attention 机制类似的结果

**什么是 NVIDIA Hymba？**
=====================

*   NVIDIA Hymba 是一种用于小型语言模型的新型架构，它结合了注意力机制和状态空间模型 (SSM) 的优势，即 Attention 和 Mamba
    
*   这种混合方法允许并行信息处理，增强记忆回忆和上下文总结能力。
    
*   Hymba 将在高分辨率召回方面表现出色的注意力头与在同一层内提供高效上下文处理的 SSM 头集成，从而提高了模型在各种任务中的灵活性和性能。
    

**模型架构**
========

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJtupFgnAtF7SztwScljIickhtCjltjTibhUQ13VXR3fE4GsK5JO4rks99j0pxq8Nt67VDHodrWx4oQ/640?wx_fmt=png&from=appmsg)

https://huggingface.co/nvidia/Hymba-1.5B-Base

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJtupFgnAtF7SztwScljIickNRoS6IMd58ZKHskzuWpKw5JRZYchbibR2yibqkltPSkUJ1picAT6xIORg/640?wx_fmt=png&from=appmsg)

https://huggingface.co/nvidia/Hymba-1.5B-Base

结合注意力机制和 SSM 头
--------------

*   注意力头：它们就像聚光灯，聚焦于输入数据的特定部分，帮助模型清楚地记住重要的细节。
    
*   SSM 主管：可以将其视为一种随着时间推移总结或浓缩信息的方式，类似于我们可能会忘记不太重要的细节，同时保留故事的精髓。
    

通过将这两种类型的头部融合在一个层中，Hymba 可以更有效地处理信息。它可以快速回忆起具体细节，同时还能有效地总结更广泛的背景，从而使其能够同时处理不同类型的信息。

Token简介
-------

Hymba 使用称为元标记的特殊标记，这些标记添加在输入序列的开头。这些标记有助于在输入处理的整个过程中存储和管理重要信息。它们就像一种记忆辅助工具，确保模型专注于重要的事情，而不会被太多细节所淹没。

跨层共享，提升效率
---------

此外，Hymba 还集成了允许其在模型的不同层之间共享内存和注意力的技术。这意味着它可以在处理新数据时访问来自较早层的相关信息，从而提高内存使用率和计算效率。

**性能和指标**
=========

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJtupFgnAtF7SztwScljIickXRFwXAMMUbQZhHKUI5jq1K5o231xxpUxGC95MAcV1sYFotZAqR7fIA/640?wx_fmt=png&from=appmsg)

https://huggingface.co/nvidia/Hymba-1.5B-Base

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJtupFgnAtF7SztwScljIickQu7W1ES0jAE4OGW3KOwNHxxTwxDjKcicqibq2vSPrzOtraArWzGSZD4A/640?wx_fmt=png&from=appmsg)

https://huggingface.co/nvidia/Hymba-1.5B-Base

*   Token吞吐量（Tokens/sec）：  
    Hymba 达到了664 token/秒，明显高于大多数模型，包括 LLaMA-3.2-3B（191 token/秒）和 Qwen2.5（469 token/秒）。这表明 Hymba 处理数据的速度更快，这对于实时或高需求任务来说是一项必不可少的功能。
    
*   缓存效率：  
    Hymba 仅使用79 MB的缓存，与其他模型（如 Phi-1.5（ 1573 MB）和 SmolLM（1573 MB ））相比要小得多。这使其在内存使用方面非常高效，特别适合在资源有限的设备上部署。
    
*   任务表现：
    

> ARC-E（0 次测试）： Hymba 得分为76.94，是本次基准测试中最好的表现之一，略低于 SmolLM2（77.78）。
> 
> PIQA（0 次测试）：得分为77.31，优于所有其他模型，包括 Llama-3.2–3B（76.66）和 SmolLM2（77.09）。
> 
> 所有任务的平均分数： Hymba 的平均分为61.06，领先于 AMD-OLMo（59.51）和 LLaMA-3.2–3B（59.74）等其他产品。

*   平衡的权衡：  
    尽管参数数量相对较高（1.5B），Hymba 仍保持了令人印象深刻的吞吐量、低缓存使用率和卓越的任务准确性，使其成为一个针对效率和性能进行优化的平衡模型。
    

**如何使用 Hymba？**
===============

HuggingFace 就是你要找的地方。只需按照模型页面上的代码操作，就可以了。模型权重将于明天（11 月 23 日）发布

  

https://huggingface.co/nvidia/Hymba-1.5B-Base
---------------------------------------------

总而言之，这是一个激动人心的时代，我们每天都在见证一些疯狂的创新，这是活着的数据科学家的时代。Hymba 现在引领着小型 LLM 的潮流，它可能会成为真正的游戏规则改变者，并可能颠覆边缘 AI 和移动 LLM 领域