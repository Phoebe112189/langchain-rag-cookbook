---
eid: c75181390b29
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: AIGC开放社区251031后转载
strategic_alert: false
triage_date: '2026-02-01 19:48:31'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/VBcD02jFhgnH4xqIXkO0FdWwFSUKYgia79BruHI9EPXSyskJYI0Cugau7D0OWj268gKOFKZia0HCJv5YZUVJn2gA/0?wx_fmt=jpeg)

以小博大！Nanbeige4-3B重磅开源：硬刚Qwen3，挑战小模型能力新高度
========================================

[AIGC开放社区](javascript:void\(0\);)

在小说阅读器中沉浸阅读

以下文章来源于PaperWeekly ，作者让你更懂AI的

[

![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM4XfZEiaIxTZFPcSMe0laHNlkWJfvNVMcFY7PrIPmKrQjg/0)

**PaperWeekly** .

PaperWeekly是一个推荐、解读、讨论和报道人工智能前沿论文成果的学术平台，致力于让国内外优秀科研工作得到更为广泛的传播和认可。社区：http://paperweek.ly | 微博：@PaperWeekly

](#)

近年来，大语言模型（LLM）的发展仿佛陷入了一场“参数军备竞赛”：参数规模从百亿、千亿，一路飙升至万亿级别。模型规模不断膨胀，效果虽有所提升，但推理成本与微调训练成本也水涨船高，让众多企业与开发者望而却步。

正因如此，业界开始重新关注一个曾被忽视的方向——小语言模型（SLM）。它们参数量小、推理速度快、部署成本低，若能在能力上逼近大模型，无疑将成为推动 AI 普惠落地的关键力量。

  

近日，Boss 直聘南北阁大模型实验室（Nanbeige LLM Lab）发布了一项令人瞩目的新成果：Nanbeige4-3B。这款仅 30 亿参数的小模型，正在实践探索小规模参数下的能力上限。

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDGhKg9nnSz5qQrwKvXibt3wulOVRfC18yCkd6xXqGq22h6QUk8chptF0fnQ4uXeZtAktYMrWwG2SyQ/640?wx_fmt=png#imgIndex=1)

整体介绍

在预训练阶段，Nanbeige4-3B 使用 23T tokens 进行训练，通过设计 Hybrid 数据筛选体系实现精准的质量判别，并采用细粒度 WSD 调度器，使高质量数据发挥更大作用。

  

在后训练中，Nanbeige4-3B 使用了 3000w + 高质量指令进行微调，结合多阶段 RL 训练，从而在多个维度上都有良好表现。在此基础上，结合思维链推敲进化、大规模工具调用环境合成、多粒度蒸馏算法等创新手段，来进一步拔高效果。

  

在与通义千问 Qwen3 系列模型的横向对比中，Nanbeige4-3B 不仅显著超越同体量的 Qwen3-4B 和 Qwen3-8B，还在多项关键指标上媲美更大规模的 Qwen 系列模型。

  

在 AIME、GPQA 等高难度数学与科学推理任务上，Nanbeige4-3B 超越了 Qwen3-32B 与 Qwen3-30B-A3B，展现出卓越的复杂推理能力。

  

除了解题能力强，在工具调用与人类偏好对齐等实用能力评测中，Nanbeige4-3B 同样表现抢眼。

其中，BFCl-V4工具调用评测基准上，得分比 Qwen3-32B 和 Qwen3-30B-A3B 高出 10% 以上。在 Arena-Hard-V2 人类偏好对齐榜单上，其表现与 Qwen3-30B-A3B 相当。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosQBVVIQbD2cP78iaXdkDXiaUpn35gWY4xxYcwp0VpSuhgkzrz8hb151XA/640?wx_fmt=png&from=appmsg#imgIndex=2)

更令人惊喜的是，在 2025 年 11 月（2511）WritingBench 大模型写作能力榜单中，Nanbeige4-3B 在包含 54 个开源与闭源模型的激烈竞争中，凭借仅 3B 参数斩获第 11 名的成绩，多个场景的创作能力可比肩 DeepSeek-R1-0528 等千亿级大尺寸模型。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosrLIJyk07fuicAc4icL320zh8E1tCxicsT6L5aia3icdibibXDEcZ65ujUyp2Q/640?wx_fmt=png&from=appmsg#imgIndex=3)

南北阁实验室此次开源再度印证：通过数据与算法的极致优化，小模型也能爆发出超越其参数体量的潜力。Nanbeige4-3B 正在为社区树立“轻量级旗舰”的新范式。

  

接下来，我们将剖析 Nanbeige4-3B 在预训练与后训练阶段的关键技术细节。

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDGhKg9nnSz5qQrwKvXibt3wuhfgUpIfdPSqH8YjjHbCUiaaKsMA36bIMsMtGNKoBcus5py06M0fvx3A/640?wx_fmt=png#imgIndex=4)

预训练

Nanbeige4-3B 在构建预训练配方时，聚焦两个核心问题进行优化

  

*   如何科学、精准地筛选高质量训练数据，并有效剔除低质量内容。
    
*   如何设计合理的数据配比策略与调度机制，使高质量数据发挥最大效用。
    

2.1 Hybrid 质量筛选体系

为了精准地评价每一条预训练数据的质量好坏，我们构建了一套 Hybrid 质量筛选体系，通过“基于质量标签的内在属性”与“基于检索召回的外部对齐”两个维度，综合进行评价。

  

*   在质量标签维度，我们设计了含 20 个标签（如知识密度、推理密度等）的质量标签体系，通过大尺寸模型标注与小尺寸模型高效蒸馏相结合的方式，对全部原始语料进行 0–9 的细粒度评分，并据此加权排序，保留高分样本、过滤低质内容。
    
*   在检索召回维度，我们建立了一个支持百亿级混合检索（文本+向量）的数据库，并基于预定义的高质量可靠来源种子集，对全量语料计算相似度。实验表明，在质量标签筛选的基础上叠加检索召回机制，能够更精准筛选出对模型效果更具贡献的高质量样本。
    

通过这套内外结合的筛选机制，我们从数十 Ttokens 的原始语料中淘选出 12.5T tokens 高质量数据，并进一步对其中 6.5T tokens 高分数据进行多轮上采样，最终构建出 23T tokens 的训练语料库。

2.2 细粒度 WSD Scheduler

高质量数据是能力的基石，高效调度策略是释放潜力的引擎。为此，Nanbeige4-3B 提出一种细粒度 Warmup-Stable-Decay（Fine-Grained WSD）调度器。

  

具体地，我们在恒定学习率阶段动态调整数据配比：训练前期侧重语料多样性以夯实基础能力，后期则逐步聚焦于更高质量的数据，从而让高质量数据的价值得到更充分的利用。

  

在 1B 参数模型训练相同 1T tokens 的小规模验证实验中，FG-WSD 调度策略相比传统 WSD 调度策略，在多个任务上提升显著。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosOMu7mgA8bUgm2ZrNNcwToYEdsuP8vc2VWGte45uUiaB08vz5h07g5lA/640?wx_fmt=png&from=appmsg#imgIndex=5)

在 Nanbeige4-3B 的完整训练中，该调度器扩展为四个阶段：Warmup（0.1T tokens）、多样性稳定阶段（12.4T）、高质量稳定阶段（6.5T）和衰减阶段（4T）。

  

在衰减阶段中，结合 ABF（Adjusting Base Frequency）方法，将上下文长度扩展至 64K，确保论文、代码库和思维链等不被截断，实现完整训练。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosAw51DMrKHKBiapB2oCOTonhWRYicKSY0WuPndrCV72p9tFcb1jkKNWIg/640?wx_fmt=png&from=appmsg#imgIndex=6)

2.3 效果评测

为客观评估 Base 模型的潜力，我们采用 Post-SFT 评测范式：即对 Nanbeige4-3B 与其他开源 Base 模型施加相同的微调（SFT）流程，随后在下游任务上对比微调后模型的效果。

  

鉴于实际应用场景中通常不会直接使用 Base 模型进行推理，而大多是部署经过微调的模型，因此该评测方式相比传统的 Base 模型 few-shot 评估，更能科学、真实地反映 Base 模型的能力与下游应用的潜力。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosgMKxpBMK9aibB2FpYtz2eMeYERibIqtrpIIG68FdSfFiaPo3ibZq46jrEA/640?wx_fmt=png&from=appmsg#imgIndex=7)

在多组 SFT 实验中，Nanbeige4-3B 均展现出显著优势：在数学、科学、代码等多个核心 benchmark 上，不仅大幅超越 Qwen3-4B-Base，甚至优于更大规模的 Qwen3-8B-Base，充分验证了其预训练阶段的数据与调度策略的有效性。

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDGhKg9nnSz5qQrwKvXibt3wukOjHSmSsEuRCB0fJu69CtdNgLnvFPDUCgeicOppBKuDvniaD3q8XWQ0Q/640?wx_fmt=png#imgIndex=8)

后训练

预训练中，Nanbeige4-3B 构建了坚实的知识基础，为充分激发其推理能力以及在各类任务上的表现，我们设计了一套四阶段递进式后训练流程。

  

从 Cold-Start SFT 建立基础推理能力，到 Overall SFT 拓展多任务泛化性；继而通过 Dual-Level Preference Distillation 注入强模型思维模式，缩小了小模型和大模型之间能力差距；最终以 Multi-Stage Reinforcement Learning进一步提升效果。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosTN9mtMyibh73798M3wGbiawZ1cxxlUepDnAe9PsWzibYhFlBdW1Qz7lbA/640?wx_fmt=png&from=appmsg#imgIndex=9)

3.1 Cold-Start SFT

在 Base 模型之上，我们使用收集的 3000 万条高质量的数学、科学与代码样本进行 Cold-Start SFT，其中数学推理占 50%、科学推理占 30%、代码任务占 20%。与许多只依赖几十万条指令的做法不同，我们发现：在多样性与质量均有所保证的前提下，指令规模持续扩展仍能带来显著收益。如图所示，当 SFT 数据从 50 万增长到 3000 万时，模型在 AIME 2025 和 GPQA-Diamond 等任务上的表现持续提升。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosleYwew9VOAGg9qPX6dXiaOsH8uF9WwxncyBlz0khejnvvicJGfqprElw/640?wx_fmt=png&from=appmsg#imgIndex=10)

此外，全链路实验表明，Nanbeige4-3B 在 Cold-Start SFT 阶段采用的 “Scaling SFT Instructions” 策略，在后续阶段持续引入更优的数据与训练策略时，并不会阻碍模型效果的持续提升。

3.2 Overall SFT

在 Cold-Start SFT 阶段赋予模型较强的数理方面的推理能力后，我们引入 Overall SFT 阶段，旨在提升模型在人类偏好对齐、工具调用等更多维度的综合能力。

  

在人类偏好对齐方面，为我们创新提出推敲式生成 + 思维链重构的范式，来构建高质量回复。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosOpE30BmhdUS8vfl8pG2nOX1zJuy62JHyGwZaVrEoiatagVvUc4rOiasg/640?wx_fmt=png&from=appmsg#imgIndex=11)

*   推敲式生成（Deliberative Generation）：针对每条指令，系统自动生成一个多维度评估清单（如正确性、完整性、可执行性等），并调用多个教师模型生成候选答案。随后，一个专用评估模型对所有候选进行交叉打分，指出具体错误、缺失步骤和优化建议。在“生成 → 批评 → 修订”的闭环中，持续打磨输出质量。
    
*   思维链重构（CoT Reconstruction）：经过多轮推敲后的答案虽更准确，但原始推理路径常被打乱，难以作为有效监督信号。为此，我们额外训练了一个 Chain-Completion 模型：它以“指令 + 最终答案”为输入，先生成一个简洁的推理摘要，再据此反向还原出一条结构清晰、逻辑连贯、与答案严格对齐的完整思维链。
    

实验发现，这种推敲式生成+思维链重构的数据构造方法，相比于直接拒绝采样，在 Arena-Hard-v2 人类偏好对齐榜单上可提升 16%，并且不会对其他能力维度造成负面影响。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5Boswofq3ORKoy7xgLlgawqwB0PRPgibBqRsiaMVsMNoKRo0bnMhiby7DNqXA/640?wx_fmt=png&from=appmsg#imgIndex=12)

此外，在工具调用方面，为解决环境数量难以 scaling 的挑战，我们采用 multi-agent 数据合成策略，使用 LLM 分别扮演用户-助手-环境，结合多维度数据筛选，保证了环境与指令的多样性，以及回复的质量。

3.3 蒸馏

经过两阶段 SFT 后，模型在各类任务上建立了较好的推理能力，为进一步提升效果，我们使用 Nanbeige 系列旗舰模型 Nanbeige3.5-Pro 对 Nanbeige4-3B 进行蒸馏。

  

为充分将大模型的能力有效迁移到小模型，我们一方面在数据层面精确筛选出具有多样区分度的正负 pair，另一方面在 loss 设计上进行创新，提出一种联合优化 token 级与 sequence 级分布对齐的 DPD（Dual-Leval Preference Distillation）算法。

  

*   Token 级对齐方面：在正样本上，学生模型逐 token 模仿教师的输出分布；在负样本上，引入教师对错误路径的概率引导，帮助模型学会识别并修正自身错误。
    
*   Sequence 级对齐方面：借鉴 DPO 损失函数设计的思想，显式拉大正负样本间的偏好得分差距，让模型学会区分高低质量回复。
    

DPD 方法为 Nanbeige4-3B 的多个评测维度带来显著提升：AIME +8%、GPQA +10%、BFCL-V4 +30%，成功“把小模型训大”，同时又没有破坏模型的熵，为RL阶段保留了进一步提升空间。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosKZGwb36aALA6Nfc6bQUISKMwpQaXqUEJT4KQAuH6eoEFw6uicYSZYCQ/640?wx_fmt=png&from=appmsg#imgIndex=13)

3.4 RL

我们采用分阶段、分领域的 RL 策略，每个阶段聚焦一类核心能力。

  

*   阶段一中，我们重点优化在高难度数学与科学问题上的表现，并引入工具增强的 verifier，克服符号与表达多样性等问题，来提供精确 reward。
    
*   阶段二中，我们通过多种数据合成手段结合代码沙箱验证，来优化模型代码编程能力。
    
*   阶段三中，为提升写作与开放问答等人类偏好对齐任务上的表现，我们首先专项优化 reward model。该模型不但计算高效，仅用数个 token 即可输出可靠偏好信号，且对 reward hacking 具备强鲁棒性，引导模型学习“实质优质”而非“表面合规”的输出。
    

实验表明，通过结合动态数据过滤机制，确保每个阶段训练始终作用模型“能力边缘”的题目，分阶段的训练方式要优于分别“多阶段并行训练+模型融合“以及”数据混合单阶段训练“的方式。

3.5 效果评测

为验证 Nanbeige4-3B 是否真正具备“以小搏大”的能力，我们在评测中不仅与同规模开源模型（如 Qwen3-4B、Qwen3-8B）作为基线，还引入了参数量显著更大的 Qwen3-14B、Qwen3-32B 以及 Qwen3-30B-A3B 用来对比。

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDEmOSFUUUMpqMAZd8xq5BosxTCoeYDoQ7osTNAeFqukpS3WnxvmFJKLZdiaKPSX6BiaBQsuxItlJbOQ/640?wx_fmt=png&from=appmsg#imgIndex=14)

在高难度数学推理任务 AIME 2024 与 AIME 2025 上，Nanbeige4-3B 分别取得 90.4 与 85.6 的得分，超越 Qwen3-32B（81.4 / 72.9）和 Qwen3-30B-A3B（89.2 / 85.0），刷新了 32B 以下模型的 SOTA，展现出优秀的数学推理能力。在科学领域，Nanbeige4-3B 在 GPQA-Diamond 任务上达到 82.2 分，显著高于 Qwen3-32B（68.7）和 Qwen3-30B-A3B（73.4）。

  

在工具调用基准 BFCL-V4 上，Nanbeige4-3B 成为当前开源模型中工具调用能力最强的轻量级选手。

  

在 ArenaHard-V2 评测中，模型参数规模通常对性能影响显著，例如 Qwen3-4B、Qwen3-8B 与 Qwen3-30B-A3B 之间的差距达 20 分。

  

尽管如此，Nanbeige4-3B 仍做到以 60.0 分的成绩与 Qwen3-30B-A3B 并驾齐驱，展现出与大模型相当的人类偏好对齐能力。

  

  

![](https://mmbiz.qpic.cn/mmbiz_png/Psho9dm7oDGhKg9nnSz5qQrwKvXibt3wuiaLfO9V4lkD8cXK7ImEicqib5bPGH6syOrWzicR2KaqPyAicMccs8icC03Gw/640?wx_fmt=png#imgIndex=15)

资源下载与论文

Nanbeige4-3B 的 Base 模型、Thinking 模型、以及技术报告已完全开源，欢迎下载。

  

Base模型：

https://huggingface.co/Nanbeige/Nanbeige4-3B-Base

Thinking模型：

https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511

技术报告：

https://arxiv.org/pdf/2512.06266

作者团队：

Nanbeige LLM Lab, Boss直聘

联系方式：

[\[email protected\]](/cdn-cgi/l/email-protection)

  

预训练与后训练各方向持续招募中，欢迎加入！

  

END

点击图片立即报名👇️

  

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=11)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=12)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=13)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=14)