---
eid: 602ef37b65ec
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:B200
- core:GB200
- optical:800G
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPMRiaichSdTt3yTJaricUoMYkWolxYSxRFb4icAibSqbEndM3ELf2OPYicSEnqVTsHk0xjuMQTibLueyWQ/0?wx_fmt=jpeg)

AMD准备推出128个GPU的机架式Instinct MI450X IF128以在2026年挑战英伟达的VR200 NVL144
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

AMD 的合资企业具有很大的复杂性和部署风险。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIPMRiaichSdTt3yTJaricUoMYslKTxd4jNib55VerBnvqncVTGIu8fY5x8nCRsxv7QqzRMvVloAks0tg/640?wx_fmt=png&from=appmsg)

（图片来源：AMD）

据SemiAnalysis报道，AMD 计划于 2026 年推出其首批两款机架式 Instinct 加速器，与 Nvidia 的 VR300 NVL144 竞争。这两款加速器分别名为 Instinct MI450X IF64 和 Instinct MI450X IF128，均专为 AI 部署而设计。如果它们取得成功，未来可能会改变 AI 硬件的格局。

虽然 AMD 的 Instinct MI300 系列 AI和 HPC GPU 在纸面上非常强大，但它们在性能可扩展性方面无法与Nvidia 的 GB200 NVL72机架规模解决方案竞争，因为它们的最大扩展世界规模是 8 个处理器。

但明年，情况将会发生变化，因为 AMD 计划发布其 Instinct MI450X IF64 和 Instinct MI450X IF128 解决方案，配备 64 和 128 个 GPU 包，以与 Nvidia 的 VR200 NVL144（配备 72 个 GPU 包）竞争。

理论上，AMD 的 MI450X IF128 可能比 Nvidia 的 VR200 NVL144 更具优势。然而，其复杂性和技术挑战可能会限制其初期的成功。

Instinct MI450X IF128 将是 AMD 首款使用 Infinity Fabric 技术（通过以太网扩展）跨两个机架支持多个 AI 处理器的系统。该机器将依靠 16 台 1U 服务器，运行一颗 AMD EPYC “Venice” CPU，并配备四块 Instinct MI450X GPU，每块 GPU 都配备独立的 LPDDR 内存池和一块 PCIe x4 SSD。128 块 GPU 中的每一块都将拥有超过 1.8 TB/s 的单向内部带宽，用于在同一扩展域内进行 GPU 间通信，从而实现比 AMD 迄今为止支持的规模更大的计算集群。

对于本地 GPU 组（例如 MI450X IF128 机器）之外的横向扩展通信，该系统将为每个 GPU 配备最多三块 800GbE Pensando 网卡。这为每个设备（通过 PCIe）提供了 2.4 Tb/s 的总出站网络带宽。此外，系统还提供辅助配置，允许每个 GPU 使用通过 PCIe 接口连接的两块 800GbE 网卡。但是，此版本将无法充分利用接口的全部带宽，因为 PCIe 5.0 链路不足以完全支持两块高速网卡。

与 Nvidia 的 GB200 系列系统使用嵌入组件的有源光缆连接机架不同，AMD 将采用更简单的无源铜线布线方法。这种策略可能有助于降低系统成本和功耗，但可能会受到信号完整性或电缆长度的限制。

此外，由于系统的复杂性，制造和部署可能会面临延迟或技术问题。为了应对这一风险，AMD 正在准备一个基于同一架构的较小版本，称为 MI450X IF64。该版本将限制在单个机架中，并使用简化的互连设计，从而有望实现更可预测的部署。

如果 AMD 成功实施该架构，它将提升其在 AI 计算市场（尤其是 AI 推理系统）的地位。不过，它能否挑战 Nvidia 仍有待观察。

tomshardware