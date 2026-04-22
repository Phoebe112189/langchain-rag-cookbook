# 删除报告：Meta_大规模记忆层（Memory_Layers_at_Scale）.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/Meta_大规模记忆层（Memory_Layers_at_Scale）.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Meta__Memory_Layers_at_Scale__d9e60583.md

## 统计
- 原始行数: 471
- 正则后行数: 424
- 最终行数: 424
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWwf0ZYA4GJHeMgD58qiazOsyxT5YiaC8oD1WzhVBjUoxWibjnu8yVYfqicA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWIFfgt8xy5AWdyHRSDjndgkrZJUpG8bgpwTQa8Qic4lRBus7bw6dHWrw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWibeYxFmLkchE4MKdj2l9f1OSjdJbkALMymwao5iar3bvBSdKuwEDuNCw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWzbLRn78XweiaL4DeF9niaOsUH5jC4StU2BeldicuzeZNibXGStspiaic8lcg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWIZh3dqcDeWnyjjbw1gmc86zyzb29e5tqWib3ia8CfLN6QzLNfWtAMUqw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWfbc1zxjiccLnzvclC2kLc0VTiaKVJia2NEadCtoIbmaVyzV39TTtrGXsQ/640?wx_fmt=png&from=appmsg)图1 展示了针对一个具有13亿参数的基础模型（零记忆参数对应于密集模型），在训练1万亿个tokens后，记忆规模的扩展情况。左侧为事实性问答（QA）的准确率（NaturalQuestions的精确匹配率和TriviaQA的F1得分），右侧为任务的负对数似然（Negative Log-Likelihood, NLL，数值越低越好）。虚线表示使用10倍浮点运算量（FLOPs）训练2万亿个token的7B模型的性能。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWdoQw99rurzT5WWhXxapU86bibIORhOt5LM7FPdzMY8zle44R6IqibfcQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWEfUbTqbq1nDRxnkgOakuRQ6HPpkTMriaOtvHJty8PywZstBeAge8dVQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWd7VCAP7Ywic0C9zDypicKyN7zvugu9biaicFTW4chA0DzkabonBcMO4RMQ/640?wx_fmt=png&from=appmsg)图2 描绘了针对“记忆组”（Memory Group）中两个GPU的并行EmbeddingBag实现。每个GPU对组内所有索引执行EmbeddingBag操作，但仅处理其可访问的半维度嵌入。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWbzmtow9v6L9Q6jDuSXlLQ4tbt2iagnJZfGN42aprIOjicK19sogibxe8Q/640?wx_fmt=png&from=appmsg)图3 左侧为常规记忆层，右侧为Memory+模块，包含额外的投影、门控机制以及silu非线性激活函数。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWDzicVUSzyM86KzHvpJMCHOkQhAicoUia7lQZHmuRsZsiaWTGiaGmdgBQrFA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWyzqNTDvOia19zBB0kPlKRfWDIaicGj1ogyw4wusEd9MVBn6LsBXuK1Bw/640?wx_fmt=png&from=appmsg)图4 展示了NaturalQuestions和TriviaQA的准确率与基础参数数量的关系（Memory+模型使用了100万个记忆嵌入）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWEvNWbEQj9K5COb5saxlc3Ehkz5YuHQcNsZTAvfdoNeUpUNgwvvSMhg/640?wx_fmt=png&from=appmsg)表1 比较了在问答（QA）任务中，带有记忆增强的架构与基线模型的性能。除非在模型配置列中另有说明，记忆模型默认使用100万个值嵌入。指标为NQ、PIQA、OBQA的准确率以及TQA和HotpotQA的F1得分。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWRM5V6KKmhEyxiaz05sADmTp6qnibCo66SiaCFdbF1K7u3dgtPpbZvfJrw/640?wx_fmt=png&from=appmsg)表2 展示了基于8B模型的实验结果。Memory+模型包含1600万个记忆值（额外增加640亿参数）。指标包括NQ、PIQA、OBQA、HellaSwag、MMLU的准确率；TQA和HotPotQA的F1得分；HumanEval和MBPP的pass@1。每个模型的训练tokens数量在括号中标注。
- **记忆层位置**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWVAI6eE5kibwTZibsMm66VGuGia2CQ5GeDBAiaKWTBhI0WVER06zE20CrmA/640?wx_fmt=png&from=appmsg)表3 消融实验：左侧为共享记忆的记忆层数量对比，右侧为不同记忆架构的变体对比。所有指标为训练集、NQ答案和TQA答案的负对数似然（NLL）。
- **记忆层变体**  
- 我们尝试了对记忆机制的一些小修改（表3，右），包括：  
- *   1\. 使用线性投影对输入进行记忆门控（gating）；  
- *   2\. 添加定制的silu非线性函数（图3）；  
- *   3\. 在预训练中为top-k检索添加随机键值对，以减少键选择偏差；  
- *   4\. 在预训练中为top-k检索添加一个固定的键值对（softmax sink）作为“锚点”。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWAHfOhnCjiamcXscpTDwE29yhNnOPhn3XORzcGpkJXks0CzDEDMUXLfA/640?wx_fmt=png&from=appmsg)表4 消融实验：左侧为在保持总参数数量不变的情况下，调整值嵌入维度的实验；右侧为调整键嵌入维度的实验。所有指标为训练集、NQ答案和TQA答案的负对数似然（NLL）。实验基于373m规模的模型，其潜在维度为1024。key\_dim为子键维度的总和。
- **参考资料：**
- *   Berges, Vincent-Pierre. "Memory Layers at Scale." Arxiv, December 12, 2024. https://ai.meta.com/research/publications/memory-layers-at-scale/.
- *   Berges, Vincent-Pierre, Barlas Oğuz, Daniel Haziza, Wen-tau Yih, Luke Zettlemoyer, and Gargi Ghosh. "Memory Layers at Scale." arXiv, version 2, December 20, 2024. https://arxiv.org/abs/2412.09764.
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWwf0ZYA4GJHeMgD58qiazOsyxT5YiaC8oD1WzhVBjUoxWibjnu8yVYfqicA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWIFfgt8xy5AWdyHRSDjndgkrZJUpG8bgpwTQa8Qic4lRBus7bw6dHWrw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWibeYxFmLkchE4MKdj2l9f1OSjdJbkALMymwao5iar3bvBSdKuwEDuNCw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWzbLRn78XweiaL4DeF9niaOsUH5jC4StU2BeldicuzeZNibXGStspiaic8lcg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWIZh3dqcDeWnyjjbw1gmc86zyzb29e5tqWib3ia8CfLN6QzLNfWtAMUqw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWfbc1zxjiccLnzvclC2kLc0VTiaKVJia2NEadCtoIbmaVyzV39TTtrGXsQ/640?wx_fmt=png&from=appmsg)图1 展示了针对一个具有13亿参数的基础模型（零记忆参数对应于密集模型），在训练1万亿个tokens后，记忆规模的扩展情况。左侧为事实性问答（QA）的准确率（NaturalQuestions的精确匹配率和TriviaQA的F1得分），右侧为任务的负对数似然（Negative Log-Likelihood, NLL，数值越低越好）。虚线表示使用10倍浮点运算量（FLOPs）训练2万亿个token的7B模型的性能。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWdoQw99rurzT5WWhXxapU86bibIORhOt5LM7FPdzMY8zle44R6IqibfcQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWEfUbTqbq1nDRxnkgOakuRQ6HPpkTMriaOtvHJty8PywZstBeAge8dVQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWd7VCAP7Ywic0C9zDypicKyN7zvugu9biaicFTW4chA0DzkabonBcMO4RMQ/640?wx_fmt=png&from=appmsg)图2 描绘了针对“记忆组”（Memory Group）中两个GPU的并行EmbeddingBag实现。每个GPU对组内所有索引执行EmbeddingBag操作，但仅处理其可访问的半维度嵌入。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWbzmtow9v6L9Q6jDuSXlLQ4tbt2iagnJZfGN42aprIOjicK19sogibxe8Q/640?wx_fmt=png&from=appmsg)图3 左侧为常规记忆层，右侧为Memory+模块，包含额外的投影、门控机制以及silu非线性激活函数。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWDzicVUSzyM86KzHvpJMCHOkQhAicoUia7lQZHmuRsZsiaWTGiaGmdgBQrFA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWyzqNTDvOia19zBB0kPlKRfWDIaicGj1ogyw4wusEd9MVBn6LsBXuK1Bw/640?wx_fmt=png&from=appmsg)图4 展示了NaturalQuestions和TriviaQA的准确率与基础参数数量的关系（Memory+模型使用了100万个记忆嵌入）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWEvNWbEQj9K5COb5saxlc3Ehkz5YuHQcNsZTAvfdoNeUpUNgwvvSMhg/640?wx_fmt=png&from=appmsg)表1 比较了在问答（QA）任务中，带有记忆增强的架构与基线模型的性能。除非在模型配置列中另有说明，记忆模型默认使用100万个值嵌入。指标为NQ、PIQA、OBQA的准确率以及TQA和HotpotQA的F1得分。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWRM5V6KKmhEyxiaz05sADmTp6qnibCo66SiaCFdbF1K7u3dgtPpbZvfJrw/640?wx_fmt=png&from=appmsg)表2 展示了基于8B模型的实验结果。Memory+模型包含1600万个记忆值（额外增加640亿参数）。指标包括NQ、PIQA、OBQA、HellaSwag、MMLU的准确率；TQA和HotPotQA的F1得分；HumanEval和MBPP的pass@1。每个模型的训练tokens数量在括号中标注。
- **记忆层位置**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWVAI6eE5kibwTZibsMm66VGuGia2CQ5GeDBAiaKWTBhI0WVER06zE20CrmA/640?wx_fmt=png&from=appmsg)表3 消融实验：左侧为共享记忆的记忆层数量对比，右侧为不同记忆架构的变体对比。所有指标为训练集、NQ答案和TQA答案的负对数似然（NLL）。
- **记忆层变体**  
- 我们尝试了对记忆机制的一些小修改（表3，右），包括：  
- *   1\. 使用线性投影对输入进行记忆门控（gating）；  
- *   2\. 添加定制的silu非线性函数（图3）；  
- *   3\. 在预训练中为top-k检索添加随机键值对，以减少键选择偏差；  
- *   4\. 在预训练中为top-k检索添加一个固定的键值对（softmax sink）作为“锚点”。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pic1z3ocuuPjc5000TNpaWqWAHfOhnCjiamcXscpTDwE29yhNnOPhn3XORzcGpkJXks0CzDEDMUXLfA/640?wx_fmt=png&from=appmsg)表4 消融实验：左侧为在保持总参数数量不变的情况下，调整值嵌入维度的实验；右侧为调整键嵌入维度的实验。所有指标为训练集、NQ答案和TQA答案的负对数似然（NLL）。实验基于373m规模的模型，其潜在维度为1024。key\_dim为子键维度的总和。
- **参考资料：**
- *   Berges, Vincent-Pierre. "Memory Layers at Scale." Arxiv, December 12, 2024. https://ai.meta.com/research/publications/memory-layers-at-scale/.
- *   Berges, Vincent-Pierre, Barlas Oğuz, Daniel Haziza, Wen-tau Yih, Luke Zettlemoyer, and Gargi Ghosh. "Memory Layers at Scale." arXiv, version 2, December 20, 2024. https://arxiv.org/abs/2412.09764.
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
