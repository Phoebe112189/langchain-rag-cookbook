---
eid: c46afe5b6779
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgQsyHlLanFEZyjMichCVeeOSMCUWYicmR7q4g2hSq4zqj08ia8LBEH4kew/0?wx_fmt=jpeg)

更好的人工智能只是时间问题：新型 MEMS 时钟旨在通过减少空闲计算时间来提高效率
=========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![尺子旁边的两个小矩形的特写照片，显示矩形的长度为 0.5 厘米。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKnRlStyE1mzoKALZJ1OsqgewRT78Z2QRUI93KDp68IQYty8nT8Tyleu7C0xwuJ7E6Bp4qVicDXkRA/640?wx_fmt=jpeg&from=appmsg)

SiTime 基于 MEMS 的计时设备有望通过改善计算机组件之间的计时来加速人工智能。商业新闻

  

  

AI 正在改变数据中心的一切：新的 AI 专用芯片、新的冷却技术和新的存储驱动器。现在，甚至计时方法也开始发生变化， SiTime宣布该公司已经开发出一种针对 AI 工作负载优化的新时钟。

该公司表示，这一进展将显著节省能源，降低 AI 训练和推理的成本。SiTime 通过使用微机电系统( MEMS ) 替代传统石英晶体作为核心计时组件，实现了这些节省。

计算机的几乎每个部分都有某种时钟。CPU、GPU、网络接口卡、交换机，有时甚至是主动互连都包含自己的计时组件。对于更传统的计算工作负载，这些时钟通常分为两类：快速、精确计时的时钟或跨多个 GPU（或 CPU）同步良好的时钟，More Than Moore 首席分析师、SiTime 员工Ian Cutress表示。

“人工智能的问题在于它需要同时做这两件事，”Cutress 说。“你希望你的芯片运行得尽可能快，但你也希望在 100,000 个芯片之间保持同步。”

SiTime 的 Super-TCXO 时钟将超稳定和同步良好的时钟功能整合到一个设备中，提供的同步性是同类石英时钟的 3 倍组件的带宽为每秒 800 千兆位，芯片尺寸仅为其四分之一。

更好的时机可以节省能源

人工智能是一种数据密集型的机器。然而，昂贵且耗电的 GPU 却有高达57% 的时间处于闲置状态，等待下一批数据。如果能够更快地提供数据，GPU 的使用量就可以更小，效率更高。

SiTime 营销执行副总裁Piyush Sevalia表示：“你需要更快的带宽。因为你需要更快的带宽，所以你需要更好的时间安排。”

此外，Cutress 表示，如果 GPU 在等待更多数据加载时可以进入休眠模式，则可以节省大量电量。这也需要更精确的计时，以便睡眠-唤醒周期能够足够快地发生以跟上数据流。

对于人工智能来说，时钟不仅需要更精确，而且还需要在多个 GPU 之间完美同步。大型人工智能模型将其任务分摊到多个 GPU 上，每个 GPU 执行一小部分计算。然后，将它们的结果拼接在一起。如果一个GPU落后于其他 GPU，则整个计算将不得不等待该节点。换句话说，计算速度仅与最薄弱的环节一样快。所有 GPU 在等待时都保持开启状态，因此任何此类延迟都会导致能量损失。

MEMS 时代的高峰

计时必须精确、同步良好且稳健——任何机械振动或温度波动都必须得到补偿，以确保它们不会影响计算。SiTime 的 Super-TCXO 旨在将这三个要求结合在一个设备中。

Sevalia 表示，使用 MEMS 振荡器而非传统石英振荡器可以实现这种组合。石英振荡器利用精密加工的石英晶体的振动——类似于音叉。相比之下，MEMS 振荡器是制造出来的，而不是加工出来的，目的是在特定频率下产生共振。MEMS 设备可以更小，这使得它们对机械应变不那么敏感。它们也可以更精确。

HotTech Vision & Analysis总裁兼首席分析师Dave Altavilla表示：“自从计算诞生以来，晶体振荡器就一直存在。”他也与 SiTime 合作。“自诞生以来，我们已经大大改进了这项技术。但 MEMS 又向前迈进了一步，超越了晶体的能力。所以我认为，这项新技术正在取代市场上的旧方法。”

SiTime 基于 MEMS 的解决方案已经取得一些成功——Nvidia 的 Spectrum-X Switch 硅片已经包含 SiTime 设备。

Sevalia 表示，他预计对基于 MEMS 的计时设备的需求将持续下去。该公司已经在计划更高带宽的设备，他们希望他们的创新能够带来更多的能源节约。“就我们能带来多少能源效率而言，我们现在还只是触及了皮毛，”Sevalia 说。

Dina Genkina