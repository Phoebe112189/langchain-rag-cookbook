# 删除报告：_论文_AI与内存墙.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_AI与内存墙.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__AI__ad051948.md

## 统计
- 原始行数: 254
- 正则后行数: 225
- 最终行数: 225
- 正则删除行数(估算): 14
- LLM二次删除行数: 0
- 最终删除行数(估算): 14
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMiaHwFemkictZkHPh4c1fj5bqJ5WNKLbtEudp6Va9cTU8BNt5CiaZXxcXA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   **作者**：Amir Gholami, Zhewei Yao, Sehoon Kim, Coleman Hooper, Michael W. Mahoney, Kurt Keutzer1
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMY7ia5sffaCXtl0WjLPGke8DHcZicDpCay2pMhT2JslzRmqf4jGhlcicoQ/640?wx_fmt=png&from=appmsg)图1：不同代际的互连和内存带宽扩展与峰值FLOPS的扩展对比图。可以明显看出，带宽的增长速度相对较慢。为了规范化硬件峰值FLOPS，我们采用了R10000系统，因为它曾被用于报告训练LeNet-5的成本\[22\]。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMWzaEAPrWUQHUhk3ibgNoX9zuJru7CrHObOaFgfVIRT14NlZXeMAiaatw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMJ6rEia27ianibGibRUW2nGELhB8iaAwwbC0QeOl8LwkMZTdVqBDZKgIGXNg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMtABVX50GlooHnGnjGaKwQCKAoFmxYKYhBfWT5M5uvpFDQl90Z8sdDw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMJMqQeyzlRcDwegsURLLYhOuxkjJCy6GQJibtygKEq0OpEzO0Axz0hibA/640?wx_fmt=png&from=appmsg)图3：针对BERT-Base、BERT-Large和GPT-2模型在处理/生成不同序列长度且批量大小为1的情况下的分析结果。(a) 总推理FLOPs：请注意，编码器模型具有更高的FLOPs；(b) 总推理内存操作（MOPs）：请注意，解码器GPT模型由于其矩阵-向量类型操作相比编码器模型的矩阵-矩阵操作具有数量级更多的MOPs；(c) 算术强度：请注意，GPT-2具有数量级更小的算术强度，这使得它难以有效利用给定硬件的计算单元；(d) 处理输入序列长度为128的BERT-Base模型的不同模型端到端延迟归一化：请注意，尽管解码器模型的FLOPs较小，但其运行时间最慢。详见\[18\]。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvM83aPmtiaEVmTg5pXicje4Jdkopzfu1juVkV1qs7EELHdbR3GnSibgicNeQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMp0Xk5fTp1O6r0nQuUsMibzADg2M00iaHlojf1vAbictJrHlrcic73k5Heg/640?wx_fmt=png&from=appmsg)图2：(a) 多年来SOTA模型参数数量的演变趋势，以及AI加速器内存容量（绿色点）的变化情况。大型Transformer模型的参数数量以每两年410倍的速度呈指数增长，而单个GPU的内存容量每两年仅增长2倍。这里仅考虑了非推荐系统模型（红圈）来计算Transformer模型的增长率。GPU内存的扩展情况通过将相应的内存大小除以6来绘制，以此作为与相应容量一起训练的最大模型的近似上限。(b) 不同计算机视觉（CV）、自然语言处理（NLP）和语音模型训练SOTA模型所需的计算量（以Peta FLOPs为单位），以及Transformer模型的不同扩展速度（750倍/2年）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMpavkDjkdCf88KIEkzaE4HibN7PwXYglIt1jLDWn5H1EPZlicetGCn7Qw/640?wx_fmt=png&from=appmsg)图4：训练不同NN模型所需的内存量。在此，CV模型使用的优化器是SGD+动量，NLP模型则使用ADAM。从图中可见，基于当前GPU的内存大小，数据科学家在发现/设计新模型方面展现出了一个有趣的趋势。每当GPU内存容量增加时，他们都会设计出更新的模型。因此，突破这一所谓的GPU内存墙可能会进一步推动新的技术创新。详见\[15\]中关于检查点的更多细节。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMiaHwFemkictZkHPh4c1fj5bqJ5WNKLbtEudp6Va9cTU8BNt5CiaZXxcXA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   **作者**：Amir Gholami, Zhewei Yao, Sehoon Kim, Coleman Hooper, Michael W. Mahoney, Kurt Keutzer1
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMY7ia5sffaCXtl0WjLPGke8DHcZicDpCay2pMhT2JslzRmqf4jGhlcicoQ/640?wx_fmt=png&from=appmsg)图1：不同代际的互连和内存带宽扩展与峰值FLOPS的扩展对比图。可以明显看出，带宽的增长速度相对较慢。为了规范化硬件峰值FLOPS，我们采用了R10000系统，因为它曾被用于报告训练LeNet-5的成本\[22\]。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMWzaEAPrWUQHUhk3ibgNoX9zuJru7CrHObOaFgfVIRT14NlZXeMAiaatw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMJ6rEia27ianibGibRUW2nGELhB8iaAwwbC0QeOl8LwkMZTdVqBDZKgIGXNg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMtABVX50GlooHnGnjGaKwQCKAoFmxYKYhBfWT5M5uvpFDQl90Z8sdDw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMJMqQeyzlRcDwegsURLLYhOuxkjJCy6GQJibtygKEq0OpEzO0Axz0hibA/640?wx_fmt=png&from=appmsg)图3：针对BERT-Base、BERT-Large和GPT-2模型在处理/生成不同序列长度且批量大小为1的情况下的分析结果。(a) 总推理FLOPs：请注意，编码器模型具有更高的FLOPs；(b) 总推理内存操作（MOPs）：请注意，解码器GPT模型由于其矩阵-向量类型操作相比编码器模型的矩阵-矩阵操作具有数量级更多的MOPs；(c) 算术强度：请注意，GPT-2具有数量级更小的算术强度，这使得它难以有效利用给定硬件的计算单元；(d) 处理输入序列长度为128的BERT-Base模型的不同模型端到端延迟归一化：请注意，尽管解码器模型的FLOPs较小，但其运行时间最慢。详见\[18\]。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvM83aPmtiaEVmTg5pXicje4Jdkopzfu1juVkV1qs7EELHdbR3GnSibgicNeQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMp0Xk5fTp1O6r0nQuUsMibzADg2M00iaHlojf1vAbictJrHlrcic73k5Heg/640?wx_fmt=png&from=appmsg)图2：(a) 多年来SOTA模型参数数量的演变趋势，以及AI加速器内存容量（绿色点）的变化情况。大型Transformer模型的参数数量以每两年410倍的速度呈指数增长，而单个GPU的内存容量每两年仅增长2倍。这里仅考虑了非推荐系统模型（红圈）来计算Transformer模型的增长率。GPU内存的扩展情况通过将相应的内存大小除以6来绘制，以此作为与相应容量一起训练的最大模型的近似上限。(b) 不同计算机视觉（CV）、自然语言处理（NLP）和语音模型训练SOTA模型所需的计算量（以Peta FLOPs为单位），以及Transformer模型的不同扩展速度（750倍/2年）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibaMJVeJlas4ZLicVciaQ5VvMpavkDjkdCf88KIEkzaE4HibN7PwXYglIt1jLDWn5H1EPZlicetGCn7Qw/640?wx_fmt=png&from=appmsg)图4：训练不同NN模型所需的内存量。在此，CV模型使用的优化器是SGD+动量，NLP模型则使用ADAM。从图中可见，基于当前GPU的内存大小，数据科学家在发现/设计新模型方面展现出了一个有趣的趋势。每当GPU内存容量增加时，他们都会设计出更新的模型。因此，突破这一所谓的GPU内存墙可能会进一步推动新的技术创新。详见\[15\]中关于检查点的更多细节。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
