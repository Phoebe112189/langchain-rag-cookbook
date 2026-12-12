---
eid: a5859caa588a3f52f95c4b9a501c4e2af8c269ce
research_type: T1
priority: 3
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
深度分析：Scale Up网络与高速SerDes芯片


提醒：已领读者请忽略！

数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取对应完整版。

之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。

**知识全解系列**

**存储系统基础知识全解（PDF）**

**存储系统基础知识全解（PPT版）**

服务器基础知识全解(PPT版)

服务器基础知识全解(PDF版)

SSD闪存技术基础知识全解（PPT版）

SSD闪存技术基础知识全解（PDF版）

数据中心网络基础知识全解（精编版）

（持续更新中...）


——————  正文开始  ——————


AI 芯片的互连技术大致分为两大阵营——自有协议和开放生态。在 Scale-up 领域，当前行业主流多采用闭环的自有协议方案，如业界发展最早和最成熟的英伟达 NVLink技术，可以将 GPU 和 GPU 互连，至多让 576 个 GPU 实现每秒 1.8TB 的通信；其他自有协议则包括谷歌 TPU 的 OCS+ICI 架构及 AWS 的 NeuronLink。而由 AMD、AWS、谷歌和思科等九家巨头宣布成立的 UALink 联盟则主张建立开放生态。

1\. Scale-up 全视角：英伟达一骑绝尘，UALink 联盟发起挑战

单从纸面性能来看，英伟达NVLink所能实现的Scale-up互连能力一骑绝尘。GB200所依赖的 NVLink5.0 技术能够实现 1.8TB/s 的互连速度，而其他厂商的 Scale-up 互连大多以PCIe协议为基础，目前PCIe5.0技术单通道双向速率为8GB/s，16通道可达128GB/s，远远低于 NVLink 同代技术。从技术节奏来看，挑战英伟达 NVLink 的难度较大。UALink初代 V1.0 标准已于 25Q1 发布，NVLink1.0 早在 2016 年已应用于 Pascal 架构 GPU。


2\. NVLink 和 NVSwitch 如何理解？

NVLink 可以认为是一个网线，具有物理结构，其采用分层协议设计，分为物理层（Physical Layer，PL）、数据链路层（Data Link Layer，DL）和事务层（Transaction  Layer，TL），该设计有助于 NVLink 各模块专注于特定的数据处理任务，提高传输的可靠性。物理层前有 PHY 接口，物理层能将接收到的数据传递给数据链路层；数据链路层主要负责在连接上可靠地传输数据包，并负责将数据发送给事务层；事务层处理同步、连接流控、虚拟通道，可以将多个连接聚合在一起，以在处理器之间提供非常大的通信带宽。SerDes 是 NVLink 物理层的底层技术支撑，主要用于高速通信中。SerDes 由串行器和解串器组成，串行器负责将并行数据转换为串行数据，并行器则反之。

NVSwitch 是独立的类似于交换机的芯片（ASIC 芯片），内含大量 NVLink 物理链路，允许更高效的 GPU 间通信。NVSwitch 可连接多个 NVLink，在单节点内和节点间实现多对多的 GPU 通信。目前最新的 NVSwitch 4 总交换容量为 28.8Tb/s，支持 72 个NVLink5.0 端口，每个端口速率为 2\*200G=400G，总计 144 对 SerDes。 据 IT 之家转引的台媒经济日报消息，鸿海科技集团独占了 GB200 的 NVSwitch 订单。


3. 英伟达如何实现卡间互连？

英伟达 GPU 中 NVLink 和 PCIe 同时存在（从 Pascal 架构起），GPU 互连采用NVLink，GPU 与 CPU 互连采用 PCIe。NVLink 提供 GPU 同 GPU 之间与 CPU 同 GPU之间的连接，但目前 GPU 和 CPU 的互连都是通过 PCIe，GPU 先连接到 PCIe Switch，再连接到 CPU。我们认为目前英伟达 GPU 连 CPU 尚未采用 NVLink 主要是因为其他CPU 厂商（例如 AMD、Intel 等）无法直接支持 NVLink，随着英伟达自身推出的 Grace  CPU 不断发展，未来可能可直接用 NVLink 连接 CPU，但考虑到仍旧会对接其他厂商的CPU，英伟达依旧会保留 PCIe 接口。


英伟达 SXM 版方案适用于搭建高性能计算集群，PCIe 版适用于小型服务器及轻量工作负载的环境，二者算力相同但互连带宽有差距。SXM 版（Smart Modular Expansion）是英伟达专为实现 GPU 间超高速互连而研发的一种高带宽插座式解决方案，GPU 用NVLink 和 NVSwitch 互连，无需依赖 PCIe 进行通信，但 GPU 到 CPU 间仍是采用 PCIe；PCIe 版 GPU 互连相较 SXM 受限，两个相邻 GPU 仅可通过 NVLink 桥接器连接，不能直接实现多个 GPU 直接互连。


Grace Hopper 超级芯片引入 NVLink-C2C，可不通过 PCIe 直接访问 CPU。NVLink C2C是一种板级互连技术，跟NVLink4.0同随Hopper架构推出，互连带宽都为900GB/s，但 NVLink-C2C 能够在单个封装中将两个处理器连接成一块超级芯片。NVLink-C2C 随Hopper 架构推出，用于先进封装中，目前主要应用在 GPU 和 CPU 间的互连，在 GH200中 NVLink-C2C 将 Hopper GPU 和 Grace CPU 连接在一起，为加速 AI 和 HPC 应用提供CPU+GPU 相结合的一致内存模型，GPU 可以直接借助 NVLink 和 NVSwitch 访问本地CPU 或同层级 CPU/GPU 的内存。


英伟达 GB200 由两颗 B200 GPU 和一颗 Grace CPU 构成，我们可具体看 GB200超级芯片如何互连：B200 北向有基于 200G SerDes 的 1.8TB/s NVLink 5.0 链路，整个GB200 一共包含 72 对 200G SerDes。B200 南向包含 NVLink-C2C 接口和 2 个 PCIe 接口。其中 PCIe 6 速率为 256GB/s，可以与 CX8 网卡对接，连 800G InfiniBand 接口；也可以降速成 128GB/s 与 CX7 网卡对接，连 400G InfiniBand 接口。从 GB200 超级芯片的接口上可以看出，NVLink、InfiniBand、Ethernet 三种网络的容量配比为 NVLink 网络14.4Tb/s，800G InfiniBand 网络 1.6Tb/s，Ethernet 网络 400Gb/s，三种网络的端口带宽之比为 NVLink: InfiniBand: Ethernet=36:4:1。


服务器拆解，以 GB200 NVL72 为例：整机包含 18 块计算单板，9 块交换单板，按10 块计算单板+9 块交换单板+8 块计算单板的方式从上到下排列。每块计算单板中包含2 颗 GB200 超级芯片（4 颗 B200）。因此，整个服务器包含的 B200/Grace CPU 数量分别为 72/36 颗。每颗 B200 出 7.2Tbps NVLink 5.0 链路，计算单板的 NVLink 5.0 总带宽为 28.8Tb/s。18 块计算单板的 NVLink 5.0 链路通过背板线缆连接到 9 块 NVSwitch 交换板上，完成计算芯片的互联。计算单板中的 B200 芯片通过 PCIe 6 接口连接 4 张 CX-8 智能网卡，连 4\*800G InfiniBand 接口。另外，Grace CPU 通过 PCIe 6 接口连接 Bluefield-3 DPU 芯片，连 400GE 或者 2\*200GE 以太网接口。


在 GB200 之后，英伟达下一代 Rubin 架构在卡间互连上延续了 NVLink+NVSwitch的思路，并进一步通过 I/O 芯片的独立化来优化互连效率。Rubin 单颗 GPU 由两枚 3nm工艺的 Reticle 级计算芯片与两枚 I/O 芯片构成，I/O 芯片集成了所有高速接口，包括PCIe、NVLink 以及 NVLink-C2C，从而释放出 20-30%的核心面积用于增加 SM 和 Tensor  Core。Rubin 支持第六代 NVLink，单向速率翻倍至 3.6TB/s，这得益于通道数加倍，依旧基于 224G SerDes 物理层。背板互连采用加倍线缆的铜质 Backplane 方案，NVSwitch芯片的总带宽也实现翻倍。在系统层面，Rubin 仍然采用 Oberon 架构机柜，单柜命名为VR200 NVL144，包含 72 个 GPU 封装（共 144 枚计算芯片），并与继 Grace 之后的 Vera CPU 搭配，形成 CPU-GPU 深度绑定的互连体系。


若进一步观察 Rubin Ultra 方案，其在卡间互连与存储带宽上的设计更为激进。单封装内采用“四核GPU+双I/O”的大规模布局，通过双中介层分割实现近似“8倍Reticle”的超大封装规模。每颗 Rubin Ultra 支持多达 16 堆 HBM4E，容量高达 1TB（16×16 层×32Gb 存储芯片），带宽达 13TB/s。在互连方式上，中间的两颗 GPU 芯片通过独立的直连接口芯片互通，外侧 GPU 芯片则通过基板实现通信，形成分层化互连架构。这种设计不仅考验超大 ABF 基板的封装极限（超越 JEDEC 120mm 规格），同时也进一步提升了跨卡间的带宽一致性。在机柜架构层面，Rubin Ultra 将引入新的 Kyber 互连架构，意在进一步扩展大规模 GPU 集群的网络拓扑灵活性。

4. 如何实现 AI 芯片 Scale-up 链路的国产替代？

Scale-up 域内互连技术的替代上，NVLink 远超其他国内外厂商的某某 Link 技术，不论是海外第二梯队公司，抑或国产公司，直接实现对 NVLink 的替代是有巨大难度的。

我们认为，一方面，可以密切关注 UALink 开放生态的构建，或为国产 AI 芯片提供新的机遇；另一方面，若要实现完全的自主可控，可重点关注底层高速 SerDes IP 的国产替代进程。

在 AI 需求提升的背景下，SerDes 技术向 224G 升级的趋势加速确立。LightCounting预测首批 224G SerDes 将在 2026 年迎来部署上量，早期应用范围包括重定时器和变速器、交换机、AI 扩展、光模块、I/O 芯片和 FPGA，成熟应用后有望延伸至更多数据需求领域。


当前的高速 SerDes 研发仍然由海外厂商主导。海外领先 SerDes IP 厂商包括两类：（1）第三方 SerDes 供应商：授权 SerDes IP 给芯片商使用并收取专利授权费，全球领先的第三方 SerDes 厂商包括 Cadence、Alphawave 等。（2）自研厂商：博通、Marvell、英特尔等厂商根据自身需求或帮下游客户设计 SerDes IP，定制化属性较强。以上海外SerDes 供应商均已具备 224G SerDes 能力。放眼国内，能跟上高速 SerDes 芯片开发的队伍屈指可数，国内高速 SerDes 领域的市场格局仍未成型，主要玩家包括芯动科技、晟联科、集益威、芯耀辉等，最高能达到 112G 速率。在 AI 芯片 Scale-up 方面的国产化进程上，高速 SerDes 芯片也应当给予足够的重视。


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
