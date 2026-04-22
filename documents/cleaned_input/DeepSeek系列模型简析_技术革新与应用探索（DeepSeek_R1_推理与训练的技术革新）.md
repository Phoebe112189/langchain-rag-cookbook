---
eid: 06b8f8002fc6c981b13beb56af21b84682a1f2e3
research_type: T3
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["strategy", "ai_supplychain"]
---
DeepSeek系列模型简析：技术革新与应用探索（DeepSeek R1：推理与训练的技术革新）


*   **DeepSeek LLM：**这是一款基础的大型语言模型系列，涵盖了7B和67B两种规格，利用丰富的英文与中文数据进行深度训练，在开放式评估中展现了卓越表现。


*   DeepSeek LLM 7B Chat：7B规格的聊天交互模型。

*   DeepSeek LLM 67B Chat：67B规格的聊天交互模型。


*   **DeepSeekMoE：**这是一款混合专家模型（MoE），其设计理念在于通过专家领域的专业化来增强整体性能。该模型推出了16B参数版本，在参数激活数量相当的情况下，其性能远超其他开源模型。

*   **DeepSeek-Coder：**这是一款专为代码生成打造的模型。


*   DeepSeek-Coder V2：DeepSeek-Coder的第二代产品，在代码智能领域取得了显著突破。


*   **DeepSeek-VL：**这是一款视觉语言模型（VLM），能够处理图像与文本信息的融合。


*   DeepSeek-VL2：DeepSeek-VL的升级版，具备更强大的多模态理解能力。


*   **DeepSeekMath：**这是一款专注于数学推理的模型。


*   DeepSeek-Prover：一款用于定理证明的模型，通过大规模合成数据进行训练。

*   DeepSeek-Prover V1.5：DeepSeek-Prover的1.5版本，结合了强化学习与蒙特卡洛树搜索技术进行了优化。


*   **DeepSeek-V2：**作为DeepSeekMoE的改进版，DeepSeek-V2采用了更多数据，提升了数据质量，并对训练流程进行了优化。

*   **DeepSeek-V3：**DeepSeek的第三代模型，性能更为强劲，上下文处理能力大幅提升，达到128K。

*   **DeepSeek-R1：**这是一款专注于推理能力的模型，通过强化学习与多阶段训练流程进行了深度优化。


*   DeepSeek-R1-Zero：DeepSeek-R1的早期版本，完全基于强化学习进行训练。

*   DeepSeek-R1-32B：拥有320亿参数的DeepSeek-R1模型，可在配备24GB显存的显卡上流畅运行。

*   DeepSeek-R1-8B：拥有80亿参数的DeepSeek-R1模型，适用于配备8GB显存的显卡。


DeepSeek论文集

1.  2025-01-22, DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning

2.  2024-12-27, DeepSeek-V3: Technical Report

3.  2024-12-13, DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimodal Understanding

4.  2024-11-12, JanusFlow: Harmonizing Autoregression and Rectified Flow for Unified Multimodal Understanding and Generation

5.  2024-10-17, Janus: Decoupling Visual Encoding for Unified Multimodal Understanding and Generation

6.  2024-08-15, DeepSeek-Prover-V1.5: Harnessing Proof Assistant Feedback for Reinforcement Learning and Monte-Carlo Tree Search

7.  2024-07-05, Let the Expert Stick to His Last: Expert-Specialized Fine-Tuning for Sparse Architectural Large Language Models

8.  2024-06-19, DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model

9.  2024-06-17, DeepSeek-Coder-V2: Breaking the Barrier of Closed-Source Models in Code Intelligence

10.  2024-05-23, DeepSeek-Prover: Advancing Theorem Proving in LLMs through Large-Scale Synthetic Data

11.  2024-04-27, DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models

12.  2024-03-11, DeepSeek-VL: Towards Real-World Vision-Language Understanding

13.  2024-01-26, DeepSeek-Coder: When the Large Language Model Meets Programming - The Rise of Code Intelligence

14.  2024-01-11, DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models

15.  2024-01-05, DeepSeek LLM: Scaling Open-Source Language Models with Longtermism


DeepSeek-R1技术规格概览


*   **模型类型：**推理模型，专注于增强逻辑推理能力。

*   **训练方法：**


*   DeepSeek-R1-Zero：纯强化学习(RL)训练，未使用监督微调(SFT)。


*   使用Group Relative Policy Optimization(GRPO)算法。

*   采用简单的基于规则的奖励定义，包括准确性奖励和格式奖励。


*   DeepSeek-R1：


*   多阶段训练，包括冷启动数据。

*   使用少量高质量长链思考(CoT)数据微调DeepSeek-V3-Base模型。

*   进行推理导向的强化学习(RL)。

*   在RL收敛后，通过拒绝采样生成新的SFT数据，并结合来自DeepSeek-V3的数据进行重训练。

*   最后，对所有场景的提示进行额外的RL训练。


*   **基础模型：**基于DeepSeek-V3-Base模型。

*   **模型大小：**


*   提供6710亿参数的原始模型。

*   公开了从DeepSeek-R1蒸馏出的多个较小的密集模型（1.5B, 7B, 8B, 14B, 32B, 70B参数），这些蒸馏模型基于Qwen2.5和Llama3系列。


*   **推理能力：**


*   采用类似ChatGPT o1的“链式思考”(CoT)方法，逐步解决问题。

*   可以有效进行复杂推理，尤其在数学和编码方面。

*   上下文长度：支持长上下文理解，性能优于DeepSeek-V3。输出上限为32,768 tokens。


*   **性能：**


*   在MMLU, MMLU-Pro和GPQA Diamond等知识基准测试中，表现优异，显著超越DeepSeek-V3。

*   在FRAMES长上下文依赖的问答任务上，表现出色。

*   在SimpleQA基准测试中，优于DeepSeek-V3，但在中文SimpleQA上表现略逊。

*   在IF-Eval指令遵循基准测试中，有良好的表现。

*   在数学问题解决任务中，与OpenAI-o1-1217持平。

*   在代码基准测试中，与OpenAI-o1-1217性能相当。

*   在软件工程任务中，Aider-Polyglot略逊于OpenAI-o1-1217，但在SWE verified上表现相当。

*   在AlpacaEval 2.0和ArenaHard上，展示了出色的写作和开放领域问题回答能力。


*   **特点：**


*   工程简单，专注于准确答案，而非详细逻辑步骤，从而减少计算时间。

*   对提示敏感，建议在零样本设置中使用直接描述和指定输出格式。


*   **局限性：**


*   在函数调用、多轮对话、复杂角色扮演和JSON输出等任务中不如DeepSeek-V3。

*   在处理其他语言查询时，可能出现语言混合问题。


**DeepSeek R1**

**推理与训练的技术革新**


DeepSeek R1并非是对语言模型的简单迭代，而是在推理范式与工程实现层面进行了一系列深度创新。

**一、强化学习引领的推理：从Zero到R1的蜕变**

传统的大语言模型（LLM）训练主要依赖于监督微调（SFT），即利用标注数据进行模型训练。然而，DeepSeek R1的核心突破在于引入了强化学习（RL）来推动推理能力的提升，这标志着一种更接近人类学习方式的范式转变。

**1.1 DeepSeek-R1-Zero：勇闯纯RL的无人之境**

DeepSeek-R1-Zero的最大胆尝试在于完全摒弃了SFT，转而采用纯RL的训练方式。这好比让一个孩子在没有任何人指导的情况下，通过不断试错来学习解决问题。该方法旨在探索LLM在完全无监督环境下自主发展推理能力的极限。

**GRPO算法：**无需Critic的RL新路径：DeepSeek-R1-Zero采用了Group Relative Policy Optimization（GRPO）算法。与常用的Proximal Policy Optimization（PPO）算法不同，GRPO无需单独的价值模型（Critic model）。它通过计算同一输入下多个采样输出的平均奖励作为基线，从而简化了训练流程，降低了计算成本，这在工程上堪称一项巧妙的优化。

**规则奖励与自我进化：**简约而不简单：为了引导RL过程，DeepSeek-R1-Zero采用了简单的规则奖励，包括准确性奖励和格式奖励（例如使用<think>标签来标识推理步骤）。这种简单直接的奖励机制却有效地引导了模型的学习方向。更令人惊奇的是，模型在训练过程中展现出了“自我进化”的特性，能够自动延长思考时间来应对更复杂的推理任务，这充分展示了RL强大的探索能力。

**1.2 DeepSeek-R1：多阶段训练的精心雕琢**

虽然DeepSeek-R1-Zero验证了纯RL的可行性，但也暴露出一些问题，如输出可读性较差以及可能出现语言混合的情况。DeepSeek-R1则通过多阶段训练流程，对这些问题进行了针对性的改进。

**冷启动：**融入人类先验智慧：DeepSeek-R1首先使用少量高质量的长链思维（CoT）数据对DeepSeek-V3-Base模型进行微调，这一步被称为“冷启动”。这些数据通过多种方式生成，包括提示生成、强制反思、整理R1-Zero的输出以及人工标注。冷启动的意义在于为模型融入人类的先验知识，提高输出的可读性，避免语言混合，并为后续的RL训练奠定坚实的基础。

**推理导向的RL：**针对性强化锤炼：在冷启动之后，DeepSeek-R1进入推理导向的强化学习训练阶段。此阶段专注于增强模型在推理密集型任务（如代码、数学、科学和逻辑推理）上的表现。为了解决语言混合问题，引入了语言一致性奖励，最终奖励由推理任务的准确性和语言一致性奖励共同构成。

**拒绝采样与多场景历练：**提升泛化实力：为了进一步提升模型的泛化能力，DeepSeek-R1在RL训练接近收敛时，使用模型的输出生成新的SFT数据，并通过拒绝采样保留高质量的(CoT, answer)对。同时，模型还结合了DeepSeek-V3的监督数据进行重新训练，并在多场景下进行额外的RL训练，使用基于规则的奖励和奖励模型来引导学习过程。

**二、模型蒸馏与高效部署：工程化的辉煌成就**

在AI推理任务对计算资源需求日益增长的背景下，DeepSeek R1通过模型蒸馏技术，将大型模型的推理能力迁移到更小的模型中，这无疑是一项重大的工程突破。

**蒸馏模型：**知识的完美传承：DeepSeek推出了多种基于Qwen 2.5和Llama 3架构训练的小型蒸馏模型。这些模型以DeepSeek-R1的输出作为训练数据，有效地继承了R1的推理能力。令人瞩目的是，这些蒸馏模型在推理任务中表现出众，甚至在某些基准测试中超越了更大的模型，这充分验证了蒸馏技术的卓越效果。

**高效部署：**降低硬件门槛：通过蒸馏技术，DeepSeek成功地降低了模型的部署门槛，使其即使在资源受限的环境下也能顺畅运行。例如，DeepSeek-R1-32B可以在配备24GB显存的显卡上运行，而DeepSeek-R1-8B则可以在仅有8GB显存的显卡上运行。用户还可以选择使用4-bit量化的模型以进一步减少显存需求。

**三、工程实现与成本效益：追求极致的高效与节约**

DeepSeek R1在工程实现上同样注重效率和成本控制。

**高效训练与低成本之道：**算法、框架与硬件的协同优化：DeepSeek R1采用了HAI-LLM框架，支持多种并行策略，并开发了DualPipe算法来优化流水线并行，同时还优化了跨节点通信内核。此外，DeepSeek R1在训练过程中使用了FP8精度，并通过内存优化避免了昂贵的张量并行。这些工程优化使得DeepSeek R1能够以较低的成本实现与西方竞争对手相当的性能。

**长上下文处理：**YaRN技术的卓越应用：DeepSeek R1通过YaRN（Yet another RoPE extensioN）技术，将上下文窗口扩展到128K，使其在长文本理解方面表现出色。

**四、总结：DeepSeek R1带来的技术启示**

DeepSeek R1不仅仅是一个性能更出色的模型，更重要的是它开辟了一条全新的技术路径：

**RL引领推理：**从纯RL的探索到多阶段训练的完善，DeepSeek R1证明了RL在提升LLM推理能力方面的巨大潜力。

**模型蒸馏：**高效的蒸馏技术使得大型模型的知识能够高效地传递给小型模型，从而降低了部署成本，扩大了应用范围。

**工程优化：**DeepSeek R1在训练框架、算法和硬件等方面进行了全面的优化，实现了高效的训练和低成本的部署。

DeepSeek R1的成功为AI推理与训练领域带来了重要的启示，也为未来的研究方向提供了新的思路。它表明，通过算法创新、工程优化以及软硬件的协同合作，我们可以有效地提升AI模型的性能和效率，并降低其应用门槛。


DeepSeek系列模型简析


模型名称

DeepSeek-R1

发布时间

2025-01-20

目标

强化学习训练，专注于推理能力与长文本理解

数据与训练

使用 RL  技术直接从基础模型启动训练，结合冷启动技术

模型规模与参数

与DeepSeek-V3相同

性能

在多项基准测试中优于  DeepSeek-V3，推理能力强

架构创新与技术

在多个基准测试中表现超越DeepSeek-V3，强化推理任务中的表现优越。

长文本处理


备注

基于DeepSeek-V3架构，具备 RL  驱动的自演化过程，推动推理能力的提升


模型名称

DeepSeek-V3

发布时间

2024-12-26

目标

强化版混合专家模型，增强推理能力与计算效率

数据与训练

14.8 万亿 tokens 数据，采用多  token 预测训练目标，监督微调与强化学习

模型规模与参数

总参数 671B，每次激活 37B

性能

在多项基准测试中表现超越其他开源模型，尤其在代码和数学领域表现卓越。

架构创新与技术

多头潜在注意力（MLA），DeepSeekMoE，负载平衡策略

长文本处理

支持 128K 上下文长度

备注

成为最强大的开源基础模型，性能与闭源模型竞争


模型名称

DeepSeek-VL2

发布时间

2024-12-13

目标

增强型视觉语言模型，优化视觉编码策略

数据与训练

动态平铺视觉编码，提升图像理解效果

模型规模与参数

包含  DeepSeek-VL2-Tiny、DeepSeek-VL2-Small 和 DeepSeek-VL2 参数配置

性能

在视觉问题回答、OCR、表格理解等任务中表现卓越

架构创新与技术

引入动态平铺视觉编码，结合 MLA 与  DeepSeekMoE 提升效率

长文本处理

支持多图对话，视觉故事创作和多图推理

备注

多图分析与关联能力提升，支持更丰富的视觉场景理解


模型名称

DeepSeek V2.5

发布时间

2024-09-05

目标

验证DeepSeek  V2架构，为DeepSeek V3做准备

数据与训练


模型规模与参数

总参数：236B，激活参数：21B

性能

性能介于V2和V3之间，MMLU表现优于V2，但不如V3

架构创新与技术

MoE架构，多头潜在注意力，DeepSeekMoE技术

长文本处理

支持128K tokens（假设）

备注

过渡版本，主要用于DeepSeek  V3对比和评估


模型名称

DeepSeek-Prover

发布时间

2024-08-16

目标

通过大规模合成数据提升定理证明能力

数据与训练

使用800万Lean 4证明数据进行微调

模型规模与参数

基于DeepSeekMath 7B模型

性能

在Lean 4  miniF2F测试中生成证明准确率达46.3%。

架构创新与技术

生成Lean 4证明数据，形式化推理方法

长文本处理


备注

合成数据集与模型将公开，提升LLM在定理证明中的能力


模型名称

DeepSeek-Coder-V2

发布时间

2024-06-17

目标

开发开源混合专家代码模型，媲美GPT-4  Turbo

数据与训练

使用DeepSeek-V2中间检查点，训练6万亿tokens

模型规模与参数

16B、236B

性能

在HumanEval上达90.2%，MATH达75.7%。超越GPT-4  Turbo与Claude 3。

架构创新与技术

支持338种编程语言，128K  tokens上下文长度，Next-Token-Prediction训练目标

长文本处理

上下文长度128K

备注

首个千亿参数开源代码模型，支持广泛编程语言


模型名称

DeepSeek-V2

发布时间

2024-05-07

目标

高效混合专家模型，结合 MLA 与  DeepSeekMoE

数据与训练

使用8.1T  tokens，高质量多来源语料库

模型规模与参数

236B 总参数，其中 21B 激活参数

性能

KV 缓存减少 93.3%，生成吞吐量提高  5.76 倍，MMLU 达到顶级水平

架构创新与技术

结合 MLA 和 DeepSeekMoE  实现更高效的训练与推理

长文本处理

支持 128K 上下文长度

备注

通过 Yarn  技术扩展上下文，训练成本降低 42.5%


模型名称

DeepSeek-VL

发布时间

2024-03-11

目标

视觉语言模型，旨在实现视觉语言理解

数据与训练

多种来源的数据集，包括网页截图、PDF、图表等，使用SigLIP作为视觉编码器

模型规模与参数

基于 DeepSeek-LLM，1B 和  7B 参数配置

性能

在多模态任务中有较好表现，支持视觉问答、光学字符识别等任务

架构创新与技术

视觉定位、表格识别、多模态理解

长文本处理

支持复杂场景中的长文本和图像理解，序列长度4096

备注

提供多模态理解，专注真实世界的视觉语言理解应用


模型名称

DeepSeek-Math

发布时间

2024-02-05

目标

数学模型，专注于数学推理

数据与训练

使用 120B 数学相关 tokens  进行预训练

模型规模与参数

基于  DeepSeek-Coder-Base 7B

性能

在 MATH 基准测试中达到  51.7%，与 GPT-4 水平接近

架构创新与技术

采用 GRPO  技术进行优化，提升数学推理能力

长文本处理


备注

数学推理能力归功于GRPO和数据选择方法


模型名称

DeepSeek-Coder

发布时间

2024-01-25

目标

开源代码模型系列，专注于代码生成和补全任务

数据与训练

2万亿tokens，涵盖87种编程语言，使用Fill-In-Middle方法

模型规模与参数

1B、7B、33B

性能

性能优于其他开源代码模型，DeepSeek-Coder-Base  6.7B与CodeLlama 34B相当

架构创新与技术

使用BPE、RoPE、GQA、FlashAttention  v2加速训练与推理

长文本处理

上下文窗口16K

备注

聚焦代码生成任务，性能与多个闭源模型比肩


模型名称

DeepSeekMoE

发布时间

2024-01-11

目标

探索混合专家模型中专家专业化的极限

数据与训练

使用相同语料库和超参数与其他模型比较

模型规模与参数

2B, 16B, 145B

性能

2B 在多个基准测试中显著优于  GShard 2B，与 2.9B 近似性能

架构创新与技术

细粒度专家分割，专家隔离技术提高效率

长文本处理

长文本处理支持，特别是 145B  模型表现出色

备注

架构创新提升了模型参数的利用率和专业化程度


模型名称

DeepSeek LLM

发布时间

2024-01-05

目标

开源语言模型，致力于长远发展

数据与训练

使用 2 万亿 tokens  数据集，包含英语和中文，持续扩展

模型规模与参数

7B、67B

性能

在多个基准测试中超越LLaMA-2  70B，尤其在代码、数学和推理方面。表现优于GPT-3.5

架构创新与技术

缩放规律研究，SFT与DPO微调方法

长文本处理

64K token 支持长文本处理，但在  16K token 范围内表现最佳

备注

开源，重点突出代码、数学和推理任务性能


\---【本文完】\---

近期受欢迎的文章：

1.  [深度洞察：AI时代半导体行业竞争格局、技术演进与市场趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501949&idx=1&sn=b6249deb5ae2e6502dea1b0d1ca655ac&scene=21#wechat_redirect)

2.  [11位行业领袖展望2025：数据基础设施的关键趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502075&idx=1&sn=687ae5c4707a4335fcf33e88f308b4df&scene=21#wechat_redirect)

3.  [从数据湖到数据湖仓：开放表格格式驱动的架构革新](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502004&idx=1&sn=05a09a22a6b4faa56feff322d03b6214&scene=21#wechat_redirect)

4.  [【Meta】Tectonic文件系统：超大规模下的效率优化（论文）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502103&idx=1&sn=e9aed5f2f0c6550197c9d0485b2bd4b5&scene=21#wechat_redirect)

5.  [AI驱动数据存储变革：2025年五大趋势展望](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502017&idx=1&sn=988bff7e999eec38664eb480689d1c9b&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
