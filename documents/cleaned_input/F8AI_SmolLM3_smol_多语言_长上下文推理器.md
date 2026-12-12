---
eid: d2c028364e07
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibNiaBLbHUBl0XN7NAUbIGS5iawX3rRV7e1h1uMoNh4fPfJnNTvUkzSd3Q/0?wx_fmt=jpeg)

SmolLM3：smol，多语言，长上下文推理器
========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

随着用户寻求能够高效部署的强大模型，小型语言模型变得越来越重要。社区已经开发出一系列功能强大的小型模型，每个模型都突破了这种规模的极限。借助 SmolLM3，我们很高兴能够贡献一个全新的、具有竞争力的、完全开放的 3B 模型：

*   基础模型：https://hf.co/HuggingFaceTB/SmolLM3-3B-Base
    
*   指导和推理模型：https://hf.co/HuggingFaceTB/SmolLM3-3B
    
      
    

SmolLM3 的效率达到了最佳平衡点。我们的 3B 模型优于 Llama-3.2-3B 和 Qwen2.5-3B，同时与规模更大的 4B 模型（Qwen3 和 Gemma3）保持竞争力。除了性能数据之外，我们还将分享如何使用公共数据集和训练框架构建该模型。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibvhpP0AHPQJ8icpqjf9LcyQJzptgiaBwEtDOaGxksaGt4Aib3zJicEPibL0Q/640?wx_fmt=png&from=appmsg)

模型概要：

*   3B 模型在 11T 令牌上进行训练，在 3B 规模上达到 SoTA，可与 4B 模型相媲美
    
*   指导具有双模式推理的模型，支持think/no\_think模式
    
*   支持6 种语言：英语、法语、西班牙语、德语、意大利语和葡萄牙语
    
*   使用 NoPE 和 YaRN 时，长上下文可达 128k
    
      
    

完整方案：我们将发布 SmolLM3 及其工程蓝图。它包含架构细节、精确的数据混合，展示了我们如何通过三阶段预训练方法逐步提升跨领域性能，以及构建混合推理模型的方法。通常，实现这些结果需要数月的逆向工程。因此，我们提供的是完整的方法论。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibOVwbftRZ8tvQWDbSvgNFJbWnbrSbfeVS9pJ6iaWkBIibtzHNswCeQuIA/640?wx_fmt=png&from=appmsg)

无论您是构建自己的模型还是想了解推动这种规模性能的因素，此蓝图都展示了具有竞争力的 3B 性能背后的工程故事。

让我们看一下预训练阶段。

预训练

SmolLM3 与其前代产品相比，在架构和数据组合方面都进行了改进。我们先来看看它的架构和训练配置！

架构和培训细节

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibqsvvNORbM3bRmdlnwiaB1lSXgobY40E9WApKiaQpaHxWqeXfVavBrxWA/640?wx_fmt=png&from=appmsg)

SmolLM3 遵循与 SmolLM2 类似的具有绑定嵌入的变压器解码器架构，在 Llama 架构的基础上进行了一些关键修改，以提高效率和长上下文性能。

分组查询注意力机制 (GQA)：我们用包含 4 个组的分组查询注意力机制取代了多头注意力机制。我们对一个使用FineWeb-Edu（https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu）提供的 1000 亿个 token 训练的 3B 模型进行了测试，结果表明 GQA 的性能堪比多头注意力机制，同时显著降低了推理过程中的键值缓存大小。

NoPE：我们实现了“从RoPE 到 NoRoPE 再到 NoRoPE：一种新的混合注意力策略”（Yang 等人，2025）中的 NoPE（https://huggingface.co/papers/2501.18795），并选择性地从每 4 层移除旋转位置嵌入。这种方法在不影响短上下文能力的情况下提升了长上下文性能，这一点已由我们的消融实验证实。

文档内掩蔽：在训练过程中，我们使用注意力掩蔽来确保同一训练序列中不同文档的标记不会互相干扰。与 Llama 3 类似，这有助于更快、更稳定地进行长上下文训练，同时保持短上下文性能。

训练稳定性：遵循 OLMo 2，我们从嵌入层中移除了权重衰减，以提高训练稳定性。这一修改有助于提高训练动态的稳定性，嵌入范数在训练过程中自然稳定在更健康的值，而不会影响我们消融模型的整体性能。

所有这些变化都通过使用相同的 3B 架构（该架构在 FineWeb-Edu 的 100B 个令牌上进行训练）进行了验证，确保每次修改都能提高性能或保持性能，同时提供其他好处。

训练配置：我们使用全局批次大小为 2.36M 个标记，序列长度为 4096，学习率为 2e-4，并使用 AdamW 优化器（beta1：0.9，beta2：0.95），权重衰减为 0.1，梯度裁剪为 1。我们使用 WSD（Warmup-Stable-Decay）调度程序，包含 2000 个预热步骤，并在最后 10% 的训练步骤中线性衰减至 0。我们使用nanotron框架（https://github.com/huggingface/nanotron）进行训练，使用datatrove（https://github.com/huggingface/datatrove）进行数据处理，并使用lighteval（https://github.com/huggingface/lighteval）进行评估。该模型在 384 块 H100 GPU 上训练了 24 天。您可以在下图中看到分布式训练设置。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibogFr9pzXYYSLSwXU5EJk1HgbcNLIuCqDleREKyknibyGUsfmHzzsWPw/640?wx_fmt=png&from=appmsg)

除了架构上的改进外，我们还对训练方案进行了改进。让我们仔细看看。

数据混合和训练阶段

遵循 SmolLM2 的多阶段方法，我们采用三阶段训练策略，在 11.2T 的 token 上训练 SmolLM3，该策略混合了网络、数学和代码数据，并不断调整比例。我们对使用 50B 到 100B 的 token 训练的 3B 模型进行了广泛的消融测试，以确定数据混合和比例。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibVjkPuRhyiaO1wXOZLwXCtbiaicgiccLBUfUTeftPENQcHXD3oaoBxFpzMg/640?wx_fmt=png&from=appmsg)

预训练包括以下阶段，如上图所示：

*   阶段 1：稳定阶段（0T → 8T 令牌）此基础阶段通过我们的核心数据集混合建立了强大的通用功能：  
    

*   Web：85%（12% 多语言）- FineWeb-Edu、DCLM、FineWeb2 和 FineWeb2-HQ  
    
*   代码：12% - Stack v2（16 种编程语言）、StarCoder2 拉取请求、Jupyter 和 Kaggle 笔记本、GitHub 问题和 StackExchange。  
    
*   数学：3% - FineMath3+ 和 InfiWebMath3+
    
      
    

*   第 2 阶段：稳定阶段（8T → 10T 令牌）我们引入更高质量的数学和代码数据集，同时保持良好的网络覆盖率：  
    

*   网络：75%（12% 多语言）  
    
*   代码：15% - 添加 Stack-Edu  
    
*   数学：10% - 介绍 FineMath4+、InfiWebMath4+ 和 MegaMath（包括 Qwen Q&A、Pro 合成重写和文本代码交错块）
    
      
    

*   第三阶段：衰减阶段（10T → 11.1T 令牌）最后阶段进一步对数学和代码数据进行上采样
    

*   网络：63%（12% 多语言）  
    
*   代码：24%——高质量代码数据的上采样  
    
*   数学：13% - 对数学数据进行上采样并引入指令和推理数据集，例如 OpenMathReasoning
    
      
    

通过这些阶段和混合，我们的基础模型取得了非常有竞争力的性能。更多信息请参阅评估部分。带有精确数据权重的 Nanotron 训练配置可在此处找到。我们还将分享我们的训练日志以及中间检查点。

在主要的预训练之后，我们在中期训练阶段改进了模型，以实现长期背景和推理。

训练中期

我们将长上下文自适应和推理自适应称为“中期训练”。它们比主要的预训练要短得多，但仍具有一定的通用性，旨在改进这两个领域的模型。我们先来看看长上下文训练。

长上下文扩展

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibfkvxdibusoBq4vIztEibPyu1Du5rE4XUuaBRibqTrd1oRhrURpicmzfia2Q/640?wx_fmt=png&from=appmsg)

在主要的预训练之后，我们又使用 1000 亿个 token 训练了 SmolLM3，以扩展其上下文长度。我们分两个阶段依次扩展上下文窗口，每个阶段扩展 500 亿个 token：首先，将上下文从 4k 过渡到 32k，并将 RoPE θ 值增加到 1.5M；然后，将上下文从 32k 过渡到 64k，并将 RoPE θ 值增加到 5M。这两个阶段都对数学、代码和推理数据进行了上采样。在消融过程中，我们发现，对特定的长上下文数据（例如代码库、书籍和长网页，超出了我们混合数据中自然较长的样本）进行上采样，并不能进一步提升 RULER 和 HELMET 基准测试的性能。使用 NoPE 并使用更长序列和更高 RoPE θ 值的衰减混合数据进行训练，足以在高达 64k 的长上下文中实现具有竞争力的性能。

遵循 Qwen2.5 的规范，我们使用 YARN 进行上下文长度的扩展。在推理过程中，模型最多可以处理 128k 的上下文（比 64k 的训练长度高出 2 倍）。

推理训练中期

在扩展模型的上下文长度后，我们在训练中期对其进行了训练，以融入推理能力。训练中期与训练前和训练后阶段的主要区别在于，我们瞄准的是通用能力，而非专注于特定领域。在我们的案例中，我们希望训练模型进行推理，而不是针对特定领域（例如数学或计算机代码）。

我们的训练中期数据集包含 350 亿个 token，这些 token 来自 Open Thought 的 OpenThoughts3-1.2M （https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M） ，以及 NVIDIA 的 Llama-Nemotron-Post-Training-Dataset-v1.1（https://huggingface.co/datasets/nvidia/Llama-Nemotron-Post-Training-Dataset）数据集的一个子集 ，其中包含 R1 版本的推理轨迹。我们使用 ChatML 聊天模板和 包装器打包（https://huggingface.co/docs/trl/main/en/reducing\_memory\_usage#packing）， 以避免给模型提供过多的结构。我们对模型进行了 4 个 epoch（约 1400 亿个 token）的训练，并使用检查点进行后续的 SFT 阶段。

训练后

DeepSeek R1（https://arxiv.org/abs/2501.12948）和Qwen3（https://arxiv.org/abs/2505.09388）等推理模型的发布，展现了模型能够进行显式推理时所能展现的强大能力。然而，社区仍然缺乏完全开放的公共数据集，无法构建支持推理和非推理模式的双重指令模型。大多数现有方法涉及复杂的强化学习流程和专有数据集，这使得研究人员难以复现并在此基础上进行扩展。

在本节中，我们将解释如何应对这些挑战，并分享构建双重指令模型的完整方案。我们将详细介绍如何通过精心设计的训练流程来平衡推理和非推理模式之间的性能，该流程包括针对通用推理能力的中期训练、基于合成数据生成的监督微调，以及使用锚定偏好优化 (APO)（DPO 的最新变体）进行对齐。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibFbcldicbcrZnNTHghqhUn883bsRqDysEezKCak2Pw1FmS3hhSPN7jkw/640?wx_fmt=png&from=appmsg)

构建聊天模板

在深入研究训练方法之前，必须先确定用户如何与我们的双模式模型交互。聊天模板作为实现推理模式和非推理模式之间无缝切换的界面，其设计直接影响我们的训练数据格式和模型行为。SmolLM3 的聊天模板允许用户在对话过程中控制推理模式。用户可以通过在系统提示符中分别添加/think和/no\_think标志来激活推理模式或非推理模式。在非推理模式下，我们用空的思考块预先填充模型的响应，类似于 Qwen3，以确保无需明确的推理即可获得直接的答案。

SmolLM3 支持工具调用，其聊天模板包含两个不同的工具描述部分：XML 工具和 Python 工具。在我们的实验中，这种特定的分类有助于模型准确解释每种格式的工具定义。

聊天模板为两种推理模式提供了默认系统消息，以及包含日期、知识截止日期和当前推理模式的元数据部分。用户可以通过为角色提供消息来替换默认系统消息system。可以使用系统提示中的标志来排除元数据部分/system\_override，从而为特定用例提供灵活性。

监督微调

在推理中期训练阶段，我们利用 1400 亿个通用推理数据对模型进行训练，之后我们继续进行监督式微调 (SFT)，以整合数学、代码、通用推理、指令遵循、多语言能力和工具调用等推理和非推理模式的能力。训练双模式模型需要仔细平衡数据组合，以便在所有目标领域中保持两种模式下的强劲性能。为了评估 SmolLM3 在整个训练过程中的性能，我们跟踪了以下领域：数学、代码、通用推理、指令遵循和多语言能力。

在构建推理模式数据集时，我们遇到的主要挑战是缺乏包含特定领域推理痕迹的数据集。为了弥补这一不足，我们利用现有非推理数据集中的提示，在推理模式下对Qwen3-32B（https://huggingface.co/Qwen/Qwen3-32B）进行提示，从而生成了合成数据。这使我们能够提升模型在推理模式下最初遇到困难的领域（例如多轮对话、多语言和日常对话）的性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibCpn6KufmJxA3cZslq393flD0smIl5y4spIuQryJ3cDxrH4hZyqRC7A/640?wx_fmt=png&from=appmsg)

我们最终的数据混合是经过大量消融实验的结果，这些实验考察了推理和非推理 token 的最佳比例以及每种模式下的组成。最终的 SFT 数据集包含 18 亿个 token：非推理模式下 10 亿个 token，推理模式下 8 亿个 token，包含 12 个非推理数据集和 10 个带有推理痕迹的数据集。我们使用BFD（最佳拟合递减）（https://github.com/huggingface/trl/pull/3521）打包方法训练了 4 个 epoch（约 80 亿个 token） ，并掩盖了用户操作和工具调用结果的损失。

我们将发布此数据混合以及我们的完整训练脚本，以便社区能够复制和构建我们的工作。

使用锚定偏好优化 (APO) 进行离线策略模型对齐

在 SFT 步骤之后，我们进行了一轮模型对齐，使用非推理模式的Tulu3 偏好数据集（http://allenai/llama-3.1-tulu-3-8b-preference-mixture）以及我们基于 Qwen3-32B 和 Qwen3-0.6B 生成的新的推理模式合成偏好对。为了确保非思考数据集中所有领域的完全覆盖，我们生成了互补的思考模式偏好对。我们选择 Qwen3-32B 中的生成数据作为“选定”，Qwen3-0.6B 中的响应数据作为“拒绝”，以便使用锚定偏好优化 (Anchored Preference Optimization) 进行对齐。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibL8PZMmEsViaCnGpyC1yacJ5Rr5EHa5ticPmiaic36nUz2eqbQZ3VhOtzfA/640?wx_fmt=png&from=appmsg)

锚定偏好优化(APO，https://arxiv.org/abs/2408.06266) 是直接偏好优化(DPO，https://arxiv.org/abs/2305.18290)的一种变体，它提供了更稳定的优化目标。在 DPO 中，奖励函数 r\_θ(x,y) 测量训练期间序列概率与训练开始时模型（参考模型）的对数比：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibfYAyib1MUUr2aQHTmS3uQlL43q925VS86FIfP3kElibiaicxWPGn84AbVQ/640?wx_fmt=png&from=appmsg)

这里 β 控制着被优化模型相对于参考模型的变化程度。DPO 损失函数优化了三元组：提示 x、选择的 y\_w 和拒绝的 y\_l：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibbEjnJyibQ8SA1Hq4Gpz3s2eAruVJvy9Fg7ecXFCJZpCnWCwAHLWBbHA/640?wx_fmt=png&from=appmsg)

APO 目标已被证明更加稳定，并且我们还观察到内部消融中更高的下游性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwib7jULIU0AMKQS7HXjCUW3h3zD1iaNdm40oLZJunugsbPFPr985zrtDGg/640?wx_fmt=png&from=appmsg)

虽然后续评估显示，模型在数学、科学、指令遵循、编程、聊天和多语言任务方面有所提升，但我们观察到 RULER 等长上下文基准测试中性能有所下降。我们将这种下降归咎于推理训练中期阶段，因为在该阶段，对推理能力的关注影响了长上下文性能。此外，由于我们推理数据集的绝大多数长度都低于这个长度，因此 APO 训练数据被限制为 24k 个 token。

为了缓解这种性能下降，我们探索了模型合并作为解决方案。

模型合并

模型合并是一种流行且强大的技术，它能够整合不同模型的优势，而无需集成带来的计算开销或额外的训练。我们使用MergeKit库（https://github.com/arcee-ai/mergekit）来执行模型合并，因为它包含多种合并方法，包括线性和非线性合并。

我们的合并方法包括两个步骤：

1.  采取每个 APO 检查点并创建一个模型“汤”。
    
2.  将模型汤与具有出色长内容性能的训练中期检查点相结合。对 APO 模型汤和训练中期检查点分别采用 0.9 和 0.1 的权重进行线性合并，可实现最佳性能。我们能够在高达 128k 个 token 的上下文中恢复基础模型的 RULER 分数。
    
      
    

最终的模型就是我们今天发布的检查点。它在各种任务中都保持了良好的性能。接下来，让我们对比一下该模型和基础模型的评估结果。

评估

我们会分别在推理和非推理模式下评估基础模型和指导模型。我们先来了解一下基础模型的性能！

基础模型

下图显示了 SmolLM3 在 12 个常用基准测试中的胜率，这些基准测试评估了知识、推理、数学和编码能力。SmolLM3 的表现始终优于其他 3B 模型，并与 Qwen3-4B 和 Gemma3-4B 等规模更大的 4B 模型相比，也表现出色。

用于获胜率的评估基准：HellaSwag、ARC、Winogrande、CommonsenseQA、MMLU-CF、MMLU Pro CF、PIQA、OpenBookQA、GSM8K、MATH、HumanEval+、MBPP+

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibwHLHBIAs3R5TMpHoeeopQ6gf9kY3kpO2YjM0LqpdhR6Jt8jEhXXvOA/640?wx_fmt=png&from=appmsg)

SmolLM3 在知识和推理基准测试（HellaSwag、ARC、BoolQ）中取得第一或第二名，展现出在这些核心能力上的强劲表现。其数学和编码性能在 3B 级别中颇具竞争力。在 Ruler 64k 上的长上下文性能表明，该模型能够有效处理扩展序列。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibQCa86glfjmwrCOryVDMjQG6dnYicFqWsYYmRmxbbdf39gU2m3yVK11Q/640?wx_fmt=png&from=appmsg)

该模型在 Global MMLU、MLMM HellaSwag、Flores-200、Belebele、知识测试、常识推理、文本理解和翻译等多语言基准测试中，展现出对五种主要欧洲语言的强大多语言性能。这表明 SmolLM3 在英语之外也保持了稳定的性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibrUkzS6lR0miaiaaYE1S7HI5md1uLbHKgZeKJpjLQbvmD1Z0nOSh27sPg/640?wx_fmt=png&from=appmsg)

总而言之，基础模型在许多领域都表现出非常强劲的性能。让我们看看这如何转化为指导模型的性能。

双重指导/推理模型

由于 SmolLM3 同时具有指导和推理模式，我们需要在两种模式下评估模型并与具有相同功能的模型进行比较。

无延伸思维评价

我们将 SmolLM3 与其他 3B 非推理模型进行了比较，并在多个基准测试中将其与无思维模式下的 Qwen3 推理模型进行了比较。如性能图表所示，SmolLM3 的表现优于其他 3B 非推理模型，包括 Llama3.2 3B Instruct 和 Qwen2.5 3B Instruct，并且达到了推理模型之间的效率平衡点，显著优于 Qwen3 1.7B，同时以较低的计算成本接近 4B 模型的性能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibQkBMgicIByqzTw8LanmRhXcnbpka4CVTSaSCLbbyN2LkUnaDaCgKJtQ/640?wx_fmt=png&from=appmsg)

所以，指令模型在性能和成本方面处于帕累托前沿。让我们看看推理模型的表现如何！

延伸思维评价

在启用扩展思维的情况下评估 SmolLM3 的推理能力时，该模型在大多数基准测试中均表现出显著提升，相比非推理模型。我们观察到，在 AIME 2025（36.7% vs 9.3%）、LiveCodeBench 上的竞技编程（30.0% vs 15.2%）以及 GPQA Diamond 上的研究生水平推理（41.7% vs 35.7%）等挑战性任务中，其性能均有显著提升。

Qwen3 4B 通常在思考和非思考模式下都能取得最高分，而 SmolLM3 在 3B 参数类别中表现出色，尤其在数学推理和复杂问题解决任务中表现出色。该模型的双模式功能允许用户选择无需推理的更快推理，或通过扩展思考进行更彻底的分析。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibr0ficzremzPY3tvCY7k0QayvsTcyXQVgP4ePxbmUqYLcGsian8icANnKQ/640?wx_fmt=png&from=appmsg)

结论

我们发布了 SmolLM3，这是一款小型、长上下文、多语言推理器，上下文数量高达 128k。除了模型检查点之外，我们还发布了完整的训练方案，包括预训练、训练中、训练后、合成数据生成以及数据集（即将发布）。我们希望该模型能够对社区有所帮助，并帮助其他团队对其进行改进。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIcVkiaphSe1MpI3UNficNnwibcetf41vSHyicmzNsjiayicWuZ4ZCKiagrzrFraLZ5WrzO0X6JOULeIwlUg/640?wx_fmt=png&from=appmsg)

资源

*   带有量化检查点的模型集合：https://huggingface.co/collections/HuggingFaceTB/smollm3-686d33c1fdffe8e635317e23
    
*   SmolLM GitHub repo 包含预训练配置和评估代码：https://github.com/huggingface/smollm
    
*   我们的 HuggingFace 组织：https://huggingface.co/HuggingFaceTB