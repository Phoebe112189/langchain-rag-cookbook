---
eid: f59627b8309b
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:22'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIXZO5SzphajQx5bfnicH8xhxA6ImJIapZ8YlXUQhQjMUnIddZVycUwy2Wv5kcJgYLT3EibT0cD0OnA/0?wx_fmt=jpeg)

“200b 参数处理器 Macbook Pro” 探索 M4 Max LLM 性能
=========================================

肖恩·沃斯勒 肖恩·沃斯勒 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXZO5SzphajQx5bfnicH8xhIicjRZXPqMSWunvibfIjuPHk1iaQd5PqrLpk6wibGIYLCC0FKWr2fFCUMg/640?wx_fmt=png&from=appmsg)

每秒处理的令牌数

苹果刚刚发布了全新的Macbook Pro，声称它能够通过 128GB vram 和新的 M4 Max 芯片“轻松与具有 2000 亿个参数的 LLM 交互”。这意味着什么？通过正确的配置，您将能够在本地（和移动端）加载要求最高的 LLM，并以各种有趣的方式与它们交互。  

请记住，当涉及到模型本身的参数时，“大并不总是好”；今天的 8B 模型通常可以胜过 6 个月前的 100B 模型，当谈到充分利用上下文窗口和中等尺寸模型时，这种马力可以改变游戏规则......基本上使用一个相当强大的模型（如 Minstral 8B）您可以充分利用它的 128k 令牌上下文窗口 - 因此，您可以在提示中包含几百页文本，并且您可以在上下文中以合理的交互率（T/S）与它进行交互。

用英语来说 —本地LLM将变得更加实用，开发前沿软件的开发人员将能够以非常有趣的方式利用这一点！  
_我很想拥有一个本地知识库管理软件，该软件在本地使用 Minstral 8B + Minstral Embed 来完全嵌入我的书籍收藏、我的文章收藏、我的所有笔记，并允许我快速与其交互……现在可以做到，但这款新的__#M4_ _Pro 处理器非常适合这项任务，你可以把它放在背包里。多么美好的时代啊。_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXZO5SzphajQx5bfnicH8xh0ib0Jd2QFmR44S1Qzrfqy2lsTqn6JRHKwsh6YzibFnZS1QiaQ7pZszn9Q/640?wx_fmt=png&from=appmsg)

苹果新款 MacBook Pro 搭载性能超强的 M4 系列芯片

简单地声称能够“轻松”地在本地运行 200b LLM，对于任何尝试过在没有强大 GPU 的计算机上的人来说都是一个巨大的承诺。
===============================================================

需要考虑的一些奇怪规格……

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXZO5SzphajQx5bfnicH8xhIicjRZXPqMSWunvibfIjuPHk1iaQd5PqrLpk6wibGIYLCC0FKWr2fFCUMg/640?wx_fmt=png&from=appmsg)

每秒处理的令牌数

LLaMA 3 上的 GPU 生成 1024 个代币的平均速度（代币/秒）。  
\- M1 Max：34.49 个代币/秒（8B Q4\_K\_M 模型）  
\- M2 Ultra：76.28 个代币/秒  
\- M3 Max：50.74 个代币/秒

\- M4 Max — 预计（桌布数学）  
\-> 文本生成：~96-100 个 token/s（8B Q4\_K\_M 模型）  
\-> 快速处理：~1,200-1,300 个 token/s

该预测基于以下因素：  
\- 与 M1 Max 相比，GPU 性能提升了 1.9 倍  
\- 内存带宽增加（546GB/s）  
\- 神经引擎速度提高 3 倍  
\- 从 M1→M2→M3 的历史扩展模式

M4 Max 如何融入 GPU 领域：
===================

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXZO5SzphajQx5bfnicH8xhJGibNOby6B6m4E5tLMxIjA7S59jrTZoz1Qdze5OdfN9N70FAeeITic9A/640?wx_fmt=png&from=appmsg)

请记住，我们正在将笔记本电脑与处理器/GPU 进行比较，它们的成本更高，有时甚至比整个系统的成本高出很多。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIXZO5SzphajQx5bfnicH8xhP3agh6KONc7d602mx1zvricDEdUeLibUfGg4SerskDUj4vGhf0gWZLtA/640?wx_fmt=png&from=appmsg)

M4 最大预计速度： ~96.41 token/s

将 M4 Max 置于以下位置：

*   67% 的 H100 PCIe 性能（144.49 个令牌/秒）
    
*   RTX 4090 性能的 74%（127.74 个令牌/秒）
    
*   比 M2 Ultra (76.28 个令牌/秒) 快 26%
    
*   比 M1 Max 提升 90%（34.49 个 token/s）
    

代表：  
~17% 的 H100 PCIe 性能（7,760 个令牌/秒）  
~19% 的 RTX 4090 性能（6,898 个令牌/秒）  
比 M2 Ultra 提高约 26%（1,023 个令牌/秒）  
比 M1 Max 提高约 262%（355 个令牌/秒）

现在，真正的问题是，随着 Thunderbolt 5 + NVIDIA 5090 系列的推出，如果有软件支持，我们会看到外部 GPU 出现什么样的疯狂？

您觉得如何？Macbook Pro 配备 M4 max，起价 3199 美元，这种 LLM 性能会对您的购买决定产生影响吗？