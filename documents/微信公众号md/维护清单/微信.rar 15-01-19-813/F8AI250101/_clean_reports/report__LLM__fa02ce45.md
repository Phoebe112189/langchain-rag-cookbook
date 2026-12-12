# 删除报告：理解推理_LLM.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/理解推理_LLM.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__LLM__fa02ce45.md

## 统计
- 原始行数: 397
- 正则后行数: 299
- 最终行数: 299
- 正则删除行数(估算): 21
- LLM二次删除行数: 0
- 最终删除行数(估算): 21
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahX4gfjVIIeNJNVcC6afK2d2V1tFfVFpqA19wziayjzS9wZkU7Dibr2f4g/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah8MH1Dqf73oHFM04bm43ZiavH0xqZ2IjkSSX69VeicTR9cCC05lOdLg5g/640?wx_fmt=jpeg&from=appmsg)第 1-3 阶段是开发 LLM 的常见步骤。第 4 阶段针对特定用例专门开发 LLM。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahUezqmfNx53fvbk0Ff2ibXk5X2RkmacKy8u1o24ia3m9vmYcjJbIE6OyQ/640?wx_fmt=jpeg&from=appmsg)普通的 LLM 可能只提供简短的答案（如左图所示），而推理模型通常包括揭示部分思维过程的中间步骤。（请注意，许多未专门为推理任务开发的 LLM 也可以在其答案中提供中间推理步骤。）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahEgibuunNWM5hlHiafLIxcGQ5coLeAdBBdHJecyicRXaU1zhScjoLLT3Yw/640?wx_fmt=jpeg&from=appmsg)“推理”用于两个不同的层面：1）处理输入并通过多个中间步骤生成；2）提供某种推理作为对用户的响应的一部分。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahEjaYjkK9sCiajFBywKAg443WEpty4tQBqsvOukDJ6azaOGdPIh1xTWg/640?wx_fmt=jpeg&from=appmsg)推理模型的主要优势和劣势。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahZ1IkdHSqWib4VibbmrMHHuAzZ1mZx9EWcEQnj4YRO0nbA9aZ5wTOSYPg/640?wx_fmt=jpeg&from=appmsg)DeepSeek R1 技术报告中讨论了 DeepSeeks 的三种不同推理模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahvLiakUWJQx6kdRFnC186vxK1YKyIeFk0X9T03GnuUTy1InRibCctI1IA/640?wx_fmt=jpeg&from=appmsg)2022 年大型语言模型中的经典 CoT 提示的一个示例是零样本推理器论文 (https://arxiv.org/abs/2205.11916)。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahC1ibBnEcT3Z3hTCGeibdiamsXI5rfEzltZdcsq9gzSbAES7jHgE3ssuMw/640?wx_fmt=png&from=appmsg)不同的基于搜索的方法依赖于基于过程奖励的模型来选择最佳答案。注释图来自 LLM Test-Time Compute 论文，https://arxiv.org/abs/2408.03314
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah7WB1mg3Q29NmW1hLhMDSeSeVNN1ZM427E0ibqMvaYUz4qZvtGmib6UHQ/640?wx_fmt=jpeg&from=appmsg)DeepSeek-R1-Zero模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahp2bQZMnsZxpTicMn0o9xic1JvnsibJKOm3mNV7tj2WBDd4anWZiceSP9Xg/640?wx_fmt=jpeg&from=appmsg)DeepSeek R1 技术报告 (https://arxiv.org/abs/2501.12948) 中的一张图展示了“啊哈”时刻的出现。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahSjsicSSWhLOxZezahW6qa2mOlmsLAgGL89gurnicW0vpO1E80w0daDog/640?wx_fmt=jpeg&from=appmsg)DeepSeek-R1模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahIlddk5UQMTqK1eCzLrB9PknJ7eyDvbia9Y0pkicoRhCXuyJcsZVXvZ0g/640?wx_fmt=jpeg&from=appmsg)OpenAI A1 和 DeepSeek R1 模型的基准比较。注释图来自 DeepSeek-R1 技术报告 (https://arxiv.org/abs/2501.12948)。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahlKZ8m03JiaRxicwXl1JSwcBtdibCKicVgFjdj7icicC33KtZ9MXtazY4QqicA/640?wx_fmt=png&from=appmsg)DeepSeek-R1-Distill模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahMxhK9yPKR9hDo0TYFYuwC0XamNnEnFDDONJRv8qXmCMlkTPP598Jlg/640?wx_fmt=jpeg&from=appmsg)蒸馏模型与非蒸馏模型的基准比较。注释图来自 DeepSeek-R1 技术报告 (https://arxiv.org/abs/2501.12948)。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah4MlQ5ZJ83GRJyLpakfGOQubeSDqVhWd7R04EPTEkrycYpDUevpxZew/640?wx_fmt=jpeg&from=appmsg)在较小的 32B 模型上对蒸馏和 RL 进行基准比较。注释图来自 DeepSeek-R1 技术报告 (https://arxiv.org/abs/2501.12948)。
- 有趣的是，就在 DeepSeek-R1 发布前几天，我偶然看到了一篇关于 Sky-T1 的文章，这是一个令人着迷的项目，一个小团队仅使用 17K SFT 样本训练了一个开放权重 32B 模型。总成本是多少？仅需 450 美元，这比大多数 AI 会议的注册费还低。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahBxicbia9svoia1ABFFGfQgsJLfpvDNTKY72n93qrJzgic7JUa4kGtibykRw/640?wx_fmt=jpeg&from=appmsg)图片来自《Sky-T1：450 美元以内训练你自己的 O1 预览模型》文章，https://novasky-ai.github.io/posts/sky-t1/
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahibLkTtQw5wSjnqaqxxWmmvyobtRRia6mETq4gZOwwo440wOYprmBhEPg/640?wx_fmt=jpeg&from=appmsg)TinyZero 存储库 (https://github.com/Jiayi-Pan/TinyZero) 中的一张图片显示该模型能够进行自我验证。（相比之下，看看基础模型的响应会很有趣。）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiaht7CKo25bnPk3vZG4z4aIiaSI1b9AjzmMMQpwPpCts8x8RMNGxXJmLKQ/640?wx_fmt=jpeg&from=appmsg)与传统的捷径学习不同，旅程学习在 SFT 数据中包含了错误的解决方案路径。注释图来自《O1 复制之旅：战略进展报告 - 第 1 部分》（https://arxiv.org/abs/2410.18982）

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahX4gfjVIIeNJNVcC6afK2d2V1tFfVFpqA19wziayjzS9wZkU7Dibr2f4g/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah8MH1Dqf73oHFM04bm43ZiavH0xqZ2IjkSSX69VeicTR9cCC05lOdLg5g/640?wx_fmt=jpeg&from=appmsg)第 1-3 阶段是开发 LLM 的常见步骤。第 4 阶段针对特定用例专门开发 LLM。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahUezqmfNx53fvbk0Ff2ibXk5X2RkmacKy8u1o24ia3m9vmYcjJbIE6OyQ/640?wx_fmt=jpeg&from=appmsg)普通的 LLM 可能只提供简短的答案（如左图所示），而推理模型通常包括揭示部分思维过程的中间步骤。（请注意，许多未专门为推理任务开发的 LLM 也可以在其答案中提供中间推理步骤。）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahEgibuunNWM5hlHiafLIxcGQ5coLeAdBBdHJecyicRXaU1zhScjoLLT3Yw/640?wx_fmt=jpeg&from=appmsg)“推理”用于两个不同的层面：1）处理输入并通过多个中间步骤生成；2）提供某种推理作为对用户的响应的一部分。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahEjaYjkK9sCiajFBywKAg443WEpty4tQBqsvOukDJ6azaOGdPIh1xTWg/640?wx_fmt=jpeg&from=appmsg)推理模型的主要优势和劣势。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahZ1IkdHSqWib4VibbmrMHHuAzZ1mZx9EWcEQnj4YRO0nbA9aZ5wTOSYPg/640?wx_fmt=jpeg&from=appmsg)DeepSeek R1 技术报告中讨论了 DeepSeeks 的三种不同推理模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahvLiakUWJQx6kdRFnC186vxK1YKyIeFk0X9T03GnuUTy1InRibCctI1IA/640?wx_fmt=jpeg&from=appmsg)2022 年大型语言模型中的经典 CoT 提示的一个示例是零样本推理器论文 (https://arxiv.org/abs/2205.11916)。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahC1ibBnEcT3Z3hTCGeibdiamsXI5rfEzltZdcsq9gzSbAES7jHgE3ssuMw/640?wx_fmt=png&from=appmsg)不同的基于搜索的方法依赖于基于过程奖励的模型来选择最佳答案。注释图来自 LLM Test-Time Compute 论文，https://arxiv.org/abs/2408.03314
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah7WB1mg3Q29NmW1hLhMDSeSeVNN1ZM427E0ibqMvaYUz4qZvtGmib6UHQ/640?wx_fmt=jpeg&from=appmsg)DeepSeek-R1-Zero模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahp2bQZMnsZxpTicMn0o9xic1JvnsibJKOm3mNV7tj2WBDd4anWZiceSP9Xg/640?wx_fmt=jpeg&from=appmsg)DeepSeek R1 技术报告 (https://arxiv.org/abs/2501.12948) 中的一张图展示了“啊哈”时刻的出现。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahSjsicSSWhLOxZezahW6qa2mOlmsLAgGL89gurnicW0vpO1E80w0daDog/640?wx_fmt=jpeg&from=appmsg)DeepSeek-R1模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahIlddk5UQMTqK1eCzLrB9PknJ7eyDvbia9Y0pkicoRhCXuyJcsZVXvZ0g/640?wx_fmt=jpeg&from=appmsg)OpenAI A1 和 DeepSeek R1 模型的基准比较。注释图来自 DeepSeek-R1 技术报告 (https://arxiv.org/abs/2501.12948)。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahlKZ8m03JiaRxicwXl1JSwcBtdibCKicVgFjdj7icicC33KtZ9MXtazY4QqicA/640?wx_fmt=png&from=appmsg)DeepSeek-R1-Distill模型的开发过程。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahMxhK9yPKR9hDo0TYFYuwC0XamNnEnFDDONJRv8qXmCMlkTPP598Jlg/640?wx_fmt=jpeg&from=appmsg)蒸馏模型与非蒸馏模型的基准比较。注释图来自 DeepSeek-R1 技术报告 (https://arxiv.org/abs/2501.12948)。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiah4MlQ5ZJ83GRJyLpakfGOQubeSDqVhWd7R04EPTEkrycYpDUevpxZew/640?wx_fmt=jpeg&from=appmsg)在较小的 32B 模型上对蒸馏和 RL 进行基准比较。注释图来自 DeepSeek-R1 技术报告 (https://arxiv.org/abs/2501.12948)。
- 有趣的是，就在 DeepSeek-R1 发布前几天，我偶然看到了一篇关于 Sky-T1 的文章，这是一个令人着迷的项目，一个小团队仅使用 17K SFT 样本训练了一个开放权重 32B 模型。总成本是多少？仅需 450 美元，这比大多数 AI 会议的注册费还低。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahBxicbia9svoia1ABFFGfQgsJLfpvDNTKY72n93qrJzgic7JUa4kGtibykRw/640?wx_fmt=jpeg&from=appmsg)图片来自《Sky-T1：450 美元以内训练你自己的 O1 预览模型》文章，https://novasky-ai.github.io/posts/sky-t1/
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiahibLkTtQw5wSjnqaqxxWmmvyobtRRia6mETq4gZOwwo440wOYprmBhEPg/640?wx_fmt=jpeg&from=appmsg)TinyZero 存储库 (https://github.com/Jiayi-Pan/TinyZero) 中的一张图片显示该模型能够进行自我验证。（相比之下，看看基础模型的响应会很有趣。）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJuH6y1huHDauq5aibGHYkiaht7CKo25bnPk3vZG4z4aIiaSI1b9AjzmMMQpwPpCts8x8RMNGxXJmLKQ/640?wx_fmt=jpeg&from=appmsg)与传统的捷径学习不同，旅程学习在 SFT 数据中包含了错误的解决方案路径。注释图来自《O1 复制之旅：战略进展报告 - 第 1 部分》（https://arxiv.org/abs/2410.18982）
