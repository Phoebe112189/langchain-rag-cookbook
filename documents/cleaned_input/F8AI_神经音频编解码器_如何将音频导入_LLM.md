---
eid: 8389f269861d
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJtiaVjT99bicKgbAj2tBr9K3x8kNEvibyx2WkMQ4eEjyOtv8mGnQkJJ8xw/0?wx_fmt=jpeg)

神经音频编解码器：如何将音频导入 LLM
====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Václav Volhejn

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ7dNrWO93YwdyEzQeRr8ibtW3zgr3MR34QN9zfpT5bvlPia6eibmRZY0mQ/640?wx_fmt=png&from=appmsg)

计划：将语言模型夹在音频编码器/解码器对（=神经音频编解码器）中，使其能够预测音频的连续性。

截至 2025 年 10 月，语音类 LLM 课程依然糟糕透顶。许多 LLM 课程都配备了语音界面，但它们通常的工作原理是将你的语音转录成文字，生成文本答案，然后使用文本转语音功能大声朗读答案。在很多情况下，这种做法完全没问题（参见“取消静音”），但它只是一种包装，而非_真正的_语音理解。模型无法听出你声音中的沮丧并做出同理心回应，无法强调答案中的重要词语，也无法感知讽刺等等。

是的，有_一些_LLM（Gemini、ChatGPT的高级语音模式、Qwen、Moshi）可以原生地理解和生成语音。但在实践中，它们要么不够智能，要么表现得像文本模型包装器。试想一下，如果你用高音调问它们“我是低声说话还是高声说话？”，它们都无法告诉你答案。

显然，语音 LLM 落后于文本 LLM。但为什么呢？对于文本，我们几年前就发现，如果你拥有大量的文本数据、一个大型 Transformer 和大量的 GPU，你就能得到一些相当不错的文本延续模型。为什么我们不能直接用音频替换文本，就能得到相当不错的语音延续模型呢？

作为一个预告，当你天真地尝试这样做时，会发生以下情况（警告，大声）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJwmicBbJiayatPTb5tSn6Vqv1MTsQdpLo7dGlEvBqrl1CibPIPygHaYdpA/640?wx_fmt=png&from=appmsg)

我们将探讨为什么音频比文本更难建模，以及如何使用_神经音频编解码器_（事实上，将音频输入和输出 LLM 的标准方法）来简化建模。使用编解码器，我们可以将音频转换成更大的离散_标记_，训练模型来预测这些标记的延续性，然后将其解码回音频：参见上方的动画。

Kyutai 团队在这个领域做了大量工作，这也是我选择讨论这个主题的原因之一。我们将从基础开始，逐步讲解我们的神经音频编解码器Mimi 。它最初是为Moshi开发的，后来被其他公司用于他们的模型，尤其是Sesame 的 CSM。

  

文字很简单
-----

为了对文本进行标记，每个人都使用一种称为字节对编码的技术，并且很少更改标记器：OpenAI 自 GPT-4o 以来一直使用相同的标记器，如果以LLM 年计算，这是一个古老的模型。
-----------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJuGOZXkr6fabPZLiceHoSqce8oN9E3DahqC8rgKibIicicV8jRh0LyTvmUw/640?wx_fmt=png&from=appmsg)

通过 GPT-4o 标记器标记的来自维基百科的随机文本

你甚至根本不需要对文本进行标记，只需预测单个字符就能获得不错的结果。最早让我对机器学习感到兴奋的文章之一是 Andrej Karpathy 2015 年发表的一篇关于 RNN 有效性的 博客文章。Karpathy 在单个 GPU 上训练了一个三层 LSTM，并使其生成了看起来不错的代码和 LaTeX：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJhvsWT8CRT7NKPeibCufJpZU3b6tKMh0v7c6jDVic3x2hSYM1vc8v4D1g/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJCQD0zGpYBRJycibkhraRRczAQs6jAPmaIpnwKtw9s6XprMe1sZ8SwUA/640?wx_fmt=png&from=appmsg)

别忘了，这已经是十年前的事了，那时候我们甚至还不知道注意力就是我们所需要的一切。现在，将 Karpathy 的结果与DeepMind 一年后发布的模型WaveNet的样本进行比较：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJRk1Q2U8l7XTJU9vAw9zrTibZf7I9ibPa3O2qZn0G3qkrL0A3LlL8zvxQ/640?wx_fmt=png&from=appmsg)

纯听觉上来说，这段音频听起来不错，但它甚至很少能生成一个正确的英语单词。不过，我们不能对 WaveNet 太苛刻。Karpathy 的 RNN 样本只有几千个字符，但这段 10 秒的音频包含 16 万个音频样本，WaveNet 通过精心预测每个样本来创建它。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJrzicQ589YpENFQYUGCVuY2oR7qzELYELLzy7tr2IRU0mEK1FOwJnMzA/640?wx_fmt=png&from=appmsg)

一秒钟的音频包含数万个样本，尽管它只对应几个单词。动画来自WaveNet 博客文章。

建立在如此长的时间尺度上连贯的模型非常困难，而且模型运行如此多的步骤也需要很长时间。

因此，我们不想直接运行模型逐个预测样本，而是想训练一个模型，将音频压缩成更易于管理的大小。我们可以先压缩音频，然后使用 LLM 预测压缩表示中的连续性，最后解压结果。

  

逐个样本
----

但首先，让我们像 WaveNet 一样，通过逐个生成音频样本来构建一个基线模型。**所有这些实验的代码都是开源的！点击此处查看。**我 fork 了 Andrej Karpathy 的nanoGPT代码库，这是 GPT-2 的一个简单实现。
------------------------------------------------------------------------------------------------------------------------

从语言模型的角度来看，文本和音频类似：都是输入标记，输出标记。我们唯一需要做的就是将样本的连续值量化到离散的桶中。与 WaveNet 类似，我们将使用“μ-law 算法”来获得 256 个桶。我们将它们视为 256 个可能的标记。

让我们用这样分词的音频训练一个语言模型。数据集方面，我们将使用Libri-Light数据集，该数据集遵循AudioLM（与 Neil Zeghidour、Eugene Kharitonov 合作）的思路。它的训练集总共包含 5 万小时，但本次实验我们将使用 1000 小时。通过这种逐个样本的分词，我们最终得到了一个 53 GB 的数据集。

我们训练了一个包含 151.28M 个参数的小型 Transformer，其大小与最小的 GPT-2 变体相当。当我们从模型中采样时，它会发出嗡嗡的声音（警告，有时会很大声！）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJSSuTATJuehfRk3Ju2EVqFicLmP1r7Afv3TOiamV34xY2TlO0tazgkvyw/640?wx_fmt=png&from=appmsg)

通常，它会进入一种似乎无法摆脱的“噼啪声模式”：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJtDFV6et67Ow8EdnodkiaUlXGfpiaG6tdkiaJzdvcnqyeVpspdnBvPEXow/640?wx_fmt=png&from=appmsg)

我还训练了一个较小的模型，就像我在一开始提到的那样。它很容易产生噩梦般的燃油尖叫声（好大声！）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ9lXxTwnBzEJn9t037e8WQmvliau3TGYA4OfqhtT9f6RObm6GMEZib0LQ/640?wx_fmt=png&from=appmsg)

正如你所见，我们还不是通用人工智能。它听起来像语音，但你听不清一个字，而且声音还在不断变化。这也难怪：模型的上下文大小是 2048，对于 16 kHz 的音频来说，相当于 128 毫秒，甚至连一个字的长度都不够。此外，这些 10 秒的示例在 H100 上生成需要 30 分钟，所以我们距离实时还有几个数量级的差距。

因此，让我们构建一个神经音频编解码器来压缩音频。我们希望，如果我们将采样率降低 100 倍，模型也能变得“连贯 100 倍”。机器学习中一个古老的想法是使用_自动编码器来实现这一点：_一个模型接收输入，将其压缩到更小的“潜在空间”，然后尝试重建原始输入。

在我们的例子中，我们需要一个潜在空间量化的自编码器，以便我们可以将潜在空间输入语言模型并生成连续输出。（你也_可以_使用未量化的潜在空间来生成连续输出，但这比较复杂——请参阅“进一步阅读”部分。）

  

带矢量量化的自动编码器（VQ-VAE）
-------------------

请耐心等待，因为我们将暂时不讨论音频：让我们基于Fashion MNIST 数据集中的图像构建一个量化自编码器。我们将选取包含前三个类别的子集：T恤/上衣、裤子和套头衫。
-------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJGlWtrzpWoO7TByg3U1NJjjIibzjYTRsLKTtHIVAmxMBabibibGEn3NDyA/640?wx_fmt=png&from=appmsg)

  

首先，让我们训练一个常规的自动编码器将图像编码到二维空间中：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJoKqKau2icIEV2eLty0YKohicH02AKiaWIGSEqgUhl7Aj2icicqGOQUCuFUQ/640?wx_fmt=png&from=appmsg)

在 Fashion MNIST 上训练常规自动编码器

每一帧展示一个批次的训练，其中有些批次被跳过了。小图像是自动编码器对批次中图像的重建。我为三个类别添加了颜色（T恤/上衣=蓝色，裤子=绿色，套头衫=黄色），但自动编码器并没有将类别作为输入——空间只是自然地按类别聚类。让我们放大一些重建图像：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ3rQMkCqwRVFuo4eb5WoM8TKE183gsaia2CuiayIlVESicSDA9mx04oepg/640?wx_fmt=png&from=appmsg)

原始图像（上）及其重建版本（下）

可以看出，重建质量不佳。图像模糊，前两幅图像重建后几乎完全相同。但我们使用了一个小型网络（编码器和解码器各有 4 个全连接层），并且只投影到二维空间，所以我们不能对模型抱有太高的期望。

现在让我们使用聚类方法量化这些嵌入。我们将使用类似k-means 的方法：维护一个聚类中心位置列表。我们随机初始化这些位置。对于每个训练批次，我们会查看哪些嵌入将归入每个聚类。（我们不会修改嵌入，我们只查看分配情况）。然后，我们将每个聚类中心微调至这些嵌入的平均位置。

此外，如果某个中心有一段时间未被使用，我们会将其传送到批次中的随机嵌入，因为否则它就无法从当前位置脱离。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ0K7eyh7PFOUZ3rxDOLagGFu556vmbgpHcOeHCuPyTn9gjgXria1MDvw/640?wx_fmt=png&from=appmsg)

通过在自动编码器上拟合聚类进行量化

您可以看到聚类中心的重建随着时间的推移而变得越来越完善。

接下来，我们将使编码器和解码器本身在训练过程中更好地处理量化嵌入，因为目前，我们只是在自动编码器上拟合聚类，而自动编码器本身并没有“意识到”自己正在被量化。我们希望自动编码器在训练过程中能够适应量化。目前，我们正在这样做：

    x = get_batch()

我们不会将未量化的嵌入输入到解码器中，而是首先将其移动到最近的簇：

    x = get_batch()

有一个问题：如果我们这样做，我们将无法再训练自动编码器，因为量化操作不可微，这意味着没有梯度从损失流向编码器的权重。本质上，我们无法再回答这个问题：“如果我想让损失稍微降低一点，我应该朝哪个方向调整编码器的权重？”

我们假装它不存在来解决这个问题。是的，真的。我们假设`z_quantized`被`z`一个不影响梯度的任意向量移动。这将使 的梯度`z`等于 的梯度`z_quantized`，这就是为什么它也被称为梯度的_直通估计器。_

    x = get_batch()

在前向传递中，`z_quantized`设置为与之前相同的值，但重要的是，的梯度`z`现在等于的梯度，`z_quantized`而不仅仅是由于不可微分`to_nearest_cluster(z)`操作而为0。

这个谎言是有代价的。训练时，编码器的权重会被更新以改善重建损失，但它们的更新方式就像量化没有发生一样，因此不会朝着最佳方向移动。但只要嵌入靠近其聚类中心，梯度方向仍然基本正确。

_实际上，我们可以通过添加承诺损失_来鼓励编码器创建易于量化的嵌入：根据每个点与聚类中心的距离对其进行惩罚。该损失的梯度将使这些点更接近聚类中心。

通过在训练时进行量化并添加承诺损失，它不再仅仅是在嵌入之上进行聚类。模型本身经过训练，能够很好地进行量化。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ4cJup7x0hF06UaKGMpExQMMEa2RaoAxdVuWKYTiaf78diclwwlMAokVA/640?wx_fmt=png&from=appmsg)

经过明确训练的自动编码器易于量化

您会注意到训练动态看起来有所不同：承诺损失增加了一定的“刚性”，使得嵌入不容易移动。

当我们使用量化表示时，重建结果如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJfPHVcECic5Yb4TrQibyoftIU6uYP1I25z559PD8JqZVX35EtMOQILhcg/640?wx_fmt=png&from=appmsg)

注意前两幅图像是如何被重建成_完全相同_的图像的。这仅仅是因为它们的嵌入被分配到了同一个簇，因此量化为相同的值。

这里描述的模型被称为“ VQ-VAE ”：矢量量化变分自编码器。“变分”这个词在这里只是一个残留的词，已经没有任何意义了。

  

残差矢量量化
------

为了提高重建保真度，我们可以增加聚类中心的数量。但是，跟踪过多的中心会导致计算和内存需求过高，因此我们想出了一个巧妙的技巧：如果我们想要 2^20（约 1M）个可能的值，我们不会直接创建 2^20 个聚类。相反，我们会使用两个独立的量化器，分别对应 2^10=1024 个聚类，并将它们的结果合并起来。每个嵌入都会被量化为 \[0..1023\] 范围内的两个整数元组，从而产生 2^20 种可能的组合。
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

好的，但是怎么做呢？回想一下`residual`我们在直通式估计器中使用的变量，它定义为`z - to_nearest_cluster(z)`从量化嵌入到未量化嵌入的偏移量。它表示原始向量中`z`我们在量化为 时没有考虑到的部分`to_nearest_cluster(z)`。

因此，对于批次中的每个嵌入，我们都有一个对应的残差向量。解决方案显而易见：我们将通过训练另一个向量量化器，以与原始嵌入完全相同的方式量化这些残差。

这次，单个量化器的二维位置不定义图像，因为我们需要结合两个量化器，所以我们将所有内容可视化为点：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJhWz51Z0SZqv05HyNWgJL8KgLicjHaf5oheEw6WlMOOlhxqKfib6cjt3w/640?wx_fmt=png&from=appmsg)

通过在“残差”（即第一个量化器的误差）上拟合量化器进行两级量化

然后，每个图像被表示为嵌入簇的索引和残差簇的索引。让我们尝试用这个两级量化器重建一些图像：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJFtgW2WHlp1nAYQEhteoweSvPf1U4grwRTIiahUV53HzrIwko69Fe4gA/640?wx_fmt=png&from=appmsg)

原始图像（上）、单层重建图像（中）、双层重建图像（下）。这些图像的编码分别为 (4, 3)、(4, 5)、(16, 21) 和 (30, 3)。

前两幅图像的重建结果相似，但不再完全相同：第一幅图像表示为 (4, 3)，第二幅图像表示为 (4, 5)。换句话说，它们在第一层级上共享相同的标记，但在残差的量化方式上有所不同。这些差异非常微妙，因此这里比较一下一级重建和二级重建的结果：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJib95cJs64Qiaj51v89PqsdCFaATJXMLUBC5HTDaia6LSaH1GWRdTLictkA/640?wx_fmt=png&from=appmsg)

一级重建和二级重建的区别

我想强调的是，第二个量化级别修改的是嵌入，而不是直接修改输出像素。这一点可以从最左边和最右边的图像分别被编码为 (4, 3) 和 (30, 3) 看出。因此，它们具有相同的残差代码 3，但它以不同的方式修改了两幅重建图像。

显然，重建结果仍然不够准确。质量的上限取决于未量化嵌入的重建结果，所以如果你的自编码器质量很差（我们的也一样），改进量化也无济于事。

我们就到此为止吧，但这个想法的自然延伸是超越两级。只需取两级重建的残差并对其进行量化，依此类推。这个广义残差矢量量化算法如下所示：

    def rvq_quantize(z):

残差矢量量化首次应用于SoundStream中的神经音频编解码器，但这个想法自 80 年代就已经出现。

  

现在让我们对音频进行标记
------------

将 RVQ 应用于音频相当简单。我们将使用与Jukebox类似的卷积神经网络 (CNN) 作为自动编码器。架构细节在这里并不重要。重要的是，它是一个网络，它接收包含_t 个_样本的音频，并将其转换为形状为_(t/128, 32)_的向量。换句话说，它以 128 的倍数进行下采样，并给出 32 维浮点表示。然后，解码器获取_(t/128, 32)_个嵌入，并将其解码回_t 个_样本。
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

    audio = get_batch()               # shape: [B, T]

和之前一样，我们将在编码器后添加一个 RVQ。与图像情况的唯一区别在于，对于每个音频样本，我们有_t/128 个_嵌入向量，而不是像图像那样只有一个。我们只是独立地量化这些向量（即使编码器“看到”的音频比该向量对应的音频更多）。在训练期间，我们还有一个批次维度，因此我们的模型现在如下所示：

    audio = get_batch()                         # [B, T]

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJEBKwH24icjC8wJqevZksMU4rcicC5WjJf4UH6ebMdNqp1dfqicrJfJT9A/640?wx_fmt=png&from=appmsg)

  

在我们训练第一个神经音频编解码器之前，最后一个缺失的部分是损失函数。关于选择哪个函数，我们可能有很多深奥的理论，但我们会避开这些，只使用一个非常简单的函数。我们将计算原始音频和重构音频的对数幅度谱图，并取它们的差值。损失就是这两个谱图差值的均方根。

为了使模型更难过拟合该损失，我们采用三个不同参数的谱图进行短时傅里叶变换，并将损失设为三个子损失的平均值。这被称为_多尺度谱损失_。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJZibfJhdYx4ZXuOJq1A0X5nJRag4W7SCwEEqzLlEYV47X87hPqACGlZw/640?wx_fmt=png&from=appmsg)

图片来自 Evan Radkoff 的一篇关于音频机器学习中损失函数的优秀博客文章。如果你想深入了解损失函数，可以看看这篇文章。

最后，让我们训练一些编解码器！我们将看看 RVQ 层级数的变化如何影响重建质量。正如我们预期的那样，增加层级数有助于减少谱损失：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJzibccF46z1ib99oemz9on6qMnT7dpoYLSWYaAyQwmB0ibv4STkUibt41vw/640?wx_fmt=png&from=appmsg)

让我们听听这些编解码器的声音。我们将使用这三个编解码器从Expresso 数据集中重建此音频：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJm7onic2sCqMiaxibuScGKo78gKIbphicCaoWJPctkz7WO9JXUFY5rhK5cQ/640?wx_fmt=png&from=appmsg)

以及重建：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJpicyNWfLJLCCXTt56GCdNcLNvaLx5OZ1DibfaJ7bAUVOChsysc3E17cw/640?wx_fmt=png&from=appmsg)

显然，随着我们添加更多 RVQ 级别，音频会变得更好。

即使设置了 16 个级别，仍然会出现一些噼啪声，音频听起来很沉闷，并且持续存在高频噪音。稍后我们将讨论如何进一步改进编解码器，但出于演示目的，我们先这样处理。

  

为什么要关心音频
--------

现在我们有了一个神经音频编解码器：我们可以将音频转换为LLM友好的token，然后再转换回来。编解码器的意思是音频的tokenizer，我们之所以说是_编解码器_，是因为这个术语用于MP3等经典压缩格式。我将交替使用编解码器和tokenizer。
---------------------------------------------------------------------------------------------------------------------------

让我们回到最初想要做的事情：音频建模。具体来说，我们将创建一个模型，它能够接收音频前缀，并为其生成合理的延续。

提醒一下，我们希望训练优秀的音频 LLM 模型，以便我们拥有能够理解和生成语音的模型，能够理解情感、强调等等。它们还可以被微调为文本转语音、语音转文本或翻译模型等等。

既然您已经确信音频 LLM 是通往 AGI 的道路，那么让我们来训练一些吧。

对于我们的数据集，我们将使用Libri-Light，就像我们之前的逐样本模型一样。这次我们将使用 10000h 的音频，而不是 1000h。这是一个公共领域有声读物的数据集，所以如果我们有一个好的模型，也许我们能够生成更多的故事。（不要抱太大希望。）我们需要做的就是将音频数据集转换为离散标记序列，以便将其输入到 LLM 中。

  

处理多个级别
------

我们将使用 8 级 RVQ 编解码器来实现这一点。从包含_t 个样本的音频中，我们将获得一个形状为__(t/128, 8)_的标记数组。但现在有一个问题：如何处理每个时间步长中只有一个标记而不是八个标记的情况？在文本 LLM 中我们不需要处理这个问题，因为文本 LLM 只有一个标记序列。
------------------------------------------------------------------------------------------------------------------------------------------------

我们将做最简单的事情，将数组展平为形状为_(t/128 \* 8)_的 1D ，并让我们的 LLM 在不同的时间步骤中预测八个级别。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ0laSkMf57iaph8qY4815Rp7VkMAeJyyicASXBY84oU4MmWPo9aZSe2MQ/640?wx_fmt=png&from=appmsg)

将三级 RVQ 展平，以便将其输入到语言模型中

最大的缺点是我们损失了一些时间压缩效果。我们之前将音频下采样了 128 倍，但现在我们又通过拉平层级将其放大了 8 倍。这会降低推理效率，并且由于有效上下文大小的减小，质量可能也会下降。我们将使用 8 RVQ 编解码器而不是 16 RVQ 编解码器，以避免压缩效果进一步恶化。

你也可以一次性预测单个步骤的所有 RVQ 层级（“并行模式”），但这也会给模型带来更多挑战，因为它必须一次性决定所有层级。人们尝试了许多其他方案来平衡压缩和质量。以下是在 MusicGen 中尝试的一些方案：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJoupEbFOpF5RoWXe6rahRrMZ6BfibQjnmZRw7icPZOJFYn9Szicpz0pAlQ/640?wx_fmt=png&from=appmsg)

图片取自MusicGen

有趣的是，截至 2025 年，还没有哪个解决方案能够“胜出”：每篇论文的思路都不同，方案也相当复杂。只需看看2025 年 9 月发布的MiMo-Audio模型的图表：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ9QkkQIfN6AjqB0hjLfa2qObnla2GvnQywW7agVEwlNjgguOsks1EHQ/640?wx_fmt=png&from=appmsg)

处理多个 RVQ 级别的方法可能会相当复杂

  

最后，让我们训练
--------

是时候训练一个编解码器包装的语言模型了！正如我之前提到的，我们的代码基于 Andrej Karpathy 的nanoGPT 代码库，用于训练文本 LLM。我们只需要对其进行修改，使其能够接受音频作为输入。这很简单，因为 LLM 并不关心你输入的是什么样的 token——它们全都是数字。一旦我们将数据集分词并展平成一维序列，就可以开始了。这样分词后，我们的 10000 小时音频占用了 134 GB 的空间。相比之下，将这么多数据存储为未压缩的音频则需要超过 1 TB 的空间。
-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

我们将使用与逐样本模型完全相同的模型架构和超参数：唯一的区别在于标记化。我们的数据集也大了 10 倍，但逐样本模型甚至无法拟合 1000 小时的数据集，因此即使增加更多数据也无济于事。

我在 8 台 H100 上训练了该模型大约 5 天。为了获取一些样本，我决定用 Libri-Light 朗读的迈克尔·菲尔德诗歌《七月》中的两行诗句来提示模型。（我在研究过程中了解到，迈克尔·菲尔德是凯瑟琳·哈里斯和伊迪丝·艾玛·库珀的笔名。）让我们看看我们的模型能得到什么样的诗歌：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJx507XNVhm2xiasaRtmt8yPZhK6dPr8IElBqRt7b3j62YIIBwicVlTlSw/640?wx_fmt=png&from=appmsg)

有一些生命的迹象，但我们还没有诗人。听起来像是有人在窗帘后面说话。你听不清它在说什么，但语调清晰可见：听起来像是有人在读书，而这正是模型训练时所用到的。

它还能保持连贯的声音，直到最后几秒决定切换到另一个声音。这也与数据一致：我们从所有有声读物（被切分成多个片段并混合在一起）的串联中采样训练数据，因此模型确实会遇到不同说话者之间的界限。

  

编解码器能带我们走多远？
------------

我们的编解码器刻意简化，这也解释了为什么结果并不理想——但过去四年来，神经音频编解码器领域已经积累了大量研究成果，我们可以借鉴这些成果。我们不会在这里实现所有的改进，而是看看使用Mimi作为分词器时会发生什么。
---------------------------------------------------------------------------------------------------------

Mimi 是 Kyutai 为我们的音频语言模型Moshi构建的现代神经音频编解码器。它后来也被用作其他模型的分词器，例如Sesame CSM、VoXtream和LFM2-Audio。

毫不奇怪，Mimi 的声音比我们之前训练的自制编解码器好得多。

Mimi 不使用多尺度谱损失，而是使用类似 GAN 的对抗损失。它有一个鉴别器网络，会尝试将音频分类为原始音频或由编解码器重建的音频，而编解码器的目标是欺骗这个鉴别器。

Mimi 增加的另一项改进是使用 RVQ dropout：它使用 32 个 RVQ 层级，但在训练过程中，重建有时会被随机截断到较少的层级。这使得我们在推理时可以使用较少的 RVQ 层级运行 Mimi，并且仍然获得不错的结果，因为它并不依赖于所有层级的存在。对于我们的编解码器，我们必须单独进行训练。

让我们听一下用 Mimi 重建的示例音频：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJVlibC2F5iby7ZfX8kVGeKBVTXt6APL0CN3fmaj3iaDuEGGRRQ3qsrh5aQ/640?wx_fmt=png&from=appmsg)

就我们的目的而言，级别较少的变体可能具有更容易建模的优势，因为它的压缩性更强。让我们分别使用 8 级和 32 级 Mimi 来训练模型，并比较结果。

我训练的模型架构与之前完全相同，唯一改变的是分词器。数据集来自 Libri-Light，共 1 万小时，与我们使用简单编解码器时一样。Mimi 的采样率为 24 kHz，但 Libri-Light 使用 16 kHz，这限制了其音质，因为我们损失了音频的高频部分。

Mimi 对音频的降采样也更加激进：它的采样率为每秒 12.5 帧，而我们的编解码器使用的是每秒 125 帧——高出 10 倍！这意味着数据集在磁盘上占用的空间也更小。我们的编解码器占用了 134 GB，而 Mimi 只需要 54 GB。

这是用 Mimi 标记化数据训练的模型生成的一首诗。我像之前一样，用诗中的两行来提示它：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJN6bCbCicYP2qSvp5IjGDIgDU424wfXGtfgL0AE1WgeC1oDia0djUjjlw/640?wx_fmt=png&from=appmsg)

这是我尽力转录的：

> _当草枯萎  
> ，玉米地里仍长满青草；_  
> 疾病在毛皮中忧虑  
> ，在石头中忧虑，  
> 在图兰的西斯克  
> 里头前，保罗·吐温。  
> 他从中_看到了锌。_  

对我来说，这有点太超现实主义了，但刘易斯·卡罗尔也许会喜欢它。

  

语义标记
----

我要坦白一件事：我刚才骗了你。但只是一点点，而且是为了教学目的。事实上，上面的模型是用一个 31 级 Mimi 的音频训练的，我省略了包含“语义标记”的第一个级别。
----------------------------------------------------------------------------------

这个 token 的作用是代表音频的语义信息，但不一定有助于重建。我不会深入解释它们的工作原理，但简而言之，Mimi 的语义 token 是从WavLM中提炼出来的，你可以将其视为语音版的BERT。

为了了解语义标记编码的信息，让我们以通过 Mimi 传递的这个示例音频为例：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJN6bCbCicYP2qSvp5IjGDIgDU424wfXGtfgL0AE1WgeC1oDia0djUjjlw/640?wx_fmt=png&from=appmsg)

现在，让我们训练一个基于完整 Mimi （包含语义标记）的语言模型。我们将以一种方式运行该模型：保留原始音频中的语义标记，但丢弃其他标记，并让模型预测它们。这意味着语义标记中的信息是固定的（“教师强制”），但模型可以根据其认为合理的延续性自由决定其他标记。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJYsfy3xib5mHpibcg9jYV8NJ9L4Bjm5JjBqIMq3RR5srgiat4Uuz2IXY2w/640?wx_fmt=png&from=appmsg)

  

通过保持语义标记固定并让模型重新生成其余部分，我们可以了解语义标记中包含哪些信息。

  

请听我们通过这种方式获得的两种不同的重建：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJjua5ytmCfvPOc612IZvF83T3ZtrKQ0GyiczPYGvdjIkgph5qztibHhXA/640?wx_fmt=png&from=appmsg)

声音完全不同，但说的是同一件事！这意味着语义标记编码了说话者所说的内容，但不受声音影响。这很有用，因为它可以帮助模型专注于说_什么，而不是__怎么_说。在这方面，它们更接近文本标记，因为文本标记也不包含关于声音、语调、节奏或情感的信息。

  

使诗歌富有语义
-------

现在让我们采用在语义 Mimi 上训练的模型并要求它完成这首诗：
--------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJmNkibt2XQGZgFdibKCJK39qojrctNgdWVgOr2V7Lybvs4ibcyKfwkzleQ/640?wx_fmt=png&from=appmsg)

> _当草枯萎  
> ，玉米地依然长满青草；_  
> 那人再也听不到任何呻吟。她  
> 低垂的死亡和心，  
> 她来到了_树林_。  
> 最令人厌烦的，是一片秋天，  
> 所有的一切。  

它仍然会拼凑词汇，句子也不太连贯，但显然，真实词汇的比例要高得多；该模型“更具语义性”。语音质量保持不变，这正是我们所期望的。

我们来听第二首诗：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJmBia1vm6k4dwFrO3wYxCcf3U4zacP1xdKoh3ibHKRfNQV4uU4y5cibicKw/640?wx_fmt=png&from=appmsg)

> _当草消失  
> 而玉米地仍长满草时；_  
> 希望胜利了，而她  
> 只是 Tatan 的一个夜晚，  
> 在 doe ock-ohm？  
> 是谁？  

确实，谁？

  

---

语义与声学的权衡
--------

我们可以通过减少 RVQ 层级数量来牺牲一些音质来提升语义。假设 RVQ 层级为 8 层。这样，我们可以获得更高的音频压缩率，并且语义 token 的损失比例也会相应增加，因为现在语义 token 的数量是 1/8，而不是 1/32。
---------------------------------------------------------------------------------------------------------------------

我注意到这个模型的第一件事是，它学会了记住 Librivox 通知，所以它有时会生成如下内容：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ8Yp9vRWFT5SlnMdMKBPerHdFYn4azzhqDPVuQ4dHticLcTDjZQgFF8w/640?wx_fmt=png&from=appmsg)

> 《创世纪》（The Founday）第六章，作者：R. Auclair。  
> 这是Librivox的录音。所有Librivox录音均属于公共领域。如需了解更多信息或志愿服务，请访问librivox.org。  
> 朗读人：Kelvert

重复训练数据通常并非我们所期望的，但在我们的案例中，这却是一个绝佳的迹象，因为之前的模型甚至无法做到这一点。它也构成了书籍、作者和读者，因此这里仍然有创新之处。

现在让我们尝试创作更多诗歌：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJj8ltks9FUsicJQpLo3J66BxwHQXC8svOI2XoamsFYdczOORpAjTmASw/640?wx_fmt=png&from=appmsg)

> _当草枯萎  
> ，玉米仍长满草；_  
> 当我们可以说  
> ，在仙女有趣的妻子  
> 躺在那里，走了，  
> 拯救了玫瑰色的生命之光  
> 杰伊·迪恩，古老的软弱  
> 和软弱，灰色的野兽未能召唤  
> 
> 诗结束。
> 
> 该录音属于公共领域。
> 
> \[不同的声音\]  
> 所以我们组建了一个浮筒，送进去后会发出嘎嘎声。阅读和吸收的机会——

这太棒了！有几个迹象表明这个模型比之前的模型更好。我喜欢它能自动拼读“mollity”这个词，然后在下一行重复它。此外，它还能意识到自己正在朗诵一首诗，并以“诗歌结束”结束这一部分。然后，它判断这是章节/部分的结束，并以“此录音属于公共领域”的免责声明作为结尾。之后，它会改变声音继续朗诵。这很合理，因为在训练过程中，来自不同有声读物的片段只是被打乱并连接起来，所以在这里模型模拟了片段边界。

我们或许可以通过将语义标记的损失权重设定得高于声学标记的损失来获得更好的结果，从而使模型更关注意义而非声音——事实上，Moshi 使用的语义损失因子是 100 倍！但我们必须有所取舍。

  

结论
--

我们成功地利用神经音频编解码器构建了一个能够生成相对连贯语音的音频语言模型。显然，这还不是 2025 年最先进的水平（我们也不会试图在这里达到），但请记住，使用完全相同_的模型_，不使用神经音频编解码器，我们可以得到以下结果：
-----------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJlIVanYPs6HWjqlY98jnWUkNd6qy2icvcWNz8RKv2VojRMxR4EJgBk8A/640?wx_fmt=png&from=appmsg)

当然，要达到文本模型的水平还有很长的路要走！目前，语音理解和推理能力之间似乎存在着一种权衡。一开始，我提到语音原生模型（Gemini、ChatGPT 的高级语音模式、Qwen、Moshi）无法判断你说话的声音是高还是低，尽管它们经过训练，能够原生地理解音频。这可能是因为它们是在大量使用文本转语音合成生成的数据上进行训练的，或者是因为理解语音的语调（显然）并不能帮助模型做出更准确的预测。
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Kyutai 尝试使用 Moshi（演示、论文）创建基于音频语言模型的语音聊天，并于 2024 年 7 月发布。Moshi 可能不是您会选择为您完成作业的 AI，但请放心：它是第一个端到端语音 AI，甚至在 OpenAI 的高级语音模式之前就发布了。

Moshi 为自己和用户建模了一个“内心独白”文本流，并与音频流并行。文本流帮助它规划接下来要说的内容，而消融实验表明文本流对模型的帮助巨大。同时，令人略感遗憾的是：大部分推理似乎都委托给了文本流，而音频流仅仅是为了提供集成的语音转文本和文本转语音功能。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVX7azlSooqh7cCLl5hpAJ53ib8icJSpv1lhibgzOE1kUBlwy09DyUXVJzgntjgiaV5Y0JicuL46kWqrg/640?wx_fmt=png&from=appmsg)

Moshi并行建模两个音频流和一个文本流

这不仅仅是 Moshi 的问题：正如“我说话声音高吗？”这个实验所表明的那样，这种过度依赖文本而非音频的现象是所有音频 LLM 都面临的问题。尽管主流建模方法与 Moshi 略有不同：交错处理文本和音频标记，而不是将它们并行建模。

Moshi 诞生一年多后，音频模型仍然落后于文本 LLM。这是为什么呢？对我来说，正是这种尚未解决的神秘“模态差距”使得音频机器学习成为一个令人兴奋的领域。

**感谢您的阅读！实验代码在这里 https://github.com/kyutai-labs/nanoGPTaudio，动画代码在这里 https://github.com/kyutai-labs/neural-audio-codecs-anims。**

进一步阅读
-----

如果您想了解更多信息，可以参考以下一些论文。这份列表自然是以九体学派为中心的，因为我接触过这个学派；我的目标并非对该领域进行全面回顾。
-------------------------------------------------------------------

van den Oord 等人，2016 年。WaveNet ：原始音频的生成模型

*   OG，逐个样本的音频连续模型。

Mehri 等人，2016 年。SampleRNN ：一种无条件端到端神经音频生成模型

van den Oord 等，2017。并行 WaveNet：快速高保真语音合成

Kumar 等人，2019 年。MelGAN ：用于条件波形合成的生成对抗网络

Kong 等人，2020 年。HiFi \-GAN：用于高效高保真语音合成的生成对抗网络

*   WaveNet 上的各种预编解码器改进，主要集中在效率上。

van den Oord 等，2017。神经离散表示学习

*   介绍最初用于图像的 VQ-VAE。

Esser 等人，2020 年。《驯服 Transformer 实现高分辨率图像合成》

*   VQGAN 成功地运用了与我们在音频中展示的类似的两阶段方法。VQ-VAE 生成量化的图像表示，然后 Transformer 对其进行自回归预测，逐行构建图像。

Lakhotia 等人，2021 年。基于原始音频的生成口语模型

*   第一篇在离散语音上训练语言模型的论文。作为分词器，它使用 k-means 算法对预训练语音表征模型中的潜在特征进行量化。

Zeghidour 等人，2021 年。SoundStream ：端到端神经音频编解码器

*   引入用于神经音频编解码器的 RVQ。

Lee 等人，2022 年。使用残差量化的自回归图像生成

*   将 VQGAN 与残差矢量量化相结合。

Défossez 等人，2022 年。高保真神经音频压缩

*   EnCodec，一个早期开源的神经音频编解码器。有趣的是，他们尝试了Gumbel-Softmax，这是一种处理量化不可微分问题的另一种方法。

Hsu 等人，2021 年。HuBERT ：通过隐藏单元的掩码预测进行自监督语音表征学习

*   用于在 Mimi 中创建语义标记的掩蔽语音预测模型。

Défossez 等人，2024. Moshi：用于实时对话的语音文本基础模型

*   Moshi，Kyutai 的音频原生模型。它将用户和助手音频建模为并行音频流，并包含一个助手文本流来帮助指导生成。本文还介绍了神经音频编解码器 Mimi。

Dieleman，2025。潜在空间中的生成建模

*   一篇更深入的博客文章，探讨了使用编码器+生成模型+解码器的总体思路，其中（编码器-解码器）对与生成模型分开训练。这是一篇关于该领域现状和未来发展的优秀文章。

Peng 等人，2025 年。VibeVoice技术报告

Rouard 等人，2025 年。连续音频语言模型

*   这些工作分别通过使用扩散或一致性模型完全绕过了对离散标记的需求，代表了 RVQ 的一种有前途的替代方案。

  

===

模型
==

以下是一些原生支持音频的现代 LLM（截至 2025 年 10 月）。再次声明，我无意在此维护完整列表，并且不会包含未公开技术细节的模型。

Moshi（Kyutai，2023）：Moshi 的在线演示，Kyutai 的音频语言模型 - 见上文。

CSM（芝麻街，2025）：基于 Llama + Mimi 的自然语音聊天。

Qwen3-Omni（阿里巴巴，2025 年）：阿里巴巴的多模态 LLM。其音频输出由一个“说话者”模型创建，该模型的输出不进行反馈，据我所知，这基本上使其成为一个集成了文本转语音功能的文本模型。

MiMo-Audio（小米，2025）：一种纯音频语言模型，表现出良好的小样本能力，类似于 GPT-2 对文本所做的。

LFM2-Audio（Liquid AI，2025）：音频/文本语言模型，使用 Mimi 作为编解码器。

https://kyutai.org/next/codec-explainer