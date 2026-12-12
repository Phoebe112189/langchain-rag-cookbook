---
eid: 33d5b0aec554
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: AIGC开放社区251031后原创
strategic_alert: false
triage_date: '2026-02-01 19:47:51'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YCNFuQ1jbseVvWmWKzoPicb7qFiayWb1Lm4KkSObXqmtkG0mpqaoEHiblg/0?wx_fmt=jpeg)

3D数字人骨骼觉醒：腾讯混元开源十亿参数3D人体动作生成新SOTA
=================================

原创 AIGC开放社区 AIGC开放社区 [AIGC开放社区](javascript:void\(0\);)

在小说阅读器中沉浸阅读

_专注AIGC领域的专业社区，关注微软&OpenAI、百度文心一言、讯飞星火等大语言模型（LLM）的发展和_应用_落地，聚焦LLM的市场研究和AIGC开发者生态，欢迎关注！_

  

腾讯混元3D数字人团队刚刚开源了HY-Motion 1.0系统。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YZ9Wus0Xj3icffUISgqqBGOgzicqbmBuia4wBOWLTYjGlfBFTuP8hOZB9g/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YtEPfnypnISRpSwmrqqiaO5GWDJjzfff80B3fIge5iakA1iaoZxPCTMv2g/640?wx_fmt=png&from=appmsg)

这是业界首个将DiT架构在动作生成领域扩展至十亿参数量级的模型，通过独创的三阶段训练范式与精细的数据工程，在指令跟随能力和动作质量上显著超越了DART、MoMask等现有开源基准。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YyM4icAYtgPRl6kfFTqG2R7t7MBKNdvnqrQ0gKfBaxuLCqs6UECc5drw/640?wx_fmt=png&from=appmsg)

3D内容创作正在经历一场从手工制作到生成式AI的范式转移，但在文本生成3D动作这一细分赛道上，长期存在着模型规模小、指令理解弱、动作滑步抖动等顽疾。

HY-Motion 1.0用类似HunyuanVideo的流匹配（Flow Matching）架构和严苛的数据筛选策略，证明了动作生成领域同样遵循缩放定律（Scaling Law）。

它不仅能生成跑步、跳跃等基础动作，更能精准执行“一边踢足球一边挥动手臂”这种复杂的组合指令，为游戏开发、VR/AR交互和数字人产业提供了工业级的开源底座。

### 构建动作生成的基石

高质量的数据是训练高性能生成模型的先决条件，而在3D动作领域，数据的稀缺与噪声问题尤为突出。

为了解决这一痛点，研究团队构建了一套涵盖数据获取、处理、过滤和标注的完整数据管线。

数据来源包括1200万个野外视频片段、动作捕捉（MoCap）数据以及专业制作的3D动画资产。

这些原始数据首先经过镜头检测和人体检测，利用GVHMR算法提取SMPL-X参数，最终汇总了约500小时的高质量动捕与动画数据，以及海量的视频提取数据。

数据的标准化处理是模型通用的前提。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YDEReiaY96XaTK2w8df9kibQBGIcyz2uceuCcbvtibZNwXYk7gl2DE1rXg/640?wx_fmt=png&from=appmsg)

所有动作数据被统一重定向（Retargeting）到标准的SMPL-H骨架上，去除了手部骨骼的细微差异，保留22个核心关节点的运动信息。

为了确保训练数据的纯净，团队建立了一套详尽的过滤机制，剔除了重复、异常姿态、关节速度离群值以及存在严重滑步伪影的片段。

所有动作被重采样至30帧每秒，并进行归一化处理，将动作起始位置和朝向统一对齐，确保模型专注于学习动作本身的动力学特征而非空间位置偏差。

标注系统的精度直接决定了模型的语义理解能力。

针对视频数据，直接使用对应视频作为参考；针对3D动作数据，则通过渲染生成合成视频。

这些视频被输入到Gemini-2.5-Pro等视觉语言模型（VLM）中，生成初步的动作描述和关键词。

为了消除机器幻觉，团队对VLM的输出进行了人工校验，修正错误描述并补充缺失的动作细节。最终利用大语言模型（LLM）对文本结构进行标准化，并生成多样化的改写，构建了一个包含动作类别、持续时间及详细描述的层级化分类体系，覆盖了从基础移动到复杂社交互动的200多个细分类别。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9Y6AcVegnno9E11oktxsbkTIxPlq64sobInCBFqClF5o2IlgoTB2x4lA/640?wx_fmt=png&from=appmsg)

### 流匹配架构与大模型深度协同

HY-Motion 1.0的核心是一个基于DiT（Diffusion Transformer）的流匹配模型，它采用了类似HunyuanVideo的混合Transformer架构。

模型输入包括文本提示词和预期的动作时长，输出则是3D人体动作序列。

在动作表示上，采用了SMPL-H骨架的连续6D旋转表示法，去除了显式的速度特征和脚部接触标签，研究发现这种简化的表示反而能加速模型收敛。

模型架构设计巧妙地融合了双流与单流处理模块。

网络前端采用双流模块，分别处理动作潜在变量（Latent）和文本Token。

两者通过联合注意力机制（Joint Attention）进行交互，使得动作特征能够查询文本中的语义线索，同时保持各自模态的独立性。

随后，这些信息流在单流模块中合并，动作与文本Token被拼接成统一序列，通过并行空间和通道注意力模块进行深度的多模态融合。

为了增强文本理解，模型引入了Qwen3-8B作为文本编码器，并配合双向Token细化器（Bidirectional Token Refiner），将因果LLM特征转化为双向表示，解决了自回归模型上下文受限的问题。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YHjY8ENNyBuR2qJWNEH7E4fwR1dHf0ToQmCuVWqz991zfzubib2LNyYQ/640?wx_fmt=png&from=appmsg)

注意力机制与位置编码的设计体现了对物理规律的尊重。

为了防止扩散过程中的噪声破坏文本语义，模型实施了非对称注意力掩码：动作Token可以关注所有文本Token，但文本Token不可见动作Token。

在时间维度上，基于人体运动的局部连续性假设，采用了滑动窗口注意力机制（Window Attention），仅关注前后121帧的范围内，既捕捉了局部动态又降低了计算复杂度。

全旋转位置编码（RoPE）的应用，则为动作序列和文本描述建立了一个连续的相对坐标系统，增强了时空对应关系。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9YGtY3IRyzlibPpPTtia5gTQwz4aW7UvzDMhx0ic9iaKqdsA7LomUmM48wtw/640?wx_fmt=png&from=appmsg)

为了解决用户输入的不确定性，系统引入了一个专门的持续时间预测与提示词改写模块。

该模块由Qwen3-30B-A3B模型微调而来，负责根据用户输入的模糊指令预测动作时长，并将非结构化的自然语言转化为模型易于理解的结构化提示词。

这一设计不仅利用了LLM的常识推理能力，还通过两阶段微调（SFT和RL）强化了语义一致性和时间合理性，确保生成的动作既符合用户意图又符合物理规律。

### 实现质量与规模的平衡

HY-Motion 1.0的训练过程被划分为三个精心设计的阶段：大规模预训练、高质量微调和强化学习对齐。

这种“先规模后精细”的学习策略，有效解决了泛化能力与生成质量之间的矛盾。

大规模预训练阶段使用了超过3000小时的数据集，虽然包含部分噪声，但海量的数据让模型习得了广泛的动作先验和语义映射关系。

这一阶段模型快速学会了“如何动”，并建立了文本与姿态的鲁棒连接。

高质量微调阶段则是对模型输出分布的提纯。

训练数据切换至经过严格筛选的400小时高质量子集，学习率降低为预训练阶段的十分之一。

这一策略旨在将模型的概率密度集中在动作流形的最优模式上，不仅大幅抑制了高频抖动和滑步现象，还显著提升了对左右手区分等细粒度指令的敏感度。

实验表明，这一阶段实现了从“大致正确”到“精确平滑”的质的飞跃，且未牺牲动作的多样性。

强化学习（RL）阶段是连接统计概率与人类感知的桥梁。

首先利用DPO（直接偏好优化）算法，基于9000多对人类标注的偏好数据，让模型内化人类对动作质量的评判标准，如指令依从性和视觉真实感。

随后，引入Flow-GRPO算法，针对物理和语义约束进行显式优化。

奖励函数结合了语义检索模型（TMR）评分和物理惩罚项（如滑步漂移），迫使模型在满足严格运动学约束的同时最大化语义准确性，解决了生成模型常见的“统计上合理但物理上不可行”的问题。

### 实验结果验证

为了全面评估模型性能，研究团队构建了一个包含2000多条测试指令的评估集，涵盖六大动作类别。

通过SSA（结构化语义对齐评估）和人工评分的双重验证，HY-Motion 1.0在指令跟随能力和动作质量上均取得了显著优势。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9Yomu1WWTWd8s43PHRX6dAMV7RNG8fCia43ogZWbzVvumT9aCApttjqQQ/640?wx_fmt=png&from=appmsg)

特别是在SSAE评分中，HY-Motion 1.0达到了78.6%，远超MoMask（58.0%）和GoToZero（52.7%）。在视觉质量对比中，HY-Motion 1.0生成的动作不仅在骨骼结构上更加合理，而且极少出现其他模型常见的悬浮、穿模或非自然扭曲。

模型规模的缩放实验揭示了两条关键规律：数据规模决定语义理解的上限，而数据质量决定动作保真的下限。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMlsK8n4rl9Pcmhhp70wibz9Y0Qm5AM4ibiajuqicdj50TrtE4Av6Hnf9yxu9qCTGPZPxWBSGdich3fkx2g/640?wx_fmt=png&from=appmsg)

对比实验显示，仅在400小时高质量数据上训练的模型（DiT-0.46B-400h）虽然动作干净，但在指令理解上不如全量数据预训练的模型。

而将模型参数从0.05B扩展到1B时，指令跟随能力持续提升，但动作质量在0.46B后趋于饱和，这表明未来的提升可能更多依赖于更精细的数据工程而非单纯堆砌参数。

尽管表现优异，HY-Motion 1.0在处理极度复杂的长指令和涉及精细物体交互（HOI）的场景时仍有提升空间。

目前的训练数据主要关注人体本身的运动学特征，对于手持物体的大小、重量及接触点的物理反馈尚缺乏显式建模。

HY-Motion 1.0为高交互性、高物理精度的下一代动作生成技术打下了基础。

参考资料：

https://hunyuan.tencent.com/motion?tabIndex=0

https://github.com/Tencent-Hunyuan/HY-Motion-1.0

https://arxiv.org/pdf/2512.23464

https://huggingface.co/tencent/HY-Motion-1.0

END

点击图片立即报名👇️

  

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=11)

[![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=12)](https://mp.weixin.qq.com/s?__biz=Mzg3Mzg5MjY3Nw==&mid=2247519924&idx=1&sn=1d9ab5f154bab99bf87b8ba6539385a2&scene=21#wechat_redirect)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=13)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=14)