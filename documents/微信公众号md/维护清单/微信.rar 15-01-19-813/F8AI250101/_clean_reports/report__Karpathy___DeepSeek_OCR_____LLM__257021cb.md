# 删除报告：Karpathy_对_DeepSeek_OCR_论文的评论_对于_LLM_来说_像素输入比文本输入更好吗_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/Karpathy_对_DeepSeek_OCR_论文的评论_对于_LLM_来说_像素输入比文本输入更好吗_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__Karpathy___DeepSeek_OCR_____LLM__257021cb.md

## 统计
- 原始行数: 13
- 正则后行数: 2
- 最终行数: 2
- 正则删除行数(估算): 7
- LLM二次删除行数: 0
- 最终删除行数(估算): 7
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBeS1KKWYXK7Uibg4Bt2E53FGkhdiaBibDwIYTG40TLFAOd3NGvrMeRA92A/0?wx_fmt=jpeg)
- =====================================================
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- Andrej Karpathy
- 我很喜欢新的 DeepSeek-OCR 论文。它是一个很好的 OCR 模型（可能比 dots 差一点），而且数据收集等等也不错，但无论如何，这都无所谓。  对我来说（尤其是作为一个内心深处研究计算机视觉，暂时伪装成自然语言专家的人）更有趣的部分是，对于 LLM 来说，像素是否比文本更适合作为输入？文本标记在输入端是否浪费资源，甚至很糟糕。  也许更合理的是，LLM 的所有输入都应该是图像。即使你碰巧有纯文本输入，也许你更愿意先渲染它，然后再输入： - 更多信息压缩（参见论文） =>更短的上下文窗口，更高的效率 - 明显更为通用的信息流=>不仅仅是文本，还包括粗体文本、彩色文本、任意图像。 - 现在可以轻松地使用双向注意力来处理输入，并且默认情况下，而不是自回归注意力 - 功能更加强大。 - 删除（输入端的）分词器！！我已经吐槽过我有多讨厌分词器了。分词器很丑陋，独立存在，而且不是端到端的。它“导入”了 Unicode 和字节编码的所有丑陋之处，继承了大量历史包袱，以及安全/越狱风险（例如连续字节）。它让两个肉眼看起来相同的字符在网络内部看起来像两个完全不同的 token。一个微笑的表情符号看起来像一个奇怪的 token，而不是……一个真正的笑脸，包括像素等等，以及它带来的所有迁移学习。分词器必须移除。  OCR 只是众多有用的视觉->文本任务之一。文本->文本任务可以转换为视觉->文本任务。反之则不行。  很多用户信息都是图像，但解码器（助手的响应）仍然是文本。如何真实地输出像素……或者说，如果你想要输出像素，那就不那么明显了。  现在我还必须克制住对仅支持图像输入的 nanochat 版本的追求的冲动……
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBUd6Rpm0UQAhDtnXRqxFMBcactajpFzByuYlz03GNBqunwySoBxqHvg/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBeS1KKWYXK7Uibg4Bt2E53FGkhdiaBibDwIYTG40TLFAOd3NGvrMeRA92A/0?wx_fmt=jpeg)
- =====================================================
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- Andrej Karpathy
- 我很喜欢新的 DeepSeek-OCR 论文。它是一个很好的 OCR 模型（可能比 dots 差一点），而且数据收集等等也不错，但无论如何，这都无所谓。  对我来说（尤其是作为一个内心深处研究计算机视觉，暂时伪装成自然语言专家的人）更有趣的部分是，对于 LLM 来说，像素是否比文本更适合作为输入？文本标记在输入端是否浪费资源，甚至很糟糕。  也许更合理的是，LLM 的所有输入都应该是图像。即使你碰巧有纯文本输入，也许你更愿意先渲染它，然后再输入： - 更多信息压缩（参见论文） =>更短的上下文窗口，更高的效率 - 明显更为通用的信息流=>不仅仅是文本，还包括粗体文本、彩色文本、任意图像。 - 现在可以轻松地使用双向注意力来处理输入，并且默认情况下，而不是自回归注意力 - 功能更加强大。 - 删除（输入端的）分词器！！我已经吐槽过我有多讨厌分词器了。分词器很丑陋，独立存在，而且不是端到端的。它“导入”了 Unicode 和字节编码的所有丑陋之处，继承了大量历史包袱，以及安全/越狱风险（例如连续字节）。它让两个肉眼看起来相同的字符在网络内部看起来像两个完全不同的 token。一个微笑的表情符号看起来像一个奇怪的 token，而不是……一个真正的笑脸，包括像素等等，以及它带来的所有迁移学习。分词器必须移除。  OCR 只是众多有用的视觉->文本任务之一。文本->文本任务可以转换为视觉->文本任务。反之则不行。  很多用户信息都是图像，但解码器（助手的响应）仍然是文本。如何真实地输出像素……或者说，如果你想要输出像素，那就不那么明显了。  现在我还必须克制住对仅支持图像输入的 nanochat 版本的追求的冲动……
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhI4JUicibSHgkEVTauqYSMtJBUd6Rpm0UQAhDtnXRqxFMBcactajpFzByuYlz03GNBqunwySoBxqHvg/640?wx_fmt=png&from=appmsg)
