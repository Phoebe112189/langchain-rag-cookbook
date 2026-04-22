---
eid: e6f70fe6026b
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzmibEhOWtX9ianT3WQLibryZ850OdicS0tH25HbpJYjdHT1dX1q8ibvI6DqQ/0?wx_fmt=jpeg)

我后悔建造了这个价值 3000 美元的 Pi AI 集群
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

By Jeff Geerling

![Raspberry Pi AI 10 节点计算刀片服务器](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzLFVfApv1bjaJvtXicKW5PZ2s6KLARUED0p5GPCm1UmCxqYVZfOUokQw/640?wx_fmt=jpeg&from=appmsg)

我在 2023 年 4 月（两年前）订购了一套 10 个计算刀片，几周前才到货。当时 Raspberry Pi 将 CM4 升级到了 CM5，所以我为我的刀片集群订购了一套 10 个 16GB 的 CM5 Lite 模块。这样我总共可以使用 160GB 的内存。

这是我构建的最大的 Pi 集群，它花费了我大约 3,000 美元（包括运费）：

![10 节点 Pi 集群定价](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzXGzxHLPkZaNPPESUbS3yyIEj8Qr0nxrseibicsqiceoS2SaKoXID0G3TQ/640?wx_fmt=png&from=appmsg)

还有另一款基于 Pi 的刀片计算机——Xerxes Pi。它体积更小，价格也更便宜，但它刚刚在 Kickstarter 上完成了众筹。它会在两年内上市吗？谁知道呢，但我对众筹刀片计算机情有独钟，所以我当然支持它了！

但我的主要问题是，在投入了一大笔钱之后：Pi 集群还有价值吗？我认为，这款集群的性能绝对不可能超过售价 8,000 美元的 4 节点 Framework Desktop 集群。但其每千兆次浮点运算的价格、效率或计算密度又如何呢？

只有一种方法可以找到答案。

计算刀片集群构建

我制作了一个视频，详细介绍了这篇博文中的所有内容，以及整个集群的构建（以及重建、再重建）过程。您可以在这里或在 YouTube 上观看（https://youtu.be/8SiB-bNyP5E）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzGpCKPxX377FHxur3oqFHWfnTrzbTHzxq7ibBRL8OTJWEsDvicTgGOf0w/640?wx_fmt=png&from=appmsg)

  

但如果你是在看博客，你可能不是那种会坐下来看完视频的人。那么，我们继续……

集群意味着把所有事情重复做n次

![在计算刀片中安装 M.2 NVMe SSD](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzG1rpVLMhIGSsO4Uow7AcZklAH6gYiaA40JeueFZrjj1ez41MD4AEn2Q/640?wx_fmt=jpeg&from=appmsg)

在从“一切就绪”到“可靠地运行 AI 和 HPC 基准测试”的过程中，我基本上重建了集群三次：

1.  首先，我办公室里那些乱七八糟的 NVMe SSD 很不可靠。有些硬盘似乎无法与 Pi 5 的 PCIe 总线兼容，其他硬盘也有点不稳定（这些都是闲置的备用硬盘，根本没用，这是有原因的！）
    
2.  将所有 SSD 更换为Patriot P300后，它们更加可靠，但 CM5 会在负载下节流
    
3.  我把这些 CM 散热器放上去而没有拧紧它们......然后意识到它们有时会弹开，所以我再次取出所有刀片并将它们拧入 CM5s/刀片中，以便它们长期更安全。
    

  

计算刀片集群 HPL Top500 测试

我运行的第一个基准测试是Top500 高性能 Linpack 集群基准测试。这是我最喜欢的集群基准测试，因为它是大型超级计算机为了跻身Top500 超级计算机榜单而运行的传统基准测试。

在我安装散热器之前，集群的计算能力达到了 275 Gflops，比单个 8 GB 的 CM5 加速了 8.5 倍。性能还不错，但我注意到集群在运行过程中的功耗仅为 105 瓦。显然还有更大的可用空间。

修复散热问题后，集群没有出现节流，功耗约为 130W。在满功率下，我获得了 325 Gflops 的性能，相比单个 8 GB CM5，性能提升了 10 倍（10 个 16GB CM5 的情况）。

与我上个月进行基准测试的价值8,000 美元的框架集群相比，这个集群的速度大约慢了 4 倍：

![Pi 与 Framework Cluster HPL 性能](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzWic5DqtjdDroQw8pDY3mEo4Kc6J3S4o3Cn07KAUibBEeaic0dWv2laNTQ/640?wx_fmt=png&from=appmsg)

但以 Gflops/W 计算，Pi 集群的能源效率略高一些：

![Pi 与框架集群 HPL 效率](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzunhXIZDyDYaUJC7USYtQJEfBNXjevicGiapIcy7frf0UhqmsvWomuFNw/640?wx_fmt=png&from=appmsg)

但价格怎么样？

![Pi 与框架集群成本](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzeZCKVHNf8QpOib5JUsITIGic5Hest5H9mx6x3nHZUibWlfLGnGflKml1g/640?wx_fmt=png&from=appmsg)

对于高性能计算 (HPC) 应用来说，树莓派的性价比略低于搭载 AMD 最快 APU 的 Framework Desktop。所以，撇开我们只讨论 CPU 不谈，我认为任何超大规模计算企业都不会愿意用上万台树莓派来取代几千台 AMD EPYC 系统 :)

但是人工智能用例又如何呢？

  

计算刀片集群 AI 测试

总内存高达 160 GB，由 CPU 和 iGPU 共享，这应该算是一个小型高效的 AI 集群吧？嗯，你可能会这么想。

但不行：目前 llama.cpp 无法在 Pi 5 iGPU 上使用 Vulkan 加速 AI。这意味着我们有 160 GB 的 RAM，但只能进行 CPU 推理。这依赖于内存带宽约为 10 GB/秒的 Arm Cortex A76 CPU 核心。

在单台 Pi 上运行小型模型（Llama 3.2:3B）还不错；每秒大约能得到 6 个 token。但这甚至比不上英特尔 N100（更不用说单台 Framework Desktop）：

![Pi 上的 AI 模型 Llama 3.2 3B vs Framework vs N150](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtziao6NrjEUO57vIH0LRMlsDlCkgB8zmBZb1LhQZlBrBGK90rBHzJL50g/640?wx_fmt=png&from=appmsg)

你可能有 10 个节点运行 10 个模型，这可能是一个非常小众的用例，但真正的考验是在所有节点上运行一个更大的AI 模型。所以我切换到了 Llama 3.3:70B，这是一个 40 GB 的模型。它必须跨多个树莓派运行，因为单个树莓派的内存不超过 16 GB。

与框架集群一样，llama.cpp RPC非常慢，因为它在所有集群成员上分割模型层，然后以循环方式要求每个节点执行其提示处理，然后生成令牌。

在我的默认设置下，Pi 集群甚至无法完成令牌生成（tg），所以我不得不回拨并一次仅生成 16 个令牌以使其完成。

这一切之后呢？每秒只有 0.28 个令牌，比运行相同模型的框架集群慢 25 倍（使用 Vulkan 的 AI Max iGPU 除外）。

![Pi 与框架集群 AI 令牌生成](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzIzvuhTib2x2vJzIV8SwXXY3w5fO85cUWdO2LTheraKdh66mHtAFQM1A/640?wx_fmt=png&from=appmsg)

我也尝试了Exo和distributed-llama。Exo 甚至在 2 或 3 节点 Pi 集群配置上运行小型 3B 模型时也遇到了麻烦，所以我放弃了尝试。

分布式 llama 可以工作，但对于 70B 模型，最多只能支持 8 个节点。这样做，我得到了更有用的 0.85 个 token/s，但这仍然比框架集群慢 5 倍（而且它比 llama.cpp RPC 更脆弱一些——token 有时是乱码）：

![Pi 与 Framework Cluster AI 令牌生成 - dllama](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtzXycZR08zeDbrYzEPZM0l7OnzH4P2b1deia9tuYxGCxo1Qb5hNC2pdqg/640?wx_fmt=png&from=appmsg)

您可以在 GitHub 上的“在 10 节点 Pi 5 集群上测试各种 AI 集群设置”问题中找到我所有的AI 集群基准测试结果。

  

Gatesworks 和结论

底线：这个集群性能不强。而且，如果你花费超过 3000 美元购买一个计算集群，它的价值肯定不高。

它高效、安静、紧凑。因此，如果密度很重要，并且需要大量小型、物理上独立的节点，那么它确实很有意义。

除了学习之外，现实世界中唯一的用例是 CI 作业或高安全性边缘部署，在这些情况下，不允许在一台服务器上运行多个东西。

这就是Unredacted Labs构建 Pi 集群的目的：他们在刀片服务器上构建 Tor 出口中继，因为他们发现 Pi 是运行海量节点最高效的方式。如果你的目标是效率和节点密度，那么 Pi 确实略胜一筹。

但对于 99% 的读者来说：这不是你们正在寻找的集群。

![Gateworks Gblade 服务器](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtz4FTwvM6vPz43WGs3fuLVIsRJeNg0yDCUuM7SqRx8Sicsbgq2JzfY9xw/640?wx_fmt=jpeg&from=appmsg)

两年前，我第一次订购 Blade 的时候，Gateworks就联系了我。当时他们正在销售一款增强版的 Compute Blade，是按照工业规格制造的。GBlade的性能大约相当于 Pi 4 的水平，但配备了10GB网络接口和 1GB 的管理接口。

但是……它停产了。看起来似乎没有哪款计算刀片真正引起轰动，而且就像《刀锋战士》系列电影一样，计算刀片更像是一部邪典经典，而非主流热门产品。

![Compute Blade 10 节点 Raspberry Pi Cluster 迷你机架 1](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLem9t8BnbaE2AyNqZqwmtz8DrtU8vT2oTNFNoCPjic1O7icDibHOFzqQnVso5ldXF6TKPD3SicibbFUicw/640?wx_fmt=jpeg&from=appmsg)

这集群真糟糕。也许 Blade 9 除外，每次我跑基准测试的时候它都会死机。但我会继续用下去，因为我知道它肯定比加州大学圣巴巴拉分校的 1050 个节点的 Pi 集群更容易维护，据我所知，后者仍然是世界上最大的！

在结束之前，我只想特别感谢所有在Patreon、GitHub、YouTube 会员和Floatplane上支持我的人。当我接手这些长达数月（甚至数年！）的项目时，他们真的帮了我大忙。

  

所用零件

您可能不想复制我的集群设置 - 但我总是被问到使用了哪些部件（特别是细以太网电缆......每个人都问到这些！），所以这里是零件清单：

*   计算刀片 DEV
    
*   计算刀片标准风扇单元
    
*   Compute Blade 10 英寸 3D 打印机架式
    
*   树莓派 CM5 16GB（CM5016000）
    
*   GLOTRENDS 铝制 CM5 散热器
    
*   Patriot P300 256GB NVMe SSD 10 件装
    
*   GigaPlus 2.5 Gbps 10 端口 PoE+ 交换机
    
*   GigaPlus 10英寸机架式3D打印耳朵
    
*   Monoprice Cat6A SlimRun 6 英寸 Cat6 跳线（10 条装）
    
*   ioplex SFP+ Twinax DAC 跳线
    
*   DeskPi RackMate TT