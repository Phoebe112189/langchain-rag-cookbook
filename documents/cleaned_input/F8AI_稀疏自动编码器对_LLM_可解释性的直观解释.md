---
eid: 2e12f00ed469
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvInru8p6GluS0K4H9zjMMHjFhPTVDmtwdELB1HsvHnbZwSZHMZ69jsAPA/0?wx_fmt=jpeg)

稀疏自动编码器对 LLM 可解释性的直观解释
======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvInCoCTfDyK7icCynlBP6j0sX04pGaUTAQ4v98PeFlzNbmfxhfiaicYJMYMg/640?wx_fmt=jpeg&from=appmsg)

稀疏自动编码器 (SAE) 最近因机器学习模型的可解释性而变得流行（尽管稀疏字典学习自1997 年就已存在）。机器学习模型和 LLM 正变得越来越强大和有用，但它们仍然是黑匣子，我们不明白它们是如何做到的。如果我们能理解它们的工作原理，那似乎会很有用。

使用 SAE，我们可以开始将模型的计算分解为可理解的组件。目前对 SAE有几种 解释，我想从不同的角度撰写一份简短的文章，直观地解释它们的工作原理。

可解释性的挑战
-------

神经网络最自然的组成部分是单个神经元。不幸的是，单个神经元并不方便地与单个概念相对应。语言模型中的一个示例神经元对应于学术引文、英语对话、HTTP 请求和韩语文本。这是一个称为叠加的概念，其中神经网络中的概念由神经元的组合表示。

这可能是因为世界上存在的许多变量天生就很稀疏。例如，某位名人的出生地可能出现在不到十亿分之一的训练标记中，但现代 LLM 会学习这一事实以及有关世界的大量其他事实。叠加可能会出现，因为训练数据中的个体事实和概念比模型中的神经元还多。

稀疏自动编码器最近作为一种将神经网络分解为可理解组件的技术而受到广泛欢迎。稀疏自动编码器的灵感来自神经科学中的稀疏编码假设。有趣的是，稀疏自动编码器是解释人工神经网络最有前途的工具之一。稀疏自动编码器类似于标准自动编码器。

常规自动编码器是一种神经网络，旨在压缩然后重建其输入数据。例如，它可以接收一个 100 维向量（100 个数字的列表）作为输入，将此输入馈送到编码器层以将输入压缩为 50 维向量，然后将压缩的编码表示馈送到解码器以产生 100 维输出向量。重建通常不完美，因为压缩使任务具有挑战性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvIngEFLcYrSHnJzrGibuNGuLM5y7AUPCG1H4pnRCGibMvBH49C0I67WUwtA/640?wx_fmt=png&from=appmsg)

标准自动编码器的图表，具有 1x4 输入向量、1x2 中间状态向量和 1x4 输出向量。单元格颜色表示激活值。输出是输入的不完美重建。

稀疏自动编码器解释
---------

### 稀疏自动编码器的工作原理

稀疏自动编码器将输入向量转换为中间向量，该中间向量的维度可以高于、等于或低于输入。当应用于 LLM 时，中间向量的维度通常大于输入的维度。在这种情况下，如果没有额外的约束，任务就很简单，SAE 可以使用单位矩阵完美地重建输入，而无需告诉我们任何有趣的信息。作为额外的约束，我们在训练损失中添加了稀疏性惩罚，这会激励 SAE 创建稀疏中间向量。例如，我们可以将 100 维输入扩展为 200 维编码表示向量，并且可以训练 SAE 使其在编码表示中仅包含约 20 个非零元素。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvIn5v3f1ibSRc4Dh8YpxY6w9VbF0eRXNZwia43SyFbgBTxTboFib1Zn2auicg/640?wx_fmt=png&from=appmsg)

稀疏自动编码器的图表。请注意，中间激活是稀疏的，只有 2 个非零值。

我们将 SAE 应用于神经网络中的中间激活，神经网络可以由多层组成。在正向传递过程中，每层内部和之间都有中间激活。例如，GPT-3有 96 层。在正向传递过程中，输入中的每个 token 都有一个 12,288 维向量（12,288 个数字的列表），从一层传递到另一层。这个向量积累了模型在每一层处理下一个 token 时用来预测下一个 token 的所有信息，但它是不透明的，很难理解其中包含哪些信息。

我们可以使用 SAE 来理解这个中间激活。SAE 基本上是一个矩阵 -> ReLU 激活 -> 矩阵1 2。例如，如果我们的 GPT-3 SAE 的扩展因子为 4，则输入激活为 12,288 维，而 SAE 的编码表示为 49,512 维（12,288 x 4）。第一个矩阵是形状为 (12,288, 49,512) 的编码器矩阵，第二个矩阵是形状为 (49,512, 12,288) 的解码器矩阵。通过将 GPT 的激活与编码器相乘并应用 ReLU，我们生成一个 49,512 维的 SAE 编码表示，该表示是稀疏的，因为 SAE 的损失函数激励了稀疏性。通常，我们的目标是让 SAE 表示中的非零数字少于 100 个。通过将 SAE 的表示与解码器相乘，我们生成了一个 12,288 维的重建模型激活。由于我们的稀疏性约束使任务变得困难，因此此重建与原始 GPT 激活并不完全匹配。

我们仅在模型中的一个位置上训练单个 SAE。例如，我们可以在第 26 层和第 27 层之间的中间激活上训练单个 SAE。为了分析 GPT-3 中所有 96 个层的输出中包含的信息，我们将训练 96 个单独的 SAE - 每个层的输出一个。如果我们还想分析每个层内的各种中间激活，这将需要数百个 SAE。我们对这些 SAE 的训练数据来自通过 GPT 模型输入各种文本并收集每个选定位置的中间激活。

我附上了一个参考 SAE Pytorch 实现。变量具有形状注释，遵循Noam Shazeer 的提示。请注意，各种 SAE 实现通常会有各种偏差项、规范化方案或初始化方案来挤出额外的性能。最常见的添加之一是对解码器向量范数的某种约束。有关更多详细信息，请参阅各种实现，例如OpenAI 的、SAELens或dictionary\_learning。

    import torchimport torch.nn as nn# D = d_model, F = dictionary_size# e.g. if d_model = 12288 and dictionary_size = 49152# then model_activations_D.shape = (12288,) and encoder_DF.weight.shape = (12288, 49152)class SparseAutoEncoder(nn.Module):    """    A one-layer autoencoder.    """    def __init__(self, activation_dim: int, dict_size: int):        super().__init__()        self.activation_dim = activation_dim        self.dict_size = dict_size        self.encoder_DF = nn.Linear(activation_dim, dict_size, bias=True)        self.decoder_FD = nn.Linear(dict_size, activation_dim, bias=True)    def encode(self, model_activations_D: torch.Tensor) -> torch.Tensor:        return nn.ReLU()(self.encoder_DF(model_activations_D))        def decode(self, encoded_representation_F: torch.Tensor) -> torch.Tensor:        return self.decoder_FD(encoded_representation_F)        def forward_pass(self, model_activations_D: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:        encoded_representation_F = self.encode(model_activations_D)        reconstructed_model_activations_D = self.decode(encoded_representation_F)        return reconstructed_model_activations_D, encoded_representation_F

标准自动编码器的损失函数基于输入重构的准确性。要引入稀疏性，最直接的方法是向 SAE 的损失函数添加稀疏性惩罚。这种惩罚最常见的形式是通过将 SAE 编码表示（而不是 SAE 权重）的 L1 损失乘以 L1 系数来计算的。L1 系数是 SAE 训练中的关键超参数，因为它决定了实现稀疏性和保持重构准确性之间的权衡。

请注意，我们并没有针对可解释性进行优化。相反，我们通过优化稀疏性和重构性获得了可解释的 SAE 特征。

这是一个参考损失函数。

    # B = batch size, D = d_model, F = dictionary_sizedef calculate_loss(autoencoder: SparseAutoEncoder, model_activations_BD: torch.Tensor, l1_coeffient: float) -> torch.Tensor:    reconstructed_model_activations_BD, encoded_representation_BF = autoencoder.forward_pass(model_activations_BD)    reconstruction_error_BD = (reconstructed_model_activations_BD - model_activations_BD).pow(2)    reconstruction_error_B = einops.reduce(reconstruction_error_BD, 'B D -> B', 'sum')    l2_loss = reconstruction_error_B.mean()    l1_loss = l1_coefficient * encoded_representation_BF.sum()    loss = l2_loss + l1_loss    return loss

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInaXibG1libMshYtg165tdNneHdXxmJXqYA0XkMXfYHFd95bGZD7kz31bg/640?wx_fmt=png&from=appmsg)

单个稀疏自动编码器前向传递。我们从 1x4 模型向量开始。我们将其与 4x8 编码器矩阵相乘以生成 1x8 编码向量，然后应用 ReLU 将负值清零。编码向量是稀疏的。我们将其与 8x4 解码器矩阵相乘以生成 1x4 不完美重建的模型激活。

### 假设的 SAE 功能演练

希望 SAE 表示中的每个活动数字都对应着一些可理解的组件。作为一个假设的例子，假设 12,288 维向量`[1.5, 0.2, -1.2, ...]`对 GPT-3 来说意味着“金毛猎犬”。SAE 解码器是一个形状为 (49,512, 12,288) 的矩阵，但我们也可以将其视为 49,512 个向量的集合，每个向量的形状为 (1, 12,288)。如果 SAE 解码器向量 317 学习到了与 GPT-3 相同的“金毛猎犬”概念，那么解码器向量将近似等于`[1.5, 0.2, -1.2, ...]`。每当 SAE 激活的元素 317 非零时，一个对应于“金毛猎犬”的向量（并按元素 317 的大小缩放）将被添加到重建的激活中。用机械可解释性的术语来说，这可以简洁地描述为“解码器向量对应于残差流空间中特征的线性表示”。

当我们考虑向量矩阵乘法的数学原理时，这很直观。向量与矩阵相乘本质上是矩阵行（或列，取决于乘法顺序）的加权和，其中权重是向量的元素。在我们的例子中，SAE 的稀疏编码表示充当这些权重，选择性地激活和缩放相关的解码器向量（矩阵行）以重建原始激活。

我们也可以说，具有 49,512 维编码表示的 SAE 具有 49,512 个特征。一个特征由相应的编码器和解码器向量组成。编码器向量的作用是检测模型的内部概念，同时尽量减少对其他概念的干扰，而解码器向量的作用是表示“真实”的特征方向。从经验上讲，我们发现每个特征的编码器和解码器向量都不同，中位数余弦相似度为 0.5。在下图中，三个红框对应单个特征。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInJqQmANBxl4Gm4hicKKzjxqVM8Hn7hmQsIDPibsEnXoRFRCvPT8jXWzYw/640?wx_fmt=png&from=appmsg)

三个红框对应 SAE 特征 1，绿框对应特征 4。每个特征都有一个 1x4 编码器向量、1x1 特征激活和 1x4 解码器向量。重建的激活仅由 SAE 特征 1 和 4 的解码器向量构成。如果红色代表红色，绿色代表球体，那么模型可能代表红色球体。

我们如何知道假设的特征 317 代表什么？当前的做法是仅查看最大程度激活该特征的输入，并对它们的可解释性做出直觉反应。每个特征激活的输入通常都是可解释的。例如，Anthropic 在 Claude Sonnet 上训练了 SAE，并发现了可在与金门大桥、神经科学和热门旅游景点相关的文本和图像上激活的单独 SAE 特征。其他特征可在不是立即显而易见的概念上激活，例如来自在 Pythia 上训练的 SAE 的特征可在“在修饰句子主语的相关从句或介词短语的最后一个标记上激活”。

由于 SAE 解码器向量与 LLM 中间激活的形状相匹配，因此我们只需将解码器向量添加到模型激活中即可执行因果干预。我们可以通过将解码器向量乘以缩放因子来缩放干预的强度。当 Anthropic 研究人员将金门大桥SAE 解码器向量添加到 Claude 的激活中时，Claude 不得不在每次回应中都提到金门大桥。

以下是使用我们的假设特征 317 3进行因果干预的参考实现。这种非常简单的干预将迫使我们的 GPT-3 模型在每个响应中都提到金毛猎犬，类似于`Golden Gate Bridge Claude`。

    def perform_intervention(model_activations_D: torch.Tensor, decoder_FD: torch.Tensor, scale: float) -> torch.Tensor:    intervention_vector_D = decoder_FD[317, :]    scaled_intervention_vector_D = intervention_vector_D * scale    modified_model_activations_D = model_activations_D + scaled_intervention_vector_D    return modified_model_activations_D

稀疏自动编码器评估的挑战
------------

使用 SAE 的主要挑战之一是评估。我们正在训练稀疏自动编码器来解释语言模型，但我们没有可衡量的自然语言基本事实。目前，我们的评估是主观的，基本上相当于“我们研究了一系列特征的激活输入，并对这些特征的可解释性做出了直觉反应”。这是可解释性领域的一个主要限制。

研究人员发现了一些与特征可解释性相对应的常见代理指标。最常用的是`L0`和`Loss Recovered`。`L0`是 SAE 编码中间表示中非零元素的平均数量。`Loss Recovered`是我们用重建的激活替换 GPT 的原始激活并测量不完美重建带来的额外损失。这两个指标之间通常存在权衡，因为 SAE 可能会选择降低重建精度以增加稀疏性的解决方案。

对 SAE 的常见比较涉及绘制这两个变量的图表并检查权衡4。许多新的 SAE 方法（例如 Deepmind 的 Gated SAE 和 OpenAI 的 TopK SAE）修改了稀疏性惩罚以改善这种权衡。下图来自 Google Deepmind 的Gated SAE 论文。Gated SAE 的红线更靠近图表的左上角，这意味着它在这种权衡中表现更好。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvInSGfGicxIKhveJXlPibaYddOAPv90LLbc52LQxspoOvrD6dAGcZs6qxdQ/640?wx_fmt=jpeg&from=appmsg)

在 SAE 中，测量存在多个层面的困难。我们的代理指标是`L0`和`Loss Recovered`。但是，当训练时我们不使用这些指标，因为`L0`不可微分，并且`Loss Recovered`在 SAE 训练期间计算计算量很大5。相反，我们的训练损失由 L1 惩罚和重建内部激活的准确性决定，而不是其对下游损失的影响。

我们的训练损失函数并不直接对应于我们的代理指标，我们的代理指标只是我们对特征可解释性的主观评估的代理。这又增加了一层不匹配，因为我们的主观可解释性评估是我们真正目标的代理，即“这个模型如何工作”。有可能 LLM 中的一些重要概念不易解释，我们可以通过盲目优化可解释性来忽略这些概念。

有关 SAE 评估方法以及使用棋盘游戏模型 SAE 的评估方法的更详细讨论，请参阅我的博客文章“使用棋盘游戏模型评估稀疏自动编码器”。

结论
--

可解释性领域还有很长的路要走，但 SAE 代表了真正的进步。它们实现了有趣的新应用，例如一种无监督方法来查找像“金门大桥”转向矢量这样的转向矢量。SAE 还使在语言模型中查找电路变得更容易，这有可能用于消除模型内部不必要的偏差。

尽管 SAE 的目标仅仅是识别激活中的模式，但它们能够找到可解释的特征，这一事实表明它们正在发现一些有意义的东西。这也证明 LLM 正在学习一些有意义的东西，而不仅仅是记住表面的统计数据。

它们也代表了 Anthropic 等公司所追求的早期里程碑，即“机器学习模型的 MRI”。它们目前还不能提供完美的理解，但它们可能有助于检测不良行为。SAE 和 SAE 评估的挑战并非不可克服，并且是许多正在进行的研究的主题。

为了进一步研究稀疏自动编码器，我推荐Callum McDougal 的 Colab 笔记本。

致谢：我感谢 Justis Mills、Can Rager、Oscar Obeso 和 Slava Chalnev 对本文提出的宝贵反馈。

1.  ReLU 激活函数很简单`y = max(0, x)`。也就是说，任何负输入都设置为 0。↩
    
2.  通常，在各个点也存在偏差项，包括编码器和解码器层 。↩
    
3.  请注意，此功能将在单个层上进行干预，并且 SAE 应该在与模型激活相同的位置进行训练。例如，如果干预是在第 6 层和第 7 层之间进行的，那么 SAE 应该在第 6 层和第 7 层之间的模型激活上进行训练。干预也可以同时在多个层上进行 。↩
    
4.  值得注意的是，这只是一个代理，改善这种权衡并不总是更好。正如最近的OpenAI TopK SAE 论文中提到的那样，无限宽的 SAE 可以实现完美的`Loss Recovered`1，`L0`同时完全无趣 。↩
    
5.  Apollo Research 最近发表了一篇论文，该论文使用了一种旨在产生相同输出分布的损失函数，而不是重建单个层的激活。它效果更好，但计算成本也更高 。↩