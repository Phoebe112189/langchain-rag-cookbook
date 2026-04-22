---
eid: 3b2131afa184
is_stale: false
matched_chains:
- breakthrough:architecture:新架构
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYl0EhI9fX0nVLpCxJy4ekiaRLHoy6TCLic0sQQcsFZvZvuaBJlwwnWUibA/0?wx_fmt=jpeg)

分层建模
====

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYt8DtjYx57FHyrbIzq4xZolgos7NPmBC0ia5TTFgZIGrfDRbFAp1ekWA/640?wx_fmt=png&from=appmsg)

当今使用的最佳 AI 架构平等对待所有输入。它们使用相同的计算量来处理每个输入，而无需明确地将相关输入分组到更高级别的概念中。虽然这些架构在各个领域取得了令人瞩目的成果，但这种缺乏层次结构的架构也存在一些根本性的局限性。

*   模型很难从高分辨率的原始数据中学习，需要将输入预处理成有意义的标记才能获得强大的性能。
    
*   使用手工制作的预处理步骤（例如标记化）可能会导致模型因输入数据的微小扰动而意外失败。
    
*   模型将计算浪费在易于预测且不具信息量的标记上。
    

更重要的是，信息从根本上来说是分层的。在语言中，思想被划分为字符、单词、句子和段落；在图像中，像素被划分为边缘、形状和对象；在音频中，原始波形被分组为音素、句子和对话轮次。作为人类，我们消费原始信息，并以有意义的方式对其进行分组，这使我们能够在不同的抽象层次（从低级单元到高级思想）上进行推理和建立联系。这是智能的核心。我们相信，分层模型将解决当今架构的一些根本限制和不足。

![H-Net 的架构概述。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYL3v60Ng8F3gN3F397JE8Z9bWpe1Q7JkKNM7P35a9wTGAZBCb5vcTJw/640?wx_fmt=png&from=appmsg)

我们很高兴地宣布我们在分层网络 (H-Nets)方面的最新研究合作，这是一种从原始数据原生建模层次结构的新架构。H-Net 架构的核心是一种动态分块机制，它可以学习将原始数据分割并压缩为有意义的概念以进行建模。它包含三个组件：编码器网络、主网络和解码器网络。编码器网络的核心是一个路由模块，它使用相似度得分来预测应该分组并压缩以供主网络使用的有意义的块组。主网络可以是任何序列到序列模型，并负责对这些更高级别块进行下一个标记预测。最后，解码器网络学习将块解码回原始数据，并使用平滑模块来稳定学习。

![在整个训练过程中验证 BPB。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFDNOIKAlkPsIW2BNb5fCYNt6JWydRGibVP9b0nTujUzHFU2hEderxhm88TUJ8yZTFOl9UQ0nIXicw/640?wx_fmt=png&from=appmsg)

H-Net 在语言建模方面展示了三个重要成果：

*   与最先进的采用 BPE 标记化的 Transformer 相比，H-Net 的数据扩展性更佳，并且能够直接从原始字节中学习。这种扩展性的提升在缺乏自然标记边界的领域（例如中文、代码和 DNA）尤为明显。
    
*   H-Nets 可以堆叠在一起，从更深的层次结构中学习，从而进一步提高性能。
    
*   H-Nets 对于输入数据（如套管）中的小扰动具有更强的鲁棒性，为创建更强大且符合人类推理的模型提供了途径。
    
      
    

我们对这项研究的投入，是我们构建下一代人工智能模型的宏伟计划的一部分。这些模型应具备多模态性、高效率，并能进行长远推理和改进。状态空间模型代表了我们的第一个研究进展，它使状态模型能够在长上下文中压缩信息。我们相信，H-Nets 和分层建模是解决人工智能基本挑战的关键下一步：

*   多模态理解与生成：多模态建模的一个关键挑战是融合多种数据流。这在当今是一个难题，因为不同模态的标记率不同。例如，语言被标记成子词，而音频被标记成原始波形或下采样编解码器。这使得它们难以联合建模。像 H-Net 这样的分层模型提供了一种在更高抽象层次上融合这些多模态数据流的有效途径，从而实现更好的跨模态迁移、推理和理解。
    
*   长上下文推理： H-Nets 通过将信息分块为更高抽象层次的语义单元，从而实现长上下文推理。这种压缩使模型更容易理解和推理海量输入，尤其是在层级越来越深的情况下。分层架构将使模型能够从原始数据中理解其环境，并在适当的抽象层次上进行长远推理。
    
*   高效的训练和推理：如今的架构对每个 token 使用的计算量相同，即使某些 token 的信息量较小且比其他 token 更容易预测。推理时间优化（例如推测解码）利用了这一特性，可以加快对更容易预测的 token 的计算速度。H-Net 通过将更易于预测的 token 用轻量级编码器和解码器模块处理，将这一特性直接内置到架构中。
    
      
    

更多信息，请阅读我们在arXiv上的完整预印本（https://arxiv.org/abs/2507.07955）。我们还在HuggingFace上发布了 H-Net 2-stage XL、H-Net 1-stage XL 和 H-Net 1-stage L 的检查点（https://huggingface.co/collections/cartesia-ai/h-net-68705c475721fba56ca09cd7）。 

  

Albert Gu，Brandon Wang