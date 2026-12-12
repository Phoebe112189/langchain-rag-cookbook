# 删除报告：AI_Agent核心技术架构解析.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AIGC开放社区251031后转载/AI_Agent核心技术架构解析.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AIGC开放社区251031后转载/_clean_reports/report__AI_Agent__1cd2e39a.md

## 统计
- 原始行数: 352
- 正则后行数: 311
- 最终行数: 311
- 正则删除行数(估算): 20
- LLM二次删除行数: 0
- 最终删除行数(估算): 20
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowKHy3qkpicp0y2L67iayiaDgRQxS4EwdtaiawnysCoHNF5kaMjtWvDjLeicduFnLUWAlVpwr7zU5W9j1A/0?wx_fmt=jpeg)
- suani suani [AIGC开放社区](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygyldhBw4nWgLpAbbxrhicybW6icv6CricDy1EsHLicyaGtd8yvlw2Locn7WpQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylb0uCEiblia9cuM4Kk9An6SDCHQAiazm0WypzN5VGKD8XxsKgPT9xp2OuA/640?wx_fmt=png&from=appmsg)
- 在实践中，这些框架并非相互排斥，而是可以组合使用。例如，一个复杂的Agent系统可以先用Plan-and-Execute制定宏观计划，在执行每个宏观步骤时使用ReAct框架来处理细节，并在关键节点后引入Reflection机制进行检查和优化，从而集各家之所长。  
- 如果说大脑模块是运筹帷幄的“将军”，那么行动模块就是负责冲锋陷阵的“士兵”。它将大脑输出的抽象指令，转化为与外部世界交互的具体操作。AI Agent的能力边界，很大程度上取决于其行动模块所能调用的工具（Tools）的丰富度和可靠性。2025年，工具调用已成为所有主流大语言模型的标配能力，也是区分一个Agent是“聊天机器人”还是“智能助理”的关键所在。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygyloMKVXv7FPGR1r8JPzSVHCUryxuUUdj2G1uL4IClGphyCO8yq9MiaURQ/640?wx_fmt=png&from=appmsg)
- #### **表2-2：主流向量数据库对比（2025）  
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylbtzTog3nXFdXdQ7Colgic6W5R2pNxcYDUyQmdzO2ThNhiamOgaiby2PZQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylU4veg0ibUDlj6CmvupYvuRHwQvNmNDOpJRI6jUtTt5MoHPvFrmbibQwg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylX26N7ibHejjRkiahx5xYG2vicj86uBkBJ2j5KBKXibnZxU1V7wFcotEZ4w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylmcquBKvpzRXmbWcicSVgwXIpst4sx0icNUP8zDyoaVFQQG44bYibticSiaQ/640?wx_fmt=png&from=appmsg)
- 完整版报告，请扫描下方二维码或点击【阅读原文】下载。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ8622GoPNTRuWw5Wicn1xqmuiaicK6KuMqFLticzL9FzfxT3tkrf3Bic4qXgvQ/640?wx_fmt=jpeg&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=11)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=12)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=14)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowKHy3qkpicp0y2L67iayiaDgRQxS4EwdtaiawnysCoHNF5kaMjtWvDjLeicduFnLUWAlVpwr7zU5W9j1A/0?wx_fmt=jpeg)
- suani suani [AIGC开放社区](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygyldhBw4nWgLpAbbxrhicybW6icv6CricDy1EsHLicyaGtd8yvlw2Locn7WpQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylb0uCEiblia9cuM4Kk9An6SDCHQAiazm0WypzN5VGKD8XxsKgPT9xp2OuA/640?wx_fmt=png&from=appmsg)
- 在实践中，这些框架并非相互排斥，而是可以组合使用。例如，一个复杂的Agent系统可以先用Plan-and-Execute制定宏观计划，在执行每个宏观步骤时使用ReAct框架来处理细节，并在关键节点后引入Reflection机制进行检查和优化，从而集各家之所长。  
- 如果说大脑模块是运筹帷幄的“将军”，那么行动模块就是负责冲锋陷阵的“士兵”。它将大脑输出的抽象指令，转化为与外部世界交互的具体操作。AI Agent的能力边界，很大程度上取决于其行动模块所能调用的工具（Tools）的丰富度和可靠性。2025年，工具调用已成为所有主流大语言模型的标配能力，也是区分一个Agent是“聊天机器人”还是“智能助理”的关键所在。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygyloMKVXv7FPGR1r8JPzSVHCUryxuUUdj2G1uL4IClGphyCO8yq9MiaURQ/640?wx_fmt=png&from=appmsg)
- #### **表2-2：主流向量数据库对比（2025）  
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylbtzTog3nXFdXdQ7Colgic6W5R2pNxcYDUyQmdzO2ThNhiamOgaiby2PZQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylU4veg0ibUDlj6CmvupYvuRHwQvNmNDOpJRI6jUtTt5MoHPvFrmbibQwg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylX26N7ibHejjRkiahx5xYG2vicj86uBkBJ2j5KBKXibnZxU1V7wFcotEZ4w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxG8kKneWV5qIge2BrKygylmcquBKvpzRXmbWcicSVgwXIpst4sx0icNUP8zDyoaVFQQG44bYibticSiaQ/640?wx_fmt=png&from=appmsg)
- 完整版报告，请扫描下方二维码或点击【阅读原文】下载。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxC5VVicXCE6jZtoSUUcgZ8622GoPNTRuWw5Wicn1xqmuiaicK6KuMqFLticzL9FzfxT3tkrf3Bic4qXgvQ/640?wx_fmt=jpeg&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=11)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=12)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=14)
- [阅读原文](javascript:;)
