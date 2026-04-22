---
eid: 8a17b11c0f03
is_stale: false
matched_chains:
- core:H100
- core:A100
- core:DGX
- storage:澜起科技
- packaging:CoWoS
- asic:博通
priority: 8
publish_date: '2025-08-04'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401kMANQ2K0Wjv03W0yR0R1Ewzc7B45FfMscPMvaclJics1pmrrPicSia9qw/0?wx_fmt=jpeg)

聊一聊数据中心的Retimer和Redriver
========================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

在我们之前的一篇文章中，讲过数据中心中的高速铜缆可以分为无源铜缆（DAC） 、 有源铜缆（ACC） 与有源线缆（AEC） 三大类， 其中 AEC 通过在线缆两端加入 Retimer 芯片实现对信号的放大和再生， 相比传统的无源直连铜缆 DAC 的传输距离更长， 同时大幅优化了信号质量。
===============================================================================================================================================

AEC 领域既有以太网 Retimer， 也有 PCIe Retimer， 目前的应用是以太网 Retimer 为主。 相比以太网 Retimer， PCIe Retimer 带宽相对较低， 但时延相对较小，在推理服务器上具备一定优势。

这篇文章我们以PCIe retimer为例来讲一下Retimer和Redriver的区别。

星球中更新了不同机构给的CoWoS的产能预测，有兴趣的朋友可以到星球查看。

PCIe retimer
------------

PCIe Retimer的典型应用场景：

![image-20250804181525494](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE4011bdLz3UjyErvIIvS9BHXjmPDw1otmRz3SHF7ia0hMyGWq5ibk0wXEo0w/640?wx_fmt=png&from=appmsg)

  

随着数据量的爆发式增长以及数据处理需求的不断攀升，PCIe技术在计算机系统和数据中心等领域的重要性愈发凸显。从最初版本问世至今，PCIe 的传输速率持续飙升，已历经多次重大升级。随着时间的发展，PCIe 已经成为现代计算平台的标准，从最初的  1.0  版本发展到了如今的 6.0 版本。

PCIe  1.0：提供 2.5 GTps 的单向带宽，每个通道的最大传输速率为 250 MB/s。

PCIe  2.0：带宽翻倍至 5.0 GTps，每个通道的最大传输速率为 500 MB/s。

PCIe  3.0：再次翻倍至 8.0 GTps，每个通道的最大传输速率为 1 GB/s，同时  提高了编码效率，从 8b/10b 编码改为 128b/130b 编码。

PCIe  4.0：带宽达到 16.0 GTps，每个通道的最大传输速率为 2 GB/s。  PCIe  5.0：最新版本，带宽为 32.0 GTps，每个通道的最大传输速率为 4 GB/s。

PCIe  6.0：带宽达到 64.0  GTps，每个通道的最大传输速率为 8 GB/s，引入  了 PAM4 调制技术，进一步提高传输效率。

预计 PCIe7.0 将于 2025 年推出，其单通道速度可能达到 128GT/s  。

![image-20250804144516343](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401vAib3IF25BBUMstianRKQlX9FIM0T4qTicqhF8thPD6ZTUam24hbVOcVA/640?wx_fmt=png&from=appmsg)

  

但PCIe传输速率的提升也带来了严峻挑战，信号完整性问题愈发棘手，尤其是在长距离传输和复杂拓扑结构中，信号衰减、失真和抖动等现象严重影响了数据的可靠传输。

在应对这些挑战的过程中，Retimer 和 Redriver 技术应运而生，它们成为改善 PCIe 信号完整性、延长信号传输距离的关键手段。

### Retimer vs Redriver

关于Retimer和Redriver的对比，AsteraLabs的官网上就有一篇分析写的比较好，这一章节的内容也是参考的这个分析。

https://www.asteralabs.com/pci-express-retimers-vs-redrivers-an-eye-popping-difference/

Redriver是一种以模拟信号处理为主的传输距离扩展设备，其设计目的是增强信号的高频部分，以抵消由互连组件引起的频率相关衰减。Redriver的数据路径通常包括连续时间线性均衡器（CTLE）、宽带增益级和线性驱动器。此外，Redriver通常具备输入信号丢失阈值检测和输出接收器（Rx）检测功能。

![image-20250804144902562](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE4014nKuVOiahuakzvGwiac0KUItY8ibwKzmvoaGvpe9YlaCXhYyG15nLoPgg/640?wx_fmt=png&from=appmsg)

  

Retimer是一种混合信号的模拟 / 数字设备，它具备协议感知能力，能够完全恢复数据、提取嵌入的时钟，并利用干净的时钟重新传输数据的新副本。除了包含Redriver中也有的连续时间线性均衡器（CTLE）和宽带增益级之外，Retimer还内置有时钟和数据恢复（CDR）电路、判决反馈均衡器（DFE）以及发射（Tx）有限脉冲响应（FIR）驱动器。有限状态机（FSM）和 / 或微控制器通常负责管理连续时间线性均衡器、宽带增益、判决反馈均衡器和有限脉冲响应驱动器的自动适配，并实现 PCIe 链路训练和状态状态机（LTSSM）。

![image-20250804145216845](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401MfEvYGTtqmspBGMTOktjDTicJ7iampTQjVv5obHiaW5el7SUTna2fgUJw/640?wx_fmt=png&from=appmsg)

  

对于上面这些解释，可能还是很多读者不好理解。简单来讲，Redriver就是单纯的放大，pcie信号经过一段距离的传输后，由于传输路径上损耗，信号变小了，经过一个放大器后，把信号放大。但很明显这种方案有个问题就是，放大器不仅仅会放大信号，信号中的噪声也会随之放大。

而Retimer相当于是把原始信号中的数据先提取出来，再重新产生这个信号，相当于是仅仅对有效信号进行复制、放大，这样输出的信号质量肯定是要比纯放大的信号要好，所以下面的眼图对比也很直观：

 ![image-20250804151526550](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401hgEhVxic2KCSmz5JylFJgk1H5SEZhp1gibxaw73mBEUWpia5J9bibibibFmA/640?wx_fmt=png&from=appmsg)

PCIe 4.0 规范中正式定义了 “retimer”、“redriver”以及总称 “repeater”（中继器）这几个术语，它们都属于扩展设备或组件，其用途是延长链路的物理长度。这些定义如下：

中继器（repeater）：扩展设备的一个不精确术语 （这个术语会造成混淆…… 请不要使用）

Redriver：一种不具备协议感知能力、对软件透明的扩展设备

Retimer：一种具备物理层协议感知能力、对软件透明的扩展设备，它能形成两个独立的电气链路段

### Retimer与Redriver的使用场景

当通道的长度超过 PCIe 规范允许的范围时，就需要用到传输距离扩展设备。该规范从两个方面定义了最大通道长度：一是以奈奎斯特频率下的插入损耗为依据；二是基于在假设链路伙伴发射器为最差情况时，参考接收器对数据进行充分均衡和恢复的能力。在 PCIe 4.0 及更高速度下，以下情况需要使用传输距离扩展设备：

*   多连接器拓扑结构
    
*   有线拓扑结构
    
*   基板通道长度超过 9.5 英寸的单连接器附加卡（AIC）拓扑结构
    

下图展示了一个双连接器 “转接卡” 拓扑结构的示例，这种结构通常会超过 PCIe 4.0 的 28 dB 损耗预算。Redriver或Retimer能够实现根复合体与端点之间可靠、无差错的通信。但如何选择适合这项工作的设备呢？这就需要更多地了解它们在功能上的根本差异。

![image-20250804152802368](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401h9NUibejOJ4BLD5OnpDAdtSMABgCAbN2IQLlnhUHbpILHC6twjcgkibg/640?wx_fmt=png&from=appmsg)

  

### Retimer与Redriver的能力对比

两者之间存在诸多区别，这些区别对于所有 PCIe 传输距离扩展设备而言都是普遍存在的。例如：

**Retimer会主动参与 PCIe 协议的运作，而Redriver则不会。**

PCIe 基础规范详细规定了Retimer在检测、恢复、L0 等阶段如何以及在多大程度上参与协议。要实现到 L0 和 L1 链路状态的均衡，需要Retimer提供增值功能（如握手、超时控制、位操作等）。Redriver对协议毫无察觉，也不参与其中。如果链路第一次就能可靠工作，那自然很好！但要是链路出现任何形式的不稳定，就很难确定问题出在Redriver之前还是之后的物理环节，因为Redriver在链路形成过程中所扮演的角色并未明确界定，其链路伙伴也并不知晓。

**Retimer会重置抖动和插入损耗预算，而Redriver则不会。**

Retimer的时钟和数据恢复（CDR）电路会完全恢复数据流，并利用干净的时钟重新传输。从数据的新副本开始传输，能够将通道长度延长至原始规范的两倍。没有时钟和数据恢复电路的话，Redriver最多只能减弱（而非重置）由码间干扰（ISI）引起的与数据相关的抖动（DDJ）。Redriver无法减弱不相关抖动或随机抖动（RJ）。实际上，由于Redriver自身器件的热噪声，它总会以均方根（RMS）的方式增加随机抖动。

**Retimer配备有判决反馈均衡器（DFE），而Redriver则没有。**

判决反馈均衡器用于补偿由电路板过孔、连接器以及封装插座 - 电路板接口中的阻抗不连续性所导致的通道响应反射。判决反馈均衡器的一大优势是不受串扰影响。即便存在串扰，判决反馈均衡器也能很好地进行均衡，而且一旦Retimer的时钟和数据恢复电路对数据进行采样后，串扰就会被永久消除。Redriver使用连续时间线性均衡器（CTLE），这种均衡器会同时放大信号和噪声。串扰不会被Redriver消除，甚至都不会被减弱，事实上，它还会被放大。

**Retimer会自动调整其接收和发送均衡器，以匹配通道特性和链路伙伴的需求，而Redriver则不会。**

Retimer会检测接收到的信号，并调整连续时间线性均衡器和判决反馈均衡器，以将自身的误码率（BER）降至最低。同样，Retimer的发射器会根据 PCIe 均衡协议调整其去加重和预冲均衡，以将链路伙伴的误码率降至最低。相反，Redriver采用静态均衡器设置。最佳设置（系统中的每个通道可能都不同）通常是在经过对输入 / 输出缓冲器信息规范（IBIS）算法建模接口（AMI）的详尽仿真以及实验室测试后，煞费苦心地挑选出来的 —— 这个过程被形象地称为 “调优”。

**Retimer具备内置功能，可帮助诊断链路问题（包括电气和协议方面），而Redriver则没有。**

Retimer拥有用于评估电气性能（内部眼图监视器、模式发生器、模式检查器）和协议性能（链路状态历史监视器、超时调整）的工具。Redriver无法提供此类诊断功能，因为它们既不了解协议，也不知道正在传输的实际数据。Redriver根本不清楚链路处于何种状态。

**Retimer会校正 lane 间偏移，而Redriver则不会。**

PCIe 对电路板上 lane 之间的物理偏移有严格要求（PCIe 4.0 为 1.6 纳秒），这种偏移通常是由通道布线长度不匹配引起的。Retimer需要补偿并重置任何 lane 间偏移，有效地将规范预算增加一倍。Redriver无法补偿 lane 间偏移，更糟糕的是，根据Redriver封装在所有 lane 上的对称性情况，它们可能会加剧这种偏移。

**Retimer可以放置在两个符合 PCIe 标准的通道之间的任何位置，而Redriver则不能。**

根据定义，Retimer能将 PCIe 通道的总传输距离延长至规范的两倍。然而，Redriver的传输距离延长效果取决于它在通道中的放置位置 —— Redriver之前的损耗与之后的损耗各占多少。Redriver的具体放置位置必须通过 IBIS - AMI 仿真和实验仔细确定。如果离根复合体发射器太近，Redriver的连续时间线性均衡器会进入非线性工作状态，效果会大打折扣。如果离发射器太远，Redriver的器件噪声可能会显著降低数据信号的信噪比（SNR）。不过，Redriver也并非一无是处。与Retimer相比，它们的功耗更低，输入到输出的延迟也更短。但如果链路根本无法形成，或者误码率过高，那么这些优势也就无关紧要了！

属性

重定时器（Retimer）

重驱动器（Redriver）

PCIe 协议参与情况

感知协议

不感知协议

抖动降低

重置整个抖动预算（数据相关抖动、随机抖动等）

衰减数据相关抖动；放大随机抖动

均衡能力

连续时间线性均衡器、判决反馈均衡器、发射端有限脉冲响应均衡器

连续时间线性均衡器

自适应能力

连续时间线性均衡器、判决反馈均衡器和发射端有限脉冲响应均衡器可自动适配通道

需基于仿真 / 实验手动选择连续时间线性均衡器设置

诊断能力

具备接收机裕量测试、眼图、眼宽 / 眼高测量、链路状态调试信息等功能

基本无诊断功能

通道间偏斜补偿能力

重置整个偏斜预算

不重置偏斜预算；可能增加总偏斜

放置位置

只要输入和输出侧有符合 PCIe 标准的通道，可置于任意位置

不能离源发射器太近，也不能太远

在封闭系统中的使用

推荐使用； PCIe 基础规范认可的使用场景

强烈不建议使用；经大量仿真和测试后自行使用需自担风险

在开放系统中的使用

推荐使用； PCIe 基础规范认可的使用场景

不推荐 / 不建议使用

下面这个图是澜起的一个板卡，图中标出了PCIe 5.0 Retimer芯片的位置：

![image-20250804180537723](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401PjgibHJuxz4SFAuYpgCC3AItHBq3AZHCwTucEXKJm9ZbhrdmiczFPicBg/640?wx_fmt=png&from=appmsg)

  

Reimer的市场规模
-----------

在服务器中，CPU和GPU之间，通过PCIe协议连接，PCIe Retimer在PCB板子上；GPU的Scale up网络，用PCIe铜缆连接，PCIe Retimer在铜缆两端；CPU和交换机之间，用以太网连接，以太网的Retimer在铜缆两端；GPU的Scale out网络，用以太网铜缆连接，以太网的Retimer在铜缆两端。

根据广发证券的一个分析， 参照Astera Labs官网的配置图，总结出：在DGX A100 8卡服务器中，GPU和Retimer比例为1:1；在DGX H100 8卡服务器中，GPU和Retimer比例为1:2；在AWS trn2 64卡服务器中，GPU和Retimer比例为1:3

![image-20250804182554680](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401FjHpqukedRVFlfsicEQfm9280STERicnbyHftiaTwYhG2Jvl2z3mE8SxQ/640?wx_fmt=png&from=appmsg)

  

价格方面，广发参考Astera Labs价格，预估PCIe 5.0 Retimer的X8和X16通道单价分别约36美金和54美金；数量方面，分别按照不同的卡数对PCIe Retimer芯片市场空间进行测算

![image-20250804182636439](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE4018N4bFEMyfGfjBfxWicMtGibGtM0yzy9prUtibtMydxTzPjELXtRyWicKZQ/640?wx_fmt=png&from=appmsg)

  

![image-20250804182657049](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicib9ac4XdUyRwbleaVHE401JWsDmgFNOvoIS1PaHPDLeGOO2pElopTr2U4KVsJl3BSXcQpENLjpSQ/640?wx_fmt=png&from=appmsg)

  

目前PCIe Retimer市场主要玩家为Astera Labs、澜起科技、谱瑞、TI等。AsteraLabs是全球最先推出并量产PCIe5.0 Retimer芯片的厂家，占据PCIe 4.0和5.0的大部分份额。谱瑞占据一定PCIe4.0Retimer市场份额，PCIe5.0 x16 Retimer也已发布。此外，通信芯片龙头厂商博通也于2024年3月推出了首个PCIe 5.0/6.0的Retimer芯片方案，Vantage 5和Vantage 6。这两大方案均基于5nm先进工艺打造，同时分别支持CXL 2.0和CXL 3.1。

澜起是目前大陆唯一能量产PCIe Retimer芯片的供应商，已推出PCIe 6.0 Retimer芯片。澜起科技是全球领先的PCIe 5.0 Retimer芯片供应商之一，自研IP带来了良好的整合性，公司产品在时延、信道适应能力方面具有一定的优势。根据澜起科技财报，自2023年1月澜起科技PCIe5.0/CXL2.0Retimer芯片实现量产以来，公司一直积极推动该产品的客户导入、测试验证工作，2024年PCIe Retimer芯片出货量快速增长，24Q1出货约15万颗，24Q2出货约30万颗，24Q3出货约60万颗。根据澜起科技官网，2025年1月，澜起科技宣布推出其最新研发的PCIe® 6.x/CXL® 3.x Retimer芯片M88RT61632，并已向客户成功送样，旨在为人工智能和云计算等应用场景提供性能更卓越的PCIe互连解决方案。目前公司已启动PCIe 7.0 Retimer芯片的研发。

  

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8zlowGKicyUQnhwtrAoiaiblYPM0wibeFLeFt8Bg5UGcoD6gtY6FndJ574vpZ2XSDWicxzLqMSAWL9S1w/640?wx_fmt=png&from=appmsg&randomid=xnedp6rj&watermark=1&tp=webp&wxfrom=5&wx_lazy=1)