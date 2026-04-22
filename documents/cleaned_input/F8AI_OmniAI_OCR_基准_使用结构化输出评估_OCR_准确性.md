---
eid: 7d48b1d49425
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOZrYLvFq3rxWzPpPo2J5lK2fjHcYz7XcxNJ4ktnYA3pB4hstfH0LdQg/0?wx_fmt=jpeg)

OmniAI OCR 基准：使用结构化输出评估 OCR 准确性
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOWwic0EREdpelGnduPXIrKicGZ587iaQqNwPBvkSRySB0ccn9OHrXhpibYA/640?wx_fmt=png&from=appmsg)

概述

LLM 是否能完全替代传统的 OCR 模型？这已经成为一个越来越热门的话题，尤其是 Gemini 2.0 等模型在成本上与传统 OCR 具有竞争力。

为了回答这个问题，我们运行了一个基准测试，评估传统 OCR 提供商和视觉语言模型之间的 OCR 准确率。该测试针对各种现实世界的文档进行。包括您可能在现实生活中看到的所有复杂、混乱、低质量的扫描件。

评估数据集和方法完全开源。您可以使用Github 上的基准测试存储库自行运行基准测试。您还可以在Hugging Face 存储库中查看基准测试的原始数据。以下结果评估了 1,000 份文档中的顶级 VLM 和 OCR 提供商。我们测量每个提供商的准确性、成本和延迟。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOp3fnWYhOrTqOWAmr5b1Ac0IwIV63SnzNEnbcpPNBjaSib083Y76EE2A/640?wx_fmt=png&from=appmsg)

  

OCR 提供商

我们评估了两类 OCR 提供商：传统 OCR和多模式语言模型。

传统 OCR 提供商（Azure、AWS Textract、Google Document AI 等）使用其默认配置进行评估，但 Azure 除外，它支持原生 Markdown 输出。非结构化使用其“高级”策略进行评估。视觉模型（OpenAI、Gemini、Anthropic 等）被指示将每个文档图像转换为 Markdown 格式，并使用 HTML 作为表格（系统提示）。

您可以在基准存储库中查看所有提供商及其配置的列表。

方法论

主要目标是评估从文档中提取 JSON 的能力。为了评估这一点，Omni 基准测试运行文档 ⇒ OCR ⇒ 提取。测量模型对页面进行 OCR 的能力，并以 LLM 可以解析的格式返回该内容。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwO09UIeaffydceJEg2q7edju7V4vtCQjT5vRnnMuROyLf9z9QOL8GA4g/640?wx_fmt=png&from=appmsg)

我们使用 GPT-4o 作为评判者。使用结构化提取模式传入 OCR 结果 + JSON 模式。我们将其与基本事实 JSON 值进行比较以确定准确性。评估了几个具有结构化输出的 LLM 作为评判者（包括 GPT-4o、Claude 3.5 Sonnet 和 Gemini 2.0 Flash）。GPT 4o 最一致地符合 JSON 模式。

通过将 100% 正确的文本连同相应的 JSON 模式一起传递给 GPT 4o，可以计算出真实准确率。即使输入了完美的文本，GPT 也总会存在一些差异，我们通常会看到真实准确率为 99% (+/-1%)。

测量精度

准确度是通过将 OCR/Extraction 的 JSON 输出与基本事实 JSON 进行比较来衡量的。我们计算 JSON 差异的数量除以基本事实 JSON 中的字段总数。我们认为这种计算方法与现实世界的准确度预期最为接近。

例如：如果你的任务是从文档中提取 31 个值，并且犯了 4 个错误，那么准确率为 87%。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOcr1OtvB0v6JF8khak2icaEbm3DibbOJWOv2FOGMYR8SNHs3RaCQhcXZg/640?wx_fmt=png&from=appmsg)

  

关于数组评分的说明。顺序无关紧要，但任何单个值的变化都将计为两个错误。在下面的例子中，虽然 prediction3 与基本事实仅相差 1 个字符，但得分为 1 个加法 + 1 个减法 ⇒ 准确率为 50%。

反对文本相似性的案例

大多数 OCR 基准测试都依赖于某种形式的文本相似度评分。通常使用  Levenshtein 或其他 基于编辑距离 的计算。然而，这种评分方法会严重惩罚不符合真实数据精确布局的准确文本。

发票是一个很好的例子，说明两段内容完全相同的文本在文本相似度方面的得分可能会大不相同。两列页眉可以以各种方式重新排列，但内容仍然相同。

在下面的例子中，LLM 可以毫无问题地解码两个文本块。所有信息都是 100% 准确的，但标题文本（地址、电话号码等）的轻微重新排列会导致编辑距离得分出现很大差异。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwO3VDX9KTxwrKNicJIBqBgnehXGLoZHFtRRIhtjwfMbmxSdTfFAAPkoWw/640?wx_fmt=png&from=appmsg)

  

数据探索器

数据探索器允许您查看基准测试的原始数据。基准测试使用 1,000 份文档运行。这里显示了前 50 个样本。完整数据集是公开的，可以在 Benchmark Hugging Face 存储库中查看。

每个文档有 4 个相关文件：

*   页面的一个图像
    
*   Markdown 的基本事实
    
*   基本事实 JSON
    
*   相应的 JSON 架构
    

  

基准测试中使用的数据是注释数据和合成数据的混合。您可以在下面的数据资源管理器中的注释/合成标签中看到这一点。文档还按多个附加标签分组（例如表格、手写、照片等）

部分合成数据已应用图像后期处理。这包括应用颗粒/扫描效果、打印和拍摄文档。要了解有关合成数据生成过程的更多信息，请阅读有关无限 PDF 生成器的信息。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOicEtt59pqibBQc6Vx6MQn8h4vKC3J3xdkb2Uia5v43wmchHJeKBeMLqzg/640?wx_fmt=png&from=appmsg)

  

结果

以下结果对 1,000 份文档中 10 个最受欢迎的提供商进行了评估。

总体而言，VLM 的性能与大多数传统 OCR 提供商相当甚至超过它们。最显著的性能提升出现在包含图表/信息图、手写内容或复杂输入字段（即复选框、突出显示字段）的文档中。VLM 在照片和低质量扫描件上的可预测性也更高。它们通常更能“过滤”扫描线、折痕、水印等“噪音”。传统模型往往在高密度页面（教科书、研究论文）以及税务表格等常见文档格式上表现更佳。

内容策略中还有一个独特元素会影响 VLM 性能。例如，GPT 4o 将拒绝处理带照片的身份证或护照图像。返回经典的“对不起，我不能这样做”错误。而且很难提前评估哪些文件会被标记。

JSON 准确性

准确度是通过将 OCR/Extraction 的 JSON 输出与基本事实 JSON 进行比较来衡量的。我们计算 JSON 差异的数量除以基本事实 JSON 中的字段总数。我们认为这种计算方法与现实世界的准确度预期最为接近。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOLI9vEHYDYDdqD01s3KNibe1iav1ibyn7TiaTUWY04YVRGak0GztEClgEcQ/640?wx_fmt=png&from=appmsg)

  

每千页成本

成本按每 1,000 页计算。这是大多数 OCR 提供商的定价方式。对于 VLM，此成本基于处理的令牌数量。VLM 成本主要由输出大小（即页面上的单词数量）决定，因为输出令牌比输入令牌更昂贵。平均 VLM 令牌使用量为 ~1,500 个输入令牌和 ~1,000 个输出令牌。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOj3qSnJanlFTb5bB2yA8hSPEK4x6ALCWbcvZhgIO7YGia1oCzIia45D0w/640?wx_fmt=png&from=appmsg)

  

每页处理时间

延迟以 OCR 单页所需的秒数来衡量。对于 VLM，这将根据页面上的字数而变化（即 LLM 打出页面所需的时间）。平均每页需要约 1,000 个输出标记。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMYeEj22nT79KtWhibyGqwOuicOozIHNILkN39WiaSqEOPz7vbEYfnCvINbH08dwphjOZPjBGaujcOA/640?wx_fmt=png&from=appmsg)

  

这个基准的未来

Omni OCR 基准测试是一项持续不断的努力，旨在为 OCR 提供商提供开源评估。随着新提供商的发布和技术格局的发展，我们将继续评估和更新此基准测试。

为了保持公平的基准，每次新的评估都将使用新的文档数据集进行。这可以防止提供商专门针对评估数据集进行训练。鉴于生成高质量标记数据的成本很高，我们计划每月开源评估集。

虽然我们的目标是创建一个平衡且具有代表性的数据集，但我们认识到某些文档类型可能未被此基准充分覆盖。如果您想在一组专有文档上运行评估框架，则可以使用我们的开源基准框架创建自定义基准。