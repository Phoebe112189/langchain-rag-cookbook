# 删除报告：_论文_Llama_3_模型家族（7_10章）.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_Llama_3_模型家族（7_10章）.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Llama_3__7_10__f706bf92.md

## 统计
- 原始行数: 600
- 正则后行数: 577
- 最终行数: 577
- 正则删除行数(估算): 16
- LLM二次删除行数: 0
- 最终删除行数(估算): 16
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZVcQVrlkBucPGCuZZKRe4qsCcfdndBsKXIN5Ma5KYoMsNddY6jv186A/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZqoORNzK6Tszj67yXLypodej79Zzl8oVe3yjiboNHUcOcbUASSkp5OUw/640?wx_fmt=png&from=appmsg)图28 研究中将多模态能力添加到Llama 3的组合方法的示意图。此方法导致了一个在五个阶段训练的多模态模型：（1）语言模型预训练，（2）多模态编码器预训练，（3）视觉适配器训练，（4）模型微调，以及（5）语音适配器训练。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZTqmv7WdAHqPc08YS7Qs7BVDTJh7mhkkQjicsskTqKXbvaTH0cEqrmlA/640?wx_fmt=png&from=appmsg)表29 我们视觉模块连接到Llama 3后的图像理解性能。我们将模型性能与GPT-4V、GPT-4o、Gemini 1.5 Pro和Claude 3.5 Sonnet进行了比较。4结果使用外部OCR工具获得。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z6iaza7LDKuR6l09mJc6KfHMRL0iaxFEuM9I23R63bZGibicZhLfOLW9OrQ/640?wx_fmt=png&from=appmsg)表30 我们视觉模块连接到Llama 3后的视频理解性能。我们发现，在覆盖长形式和时间视频理解的任务范围内，我们的Llama 3 8B和70B参数的视觉适配器具有竞争力，有时甚至超过了替代模型。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z239ao3ISjSYyhRaa5ES20icTqUBO3vE72Gykz4YaibkJ4EZXKxibUjWMA/640?wx_fmt=png&from=appmsg)图29 我们为Llama 3设计的语音接口的架构。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z0vwm8kQobJ4dibflXicykzrPQkQ9m2mFH4lZ8x64oHAWciaiaTJmC2UynQ/640?wx_fmt=png&from=appmsg)表31 我们语音接口在语音识别任务上的字错误率。我们报告了Whisper、SeamlessM4T和Gemini的性能作为参考。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZROPgxPjSn0gibvQj7J4ceSgyhhnBgkmoDdqerNAHjIdav2rmyicLsfWg/640?wx_fmt=png&from=appmsg)表32 我们语音接口在语音翻译任务上的BLEU分数。我们报告了Whisper和SeamlessM4T的性能作为参考。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z14fzlVtibZpPWgPWFAZyftSKPCcwzcqhKkXe8icy6jTGsp3VQFOklqHA/640?wx_fmt=png&from=appmsg)图30 使用Llama 3语音接口的转录对话示例。这些示例展示了零样本多轮对话和代码切换能力。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZYrSKhZDcl4PFuf1JpTsexs4x0CSLibHicqiahPab5DQetucu4iay65QibXw/640?wx_fmt=png&from=appmsg)表33 我们语音接口在MuTox数据集上的语音毒性。AT指的是增加的毒性百分比（%），LT指的是减少的毒性百分比（%）。
- 对于语音生成，我们重点评估了使用Llama 3嵌入的逐tokens输入流模型在文本规范化和韵律建模任务中的质量。评估重点是与不将Llama 3嵌入作为额外输入的模型进行比较。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZkTayBicOGcEcC9gHsGUScoLaKFHiaMP9FhsJI7QUicdcJ8tFmibZwVOY2w/640?wx_fmt=png&from=appmsg)表34 样本级文本标准化（TN）准确率。我们比较了使用或不使用Llama 3 8B嵌入以及不同右上下文值的模型。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z7dLXoT4PXVVe9JMicoejsIXiaeJqn9evTicDTJCT5zicZtfibhY2retFu1A/640?wx_fmt=png&from=appmsg)表35 韵律建模（PM）评估。左：评估员对Llama 3 8B与仅限流电话基线的PM的偏好。右：评估员对Llama 3 8B与非流电话基线的PM的偏好。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZVcQVrlkBucPGCuZZKRe4qsCcfdndBsKXIN5Ma5KYoMsNddY6jv186A/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZqoORNzK6Tszj67yXLypodej79Zzl8oVe3yjiboNHUcOcbUASSkp5OUw/640?wx_fmt=png&from=appmsg)图28 研究中将多模态能力添加到Llama 3的组合方法的示意图。此方法导致了一个在五个阶段训练的多模态模型：（1）语言模型预训练，（2）多模态编码器预训练，（3）视觉适配器训练，（4）模型微调，以及（5）语音适配器训练。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZTqmv7WdAHqPc08YS7Qs7BVDTJh7mhkkQjicsskTqKXbvaTH0cEqrmlA/640?wx_fmt=png&from=appmsg)表29 我们视觉模块连接到Llama 3后的图像理解性能。我们将模型性能与GPT-4V、GPT-4o、Gemini 1.5 Pro和Claude 3.5 Sonnet进行了比较。4结果使用外部OCR工具获得。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z6iaza7LDKuR6l09mJc6KfHMRL0iaxFEuM9I23R63bZGibicZhLfOLW9OrQ/640?wx_fmt=png&from=appmsg)表30 我们视觉模块连接到Llama 3后的视频理解性能。我们发现，在覆盖长形式和时间视频理解的任务范围内，我们的Llama 3 8B和70B参数的视觉适配器具有竞争力，有时甚至超过了替代模型。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z239ao3ISjSYyhRaa5ES20icTqUBO3vE72Gykz4YaibkJ4EZXKxibUjWMA/640?wx_fmt=png&from=appmsg)图29 我们为Llama 3设计的语音接口的架构。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z0vwm8kQobJ4dibflXicykzrPQkQ9m2mFH4lZ8x64oHAWciaiaTJmC2UynQ/640?wx_fmt=png&from=appmsg)表31 我们语音接口在语音识别任务上的字错误率。我们报告了Whisper、SeamlessM4T和Gemini的性能作为参考。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZROPgxPjSn0gibvQj7J4ceSgyhhnBgkmoDdqerNAHjIdav2rmyicLsfWg/640?wx_fmt=png&from=appmsg)表32 我们语音接口在语音翻译任务上的BLEU分数。我们报告了Whisper和SeamlessM4T的性能作为参考。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z14fzlVtibZpPWgPWFAZyftSKPCcwzcqhKkXe8icy6jTGsp3VQFOklqHA/640?wx_fmt=png&from=appmsg)图30 使用Llama 3语音接口的转录对话示例。这些示例展示了零样本多轮对话和代码切换能力。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZYrSKhZDcl4PFuf1JpTsexs4x0CSLibHicqiahPab5DQetucu4iay65QibXw/640?wx_fmt=png&from=appmsg)表33 我们语音接口在MuTox数据集上的语音毒性。AT指的是增加的毒性百分比（%），LT指的是减少的毒性百分比（%）。
- 对于语音生成，我们重点评估了使用Llama 3嵌入的逐tokens输入流模型在文本规范化和韵律建模任务中的质量。评估重点是与不将Llama 3嵌入作为额外输入的模型进行比较。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1ZkTayBicOGcEcC9gHsGUScoLaKFHiaMP9FhsJI7QUicdcJ8tFmibZwVOY2w/640?wx_fmt=png&from=appmsg)表34 样本级文本标准化（TN）准确率。我们比较了使用或不使用Llama 3 8B嵌入以及不同右上下文值的模型。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8gwVwIDRb12obTWEwljS1Z7dLXoT4PXVVe9JMicoejsIXiaeJqn9evTicDTJCT5zicZtfibhY2retFu1A/640?wx_fmt=png&from=appmsg)表35 韵律建模（PM）评估。左：评估员对Llama 3 8B与仅限流电话基线的PM的偏好。右：评估员对Llama 3 8B与非流电话基线的PM的偏好。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
