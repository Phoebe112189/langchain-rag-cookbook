# 删除报告：为什么_LLM_不擅长_OCR.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/为什么_LLM_不擅长_OCR.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__LLM___OCR__9d7f76a2.md

## 统计
- 原始行数: 176
- 正则后行数: 149
- 最终行数: 149
- 正则删除行数(估算): 25
- LLM二次删除行数: 0
- 最终删除行数(估算): 25
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgxUp2nIpfyiaD8PSIfTiaOIicWzrdOUpJNu1SR0MlKfLI2NPia9r0XWolyQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgdchqibictwtXg0zgLicxGyib1tDdrpHFJYsMOm7OicFFEfibkDV1hh0L9Wug/640?wx_fmt=png&from=appmsg)
- 当我们创办 Pulse 时，我们的目标是为运营/采购团队打造一款产品，帮助他们处理困在数百万电子表格和 PDF 中的关键业务数据。但我们当时并不知道，我们在实现这一目标的过程中遇到了一个关键障碍，它重新定义了我们开发 Pulse 的方式。 
- LLM 不擅长处理复杂的 OCR，而且这种情况可能持续一段时间。LLM 非常适合许多文本生成或摘要任务，但它们在 OCR 这种精确、注重细节的工作上却表现不佳——尤其是在处理复杂的布局、不常见的字体或表格时。这些模型很懒惰，通常不会遵循数百页的提示指令，无法解析信息，并且“思考”太多。 
- 这不是从头开始的 LLM 架构课程，但了解为什么这些模型的概率性质会在 OCR 任务中导致致命错误非常重要。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg33EDpAD4CGf9cl2H5Zg3YmFg3u7wZF7bJvXVl6anH0eERrMYwcaKWA/640?wx_fmt=png&from=appmsg)
- 从更技术层面深入探讨，注意力机制存在一些盲点。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg8UglLDL528YEbfmUickTVVvpyod9OXqEDMbDx5jOOSUUR9KI9xZtiaLA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgGKt89TUdcwJwnicQ0v9ibjgedVUNllykVEs92TwIT00mrOzKr8vJGdiaA/640?wx_fmt=png&from=appmsg)
- 2024 年 7 月（人工智能领域的几千年前）有一篇很棒的论文，题为“视觉语言模型是盲目的”，强调了 5 岁儿童可以完成的视觉任务上令人震惊的糟糕表现。更令人震惊的是，我们对最新的 SOTA 模型、OpenAI 的 o1、Anthropic 的 3.5 Sonnet（新）和谷歌的 Gemini 2.0 flash 进行了相同的测试，所有这些都犯了完全相同的错误。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqgjt1Bd1OhPvJcL1SmoeTqbEn2Buq1UMna9ShGibCGBNWdDtWtpCkNwKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg06HxodmwuJVicUdGEmnuOOXv09vcNXtgDMG9RK5XTOc6uL32zmpD4Gg/640?wx_fmt=png&from=appmsg)
- 随着图像变得越来越复杂（但人类仍然可以计算），性能会急剧下降。上面的正方形示例本质上是一个表格，随着表格嵌套，对齐和间距变得奇怪，语言模型无法解析这些表格。 
- 表格结构识别和提取可能是当今数据提取中最困难的部分——来自 NeurIPS 等顶级会议和微软等顶级研究实验室的无数论文都旨在解决这个问题。特别是对于 LLM，在处理表格时，模型会将复杂的 2D 关系展平为 1D 标记序列。这种转换会丢失有关数据关系的关键信息。我们已经通过所有 SOTA 模型运行了一些复杂的表格，输出如下，您可以自己判断它们的性能有多差。当然，这不是一个定量基准，但我们发现视觉测试是一个相当不错的近似值。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgmKdeibIds2JPDTlrxQ3oiaiaSx9sU1Lxa73bKy8IndlM0ZuwNFpficTia7w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgCqYXicsibHfoq0azjuSrJX8w4r864z47JY3WzTSrronZLa0OyGbxuRKg/640?wx_fmt=png&from=appmsg)
- 迅速的： 
- 你是一位完美、准确、可靠的文档提取专家。你的任务是细致分析提供的开源文档，并将其所有内容提取为详细的 Markdown 格式。 
- 我们观察到几类故障对业务关键型应用程序来说是灾难性的，尤其是在法律和医疗保健等行业。这些严重故障可分为以下几类： 
- 我们遇到的最令人惊讶的行为之一是 LLM 试图解决数学表达式而不是转录它们。例如，我们测试了包含多个数学/物理问题 + 答案的文档：![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg3IxcqibWf5EzgOQHwibepSVTXOsIxemVt7spibIyibuiao7ibibB9a3d98ickw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgpCc12hVXGdHYHBkgZibIJpL2InUX2KGNr8dtrtpnrhDs2H3Z1WXQwRg/640?wx_fmt=jpeg&from=appmsg)
- 也许最令人担忧的是，我们发现包含特定文本模式的 PDF 可能会触发非预期的 LLM 行为。 
- 事实证明，无需进行任何事先微调，就可以欺骗一些 2B、4B 和 7B 参数开源模型。 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgxUp2nIpfyiaD8PSIfTiaOIicWzrdOUpJNu1SR0MlKfLI2NPia9r0XWolyQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgdchqibictwtXg0zgLicxGyib1tDdrpHFJYsMOm7OicFFEfibkDV1hh0L9Wug/640?wx_fmt=png&from=appmsg)
- 当我们创办 Pulse 时，我们的目标是为运营/采购团队打造一款产品，帮助他们处理困在数百万电子表格和 PDF 中的关键业务数据。但我们当时并不知道，我们在实现这一目标的过程中遇到了一个关键障碍，它重新定义了我们开发 Pulse 的方式。 
- LLM 不擅长处理复杂的 OCR，而且这种情况可能持续一段时间。LLM 非常适合许多文本生成或摘要任务，但它们在 OCR 这种精确、注重细节的工作上却表现不佳——尤其是在处理复杂的布局、不常见的字体或表格时。这些模型很懒惰，通常不会遵循数百页的提示指令，无法解析信息，并且“思考”太多。 
- 这不是从头开始的 LLM 架构课程，但了解为什么这些模型的概率性质会在 OCR 任务中导致致命错误非常重要。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg33EDpAD4CGf9cl2H5Zg3YmFg3u7wZF7bJvXVl6anH0eERrMYwcaKWA/640?wx_fmt=png&from=appmsg)
- 从更技术层面深入探讨，注意力机制存在一些盲点。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg8UglLDL528YEbfmUickTVVvpyod9OXqEDMbDx5jOOSUUR9KI9xZtiaLA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgGKt89TUdcwJwnicQ0v9ibjgedVUNllykVEs92TwIT00mrOzKr8vJGdiaA/640?wx_fmt=png&from=appmsg)
- 2024 年 7 月（人工智能领域的几千年前）有一篇很棒的论文，题为“视觉语言模型是盲目的”，强调了 5 岁儿童可以完成的视觉任务上令人震惊的糟糕表现。更令人震惊的是，我们对最新的 SOTA 模型、OpenAI 的 o1、Anthropic 的 3.5 Sonnet（新）和谷歌的 Gemini 2.0 flash 进行了相同的测试，所有这些都犯了完全相同的错误。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqgjt1Bd1OhPvJcL1SmoeTqbEn2Buq1UMna9ShGibCGBNWdDtWtpCkNwKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg06HxodmwuJVicUdGEmnuOOXv09vcNXtgDMG9RK5XTOc6uL32zmpD4Gg/640?wx_fmt=png&from=appmsg)
- 随着图像变得越来越复杂（但人类仍然可以计算），性能会急剧下降。上面的正方形示例本质上是一个表格，随着表格嵌套，对齐和间距变得奇怪，语言模型无法解析这些表格。 
- 表格结构识别和提取可能是当今数据提取中最困难的部分——来自 NeurIPS 等顶级会议和微软等顶级研究实验室的无数论文都旨在解决这个问题。特别是对于 LLM，在处理表格时，模型会将复杂的 2D 关系展平为 1D 标记序列。这种转换会丢失有关数据关系的关键信息。我们已经通过所有 SOTA 模型运行了一些复杂的表格，输出如下，您可以自己判断它们的性能有多差。当然，这不是一个定量基准，但我们发现视觉测试是一个相当不错的近似值。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgmKdeibIds2JPDTlrxQ3oiaiaSx9sU1Lxa73bKy8IndlM0ZuwNFpficTia7w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgCqYXicsibHfoq0azjuSrJX8w4r864z47JY3WzTSrronZLa0OyGbxuRKg/640?wx_fmt=png&from=appmsg)
- 迅速的： 
- 你是一位完美、准确、可靠的文档提取专家。你的任务是细致分析提供的开源文档，并将其所有内容提取为详细的 Markdown 格式。 
- 我们观察到几类故障对业务关键型应用程序来说是灾难性的，尤其是在法律和医疗保健等行业。这些严重故障可分为以下几类： 
- 我们遇到的最令人惊讶的行为之一是 LLM 试图解决数学表达式而不是转录它们。例如，我们测试了包含多个数学/物理问题 + 答案的文档：![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKnRlStyE1mzoKALZJ1Osqg3IxcqibWf5EzgOQHwibepSVTXOsIxemVt7spibIyibuiao7ibibB9a3d98ickw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgpCc12hVXGdHYHBkgZibIJpL2InUX2KGNr8dtrtpnrhDs2H3Z1WXQwRg/640?wx_fmt=jpeg&from=appmsg)
- 也许最令人担忧的是，我们发现包含特定文本模式的 PDF 可能会触发非预期的 LLM 行为。 
- 事实证明，无需进行任何事先微调，就可以欺骗一些 2B、4B 和 7B 参数开源模型。 
