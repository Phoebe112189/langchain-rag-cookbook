---
eid: ac70f0f60bca
is_stale: false
matched_chains:
- alibaba
- breakthrough:embodied:世界模型
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:21'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj503ib9EQVvPgT1ucFpS2FFRuZaD5hkUGEzRDXsbWJR6U2qDIVcvjpaHQ/0?wx_fmt=jpeg)

毫无遗憾的 LoRA
==========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

John Schulman

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5sicTElbve3wOIBjGcMMhSQcQpZHShPAdFOsDMSFEPvIcse1wWEvF2JQ/640?wx_fmt=png&from=appmsg)

当今领先的语言模型包含多达一万亿个参数，并已基于数十万亿个词法单元进行预训练。基础模型的性能会随着规模的扩大而不断提升，因为这些数万亿的参数对于学习和表征人类书面知识中的所有模式至关重要。

相比之下，后训练涉及的数据集较小，通常侧重于较窄的知识领域和行为范围。用太比特（TB）的权重来表示千兆比特或兆比特训练数据的更新似乎有些浪费。这种直觉催生了参数高效微调（PEFT），它通过更新一组小得多的参数来调整大型网络。

领先的 PEFT 方法是低秩自适应 (LoRA)。LoRA 将原始模型中的每个权重矩阵 W 替换为修改后的版本

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5nMiaVtWjbicV6k6aZibBr3f1FeHiamtiaWl1T9HfIZkmKs4C5QksZTcZtlQ/640?wx_fmt=png&from=appmsg)

其中 B 和 A 是矩阵，它们的参数总数远少于 W，并且γγ是一个恒定的比例因子。实际上，LoRA 通过微调创建了一个低维表示来表示更新。

LoRA 可能在后期训练的成本和速度方面具有优势，并且还有一些操作方面的原因使其优于完全微调（以下简称 FullFT）：

*   **多租户服务。**由于 LoRA 在训练适配器（即 A 和 B 矩阵）的同时保持原始权重不变，因此单个推理服务器可以在内存中保存多个适配器（不同模型版本），并以批量方式同时从它们中进行采样。\[Punica：多租户 LoRA 服务（Chen、Ye 等人，2023）\]现代推理引擎（如 vLLM 和 SGLang）实现了此功能。
    
*   **用于训练的布局大小。**在微调整个模型时，优化器状态需要与原始权重一起存储，通常精度更高。因此，FullFT 通常需要比从同一模型采样多一个数量级的加速器，因此布局也有所不同。\[对于训练，除了存储权重之外，我们通常还需要存储所有权重的梯度和优化器矩；此外，这些变量的存储精度（float32）通常高于用于存储推理权重的精度（bfloat16 或更低）。\] 由于 LoRA 训练的权重和占用的内存都少得多，因此它只需在比采样略大的布局上进行训练即可。这使得训练更容易，而且通常也更高效。
    
*   **易于装载和转移。LoRA**适配器的存储重量更少，因此安装或在机器之间转移更加快捷方便。
    
      
    

这些原因足以解释自 2021 年原始 LoRA 论文发表以来 LoRA 日益流行的原因。\[ LoRA：大型语言模型的低秩自适应（Hu 等人，2021 年）\] 然而，文献中尚不清楚 LoRA 相对于 FullFT 的表现如何。

人们一致认为，LoRA 在类似于预训练的环境中表现不佳，\[ LoRA 学得少，忘记也少(Biderman et al, 2024)\] 即那些数据集非常大，超出了 LoRA 参数存储限制的数据集。但对于训练后典型的数据集大小，LoRA 拥有足够的容量来存储必要的信息。然而，这并不能保证样本效率和计算效率。问题是：_LoRA 能否达到完全微调的性能？如果可以，那么在什么条件下？_

在我们的实验中，我们发现，当我们正确掌握一些关键细节时，LoRA 的学习效率与 FullFT 相同，并实现了相同的最终性能。

对于 LoRA 来说什么重要
--------------

  

---

本文涵盖了我们进行的一系列监督微调和强化学习实验，旨在确定 LoRA 在何种条件下能够达到 FullFT 的效率。为此，我们做了一些与之前 LoRA 实验不同的事情：

*   我们研究了训练集大小和 LoRA 参数数量之间的一般关系，而不是关注特定的数据集和任务。
    
*   在监督学习中，我们测量对_数损失_，而不是采用基于抽样的评估方法，同样是为了追求通用性。对数损失测量可以在训练步骤和训练参数的范围内提供清晰的结果和缩放规律。
    
      
    

我们发现：

*   对于中小型指令调整和推理数据集的监督微调，LoRA 的表现与完全微调相同。
    
*   对于超出 LoRA 容量的数据集，LoRA 的表现不如 FullFT。LoRA 的损失函数并非达到一个明确的下限，而是导致训练效率下降，这取决于模型容量与数据集大小之间的关系。
    
*   在某些情况下，LoRA 对大批量的容忍度低于完全微调——批量大小超过某个值后，损失会更大。这种损失不会通过提高 LoRA 秩来减轻；它是矩阵乘积参数化的一个特性，其训练动态与优化原始权重矩阵不同。
    
*   即使在小数据设置下，LoRA 在应用于所有权重矩阵（尤其是 MLP 和 MoE 层）时也能表现更佳。即使我们通过对仅注意力模型 LoRA 使用更高的秩来匹配可训练参数的数量，仅注意力模型 LoRA 的表现仍然不佳。
    
*   即使等级较小，LoRA 在强化学习方面的表现也与 FullFT 相当。我们发现强化学习所需的容量非常低，这是我们基于信息论证所预期的结果。
    
      
    

我们还研究了 LoRA 使用的超参数相对于完全微调对其学习率的影响。我们考察了超参数中的一些不变性，例如初始尺度和乘数，并解释了为什么 1/r 预因子使得最佳学习率 (LR) 大致与秩无关。我们还通过实验展示了 LoRA 的最佳学习率与 FullFT 的最佳学习率之间的关系。

我们的实验结果表征了一种“低遗憾状态”，其中 LoRA 在数据集大小和 LoRA 参数方面的表现与 FullFT 相似。我们发现，该状态涵盖了大多数训练后场景，为在许多应用中使用高效的微调打开了大门。

方法和结果
-----

  

---

我们设计了实验，以详细测量 LoRA 与 FullFT 在各种条件下的相对性能。以下是我们实验设置的一些细节：

*   我们将 LoRA 等级改变了三个数量级，等级在 1 到 512 之间，并将其与完全微调进行了比较。
    
*   为了消除使用次优学习率可能带来的混淆，我们扫描了每个实验条件下的学习率 (LR)。我们采用了恒定学习率方案（无预热或冷却）。
    
*   我们的实验使用了 Llama 3 系列模型\[ Llama 3 模型群（Dubey 等人，2024 年）\] 和 Qwen3 模型 \[ Qwen3 技术报告（Qwen 团队，2025 年）\]，包括混合专家（MoE）模型。
    
*   主要监督学习实验使用了 Tulu3 \[Tulu 3：突破开放语言模型后训练的前沿（Ivison 等人，2024 年）\] 和 OpenThoughts3 \[OpenThoughts：推理模型的数据配方（Guha 等人，2025 年）\] 数据集，分别侧重于指令遵循和推理。这两组数据集在范围、结构和应用方面存在显著差异，这支持了我们结果的普遍性。
    
*   我们的 RL 实验使用数学推理任务，以答案正确性作为奖励。
    
      
    

### LoRA排名

###   

我们在 Tulu3 数据集和 OpenThoughts3 数据集的一个子集上进行了单轮训练。对于每个数据集和模型大小，我们扫描了 LoRA 的等级和学习率。在下图中，我们为每个等级绘制了一条彩色线，该线是通过在每个训练步骤中对所有学习率取逐点最小值得到的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5e3bBsWHttCpKw1LpY5YTiaX5NDtwMy3oMpHicrY4J1OKpxur6bLb42ibg/640?wx_fmt=png&from=appmsg)

Tulu3 和 OpenThoughts3 数据集上不同等级的 LoRA 训练曲线。FullFT 和高等级 LoRA 具有相似的学习曲线，损失随步长的对数线性下降。当适配器容量耗尽时，低等级 LoRA 会脱离最小损失曲线。在下图（1B 模型）中，高等级 LoRA 在一个数据集上的表现优于 FullFT，而在另一个数据集上则更差。由于训练动态或泛化行为的差异，LoRA 在不同数据集上的表现可能存在一些随机差异。

我们发现，FullFT 和高秩 LoRA 具有相似的学习曲线，损失随步数的对数线性下降。中秩和低秩 LoRA 在某个与秩相关的步数阈值处偏离最小损失学习曲线。直观地讲，当适配器容量耗尽时，学习速度会减慢，而容量耗尽又由秩决定。

接下来，我们绘制损失随 LR 变化的方式，以检查我们的扫描是否涵盖了每个等级的最佳学习率。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5t7TmcNAOqRgLG7bh489yf2RnaicdgIE9hf7tRQ3wRzLiaUfwBp88WgWg/640?wx_fmt=png&from=appmsg)

Tulu3 上不同 LoRA 等级的学习率与最终损失的关系。高等级 LoRA 和 FullFT 的最小损失大致相同。LoRA 的最佳学习率高出 10 倍。

我们发现 FullFT 的最佳学习率比高等级 LoRA 低 10 倍。\[请参阅 Biderman 等人 (2024) 的图 S1，其中进行了抽样评估实验，发现了类似的 10 倍比率。\] 我们稍后会在讨论 LoRA 超参数时再次讨论这个问题。

对于所有不同等级的 LoRA 运行，其最优 LR 似乎相似；下文我们将对此发现进行理论解释。然而，这似乎存在一定的等级依赖性，等级 1 的 LoRA 的最优 LR 低于等级较高的 LoRA。在等级 4 和等级 512 之间，最优 LR 的变化幅度小于 2 倍。

### 批次大小效应

###   

我们发现，在某些情况下，LoRA 对大批量的容忍度不如 FullFT。性能差距会随着批量大小的增大而增大，且与等级无关。在接下来的实验中，我们使用了 OpenThoughts3 中一个包含 10,000 个示例的小子集。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5lSkPmuIDfVCI8WZtN1PdzFt0Fj08XFJNrADnchbFxIhAXUJ8ictVANA/640?wx_fmt=png&from=appmsg)

批次大小对 LoRA 与 FullFT 性能的影响。左图：不同批次大小的学习曲线显示，在大批次大小下，LoRA（虚线）和 FullFT（实线）之间存在持续的差距。右图：最终损失与批次大小的关系表明，LoRA 因增加批次大小而付出的代价更大。

图 3 左侧的图表显示，在大批量下，LoRA（虚线）和 FullFT（实线）学习曲线之间存在持续的差距。对于 32 这样的小批量，差距较小，并且随着时间的推移而缩小。

右图绘制了最终损失随批次大小的变化。我们发现，随着批次大小的增大，LoRA 与 FullFT 的损失差距越来越大。

大批量下的学习差距似乎并不取决于秩，而是 LoRA 的一个特性。可能的原因是，矩阵乘积参数化 (BA) 在该数据集上的优化动态不如全矩阵 (W) 有利。然而，LoRA 和 FullFT 都在较小的批量下实现了最佳损失，因此这种差距在实践中可能并不那么重要。

LoRA 的应用层
---------

  

---

我们研究了将 LoRA 应用于网络不同层的效果。Hu 等人的原始论文建议仅将 LoRA 应用于注意力矩阵，随后的许多论文也纷纷效仿，但最近的趋势是将其应用于所有层。\[与我们的结果类似，QLoRA 论文也发现 LoRA 的表现比 MLP 或 MLP+attention 差，尽管他们发现 MLP+attention > MLP > attention，而我们发现前两者大致相等。\] 确实，将 LoRA 应用于所有层，尤其是 MLP（包括 MoE）层时，我们取得了更好的结果。事实上，将 LoRA 应用于注意力矩阵，除了将其应用于 MLP 之外，并没有显示出额外的好处。\[Biderman 等人（2024）获得了类似的结果，仅注意力的 LoRA 并没有比仅 MLP 提供额外的好处。\]

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj58ichcMLpPNtibM2C3L9FgIqkanZI1iaxcemlboYz7pveJjJapb2jwlxBg/640?wx_fmt=png&from=appmsg)

仅使用注意力机制的 LoRA 性能显著逊于仅使用多层感知器的 LoRA，并且无法在 LoRA-on-MLP 的基础上进一步提升性能。这种效应在密集模型 (Llama-3.1-8B) 和稀疏 MoE (Qwen3-30B-A3B-Base) 中均有体现。

LoRA 仅使用注意力模型的表现不佳，并非因为参数较少。在本例中，尽管参数数量大致相同，但秩为 256 的仅使用注意力模型的表现却不如秩为 128 的仅使用 MLP 模型。（请比较下表中的粗体数字。）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5kibZrOvXvKbfmTqicV5MNAohORwtgnc1SFLTUaEWcBT6o8ice5ACeWUxw/640?wx_fmt=png&from=appmsg)

Llama-3.1-8B 上的 LoRA 参数计数

在 MoE 实验中，我们针对每位专家训练了单独的 LoRA，每个专家的排名等于总排名除以活跃专家的数量（对于 Qwen3 MoE，等于 8）。这种缩放使 MoE 层和其他层的 LoRA 参数与 FullFT 参数的比率保持一致。

我们进行了类似的实验，比较了另外两种设置下的不同 LoRA 层：(1) 在 OpenThoughts3 数据集的一小部分（秩为 256）上进行监督学习；(2) 在 MATH 数据集上进行强化学习。我们将在下一节中描述实验设置。在这些设置下，仅使用注意力机制的 LoRA 的表现也逊于仅使用 MLP 的 LoRA（其性能与 MLP+注意力机制相似）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj51dnBDIjShXHadNicUfJ2xibVXhhkbEzFaffqgkPpUQJeibH1pxgnHfJNw/640?wx_fmt=png&from=appmsg)

当我们将 LoRA 应用到不同的层时，学习率与最终损失或奖励的关系。

### 强化学习

###   

我们实验的一个重要发现是，在运行强化学习的策略梯度算法时，即使等级低至 1，LoRA 的学习性能也完全匹配 FullFT。

对于这些实验，我们使用了具有重要性采样校正的基本策略梯度算法；

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5qQGSomvT4RdwnicFhYRP7T1wQOGic4DorFvj3psibtulic6wkicYFDQuI1w/640?wx_fmt=png&from=appmsg)

\[看看你的高效 RL 框架如何秘密地为你带来离线策略 RL 训练\] 我们采用了类似 GRPO 的居中方案 \[DeepSeekMath：突破开放语言模型中数学推理的极限（Shao 等人，2024 年）\] 我们对每个问题进行多次完成抽样，并减去每组的平均奖励。

图 6（下图）显示了 MATH 上的 LR 扫描 \[使用 MATH 数据集测量数学问题解决能力（Hendrycks 等人，2021 年）\] 和 GSM \[GSM8K：训练验证者解决数学应用题（Cobbe 等人，2021 年）\] 数据集，并使用每个数据集的典型超参数。我们使用了 Llama-3.1-8B 基础模型，因为 Qwen2.5 和 Qwen3 已使用数据进行预训练，从而提升了它们的数学性能，正如 Qwen 技术报告所述 \[Qwen2.5 技术报告（Qwen 团队，2024 年）\] 。这使得仅在 RL 期间测量所学内容变得更加困难。

LoRA 显示出更广泛的高性能学习率，并达到与 FullFT（黑线）相同的峰值性能，至少在 RL 的噪声所提供的精度限制内。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5sMt1q0LydCzYfJwee5IpL9YkdicwbdZd3WjGD9meibXib5asup5WA6WIA/640?wx_fmt=png&from=appmsg)

在小学数学（GSM，左）或 MATH（右）数据集上进行 RL 时的学习率与最终奖励（准确度）的关系。

这一结果在信息论证中是可以预见的。监督学习每回合可以提供 O(token 数量) 个比特。相比之下，在策略梯度方法中，学习由优势函数驱动，每回合仅提供 O(1) 个比特。当每回合包含数千个 token 时，强化学习在训练中吸收的每个 token 的信息量比监督学习少约 1000 倍。

根据我们的实验，我们可以使用更精确的数字。在数学示例中，我们训练了约 10,000 个问题，每个问题 32 个样本。假设每次完成训练只产生一个比特的信息，那么整个训练过程只需要吸收 320,000 个比特。Llama-3.1-8B 的 Rank-1 LoRA 已经拥有 300 万个参数。\[我们通过加总排名来计算rank·din（对于矩阵 A）和rank·dout（对于 B）遍及模型中的所有权重矩阵。\] 几乎是这个数字的10倍。即使在Rank-1的情况下，LoRA也有足够的容量来吸收训练期间提供的所有信息。

作为另一个比较点，DeepSeek-R1-Zero经过了 530 万次训练训练共进行了 10,400 个步骤，每个步骤包含 32 个独特的问题，每个问题采样 16 次。，对应 5.3M 比特信息。这比低秩 LoRA 中的参数数量要少，我们预测 LoRA 可以复制其结果。

为了进一步验证 LoRA 在推理 RL 中的有效性，我们在 DeepMath 数据集上使用 Qwen3-8b-base 进行了更大规模的实验 \[DeepMath-103K：用于推进推理的大规模、具有挑战性、去污染且可验证的数学数据集（He 等人，2025 年）\] 因为它比 MATH 数据集大得多，而且通常包含更难的问题。为了加快实验速度，我们将训练和评估样本的长度限制为 8192 个 token。这个样本长度允许回溯和推理，但相对于更长的思路链，性能会受到限制。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj51ueMQvAwcPib0gBAzamy5JZsoqAvQP1CAB7ANZvtHpOylNRQ2nYvsJA/640?wx_fmt=png&from=appmsg)

使用 Qwen3-8b-base 在 DeepMath 数据集上进行实验。左图展示了不同等级和完全微调的学习曲线。对于每种设置，我们展示了最佳学习率，从而获得最高的最终性能。右图展示了学习率与最终性能的关系图。与我们之前的数学实验一样，LoRA 似乎拥有更宽的接近最优学习率峰值。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5n4jrm6UMFRibubd99v3ZI201yQiaVnCiaiaPlNZAjzlxZrGXA8RLLUrOZg/640?wx_fmt=png&from=appmsg)

使用 Qwen3-8b-Base 在 DeepMath 数据集上进行实验的附加图表。左图显示了 AIME 测试集上的基准分数，该测试集比训练集更具挑战性。右图显示了训练步骤中的思路链 (CoT) 长度，这可以被视为学习推理的标志。

我们观察到，在为每种设置选择最佳学习率时，对于不同规模且完全微调的 LoRA，训练过程几乎完全相同。此外，在 AIME 2024 和 AIME 2025 的保留问题上评估模型时，我们也发现了类似的发现。此外，我们在 LoRA 和完全微调运行中观察到了类似的定性行为：两者都发展出了高级推理行为，例如回溯、自我验证和上下文探索，这在模型连接时间 (CoT) 的延长中可见一斑。

设置 LoRA 超参数
-----------

  

---

LoRA 应用的一大障碍是必须选择最优超参数，这与针对 FullFT 优化的超参数不同。在本节中，我们将揭示这个问题并非乍看起来那么棘手，并讨论我们在超参数选择方面的发现。

### 最佳学习率和排名

###   

按照 Hu 等人的观点，我们考虑对 LoRA 进行以下参数化：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5icgF5yncoFlMUHUsYUSd5Pia1YP98fQpiaiajWyHe4GAkCMMlZCanmaE9A/640?wx_fmt=png&from=appmsg)

在哪里r是 LoRA 等级，α是 LoRA 缩放因子，并且一个，B是 LoRA 权重矩阵（秩r）。我们使用α\=32对于本文中的实验，遵循其他实现的标准实践。

这1/r缩放因子使得最佳学习率与秩几乎无关。事实上，一个更强的条件成立——无论秩如何，学习曲线在训练开始时完全相同。这种效果非常显著，在我们的实验中，不同秩的学习曲线如此接近，以至于我们担心存在错误导致秩参数被忽略。因此，在短期训练方案中，最佳学习率也与秩无关。然而，正如我们在上文学习率与损失图（图 2）中所展示的，在长期训练方案中，最佳学习率具有一定的秩依赖性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5IHjLKsLvwHDhlHdaicmMLTS5hNZeutkWicObLOQlHsV8yu7qrB0qhibDg/640?wx_fmt=png&from=appmsg)

这些图展示了训练初期，相同学习率下不同等级的学习曲线的差异。左侧展示了学习曲线。右侧展示了等级 16 和 256 之间的差异，该差异随着时间的推移而增大。奇怪的是，在最初几步中，该差异为负（尽管很小），因此图中缺少了这部分曲线。

我们可以通过观察第一次训练更新后 LoRA 矩阵的预期更新来部分解释这一结果。我们可以将 LoRA 乘积BA视为作为总和r rank-1的外积：  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5fw1D7Yw8gzSLCcNHAF617MCJkRtMS771OxUYptpgFQ977ATK3pRyBw/640?wx_fmt=png&from=appmsg)

我们定义  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj58NZnQDDKd7v3uzHGvZibVichN01Rv3ak0iaT5HgEvSe3Wf7F08Uf07WiaQ/640?wx_fmt=png&from=appmsg)

这里，∂Loss/∂Δi 对所有i来说都是一样的；然而梯度∂Loss/∂bi 和∂Loss/∂ai将取决于初始化（例如，∂Loss/∂bi取决于ai）。由于ai和bi不依赖于rank，因此  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5jiaVwHa0P9TR5Be1FAyg4tweJ8zK2zHiaUZrFFeCkreGwY2ImQCkkrsg/640?wx_fmt=png&from=appmsg)

对所有人来说都是一样的并且不依赖于秩。在训练的第一步，这些项的预期更新是相等的，并且与秩无关。因此

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5QuADryU7qMe2COXq20ZV6BqhDBiahxkzLzpnTHzlR4LIyxGSjuIicRYw/640?wx_fmt=png&from=appmsg)

只是一个样本平均值r具有相同期望的项，因此平均值的期望，即对适配器（1 / r ）BA的改变，不依赖于等级。

### 参数化不变性

###   

有四个超参数可能适用于 LoRA：

1.  比例因子α出现在α / r。
    
2.  下投影矩阵A的学习率，LRA
    
3.  上投影矩阵B的学习率，LRB
    
4.  矩阵A的初始化尺度，initA。对于随机初始化，这是A的初始元素的标准差。矩阵B初始化为零，因此无需定义initB。
    
      
    

调整四个不同的参数似乎很繁琐。然而，训练动态中的不变性意味着其中两个参数是多余的，而学习行为由这两个参数决定。我们通过以下几点来证明这种不变性：在使用 Adam 进行训练时，ε\=0， 这\[我们可以将此结果扩展为ε\>0；我们需要将其缩放1/ q因为梯度是根据该因子缩放的。\] 优化过程对于以下双参数变换是不变的。

对p,q \> 0：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5M8lAaJ0VZwvESPPDYvXWFBpVRUz3un7KmFMUBuvOjlQybNEBR7f1Cw/640?wx_fmt=png&from=appmsg)

由于四个自由度中的两个不影响学习过程，我们只剩下一个二维参数空间。我们可以为这个二维空间选择不同的基，例如下面这个，它更容易理解：

*   α⋅initA⋅LRB。这决定了初始更新的规模，或者说，学习曲线的初始斜率。由于B初始化为零，LRA以及初始更新A无关紧要。
    
*   intA/LRA。由于 Adam 更新了A大约LRA在每一步中，这个时间尺度参数决定了显著改变所需的步骤数一个一个远离其初始状态。
    
      
    

我们可以在此基础上重新解释之前关于 LoRA 的一些研究建议。

LoRA+ \[LoRA+：大型模型的高效低秩自适应（Hayou 等人，2024 年）\] 建议使用不同的LR对A和B，对B有更高的效率. 用我们上述的基础来表达，增加LBB相当于增加initA/LRA以便A较长时间尺度上的变化。

Unsloth 的 LoRA 超参数指南建议使用更高的α对于高rank的 LoRA，例如通过避免1/r缩放。这也相当于增加initA/LRA. 当我们增加α，LRA和LRB为了获得相同的更新大小，需要降低补偿。这反过来又使得LRA相对于较小的initA。

`peft`在我们的实验中，我们使用了 Huggingface库中使用的标准参数化 \[PEFT：最先进的参数高效微调方法（Mangrulkar 等人，2022 年）\] Hu 等人提出：A的均匀分布有规模  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5Je2tCeLCMIArNfvnffRsfb7ialPHnf0qK6YdnicHJjuWHpaia87BSrcew/640?wx_fmt=png&from=appmsg)

B进行零初始化，两者的 LR 相同，并且α\=32。我们无法在实验中改进这些超参数。

### LoRA 与 FullFT 的最佳学习率

###   

我们的实验表明，在同一应用中，无论是监督学习还是强化学习，LoRA 的最佳学习率始终是 FullFT 的 10 倍。这在每个性能（损失或奖励）与学习率的 U 形图中都得到了体现。这一观察结果应该可以使学习超参数从 FullFT 迁移到 LoRA 更加简单。

我们目前还没有充分的理论解释这一观察结果。我们可以尝试从以下事实推导出这一结果：最优 LoRA LR 与秩无关，且满秩 LoRA 与 FullFT 直接可比。该分析表明，LR 比率等于模型隐藏层大小除以2⋅α，这与独立于基础模型的最佳比率固定为 10 的经验结果不符。

为了进行实证分析，我们在 Tulu3 数据集上对 14 种不同的 Llama 和 Qwen 模型进行了 LR 扫描，分别针对 LoRA 和 FullFT 进行测试。基于这些扫描结果，我们拟合了一个函数，该函数基于模型的隐藏层大小以及 Llama 或 Qwen 的指标来预测最佳学习率。使用的函数形式如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5ib8PevN9k0gkgYK54PG019NZT1sqruuGY3iaGkYsEooZppISWkCZGKBg/640?wx_fmt=png&from=appmsg)

在这里：

*   MLoRA 是使用 LoRA 时应用的乘数（如果是 FullFT，则为 1）
    
*   model pow 是指数调整，针对每个模型源（Llama 和 Qwen）分别计算
    
*   LoRA pow是 LoRA 的额外指数调整
    
*   hidden size 是模型残差流的维度。
    
      
    

我们根据扫描数据，使用线性插值法预测损失，从而计算出预测学习率，并通过将 14 个问题的预测损失相加来评估参数。优化后发现，LoRA 的乘数为 FullFT 的 9.8，并且 Qwen3 和 Llama 模型对 hidden\_size 的依赖性不同，但 LoRA 学习器对 hidden\_size 的依赖性与 FullFT 学习器相同，即优化结果LoRA pow \=0。

### 短期和长期的学习率

###   

LoRA 的典型初始化过程会创建一个隐式的有效学习率变化时间表。这会导致短期和长期训练运行之间存在差异，并且学习曲线的形状与 FullFT 相比也存在一些差异。

在训练开始时，B初始化为零。而B非常小，变化一个一个对适配器的影响可以忽略不计B一个学士学位并将其添加到原始网络权重中。B变得更大，更新到A开始对网络输出产生更大的影响，随着训练过程的有效学习率增加，B达到A在规模上。我们发现，在 Tulu3 和 OpenThoughts 数据集上进行完整训练运行后，B矩阵最终具有比A大的矩阵。

这意味着，对于较短的训练周期，最佳 LR 应该设置得更高。初步证据表明，对于较短的训练周期，最佳乘数应为 FullFT 的 15 倍左右。\[根据传闻证据，较高的乘数在约 100 步左右时有效。\] 在更长的运行时间内收敛到前面提到的 10 倍乘数。

讨论
--

  

---

我们希望超越我们的实证结果，讨论一些与 LoRA 性能和适用性相关的更广泛的考虑因素，这些因素将引起研究人员和建设者的兴趣。

首先，让我们更深入地研究我们的主要结果，即 LoRA 的表现与完全微调相似的两个条件：

1.  LoRA 应用于网络的所有层，尤其是包含大部分参数的 MLP/MoE 层。
    
2.  当不受容量限制时，LoRA 效果很好，即可训练参数的数量超过要学习的信息量，这可以根据数据集大小来估计。
    
      
    

当满足 (1) 时，我们在训练开始时会获得与 FullFT 类似的学习动态。然后，根据 (2)，LoRA 会继续保持与 FullFT 类似的状态，直到达到容量极限。

### 为什么所有层都需要 LoRA

###   

正如我们之前所展示的，如果我们只将 LoRA 放在注意力层上，即使在微小数据范围内，我们的学习速度也会变慢。

一种可能的解释是，将经验神经正切核 (eNTK) 视为进行少量微调时发生的情况的近似值，遵循 Malladi 等人的观点。\[基于核的语言模型微调(Malladi et al, 2022)\] eNTK 基于梯度的点积，具体来说就是梯度 gi 为  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5Sv35XattziapVERILfyI8DtQeyMAT1llEqBDLKRdQicAkqvb2AuZ7ztw/640?wx_fmt=png&from=appmsg)

和  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5GOiaJQUj4sm7hsBz4JYFkByvlGMhTmAJ8BkEC8x3iaUMjywpQJcYgFUA/640?wx_fmt=png&from=appmsg)

因此，参数最多的层通常对核函数的影响最大。论文还指出，当训练所有层时，LoRA 的 eNTK 与完全微调的 eNTK 大致相同。因此，LoRA 训练≈ eNTK(LoRA)≈ eNTK(FullFT)≈ FullFT。近似eNTK(LoRA)≈ eNTK(FullFT) 只有当我们将 LoRA 应用于包含构成点积的大部分参数的层时，才成立。

### 监督学习和强化学习需要多少容量？

###   

过去的工作 \[语言模型物理学：第 3.3 部分，知识容量缩放定律（Allen-Zhu 和 Li，2024 年）\] 研究表明，神经网络每个参数可以存储 2 位。这些结果与长时间训练极限下吸收的最大信息量有关，而与计算效率或学习速度无关。

每个参数 2 位的结果依赖于精心构建的合成数据集，其中包含精确的信息量。估算给定的实际学习问题所需的信息量并非易事。一个经典的观察结果是，在最小化对数损失时，在训练的第一个 epoch 期间测量的总对数损失可以测量数据集的描述长度。也就是说，这是记忆数据集所需位数的上限。LLM 数据集通常每个 token 的损失约为 1 位（0.69 纳秒），具体取决于数据集和模型大小。

该估算衡量的是完美记忆数据集所需的容量，它高估了“可泛化”学习（即减少测试数据上的对数损失）所需的实际容量。如何衡量监督学习的容量需求，以及这些需求如何与可训练参数的数量相互作用，是未来研究的悬而未决的问题。

对于强化学习，我们声称策略梯度算法每集大约学习 1 比特信息，假设每集结束时只有一个奖励值。这并非强化学习的基本属性，因为其他算法可以想象从每集学习到更多信息。例如，基于模型的强化学习算法训练学习代理预测观测值并构建世界模型，从而可能在每集提取更多信息。每集 1 比特的说法可能仅适用于策略梯度算法。

我们可以用信息论的术语来进一步阐述比特计数的论点。考虑一个由轨迹组成的事件τ以及最终奖励，作为一条消息（即噪声通道），提供有关未知奖励函数R的一些信息，我们将根据当前策略和训练历史，研究策略梯度估计器和R. REINFORCE 更新是  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5ux8Eb8MQJRfBM4mVwZ3MP3p1ItAAPEwReCvKicSdxP5xJT8cfJQ5KYQ/640?wx_fmt=png&from=appmsg)

和

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5IC7Epvick6vFppBsVXc3pMfgJVmO2oWRnbweddxxuamkQ5SBslXpHbw/640?wx_fmt=png&from=appmsg)

S独立于R，鉴于history，所以唯一的R依赖成分是标量优势。

由数据处理不等式可知：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5p5WPpXZPw0icDTACX1kz1ubibksnY2epp1Dvaic4VibH3DyHAyLF96LvKQ/640?wx_fmt=png&from=appmsg)

如果我们将优势量化为B然后  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5xV2dxiccMb2sp0sxwlCklGC23qfbnGOTo8OxYlr4TRoXX3eFdZ48edg/640?wx_fmt=png&from=appmsg)

也就是说，每集收集到的有用信息位数是O(1)，与模型大小无关。这些位告诉我们，我们处于一组离散奖励函数（或等效地，最优策略类）中的哪一个成员。这种互信息分析反映了一些优化算法理论分析中使用的方法。 \[黑盒凸优化的信息复杂性：通过反馈信息理论的新视角（Raginsky 和 Rakhlin，2009）\] 请注意，此估计值是训练吸收信息的_上限_；实际学习量取决于策略初始化和其他细节。例如，如果我们使用一个不获得任何奖励的策略进行初始化，那么优势的熵为零（而不是 log(B)），它就不会学到任何东西。

### LoRA的计算效率优势

###   

我们上面的实验测量了学习进度与训练步数的关系，但我们可能也对不同方法的_计算效率_感兴趣。我们计算出，LoRA 每次运行所需的 FLOP 略多于完全微调的 ⅔。因此，它的整体计算效率通常会优于 FullFT。

我们通过分析给定权重矩阵的前向和后向传播中使用的 FLOP 来推导出这个 ⅔ 比率。这些操作占神经网络模型中 FLOP 的绝大部分。我们使用以下符号：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5X5v5TPXRfBHz4YxkRLO50IUdCBGaJnVHGYv9KzXl3rBdEXHCYxvIjQ/640?wx_fmt=png&from=appmsg)

全面微调执行以下操作：

**前向**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5cNge3ichr0INj6ibjRqNgE5dVkdgc7r2LgicOteibhVD4vyjAUnJnbIpaw/640?wx_fmt=png&from=appmsg)

后向  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKuCIic0cqRuV5jhkEibsJRj5YH8W4sbsbVPK4kvH9NqQopzPicDgeiawJ0b4HZw0j0RAUfkvRETLnshw/640?wx_fmt=png&from=appmsg)

前向传播需要N^2乘加，而后向传递需要另一个2⋅N^2为了3N^2总计。训练需要两者，因此使用的 FLOP 是前向推理的 3 倍。

通过LoRA，我们取代W通过W + BA，在这里B∈R(N×R)和A∈R(R×N)， 和R≪N。由于我们只更新Aˉ和Bˉ，我们替换第三步更新Wˉ并且操作成本更低。A和B是N⋅R矩阵，因此每个矩阵的完整前向-后向计算需要3NR乘加运算代替3N^2为了W. 两者总计为6NR。我们还对Wx和xˉ，相当于FullFT的前两步。乘加运算的总数为2N^2+6NR。 和R≪N，这略多于3N^2的2/3。

如果我们绘制 LoRA 性能与 FLOP 的关系图该分析忽略了用于注意力的 FLOP，这在长上下文设置中可能很重要。而不是训练步骤，它将显示出比 FullFT 明显的优势。

### 未解决的问题

我们希望在未来能够对与我们的研究结果相关的几个问题进行调查：

*   进一步完善我们对 LoRA 性能的预测，以及其与完全微调匹配的精确条件。我们已经粗略地描述了同等性能的机制，并可以估算以代币或事件为单位的所需容量，但尚无法做出准确的预测。
    
*   我们对 LoRA 学习率和训练动态的理论理解有限。一个能够更全面地解释 LoRA 和 FullFT 学习率之间比例的理论将会很有价值。
    
*   LoRA 变体（例如 PiSSA）如何 \[PiSSA：大型语言模型的主奇异值和奇异向量适配（孟、王和张，2024）\] 按照本文的方法测量时表现如何？
    
*   将 LoRA 应用于 MoE 层有多种选择。LoRA 用户若能研究其性能表现，以及每种方法与张量并行和专家并行等对大型 MoE 模型至关重要的方法的兼容性，将大有裨益。
    
      
    

总结
--

  

---

在 Thinking Machines，我们相信微调的力量能够提升 AI 在众多专业领域的实用性。我们对 LoRA 的兴趣源于一个目标：让这种力量得到广泛应用，并根据特定需求轻松定制。

除了实际应用之外，LoRA 的研究也促使我们对模型容量、数据集复杂度和样本效率进行了更深入的研究。探究学习速度和性能如何依赖于容量，为研究机器学习的基本问题提供了一个视角。我们期待未来进一步推进这项研究。

https://thinkingmachines.ai/blog/lora/