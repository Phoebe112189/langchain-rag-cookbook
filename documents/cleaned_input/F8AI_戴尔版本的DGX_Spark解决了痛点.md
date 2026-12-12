---
eid: e4bb834aeb52
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:DGX
- storage:DDR5
- optical:LPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXwCozOUQwlpO8V7jlOiba1FFz3pgmXdicsvgzxQgsAMtJrbMlTLzIOMNA/0?wx_fmt=jpeg)

戴尔版本的DGX Spark解决了痛点
===================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Jeff Geerling

戴尔寄给我两台GB10迷你工作站进行测试：

![戴尔 Pro Max 带 GB10](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXIFmRNLleib00H1GJmg7zM4jbRgicW8Vw0d6qhgKNe9DhgOAa7Edic8pUA/640?wx_fmt=jpeg&from=appmsg)

在这篇博文中，我将介绍基础系统，也就是两个节点中的一个。集群测试仍在进行中，明年我会更深入地探讨人工智能模型训练和网络等内容，并可能将其与我一直在测试的Framework Desktop 集群和Mac Studio 集群进行比较。

但戴尔的 GB10 也存在与 DGX Spark 类似的诸多缺点（即，如果您只想在小型台式机上运行 LLM，则性价比并不高）。

它的价格比 DGX Spark 略高_，_但确实解决了人们在使用 DGX Spark 时遇到的一些痛点：

*   它有电源指示灯（说真的，为什么DGX Spark_没有_？！）
*   为了留出更多余量，随附的电源适配器功率为 280W 而非 240W。
*   这种散热设计（前后气流）似乎限制较少，因此噪音更低，并且能够防止 GB10“AI 超级芯片”因过热而降频。
    
      
    

但如果这款迷你电脑既不是用来与 Mac mini 竞争的，也不是用来替代 Mac Studio 或 AMD Ryzen AI Max+ 395 等大型 LLM 的，那么它是什么？它的目标用户是谁？

这是一款售价超过 4000 美元的设备，专为英伟达生态系统中的开发者打造，用于将代码部署到_每台价值_50 万美元 的英伟达服务器上。其主要卖点之一是内置的 200 千兆 QSFP 端口，如果要在其他系统上添加这些端口，则需要花费大约 1500 美元，前提是您拥有足够的 PCIe 带宽。

![戴尔 Pro Max 带 GB10 集群 - QSFP 线缆](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXux4ib316gZUP64fmibEsToYibzhMM6GMTIJibqQxicLW7H9VpWwolspO42g/640?wx_fmt=jpeg&from=appmsg)

这些端口无法达到 400 Gbps 的速率，但在合适的条件下，配置为 Infiniband/RDMA 时，_可以达到 200 Gbps 以上。而以太网速率可以达到 100 Gbps 以上（但仅在运行多个 TCP 流时）。_

所以这对我来说可能有点奇怪，因为我不是“英伟达开发者”，我也不向英伟达的“人工智能工厂”部署代码。

说实话，我对GB10（或称“Grace Blackwell 10”）“AI超级芯片”中的“Grace”部分_更_感兴趣。它是一款由联发科参与设计的big.LITTLE Arm CPU，拥有10个Cortex-X925核心和10个Cortex-A725核心。

![Nvidia GB10 Grace CPU 结构图 20 核心](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXicAIKHbQz4tQtj027WYNB8dwxh5cJcKq3kCFEcITVv24Q9dYNYKIeZQ/640?wx_fmt=jpeg&from=appmsg)

这颗芯片与 Blackwell GPU 集成在一起，共享同一块 128 GB 的 LPDDR5X 内存。它是一款速度相当快的 Arm CPU——只是被塞进了一台售价超过 4000 美元的系统中。

但就像我说的，戴尔寄给我这些测试机。他们没有为这篇博文付费，也无法控制我说什么。

事实上，他们强调的重点之一是“这不是一台游戏机，所以不要把注意力放在游戏上”。

但这让我开始思考。如果……我真的那样_做了呢_？

在 Arm Linux 上玩游戏
----------------

Valve刚刚发布了Steam Frame，它采用Arm架构。

Steam Frame 将使用FEX作为其 x86-Arm 转换层，而CodeWeavers 的 Crossover Preview for Arm64刚刚发布，所以我决定在 DGX OS（Nvidia 的 Linux 操作系统，目前基于 Ubuntu 24.04）上试用一下。

我很快就安装了 Steam，并通过它玩到了《赛博朋克 2077》、《毁灭战士：永恒》和《终极史诗战斗模拟器 II》等游戏。

但总而言之，我通常通过 Steam/Proton 在 Arm 系统上测试的 Windows 游戏在这里运行得非常好，没有卡顿，帧率也相当不错（在 Cyberpunk 2077 中，1080p 低设置下可达到 100 fps）。

![《毁灭战士：永恒》200帧戴尔Pro Max GB10](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXwSag0QbfyOOU9UoYicuRu7IAWwTkmSD79BrQTZDsQTcv6pbpS8s3kyw/640?wx_fmt=jpeg&from=appmsg)

但是，我同意戴尔的观点，这台机器_不_应该被当作游戏本来评价。虽然作为一台 Arm Linux 主机，它的性能相当不错，但如果你只是想组装一台专用的游戏主机，即使预算只有一半，也能找到更好的选择。即便考虑到现在的内存价格。

通用型ARM工作站（配备大量显存）
-----------------

这台机器是为人工智能开发而制造的，但它恰好配备了非常好的 Arm CPU 和大量的内存，所以我想要测试它运行 LLM 以及作为通用 Arm Linux 工作站的性能。

上面的视频内容更深入，你可以在这里找到我所有的基准测试数据，但我特别想重点介绍几个方面。

软件
--

在进行基准测试之前，我想先提一下英伟达的DGX操作系统。它基于Ubuntu Linux，是GB10系统唯一支持的Linux发行版。普通的Ubuntu LTS版本提供5年的支持，而可选的Pro版本支持可以将支持期限延长至10年甚至15年。但DGX操作系统仅保证两年的更新，尽管英伟达实际上并未对其硬件支持做出任何保证。

他们在硬件持续支持方面的记录可谓喜忧参半，而且在没有任何保证的情况下，我不认为他们会在几年后继续支持 Spark 或其他 GB10 系统。

有些人成功地运行了其他发行版，但它们仍然使用英伟达的内核。所以，如果你购买了这些发行版，请注意，后续支持无法保证。

在 DGX OS 上运行程序时，我发现大多数服务器/无头软件运行良好，但仍然有一些桌面工具比较麻烦。例如，Blender 目前还没有在 Arm 架构上使用 GPU 加速的稳定版本。但如果你像 GitHub 用户 CoconutMacaroon 那样从源代码编译，就可以获得完整的加速效果。

我只是把这台机器当成小型工作站用，它的速度完全足够快，能胜任我的所有工作，从编程、浏览网页到媒体编辑。（不过，即使在x86架构的Linux系统上，媒体工作流程总体上仍然比较繁琐。）

CPU基准测试
-------

Grace CPU 是一款由联发科参与设计的20 核 Arm 芯片，与 Blackwell GPU 融合在一起。

不过，这其中肯定存在一些效率问题，因为该系统的空闲功耗比我通常接触的 Arm 架构处理器要高一些，大约为 30 瓦。这比配备 512GB 内存的苹果 M3 Ultra，甚至 AMD 的 Ryzen AI Max+ 395 都要高得多（这些名字念起来真顺口，不是吗？）。

![戴尔 Pro Max（配备 GB10）- 空闲功耗对比](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXYbTyibrOJvibMjT8qYzicMEIrEnJVfBRWiaFvXzXhJNiakTenwnC4yiaDDzw/640?wx_fmt=jpeg&from=appmsg)

根据我的测试，CPU 本身的最大功耗似乎在 140 瓦左右，还剩下 140 瓦的余量供 GPU、网络和支持 PD 的 USB-C 端口使用。

Geekbench 6 有点不稳定，这很奇怪，但当我成功运行它时，它的性能与我今年早些时候测试的 AMD Ryzen AI Max+ 395 系统（即 Framework Desktop）大致相当。

![戴尔 Pro Max（配备 GB10）- Geekbench 6 对比](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXmuZx3LKNDUIZBOia6LK0tR5icXAIva7iaAeYLDmic2qrKrI7nXtKPibwBWA/640?wx_fmt=jpeg&from=appmsg)

苹果公司第二代 M3 Ultra Mac 工作室的性能优于这两款产品，但价格也贵得多，这也在意料之中。

使用高性能 Linpack 进行测试，戴尔 Pro Max 的运算能力约为 675 Gflops：

![戴尔 Pro Max 搭配 GB10 - HPL 对比](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXibJ4xJkEYH8GpnSxiaialxpic7o6yp7iaeOtwtLShIvibvCibt4B8JzLHojVw/640?wx_fmt=jpeg&from=appmsg)

英伟达的宣传称GB10 “提供千万亿次浮点运算的AI计算性能” ——也就是_一千万亿次浮点运算！这玩意儿连__一千万亿次_浮点运算都达不到……

但细则显示，NVIDIA 声称其性能是_FP4 精度_下的 petaflop。HPL测试的是 FP64，也就是双精度，这种精度更多地用于科学计算。FLOP并不总是等同于 FLOP，甚至连“petaflop”的说法似乎也存在争议，至少如果我没理解错约翰·卡马克的推文的话。

但至少对于 CPU 上的 FP64 处理而言，GB10 的效率相当高，至少与我测试过的 x86 系统相比是如此：

![戴尔 Pro Max 搭载 GB10 处理器 - HPL 效率对比](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXq4yibGePSPObLoyf7rSuw6HiaKZo5RZhQklsicRCyKSsphHq0d9gLCZiaA/640?wx_fmt=jpeg&from=appmsg)

网络性能
----

其价值很大一部分在于内置的 ConnectX-7 网络。我测试过，速度很快。但也有些奇怪。以下是我在对比的三台系统中，通过各自最快的接口所能达到的最高 TCP 性能：

![戴尔 Pro Max 配备 GB10 - 以太网带宽](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXo42T8anmm2hAmia2FuWOpI1BIDmZWxgu5QErWnHWKdBJSWv6giaosXQQ/640?wx_fmt=jpeg&from=appmsg)

但 106 千兆比特并不等于 200 千兆比特，英伟达是在撒谎吗？

嗯，不……这有点复杂。详情请参阅 ServeTheHome 的文章《NVIDIA GB10 ConnectX-7 200GbE 网络确实与众不同》。

因为每个端口都连接到一条 x4 PCIe Gen 5 链路——这不足以支持每个端口 200 Gbps 的带宽。要达到完整的 200 Gbps 带宽，必须使用 Infiniband/RDMA 技术并仔细配置网络拓扑。无论如何设置，实际吞吐量最高也只能达到 206 Gbps 左右。

这确实还不错，但这和在2025年初阅读最初的新闻稿时所预期的，获得用于人工智能集群的400Gbps网络速度是不一样的……

但从本地复现 NVIDIA 网络协议栈的角度来看，内置 ConnectX 端口无疑是一大优势。如果想在 AMD 平台上复现这种开发者配置，则需要花费差不多相同的金额，购买 Max+ 395 主板外加一张 Connect-X 7 扩展卡。

_很多人并不关心集群应用场景、RDMA 或 Infiniband，但这并不意味着它们对那些关心这些技术_的人来说毫无用处。这些技术价格不菲，但对某些人来说，它们物有所值。

人工智能性能
------

目前我只运行了两个模型，它们都使用了 llama.cpp，并针对各自的架构进行了优化。

对于一款需要相当多的 CPU 来跟上 GPU 速度的小型模型来说，GB10 的表现相当不错，推理速度几乎达到了 100 个 token/s，仅次于 M3 Ultra：

![戴尔 Pro Max 搭配 GB10 - AI llama 小号](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXoOUwiaeHTos9knBZXnPtMiaMGNvO5csvmVSvIibibTS7kjqX3TJO6lzXxg/640?wx_fmt=jpeg&from=appmsg)

但就快速处理而言（这对于您能多快看到 AI 模型的响应至关重要），GB10 芯片胜出，尽管它的价格不到 M3 Ultra 的一半。

对于一款体积庞大、密度极高的显卡 Llama 3.1 70B 来说，情况也类似，只不过在 Framework Desktop 测试中，它略逊于 AMD 的 Strix Halo：

![戴尔 Pro Max 搭配 GB10 - AI llama 大号](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXUEaB3QZ37KX6jvzWTPH0FIYKzS1hjtPribv1HjanjNMsOa4UwM0s51w/640?wx_fmt=jpeg&from=appmsg)

快速处理能力是这些设备的一大卖点。这也是Exo公司预告将DGX Spark作为Mac Studio集群的计算节点的原因。

你可以让 Spark 或这些戴尔电脑中的一台来处理它们最擅长的事情_——快速处理，而让 Mac Studio 来处理__它们_最擅长的事情——用于令牌生成的内存带宽。

总之，这只是两个简单的AI基准测试，我的ai-benchmarks代码库中关于戴尔Pro Max（配备GB10处理器）的测试还有更多内容。我正在进行更多测试，包括模型训练以及如何将两台这样的设备集成到一个小型迷你机架中，但这些内容要等到明年才能发布。

![戴尔 Pro Max 配备 GB10 迷你集群](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ8VyQTzrl49Iq8JQ7glpRXO89CTVcUdUlNGb1kme6wJqKYfxSibcjEsp4zdwCIRLkibDx8EhtSj14A/640?wx_fmt=jpeg&from=appmsg)

jeffgeerling.com