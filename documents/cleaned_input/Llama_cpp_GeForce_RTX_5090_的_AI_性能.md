---
eid: e9737a5c0897994045fcd7fb07d2219d4a7c85eb
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
Llama.cpp GeForce RTX 5090 的 AI 性能


在开始使用GeForce RTX 5090 计算性能进行 NVIDIA Blackwell Linux 测试时，除了上周发布的所有 CUDA/OpenCL/OptiX 基准测试外，许多读者还询问了 AI 性能，特别是 RTX 5090 旗舰显卡的 Llama.cpp 性能。以下是一些初步基准测试，比较了 GeForce RTX 5090 在 Llama.cpp 中的性能与之前的 RTX 40 和 RTX 30 显卡。


周末，我对 Llama.cpp 进行了一些初步测试，并重新测试了高端 GeForce RTX 30 和 RTX 40 显卡。所有测试均在 Ubuntu 24.10 上使用 NVIDIA 570.86.10 Linux 驱动程序和 Linux 6.11 内核进行。测试的显卡包括：

\- GeForce RTX 3090

\- GeForce RTX 4070

\- GeForce RTX 4070 SUPER

\- GeForce RTX 4080

\- GeForce RTX 4080 SUPER

\- GeForce RTX 4090

\- GeForce RTX 5090


带有 Llama 3.1 和 Mistral 7B 的 Llama.cpp 用于文本生成和提示处理的初始运行。更多针对 NVIDIA GeForce RTX 50 显卡的 Llama.cpp 基准测试可以引起足够多的读者兴趣。现在让我们继续进行初步了解。


对于使用 Llama 3.1 8B 的 Llama.cpp 并查看具有 128 个令牌的文本生成，GeForce RTX 5090 取得了巨大的胜利……性能是 GeForce RTX 4090 的 1.58 倍。而且比从 RTX 3090 到 RTX 4090 的相对较小的增量更为显著。


GeForce RTX 5090 的功耗比之前的 NVIDIA 显卡高得多，但以每瓦性能计算仍可与 GeForce RTX 4090 和 RTX 4080 SUPER 相媲美。


对于批次大小为 2048 的快速处理，RTX 5090 比 RTX 4090 快约 17%——而这本身就比 RTX 30 和其他 RTX 40 显卡有了巨大的改进。


以 Llama 3.1 快速处理的每瓦性能计算，RTX 5090 的能效介于 RTX 4090 和 RTX 4080 SUPER 之间。


即使 GeForce RTX 5090 的功耗增加，这款 Founders Edition 显卡仍然能够相当高效地进行散热运行。


当查看 Mistral 7B 的 128 个令牌文本生成时，它展示了出色的代际提升，并且范围与 Llama 3.1 win 相似......RTX 5090 的性能是 RTX 4090 的 1.58 倍。


以每瓦性能计算，这款售价 1999 美元的显卡与 RTX 4080/4090 显卡相当。


作为一款双槽显卡，并且考虑到其更高的功耗，这款 NVIDIA GeForce RTX 5090 Founders Edition 显卡的 GPU 温度仍然非常出色。


对于使用 Mistral 7B 进行快速处理，RTX 5090 的性能是 RTX 4090 的 1.17 倍。

如果有兴趣了解未来更多 Llama.cpp GPU 基准测试，请在论坛中发表评论让我知道。由于 NVIDIA RTX 50 Linux 驱动程序仅构建了几天，因此测试时间很短，敬请谅解。感谢 NVIDIA 为 Phoronix 提供 GeForce RTX 5090 评测样品以供 Linux 测试。
