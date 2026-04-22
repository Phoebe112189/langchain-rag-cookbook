---
eid: 7476a5fae18b
is_stale: false
matched_chains:
- storage:Samsung
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIX7trNvncQHFE2B2bJ928lzFEBdzkKehtYyEfHLBibMM5PK4u4WQP9arv5OO87kuhsz44Y7Qk00rg/0?wx_fmt=jpeg)

少即是多：微型网络的递归推理
==============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Alexia Jolicoeur-Martineau

  

在这篇新论文中，我提出了微型递归模型 (TRM)，这是一种递归推理模型，它使用一个 7M 参数的微型神经网络，在 ARC-AGI-1 和 ARC-AGI-2 上分别取得了 45% 和 8% 的惊人成绩。认为必须依赖某些大公司花费数百万美元训练的大量基础模型才能在困难任务上取得成功的想法是一个陷阱。目前，人们过于注重利用 LLM，而不是设计和拓展新的方向。对于递归推理，事实证明“少即是多”：你并不总是需要增加模型大小才能让模型推理和解决难题。一个从头开始预训练的微型模型，自我递归并随时间更新其答案，可以在不花费太多资金的情况下实现很多目标。

这项工作源于我了解到最近创新的分层推理模型（HRM）。我惊讶于一种使用小型模型的方法竟然能在像 ARC-AGI 竞赛这样的高难度任务上取得如此优异的成绩（达到了 40% 的准确率，而通常只有大型语言模型才能与之匹敌）。但我一直认为它过于复杂，过于依赖关于人脑的生物学论证，而这种递归推理过程可以得到极大的简化和改进。微型递归模型（TRM）将递归推理简化为其核心本质，最终与人脑无关，不需要任何数学（不动点）定理，也不需要任何层次结构。

请参阅论文以了解更多详细信息。

### TLDR

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIX7trNvncQHFE2B2bJ928lNsh1EAmibIM3iaO1m1OgcOoYvmkJmL21Vo2b48kbTI7YdsXVAnHA4Mlw/640?wx_fmt=png&from=appmsg)

微型递归模型 (TRM) 使用微型网络递归地改进其预测答案 y。它从嵌入的输入问题 x、初始嵌入答案 y 和潜在 z 开始。在最多 K 个改进步骤中，它会尝试改进其答案 y。具体步骤如下：i) 给定问题 x、当前答案 y 和当前潜在 z（递归推理），递归地更新 n 次潜在 z；然后 ii) 给定当前答案 y 和当前潜在 z 更新其答案 y。此递归过程使模型能够以极其高效的参数方式逐步改进其答案（可能能够解决先前答案中的任何错误），同时最大限度地减少过拟合。

  

结果
--

  

---

继Wang 等人之后（2025），我们在以下数据集上测试了我们的方法：Sudoku-Extreme （Wang et al.，2025）、迷宫困难（Wang 等人，2025)、ARC-AGI-1 （Chollet、2019）和 ARC-AGI-2 （Chollet 等人，2025)。结果列于表4和表5中。超参数详见“超参数和设置”一节。数据集如下所述。

Sudoku-Extreme 包含极其困难的数独谜题（Dillion，2025；Palm等人，2018; 公园，2018）（9x9 网格），其中仅使用 1K 个训练样本来测试小样本学习。测试在 423K 个样本上进行。Maze-Hard 由Lehnert 等人的程序生成的 30x30 个迷宫组成（2024)的最短路径长度大于 110；训练集和测试集均包含 1000 个迷宫。

ARC-AGI-1 和 ARC-AGI-2 是涉及奖金的几何谜题。每个谜题都设计得对人类来说很容易，但对当前的人工智能模型来说却很难。每个谜题任务包含 2-3 个输入输出演示对和 1-2 个待解决的测试输入。最终得分计算为两次尝试生成正确输出网格时所有测试输入的准确率。最大网格尺寸为 30x30。ARC-AGI-1 包含 800 个任务，而 ARC-AGI-2 包含 1120 个任务。我们还使用了来自密切相关的 ConceptARC 数据集（Moskvichev 等人，2023)。我们提供了 ARC-AGI-1 和 ARC-AGI-2 在公共评估集上的结果。

虽然这些数据集规模较小，但为了提升泛化能力，我们采用了大量的数据增强技术。Sudoku-Extreme 对每个数据样本使用 1000 次改组（在不违反数独规则的情况下）进行数据增强。Maze-Hard 对每个数据样本使用 8 次二面体变换。ARC-AGI 对每个数据样本使用 1000 次数据增强（颜色置换、二面体组和平移变换）。二面体组变换包括随机 90 度旋转、水平/垂直翻转和反射。

从结果中可以看出，未启用自注意力机制的 TRM 在 Sudoku-Extreme 上获得了最佳的泛化效果（87.4% 的测试准确率）。同时，启用自注意力机制的 TRM 在其他任务上表现出色（可能由于归纳偏差以及 MLP 在 30x30 大型网格上的容量过大）。启用自注意力机制的 TRM 在 Maze-Hard 上获得了 85.3% 的准确率，在 ARC-AGI-1 上获得了 44.6% 的准确率，在 ARC-AGI-2 上获得了 7.8% 的准确率（参数数量为 7M）。这显著高于 HRM 使用 4 倍参数（27M）获得的 74.5%、40.3% 和 5.0% 的准确率。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIX7trNvncQHFE2B2bJ928lkHTKwFRxibo3AuRQ9dzGR45ZvdaUztqU2uGCRBtLCnJ9h8PdcSG7Jlg/640?wx_fmt=png&from=appmsg)

  

论文: https://arxiv.org/abs/2510.04871  

代码:  https://github.com/SamsungSAILMontreal/TinyRecursiveModels