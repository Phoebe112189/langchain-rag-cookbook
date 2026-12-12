---
eid: 75a2f93fb0a8
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:47:58'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwZaic9nXTVW5N76dbVNgmebrmAHZHxSpaZvVo5ySia56xXb4WnPmIBbeg/0?wx_fmt=jpeg)

谷歌开源T5Gemma 2端侧模型，基于Gemma 3打造，极强视觉理解与长文本处理能力
============================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

谷歌 DeepMind 最新研究 T5Gemma 2，通过特定的转换配方，现有的纯解码器模型可以重生为具备极强视觉理解与长文本处理能力的编码器-解码器架构，且无需从头训练。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwmzvlyMUCuR21zaiagibUiaicia6Qe6Sg8Mn2faE6zA0unR9GKp8JtD2oBicQ/640?wx_fmt=png&from=appmsg)

DeepMind 团队基于 Gemma 3 打造了全新的 T5Gemma 2 模型家族，包含 2.7 亿、10 亿和 40 亿参数三个版本。

通过复用 Gemma 3 的权重并引入 Tied Embedding（绑定词嵌入）和 Merged Attention（合并注意力）两项关键技术，在保持轻量化的同时，实现了在多语言、多模态以及长上下文任务上的显著性能飞跃，尤其是在 128K 长文本检索任务上展现出了编码器-解码器架构的独特优势。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwicbg5o9peKI814HtEAwbOZagcKWypr4m6DoqAUgcCyyNNMy3W6glB4A/640?wx_fmt=png&from=appmsg)

从纯文本到全模态理解的进化之路
===============

大语言模型的发展历程中，纯解码器架构（Decoder-only）凭借其在生成任务上的卓越表现占据了统治地位。

这种架构虽然在文本生成上如鱼得水，但在处理需要深度理解上下文的任务时，往往显得力不从心。

绝大多数此类模型是盲人，它们仅能处理文本数据，面对视觉信息时存在天然屏障，且受限于上下文窗口的长度，难以通过全局视野来获取精准信息。

谷歌 DeepMind 团队反其道而行之，推出了 T5Gemma 2。

这是一套通过 UL2（Unifying language learning paradigms）目标将纯解码器模型改造为编码器-解码器模型（Encoder-Decoder）的通用方法论。

该方法不仅继承了 Gemma 3 强大的基础能力，还补齐了其在视觉感知和长文本理解上的短板。

T5Gemma 2 的核心逻辑在于适配。

团队并未选择昂贵的从头预训练，而是直接初始化自 Gemma 3 的纯解码器检查点，通过架构调整将其转化为编码器-解码器形式。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwJKBaic7tnvp2NagESWRjGArvr5LGX4ibkol58bMB3cpAV8XYTFe8wg4Q/640?wx_fmt=png&from=appmsg)

这种架构的优越性在于分工明确。

编码器负责看和读，利用双向注意力机制对输入的文本或图像进行全方位的深层表征理解。

解码器负责写，专注于基于编码器的理解结果生成流畅的文本回复。

为了赋予模型视觉能力，T5Gemma 2 引入了与 Gemma 3 相同的 SigLIP（Sigmoid Loss for Language Image Pre-training）视觉编码器。

图像被处理成 256 个嵌入 token，直接喂给编码器。

这意味着视觉信号对于编码器中的每一个文本 token 都是全程可见的，实现了真正意义上的模态融合。

在长文本处理上，团队采用了位置插值方法，将处理能力从训练时的 16K 扩展到了推理时的 128K 甚至更长。

这种架构在处理长达 128K 的上下文时，表现出了超越同级纯解码器模型的稳定性，证明了编码器-解码器架构在信息检索和全局理解上的独特天赋。

合并注意力机制打破参数冗余
=============

编码器-解码器架构通常面临一个棘手的问题，即参数量的膨胀。

相比纯解码器模型，它多出了一个完整的编码器模块，这在追求轻量化的端侧模型（如 2.7 亿和 10 亿参数级别）中是一个巨大的负担。

T5Gemma 2 团队提出了两项极具创意的技术方案来解决这一痛点，旨在在不牺牲性能的前提下大幅削减参数。

第一项技术是绑定词嵌入（Tied Word Embedding）。

在传统的模型设计中，编码器的输入、解码器的输入以及解码器的输出层通常使用独立的词嵌入矩阵。

这对于词汇量巨大的模型来说，占据了惊人的参数比例。

T5Gemma 2 选择将这三者的嵌入矩阵完全共享。

根据论文中的消融实验数据，这一操作在几乎不影响模型性能的情况下，减少了约 10.5% 的参数量。

这证明了不同模块间的词嵌入表达存在极高的冗余度，完全可以复用。

第二项更具突破性的技术是合并注意力（Merged Attention）。

在标准的编码器-解码器块中，交叉注意力（Cross-Attention）通常作为一个独立的子层，插入在自注意力（Self-Attention）和前馈网络之间。

这种设计增加了计算步骤，也增加了参数。

研究团队发现，自注意力和交叉注意力的本质都是从历史信息中聚合相关特征，功能高度相似。

于是他们将这两个模块合并为一个单一的联合注意力模块。

具体实现上，模型将编码器的输出与解码器的输入在序列维度上进行拼接，通过掩码机制控制可见性，使得两类注意力可以在同一个矩阵运算中并行完成。

数学推导显示，通过共享查询（Q）、键（K）、值（V）的投影矩阵，模型可以大幅减少权重参数。

这一改进进一步节省了 6.5% 的参数。

虽然实验显示合并注意力导致了约 0.3 个百分点的轻微性能下降，但考虑到其带来的计算效率提升和参数缩减，这是一个极具性价比的权衡。

团队还尝试过另一种激进的减负方案，即仅在特定的解码器层中保留交叉注意力。

实验结果并不理想，性能下降了约 1.3 个百分点，表明交叉注意力对于解码器获取编码器信息至关重要，不能随意阉割。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYw3CXegdvcREbzheJd99gAvvP72E2xm30eJNVM67tCiaDLdpZQj07MEbw/640?wx_fmt=png&from=appmsg)

最终的 T5Gemma 2 架构成功地将解码器的结构极简化，使其与编码器结构高度对称，不仅方便了参数初始化，也为未来的架构统一提供了新思路。

无强化学习下的纯粹性能验证
=============

T5Gemma 2 的训练过程不仅是对架构的验证，也是对数据策略的一次精简实验。

预训练数据严格遵循 Gemma 3 的配方，包含了多语言网络文档、代码、数学语料库以及图像数据。

为了适应编码器-解码器架构，团队使用 UL2 目标对数据进行了预处理。

文本数据被转化为输入与目标对，序列长度均限制在 16K 以内。

训练采用了五种不同的去噪任务，混合比例设定为 1:1:1:1:4。

这些任务包括不同跨度长度和不同腐败率的组合，旨在迫使模型在不同的上下文粒度下学习语言的内在联系。

对于视觉数据，策略相对简单，仅使用前缀语言建模（Prefix Language Modeling）。

图像对应的 token 序列作为前缀，后续的文本描述作为预测目标。

这里值得注意的是，整个预训练过程没有使用蒸馏技术。

团队在消融实验中发现，蒸馏带来的收益高度依赖于教师模型与学生模型的能力匹配度，且数据加载开销巨大。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwzE779VtQu9vZz3uW1YFcNpJjFry5kUibvLeqD9QBRXP9SgiaVJGunuLQ/640?wx_fmt=png&from=appmsg)

最终，T5Gemma 2 放弃了蒸馏，单纯依靠 UL2 目标在约 2 万亿（2T）token 上完成了预训练。

在后训练（Post-training）阶段，策略同样保持了极简风格。

与 Gemma 3 使用强大的教师模型蒸馏和强化学习（RL）微调不同，T5Gemma 2 仅进行了轻微的监督微调（SFT）和蒸馏学习。

这种轻量级的后训练意味着，论文中展示的性能数据仅仅是该模型的下限。

如果引入更复杂的强化学习流程，T5Gemma 2 的潜力还有巨大的释放空间。

长文本与多模态的压倒性优势
=============

评估环节涵盖了推理、代码、多语言、多模态和长上下文五大维度的基准测试。

T5Gemma 2 的表现不仅稳固，在特定领域甚至实现了对基座模型 Gemma 3 的反超。

我们先看预训练阶段的成绩单。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwfkluslZX5wW3t6BugxY5YTBp9GO6z58T9YsBibYdb9yicWicia5dyxVsFg/640?wx_fmt=png&from=appmsg)

在 2.7 亿和 10 亿参数的小模型赛道上，T5Gemma 2 在推理和代码任务上展现出了惊人的竞争力。

10 亿参数版本（1B-1B），在推理任务（Reasoning and Factuality）上的平均得分达到了 49.1，略高于 Gemma 3 1B 的 49.0。

考虑到这是经过架构转换后的模型，能保持原有语言能力不退化本身就是一种胜利。

而在多模态和长上下文领域，T5Gemma 2 开始展露超强性能。

Gemma 3 的 2.7 亿和 10 亿参数版本是纯文本模型，完全不具备视觉能力。

相比之下，T5Gemma 2 270M 在多模态基准（Multimodal）上取得了 35.1 的平均分，1B 版本更是达到了 49.8。

在长上下文基准（Long Context）上，优势更加明显。

T5Gemma 2 1B 在 Ruler 128K 测试中取得了 35.1 的高分，而同尺寸的 Gemma 3 仅有 7.0。

这种数量级的差异，直接证明了编码器-解码器架构在处理超长信息检索时的天然优越性。

来到后训练阶段，这种优势进一步放大。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowoVIzEN4V4KW2PF8LYGzYwytuNtKFw7rv2icAMzX83Zdicia6GkvSty6fFHvyPc2hfZQrDoJgJwdzbA/640?wx_fmt=png&from=appmsg)

在多模态任务中，T5Gemma 2 1B 的平均分达到了 50.1，远超纯文本模型。

在 ChartQA、DocVQA 等需要视觉文档理解的任务上，T5Gemma 2 展现了极高的实用价值。

最令人印象深刻的是长上下文性能的保持。

尽管预训练序列长度只有 16K，T5Gemma 2 却能通过位置插值完美泛化到 128K 长度。

在 Ruler 32K 测试中，T5Gemma 2 4B 获得了 83.1 的高分，大幅领先 Gemma 3 4B 的 61.3。

甚至在最具挑战性的 MRCR 128K 任务上，T5Gemma 2 4B 也以 57.7 的成绩压倒了 Gemma 3 4B 的 41.9。

这一结果有力地反驳了编码器-解码器模型不适合长文本的传统偏见，反而证明了其双向注意力机制在信息提取上的高效性。

T5Gemma 2 通过巧妙的架构适配，重用现有的纯解码器资产，构建出视觉敏锐、记忆深远的编码器-解码器模型，为小参数模型的高性能应用开辟了新路径。

参考资料：

https://blog.google/technology/developers/t5gemma-2/

https://huggingface.co/collections/google/t5gemma-2

https://arxiv.org/pdf/2512.14856

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)