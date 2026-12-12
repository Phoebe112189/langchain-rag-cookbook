---
eid: 7be6a4f45070862e2102c420a46eda6ce4d15643
research_type: T2
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["strategy", "ai_supplychain"]
---
AI的Scaling时代正在进入尾声？
===================


近期不管是Dwarkesh Podcast上Ilya的访谈，还是行业前沿一些最新的论文进展与NeurIPS 的最佳论文，似乎都在揭示一个真相就是AI的Scaling 时代正在进入尾声？


这届 NeurIPS 的最佳论文名单，我看了一遍，似乎也**并不是在说“Scaling 完全没用了”**，而是在给 2018–2025 这一轮“简单堆大模型 + RLHF”的路线开一份“体检报告”：

*   哪些地方已经到 **边际收益递减 / 隐患暴露期**；

*   哪些方向还存在 **新的可扩展维度（结构、更深网络、训练动力学）**。


结合 Ilya 在 Dwarkesh 访谈里那句“**It’s back to the age of research again, just with big computers**”，这 7 篇论文确实在接近一个真相，就是“Scaling 时代”正在接近尾声，要通过scaling获得模型边际性能的提升变得越来越难了。


* * *

一、先把 7 篇论文拎成 3 条主线
------------------

按主题而不是按官方奖项看，会更清楚：

### 主线 A：对“无脑 Scaling + RLHF”的反思

1.  **Artificial Hivemind（Best Paper）**


这对未来两个东西都很要命：这篇论文在实证层面告诉你：**继续按照现在这套 RLHF + 合成数据流水线往前堆，迟早会撞到“信息熵天花板”**。

**创意 / 多样性：LLM 越来越像一个“平均值人类”，长尾观点全被削平。**

**合成数据训练：如果你再用这些“高度平均化”的 LLM 输出去训练下一代模型，训练分布的信息熵会持续下降 → 相当于在做一个“生态级别的 mode collapse”。**

_Intra-model：同一个模型对不同采样、不同时间，回答非常像。_

_Inter-model：不同家的 SOTA 模型（不同架构、不同实验室）对开放问题的回答也高度相似。_

做了一个大规模开放式问答数据集 Infinity-Chat（26K 开放式问题 + 超 3 万人类标注）。发现两个层面的**同质化**：这种“人工蜂巢思维”很大一部分来自 **RLHF / 对齐阶段的 reward model** 把“安全、无争议、平均偏好”的那一块分布压得特别重。

**2\. Does RL really incentivize reasoning capacity?（Runner-up）**

这基本在帮 Ilya 把话说完：你不能指望一个表征不够好的基座，只靠后期 RL 就“解锁智力上限”。RLVR 是在挤同一块信息海绵里的最后一点水，而不是往海绵里再灌海水。

RL 更像是在隐空间里学会“少走弯路、直接拿出自己已经会的解法”；但要让模型学会真正 OOD 的逻辑结构，主战场仍然是 **pre-training 表征质量**。做了严格控参实验，比较 base model 与 RLVR / CoT RL 后的模型。结论不是“RL 没用”，而是：**大部分提升来自“更会采样”而不是“更会推理”**。

**3\. Superposition Yields Robust Neural Scaling（Runner-up）**

从这里开始，Scaling 不再是“经验公式”，而变成“**有前提条件的物理定律**”：前提不满足（比如特征太同质、数据熵不足、RLHF 拉平分布），Scaling 的收益自然就塌了。

Scaling Law 不是玄学，是网络在“塞越来越多特征进去同一维度空间”时的统计结果；但一旦 superposition 太极端，也会带来干扰、解释性差等问题。做的是 toy model + 理论：解释 **Scaling Law 为啥看起来像“物理定律”**。

观点：网络不是“一维一个特征”，而是在有限维度里做了大量 **非正交特征叠加（superposition）**，在一定条件下可以推导出类似 “loss ∝ 1/d” 这样的反比关系。


* * *

### 主线 B：从“堆大”转向“改结构 / 改动力学”

这里是最贴近 Ilya 所说的“Age of Research”的部分：不是把模型做更大，而是**在相似计算预算下，重写 Recipe**。

**4\. Gated Attention for LLMs（Best Paper，阿里 Qwen）**

很小的改动：在 scaled dot-product attention 的输出后面，加一个 **head-specific 的 sigmoid gate**。实验：在 1.7B dense + 15B MoE 模型、3.5T tokens 上系统比较了 30 多种 gating 变体。

给原本线性的 low-rank attention 映射加了一层非线性；按 query 自适应做稀疏门控，抑制不该扩大的残差。结果：这个简单门控能同时带来：训练更稳定、允许更大的学习率；更好的 scaling 性能；长上下文 extrapolation 更好，并且 **缓解 attention sink**（那种开头 token 吃掉一堆注意力的现象）。

本质上这类工作说明：**架构级的小手术 + 训练动力学的理解，可以在“不多加算力”的前提下，把 Scaling 继续向前推一段**。这就是 Ilya 所谓“回到 research，只不过有更大的电脑”。

**5.1000 Layer Networks for Self-Supervised RL（Best Paper）**

有点反转：说明 “Scaling 结束” 不是全行业的，而是 “**某种简单 scaling 策略的天花板到了**”；其他范式（RL + SSL + 具身智能）反而刚刚拉开帷幕。

LLM 那边大家在喊“Scaling 遇到瓶颈”；

RL 这边反而刚进入自己的 **Scaling Moment（但靠的是深度 + 自监督，而不是仅仅加宽点 MLP）**。

传统 RL policy 网络一般就 2–5 层，深了就梯度断、信号稀疏。

这篇用 **自监督目标 + goal-conditioned 无奖励设定**，把网络深度做到 1024 层，在 Locomotion / Manipulation 的目标达成任务上提升 2x–50x。更重要的不是数字，而是 qualitative change：深层表征开始出现 **“涌现的目标达成策略”**，而不是简单的局部最优。

**6\. Why Diffusion Models Don’t Memorize（Best Paper）**

研究扩散模型在训练过程中的 两阶段动力学：

*   早期：迅速学到数据流形的结构 → 泛化能力主要形成于此；


*   后期：缓慢开始记忆孤立样本 → 过拟合主要在这个阶段发生。


把这个现象解释为一种 **隐式动力学正则化（implicit dynamical regularization）**：噪声调度 + 损失景观，让模型更倾向学“结构”而不是“具体样本”。

这对现实世界有两个含义：从理论上解释了为什么扩散模型在很多实验里 **不太“死记硬背”训练样本**；也给出了一个稳健操作建议：**控制训练时长 / 早停点，就可以在不改变结构的前提下获得 better generalization**。

这里的关键词是：**理解训练动力学 → 调 recipe，而不是再堆参数**。

**7\. Optimal Mistake Bounds for Transductive Online Learning（Runner-up）**

这是纯理论，把一个 30 年的 open problem（直推在线学习的 mistake bound）补完。配上上面几篇，可以看出一个趋势：**Scaling 不再等于“加 labeled data + 加参数”，而是“利用 unlabeled / self-supervised 结构，把信息效率榨满”**。

给半监督 / 自监督学习的 **“极限收益”** 一个更清晰的下界；帮你回答“多利用 unlabeled data 到底理论上能好多少”。

结论：在有大量未标注数据的情境下，可以把错误界从线性降到 √n 级别。


* * *

### 主线 C：回到“生物与历史”的两块基石

**Test of Time：Faster R-CNN**

10 年前的工作被授予时间检验奖，本质是在提醒大家：当年深度学习取代手工特征工程（Selective Search 等）的逻辑，就是：**“只要接上梯度，一切皆可学习”**。和 Gated Attention 一起看，相当于在说：**真正改变时代的架构创新，往往不是“多 10 倍参数”，而是“发现一个新的 end-to-end 可微组合方式”**。

**Sejnowski-Hinton Prize：Random Synaptic Feedback / Feedback Alignment**

这篇 2016 年的工作证明：即使反向传播的 feedback 权重是固定随机的，前向权重也可以在训练中“自动对齐”它们，从而逼近真正梯度。

对今天的暗示：深度学习不必拘泥于“生物不可能实现 exact backprop，所以不 biologically plausible”；你可以探索 **更松弛、但可实现的学习机制**。

配合 Ilya 现在在 Safe Superintelligence 做的事情，其实是在告诉你：下一阶段的“Research”不仅是工程层面的 recipe，更是“理解大脑 / 理解学习规律”层面的基础研究回归。

* * *

二、这 7 篇论文是如何给 Ilya 那句“Scaling 时代结束”做注脚的？
----------------------------------------

把 Ilya 访谈里的时间轴简单整理一下：

*   **2012–2020：Age of Research**

    CNN / RNN / attention / Transformer / RL breakthroughs。

*   **2020–2025：Age of Scaling**

    大模型 + 大数据 + 大算力，“公式非常简单、低风险”：堆 GPU 就是正解。

*   **2025 以后：Back to the age of research, just with big computers**

    规模已经很大，再 100× 不会“质变一切”，必须重新在“方法 / 架构 / 理论”上做发现。


NeurIPS 这几篇获奖论文刚好对应三个层面：

1.  **Scaling 旧范式的“副作用清单”**

    这几篇一起，把“**简单继续沿用过去 5 年的 scaling recipe**” 的边界画出来了。

    Artificial Hivemind：过度对齐 + 合成数据 = 生态级 mode collapse 风险。

    RLVR 去魅论文：把 RL 当“神奇推理放大器”是不现实的；它更多是采样器优化。

    Superposition Scaling：Scaling Law 只是某些结构下的“物理现象”，前提一旦被破坏，law 就不再适用。

2.  **新范式的“起点示例”**

    博弈的重点，从 “再加多少 GPU” 变成 “**在既有算力预算下，如何通过结构 + 动力学 + 理论把效率榨尽**”。

    Gated Attention：通过理解 attention 动力学（attention sink、低秩映射），做最小结构改动，换来更稳定、更可扩展的训练。

    1000-Layer Self-supervised RL：在 RL 场景里把深度 scaling 打开，但必须配合自监督世界模型。

    Diffusion Dynamics：通过分析训练动力学，给出“不 memorization” 的机制解释和操作准则。

    Transductive Mistake Bounds：为“如何利用 unlabeled data 到极限”提供理论下界。

3.  **回到“世界怎么工作的”**

    这和 Ilya 现在的强调完全对应：模型已经“足够大”，但 泛化比人差得多；下一个阶段必须是理解“泛化的物理 / 生物机制”，而不是继续盲目扩表。Faster R-CNN 与 Feedback Alignment 两个奖项，某种意义上是在说：深度学习最强的时候，从来不是模型最大的时候，而是我们第一次找到“世界 / 视觉 / 大脑”真正规律的那些时刻。


* * *


---

三、这个判断在提醒什么？
------------

换成很实在的视角：

### 1\. 数据与分布：不要再把“更多样本”当唯一武器

合成数据 ≠ 免费午餐，如果源模型高度同质，我们只是把“平均人类”的偏见重复写 N 遍；对于开放式任务，需要设计能衡量 **输出多样性 / 长尾质量 / 个体偏好差异** 的基准，而不只是平均分。真正的泛化很多时候来自训练动力学（比如噪声 schedule），而不是数据量超大；未来围绕“数据版权 / 记忆与泛化边界”的争论，会越来越依赖这种**动力学层面**的理论。

### 2\. 模型与架构：规模相近的情况下，谁的 Recipe 更聪明？

许多“训练不稳 / sink token / 长上下文塌陷”的问题，可以通过 **非常局部的结构改动** 来解决；这类工作对工业界极具价值，因为它几乎是“drop-in replacement”。在 RL 这种传统上偏浅层的领域，**深度本身就是一个还没被用完的 scaling 维度**；但要开启它，你必须引入 **自监督世界模型 / 辅助目标**，否则梯度与信号撑不住。

如果把 2018–2025 的 LLM 热潮比作一次“大炼丹”：

这几年我们已经证明：**Scaling 非常有效，但不是无限有效**。NeurIPS 2025 的这几篇获奖论文，在不同维度上给出了同一个答案：

> 再往前走，不能再靠“多几倍 GPU”来当默认路线了。 需要的是：理解分布、理解架构、理解训练动力学、理解泛化极限。

换成 Ilya 的话就是：

> 时代没有从 Scaling 退回“什么都没有”， 而是从“只有 Scaling”回到了“Research + 大算力”并重。

全文完。
