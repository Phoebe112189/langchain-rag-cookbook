---
eid: 281ed5b0f725
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIRLaxsianbpicWr9xgMibv3Cf7cPUe5ojOPvdqbMyF7qPRlRialHlUibfCtbCqCbvBUOObOGubfeoTDRg/0?wx_fmt=jpeg)

大规模数学探索与发现
==========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

作者：陶哲轩

我和Bogdan Georgiev、Javier Gómez-Serrano、Adam Zsolt Wagner已将论文“大规模数学探索与发现”上传至 arXiv（https://arxiv.org/abs/2511.02864）。这篇论文详细报告了我们与 Google DeepMind 合作，利用其AlphaEvolve 工具开展的实验。AlphaEvolve 工具目前正在逐步开放给更广泛的用户使用。我们之前发布的白皮书（https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/AlphaEvolve.pdf）中已对部分实验进行了介绍，但本文提供了更多细节，并提供了一个包含各种相关数据（例如实验提示和工具输出的演变过程）的存储库链接（https://github.com/google-deepmind/alphaevolve\_repository\_of\_problems）。

AlphaEvolve 是传统优化工具的一种变体，旨在使给定的评分函数在高维输入空间中达到极值。传统的优化算法可能会通过各种方法（例如随机梯度下降）随时间演化一个或多个试验输入，其目的是找到越来越好的解，同时避免陷入局部极值。相比之下，AlphaEvolve 并不直接演化评分函数的输入，而是使用逻辑学习模型 (LLM) 来演化计算机代码（通常用 Python 等标准语言编写），这些代码随后会被运行以生成用于测试评分函数的输入。这反映了这样一种理念：在许多情况下，用于使输入达到极值的输入并非简单的任意数字字符串，而是通常具有某种结构，可以用一段相对较短的代码有效地描述，或者至少近似描述。然后，该工具会使用一组相对成功的代码片段，LLM 会根据代码片段的性能修改并组合每一代代码，从而生成下一代代码。在这样的演化环境中，LLM 的随机性实际上可能对开发者有利：许多“幻觉”会因为性能不佳而被淘汰出正在演化的解池，但少量此类突变却能为解池增加足够的多样性，从而突破局部极值，发现新的可行解类型。LLM 还可以接受用户提供的“提示”作为提示信息的一部分；在某些情况下，即使只是上传相关文献的 PDF 文件也能提高工具的性能。自 AlphaEvolve 最初发布以来，其他开发者也开发了类似的工具，包括 OpenEvolve、 ShinkaEvolve 和 DeepEvolve。

我们从文献中收集了大量（67）不同的数学问题（包括已解决和未解决的问题），涵盖分析、组合数学和几何领域，并在此报告中报告了我们的结果（包括正面和负面结果）。在许多情况下，AlphaEvolve 能够取得与传统优化软件工具的专家用户类似的结果，例如，在寻找更高效的几何图形打包方案或为某些变分法问题找到比文献中已知的更优的候选函数方面。但与此类定制工具相比，该工具的一个优势在于其可扩展性_，_尤其是在研究我们已经测试过的问题的变体时，因为许多用于一个问题的提示和验证工具都可以进行调整，以解决类似的问题；下文将讨论几个例子。下图展示了 AlphaEvolve 在这组问题上的性能：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3Cf9WuyTR3Sg0SsssAS0lZawdhMGicKdYqVL4TCkmzqusickMApXNfbJDhQ/640?wx_fmt=png&from=appmsg)

AlphaEvolve 的另一个优势在于其鲁棒性 _和适应性_：它相对容易配置，可以处理各种各样的问题，而无需大量依赖特定任务的领域知识来调整超参数。在某些情况下，我们发现将这些超参数作为 AlphaEvolve 输出数据的一部分，比预先计算其值更好，尽管少量的初始理论分析也很有帮助。例如，在变分法问题中，人们经常需要指定各种离散化参数，以便通过离散化和（例如黎曼和）来估计无法精确计算的连续积分，而离散化和可以通过计算机计算到所需的精度。我们发现，只需让 AlphaEvolve 指定其自身的离散化参数即可很好地工作（前提是我们设计的评分函数在离散化误差可能造成的影响方面较为保守）。例如，可以参考这个实验（https://github.com/google-deepmind/alphaevolve\_repository\_of\_problems/blob/main/experiments/classical\_inequalities/classical\_inequalities.ipynb），它旨在找到函数不等式（如Hausdorff-Young 不等式）中的最佳常数。

AlphaEvolve 相较于传统优化方法的第三个优势在于其提供的许多解决方案具有良好的_可解释性_。例如，在我们的一项实验中，我们试图找到一个函数不等式（例如Gagliardo-Nirenberg 不等式，它是 Sobolev 不等式的一种变体）的极值。这是一个相对性质良好的优化问题，许多标准方法可以用来获得近似优化器，这些优化器以某种数值形式呈现，例如在域的离散网格上的值向量。然而，当我们将 AlphaEvolve 应用于此问题时，该工具能够找到精确解（在本例中为 Talenti 函数），并生成代码，从离散网格上的该函数中采样，从而为我们提供的评分函数提供所需的输入（由于需要数值计算分数，该评分函数仅接受离散输入）。这段代码可以被人类检查，从而更深入地了解优化器的性质。 （尽管在某些情况下，AlphaEvolve 的代码会包含一些暴力搜索，或者调用它所访问的某个库中的一些现有优化子程序，而不是对其输出进行更优雅的描述。）

对于那些已被广泛研究并包含在LLM训练数据中的问题，AlphaEvolve的LLM组件通常能够迅速给出最优（或接近最优）的解。例如，对于已知高斯分布为极值的变分问题，AlphaEvolve经常会在早期演化过程中猜测高斯分布作为候选解，而我们不得不对问题进行显著的混淆处理，以试图掩盖其与文献的关联，从而使AlphaEvolve能够尝试其他候选解。对于极值未知的其他问题，AlphaEvolve也会给出类似的猜测。例如，我们用与算术Kakeya猜想相关的和差指数测试了这个工具，该猜想可以表述为关于某些二维离散随机变量的变分熵不等式。 AlphaEvolve 最初基于离散高斯函数提出了一些此类变量的候选函数，即使它们并非精确的极值函数，但效果也相当不错，并且已经对文献中此类指数的先前下界进行了一些改进。受此启发，我后来在斜率数量固定但斜率的“有理复杂度”趋于无穷大的情况下，严格地获得了此类指数的渐近行为的一些理论结果；这将在另一篇论文中报告。

不出所料，AlphaEvolve 非常擅长发现我们提供的验证代码中的“漏洞”，例如使用退化解或对近似解过于宽容的评分，从而提出一些理论上在我们代码下得分很高，但实际上并不符合问题本质的输入方案。例如，当我们要求它（链接正在建设中）寻找极端几何问题的配置时，例如定位每个顶点都与其他四个顶点等距的多边形，我们最初将验证器编写为仅接受在一定数值精度范围内相等的距离，此时 AlphaEvolve 会迅速将许多点放置在几乎相同的位置，导致其计算出的距离无法区分。因此，设计一个不可被利用的验证器需要投入大量的人力，例如使用精确算术（或区间算术）而非浮点算术，并在测量存在不确定性的情况下采用保守的最坏情况界限来确定分数。例如，在测试 AlphaEvolve 解决“移动沙发”问题及其变体时，我们设计了一个保守的评分函数，该函数仅计算我们能够明确证明始终位于走廊内的沙发部分（而不仅仅是 AlphaEvolve 提供的用于描述沙发轨迹的离散时间集），以防止其利用“裁剪”类型的伪影。这样做之后，它的表现相当出色，例如重新发现了原始沙发问题的最优“Gerver 沙发”，并且还发现了其他问题变体（例如 3D 沙发问题）的新沙发设计。

对于一些著名的未解猜想（例如，西多连科猜想、森多夫猜想、克鲁泽克斯猜想、椭圆问题等），AlphaEvolve 通常能够找到之前已知的候选优化器（被猜想为最优解），但未能找到任何更强的反例：因此，我们并没有证伪任何重要的未解猜想。当然，一个显而易见的解释是，这些猜想实际上是正确的；除了少数存在匹配的“对偶”优化问题的情况外，AlphaEvolve 只能提供此类问题的单侧界限，因此无法最终确定这些被猜想的优化器是否真的是最优解。另一个可能的解释是，AlphaEvolve 基本上尝试了之前研究这些问题的研究人员私下尝试过的所有“显而易见”的构造方法，但由于结果为阴性而未公开发表。然而，我认为使用这些工具系统地记录负面结果（粗略地说，即对某个猜想的“显而易见”的反例进行搜索并未推翻该猜想）至少是有价值的，而这些结果目前充其量只是“民间传说”式的。这似乎类似于LLM深度研究工具可以发挥的作用：系统地记录自动化文献检索的结果（包括正面和负面结果），作为对通常只报告正面结果的人工文献综述的补充。此外，当我们把注意力转移到一些研究较少的著名猜想变体时，我们发现了一些新的发现。例如，虽然AlphaEvolve只找到了Sendov猜想![{z^n-1}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfT0ibiawYFE9W3voatPxZeT2WWIQdiaTWXC22wMGkADz49CULL47uibmwKw/640?wx_fmt=png&from=appmsg)的标准极端化形式，以及Borcea猜想、Schmeisser猜想或Smale猜想等变体，但它确实揭示了de Bruin和Sharma猜想的一些潜在的双参数扩展，而这些扩展此前在文献中并未提及。 （对于这个问题，我们并非直接优化某个变分标量，而是优化一个二维的可能取值范围，我们可以调整 AlphaEvolve 框架来处理这种情况。）未来，我设想这类工具可以作为提出任何新猜想时的有效“健全性检验”，因为用这类工具检验猜想以确保不存在“显而易见”的反例将成为一种常见的做法（同时也要记住，这距离支持该猜想的决定性证据还相差甚远）。

AlphaEvolve 在不同的数学领域表现并不均衡。在分析数论问题上测试该工具时，例如设计用于素数定理初等近似的筛法权重，即使给予适当的专家提示，它也难以利用问题中的数论结构（尽管这些提示在其他问题中已被证明有效）。这可能是我们这边提示的问题，或者数论优化问题本身就不太适合这种基于 LLM 的进化方法。另一方面，当构造具有一定的代数结构时，AlphaEvolve 的表现似乎不错，例如有限域 Kakeya 集和 Nikodym 集问题，我们稍后会讨论这些问题。

在我们的许多实验中，我们处理的是固定维度的问题，例如，![{n}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfCJTOy0bTtAibKaxcK0gbDPzQ61aTt6MfqTxKiaQtMrJSZ8fBMSpRVDDw/640?wx_fmt=png&from=appmsg)对于给定的 值，尝试将形状最优地排列到一个更大的形状中![{n}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfCJTOy0bTtAibKaxcK0gbDPzQ61aTt6MfqTxKiaQtMrJSZ8fBMSpRVDDw/640?wx_fmt=png&from=appmsg)。然而，我们发现，在某些情况下，如果我们让 AlphaEvolve 生成以 等参数作为![{n}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfCJTOy0bTtAibKaxcK0gbDPzQ61aTt6MfqTxKiaQtMrJSZ8fBMSpRVDDw/640?wx_fmt=png&from=appmsg)输入的代码，并针对一组适当采样的不同大小的 值测试该代码的输出![{n}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfCJTOy0bTtAibKaxcK0gbDPzQ61aTt6MfqTxKiaQtMrJSZ8fBMSpRVDDw/640?wx_fmt=png&from=appmsg)，那么它有时可以将针对较小参数值找到的构造推广到较大的参数值；例如，在今年国际数学奥林匹克竞赛 (IMO) 著名的第六题中，它可以使用这种技术找到瓦片的最优排列方式，而当时没有任何前沿模型能够做到这一点（尽管 AlphaEvolve 无法证明这种排列方式实际上是最优的）。该技术的另一个有效应用是在低维向量空间中寻找不同大小的有限域上的小规模有限域 Kakeya 集和 Nikodym 集。对于 Kakeya 集![{{\mathbf F}_q^d}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3Cfjt1yCCtlH8sD6GRiaFc5KoevcD0FmRLLUrbflmyMWo9VG72fe4Fia7GQ/640?wx_fmt=png&from=appmsg)，它找到了基于二维二次剩余的已知最优构造，并且在三维空间中略胜一筹（误差项大小为![{O(q)}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3Cf5rwRfn8Cibnez7WIHGlicuiajBl88qstia5bjfSvOhUcokSDGF8noNW2xw/640?wx_fmt=png&from=appmsg)）。这是一个代数构造（仍然涉及二次剩余），我们通过经验发现，并首先使用 Gemini 的“Deep Think”工具找到一个非正式证明，然后使用 Google Deepmind 的“AlphaProof”工具将其转换为形式化的 Lean 证明，从而证明了它的正确性。我们一度认为它在四维空间中找到了一个构造，该构造比![{O(q^3)}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfnA8oFfp6rNrddEP3q2TE7rJBXw5LhibmheBAMmr85fgn7bIpyQ10t5g/640?wx_fmt=png&from=appmsg)我们认为的已知最优构造有了更显著的改进（阶数为 ），但我们随后发现，本质上相同的构造已经出现在Bukh 和 Chao 的一篇论文中（https://arxiv.org/abs/2108.00074），尽管它仍然能够更精确地计算误差项（精度为![{O(q^{3/2})}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfKtrUstPHibiaHH3VOBcIk3WOKT5iaI05rwLvgfzgRYibcxCicL5KNwjMjHQ/640?wx_fmt=png&from=appmsg)而不是![{O(q^2)}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfjtV79JiazVuK9dxjwicTgXM1shj33wZC5wX0oDOWia6SRDic8N5PKLDdeg/640?wx_fmt=png&from=appmsg)，此时误差项涉及 Lang-Weil 不等式，并且不太可能有闭合形式的解）。或许 AlphaEvolve 在其训练数据中以某种方式吸收了 Bukh-Chao 构造，从而实现了这一点。然而，当我们用 Nikodym集（预期具有渐近密度）测试该工具时，却发现并非如此。![{1}](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIRLaxsianbpicWr9xgMibv3CfCBMW2XUic4W2SvDia6RNicziaaSXhTmkxDVAibdEveZZRynnyn8fhguYuMA/640?wx_fmt=png&from=appmsg)尽管这一点尚未得到证实），但它确实在三维空间中发现了一些全新的此类集合构造方法，这些方法基于从整个空间中移除二次簇。在再次使用“深度思考”分析这些构造方法后，我们发现它们不如纯随机构造（事后看来，尝试纯随机构造是显而易见的）；然而，它们启发了一种混合构造方法，该方法移除随机二次簇并进行一些额外的清理，最终结果优于纯代数构造和纯随机构造。这一结果（以及完全由人工生成的证明）将在后续论文中发表。