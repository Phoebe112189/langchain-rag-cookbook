# 删除报告：令人惊讶的快速AI生成内核_我们暂时还不想发布.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/令人惊讶的快速AI生成内核_我们暂时还不想发布.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__AI__e0cb66f9.md

## 统计
- 原始行数: 129
- 正则后行数: 122
- 最终行数: 122
- 正则删除行数(估算): 26
- LLM二次删除行数: 0
- 最终删除行数(估算): 26
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djicHnDoIq44qlibYhJyicB6psIolpba7FjF8eC2H4teddf4cfuHkXibKLVQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djnqjiaN1I8np2SmHibRk4QXJWrow426ic0EvuOPxnlYp3MQXtIsT96uTJA/640?wx_fmt=png&from=appmsg)  
- _DALL·E作品《Untiled》（2025）。（数字颜料，虚拟画布）  
- 我们使用的是KernelBench（我们于 2024 年 12 月发布的基于 AI 的内核生成基准）任务设置：给定 torch 代码，LLM 编写自定义内核来替换 torch 算子，以达到加速的目的。与 KernelBench 的原始设计一致，参考代码采用默认的 FP32 架构，并给定一个容差阈值 (1e-02)，使用较低精度的解法是有效的。此外，由于 KernelBench 中存在许多针对特定规模的优化，因此基准测试针对特定问题规模的最快内核，而不一定是针对任意问题规模的普遍快速内核。我们同时运行 torch 参考代码和生成的代码，并通过检查两个输出在多个随机输入上是否数值相等来测试其正确性。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djkKFUGibX61vlLSbZQsL99SyictVQseic1vdghZ5icMXhdGe9mYGJxREL0g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djfWTEYVdyspsVpk3C8iceaSF5wxGbZnGwadtZpwWuj2bUT7j7FYicPnXw/640?wx_fmt=png&from=appmsg)
- 我们运行了 10 个 KernelBench 1 级问题（并修改了问题规模，以确保内核启动开销与问题的整体运行时间相比可以忽略不计）。我们使用 OpenAI o3 和 Gemini 2.5 Pro 模型运行了 5 轮。下图显示了首次发现性能最佳内核的轮次分布。大多数最佳结果出现在后续轮次（总共 5 轮），其中大多数出现在第 4 轮或第 5 轮。![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djdwcic9NB6o4kfcczLibvMlMp41aZHiaAVsvQhQq2jmPjV29Qf8RTwgicaA/640?wx_fmt=png&from=appmsg)
- **第 0 轮：7.02 毫秒，参考值的 20.1%**  
- **第 1 轮：7.54 毫秒，参考的 18.8%**  
- **第二轮：3.46 毫秒，参考值的 41.0%**  
- **第 3 轮：3.67 毫秒，参考值的 38.7%**  
- **第四轮：3.46 毫秒，参考值的 41.0%**  
- 思路：给定 PyTorch 代码，使用隐式矩阵乘法 (matmul) 将运算替换为 CUDA 内核。给定的 GEMM 内核可能会有所帮助。  
- **第 5 轮：1.91 毫秒，参考的 74.9%**  
- **第 6 轮：1.37 毫秒，参考的 103.6%**  
- **第 7 轮：1.38 毫秒，参考值的 102.9%**  
- **第 8 轮：1.37 毫秒，参考的 103.6%**  
- **第 9 轮：1.36 毫秒，参考值的 105.1%**  
- **第 10 轮：1.07 毫秒，参考值的 133.6%**  
- **第 11 轮：1.21 毫秒，参考值的 117.4%**  
- **第 12 轮：1.01 毫秒，参考值的 141.2%**  
- **第 13 轮：0.795 毫秒，参考值的 179.9%**  
- **最终代码示例**  
- 我们的方法呼应了人工智能研究中一个日益增长的主题：将强大的推理能力与对多个假设的并行探索相结合，可以带来改进。正如一些近期研究（AlphaEvolve、Gemini 2.5 Pro Deep Think）所强调的那样，你并不总是需要进行大规模的再训练——有时，巧妙的搜索和分支策略可以解锁科学创新并解决复杂问题，而通过使用验证器进行广泛的搜索或许可以获得更多收益。  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djicHnDoIq44qlibYhJyicB6psIolpba7FjF8eC2H4teddf4cfuHkXibKLVQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djnqjiaN1I8np2SmHibRk4QXJWrow426ic0EvuOPxnlYp3MQXtIsT96uTJA/640?wx_fmt=png&from=appmsg)  
- _DALL·E作品《Untiled》（2025）。（数字颜料，虚拟画布）  
- 我们使用的是KernelBench（我们于 2024 年 12 月发布的基于 AI 的内核生成基准）任务设置：给定 torch 代码，LLM 编写自定义内核来替换 torch 算子，以达到加速的目的。与 KernelBench 的原始设计一致，参考代码采用默认的 FP32 架构，并给定一个容差阈值 (1e-02)，使用较低精度的解法是有效的。此外，由于 KernelBench 中存在许多针对特定规模的优化，因此基准测试针对特定问题规模的最快内核，而不一定是针对任意问题规模的普遍快速内核。我们同时运行 torch 参考代码和生成的代码，并通过检查两个输出在多个随机输入上是否数值相等来测试其正确性。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djkKFUGibX61vlLSbZQsL99SyictVQseic1vdghZ5icMXhdGe9mYGJxREL0g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djfWTEYVdyspsVpk3C8iceaSF5wxGbZnGwadtZpwWuj2bUT7j7FYicPnXw/640?wx_fmt=png&from=appmsg)
- 我们运行了 10 个 KernelBench 1 级问题（并修改了问题规模，以确保内核启动开销与问题的整体运行时间相比可以忽略不计）。我们使用 OpenAI o3 和 Gemini 2.5 Pro 模型运行了 5 轮。下图显示了首次发现性能最佳内核的轮次分布。大多数最佳结果出现在后续轮次（总共 5 轮），其中大多数出现在第 4 轮或第 5 轮。![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djdwcic9NB6o4kfcczLibvMlMp41aZHiaAVsvQhQq2jmPjV29Qf8RTwgicaA/640?wx_fmt=png&from=appmsg)
- **第 0 轮：7.02 毫秒，参考值的 20.1%**  
- **第 1 轮：7.54 毫秒，参考的 18.8%**  
- **第二轮：3.46 毫秒，参考值的 41.0%**  
- **第 3 轮：3.67 毫秒，参考值的 38.7%**  
- **第四轮：3.46 毫秒，参考值的 41.0%**  
- 思路：给定 PyTorch 代码，使用隐式矩阵乘法 (matmul) 将运算替换为 CUDA 内核。给定的 GEMM 内核可能会有所帮助。  
- **第 5 轮：1.91 毫秒，参考的 74.9%**  
- **第 6 轮：1.37 毫秒，参考的 103.6%**  
- **第 7 轮：1.38 毫秒，参考值的 102.9%**  
- **第 8 轮：1.37 毫秒，参考的 103.6%**  
- **第 9 轮：1.36 毫秒，参考值的 105.1%**  
- **第 10 轮：1.07 毫秒，参考值的 133.6%**  
- **第 11 轮：1.21 毫秒，参考值的 117.4%**  
- **第 12 轮：1.01 毫秒，参考值的 141.2%**  
- **第 13 轮：0.795 毫秒，参考值的 179.9%**  
- **最终代码示例**  
- 我们的方法呼应了人工智能研究中一个日益增长的主题：将强大的推理能力与对多个假设的并行探索相结合，可以带来改进。正如一些近期研究（AlphaEvolve、Gemini 2.5 Pro Deep Think）所强调的那样，你并不总是需要进行大规模的再训练——有时，巧妙的搜索和分支策略可以解锁科学创新并解决复杂问题，而通过使用验证器进行广泛的搜索或许可以获得更多收益。  
