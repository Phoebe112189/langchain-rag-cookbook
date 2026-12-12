# 删除报告：_论文_混合专家模型（MoE）综述.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_混合专家模型（MoE）综述.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__MoE__a8140a67.md

## 统计
- 原始行数: 587
- 正则后行数: 544
- 最终行数: 544
- 正则删除行数(估算): 28
- LLM二次删除行数: 0
- 最终删除行数(估算): 28
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb998tlEz8nCUBFRiaNkdcTzVMqicZPnKhT6qOF8IVyZ9Kf51niaE04M3Aw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbwe9Imw1OSd5IgqYmgvib8y8Lx3nqJVbawvYiaKXBWO4dR8ViaLcjEncMA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb4d52NbGBAvl1ia56DON09pZLUh6KANR35RSuNzSEOFk8xLqiapCztZKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb6gRWb1VSBFQvia3fQDALCERYMj5aFaGC8lemCMmx0wVhtaPh2km5iaVw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbV8Vj80doGYxyibgjTnBKibzFxey6nl1c3aB6LGibWqrLLCqj7RUCiaH44w/640?wx_fmt=png&from=appmsg)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbe1G76icWkvr1pe7uicN7aicYxH0zRjTaNmibPQWmMgHlQJU5X6jicQN2jqg/640?wx_fmt=png&from=appmsg)图2. 基于Transformer模型中MoE层的示意图。对于每个输入X，线性-Softmax门控（linear-Softmax gating）将选择所有专家，即（a）稠密MoE（dense MoE），或前k个专家，即（b）稀疏MoE（sparse MoE），进行条件计算。专家层返回所选专家的输出，并乘以门控值（即门控函数输出的Softmax）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbqOrTfT9FQhcIZcYqQKrlOzZkrPowCulr7onAaY3F5Y0DwjpxUGtw9A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbIABB7XkO0Xdg1IgoBQcze1CbgjcuI4nKEsF1nYIbonVpAVGhjDJhZw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb9x8bq7NNZAiakGYsiaUIEAT1PXJKpK8aSxFmUIhXhusicf4XWkYhYfUJQ/640?wx_fmt=png&from=appmsg)
- 其中D_i_表示分配给专家i的令牌（token）比例，P_i_表示分配给专家_i_的门控概率比例。为确保_N_个专家间的令牌（token）均匀分布，应最小化负载均衡损失函数Lload-balancing。最优情况下，即min(Lload-balancing) =![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbRbkQVSicUibhDyH0gqYQl5UQfjia4lq5UFN42DNzibLuMVK33dyJ275Klw/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbAe7xvdxH95Lv4a2IBO1XRSWs98UEujAVIdAdCEB3AcSUubuW3YDhOQ/640?wx_fmt=png&from=appmsg)，需要每个专家都获得等量的分派令牌（token）D_i_ = 1/N，以及相等的门控概率比例P_i_ = 1/N。这样可以维持所有专家间的负载均衡，确保工作量均匀分布。除非特别说明，本文后续提到的"MoE"均指"稀疏MoE"。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbSw5WUg278H3mmyJCIVsNz9tydRZ6YXEkJAvCgib4hDN0I2NmEHqicm5g/640?wx_fmt=png&from=appmsg)图3.混合专家（MoE）分类
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbq7l4QiadCicwAElFekoNVoXNsesQONEJiaCbeP4GZaiaqVRzV9HNLDhPaw/640?wx_fmt=png&from=appmsg)图4. MoE模型中使用的各种门控函数的示意图，包括（a）使用top-1门控（top-1 gating）的稀疏MoE\[36\]，（b）BASE层（BASE layer）\[74\]，（c）组合领域映射与随机门控（combining domain mapping with stochastic gating）\[93\]，（d）专家选择门控（expert selection gating）\[94\]，（e）注意力路由器（attention router）\[84\]，以及（f）带专家合并的软MoE（soft MoE with expert merging）\[40\]。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbAflzsaG2QaXoy55pLy3xibKxAjV4tz9S8eUbjHyiaHtLDlIxcA4ictKibQ/640?wx_fmt=png&from=appmsg)表1. 各种辅助损失函数（auxiliary loss function）及其典型系数配置的概述。每个辅助损失的发明者以加粗引用标出，后跟采用相同方法的参考文献。修改原始公式的研究通过下划线引用标出。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbsG9npBPFPGPY6EfegYsWichSmMOj2lAKNicuWow3yfE4VsxMwrU6uXng/640?wx_fmt=png&from=appmsg)图5. 混合注意力头（mixed attention head）\[82\]（a）和共享专家（shared expert）\[66\]（b）架构的示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbyqMmcsdLdsRl4Nl0BWDJkbiccl73eGZ53QTgNdRRE4vJnLYy6a7KySw/640?wx_fmt=png&from=appmsg)表2. 选定模型中MoE与FFN专家配置的比较。每个参考文献中的模型区分是通过使用模型大小来实现的，通常由总参数数量或激活/总参数数量表示。激活和总专家数量包括共享专家的数量（如果使用的话）。dmodel为隐藏层大小，dffn为FFN的中间层大小，dexpert为FFN专家的中间层大小，L为层数，H和dhead分别为注意力头的数量和注意力头的维度。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbkcFQdfVIbiacXmLJOZF4xHgpbUwv1qOicrkGvT9ORZxNdicZhvN1qMndQ/640?wx_fmt=png&from=appmsg)表3. 近期开源模型的集合，详细列出了激活和总参数数量，以及如MMLU\[177\]（5-shot）、GSM8K\[178\]（5-shot）、MATH\[179\]（4-shot）和HumanEval\[180\]（0-shot）等性能基准（benchmark）上的性能，除非另有说明。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb0mEJGYhiaRsmFbG8IdiaVkqOXic7Bope5eqXJtFS1BRQK64m8WNrCGzHQ/640?wx_fmt=png&from=appmsg)图6. 基于Transformer模型架构的MoPE（Mixture of Per-Example Experts）分类示意图。（a）展示了MoPE与注意力机制中的Key和Value模块的集成，适用范围扩展至Query和Output投影模块。（b）表示MoPE在FFN中的应用。（c）指的是MoPE在Transformer块层级的集成，其中应用了两组不同的专家到注意力和FFN层，分别为每个层分配专家，并通过各自的门控机制进行调控。（d）展示了MoPE在每一层的集成，其中每个Transformer层视为一个统一体，门控机制协调专家之间的交互。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbmm7kLIeib1iciaWTFUpoklubpcnuQf2a2fJUKENibFAUTDTxwv62JKEbwg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbjOicYVlhxickVkYaJXulAuzrP8WuRSUktvuEGc6PSdbPOCicG4Q7jGX4Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbQibkn4ibHecJ2Yic03FySiavbhJY0BNMZv4jhjgZItw8ibbgCtMoC5glicibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbLmhLX3VSJTicOSrFU9yrMDiazzukh9xWDprxia8To2iaQWgric5vp2xRRng/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbkN2EZcxkkPicayOqx3iblhlEEMn9Sx0TSCslK2s2KxPux0pwxRzO2eMQ/640?wx_fmt=png&from=appmsg)图7. 与MoE相关的训练和推理方案的示意图。该图提供了模型过渡（model transition）的抽象视图，并不专注于训练或推理过程中具体的模型状态。子图（a）展示了没有架构变换的原始方案。子图（b）展示了不同专家模型的合并，例示了BTX\[54\]。子图（c）展示了从稠密模型到稀疏模型的过渡。子图（d）展示了逆过程，即将稀疏模型转换为稠密模型。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb6kIFTY0n3gBJ0lcRrzI3X1jvCAAKiaZ1hibjSRhiaOnaeJllgBTHiceZZQ/640?wx_fmt=png&from=appmsg)图8. MoE多种并行策略的示意图。为保持简洁明了，该图省略了部分并行过程中的All-to-All、All-Reduce、Point-to-Point通信，以及子图（b）、（c）和（d）中的归一化（normalization）、编码（encoding）、解码（decoding）和门控操作。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbicSFnwj0LsZVyhibpO7WcpOGiabMW5Sd1OujyF2Y9kDFDgNnrPicUXianPA/640?wx_fmt=png&from=appmsg)表4. 开源MoE系统框架的比较概述，按引用出版日期从最新到最旧的顺序排列。我们提供了截至2024年6月的GitHub星标数。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb998tlEz8nCUBFRiaNkdcTzVMqicZPnKhT6qOF8IVyZ9Kf51niaE04M3Aw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbwe9Imw1OSd5IgqYmgvib8y8Lx3nqJVbawvYiaKXBWO4dR8ViaLcjEncMA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb4d52NbGBAvl1ia56DON09pZLUh6KANR35RSuNzSEOFk8xLqiapCztZKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb6gRWb1VSBFQvia3fQDALCERYMj5aFaGC8lemCMmx0wVhtaPh2km5iaVw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbV8Vj80doGYxyibgjTnBKibzFxey6nl1c3aB6LGibWqrLLCqj7RUCiaH44w/640?wx_fmt=png&from=appmsg)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbe1G76icWkvr1pe7uicN7aicYxH0zRjTaNmibPQWmMgHlQJU5X6jicQN2jqg/640?wx_fmt=png&from=appmsg)图2. 基于Transformer模型中MoE层的示意图。对于每个输入X，线性-Softmax门控（linear-Softmax gating）将选择所有专家，即（a）稠密MoE（dense MoE），或前k个专家，即（b）稀疏MoE（sparse MoE），进行条件计算。专家层返回所选专家的输出，并乘以门控值（即门控函数输出的Softmax）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbqOrTfT9FQhcIZcYqQKrlOzZkrPowCulr7onAaY3F5Y0DwjpxUGtw9A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbIABB7XkO0Xdg1IgoBQcze1CbgjcuI4nKEsF1nYIbonVpAVGhjDJhZw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb9x8bq7NNZAiakGYsiaUIEAT1PXJKpK8aSxFmUIhXhusicf4XWkYhYfUJQ/640?wx_fmt=png&from=appmsg)
- 其中D_i_表示分配给专家i的令牌（token）比例，P_i_表示分配给专家_i_的门控概率比例。为确保_N_个专家间的令牌（token）均匀分布，应最小化负载均衡损失函数Lload-balancing。最优情况下，即min(Lload-balancing) =![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbRbkQVSicUibhDyH0gqYQl5UQfjia4lq5UFN42DNzibLuMVK33dyJ275Klw/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbAe7xvdxH95Lv4a2IBO1XRSWs98UEujAVIdAdCEB3AcSUubuW3YDhOQ/640?wx_fmt=png&from=appmsg)，需要每个专家都获得等量的分派令牌（token）D_i_ = 1/N，以及相等的门控概率比例P_i_ = 1/N。这样可以维持所有专家间的负载均衡，确保工作量均匀分布。除非特别说明，本文后续提到的"MoE"均指"稀疏MoE"。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbSw5WUg278H3mmyJCIVsNz9tydRZ6YXEkJAvCgib4hDN0I2NmEHqicm5g/640?wx_fmt=png&from=appmsg)图3.混合专家（MoE）分类
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbq7l4QiadCicwAElFekoNVoXNsesQONEJiaCbeP4GZaiaqVRzV9HNLDhPaw/640?wx_fmt=png&from=appmsg)图4. MoE模型中使用的各种门控函数的示意图，包括（a）使用top-1门控（top-1 gating）的稀疏MoE\[36\]，（b）BASE层（BASE layer）\[74\]，（c）组合领域映射与随机门控（combining domain mapping with stochastic gating）\[93\]，（d）专家选择门控（expert selection gating）\[94\]，（e）注意力路由器（attention router）\[84\]，以及（f）带专家合并的软MoE（soft MoE with expert merging）\[40\]。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbAflzsaG2QaXoy55pLy3xibKxAjV4tz9S8eUbjHyiaHtLDlIxcA4ictKibQ/640?wx_fmt=png&from=appmsg)表1. 各种辅助损失函数（auxiliary loss function）及其典型系数配置的概述。每个辅助损失的发明者以加粗引用标出，后跟采用相同方法的参考文献。修改原始公式的研究通过下划线引用标出。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbsG9npBPFPGPY6EfegYsWichSmMOj2lAKNicuWow3yfE4VsxMwrU6uXng/640?wx_fmt=png&from=appmsg)图5. 混合注意力头（mixed attention head）\[82\]（a）和共享专家（shared expert）\[66\]（b）架构的示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbyqMmcsdLdsRl4Nl0BWDJkbiccl73eGZ53QTgNdRRE4vJnLYy6a7KySw/640?wx_fmt=png&from=appmsg)表2. 选定模型中MoE与FFN专家配置的比较。每个参考文献中的模型区分是通过使用模型大小来实现的，通常由总参数数量或激活/总参数数量表示。激活和总专家数量包括共享专家的数量（如果使用的话）。dmodel为隐藏层大小，dffn为FFN的中间层大小，dexpert为FFN专家的中间层大小，L为层数，H和dhead分别为注意力头的数量和注意力头的维度。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbkcFQdfVIbiacXmLJOZF4xHgpbUwv1qOicrkGvT9ORZxNdicZhvN1qMndQ/640?wx_fmt=png&from=appmsg)表3. 近期开源模型的集合，详细列出了激活和总参数数量，以及如MMLU\[177\]（5-shot）、GSM8K\[178\]（5-shot）、MATH\[179\]（4-shot）和HumanEval\[180\]（0-shot）等性能基准（benchmark）上的性能，除非另有说明。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb0mEJGYhiaRsmFbG8IdiaVkqOXic7Bope5eqXJtFS1BRQK64m8WNrCGzHQ/640?wx_fmt=png&from=appmsg)图6. 基于Transformer模型架构的MoPE（Mixture of Per-Example Experts）分类示意图。（a）展示了MoPE与注意力机制中的Key和Value模块的集成，适用范围扩展至Query和Output投影模块。（b）表示MoPE在FFN中的应用。（c）指的是MoPE在Transformer块层级的集成，其中应用了两组不同的专家到注意力和FFN层，分别为每个层分配专家，并通过各自的门控机制进行调控。（d）展示了MoPE在每一层的集成，其中每个Transformer层视为一个统一体，门控机制协调专家之间的交互。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbmm7kLIeib1iciaWTFUpoklubpcnuQf2a2fJUKENibFAUTDTxwv62JKEbwg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbjOicYVlhxickVkYaJXulAuzrP8WuRSUktvuEGc6PSdbPOCicG4Q7jGX4Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbQibkn4ibHecJ2Yic03FySiavbhJY0BNMZv4jhjgZItw8ibbgCtMoC5glicibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbLmhLX3VSJTicOSrFU9yrMDiazzukh9xWDprxia8To2iaQWgric5vp2xRRng/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbkN2EZcxkkPicayOqx3iblhlEEMn9Sx0TSCslK2s2KxPux0pwxRzO2eMQ/640?wx_fmt=png&from=appmsg)图7. 与MoE相关的训练和推理方案的示意图。该图提供了模型过渡（model transition）的抽象视图，并不专注于训练或推理过程中具体的模型状态。子图（a）展示了没有架构变换的原始方案。子图（b）展示了不同专家模型的合并，例示了BTX\[54\]。子图（c）展示了从稠密模型到稀疏模型的过渡。子图（d）展示了逆过程，即将稀疏模型转换为稠密模型。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWb6kIFTY0n3gBJ0lcRrzI3X1jvCAAKiaZ1hibjSRhiaOnaeJllgBTHiceZZQ/640?wx_fmt=png&from=appmsg)图8. MoE多种并行策略的示意图。为保持简洁明了，该图省略了部分并行过程中的All-to-All、All-Reduce、Point-to-Point通信，以及子图（b）、（c）和（d）中的归一化（normalization）、编码（encoding）、解码（decoding）和门控操作。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibJAicCw4n1nL1nViaAN4JEWbicSFnwj0LsZVyhibpO7WcpOGiabMW5Sd1OujyF2Y9kDFDgNnrPicUXianPA/640?wx_fmt=png&from=appmsg)表4. 开源MoE系统框架的比较概述，按引用出版日期从最新到最旧的顺序排列。我们提供了截至2024年6月的GitHub星标数。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
