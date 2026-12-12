---
eid: 6fd907fd9ba6
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:B200
- core:GB200
- core:DGX
- core:NVLink
- storage:HBM
- storage:DDR5
- packaging:台积电
- packaging:先进封装
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLjDrCIo5h1OWvPY09q0PcmKNTnrcOVTc2PwuhsQ28ceI6CNqwJ4HkiapbfI9utBHDmuQiaEb9HV30g/0?wx_fmt=jpeg)

Nvidia 详细介绍了用于本地 AI 开发的微型 GB10 超级芯片——起价 2,999 美元，小巧并不意味着便宜
==========================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLjDrCIo5h1OWvPY09q0Pcmb7knUO4WQWKzYCTJwL7W6sMe6eeBfZj0ZqTXLbWFbQ7fMCfDb6VONw/640?wx_fmt=jpeg&from=appmsg)

早在 2023 年，Nvidia 的超级芯片架构就通过高速 NVLink 结构将 CPU 耦合到 GPU，从而引入了一种用于加速工作负载的新编程模型，这使得 PCIe 感觉非常缓慢。

唯一的问题是，除了数据中心或云之外，开发人员没有太多方法可以利用它。

Nvidia 的 Project Digits（后来更名为 DGX Spark）旨在通过将 Nvidia 超级芯片架构的微型版本 GB10 推向大众（或者至少是那些口袋里有 2,999 美元以上的开发者）来改变这种状况。

在本周的 Hot Chips 大会上，GB10 首席架构师 Andi Skende 对其架构进行了更深入的介绍。

GB10 采用台积电 3nm 制程工艺制造，由两块不同的计算芯片组成：一块由联发科设计的 CPU 芯片，以及一块由英伟达设计的 GPU 芯片。这两块芯片采用台积电的 2.5D 先进封装技术拼接在一起，并通过英伟达专有的 NVLink 芯片间互连技术连接，可提供 600GB/s 的双向带宽。

![以下是构成 GB10 的 IP 的细分。橙色部分由联发科开发，绿色部分由 Nvidia 开发。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLjDrCIo5h1OWvPY09q0PcmvJoCbC1W4Gh7D7C8pgzarGwUEVJU8PcJoA2ULW4lHc1x2Qr6JEibINA/640?wx_fmt=jpeg&from=appmsg "以下是构成 GB10 的 IP 的细分。橙色部分由联发科开发，绿色部分由 Nvidia 开发。")

以下是构成 GB10 的 IP 的细分。橙色部分由联发科开发，绿色部分由 Nvidia 开发。点击放大

CPU 芯片或 S-die 包含 20 个 Arm v9.2 核心，分布在两个大小相等的集群中，X925 和 Cortex A725 核心数量相同。这些计算集群由 32MB L3 缓存（每个集群 16MB）以及额外的 16MB L4 缓存提供支持，旨在平滑 GB10 计算引擎之间的通信。

遗憾的是，关于 GB10 的图形芯片（或称 G-die）的细节仍然相当少。Nvidia 告诉我们，该芯片在稀疏性条件下将提供约 1 petaFLOP 的峰值 FP4 性能，或约 31 teraFLOPS 的单精度计算（FP32）。

这使得 GB10 以及 Spark 的 AI 性能大致与 RTX 5070 相当，后者的建议零售价约为 550 美元。然而，浮点性能并不能说明全部问题。

首先，GB10 的能效要高得多。RTX 5070 的 TDP 为 250 瓦，而 GB10 的额定功率仅为 140 瓦。

GB10 还配备了 128GB 的 VRAM，而 5070 则只有 12GB。充足的 VRAM 容量对于 DGX Spark 所设计的工作负载至关重要，因为即使在 FP4 精度下，模型权重每十亿个参数仍然需要大约 500MB 的 VRAM。

与体型更大的同系列产品 GB200 和 GB300 不同，GB10 并未采用超高速 HBM。相反，由于功耗以及成本方面的限制，Nvidia 选择了主频相对较快的 9400MT/s 的 LPDDR5x 内存。

由于该内存与 CPU 芯片的 256 位内存总线相结合，GB10 可提供 273GB/s 到 301GB/s 之间的带宽。需要提醒的是，内存带宽是推理性能的一个关键指标——内存越快，芯片生成 token 的速度就越快。选择 LPDDR 表明，Nvidia 显然必须在内存容量和带宽之间做出妥协。 

话虽如此，DGX Spark 的设计目的远不止运行本地模型。Nvidia 将这款微型 AI 工作站定位为一个开发平台，用于原型设计和模型微调，以及本地推理。

正如我们之前所探讨的，即使使用低秩自适应和量化来最小化计算需求，微调仍然是一项计算和内存密集型任务。在这种情况下，计算和内存容量比带宽更重要。

据 Nvidia 称，Spark 的 128GB LPDDR5x 足以微调 700 亿个参数模型，并对多达 2000 亿个参数的模型进行推理。

如果您确实需要更多容量，GB10 可与带有一对 200GbE 端口的 ConnectX-7 NIC 配对，从而允许将工作负载分布在一对 DGX Sparks 上，从而有效地使其微调和推理能力翻倍。

或许更重要的是，由于 GB10 基于与其数据中心兄弟相同的技术，因此在小型化工作站上开发的工作负载不需要重构以进行生产部署。

theregister.com