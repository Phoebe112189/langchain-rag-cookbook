---
eid: 3e1765396755
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- optical:CPO
- fsd:FSD
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKFSe87DRo2icMGbND3YdwQp8wsiaqPffvucKrSMVgZMzH1rwaScgd7eR3ZGLUZnuE6QUgQmA6tibdzw/0?wx_fmt=jpeg)

Llama.cpp GeForce RTX 5090 的 AI 性能
==================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

在开始使用GeForce RTX 5090 计算性能进行 NVIDIA Blackwell Linux 测试时，除了上周发布的所有 CUDA/OpenCL/OptiX 基准测试外，许多读者还询问了 AI 性能，特别是 RTX 5090 旗舰显卡的 Llama.cpp 性能。以下是一些初步基准测试，比较了 GeForce RTX 5090 在 Llama.cpp 中的性能与之前的 RTX 40 和 RTX 30 显卡。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQppkQngN5OXLMByeeRE1Giam2Zv49hcyxnBHyWMtITYaIWAIoqMXVoDHw/640?wx_fmt=png&from=appmsg)

周末，我对 Llama.cpp 进行了一些初步测试，并重新测试了高端 GeForce RTX 30 和 RTX 40 显卡。所有测试均在 Ubuntu 24.10 上使用 NVIDIA 570.86.10 Linux 驱动程序和 Linux 6.11 内核进行。测试的显卡包括：

\- GeForce RTX 3090

\- GeForce RTX 4070

\- GeForce RTX 4070 SUPER

\- GeForce RTX 4080

\- GeForce RTX 4080 SUPER

\- GeForce RTX 4090

\- GeForce RTX 5090

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpZcwflnwmhhlVIfpHiaoF7G1TSBL3OQzibFjmH6YGHEldQdyibjKPRAQug/640?wx_fmt=png&from=appmsg)

带有 Llama 3.1 和 Mistral 7B 的 Llama.cpp 用于文本生成和提示处理的初始运行。更多针对 NVIDIA GeForce RTX 50 显卡的 Llama.cpp 基准测试可以引起足够多的读者兴趣。现在让我们继续进行初步了解。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQp4MN6feDg5e90M1D1DogE3e84KWlPcc54Uh9sORH5OnyhpI1DLvoOUQ/640?wx_fmt=png&from=appmsg)

对于使用 Llama 3.1 8B 的 Llama.cpp 并查看具有 128 个令牌的文本生成，GeForce RTX 5090 取得了巨大的胜利……性能是 GeForce RTX 4090 的 1.58 倍。而且比从 RTX 3090 到 RTX 4090 的相对较小的增量更为显著。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpl7QEReNTzliaZMe7rBFMyz2FSdHIYdyN0yxea7BfJmiacibXNAmVZdf2g/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQprK2ukjV181QIX7aOp76RNC6Vqicibgicsnpub3KmLaBKHy2V5ZFwgliccw/640?wx_fmt=png&from=appmsg)

GeForce RTX 5090 的功耗比之前的 NVIDIA 显卡高得多，但以每瓦性能计算仍可与 GeForce RTX 4090 和 RTX 4080 SUPER 相媲美。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQph5eeRGfcjgTlIS65iaoOTHJoHO2e9c1oaevBSLhvYLYP8y7TI14zxFQ/640?wx_fmt=png&from=appmsg)

对于批次大小为 2048 的快速处理，RTX 5090 比 RTX 4090 快约 17%——而这本身就比 RTX 30 和其他 RTX 40 显卡有了巨大的改进。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpRibKrO7ccEKlC3KUwzAPaHPZFBXxaNtykib3Pogib1Vj7ssx3trh26IDw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpxmnUwnsb90U6JH4bnPGYDc7vhbcSmlxLVqkPRloXUSx05Th434rl7g/640?wx_fmt=png&from=appmsg)

以 Llama 3.1 快速处理的每瓦性能计算，RTX 5090 的能效介于 RTX 4090 和 RTX 4080 SUPER 之间。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpSxBvFHzPJ6j3qjMZCbY3zulCkZdy3WrU9AxXazeAF4WONdH5UrUNBQ/640?wx_fmt=png&from=appmsg)

即使 GeForce RTX 5090 的功耗增加，这款 Founders Edition 显卡仍然能够相当高效地进行散热运行。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQp8Z88Ohe3lic0p568D7vkoXEX9Lj29iceI4qa1kqQuBgyZ6wK9hafSiclw/640?wx_fmt=png&from=appmsg)

当查看 Mistral 7B 的 128 个令牌文本生成时，它展示了出色的代际提升，并且范围与 Llama 3.1 win 相似......RTX 5090 的性能是 RTX 4090 的 1.58 倍。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpIzwPWssIfiakTqGVnLlmKKIQ0QPicrW7c1GOY4licT7WicvbIRicpodvyEw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpW2pBt7TfMRQBWicIF3WJHnOCFamKibJVYV4V6X9ia41ESjRg5DQjj1c4g/640?wx_fmt=png&from=appmsg)

以每瓦性能计算，这款售价 1999 美元的显卡与 RTX 4080/4090 显卡相当。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpjl3MDVFPPgGTqkohib8noEk3U7yrMY3aDBjrGs63bdkXpYae1oyialXQ/640?wx_fmt=png&from=appmsg)

作为一款双槽显卡，并且考虑到其更高的功耗，这款 NVIDIA GeForce RTX 5090 Founders Edition 显卡的 GPU 温度仍然非常出色。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpIyXnlJ5MI6icomjw0Z5Z77JP2wmLAe2HwIbpiaVuptET2VP98RZr72icQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpP4CS0yHzsdPJBOW31ibw6Zy4TiaxkUO5H44I6zlkfILthXg07WsPT0Nw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQpWmYiat8fr4rdjQhN2QdgKCtaAvlUk5K0D024ASoavKGyCqNFTiaDOrOA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFSe87DRo2icMGbND3YdwQp3LhD7HcicGMFZeNEtvqEgegIajPR57ZA2vL2yDruPDLmQlHehfdOMFQ/640?wx_fmt=png&from=appmsg)

对于使用 Mistral 7B 进行快速处理，RTX 5090 的性能是 RTX 4090 的 1.17 倍。

如果有兴趣了解未来更多 Llama.cpp GPU 基准测试，请在论坛中发表评论让我知道。由于 NVIDIA RTX 50 Linux 驱动程序仅构建了几天，因此测试时间很短，敬请谅解。感谢 NVIDIA 为 Phoronix 提供 GeForce RTX 5090 评测样品以供 Linux 测试。