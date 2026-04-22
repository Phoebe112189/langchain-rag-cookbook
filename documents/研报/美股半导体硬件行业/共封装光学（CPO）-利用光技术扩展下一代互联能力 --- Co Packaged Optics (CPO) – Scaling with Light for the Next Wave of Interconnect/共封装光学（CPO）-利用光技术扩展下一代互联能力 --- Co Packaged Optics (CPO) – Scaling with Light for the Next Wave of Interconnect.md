# Co-Packaged Optics (CPO) Book – Scaling with Light for the Next Wave of Interconnect

# 共封装光学（CPO）手册：用光连接下一波互联浪潮

Scale-out and Scale-up CPO, CPO TCO and Power Budgets, DSP Transceivers vs LPO vs NPO vs CPO, TSMC COUPE, MZM vs MRM vs EAM Modulator Deep Dive, CPO Focused companies and CPO Supply Chain

横向扩展与纵向扩展CPO、CPO总拥有成本与功耗预算、DSP收发器对比LPO/NPO/CPO、台积电COUPE平台、MZM与MRM及EAM调制器深度解析、CPO领域重点企业与产业链

DYLAN PATEL, DANIEL NISHBALL, MYRON XIE, AND 3 OTHERS

DYLAN PATEL, DANIEL NISHBALL, MYRON XIE 等 3 人

JAN 02, 2026 2026年1月2日 ·PAID ·付费内容

![](images/c4ee0bd5490f5237e83617cc14eb451fd38653579c18a41a2b8c2e77ee402d08.jpg)

![](images/d6147eedeb234dd21dfe7600bc4924020e4e5bbe492252b9c8d46ba3a7175be3.jpg)

![](images/cea32516f9a975496507b8564f8f5dd396e6e2dd7344e22ec608eea819745ec5.jpg)

![](images/f0095376bc73fd632806bd934d4e6db9901990cf667cb97a646d0a20c2b49aec.jpg)

Co-Packaged Optics (CPO) has long promised to transform datacenter connectivity, but it has taken a long time for the technology to come to market, with tangible deployment-ready products only arriving in 2025. In the meantime, pluggable transceivers have kept pace with networking requirements and remain the default path thanks to their relative cost-effectiveness, familiarity in deployment, and standards-based interoperability.

共封装光学（CPO）技术长期以来一直被视为数据中心连接领域的变革者，但其市场化的进程却颇为漫长，直至2025年才出现真正具备部署条件的产品。在此期间，可插拔光模块凭借其相对成本效益、部署便捷性以及基于标准的互操作性，持续满足网络需求，并保持着主流技术路线的地位。

However the heavy networking demands that come with AI workloads mean that this time is different. The AI networking bandwidth roadmap is such that interconnect speed, range, density and reliability requirements, will soon outpace what transceivers can provide. CPO will provide some benefit and bring more options to scale-out networking, but it will be central to scale-up networking. CPO will be the main driver

of bandwidth increases in scale-up networking for the latter part of this decade and beyond.

然而，AI工作负载带来的巨大网络需求意味着此次情况已不同以往。AI网络带宽的发展路径表明，互连速度、传输距离、密度及可靠性要求将很快超越可插拔光模块的承载能力。CPO技术将为横向扩展网络带来一定优势并提供更多选择，但更将成为纵向扩展网络的核心驱动力。在本十年后期乃至更远的未来，CPO将成为纵向扩展网络带宽增长的主要推动力量。

Today's copper-based scale-up solutions, such as NVLink, provide tremendous bandwidth of 7.2 Tbit/s per GPU – soon to be 14.4 Tbit/s per GPU in the Rubin generation, yet copper-based links are limited in range to two meters at most, meaning the scale-up domain world size is limited to one or two racks at most. It is also increasingly difficult to scale bandwidth over copper. In Rubin, Nvidia will deliver another doubling of bandwidth per copper lane through bi-directional SerDes, but doubling bandwidth on copper by developing ever-faster SerDes is a highly challenging vector of scaling that is a slow grind. CPO can deliver the same or better bandwidth density and can provide additional vectors for scaling bandwidth, all while enabling larger scale-up domains.

如今的铜基横向扩展方案，如NVLink，能为每个GPU提供高达7.2Tbit/s的惊人带宽——鲁宾世代更将提升至每GPU14.4Tbit/s，但铜缆连接的最大传输距离受限于两米以内，这意味着横向扩展域的规模最多只能覆盖一到两个机架。此外，通过铜缆提升带宽也愈发困难。在鲁宾架构中，英伟达将通过双向SerDes实现铜通道带宽再翻倍，但依靠开发更快速的SerDes来倍增铜缆带宽，是一条极具挑战且进展缓慢的技术路径。而CPO技术不仅能提供同等甚至更优的带宽密度，还能开辟额外的带宽扩展维度，同时实现更大规模的横向扩展域。

A starting point for understanding the impetus for CPO is to consider the many inefficiencies and trade-offs when using a transceiver for optical communication. Transceivers can be used to achieve greater link range, but the cage on the front panel of a networking switch or compute tray that transceivers plug into is typically situated 15-30cm from an XPU or switch ASIC. This means that signals must first be transmitted electrically using an LR SerDes over that 15-30cm distance, with the electrical signal recovered and conditioned by a Digital Signal Processor (DSP) within the transceiver before being converted into an optical signal. With CPO, optical engines are instead placed next to XPUs or Switch ASICs, meaning that the DSP can

be eliminated and that lower power SerDes can be used to move data from the XPU to the Optical Engine. This can reduce energy required to transmit data by more than  $50\%$  when compared to DSP Transceivers - with many aspiring to reduce energy requirements per bit by as much as  $80\%$ .

理解CPO（共封装光学）驱动力的一个起点是考虑使用光模块进行光通信时的诸多低效和折衷问题。光模块虽能实现更远的链路传输距离，但网络交换机或计算服务器前面板上供光模块插入的笼子通常距离XPU或交换芯片15-30厘米。这意味着信号必须首先通过长距离SerDes（串行器/解串器）以电信号形式传输15-30厘米，在光模块内部由数字信号处理器恢复和调节电信号后，再转换为光信号。采用CPO技术时，光引擎被直接放置在XPU或交换芯片旁，这意味着可以省去数字信号处理器，并采用更低功耗的SerDes将数据从XPU传输到光引擎。与采用数字信号处理器的光模块相比，这种方案可将数据传输能耗降低  $50\%$  以上——许多技术方案致力于实现每比特能耗降低高达  $80\%$  的目标。

Co-Packaged Optics (CPO) on Substrate  
![](images/4baa1ee312e28da461677ce3baa8b8a7e3bf5c1ec558aa05df636774b2bf9685.jpg)  
Source: SemiAnalysis  
来源：SemiAnalysis

While scale-out CPO solutions like Nvidia and Broadcom's are garnering more attention and are being closely looked at by end customers, major Hyperscalers are already starting to plan out their scale-up CPO strategy and are committing to suppliers. For instance, Celestial AI is estimating that they could generate a \(1B revenue run rate by the end of calendar year 2028 - we believe this will primarily be driven by a CPO scale-up solution shipping with Amazon's Trainium 4.

尽管像英伟达和博通这样的横向扩展式共封装光学（CPO）解决方案正吸引更多关注并受到终端客户密切审视，但主要超大规模服务商已着手规划其纵向扩展型CPO战略，并开始与供应商建立合作关系。例如，CelestialAI预计到2028年日历年底可实现10亿美元的年化营收——我们认为这将主要由搭载亚马逊Trainium4芯片的纵向扩展型CPO解决方案所驱动。

CPO focused companies are now well beyond papers, pilot projects and demonstrations and and are making key product decisions such as optical port architecture to solve for high volume manufacturing. CPO for scale-up is now not a matter of if and why, but when and how - how to bring these systems to volume production, and when key component supply chain companies like laser manufacturers can ramp up sufficient production.

专注于CPO技术的企业现已超越论文研究、试点项目和演示阶段，正围绕光学端口架构等关键产品决策推进大规模量产解决方案。纵向扩展型CPO不再是要不要做或为何要做的问题，而是何时做以及如何做——如何实现这些系统的规模化生产，以及激光制造商等核心元器件供应链企业何时能提升至充足产能。

This article will present an in-depth discussion on the benefits and challenges of CPO, how CPO architectures work, current and future CPO products, CPO focused companies, CPO-related components and their respective supply chains. This piece is intended to serve as a guide to practitioners, industry analysts, investors and everyone else who is interested in interconnect technology.

本文深入探讨了CPO（共封装光学）技术的优势与挑战、其架构运作原理、现有及未来产品布局、专注于该领域的公司概况，以及相关组件及其供应链生态。本报告旨在为行业从业者、产业分析师、投资者及所有关注互联技术的读者提供一份全面的参考指南。

# Table of Contents and Guide to this Article

# 本文目录与指南

We have segmented the article into five parts – readers are welcome to focus on sections that are most interesting or relevant to them.

我们将文章划分为五个部分——欢迎读者关注最感兴趣或最相关的章节。

In Part 1: CPO Total Cost of Ownership (TCO) Analysis, we start off by analyzing how adoption of CPO changes the total cost of ownership for scale-out and scale-up networks. We think that TCO, reliability, and equipment vendor bargaining power will

be the primary considerations for adopting CPO in scale-out networks. We will explore whether CPO is ready for primetime when it comes to scale-out, touching on the data we have so far on solution reliability such as Meta's CPO scale-out switch study presented at ECOC 2025.

在第一部分：共封装光学（CPO）总体拥有成本分析中，我们将从探讨CPO的采用如何改变横向扩展与纵向扩展网络的总体拥有成本入手。我们认为，在横向扩展网络中采纳CPO技术时，总体拥有成本、可靠性以及设备供应商的议价能力将成为主要考量因素。我们将结合迄今掌握的数据（包括Meta在ECOC2025会议上发布的CPO横向扩展交换机研究成果等解决方案可靠性信息），深入探讨CPO技术应用于横向扩展场景的成熟度问题。

In Part 2: CPO Introduction and Implementation, we will dive deeper into how CPO works. This section will explore the evolution of the market from copper to co-packaged copper and from digital signal processor (DSP) optics to linear pluggable optics (LPO) to CPO and the impetus and arguments for the adoption of CPO. SerDes scaling limits and Wide I/O as an alternative to SerDes – particularly when used in conjunction with CPO – will also be discussed.

在第二部分：CPO介绍与实施中，我们将深入探讨CPO的工作原理。本节将追溯市场从铜线互联到共封装铜线、从数字信号处理器(DSP)光模块到线性可插拔光模块(LPO)再到CPO的演进历程，并分析推动CPO技术采纳的动因与论据。我们还将讨论SerDes扩展的局限性，以及作为SerDes替代方案的宽幅I/O技术——尤其是在与CPO结合应用时的具体前景。

In Part 3: Bringing CPO to Market, we will describe critical technologies that will enable CPO to gain traction and come to market. We first discuss Host and Optical Engine packaging and explain TSMC COUPE in detail and why it is emerging as the integration option of choice. Fiber Attach Units (FAUs), Fiber coupling as well as Edge Coupling vs Grating Couplers will be explained thoroughly. We will cover modulator types such as Mach-Zender Modulators (MZMs), Micro-Ring Modulators (MRMs) and Electro-Absorption Modulators (EAMs). This section will end with explaining the core of why CPO is being adopted – the many different vectors for scaling bandwidth with CPO: More fibers attached, using wavelength division

在第三部分：将共封装光学推向市场，我们将阐述使CPO获得广泛应用并成功进入市场的关键技术。首先讨论主机与光学引擎的封装，并详细解析台积电COUPE技术，以及它为何成为首选的集成方案。光纤连接单元、光纤耦合技术，以及边缘耦合与光栅耦合器的对比将被深入剖析。我们将涵盖调制器类型，如马赫-曾德尔调制器、微环调制器和电吸收调制器。本节最后将阐明采用CPO的核心原因——通过多种不同路径利用CPO扩展带宽：增加光纤数量、采用波分复用技术和更高阶的调制方式。

In Part 4: CPO Products of Today and Tomorrow, we will analyze CPO products available on the market today and their associated supply chain. We will start with Nvidia and Broadcom's solutions before discussing major CPO companies. We cover Ayar Labs, Nubis, Celestial AI, Lightmatter, Xscape Photonics, Ranovus and Scintil, describing each provider's solution in detail and weigh in on important puts and takes for each company's approach.

在第四部分“当今与未来的共封装光学（CPO）产品”中，我们将分析市场上现有的CPO产品及其相关供应链。我们将从英伟达和博通的解决方案入手，进而探讨主要的CPO企业。我们详细介绍了Ayar Labs、Nubis、Celestial AI、Lightmatter、Xscape Photonics、Ranovus和Scintil等供应商的解决方案，并就各家公司的技术路线进行了优劣分析。

Finally, in Part 5: Nvidia's CPO Supply Chain, we will conclude this report by describing in detail the supply chain for Nvidia's CPO ecosystem, naming key suppliers for Laser Sources, ELS Modules, FAU, FAU Alight Tools, FAU Assembly, Shuffle Box, MPO Connectors, MT Ferrules, Fibers, and E/O Testing.

最后，在第五部分：英伟达的CPO供应链中，我们将通过详细描述英伟达CPO生态系统的供应链来总结本报告，列出激光源、ELS模块、FAU、FAU对准工具、FAU组装、混洗盒、MPO连接器、MT套圈、光纤和光电测试等关键供应商。

# Part 1: CPO Total Cost of Ownership (TCO) Analysis

# 第一部分：共封装光学（CPO）总体拥有成本（TCO）分析

One of the most highly anticipated topics at Nvidia's GTC 2025 earlier this year was Jensen announcing the company's first CPO-enabled scale out network switches. Notably, for scale-up, Nvidia is still pushing forward with copper and going to extreme lengths to avoid going to optics, even out to 2027 and 2028.

在今年早些时候的英伟达GTC2025大会上，最受期待的话题之一便是黄仁勋宣布公司首款支持CPO技术的横向扩展网络交换机。值得注意的是，在纵向扩展领域，英伟达仍在持续推进铜缆技术，甚至到2027至2028年间仍极力避免采用光通信方案。

Let's begin our discussion regarding these new CPO-enabled switches by examining their total cost of ownership, analyzing the cost and power savings for scale-out CPO can deliver.

让我们从分析总拥有成本开始探讨这些新型CPO交换机，通过研究采用CPO技术扩展网络时所能实现的成本与功耗节省优势。

Nvidia's GTC 2025 keynote announced three different CPO scale-out switches that utilize two different CPO-enabled switch ASICs. While there are TCO, power, and deployment speed benefits – they are not compelling enough for customers to jump headfirst into an entirely different deployment regime, and we expect to see limited adoption for the first wave of CPO scale-out switches. Let's go through why.

英伟达在GTC2025主题演讲中发布了三款采用两种不同CPO交换芯片的横向扩展交换机。虽然这些产品在总体拥有成本、功耗和部署速度方面具有优势——但还不足以促使客户贸然转向完全不同的部署模式，我们预计首批CPO横向扩展交换机的采用规模将较为有限。以下具体分析原因。

<table><tr><td colspan="4">Nvidia CPO Roadmap</td></tr><tr><td>Switch Model</td><td>Quantum 3450 CPO</td><td>Spectrum 6810 CPO</td><td>Spectrum 6800 CPO</td></tr><tr><td>Launch Date</td><td>2H 2025</td><td colspan="2">2H 2026</td></tr><tr><td>Networking Standard</td><td>InfiniBand</td><td colspan="2">Ethernet</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Switch ASIC</td><td>Quantum-3</td><td colspan="2">Spectrum-6</td></tr><tr><td>Throughout per Package</td><td>28.8 Tbps</td><td colspan="2">102.4 Tbps</td></tr><tr><td>Number of Switch Packages</td><td>4</td><td>1</td><td>4</td></tr><tr><td>Switch Aggregate Bandwidth</td><td>115.2 Tbps
(not all-to-all)</td><td>102.4 Tbps</td><td>409.6 Tbps
(not all-to-all)</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>SerDes speed (Gb/s uni-di)</td><td>200 Gbps</td><td colspan="2">200 Gbps</td></tr><tr><td>Optical Connectivity</td><td>DR Optics</td><td colspan="2">DR Optics</td></tr><tr><td>Physical MPO Ports</td><td>144</td><td>128</td><td>512</td></tr><tr><td>Bandwidth and Logical Port Configurations Available</td><td>144 Ports of 800G</td><td>512 Ports of 200G
256 Ports of 400G
128 Ports of 800G</td><td>512 Ports of 800G</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Bandwidth per Optical Engine (OE)</td><td>1.6 Tbps</td><td colspan="2">3.2 Tbps</td></tr><tr><td>Number of OEs</td><td>72</td><td>32</td><td>128</td></tr><tr><td>External Light Sources (ELSs)</td><td>18</td><td>16</td><td>64</td></tr><tr><td colspan="4">For Spectrum CPO there are 36 OEs on the package, but only 32 OEs are enabled</td></tr></table>

Source: SemiAnalysis 来源：SemiAnalysis

# Typical AI Cluster Networking Configuration and TCO

# 典型AI集群网络配置与总拥有成本

A typical AI Cluster has three main networking fabrics, back-end, front-end and out of band management fabric. The most heavily utilized and technically demanding network fabric is the back-end fabric. The back-end fabric is used for scale-out communications between GPUs to communicate with one another and exchange data in collective operations to parallelize training and inference. Back-end networks typically use the InfiniBand or Ethernet protocols.

典型AI集群主要由三种网络结构组成：后端网络、前端网络和带外管理网络。其中使用最频繁且技术要求最高的网络结构是后端网络。后端网络用于GPU之间的横向扩展通信，使它们能够在集体操作中相互交流并交换数据，从而实现训练和推理的并行化。后端网络通常采用InfiniBand或以太网协议。

Because of its demanding nature, the back-end network accounts for a dominant share of total networking cost and power, representing  $85\%$  of networking cost and  $86\%$  of networking power for 3-layer GB300 NVL72 clusters deployed on InfiniBand using Nvidia's X800-Q3400 back-end switches. CPO-based switches and networking solutions can be used in both the back-end and front-end network, but we think that the focus for deployment at this stage will be in the back-end network. Readers can find much more details on back-end network topology, port, switch, and transceiver counts in our Optical Boogeyman Article from 2024 as well as in our AI Networking Model. Those that would like to understand total networking cost of ownership can read our AI Neocloud Anatomy and Playbook article.

由于其严苛的特性，后端网络占据了整体网络成本和功耗的主导份额。在使用英伟达X800-Q3400后端交换机部署的InfiniBand三层GB300NVL72集群中，后端网络分别占网络总成本的  $85\%$  和网络总功耗的  $86\%$  。基于共封装光学（CPO）的交换机和网络解决方案可同时应用于前端与后端网络，但我们认为现阶段部署重点将集中体现在后端网络。读者可在我们2024年发布的《光网络隐忧》专题报告及《AI网络模型》中查阅关于后端网络拓扑结构、端口数量、交换机配置及光模块用量的详细分析。若需了解网络总体拥有成本（TCO），建议参阅《AI新云架构解剖与实施指南》一文。

![](images/4384c4b0405ee0f65fa0c2aecbc55b2b404e93fb7294da043cf35d2357dbe66b.jpg)

# Nvidia's Optical Boogeyman – NVL72, Infiniband Scale Out, 800G & 1.6T Ramp

英伟达的光学梦魔——NVL72、无限带宽扩展、800G与1.6T技术升级

DYLAN PATEL AND DANIEL NISHBALL

迪伦·帕特尔与丹尼尔·尼什鲍尔

2024年3月25日

Read full story

阅读完整故事

![](images/76deb3a6099b69ebf24221038c38435592bb743e198a7bb2782175fd6d5fd030.jpg)

# AI Neocloud Playbook and Anatomy

AI新云架构手册与解剖

DYLAN PATEL AND DANIEL NISHBALL

迪伦·帕特尔与丹尼尔·尼什鲍尔

2024年10月3日

Read full story

阅读完整故事

Zooming out – networking cost is the second largest component of total AI cluster cost behind the AI server itself. In a GB300 NVL72 Cluster with a 3-Layer InfiniBand network, this stands at  $15\%$  of total cluster cost, reaching  $18\%$  of total cluster cost for a 4-Layer network. Optical transceivers are a significant portion of this cost, accounting

for  $60 \%$ of networking cost for a 3- Layer network when using the relatively more expensive Nvidia LinkX Transceivers. They also consume  $45 \%$ of total networking power for a 3- Layer network.

宏观视角下，网络成本是仅次于AI服务器本身的第二大AI集群成本构成。在采用三层InfiniBand网络的GB300NVL72集群中，网络成本占比达  $15\%$  ，若升级为四层网络则升至  $18\%$  。其中光模块占据显著比例——当使用价格较高的英伟达LinkX光模块时，其在三层网络中占网络成本的  $60\%$  ，同时消耗三层网络总功耗的  $45\%$  。

<table><tr><td colspan="7">GB300 NVL72 Cluster Cost and Power Budget Breakdown, per Rack-Scale 72-GPU Server</td></tr><tr><td></td><td colspan="2">2-Layer Network
(up to 10,368 GPUs)</td><td colspan="2">3-Layer Network
(up to 746,496 GPUs)</td><td colspan="2">4-Layer Network
(up to ~53.7M GPUs)</td></tr><tr><td>Item</td><td>Cost</td><td>Power (W)</td><td>Cost</td><td>Power (W)</td><td>Cost</td><td>Power (W)</td></tr><tr><td>Server</td><td>$4,357,943</td><td>142,000</td><td>$4,357,943</td><td>142,000</td><td>$4,357,943</td><td>142,000</td></tr><tr><td>Optical Transceivers</td><td>$363,125</td><td>4,600</td><td>$499,925</td><td>6,184</td><td>$568,325</td><td>6,976</td></tr><tr><td>Switches</td><td>$208,681</td><td>5,214</td><td>$312,681</td><td>8,014</td><td>$416,681</td><td>11,606</td></tr><tr><td>Fiber, Cables, Software, Others</td><td>$17,723</td><td>0</td><td>$24,338</td><td>0</td><td>$30,953</td><td>0</td></tr><tr><td>Networking</td><td>$589,529</td><td>9,814</td><td>$836,944</td><td>14,198</td><td>$1,015,959</td><td>18,582</td></tr><tr><td>All Others</td><td>$269,152</td><td>281</td><td>$269,152</td><td>281</td><td>$269,152</td><td>281</td></tr><tr><td>Total Power</td><td>$5,216,624</td><td>152,095</td><td>$5,464,039</td><td>156,479</td><td>$5,643,054</td><td>160,863</td></tr><tr><td colspan="7">Power for a Neocloud Giant InfiniBand cluster using X800-Q3400 Back-end switches with 144 ports of 800G
Source: SemiAnalysis Networking Model</td></tr></table>

Source: SemiAnalysis AI Networking Model  
来源：SemiAnalysis AI 网络模型

The greater the number of GPUs in an AI cluster, the more likely it is that more networking layers will be needed. Going from a two-layer to a three-layer network and beyond means higher costs and a greater power budget. CPO can both help reduce power and cost holding number of layers constant, and can reduce total power and cost requirements by expanding the number of GPUs that can be connected on a network of a given number of layers.

AI集群中的GPU数量越多，通常就需要更多的网络层级支持。从两层网络扩展到三层乃至更多层网络，意味着更高的成本和更大的功耗预算。CPO技术既能在保持网络层级不变的情况下帮助降低功耗与成本，又能通过扩展特定层级网络中可连接的GPU数量，从而降低整体功耗与成本需求。

# CPO Scale-out Power Budgets

# CPO横向扩展功率预算

Earlier this year at GTC 2025, Nvidia's CEO Jensen Huang highlighted the immense power consumption from transceivers alone as a key impetus for CPO. Using some of the per-rack power budgets from the above table, a 200,000 GB300 NVL72 (72 GPU packages and 144 compute chiplets per rack) GPU cluster on a three-layer network would consume 435 MW of Critical IT Power of which 17 MW would be consumed by optical transceivers alone. Clearly there is an immense amount of power that can be saved by eliminating most of the transceiver content.

今年早些时候，在GTC2025大会上，英伟达CEO黄仁勋特别强调了仅收发器一项就消耗的巨大电力，这成为推动CPO技术发展的关键动力。根据上表中的单机柜功耗预算数据推算，一个由20万台GB300NVL72（每机柜含72个GPU封装和144个计算小芯片）组成的三层网络GPU集群，其关键IT设备总功耗将达435兆瓦，其中仅光收发器就会消耗17兆瓦。显然，通过大幅减少收发器使用量，将能节省惊人的电力消耗。

This can be easily seen by comparing the power used in just one 800G DSP transceiver to the power consumed by optical engines and laser sources (per 800G bandwidth) within a CPO system. While an 800G DR4 optical transceiver consumes about 16-17W, we estimate that the optical engine together with external laser sources used in Nvidia's Q3450 CPO switch consume about 4-5W per 800G of bandwidth, a  $73\%$  reduction in power.

只需比较单个800G DSP收发器与CPO系统中光引擎和激光光源（每800G带宽）的功耗差异，就能明显看出这一优势。800G DR4光模块功耗约为16-17W，而英伟达Q3450 CPO交换机采用的光引擎配合外部激光光源，每800G带宽仅消耗约4-5W，功耗降低幅度高达  $73\%$  。

These figures are very close to those presented by Meta in its paper published and presented at ECOC 2025. In this report - Meta showed how an 800G 2xFR4 pluggable transceiver consumes about 15W while the optical engine and laser source within the Broadcom Bailly 51.2T CPO switch consumes about 5.4W per 800G of bandwidth delivered, a  $65\%$  power savings.

这些数据与Meta在2025年欧洲光通信会议(ECOC)上发布并展示的论文中呈现的结果非常接近。该报告显示——800G 2xFR4可插拔光模块功耗约为15W，而博通Bailly51.2T共封装光学(CPO)交换机中的光学引擎和激光源每传输800G带宽仅消耗约5.4W，实现了  $65\%$  的节能效果。

![](images/2a3c3e9deb6430cccaa3df5ab45ed44bb1a9555b232d1f39017a1a9327996649.jpg)

![](images/430bed87badc01011b4bbaab5125ef37cc7e31078f9a43930a2d7bfba2c8f987.jpg)  
Fig. 1: a) Optics power consumption at different OE die temperatures. b) Power consumption comparison of 2x400Gbps FR4 pluggable and CPO. Inset: magnified CPO power.

Source:Meta 来源：元

Let's expand this analysis to the cluster level. Turning to a GB300 NVL72 cluster built on a three-Layer network, we see that moving from DSP transceivers to using LPO transceivers in the back-end network can reduce total transceiver power by  $36\%$  and total network power by  $16\%$ . A full transition to CPO yields even greater savings vs DSP optics - cutting transceiver power by  $84\%$  - though part of this power saving is offset by adding optical engines (OEs) and external light sources (ELSs) to the

switches which now consume  $23 \%$ more power in aggregate. In the below example, optical transceiver power in the CPO scenario remains floored at 1,000W per sever because we assume that front- end networking will still use DSP transceivers.

将此分析扩展到集群层面。以基于三层网络构建的GB300NVL72集群为例，我们看到在后端网络中将DSP收发器更换为LPO收发器可使总收发器功耗降低  $36\%$  ，网络总功耗降低  $16\%$  。若完全过渡到CPO方案，相较于DSP光模块将实现更显著的节能效果——收发器功耗可降低  $84\%$  ——不过这部分节能量会因交换机增加光引擎和外部光源而产生抵消，这些新增组件使交换机整体功耗提升了  $23\%$  。在以下示例中，CPO场景下的光收发器功耗仍维持在每服务器1,000W，因为我们假设前端网络将继续使用DSP收发器。

<table><tr><td colspan="9">GB300 NVL72 Cluster Power Budget: Traditional vs CPO Network, per Rack-Scale 72-GPU Server</td></tr><tr><td>手调</td><td colspan="2">DSP Transceivers (3-Layer Network)</td><td colspan="2">LPO Transceivers (3-Layer Network)</td><td colspan="2">CPO (3-Layer Network)</td><td colspan="2">CPO (2-Layer Network)</td></tr><tr><td>Item</td><td>Power (W)</td><td>Δ Power (%)</td><td>Power (W)</td><td>Δ Power (%)</td><td>Power (W)</td><td>Δ Power (%)</td><td>Power (W)</td><td>Δ Power (%)</td></tr><tr><td>Server</td><td>142,000</td><td>0%</td><td>142,000</td><td>0%</td><td>142,000</td><td>0%</td><td>142,000</td><td>0%</td></tr><tr><td>Optical Transceivers</td><td>6,184</td><td>0%</td><td>3,935</td><td>-36%</td><td>1,000</td><td>-84%</td><td>1,000</td><td>-84%</td></tr><tr><td>Switches</td><td>8,014</td><td>0%</td><td>8,014</td><td>0%</td><td>9,884</td><td>23%</td><td>6,336</td><td>-21%</td></tr><tr><td>Fiber, Cables, Software, Others</td><td>0</td><td>0%</td><td>0</td><td>0%</td><td>0</td><td>0%</td><td>0</td><td>0%</td></tr><tr><td>Networking</td><td>14,198</td><td>0%</td><td>11,949</td><td>-16%</td><td>10,884</td><td>-23%</td><td>7,336</td><td>-48%</td></tr><tr><td>All Others semianalysis</td><td>281</td><td>0%</td><td>281</td><td>0%</td><td>281</td><td>0%</td><td>281</td><td>0%</td></tr><tr><td>Total Power</td><td>156,479</td><td>0%</td><td>154,230</td><td>-1%</td><td>153,165</td><td>-2%</td><td>149,617</td><td>-4%</td></tr><tr><td colspan="9">Neocloud Giant InfiniBand cluster using Nvidia x800-Q3400 Back-end switches with 144 ports of 800G and Nvidia LinkX Transceivers. CPO used only in Back-end network. 
Source: SemiAnalysis Networking Model</td></tr></table>

Source: SemiAnalysis AI Networking Model  
来源：SemiAnalysis AI 网络模型

The use of Nvidia's CPO scale-out switches implicitly means a high radix network is used by default, though this is "abstracted" from the end users because the shuffle happens inside the switch box as opposed to outside the switch box via patch panels or octopus cables when using high radix non-CPO switches. Instead, these Nvidia CPO switches present themselves as having a very high port count - the Quantum 3450 offering 144 ports of 800G, and the Spectrum 6800 offering 512 ports of 800G for example. We use the word "by default" because Nvidia's non-CPO InfiniBand Quantum Q3400 switch also offers 144 ports of 800G, though its other InfiniBand switches such as the QM9700 only offer 32 ports of 800G - with only the former offering this "high radix in a box" to deliver a high number of effective ports. This high port count could potentially allow customers to flatten a network from a three-Layer to a two-layer network and is also saves customers the trouble of deploying shuffle boxes and patch panels or unwieldy octopus cables and could be a key selling point. In the two-layer case, transceiver power is reduced by  $84\%$ , switch power is down by  $21\%$  and total networking power can be reduced by  $48\%$  vs traditional DSP

英伟达公司采用共封光（CPO）横向扩展交换机，本质上意味着默认配置了高基数网络架构，但这层复杂结构对终端用户是"隐性"的——因为数据混洗发生在交换机内部。相比之下，传统高基数非CPO交换机需要通过配线架或章鱼式线缆在外部完成混洗。以英伟达CPO交换机为例，它们呈现出极高的端口密度：Quantum3450提供144个800G端口，Spectrum6800甚至配备512个800G端口。这里强调"默认配置"是因为英伟达非CPO的InfiniBandQuantumQ3400交换机虽也提供144个800G端口，但其旗下其他InfiniBand交换机（如QM9700）仅支持32个800G端口——唯有前者实现了"机箱内高基数"架构，从而提供大量有效端口。这种高密度端口设计有望助力客户将网络层级从三层简化为两层，同时免去部署混洗箱、配线架或笨重章鱼式线缆的麻烦，这很可能成为关键卖点。在两层结构中，与传统DSP收发器相比，收发器功耗降低  $84\%$  ，交换机功耗降低  $21\%$  ，整体网络功耗可降低  $48\%$  。

The Spectrum 6800 switch, with its large number of ports in both available logical configurations - 512 ports of 800G – specifically enables this when compared to the Spectrum 6810, which offers 128 ports of 800G, 256 ports of 400G or 512 ports of 200G. For the 128 ports of 800G option using the Spectrum 6810, a network could connect up to 8,192 GPUs for a two-layer network, while the Spectrum 6800 at 512 ports of 800G can connect 131,072 GPUs.

Spectrum 6800 交换机的两种可用逻辑配置均提供大量端口（512 个 800G 端口），与提供 128 个 800G 端口、256 个 400G 端口或 512 个 200G 端口的 Spectrum 6810 相比，其优势尤为明显。若采用 Spectrum 6810 的 128 个 800G 端口配置，两层网络最多可连接 8,192 个 GPU；而配备 512 个 800G 端口的 Spectrum 6800 交换机可实现 131,072 个 GPU 的互联。

As a brief aside, the maximum number of hosts that can be supported using a switch of k ports on an L-layer network is given by:

顺便一提，在L层网络中，使用一个k端口交换机所能支持的最大主机数量可由下式给出：

$$
2 \left(\frac {k}{2}\right) ^ {L} \quad 2 \left(\frac {5 1 2}{2}\right) ^ {2}
$$

The magic comes from the fact that the number of ports  $k$  is exponentiated by the number of layers. Thus, for a two-layer network, doubling the number of logical ports by assigning half the bandwidth per port (i.e. slicing an 800G port into two 400G ports)

using either an internal shuffle (as is the case with the Spectrum 6800), breakout cables or twin-port transceivers means four times the hosts supported!

魔力在于端口数 k 是以网络层数为指数增长的。因此，对于双层网络而言，通过内部切换（如 Spectrum 6800 采用的方式）、分支线缆或双端口光模块，将每个端口的带宽减半（即把 800G 端口拆分为两个 400G 端口），从而使逻辑端口数量翻倍，这意味着可支持的主机数量将增加四倍！

The power savings discussed in this section so far,  $23\%$  for a three-layer CPO network and  $48\%$  going down to a two-layer CPO network sounds fantastic, but the wrinkle is that networking is just  $9\%$  of total cluster power to begin with for a three-layer network. So, at the end of the day the impact of switching to CPO is diluted considerably at least for scale-out networks. Switching to use CPO for a three-layer network lowers networking power by  $23\%$  but only delivers  $2\%$  total cluster power savings. Moving to a two-layer network delivers  $48\%$  lower networking cost, but only  $4\%$  total cluster power savings.

目前讨论的节能效果——三层CPO网络可节能  $23\%$  ，双层CPO网络可节能  $48\%$  ——听起来非常惊人，但关键在于，对于三层网络而言，网络能耗仅占集群总能耗的  $9\%$  。因此，至少在横向扩展网络中，改用CPO所产生的影响被大大稀释了。在三层网络中采用CPO可将网络能耗降低  $23\%$  ，但整体集群能耗仅节省  $2\%$  。改用双层网络可将网络能耗降低  $48\%$  ，但整体集群能耗仅节省  $4\%$  。

<table><tr><td colspan="7">GB300 NVL72 Cluster Power Budget Breakdown, per Rack-Scale 72-GPU Server</td></tr><tr><td></td><td colspan="2">2-Layer Network
(up to 10,368 GPUs)</td><td colspan="2">3-Layer Network
(up to 746,496 GPUs)</td><td colspan="2">4-Layer Network
(up to ~53.7M GPUs)</td></tr><tr><td>Item</td><td>Power (W)</td><td>%</td><td>Power (W)</td><td>%</td><td>Power (W)</td><td>%</td></tr><tr><td>Server</td><td>142,000</td><td>93%</td><td>142,000</td><td>91%</td><td>142,000</td><td>88%</td></tr><tr><td>Optical Transceivers</td><td>4,600</td><td>3%</td><td>6,184</td><td>4%</td><td>6,976</td><td>4%</td></tr><tr><td>Switches</td><td>5,214</td><td>3%</td><td>8,014</td><td>5%</td><td>11,606</td><td>7%</td></tr><tr><td>Fiber, Cables, Software, Others</td><td>0</td><td>0%</td><td>0</td><td>0%</td><td>0</td><td>0%</td></tr><tr><td>Networking</td><td>9,814</td><td>6%</td><td>14,198</td><td>9%</td><td>18,582</td><td>12%</td></tr><tr><td>All Others</td><td>281</td><td>0%</td><td>281</td><td>0%</td><td>281</td><td>0%</td></tr><tr><td>Total Power</td><td>152,095</td><td>100%</td><td>156,479</td><td>100%</td><td>160,863</td><td>100%</td></tr><tr><td colspan="7">Power for a Neocloud Giant InifiniBand cluster using X800-Q3400 Back-end switches with 144 ports of 800G
Source: SemiAnalysis Networking Model</td></tr></table>

<table><tr><td colspan="3">更多资料加入知识星球：水木调研纪要 关于水木调查的纪要 (3-Layer Network)</td><td colspan="2">LPO Transceivers (3-Layer Network)</td><td colspan="2">CPO (3-Layer Network)</td><td colspan="2">CPO (2-Layer Network)</td></tr><tr><td>Item</td><td>Power(W)</td><td>Δ Power (%)</td><td>Power(W)</td><td>Δ Power (%)</td><td>Power(W)</td><td>Δ Power (%)</td><td>Power(W)</td><td>Δ Power (%)</td></tr><tr><td>Server</td><td>142,000</td><td>0%</td><td>142,000</td><td>0%</td><td>142,000</td><td>0%</td><td>142,000</td><td>0%</td></tr><tr><td>Optical Transceivers</td><td>6,184</td><td>0%</td><td>3,935</td><td>-36%</td><td>1,000</td><td>-84%</td><td>1,000</td><td>-84%</td></tr><tr><td>Switches</td><td>8,014</td><td>0%</td><td>8,014</td><td>0%</td><td>9,884</td><td>23%</td><td>6,336</td><td>-21%</td></tr><tr><td>Fiber, Cables, Software, Others</td><td>0</td><td>0%</td><td>0</td><td>0%</td><td>0</td><td>0%</td><td>0</td><td>0%</td></tr><tr><td>Networking</td><td>14,198</td><td>0%</td><td>11,949</td><td>-16%</td><td>10,884</td><td>-23%</td><td>7,336</td><td>-48%</td></tr><tr><td>All Others</td><td>281</td><td>0%</td><td>281</td><td>0%</td><td>281</td><td>0%</td><td>281</td><td>0%</td></tr><tr><td>Total Power</td><td>156,479</td><td>0%</td><td>154,230</td><td>-1%</td><td>153,165</td><td>-2%</td><td>149,617</td><td>-4%</td></tr></table>

Neocloud Giant InfiniBand cluster using Nvidia x800-Q3400 Back-end switches with 144 ports of 800G and Nvidia LinkX Transceivers. CPO used only in Back-end network.  
Source: SemiAnalysis Networking Model

Source: SemiAnalysis AI Networking Model

来源：SemiAnalysis AI 网络模型

It is a similar story when looking at total cluster capital cost.

在考察集群总资本成本时，情况也颇为相似。

# CPO Scale-out Total Cost of Ownership (TCO)

# 共封装光学的横向扩展总拥有成本（TCO）

Let's briefly zoom into some of the cost details when comparing transceivers to a CPO solution. The first Nvidia CPO Switch, the Quantum X800-Q3450 CPO will use 72 optical engines each operating at 1.6Tbit/s; later versions of Quantum CPO switches will likely transition to 36 optical engines at 3.2Tbit/s each, costing ~$1,000 per unit (including FAUs), which translate to $36k of total OE cost per system.

让我们简要对比可插拔光模块与共封装光学方案的成本细节。英伟达首款共封装光学交换机 Quantum X800-Q3450 CPO 将搭载 72 个光引擎，每个运行速度为 1.6Tbit/s；后续 Quantum CPO 交换机版本预计将升级至 36 个光引擎，每个运行速度为 3.2Tbit/s，单个光引擎（含扇出单元）成本约 1,000 美元，这意味着每个系统总光引擎成本约为 3.6 万美元。

To put this into perspective, consider the total cost if traditional optical transceiver modules were used instead. The non-CPO X800-Q3400 features 72 OSFP cages, and a 1.6T twin-port transceiver is used to provide 144 ports at 800G. Assuming a cost of $1,000 for a generic 1.6T DR8 transceiver, total transceiver cost to populate this switch would amount $72,000, which is double the estimated $35-40k cost of optical engines and ELS needed to deliver the same amount of bandwidth for CPO switch. However, this doesn't take into account the switch vendor's margin. If we were to apply a 60% gross margin, optical engine cost to the end buyer would end up at $80k-$90k USD -

which is higher cost than the transceiver equivalent. There are still other components like fiber shuffles and other components that would be subject to such a margin stack. This explains why, depending on the cost paid for transceivers and the margin taken by the switch vendor, cost savings when moving to CPO may not be dramatic.

从成本角度来看，若采用传统光收发器模块方案，非CPO架构的X800-Q3400交换机配备72个OSFP笼位，采用1.6T双端口收发器可实现144个800G端口。假设通用型1.6TDR8收发器单价为1000美元，填装该交换机所需收发器总成本将达7.2万美元。而实现同等带宽的CPO交换机所需光引擎和ELS组件成本预估为3.5-4万美元，收发器方案成本近乎翻倍。但需注意，上述计算尚未计入交换机厂商的利润空间。若按  $60\%$  毛利率计算，终端用户承担的光引擎成本将升至8-9万美元，反而高于收发器方案。此外，光纤配线架等组件同样面临利润叠加效应。由此可见，根据收发器采购成本与交换机厂商利润率的不同，转向CPO方案带来的成本节约未必显著。

We can see in the table below, when switching from transceivers to CPO on a three-layer network, the additional margin taken on CPO components increases switch costs by  $81\%$  which detracts from the  $86\%$  savings by not purchasing transceivers. Total networking cost is still  $31\%$  lower for CPO than for using DSP transceivers, but as was the case with power, the server rack's dominant share of cluster TCO means that total cluster costs only drop by  $3\%$ .

在下表中可以看到，当三层网络从可插拔光模块切换到CPO方案时，CPO组件额外占用的裕量使交换机成本增加  $81\%$  ，这部分成本削弱了不采购光模块带来的  $86\%$  成本节约。CPO方案的总网络成本仍比采用DSP光模块低  $31\%$  ，但如同功耗分析的情况，服务器机架在集群总拥有成本中占据主导份额，意味着集群总成本仅下降  $3\%$  。

Flattening the network down to two-layers instead of three-layers can deliver more cost savings though - up to an  $7\%$  total cluster cost reduction, with transceiver cost down  $86\%$ , and total networking cost decreased by  $46\%$ .

将网络架构从三层扁平化为两层能够实现更大的成本节约——总体集群成本降低高达  $7\%$  ，光模块成本下降  $86\%$  ，网络总成本减少  $46\%$  。

<table><tr><td colspan="9">GB300 NVL72 Cluster Capital Costs: Traditional vs CPO Network, per Rack-Scale 72-GPU Server</td></tr><tr><td colspan="3">更多资料加入知识星球：水木调研纪要 关注公众号播水纪要 (3-Layer Network)</td><td colspan="2">LPO Transceivers (3-Layer Network)</td><td colspan="2">CPO (3-Layer Network)</td><td colspan="2">CPO (2-Layer Network)</td></tr><tr><td>Item</td><td>Cost</td><td>Δ Cost (%)</td><td>Cost</td><td>Δ Cost (%)</td><td>Cost</td><td>Δ Cost (%)</td><td>Cost</td><td>Δ Cost (%)</td></tr><tr><td>Server Cost</td><td>$ 4,357,943</td><td>0%</td><td>$ 4,357,943</td><td>0%</td><td>$ 4,357,943</td><td>0%</td><td>$ 4,357,943</td><td>0%</td></tr><tr><td>Optical Transceivers</td><td>$ 499,925</td><td>0%</td><td>$ 434,146</td><td>-13%</td><td>$ 71,525</td><td>-86%</td><td>$ 71,525</td><td>-86%</td></tr><tr><td>Switches</td><td>$ 312,681</td><td>0%</td><td>$ 312,681</td><td>0%</td><td>$ 564,821</td><td>81%</td><td>$ 359,965</td><td>15%</td></tr><tr><td>Fiber, Cables, Software, Others</td><td>$ 24,338</td><td>0%</td><td>$ 24,338</td><td>0%</td><td>$ 24,338</td><td>0%</td><td>$ 17,723</td><td>-27%</td></tr><tr><td>Networking Cost</td><td>$ 836,944</td><td>0%</td><td>$ 771,164</td><td>-8%</td><td>$ 660,684</td><td>-21%</td><td>$ 449,213</td><td>-46%</td></tr><tr><td>All Others semi</td><td>$ 269,152</td><td>0%</td><td>$ 269,152</td><td>0%</td><td>$ 269,152</td><td>0%</td><td>$ 269,152</td><td>0%</td></tr><tr><td>Total Cost</td><td>$ 5,464,039</td><td>0%</td><td>$ 5,398,259</td><td>-1%</td><td>$ 5,287,779</td><td>-3%</td><td>$ 5,076,308</td><td>-7%</td></tr></table>

Neocloud Giant InfiniBand cluster using Nvidia x800-Q3400 Back-end switches with 144 ports of 800G and Nvidia LinkX Transceivers. CPO used only in Back-end network. Source: SemiAnalysis Networking Model

# Source: SemiAnalysis AI Networking Model

来源：SemiAnalysis AI 网络模型

So – if CPO offers only up to  $7\%$  cost savings and up to  $4\%$  power savings on one hand, but on the other hand raises concerns about difficult field servicing, anxiety (justified or not) over reliability and blast radius, and the loss of bargaining power that one has with multiple transceiver vendors – why is it being adopted by GPU clouds? The simple answer is that it is not being adopted widely just yet – we do not expect a rapid adoption curve for scale-out CPO systems within hyperscalers in the near term.

那么——如果CPO一方面最多只能节省  $7\%$  的成本和  $4\%$  的功耗，另一方面却引发了对现场维护困难的担忧、对可靠性及故障影响范围（无论合理与否）的焦虑，以及因失去与多家光模块供应商的议价权而带来的损失——为什么GPU云仍在采用这项技术？简单的答案是：目前尚未被广泛采用——我们预计在短期内，超大规模数据中心并不会快速接纳用于横向扩展网络的CPO系统。

# CPO for Scale-up Networks

# 用于纵向扩展网络的CPO

On the contrary, we see CPO for scale-up as the killer application. As mentioned earlier, major hyperscalers are already making commitments to suppliers for deployment of CPO-based scale-up solutions by the end of the decade.

相反，我们认为CPO在纵向扩展领域才是杀手级应用。如前所述，主要超大规模服务商已向供应商承诺，将在本年代末部署基于CPO的纵向扩展解决方案。

Currently, the incumbent copper-based scale up paradigm is being pushed to its limits due to the limited reach of copper cables – two meters at best when running at 200Gbit/s per lane, as well as the increasing difficulty of doubling bandwidth per lane.

CPO can solve these problems as it can meet bandwidth density requirements, provide multiple vectors for scaling bandwidth well into the future as well as unlock much larger scale up world sizes.

目前，基于铜缆的主流横向扩展模式正面临极限挑战，这主要源于铜缆传输距离的限制——在每通道200Gbit/s速率下，最佳传输距离仅两米，且通道带宽翻倍的技术难度日益增加。而共封装光学技术（CPO）能够解决这些问题，它不仅能满足带宽密度需求，为未来带宽扩展提供多维提升路径，更能突破规模限制，开启更广阔的横向扩展空间。

Once CPO is deployed for scale-up networking, the scale-up domain will no longer be limited by the interconnect reach. In principle, customers would be able to grow scale-up domains to arbitrarily large sizes. Of course, if one wants to keep the scale-up domain within a single-tier fan-out network that allows for all-to-all connections, the scale-up domain size would become limited by the switch radix.

一旦CPO应用于纵向扩展网络，纵向扩展领域将不再受限于互连传输距离。从理论上讲，客户将能够将纵向扩展域扩展到任意大的规模。当然，如果希望将纵向扩展域保持在单层扇出网络内，以实现全互联连接，则纵向扩展域的规模将受到交换机端口数量的限制。

# Scale-out vs Scale-up TAM

# 横向扩展与纵向扩展市场

Networking requirements of the scale up fabric are far more demanding than that of the back-end scale-out network. The GPU to GPU or switch links require much higher bandwidth and lower latency to enable the GPUs to be interconnected so that they can coherently share resources such as memory.

纵向扩展架构的网络要求远比后端横向扩展网络更为严苛。GPU与GPU之间或交换机之间的链路需要更高的带宽和更低的延迟，以实现GPU的互连，使它们能够协调地共享内存等资源。

To illustrate,  $5^{\text{th}}$  generation NVLink on Nvidia Blackwell offers 900GByte/s (7,200 Gbit/s) of uni-directional bandwidth per GPU. That is 9x more bandwidth per GPU than the 100GByte/s (800Gbit/s) per GPU on the back-end scale out network (using the CX-8 NIC for the GB300 NVL72). This also creates the need for much higher shoreline

bandwidth density from the host which has been the impetus for pushing GPU SerDes line speeds forward.

举例而言，英伟达 Blackwell 平台上的第五代 NVLink 技术为每个 GPU 提供了 900GB/s（7200Gb/s）的单向带宽。这相当于后端横向扩展网络（在 GB300 NVL72 上使用 CX-8 网卡）每个 GPU 100GB/s（800Gb/s）带宽的 9 倍。这也催生了从主机端获取更高带宽密度的需求，成为推动 GPU SerDes 线路速率提升的关键动力。

It is also important to realize that as the size of scale-up domains increases and as the speed of scale-up interconnect grows as well, the TAM of scale-up interconnect (and eventually, scale-up CPO) has already considerably dwarfed that of scale-out networking. CPO TAM is likely to be dominated by scale-up rather than scale-out networking applications.

同样需要认识到的是，随着纵向扩展域规模的增大及其互连速度的提升，纵向扩展互连（以及最终的纵向扩展光电共封装）的潜在市场总量已显著超过横向扩展网络。光电共封装的潜在市场很可能主要由纵向扩展而非横向扩展网络应用所主导。

![](images/0f975e6771a86ddc95e240686874ee4e936f5aa7a10d316ee59bea8c28c2444c.jpg)  
Notes: (1) Each rack has 8 GPUs for A100 and H100; each rack has 72 packages for GB200, GB300 and VR200

# Copper vs Optics for Scale-Up: World Sizes, Density and Reach

# 铜缆与光互连在纵向扩展领域的较量：网络规模、密度与传输距离

Currently, scale up networks run entirely on copper for good reasons. Matching NVLink bandwidth with optical transceivers in the current pluggable paradigm would be prohibitively expensive in terms of cost and power as well as introducing unwanted latency. There also might not be sufficient face-plate space on the compute tray to even fit all of these transceivers. Copper excels at these low-latency, high-throughput connections. However, as mentioned above, copper's limited reach restricts the "world size"—the number of GPUs that can be connected within a single scale-up domain.

目前，纵向扩展网络完全采用铜缆连接有其充分理由。在现有可插拔模式下，若使用光模块匹配NVLink带宽，将面临成本和功耗过高的问题，同时还会引入不必要的延迟。此外，计算托盘的面板空间可能不足以容纳所有这些光模块。铜缆在实现低延迟、高吞吐量连接方面表现卓越。然而，如前所述，铜缆有限的传输距离制约了“网络规模”——即单个纵向扩展域内可连接的GPU数量。

Increasing scale-up world size is a vitally important avenue of compute scaling.

Adding more compute, memory capacity, and memory bandwidth in a single scale up domain has become increasingly critical in today's regime of inference-based model scaling and test time compute.

扩大纵向扩展网络规模是计算扩展至关重要的途径。在单个纵向扩展域内增加更多计算资源、内存容量和内存带宽，在当今基于推理的模型扩展和测试时计算场景中变得日益关键。

Nvidia's GB200 system offered an immense performance boost because it brought the world size to 72 interconnected GPUs in an all-to-all topology from just 8 interconnected GPUs. The result was unlocking tremendous throughput gains through implementing more sophisticated collective communication techniques that are not feasible on the scale out network.

Nvidia 的 GB200 系统带来了巨大的性能提升，因为它将互联 GPU 的规模从仅 8 个扩展到了 72 个，并采用了全互联拓扑结构。其结果是，通过实施在横向扩展网络中不可行的更复杂的集体通信技术，系统实现了吞吐量的巨大增益。

On copper this could only be done within the footprint of a single rack creating immense demands on power delivery, thermal management and manufacturability. The complexity of this system has the downstream supply chain still struggling to ramp up capacity.

在铜缆上，这只能在单一机柜的占地面积内实现，从而对电力输送、热管理和可制造性提出了巨大要求。该系统的复杂性导致下游供应链仍在努力提升产能。

Nvidia will continue to persist with copper. They also need to push their scale up world size even higher to keep ahead of competitors such as AMD and the hyperscalers who are catching up with their own scale up networks. As such, Nvidia is forced to go to drastic lengths to expand the scale up domain within a single rack. Nvidia's extreme Kyber rack architecture for Rubin Ultra that was shown at GTC 2025 can scale up to 144 GPU packages (576 GPU dies). This rack is 4x denser than the already dense GB200/300 NVL72 rack. With the GB200 already being so complicated to manufacture and deploy, Kyber takes it to the next level.

Nvidia将持续坚持使用铜缆技术。他们还需进一步扩大其纵向扩展网络的规模，以保持对AMD等竞争对手及各大云服务提供商（这些公司正凭借其自有纵向扩展网络快速追赶）的领先优势。为此，Nvidia不得不采取激进措施，在单个机柜内拓展纵向扩展领域。Nvidia在2025年GTC大会上展示的Rubin Ultra极致Kyber机架架构，可纵向扩展至144个GPU封装（576个GPU裸片）。该机架的密度已达到现有高密度GB200/300 NVL72机架的四倍。鉴于GB200的生产与部署已极为复杂，Kyber架构更将其推向了新的高度。

Optics enables the opposite approach, scaling across multiple racks to increase world size, rather than packing more accelerators in a dense footprint which is challenging for power delivery and thermal density. This is possible with pluggable transceivers today, but again the costs of optical transceivers along with their high power consumption makes this impractical.

光学技术则实现了相反的方法，即跨越多个机架进行扩展以增大计算规模，而不是在密集的空间内塞进更多加速器，后者对电力输送和热密度构成挑战。目前，插拔式收发器虽然可以实现这一目标，但光收发器的成本及其高功耗再次使这种方法变得不切实际。

![](images/a599d15c8482037702b389f05c5cca48e06c34be7407d40090259206ff761bed.jpg)  
Source: SemiAnalysis  
来源：SemiAnalysis

# Copper vs Optics for Scale-Up: Scaling Bandwidth

# 铜缆与光互连在横向扩展中的带宽提升之争

Scaling bandwidth on copper is also increasingly difficult. With Rubin, Nvidia is achieving the doubling of bandwidth by implementing a novel bi-directional SerDes technology, where both transmit and receive operations share the same channel, enabling full-duplex communication at 224Gbit/s transmit + 224Gbit/s receive per channel. Achieving “true” 448G per lane on copper remains another challenging feat with an uncertain time to market. In contrast, CPO presents multiple vectors for scaling bandwidth: Baud rate, DWDM, Additional Fiber Pairs and Modulation – all of which will be discussed in detail later in this article.

通过铜缆提升带宽也日益艰难。Nvidia 通过采用创新的双向串行解串器技术，在 Rubin 架构中实现了带宽翻倍——该技术让发送与接收操作共享同一信道，使每通道能够以 224Gbit/s 发送速率叠加 224Gbit/s 接收速率实现全双工通信。然而要在铜缆上实现“真正”的每通道 448G 带宽，仍是充满不确定性的技术挑战。相比之下，共封装光学方案提供了多维度的带宽提升路径：波特率提升、密集波分复用技术、增设光纤对以及调制技术升级——这些都将在本文后续章节详细展开。

# When will CPO be ready for Primetime?

# CPO 何时准备就绪，迎来黄金时代？

So, if CPO is the solution, why is Nvidia not pursuing it for Rubin Ultra and only for their scale out switches at first? This goes back to supply chain immaturity, manufacturing challenges, and customer hesitation around deployment. The Quantum

and Spectrum CPO switches have been introduced to help ramp up the supply chain and get more real world data on reliability and serviceability in the datacenter.

那么，如果共封装光学（CPO）是解决方案，为何英伟达在 Rubin Ultra 上未采用此技术，仅在其扩展型交换机上先行应用？这归因于供应链尚未成熟、制造面临挑战以及客户对部署的犹豫。推出 Quantum 与 Spectrum 系列的 CPO 交换机，旨在助力供应链快速成长，并积累更多关于数据中心内可靠性与可维护性的实际数据。

In the interim, Meta's CPO reliability data published around ECOC provides some helpful information. Meta collaborated with Broadcom for this study, with Broadcom publishing some useful slides as well. In this study, Meta carried out a reasonably sized test run spanning up to 1,049k 400G port device hours across 15 Bailly 51.2T CPO Switches and published the maximum non-zero KP4 forward error correction (FEC) bin:

在此期间，Meta 在 ECOC 上发布的 CPO 可靠性数据提供了一些有益信息。Meta 与博通合作开展了这项研究，博通也发布了一些有用的幻灯片。在这项研究中，Meta 进行了规模合理的测试运行，涵盖 15 台 Bailly 51.2T CPO 交换机上总计高达 1,049k 小时的 400G 端口设备运行时间，并公布了最大非零 KP4 前向纠错（FEC）区间：

![](images/1f52860205ffb14773c4c5185f867a8b697bbaac518103affeef69e3ea7020a3.jpg)  
Fig. 5: Maximum non-zero FEC bin vs. 400Gbps-port device hours of operation at  $40^{\circ}\mathrm{C}$  ambient temperature.

The paper also explained how during the test period, there were no failures or uncorrectable codewords (UCWs) observed in the links, citing only one instance of FEC bin  $>10$  being observed across the entire testing period up to 1,049k 400G port device hours.

该论文还阐述了在测试期间，链路中未观察到任何故障或不可纠正码字，仅在整个测试周期内——累计至1,049千个400G端口设备小时——记录到一例前向纠错误码率高于10的情况。

Meta did not stop there, however. In the talk at ECOC presenting the same paper, they presented expanded results for up to 15M 400G port-device hours. These results showed that there were no UCWs for the first 4M 400G port device hours, and they also showed a 0.5-1M device hour mean time before failure (MTBF) for 400G 2xFR4 transceivers (550k for 2xFR4 globally) vs 2.6M device hour MTBF for CPO.

然而，Meta 并未就此止步。在 ECOC 大会介绍同一篇论文的演讲中，他们进一步展示了高达 1500 万 400G 端口-设备小时的扩展测试结果。这些数据显示，在最初的 400 万 400G 端口-设备小时内未发生不可纠正错误，同时揭示了 400G 2xFR4 可插拔光模块（全球 2xFR4 模块）平均故障间隔时间（MTBF）为 50 万至 100 万设备小时（其中 2xFR4 模块全球数据为 55 万小时），而 CPO 的平均故障间隔时间则达到 260 万设备小时。

# Annual 400G Link Failure Rate

*Per 400G port

ALFR: Annual Link Failure Rate

MTBF: Mean Time Between Failures

<table><tr><td>Optics type</td><td>Location</td><td>ALFR</td><td>MTBF (hours)</td></tr><tr><td>400G FR4 Pluggable</td><td>Data center</td><td>1.53%</td><td>0.59M</td></tr><tr><td>2x400G FR4 Pluggable*</td><td>Data center</td><td>0.94%</td><td>0.93M</td></tr><tr><td>2x400G FR4 Pluggable*</td><td>Lab (stressed)</td><td>1.58%</td><td>0.55M</td></tr><tr><td>CPO - all failures</td><td>Lab (stressed)</td><td>0.34%</td><td>2.6M</td></tr><tr><td>CPO - unserviceable failures</td><td>Lab (stressed)</td><td>&lt;0.06%</td><td>&gt;15M</td></tr></table>

No unserviceable CPO failure observed in the first 15M device hours of testing  
Serviceable failures have \~5x improvement over pluggables, further assessment ongoing  
Some of the main drivers of improved CPO failure rate:  
- Technology:

Reduced number of interfaces and deeper level of integration  
Flexibility in co-design of the system and improved operation condition for key components such as lasers

Manufacturing: Integration of optics within the platform allows system level test and screening in the manufacturing line  
Human intervention

Source:Meta 来源：元

While 15M port device hours might sound like a large number, this is in units of 400G port hours. So - one 51.2T switch operated for one hour would mean 128 400G port hours. 15M 400G Port hours across 15 51.2T switches would mean 7,812 wall-clock hours or about 325 days. Indeed, this 15M hour number is often cited as simply "hours" or "device hours" with the "port" part left out. While the zero failure and zero UCW statistic up to 4M port device hours is very helpful - the industry needs far more than just 15 CPO switches tested for 11 months in a lab setting before it pivots

尽管1500万端口设备小时听起来是个庞大的数字，但这实际上是以400G端口小时为单位来计量的。换言之，一台51.2T交换机运行一小时相当于128个400G端口小时。如果1500万个400G端口小时分布在15台51.2T交换机上，就意味着总计7812个实际小时或约325天。实际上，这1500万小时数据在业界通常被简称为"小时"或"设备小时"，而省略了"端口"部分。虽然零故障和零不可纠正错误的统计结果在400万端口设备小时内非常有说服力——但行业在转向CPO横向扩展交换技术并投入数十亿美元之前，需要的远不止是在实验室环境下对15台CPO交换机进行11个月的测试。

Operating thousands of scale-out switches in a dynamic field environment is entirely different challenge and it remains to be seen how these switches will perform in a production environment. Temperature variation could be higher in a production environment vs a lab, leading to unanticipated variation in component performance or endurance. Meta's own Llama 3 paper cited  $1 - 2\%$  temperature variations in the datacenter adversely affecting power consumption fluctuations – could such fluctuations affect an entire network fabric in ways that are hard to anticipate?

在动态现场环境中操作数千台横向扩展交换机是完全不同的挑战，这些交换机在生产环境中的表现仍有待观察。相比实验室环境，生产环境的温度变化可能更大，导致组件性能或耐久性出现难以预料的波动。Meta在其Llama3论文中指出，数据中心1-2%的温度变化会对功耗波动产生不利影响——这种波动是否会对整个网络结构造成难以预见的全面影响呢？

One interesting observation is the impact of environmental factors on training performance at scale. For Llama 3 405B, we noted a diurnal  $1 - 2\%$  throughput variation based on time-of-day. This fluctuation is the result of higher mid-day temperatures impacting GPU dynamic voltage and frequency scaling.

During training, tens of thousands of GPUs may increase or decrease power consumption at the same time, for example, due to all GPUs waiting for checkpointing or collective communications to finish, or the startup or shutdown of the entire training job. When this happens, it can result in instant fluctuations of power consumption across the data center on the order of tens of megawatts, stretching the limits of the power grid. This is an ongoing challenge for us as we scale training for future, even larger Llama models.

Source:Meta 来源：元

Even mundane sounding problems like dust in a datacenter are the bane of support technicians who can spend considerable time cleaning fiber ends – of course, CPO switches have either an LC or MPO type front pluggable connector, but what about dust inside of the CPO switch chassis? The  $0.06\%$  unserviceable failure rate sounds

attractive, but such failures have a blast radius of 64 800G ports. This paper is also focused on FR optics based CPO switches, though the next generation of CPO switches will be based on DR optics. These are just a few known unknowns, and there are potentially more unknown unknowns that could come up in field testing.

即使是数据中心灰尘这种看似平淡无奇的问题，也足以让运维技术人员头疼不已——他们常常需要花费大量时间清洁光纤端口。当然，CPO交换机配备了LC或MPO型前插拔连接器，但机箱内部的积尘该如何处理？ $0.06\%$ 的不可修复故障率看似诱人，但此类故障的影响范围可能波及64800个800G端口。本文主要探讨基于FR光学的CPO交换机，而下一代CPO交换机将采用DR光学方案。这些仅是部分已知的潜在问题，现场测试中可能还会暴露出更多未知的隐患。

Indeed, these results have been impactful in terms of convincing those in the industry by delivering tangible reliability data. Our point here is not to create fear, uncertainty or doubt (FUD) but rather to call for even larger scale field testing so that the industry can quickly understand and solve unforeseen problems thereby paving the way for broader CPO adoption, particularly for scale-up networking.

的确，这些成果通过提供具体的可靠性数据，对说服业界起到了关键作用。我们在此并非意在制造恐惧、不确定性与怀疑，而是呼吁进行更广泛的现场测试，以便行业能够迅速发现并解决未知问题，从而为更广泛的CPO应用铺平道路，尤其是在纵向扩展网络领域。

At the end of the day, Nvidia's scale-out CPO product launch is serving as a practice run and pipe-cleaner for the real high-volume deployment. We think deployment will be far more sizable and impactful for scale up given the much more compelling TCO and Performance/TCO benefit for scale-up vs scale-out.

归根结底，英伟达横向扩展式共封装光学产品发布，实则是为真正大规模部署进行的一次实操演练与管道疏通。考虑到纵向扩展方案相比横向扩展在总体拥有成本以及性能/成本效益方面优势显著得多，我们认为纵向扩展领域的部署将更具规模且影响深远。

Moreover - when it comes to scale-out CPO, Rubin Ultra is targeting a launch in 2027 (we think that ends up being late 2027) and the supply chain won't be ready to ship tens of millions of these CPO endpoints to support GPU demand. Even this timeline is too ambitious for Nvidia. This is why the Feynman generation appears to be the focal

此外，关于横向扩展的CPO，Rubin Ultra的目标是在2027年发布（我们认为最终会到2027年底），但供应链届时将无法准备好发货数以千万计的这些CPO端点以满足GPU的需求。即使这个时间表对英伟达来说也太雄心勃勃了。这正是费曼代成为CPO注入英伟达生态系统的焦点所在的原因。

Now let's talk in depth about what CPO is about, the technical considerations, challenges, and state of the ecosystem today.

现在让我们深入探讨CPO究竟是什么、技术考量、面临的挑战以及当前生态系统的发展状况。

# Part 2: CPO Introduction and Implementation

# 第二部分：CPO简介与实现

# What is CPO about and why is everyone so excited?

# 什么是共封装光学？为何它如此令人兴奋？

CPO integrates optical engines directly within the same package or module as high-performance computing or networking ASICs. These optical engines convert electrical signals into optical signals, enabling high-speed data transmission over optical links. Optical links must be used for data communication over distances beyond a few meters, as high-speed electrical communication over copper cannot reach beyond a few meters.

共封装光学将光引擎与高性能计算或网络专用集成电路直接集成在同一封装或模块中。这些光引擎将电信号转换为光信号，实现通过光链路进行高速数据传输。当数据传输距离超过数米时，必须使用光链路进行通信，因为铜缆上的高速电信号传输距离无法超过几米。

Today, most electrical conversion occurs via pluggable optical transceivers. In such cases, an electrical signal will travel tens of centimeters or more from a switch or processing chip through a PCB to a physical transceiver cage at the front plate or back plate of the chassis. The pluggable optical transceiver resides in that cage. The transceiver receives the electrical signal which is reconditioned by an optical Digital Signal Processor ("DSP") chip and then sent to the optical engine components which convert the electrical signal to an optical signal. The optical signal can then be transmitted through optical fibers to the other side of the link where another transceiver undergoes this process in reverse to turn the optical signal into an electrical signal all the way back to the destination silicon.

目前，电光转换主要通过可插拔光收发器实现。在此过程中，电信号从交换机或处理芯片出发，穿过印刷电路板，传输至机箱前面板或后面板的物理收发器笼，传输距离可达数十厘米甚至更长。可插拔光收发器便安装在这个笼中。收发器接收电信号后，经光学数字信号处理器芯片进行重整，随后送至光学引擎组件，将电信号转换为光信号。光信号随后通过光纤传输至链路的另一端，由另一端的收发器执行反向处理，将光信号转换回电信号，最终送达目标硅芯片。

In this process, the electrical signal traverses over a relatively long distance (for copper at least) with multiple transition points before getting to the optical link. This causes the electrical signal to deteriorate and requires a lot of power and complicated circuitry (the SerDes) to drive and recover it. To improve this, we need to shorten the distance the electrical signal needs to travel. This brings us to the idea of “co-packaged optics” where the optical engine that was found in a pluggable transceiver is instead co-packaged with the host chip. This reduces the electrical trace length from tens of centimeters to tens of mm because the optical engine is much closer to the XPU or Switch ASIC. This significantly reduces power consumption, enhances bandwidth density, and lowers latency by minimizing electrical interconnect distances and mitigating signal integrity challenges.

在这一过程中，电信号在抵达光链路之前需穿越相对较长距离（至少对铜缆而言）并经历多个转换节点。这导致电信号质量下降，需要大量功耗及复杂电路（如SerDes）来驱动与恢复信号。为改善此状况，我们需要缩短电信号传输距离。这便引出了"共封装光学"的概念：将原本位于可插拔光模块中的光引擎改为与主控芯片共同封装。此举使光引擎更贴近XPU或交换芯片，将电信号布线长度从数十厘米缩短至数十毫米，从而显著降低功耗、提升带宽密度，并因缩短电互连距离与缓解信号完整性挑战而减少延迟。

The schematic below illustrates a CPO implementation, where there is an optical engine that resides on the same package as the compute or switch chip. Optical engines will initially be on the substrate, with OEs placed on the interposer in the future.

下图展示了共封装光学（CPO）的实现示意图，其中光引擎与计算芯片或交换芯片置于同一封装内。光引擎初期将位于基板上，未来则计划将光电子器件（OE）置于中介层上。

![](images/dfd21485cd9af252257f3ac3e0c1246a5bf7aba890e563093d5835ba6e9922c6.jpg)

Source: SemiAnalysis

![](images/2e09d1ae689a5da4faf90010d92a02309ae6e297bf588b484c6b6b7a81bed4ce.jpg)

Source: SemiAnalysis 来源：SemiAnalysis

Today, the front pluggable optics solution, as illustrated in the diagram below, is ubiquitous. The main takeaway from this diagram is to illustrate that the electrical signal needs to traverse a long distance (15-30cm) across a copper trace or flyover cable before it gets to the optical engine in the transceiver. As discussed above, this also

如今，下图所示的前部可插拔光模块解决方案已无处不在。该图旨在强调，电信号在抵达收发器内的光引擎之前，需要经过铜迹线或架空电缆传输一段较长距离（15-30厘米）。正如前文所讨论的，这也意味着需要长距离（LR）串行解串器来驱动可插拔模块。

![](images/7f19278231bcd6d6386a5e456da513f22f125318a6614f0c18a76ba611e34b02.jpg)  
Source: SemiAnalysis 来源：SemiAnalysis

Additionally, there are intermediate implementations that fall between CPO and traditional front-pluggable optics, such as Near-packaged optics (NPO) and On-Board optics (OBO).

此外，还存在介于CPO与传统前插拔光学器件之间的中间实现方案，例如近封装光学（NPO）和板载光学（OBO）。

In recent years, NPO has emerged as an intermediate step toward CPO. NPO has multiple definitions. NPO is where the OE doesn't sit directly on the ASIC's substrate, but is co-packaged onto another substrate. The optical engine remains socketable and it can be detached from the substrate. An electrical signal will still travel from a SerDes on the XPU package through some copper channel to the Optical Engine.

近年来，近封装光学（NPO）已成为迈向共封装光学（CPO）的中间步骤。NPO有多种定义。在NPO方案中，光引擎并非直接置于专用集成电路（ASIC）的基板上，而是与其他部件共封装至另一基板。光引擎仍采用可插拔设计，可从基板上拆卸。电信号仍需从XPU封装上的串行解串器（SerDes），通过铜质通道传输至光引擎。

![](images/26b25aeaf5ba3be54ca56a6c3f8acb30e15ffed8074e8d28d7e3c66ba9b25527.jpg)

Source: SemiAnalysis

来源：SemiAnalysis

There is also On-Board Optics (OBO), which integrates the optical engine onto the system PCB inside the chassis, positioning it closer to the host ASIC. However, OBO inherits many of the challenges of CPO, while delivering fewer benefits in terms of bandwidth density and power savings. We view OBO as the "worst of both worlds" because it combines the complexity of CPO while inheriting some of the limitations of front-pluggable optics.

板载光模块（OBO）同样将光学引擎集成到机箱内部的系统PCB板上，使其更靠近主控ASIC。然而，OBO继承了共封装光学（CPO）的诸多挑战，同时在带宽密度和节能方面带来的优势较少。我们认为OBO是"两头不讨好"的方案，因为它既具备CPO的复杂性，又继承了前插拔光模块的一些局限性。

![](images/6b2216a553bb1c9fc3fde9417d1aa1734f942d4719463006534af434f1688d56.jpg)

Source: SemiAnalysis

来源：SemiAnalysis

# Co-packaged Copper 共封装铜缆

Another alternative to CPO is "Co-packaged Copper" (CPC). CPC uses copper cabling emerging directly from a connector on substrate. Cables use for CPC are the same cables as flyovers and have the same purpose: to bypass the PCB traces. CPC takes flyover cables further with the socket starting on the package substrate itself. The cables used are twin-axial cables (Twinax cables) that are well insulated to reduce

cross-talk, resulting in significantly lower insertion loss compared to conventional electrical traces. Though this solution still uses copper, it offers a key advantage in signal integrity. CPC could provide a practical path to deploying 448G SerDes so as to allow another scaling of off-package interconnect.

CPO的另一替代方案是"共封装铜缆"。该技术采用从基板连接器直接引出的铜缆布线，所用线缆类型与"飞越"电缆相同，目标都是绕开PCB走线。CPC将"飞越"方案进一步推进，通过让连接器接口直接始于封装基板。采用的双同轴电缆具备良好绝缘特性以减少串扰，相比传统电气走线能显著降低插入损耗。虽然该方案仍使用铜介质，但在信号完整性方面具有关键优势。CPC有望为部署448G SerDes提供可行路径，从而实现芯片外互连的又一次性能升级。

# Luxshare's CPC Interconnect for 512 lanes ASIC

16 connectors (64DP each) co-packages onto an 110x110mm substrate supporting 512 lanes Switching ASIC

- Interposer with 100Ghz+ bandwidth shortens signal path for ultra low loss interconnect  
Fully shielded connector structure provides industry-leading cross-talk performance  
- Compatible with 31 AWG twinax. Larger gauge also possible with alternative connector design

![](images/50df7a8022ac134c8f1ccae40c252f733d32669e4518fcfacc7afad668c39265.jpg)  
Mounting hardware outside of substrate does not drill through-holes where routing are dense

![](images/2910c418ba639aa3d13efb9189854af517af88036752185c53fac9be036e274a.jpg)  
Highest-density CPC system on the market supporting 31 AWG. Maximize implementation potential and minimize substrate trace loss

![](images/c9b48ee4b439c5c484aad4344ad3d33671c4a89bed5a77dd1acfb1a89d6a50eb.jpg)  
Substrate implementation does not require additional reflow of socket or connector

![](images/b1a06a96c9c76742397083525b2b5ff85280a5b930a9d2a0a48e5ec7f3c4198e.jpg)  
Rigid contacts presses into a framed elastomer interposer on the substrate, eliminating any bent pin concern

Source: LuxShare 来源：立讯精密

![](images/cba5d05268fd99e7485a8de781af222a91ad605e64f9d9feaeb6e5baadc2c8fd.jpg)  
Source: Luxshare 资料来源：立讯精密

The challenge with CPC lies in the added complexity of the package substrate. The substrate must route power and signals to thousands of these cables. Despite this challenge, CPC remains significantly simpler than CPO, which still has to overcome a number of manufacturing hurdles across multiple parts of the supply chain. We see CPC as particularly attractive for some short-reach applications such as in-rack scale up connectivity, which we will explore below. By bypassing lossy GCL traces, CPC could be the technology that enables 448G line speeds. CPC is also being looked at very broadly for enabling 448G as signals of this bandwidth experience unacceptable attenuation when running through PCBs.

CPC技术面临的挑战在于封装基板的复杂性增加。基板需为数千条电缆传输电源与信号布线。尽管存在这一挑战，CPC仍远较CPO方案更为简易——后者仍需克服供应链多个环节的制造障碍。我们认为CPC在某些短距应用场景中尤具吸引力，例如机柜内纵向扩展连接，下文将对此展开探讨。通过绕过具有损耗特性的覆铜板走线，CPC或将成为实现448G线速的关键技术。由于该带宽信号在PCB传输中会产生不可接受的衰减，业界正广泛关注CPC在实现448G传输方面的潜力。

# Past obstacles to CPO market readiness: Why only now?

# 过去阻碍CPO市场准备就绪的障碍：为何直到现在？

Despite its technical superiority, CPO has seen very limited real-world adoption due to several challenges that drive up cost. These include: the complexity of packaging (which costs more than the OEs themselves) and manufacturing, reliability and yield concerns, as well as thermal management issues arising from tightly integrated optical and electrical components. Another hang-up is the lack of industry-wide standardization. Additionally, customers are concerned about serviceability which hinders the transition from traditional pluggable optics to CPO solutions.

尽管技术优势明显，但由于多项推高成本的挑战，共封装光学（CPO）在现实应用中的采用仍非常有限。这些挑战包括：封装和制造的复杂性（其成本甚至超过光学引擎本身），以及由此引发的可靠性、良率问题，还有光电组件紧密集成带来的热管理难题。另一个阻碍是缺乏行业通用的标准化规范。此外，客户对可维护性的顾虑也延缓了从传统可插拔光模块向CPO解决方案的过渡。

Another key customer anxiety is that by adopting CPO, they potentially surrender their ability to control costs. It is much easier to squeeze a larger number of transceiver companies on costs than a smaller set of switch vendors.

客户的另一大忧虑是，采用CPO技术可能意味着他们失去了成本控制的能力。相比数量众多的光模块厂商，向数量有限的交换机供应商压价要困难得多。

Meanwhile, pluggable optics—the incumbent technology that CPO would replace—continue to improve and still offers good enough performance for nearly all applications with far less end user anxiety.

与此同时，CPO所要取代的现有技术——可插拔光模块——也在不断改进，其性能对于几乎所有应用场景而言已足够出色，且用户端的顾虑要少得多。

In the remainder of Part 2, we will dive further into the impetus for adopting CPO. We will start with explaining how SerDes scaling is reaching a plateau, making other interface types such as Wide I/O coupled with CPO necessary, and then step into manufacturing considerations and go to market. We will discuss key individual CPO component such as Optical Engines, Fiber Coupling, External Laser Sources and

在本系列的第二部分余下内容中，我们将进一步探讨采用CPO的驱动力。首先，我们将解释为何SerDes的扩展正趋于瓶颈，使得Wide I/O等其他接口类型与CPO的结合成为必要；随后，我们将深入制造考量与市场推广策略。我们还将讨论CPO的关键组件，如光引擎、光纤耦合、外置激光源和调制器。最后，我们将展望CPO提升带宽的发展路线图。

# Evolving beyond DSP-based Transceivers: From LPO to CPO

# 演进超越基于DSP的收发器：从LPO到CPO

DSP Transceivers handle both the transmission and reception of optical signals and contain an "optical engine" (OE) which is responsible for electro-optical conversion. The OE consists of a driver (DRV) and modulator (MOD) to transmit optical signals, and a transimpedance amplifier (TIA) and photodetector (PD) to receive optical signals.

DSP收发器负责光信号的发送与接收，内部包含负责电光转换的“光引擎”。光引擎由驱动器和调制器构成以发送光信号，以及由跨阻放大器和光电探测器构成以接收光信号。

Another important component is the optical DSP chip, which sometimes integrates the Driver and/or TIA into one package. The high frequency electrical signal that is transmitted from the host switching or processing chip needs to travel a relatively long distance over lossy copper traces to reach the transceiver at the front of the server chassis. The DSP is responsible for retiming and reconditioning this signal. It carries out error correction and clock/data recovery to compensate for electrical signal degradation and attenuation as the signal passes from the switch or ASIC silicon through the substrate or other transmission medium. For modulation, in the case of PAM4 Modulation (Pulse Amplitude Modulation with 4 Levels), the DSP maps a binary signal into four distinct amplitude levels in order to increase the number of bits

另一个关键组件是光学DSP芯片，它有时会将驱动器和/或跨阻抗放大器集成到一个封装内。从主机交换或处理芯片发出的高频电信号，需要经过相对较长距离的有损耗铜质走线，才能抵达服务器机箱前端的收发器。DSP负责对此信号进行重新定时和重整。它执行纠错和时钟/数据恢复，以补偿信号从交换机或ASIC芯片通过基板或其他传输介质时的电信号劣化和衰减。在调制方面，以PAM4调制（四级脉冲幅度调制）为例，DSP将二进制信号映射为四个不同的幅度电平，从而增加每个信号传输的比特数，实现更高的比特率和更大的带宽。

![](images/79ddd0b0dcf3228be5dccfd2f71e784eaedd4b5737d934367556cfc843677ea8.jpg)

The DSP chip is one of if not the most power-hungry and expensive components within the transceiver. For an 800G SR8 Transceiver – the DSP accounts for nearly  $\sim 50\%$  of the module's total power consumption, which is why there has been so much focus on getting rid of the DSP.

DSP芯片是收发器中最耗电且最昂贵的组件之一，即使不是最耗电昂贵的也绝对名列前茅。以800G SR8收发器为例，DSP约占模块总功耗的  $50\%$  ，这正是为何业界如此专注于淘汰DSP技术。

![](images/5fb7122377532378cc8724c4e7f37d57e7e279ba60200e2195e99d6b00c58545.jpg)  
Source: Dr. Radha Nagarajan et al.: Recent Advances in Low-Power Digital Signal Processing Technologies for Data Center Applications

来源：Radha Nagarajan 博士等：《数据中心应用中的低功耗数字信号处理技术新进展》

An 18k GB300 Cluster build with a two-layer InfiniBand network will require 18,432 800G DR4 transceivers and 27,648 1.6T DR8 transceivers. The extra cost and power requirements stemming from the use of DSPs can add considerably to the total cost of ownership. Budgeting 6-7W for the 800G DSP and 12-14W for the 1.6T DSP, this would add up to 480kW of DSP power for just the back-end network alone for this entire cluster, or about 1.8kW per server rack. When sourced from premium brandname suppliers, transceivers can account for nearly  $10\%$  of the cluster's total cost of ownership. So - accounting for  $50\%$  of the power draw and  $20 - 30\%$  of the BoM of a typical transceiver - some regard DSPs as public enemy number one of cost and power

使用两层 InfiniBand 网络构建的 18k GB300 集群将需要 18,432 个 800G DR4 光模块和 27,648 个 1.6T DR8 光模块。由于使用 DSP 带来的额外成本和功耗需求，可能大幅增加总体拥有成本。以每个 800G DSP 功耗 6-7W 和每个 1.6T DSP 功耗 12-14W 估算，仅该集群的后端网络将增加 480kW 的 DSP 功耗，即每个服务器机柜约 1.8kW。若采用高端品牌供应商的产品，光模块成本可占集群总拥有成本的近  $10\%$  。考虑到 DSP 在典型光模块中功耗约占  $50\%$  、物料成本占  $20 - 30\%$  ，一些人视其为成本与能效的"头号公敌"。

<table><tr><td colspan="7">GB300 NVL72 Cluster Cost and Power Budget Breakdown, per Rack-Scale 72-GPU Server</td></tr><tr><td></td><td colspan="2">2-Layer Network (up to 14,368 GPUs)</td><td colspan="2">3-Layer Network (up to 746,496 GPUs)</td><td colspan="2">4-Layer Network (up to ~53.7M GPUs)</td></tr><tr><td>Item</td><td>Cost</td><td>Power (W)</td><td>Cost</td><td>Power (W)</td><td>Cost</td><td>Power (W)</td></tr><tr><td>Server</td><td>$4,357,943</td><td>142,000</td><td>$4,357,943</td><td>142,000</td><td>$4,357,943</td><td>142,000</td></tr><tr><td>Optical Transceivers</td><td>$363,125</td><td>4,600</td><td>$499,925</td><td>6,184</td><td>$568,325</td><td>6,976</td></tr><tr><td>Switches</td><td>$208,681</td><td>5,214</td><td>$312,681</td><td>8,014</td><td>$416,681</td><td>11,606</td></tr><tr><td>Fiber, Cables, Software, Others</td><td>$17,723</td><td>0</td><td>$24,338</td><td>0</td><td>$30,953</td><td>0</td></tr><tr><td>Networking</td><td>$589,529</td><td>9,814</td><td>$836,944</td><td>14,198</td><td>$1,015,959</td><td>18,582</td></tr><tr><td>All Others</td><td>$269,152</td><td>281</td><td>$269,152</td><td>281</td><td>$269,152</td><td>281</td></tr><tr><td>Total Power</td><td>$5,216,624</td><td>152,095</td><td>$5,464,039</td><td>156,479</td><td>$5,643,054</td><td>160,863</td></tr><tr><td colspan="7">Power for a Neocloud Giant InifiniBand cluster using X800-Q3400 Back-end switches with 144 ports of 800G Source: SemiAnalysis Networking Model</td></tr></table>

Source: SemiAnalysis AI Networking Model  
来源：SemiAnalysis AI 网络模型

# The Crusade Against DSPs 对抗数字信号处理器的征途

The high cost and power proportion taken up by DSPs has motivated the industry to find technologies that can disintermediate the DSP. The first wave of attack on the DSP was linear pluggable optics (LPO) - which attempt to remove the DSPs altogether and have the SerDes from the switches directly drive the TX and RX optical elements in the transceiver. However, LPO has not yet taken off as DSP Diviner Loi Nguyen correctly predicted in our interview with him back in 2023.

数字信号处理器高昂的成本和巨大的功耗占比，促使业界寻找能够绕开这一环节的技术。首轮冲击来自线性可插拔光学模块（LPO）——这种方案试图完全移除数字信号处理器，让交换机的串行解串器直接驱动光模块中的发射与接收光学元件。然而，正如数字信号处理器领域的先知洛伊·阮在2023年接受我们专访时所准确预言的那样，线性可插拔光学模块至今尚未真正兴起。

DYLAN PATEL·2023年3月8日

Read full story 阅读完整故事  $\rightarrow$

CPO takes the LPO concept to the next step by placing the optical engine on the same package as the compute or switch chip. A key benefit of CPO is that the DSP that was found in the transceiver is no longer required because the distance between the host and the optical engine is so short. CPO also goes further than LPO because it unlocks much greater chip shoreline density by eliminating the need for power and area-hungry LR SerDes in favor of shorter reach SerDes or even clock forwarded wide D2D SerDes in the case of wide I/O interface.

CPO将LPO概念推向新高度，将光引擎与计算或交换芯片置于同一封装内。其核心优势在于：由于主机与光引擎间距极短，不再需要收发器中常见的数字信号处理器。相较于LPO，CPO还能实现更高的芯片边缘密度——通过摒弃高功耗、大面积的远程串行解串器，改用短距串行解串器；在宽I/O接口场景下，甚至可采用时钟前传的宽域芯片间串行解串器。

The oft-cited expression is that CPO has been just around the corner for the last two decades – but why has it failed to take off for so long. Why has the industry preferred to stick with pluggable DSP transceivers?

业界常说，CPO（共封装光学）在过去二十年里一直“即将到来”，但为何至今未能大规模普及？为何行业更倾向于坚持使用可插拔DSP光模块？

One key advantage of pluggable transceivers is their high interoperability. With standard form factors such as OSFP and QSFP-DD and adherence to OIF standards, customers can generally select transceiver vendors independent of switch and server vendors, enjoying procurement flexibility and stronger bargaining power.

可插拔收发器的一个关键优势在于其高度互操作性。由于采用OSFP、QSFP-DD等标准外形尺寸并遵循OIF标准，客户通常可以独立于交换机与服务器供应商来选择收发器供应商，既能享受采购灵活性，又能获得更强的议价能力。

Another huge advantage is field serviceability. Installing and replacing transceivers is simple as they can be unplugged from a switch or server chassis by a pair of remote hands. In contrast, with CPO any failures in the optical engine could render the entire switch unusable. Even serviceable failures could be complicated to troubleshoot and fix. Often, the laser is the most common point of failure, and most CPO implementations now use pluggable external laser source for better serviceability and replaceability, but anxiety remains regarding the failure of other non-pluggable CPO components.

另一个巨大的优势是现场可维护性。安装和更换收发器非常简单，只需通过远程协助即可从交换机或服务器机箱中拔下。相比之下，采用共封装光学（CPO）技术时，光引擎的任何故障都可能导致整个交换机无法使用。即使是可维修的故障，其排查和修复过程也可能十分复杂。激光器通常是最常见的故障点，目前大多数CPO实施方案都采用可插拔的外部激光源，以提升可维护性和可替换性，但对于其他不可插拔CPO组件的故障，仍存在担忧。

# Why CPO? The I/O challenge, BW density, and bottlenecks

# 为何采用共封装光学？I/O挑战、带宽密度与瓶颈

Other than getting rid of power hungry and costly DSPs and minimizing or eliminating the use of LR SerDes, the other huge benefit of adopting CPO is greater interconnect bandwidth density relative to energy consumption.

除了摆脱高功耗且成本昂贵的DSP，尽量减少乃至消除对长距离串行器/解串器的使用外，采用CPO的另一大优势在于其互联带宽密度相对于能耗有显著提升。

Bandwidth density measures the amount of data transferred per unit area or channel, reflecting how effectively limited space can be utilized for high-speed data transmission. Energy efficiency quantifies the energy required to transmit a unit of data.

带宽密度衡量单位面积或每个通道传输的数据量，反映出在有限空间内进行高速数据传输的利用效率。能源效率则量化传输单位数据所需的能量消耗。

Thus, interconnect bandwidth density relative to energy consumption is a very important figure of merit (FoM) when determining the objective quality of a given interconnect. Of course, the optimal interconnect is the one that also fits within distance and cost parameters.

因此，在评估特定互连方案的客观质量时，互连带宽密度相对于能耗的比重是一个极为重要的品质因数（FoM）。当然，最佳的互连方案还需同时满足传输距离和成本参数的要求。

When examining the chart below, a clear trend emerges: this figure of merit degrades exponentially for electrical links as distance increases. Also, moving from purely electrical interfaces to those requiring optical-electrical conversion introduces a substantial drop in efficiency—potentially by an order of magnitude. This drop is caused because it requires energy to drive signals some distance from the chip to the front-panel where the transceiver is. It requires even more energy to power optical DSPs. The figure of merit curve for CPO-based communication lies squarely above pluggables. As indicated in the chart below, CPO offers more bandwidth density per area per energy consumed over the same ranges of distance making it an objectively better interconnect.

观察下图，一个明显的趋势浮现：电互联链路的品质因数随距离增加呈指数级衰减。此外，从纯电接口转向需要光电转换的接口时，效率会出现断崖式下降——降幅可能达到一个数量级。这种下降是因为信号从芯片传输至面板处的收发器需要驱动能耗，而驱动光模块数字信号处理器则需要更多能量。基于共封装光学的通信品质因数曲线完全位于可插拔模块之上。如下图所示，在相同传输距离范围内，共封装光学能以单位能耗和单位面积提供更高的带宽密度，这使其客观上成为更优越的互连方案。

![](images/1f385eed229fc6735294f716fb929c9ffb708a43a3847eef9c63dd5df26c3e24.jpg)  
Source: G Keeler, DARPA 2019, SemiAnalysis

来源：G.凯勒，DARPA 2019，SemiAnalysis

This chart also illustrates the adage "use copper where you can and optical when you must." Shorter reach communication over copper is superior when available. Nvidia embraces this mantra with their rack-scale GPU architectures architected solely for the purpose of pushing the limits of intra-rack density to maximize the number of GPUs that can be networked together over copper. This is the rationale behind the scale-up network architecture used for the GB200 NVL72, and Nvidia is taking this idea even further in their Kyber rack. However - it is only a matter of time until CPO's maturity makes accessing its part of the FoM curve viable for scale-up and worth it from a performance per TCO perspective.

此图表也印证了那句格言："能用铜缆就铜缆，不得不用光缆才光缆"。在可用的情况下，短距离通信采用铜缆更具优势。英伟达在其机架级GPU架构中践行了这一理念，该架构专为突破机架内密度极限而设计，以最大化可通过铜缆互连的GPU数量。这也是GB200 NVL72采用的纵向扩展网络架构背后的逻辑，而英伟达在其Kyber机架中更进一步推行这一理念。然而，随着共封装光学（CPO）技术的成熟，从总体拥有成本（TCO）下的性能角度来看，将其应用于纵向扩展网络并发挥其技术优势只是时间问题。

DYLAN PATEL, WEGA CHU, AND 4 OTHERS

迪伦·帕特尔、韦佳·朱和其他4人

2024年7月17日

Read full story 阅读完整故事

NVIDIA GTC 2025 - Built For Reasoning, Vera Rubin, Kyber, CPO, Dynamo Inference, Jensen Math, Feynman

NVIDIA GTC 2025：为推理而生，Vera Rubin, Kyber, CPO, Dynamo推理，Jensen数学，费曼

DYLAN PATEL, MYRON XIE, AND 5 OTHERS

DYLAN PATEL, MYRON XIE, 和其他 5 人

2025年3月19日

Read full story 阅读完整故事

# Input/Output (I/O) Speedbumps and Roadblocks

# 输入/输出（I/O）瓶颈与障碍

While transistor densities and compute (as represented by FLOPs) have scaled well, I/O has scaled much more slowly, creating bottlenecks in overall system performance: there is only so much usable shoreline available for off-chip I/O as the data that goes off-chip needs to escape over a limited number of I/Os on the organic package substrate.

晶体管密度和计算能力（以浮点运算性能为表征）已实现良好扩展，输入输出接口的扩展速度却远为缓慢，这为整体系统性能制造了瓶颈：当数据需要通过有机封装基板上有限数量的输入输出端口传输至芯片外部时，可用的芯片外接端口资源始终存在物理极限。

Additionally, increasing the signaling speed of each individual I/O is becoming increasingly challenging and power-intensive, further constraining data movement. This is a key reason why interconnect bandwidth has scaled so poorly over the past many decades relative to other computing trends.

此外，提升每个独立I/O的信号传输速度正变得越来越具挑战性且功耗巨大，这进一步制约了数据的流动。这也是为什么相较于其他计算趋势，互连带宽在过去数十年中增长如此缓慢的关键原因。

![](images/6e93232b6abf0d640d68fcea04174af948e295d759debc8d2de5cc9cbbfb462f.jpg)  
Source: Amir Gholami  
来源：阿米尔·古拉米

Off-package I/O density for HPC applications has plateaued due to limitations on the number of bumps in a single flip-chip BGA package. This is a constraint on scaling escape bandwidth.

在单个倒装芯片 BGA 封装中，凸点数量受限于单颗封装的最大尺寸，导致面向高性能计算应用的在封装外输入/输出密度已进入瓶颈期。这成为限制逃逸带宽扩展的一个制约因素。

![](images/7bc96bd0465c45333077f20c3b2a5ff4d72b6d21525658e62f0c29bf556d4d34.jpg)  
Interconnect Scaling for Higher Bandwidth

# 电接口 SerDes 扩展瓶颈

With limited number of I/Os, the way to realize more escape bandwidth is to push the frequency that each I/O signals at. Today, Nvidia and Broadcom are at the leading edge of SerDes IP. Nvidia shipping 224G SerDes in Blackwell which is what enables their blazing fast NVLink. Similarly, Broadcom has been sampling 224G SerDes since late 2024 in their optical DSPs. It's no coincidence that the two companies that ship the most AI FLOPs in the industry also lead in high-speed SerDes IP. This reinforces the fundamental connection between AI performance and throughput, where maximizing data movement efficiency is just as critical as delivering raw compute power.

在I/O接口数量有限的情况下，实现更高逃逸带宽的途径在于提升每个I/O接口的信号传输频率。当前，英伟达与博通在SerDes（串行解串器）IP领域处于领先地位。英伟达在Blackwell平台中已部署224G SerDes，这正是其实现超高速NVLink技术的核心。同样，博通自2024年底开始在其光传输DSP芯片中提供224G SerDes的样品。这两家企业在行业中交付最多AI算力（FLOPs）的同时，又能引领高速SerDesIP的发展，绝非偶然。这再次印证了AI性能与数据吞吐量之间的根本关联——在追求原始计算能力的同时，最大化数据流动效率同样至关重要。

However, it is becoming increasingly challenging to provide higher line speeds at a desirable reach. As frequencies increase, insertion losses rise, as shown in the chart below. We see that losses increase at higher SerDes signaling speeds especially as the signal path lengthens.

然而，在实现理想传输距离的同时提供更高线速正变得日益困难。如图所示，随着频率升高，插入损耗也随之增加。我们观察到，尤其在信号路径延长时，更高SerDes信令速率下的损耗会显著加剧。

![](images/e4c0e2236ba68b0ed643b4f37023c4ed99164b3f6184929ba772e0b4976c36e9.jpg)

# Mandates Development of Optical Interconnects Co-Packaged with ASIC

3 | Broadcom Proprietary and Confidential Copyright © 2023 Broadcom. All Rights Reserved. The term "Broadcom" refers to Broadcom Inc. and/or its subsidiaries.

BROADCASTCOM

Source:Broadcom来源：博通

SerDes scaling is approaching a plateau. Higher speeds can only be sustained over very short distances without additional signal recovery components—which in turn increase complexity, cost, latency, and power consumption. It has been difficult to get to 224G SerDes.

SerDes 的扩展正接近瓶颈。在不增加信号恢复组件的情况下，更高传输速率仅能在极短距离内维持——而这些额外组件会反过来增加系统复杂性、成本、延迟和功耗。实现 224G SerDes 已面临显著挑战。

Looking ahead to 448G SerDes, the feasibility to drive beyond just a few centimeters remains more uncertain. Nvidia is delivering 448G per electrical channel connectivity in Rubin by using a bi-directional SerDes technique. Achieving true 448G unidirectional SerDes will require further development. We may need to move to higher orders of modulation such as PAM6 or PAM8 instead of the PAM4 modulation which has been prevalent since the 56G SerDes era. Using PAM4, which encodes 2 bits per signal, to get to 448G will require a baud rate of 244Gbaud that is likely untenable due

展望未来的448G SerDes，其有效传输距离能否突破数厘米范围仍存在较大不确定性。英伟达通过采用双向SerDes技术，计划在Rubin平台实现每通道448G的电互连。但要实现真正的单向448G SerDes仍需进一步技术突破。我们可能需要采用更高阶调制方案（如PAM6或PAM8）来替代自56G SerDes时代以来主流的PAM4调制。若沿用每信号编码2比特的PAM4调制，达到448G速率将需要244Gbaud的波特率，而这很可能因功耗过高和插入损耗过大而难以实现。

# SerDes Scaling Plateau as a Roadblock for Scaling NVLink SerDes扩展瓶颈成为NVLink扩展的障碍

In the NVLink protocol, bandwidth in NVLink 5.0 has increased more than 11x compared to NVLink 1.0. However, this growth has not come from a significant increase in lane count, which has only risen slightly from 32 lanes in NVLink 1.0 to 36 lanes in NVLink 5.0. The key driver of scaling has been a 10x increase in SerDes lane speed, from 20G to 200G. In NVLink 6.0, however, Nvidia is expected to stay on 200G SerDes, meaning it will have to deliver a doubling in lane count - it delivers on this cleverly by using bi-directional SerDes to effectively double the number of lanes while using the same number of physical copper wires. Beyond this, scaling either SerDes speed and overcoming limited shoreline availability to fit more lanes lane count will become increasingly difficult and total escape bandwidth will be stuck.

在NVLink协议中，NVLink5.0的带宽相比NVLink1.0增加了超过11倍。然而，这种增长并非源于通道数量的显著增加——通道数仅从NVLink1.0的32条略微提升至NVLink5.0的36条。实现规模扩展的关键驱动力在于SerDes通道速度提升了10倍，从20G提高到200G。但在NVLink6.0中，英伟达预计将维持200G的SerDes速度，这意味着必须通过倍增通道数量来实现性能突破——该公司巧妙地采用双向SerDes技术，在保持相同物理铜线数量的同时，有效实现了通道数的翻倍。超过这一阶段后，无论是继续提升SerDes速度，还是克服有限布线空间以容纳更多通道，都将变得越来越困难，整体输出带宽将遭遇瓶颈。

Scaling escape bandwidth is critical for companies at the leading edge where throughput is a differentiator. For Nvidia, whose NVLink scale up fabric is an important moat, this roadblock could make it easier for competitors such as AMD, and

扩展逃逸带宽对于处于领先地位、吞吐量是关键竞争优势的企业至关重要。对于英伟达而言，其NVLink横向扩展架构是一道重要的护城河，而这一瓶颈可能让AMD和超大规模云服务提供商等竞争对手更容易迎头赶上。

<table><tr><td colspan="9">NVLink Speeds</td></tr><tr><td></td><td>Calculation</td><td>NVLink 1.0</td><td>NVLink 2.0</td><td>NVLink 3.0</td><td>NVLink 4.0</td><td>NVLink 5.0</td><td>NVLink 6.0</td><td>NVLink 6.0 vs. NVLink 1.0 Multiple</td></tr><tr><td>Year</td><td></td><td>2014</td><td>2017</td><td>2020</td><td>2022</td><td>2024</td><td>2026</td><td></td></tr><tr><td>Link Number</td><td>(a)</td><td>4</td><td>6</td><td>12</td><td>18</td><td>18</td><td>18</td><td>4.5x</td></tr><tr><td>Lane Number per Link</td><td>(b)</td><td>8</td><td>8</td><td>4</td><td>2</td><td>2</td><td>4</td><td>0.5x</td></tr><tr><td>Total Lane</td><td>(a)*(b)=(c)</td><td>32</td><td>48</td><td>48</td><td>36</td><td>36</td><td>72</td><td>2.3x</td></tr><tr><td>Data Rate per Lane (Gb/s)</td><td>(d)</td><td>20</td><td>25</td><td>50</td><td>100</td><td>200</td><td>200</td><td>10.0x</td></tr><tr><td>Total Bidirectional Bandwidth (GB/s)</td><td>((c)*(d))/8</td><td>160</td><td>300</td><td>600</td><td>900</td><td>1,800</td><td>3,600</td><td>22.5x</td></tr></table>

Source: Nvidia, SemiAnalysis  
来源：英伟达，半导体分析公司

![](images/b5309798cdd88bca8305dffab3f05a387aff7b5e703d3d5ed3022e9150d1df0d.jpg)  
Source: Nvidia, SemiAnalysis  
来源：英伟达，SemiAnalysis

The solution to this dilemma – or put another way the necessary compromise – is to shorten the electrical I/O as much as possible and offload data transfer to optical links as close to the host ASIC as possible to achieve higher bandwidths. This is why CPO is considered the “holy grail” of interconnect. CPO allows optical communication to happen on the ASIC package, whether via the substrate or the interposer. Electrical signals only need to travel over a few millimeters through the package substrate, or ideally an even shorter distance through a higher quality interposer, rather than tens of

解决这一困境的方法——或者说是必要的折衷方案——在于尽可能缩短电气 I/O 传输距离，并将数据传输任务转移到尽可能靠近主机 ASIC 的光学链路上，以实现更高带宽。这正是为何共封装光学（CPO）技术被视为互连领域的“终极方案”。CPO 使得光学通信能够在 ASIC 封装层面上实现，无论是通过封装基板还是中介层。电信号仅需在封装基板中传输数毫米距离，若采用质量更优的中介层甚至能实现更短传输路径，从而彻底摆脱传统铜覆层压板（CCL）数十厘米长的高损耗传输方式。

The SerDes can instead be optimized for shorter reach which needs much less circuitry than equivalent long reach SerDes. This makes it easier to design while consuming less power and silicon area. This simplification makes higher-speed SerDes easier to implement and extends the SerDes scaling roadmap. Nonetheless, we remain constrained by the traditional bandwidth model, where bandwidth density continues to scale in proportion to SerDes speed.

SerDes 可以针对短距离传输进行优化，这比同等长距离 SerDes 所需的电路要少得多。这使得设计更简单，同时消耗更少的功耗和硅面积。这种简化使得更高速率的 SerDes 更易于实现，并延伸了 SerDes 的扩展路线图。尽管如此，我们仍然受限于传统的带宽模型，其中带宽密度继续与 SerDes 速度成比例地扩展。

To achieve much higher B/W density, wide I/O PHYs are a better option over extremely short distances, offering better bandwidth density per power consumed than SerDes interfaces. Wide I/Os also come at the cost of a much more advanced package. However, in the case of CPO, this is a moot point: the packaging is already highly advanced, so integrating wide I/O PHYs adds little to no additional packaging complexity.

要在极短距离内实现更高的带宽密度，宽I/O PHY是比SerDes接口更优的选择，其单位功耗下的带宽密度表现更佳。不过，宽I/O的实现需要依赖更先进的封装技术。而在CPO技术中，这已不成问题：由于封装本身已高度先进，集成宽I/O PHY几乎不会增加额外的封装复杂度。

# Wide I/O vs SerDes

# 宽输入/输出与串行器/解串器

Once there is no longer a requirement to drive electrical signals to relatively long distances, we can escape serialized interfaces altogether by using wide interfaces that offer much better shoreline density over short distances.

一旦不再需要将电信号传输至相对较远的距离，我们便可通过采用宽接口完全摆脱串行化接口，这类宽接口在短距离内能提供远优于前者的海岸线密度。

One such example is with UCIe interface. UCIe-A can offer up to  $\sim 10$  Tbit/s/mm of shoreline density, which is designed for advanced packages (ie. chiplets interfacing via an interposer with sub-2mm reach). On a long edge of a reticle sized chip this is up to 330 Tbit/s (41TByte/s) of off-package bandwidth. This is 660 Tbit/s of bi-directional bandwidth off of both edges. This compares to Blackwell which only has 23.6 Tbit/s of off-package BW, equivalent to around 0.4 Tbit/s/mm of shoreline density, which is a big difference.

其中一个例子是 UCIe 接口。UCIe-A 可提供约 10 Tbit/s/mm 的海岸线密度，专为先进封装设计（即通过中介层互联的芯粒，连接距离小于  $2\mathrm{mm}$ ）。在光罩尺寸芯片的长边上，这可实现高达 330 Tbit/s（41TByte/s）的封装外带宽。若考虑芯片两侧边缘，双向带宽可达 660 Tbit/s。相比之下，Blackwell 仅具备 23.6 Tbit/s 的封装外带宽，相当于约 0.4 Tbit/s/mm 的海岸线密度，两者差距显著。

![](images/4423e4b215d134eb9bb444185e3ae9d2d3eb8b067677235aa2dc3a81f39a077c.jpg)  
Source: SemiAnalysis 来源：SemiAnalysis

<table><tr><td colspan="6">Shoreline Density Comparison</td></tr><tr><td>Location</td><td>PHY Interface</td><td>Interface Type</td><td>Edge Dimensions (mm)</td><td>Bi-directional B/W (TB/s)</td><td>B/W Density (Tbps/mm)</td></tr><tr><td>North+South</td><td>HBM3E PHY</td><td>Wide</td><td>101.2</td><td>8.0</td><td>0.6</td></tr><tr><td rowspan="4">East + West</td><td>NVLink5</td><td rowspan="4">Serialized</td><td></td><td>1.8</td><td rowspan="3"></td></tr><tr><td>NVLink-C2C</td><td></td><td>0.9</td></tr><tr><td>PCIe Gen 6</td><td></td><td>0.3</td></tr><tr><td>Total off-package B/W</td><td>65.0</td><td>3.0</td><td>0.4</td></tr><tr><td>semianalysis</td><td>Nvidia HBI</td><td>Wide</td><td>32.5</td><td>10.0</td><td>2.5</td></tr></table>

Source: SemiAnalysis 来源：SemiAnalysis

Of course – this is not a like-for-like comparison as these off-package PHYs are needed to drive a long distance. If anything, this is the very point that is being illustrated: with CPO, reach is no longer a consideration as signals are not being driven long distances electrically. At bandwidth densities of 10 Tbit/s/mm, the bottleneck is no longer on the electrical interface but at other parts of the link, namely

当然——这并不是一种直接的比较，因为这些片外物理层芯片被用于驱动长距离传输。这恰恰说明了关键点：采用共封装光学（CPO）技术后，传输距离不再需要纳入考量，因为信号无需通过电学方式驱动长距离传输。在带宽密度高达10 Tbit/s/mm时，瓶颈不再出现在电气接口，而是转移到链路其他部分，即光纤另一侧能承载多大带宽。

Getting to this constraint is an end state very far away from today's reality and the OE will have to share an interposer with the host. Integrating CPO on the interposer itself is even farther off on the roadmap than reliably integrating OEs on the substrate. PHY performance on the substrate is of course inferior with UCIe-S offering about 1.8Tbit/s/mm of shoreline density. This is still a significant uplift over what we believe 224G SerDes offers at  $\sim 0.4$  Tbit/s/mm.

达到这一限制是一个远非当前现实可及的终极状态，且光学引擎必须与主机共享互连基板。在互连基板上集成共封装光学的技术路线，甚至比在基板上可靠集成光学引擎的实现路径更为遥远。当然，基板上的物理层性能相对较弱，UCIe-S标准仅能提供约1.8T比特/毫米的海岸线密度。但相比我们估算的224G串行器-解串器技术约0.4T比特/毫米的密度，这仍然是显著提升。

However, Broadcom and Nvidia are persisting with electrical SerDes on their roadmap despite the advantages a wide interface offers. The primary reason is they believe they can still scale SerDes and that they need to design for copper especially as adoption for optics is slow. It also appears more likely that hybrid co-packaged copper and co-packaged optics solutions will be here to stay, requiring them to optimize for both. This approach is taken so as to eliminate the need for multiple tape-outs for different solutions.

然而，博通和英伟达尽管认识到宽接口的优势，仍在产品路线图中坚持电气化SerDes技术。主要原因是他们认为SerDes技术仍有提升空间，且需重点适配铜缆方案——尤其是在光学技术普及缓慢的背景下。更可能的情况是，铜缆与光学共封装并存的混合方案将长期存在，迫使厂商必须同时优化两种技术路径。这种做法旨在避免为不同解决方案进行多次流片，从而降低成本与复杂度。

Link resiliency and reliability are other very important driving factors of CPO technology. In large AI clusters, link downtime is a significant contributor to overall cluster availability, and even small improvements in link availability and stability provides large return on infrastructure investment.

链路韧性和可靠性是CPO技术的另外两个重要驱动因素。在大型人工智能集群中，链路停机时间对整体集群可用性有着显著影响，即便只是略微提升链路可用性与稳定性，也能为基础设施投资带来巨大回报。

Today, in a large-scale AI cluster approaching 1M links with pluggable modules, there can be dozens of link interruptions per day. Some of these are 'hard' failures as a result of component failures or hardware quality, while many of these are 'soft' failures resulting from a diversity of root causes that results from the inherent complexity and variability of pluggable-based solutions. There is a long tail of failure modes, including but not limited to signal integrity issues and variation, connector and wirebond quality, contamination on components and pins, noise injection, and other transient effects. There is little correlation with component failures.  $80\%$  of optical modules that are returned due to some link failure are 'no trouble found'.

如今，在一个使用可插拔模块、接近百万条连接的大型人工智能集群中，每天可能出现数十次链路中断。其中一些是“硬”故障，源于组件损坏或硬件质量问题；而许多则是“软”故障，其根本原因多种多样，这些故障源于可插拔解决方案固有的复杂性和可变性。故障模式存在一条长尾，包括但不限于信号完整性问题与变化、连接器和引线键合质量、组件及引脚污染、噪声注入以及其他瞬态效应。这与组件故障几乎没有关联。在因链路故障而退回的光模块中， $80\%$ 是“未发现故障”的。

CPO significantly reduces the inherent complexity and variability of the high-speed signal paths in large-scale AI networks by:

CPO通过以下方式显著降低了大规模AI网络中高速信号路径的固有复杂性与不确定性：

- Significantly reducing the number of components in the optical interface. High levels of integration at both the photonic level and chip/package level reduce the complexity for critical high-speed assemblies and improve the reliability and yield at the system level. The number of E/O interfaces is also reduced, thereby

显著减少光接口中的元件数量。光子和芯片/封装层面的高度集成，降低了关键高速组装的复杂性，并提升了系统级的可靠性和良率。电光接口的数量也相应减少，从而最大程度地减少了各接口的功率损耗。

Significantly improving the signal integrity of the host electrical interface between the host ASIC (e.g. switch) and the optical engine. Insertion losses, reflections and other non-linear impairments are significantly reduced by packaging the optical engine on the first level package with very well defined and deterministic design rules and manufacturing tolerances

显著改善主机ASIC（如交换机）与光引擎之间主机电气接口的信号完整性。通过将光引擎封装在首次层级封装上，并采用定义明确、确定性的设计规则和制造公差，插入损耗、反射及其他非线性损伤大幅降低。

Reducing the port-to-port variation in high-speed signal path across the switch, which adds overhead and complexity to DSP signal processing, host and module equalization, host and module firmware and link optimization algorithms. All pluggable module solutions, and the host SerDes, must be designed to accommodate this variation in per-port performance which leads to complexity and points of failure

降低交换机内高速信号路径的端口间差异——这种差异会增加数字信号处理器信号处理、主机与模块均衡、主机与模块固件及链路优化算法的开销与复杂度。所有可插拔模块方案及主机串行器/解串器均需设计成能够适应这种端口性能差异，而这正是导致系统复杂性提升与故障隐患增多的根源。

Removing the 'human' element of optical link provisioning. A CPO switch or optical engine is fully assembled and tested 'known-good' out of the factory and does not require significant on-site operations to provision the optics in the switch, which can lead to installation variation, damage, contamination, and compatibility issues between systems and optical modules.

消除光链路部署中的人为干预因素。CPO交换机或光学引擎出厂时便已完成全面组装与测试，达到“确认良好”状态，无需在交换机现场进行复杂的光学器件部署操作，从而有效避免因人为安装差异、设备损伤、污染问题以及系统与光模块之间的兼容性冲突。

# Part 3: Bringing CPO to Market and deployment challenges

# 第三部分：推动CPO市场化与部署挑战

# CPO optical engine manufacturing considerations and go to market

# CPO光引擎制造考量与市场布局

CPO has not yet been manufactured at quantities commensurate with wide-scale adoption. Broadcom was the only vendor to have shipped production systems featuring CPO, with its Bailly and Humboldt switches, but now Nvidia is joining the fray. These have been shipped at very low volumes. CPO introduces many new manufacturing processes and significant manufacturability challenges.

Understandably, given the immaturity of the supply chain and lack of data on reliability, customers are also reluctant to take the plunge in adopting the technology.

CPO尚未实现与大规模应用相匹配的产量。博通曾是唯一出货CPO量产系统的供应商（搭载其Bailly与Humboldt系列交换机），如今英伟达正加入这一赛道。这些产品的出货量目前仍处于极低水平。CPO引入了诸多新型制造工艺，并带来显著的可制造性挑战。由于供应链尚未成熟且缺乏可靠性数据，客户对贸然采用该技术持审慎态度也在情理之中。

For CPO to gain traction, an industry leader must invest in shipping these products, driving the supply chain to develop scalable manufacturing and testing processes. Nvidia is the one taking the plunge and their intention is to get the supply chain ready, identify and work out the issues, and prepare datacenter operators for what we think will be the 'killer' application: Scale-up networking. There are a few key components and considerations to focus on regarding CPO, all of which have implications on

要使共同封装光学器件（CPO）获得广泛应用，行业领导者必须投资并推出这些产品，驱动供应链开发可扩展的制造与测试流程。英伟达正率先投入这一领域，其目标在于让供应链做好准备，识别并解决相关问题，并为数据中心运营商迎接我们认为是"杀手级"应用——横向扩展网络——做好铺垫。关于CPO，有几个关键组件和考量因素需要重点关注，这些都将对性能和可制造性产生影响。它们包括：

1. Host and Optical Engine packaging

主机与光引擎封装

2. Fibers and Fiber coupling

光纤与光纤耦合

Laser Sources and Wavelength Multiplexing

激光源与波长复用

4. Modulator Type

调制器类型

# Host and Optical Engine Packaging

# 主机与光引擎封装

As the name suggests, "Co-packaged optics", is fundamentally a packaging and assembly challenge.

顾名思义，“共封装光学器件”本质上是一项封装和组装的挑战。

An optical engine has both optical and electrical components. The photodetector and modulators are optical components contained in the contained in the "PIC" (photonic integrated circuit). The Driver and Transimpedance Amplifier are electrical circuitry contained in the "EIC" (electric integrated circuit). The PIC and EIC need to be integrated for the OE to function. Multiple packaging methods exist to accomplish

光引擎包含光学和电气组件。光电探测器和调制器是位于“光子集成电路”（PIC）中的光学组件。驱动器和跨阻放大器则是位于“电子集成电路”（EIC）中的电路组件。光引擎的正常运行需要 PIC 与 EIC 的集成。目前已存在多种实现这种 PIC-EIC 集成的封装方法。

![](images/6f47cd1b16bbd7a89c7db3f8162f8c38eaf4e2c6b52e436bc955306e3c375929.jpg)  
Source: ID TechEx 来源：ID TechEx

Optical engines can be monolithic by having both the PIC and EIC manufactured on the same silicon wafer. Monolithic integration is the most elegant approach in terms of parasitics, latency, and power. This is the approach taken by Ayar Labs for their second-gen TeraPHY chiplet (though their next-gen chiplet does pivot to TSMC COUPE). GlobalFoundries, Tower and Advanced Micro Foundry are foundries that can offer a monolithic CMOS and SiPho process. However, monolithic processes stop at geometries below around 35nm as photonics processes cannot scale like traditional CMOS. This limits the EIC's capabilities, especially with the higher lane speeds expected in CPO systems. Despite the inherent simplicity and elegance, this makes monolithic integration a dealbreaker for scaling. This is why Ayar Labs is also moving

光引擎可以通过在同一硅片上制造 PIC 和 EIC 来实现单片集成。在寄生参数、延迟和功耗方面，单片集成是最为优雅的方案。这正是 Ayar Labs 第二代 TeraPHY 芯粒所采用的策略（尽管其下一代芯粒已转向台积电 COUPE 技术）。格罗方德、高塔半导体和先进微制造公司等代工厂能够提供单片 CMOS 与硅光工艺。然而，由于光子学工艺无法像传统 CMOS 工艺那样微缩，单片工艺的制程节点通常止步于 35 纳米以下。这种限制尤其影响 EIC 在 CPO 系统中应对更高通道速率的能力。尽管单片集成方案本身简洁优雅，但这种缩放局限性使其难以成为规模化应用的理想选择。这也是为何 Ayar Labs 正将其技术路线转向异构集成光引擎，以实现进一步的性能扩展。

Heterogenous integration is becoming the mainstream approach which involves fabricating the PIC using a SiPho process and integrating that with an EIC from a CMOS wafer through advanced packaging. Various packaging solutions exist, with more advanced packaging solutions delivering higher performance. Among them, 3D integration offers the best bandwidth and energy efficiency. A big issue when it comes to EIC to PIC communication is parasitics which erodes performance. Reducing trace length drastically reduces parasitics and therefore coupling efficiency: 3D integration is the only way to reach the performance goals of CPO from a bandwidth and power perspective.

异构集成正成为主流方法，它涉及使用硅光工艺制造光子集成电路，并通过先进封装与来自CMOS晶圆的电子集成电路进行集成。目前存在多种封装解决方案，其中更先进的封装方案能提供更高的性能。在这些方案中，三维集成能够提供最佳的带宽和能源效率。电子集成电路与光子集成电路通信时的一个主要问题是寄生效应会降低性能。大幅缩短走线长度能显著减少寄生效应，从而提高耦合效率：从带宽和功耗的角度来看，三维集成是实现共封装光学性能目标的唯一途径。

# TSMC COUPE is emerging as the integration option of choice

# 台积电的 COUPE 正逐渐成为备受青睐的集成方案选择。

TSMC is racing ahead as the foundry partner of choice for the next generation of OEs for both the fabulous giants and startups. The first high-volume products featuring CPO

endpoints are being introduced under the name “COUPE” - short for “Compact Universal Photonic Engine”. This includes the fabrication of EICs and PICs, as well as heterogeneous integration under TSMC's COUPE solution. Nvidia proudly displayed their COUPE optical engines at GTC 2025, and these will be the first COUPE products to ship. Broadcom is also adopting COUPE for their future roadmap, despite having existing generations of their OEs with other supply chain partners. As mentioned earlier, Ayar Labs, who has previously relied on Global Foundries' Fotonix platform for monolithic optical engines, now also has COUPE on their roadmap.

台积电正迅速崛起，成为无晶圆厂巨头和初创企业下一代光引擎的首选晶圆代工合作伙伴。首批采用CPO端点的量产产品以“COUPE”之名问世，这是“紧凑型通用光子引擎”的简称。该方案涵盖电芯片和光芯片的制造，以及在台积电COUPE解决方案下的异质集成技术。英伟达在GTC2025大会上自豪地展示了其COUPE光引擎，这些将成为首批上市的COUPE产品。尽管博通现有的光引擎世代是与其它供应链伙伴合作开发的，其未来技术路线图也已确定采用COUPE方案。如前所述，曾依赖格罗方德Fotonix平台制造单片式光引擎的Ayar Labs，如今也将COUPE纳入了其发展规划。

Unlike its dominance in traditional CMOS logic, TSMC previously had a limited presence in silicon photonics, where Global Foundries and Tower Semi were the preferred foundry partners. However, in recent years, TSMC has been quickly catching up when it comes to their photonic capabilities. TSMC also brings its unquestionable strength in leading edge CMOS logic for the EIC component, as well as its leading packaging capabilities – TSMC is the only foundry that has successfully demonstrated die-to-wafer hybrid bonding capabilities at reasonable scale, having shipped various AMD hybrid bonded chips in volume. Hybrid bonding is a more performant approach to bond the PIC and EIC, though it does comes with a significantly higher cost. Intel is working to develop a similar capability but has faced significant challenges in

台积电在硅光子领域虽不及其在传统CMOS逻辑中的统治地位，先前市场份额有限，而格芯和Tower Semi曾是首选的代工合作伙伴。然而近年来，台积电在其光子能力方面正快速追赶。台积电还凭借其在前沿CMOS逻辑技术上的无可争议优势，为电子集成电路（EIC）组件带来竞争力，同时拥有领先的封装能力——台积电是唯一一家成功以合理规模展示芯片到晶圆混合键合技术并已大规模出货多种AMD混合键合芯片的代工厂。混合键合是连接光子集成电路（PIC）与电子集成电路的更高效方法，尽管成本显著更高。英特尔正致力于开发类似能力，但在该技术的开创过程中面临重大挑战。

Overall, TSMC has now become a very key player in CPO despite its previously weaker standalone SiPho capabilities. Like other major players, TSMC aims to capture as much of the value chain as possible. By adopting TSMC's COUPE solution, customers effectively commit to using TSMC-manufactured PICs, as TSMC does not package SiPho wafers from other foundries. Many CPO focused companies have indeed pivoted decisively towards making TSMC's COUPE as part of their go to market solution for the next few years.

总而言之，尽管台积电（TSMC）此前在独立硅光（SiPho）能力方面较为薄弱，但如今它已在共封装光学（CPO）领域成为一个关键参与者。与其他主要厂商一样，台积电的目标是尽可能占据价值链的更多环节。通过采用台积电的COUPE解决方案，客户实际上承诺使用台积电制造的硅光子集成芯片（PICs），因为台积电不封装其他代工厂的硅光子晶圆。事实上，许多专注于CPO的公司已明确转变方向，将台积电的COUPE作为其未来几年上市解决方案的重要组成部分。

# 3D Optical Engine (OE) for Next-Gen Communication

Optics is crucial for rapid and reliable data transmission and lowering network power consumption for AI  
EIC-on-PIC stacked using the SolC-X process (COUPETM*) offers unparalleled interconnect density while maintaining optimal system power  
We will enable COUPE in pluggable in '25, followed by COUPE on substrate in a CoWoS CPO with a 2x reduction in power and a 10x reduction in latency in '26  
COUPE on CoWoS interposer for another 5x reduction in power and 2x reduction in latency is being explored

Pluggable (OSFP**)  
1.6Tbps OE on Substrate in 2025

![](images/bc09ba01a1c5b6084ce092ea8c1e07c7bb48ff5189664180cc8c2349172b0abc.jpg)

Power:

1X

Latency:

1X

COUPE: Compact Universal Photonic Engine  
* OSFP: Octal Small Form Factor Pluggable

© 2024 TSMC, Ltd

CPO with Switch  
6.4Tbps OE on Substrate in 2026

![](images/0a6f54b2a872513efbe1b8564ee1df5e3ec5a7e84b133a48514ab0580083015b.jpg)

![](images/69ca45e73c1541370325743512781c8f66c6266f0aae2e95aaad2ca2220b1e4a.jpg)

CPO with XPU

12.8Tbps OE on Interposer in Pathfinding

![](images/08327a7e12c6f817b65ae85ae809237c1b1a8a26a268f47ec8cc479551d9a59c.jpg)

$< {0.1X}$

<0.05X

Source: TSMC

来源：台积电

Die fabrication: TSMC offers a comprehensive suite of solutions for die fabrication. The EIC is manufactured on the N7 node, integrating high-speed optical modulator drivers and TIAs. It also incorporates heater controllers to enable functions such as wavelength stabilization. The PIC, on the other hand, is fabricated on the SOI N65 node, and TSMC provides extensive support for photonic circuit design, photonic layout design and verification, as well as simulation and modeling of photonic circuits (which covers aspects such as RF, noise, and multi-wavelength).

晶圆制造：台积电提供全套晶圆制造解决方案。电子集成电路（EIC）采用N7制程节点制造，集成了高速光调制器驱动器和跨阻放大器（TIA）。同时，该设计还包含加热控制器，以实现波长稳定等功能。另一方面，光子集成电路（PIC）采用SOI N65制程节点制造，台积电为光子电路设计、光子布局设计与验证，以及光子电路仿真与建模（涵盖射频、噪声和多波长等方面）提供全面支持。

EICs and PICs are bonded using the TSMC-SoIC-bond process. As we mentioned previously, longer trace lengths mean more parasitics, which degrades performance. TSMC's SoIC is a bumpyless interface offering the shortest trace length possible without being monolithic and is therefore the most performant possible way to heterogeneously integrate the EIC and PIC. As shown below, at iso-power, SoIC based

EIC和PIC采用台积电SoIC键合工艺进行接合。如前所述，更长的走线意味着更多寄生效应，这会降低性能。台积电SoIC是一种无凸点接口，在非单片集成方案中提供了最短的走线长度，因此是实现EIC与PIC异质集成的最佳性能方案。如下图所示，在同等功耗条件下，基于SoIC的光引擎其带宽密度是采用凸点集成的光引擎的23倍以上。

TABLE I. COMPARISON OF 3D INTEGRATION OF MULTIPLE WAVELENGTH SYSTEM WITH uBUMP AND SOIC  

<table><tr><td colspan="2"></td><td>μbump</td><td>SolC</td></tr><tr><td colspan="2">Pitch</td><td>1x</td><td>&lt;0.25x</td></tr><tr><td colspan="2">Bond array per MRM unit</td><td>4 x 3</td><td>5 x 4</td></tr><tr><td colspan="2">MRM density</td><td>1x</td><td>&gt;10.7x</td></tr><tr><td rowspan="2">Iso-power</td><td>Speed</td><td>1x</td><td>2.2x</td></tr><tr><td>BWD</td><td>1x</td><td>&gt;23x</td></tr></table>

Source: TSMC 来源：台积电

COUPE supports the whole optical engine design and integration process. For optical I/O, it supports  $\mu$  Lens design, enabling the integration of micro-lenses at the wafer or chip level, as well as optical I/O path simulations covering mirrors,  $\mu$  Lenses, grating couplers (GC), and reflectors. For 3D stacking, it supports 3D floorplanning, SoIC-X/TDV/C4 bump layout implementation, interface physical checking, and high-frequency channel model extraction and simulation. To ensure seamless development, the company provides a complete PDK and EDA workflow for COUPE design and verification, enabling designers to implement their technologies efficiently.

COUPE支持整个光学引擎设计与集成流程。针对光学输入输出，它支持微透镜设计，可在晶圆或芯片层面实现微透镜集成，并涵盖镜面、微透镜、光栅耦合器及反射器在内的光学输入输出路径仿真。在三维堆叠方面，该工具支持三维布局规划、SoIC-X/TDV/C4凸块布局实施、接口物理检查，以及高频通道模型提取与仿真。为确保开发流程无缝衔接，公司为COUPE设计与验证提供完整的工艺设计套件和电子设计自动化工作流程，助力设计人员高效实现技术落地。

Coupling: As we will detail more later, there are two main coupling methods - grating coupling (GC) and edge coupling (EC). COUPE uses one common EIC on PIC bumpless stacking structure for both GC and EC. However, the COUPE-GC structure will distinctively use Silicon lens (Si lens) and MR (metal reflector), while COUPE-EC will uniquely have EC facet (for terminating EC to fiber). In the case of GC, the Si lens is designed on a  $770\mu \mathrm{m}$  silicon carrier (Si-carrier) and the MR is positioned directly underneath the GC, along with the optimization dielectric layers required for optical performance. The Si-carrier is then WoW (wafer-on-wafer) bonded to a CoW (chip-on-wafer) wafer.

耦合方式：正如我们稍后将详细阐述，主要有两种耦合方式——光栅耦合（GC）和边缘耦合（EC）。COUPE在PIC无凸点堆叠结构上采用单一通用EIC，同时支持GC和EC。但COUPE-GC结构将特别采用硅透镜（Si透镜）和金属反射器（MR），而COUPE-EC则独有EC端面（用于将EC端接至光纤）。对于GC情形，硅透镜设计在  $770\mu \mathrm{m}$  硅载体（Si载体）上，MR直接置于GC正下方，同时配备实现光学性能所需的优化介电层。该硅载体随后通过晶圆对晶圆（WoW）键合工艺与芯片对晶圆（CoW）晶圆接合。

![](images/fc801da814d21e0aea1aee22b8f48bf04208760ecb7a30b929e56b881f1eeb0a.jpg)  
Source: TSMC 来源：台积电

![](images/70e1348a9337681a88803c17ec50e486f7bddd25ebf67556bbb3beb16fa7ef03.jpg)  
Source:TSMC 来源：台积电

Fiber Attach Unit (FAU): The FAU needs to be co-designed according to the optical path of COUPE. The purpose of the FAU is to couple the light from Si lens into the optical fiber at low insertion loss. The manufacturing difficulty increases as number of I/O increases, but development time and costs are reduced if industry can adhere to specific standards. Overall, each component requires an optimized design to achieve the best optical performance.

光纤接入单元 (FAU): FAU 需根据 COUPE 的光路进行协同设计。其目的是以低插入损耗将硅透镜的光耦合到光纤中。随着 I/O 数量的增加, 制造难度也相应提升, 但如果业界能遵循特定标准, 则能缩短开发时间并降低成本。总体而言, 每个组件都需要优化设计, 以实现最佳光学性能。

![](images/f4a796a3141e816cead8f5562051542acd06aa4db93e1b6b1d1d079203b3fae9.jpg)  
Source: TSMC 来源：台积电

Product roadmap: The first iterations of COUPE will be optical engines on the substrate with the ultimate goal being able to put the OEs on the interposer. The interposer offers far more I/O density, therefore enabling greater bandwidth between

the OEs and the ASIC PHYs, with the possibility of individual OEs having up to 12.8Tbit/s of bandwidth each, translating to approximately 4 Tbit/s/mm. The challenge for integrating the interposer is scaling the interposer size (which is more expensive than the package substrate) to accommodate the OE.

产品路线图：COUPE的初始版本将是位于基板上的光引擎，其最终目标是将光引擎置于中介层上。中介层提供远高于基板的输入/输出密度，从而使光引擎与ASIC物理层之间实现更高的带宽，单个光引擎的带宽可能高达12.8Tbit/s，相当于约4Tbit/s/mm。集成中介层面临的挑战在于扩大中介层尺寸（其成本高于封装基板）以容纳光引擎。

This is why Broadcom is transitioning to TSMC COUPE for its CPO solutions, despite having iterated multiple generations of CPO using a Fan-Out Wafer-Level Packaging (FOWLP) approach developed by SPIL. Notably, Broadcom has committed to COUPE for its future switch and customer accelerator roadmaps. We understand that the FOWLP approach doesn't allow scaling beyond 100G per lane due to excessive parasitic capacitance, as electrical signals must pass through the Through-Mold Vias (TMV) to get to the EIC. To maintain a competitive roadmap, Broadcom must transition to COUPE, which offers superior performance and scalability. This highlights TSMC's technological edge, enabling them to secure wins even in optics, a domain where they have historically been considered weaker.

这正是博通公司尽管已采用矽品精密开发的扇出型晶圆级封装技术迭代了多代共封装光学解决方案，却仍转向台积电COUPE方案的原因。值得注意的是，博通已在其未来交换机和客户加速器路线图中承诺采用COUPE方案。我们了解到，由于寄生电容过高，扇出型晶圆级封装技术无法支持每通道超过100G的速率扩展，因为电信号必须通过塑封通孔才能到达电接口芯片。为保持技术路线的竞争力，博通必须转向能提供更优性能和可扩展性的COUPE方案。这凸显出台积电的技术优势——即便在传统认知中处于弱势的光学领域，他们依然能赢得市场认可。

# TH5-Bailly: SiPh PIC + 7nm CMOS EIC + FOWLP

![](images/e055195564e216ca7cb5ae0d834eaacce2f42e3f000459c4670d6a087f7c3606.jpg)

![](images/844ee7d9ed76fe464c84287586dd29b7dab18a02ccb18b6759dc10b83b970f56.jpg)

![](images/cb0ff09762fd9e4499c3728cad546a612c7841fd1654794b066a674895214dfe.jpg)

FOWLP: Fan-out Wafer-level Packaging

![](images/39b5e29a58108bdbbd8fa9435d702da5dbe47eb37a94790191dc548bf7805dc6.jpg)

# FOWLP Improved Scalability of PIC to EIC bonding

13 | Broadcom Proprietary and Confidential. Copyright © 2023 Broadcom. All Rights Reserved. The term "Broadcom" refers to Broadcom Inc. and/or its subsidiaries.

BROADCAST

Source:Broadcom来源：博通

# FOWLP Innovation: Dual-Side Attach for Co-Packaged Optics

![](images/6877d9ccd134c1377db8b95bc3a2446025c9cc7f1d8bc30dca4ac1dc8662ab69.jpg)

Source:Broadcom来源：博通

# Packaging the OEs with the host

# 光学引擎与主机的封装整合

BROADCASTCOM

The OEs themselves are placed on a substrate, after which the substrate is flip-chip bonded to the host package. For co-packaging the OEs a lot of package area is required. This necessitates significantly enlarging either the package substrate or interposer, depending on where it is placed. For Nvidia's Spectrum-X Photonics switch ASIC package, the substrate will measure  $110\mathrm{mm}$  by  $110\mathrm{mm}$ . For context, this compares to the Blackwell package at  $70\mathrm{mm}$  by  $76\mathrm{mm}$  which is a very big chip in its own right.

光学引擎本身被置于基板上，随后通过倒装焊技术与主机封装体相连。为实现共封装，需要占用大量封装面积。这必然导致封装基板或中介层的尺寸显著增加——具体取决于光学引擎的放置位置。以英伟达 Spectrum-X Photonics 交换芯片封装为例，其基板尺寸达到110毫米×110毫米。作为对比，Blackwell 架构芯片封装尺寸为70毫米×76毫米，其本身已是体量可观的芯片。

Additionally, attaching more elements to the substrate presents yield challenges. Again, for Spectrum-X, 36 known good OEs need to be flip-chip bonded onto the substrate first – before bonding the interposer module for the ‘on Substrate’ step to complete the CoWoS assembly.

此外，在基板上集成更多元件带来了良率挑战。仍以 Spectrum-X 为例，在完成"基板级"步骤以构建 CoWoS（晶圆基板封装）组件前，需先将 36 个已知合格的光学引擎通过倒装焊技术固定在基板上——随后才进行中介层模块的键合。

Similarly, for the interposer, the need to manufacture a much larger interposer is costly and it requires bonding many more elements, presents yield challenges. Additionally, these challenges are exacerbated by warpage issues, which become more pronounced as interposer/substrate size scales.

同样，对于中介层而言，制造尺寸显著增大的中介层成本高昂，且需要连接更多元件，这给良率带来了挑战。此外，随着中介层/基板尺寸的增加，翘曲问题也日益凸显，进一步加剧了这些挑战。

# FAUs and Fiber Coupling

# 光纤阵列单元与光纤耦合

Fibers come out of the OE for the data to transmit. One optical lane is comprised of two fibers or one fiber pair (transmit plus receive). Fiber coupling - aligning the fibers precisely with on-chip waveguides for smooth and efficient light transmission - is a crucial and challenging step in CPO, and Fiber Array Units ("FAUs") are widely used in CPO to assist in that process. There are two main ways to do this, namely edge coupling (EC) and grating coupling (GC).

数据通过从光引擎延伸出的光纤进行传输。一个光学通道由两根光纤或一个光纤对（发送加接收）组成。光纤耦合——即精确地将光纤与芯片上的波导对准，以实现平滑高效的光传输——是共封装光学技术中至关重要且极具挑战性的一步，而光纤阵列单元在此过程中被广泛用于协助完成这一任务。主要实现方式有两种，即边缘耦合和光栅耦合。

# Edge Coupling 边缘耦合

Edge coupling aligns the fiber along the chip's edge. From the image below, we can see that the fiber end must be precisely aligned with the polished edge of the chip to ensure that the light beam enters the edge coupler accurately. A microlens at the fiber tip focuses and directs the light toward the chip, leading its entry into the waveguide. The waveguide taper gradually widens, allowing for a smooth mode transition that reduces reflections and scattering to ensure coupling efficiency. Without such a lens and taper, there will be significant optical loss at the interface between fiber facet and waveguide facet.

边缘耦合将光纤沿芯片边缘对齐。从下图可以看出，光纤末端必须与芯片抛光边缘精确对准，以确保光束准确进入边缘耦合器。光纤尖端的微透镜聚焦并将光束导向芯片，引导其进入波导。波导锥形结构逐渐展宽，实现平滑的模式转换，从而减少反射和散射，确保耦合效率。若没有此类透镜和锥形结构，光纤端面与波导端面之间的界面将产生显著的光学损耗。

![](images/de1e04beeabbf463538021ab7680267d1665246ffc9e77051d1b59de356dd49a.jpg)

Source: Ansys 来源：Ansys

Edge coupling is favored for its low coupling loss, ability to work with a wide range of wavelengths, and polarization insensitivity. However, it also comes with a few disadvantages:

边缘耦合因其低耦合损耗、适用于多种波长且对偏振不敏感而备受青睐。然而，它也存在一些缺点：

1. The fabrication process is more complex, and requires undercut and deep etching;

制造过程更为复杂，需要实施底切与深度蚀刻；

2. Fiber density can be limited because it's a 1D structure;

光纤密度可能受限，因为其结构是一维的；

3. It is incompatible with die stacking (as TSV needs thinning);

它与芯片堆叠技术不兼容（因为硅通孔需要减薄工艺）；

Challenges on mechanics reliability on form factor, mechanical stress, warpage, and fiber handling;

在形态结构、机械应力、翘曲及光纤处理方面存在机械可靠性挑战；

5. It offers less thermal reliability; and

它的热可靠性较差；以及

6. There is a lack of ecosystem compatibility in general.

总体上缺乏生态系统兼容性。

Global Foundries (GFS) demonstrated a monolithically integrated SiN edge coupler that enables 32 channels and  $127\mu \mathrm{m}$ -pitches on its signature  $45\mathrm{nm}$  "Fotonix" platform at this year's VLSI conference.

Global Foundries (GFS)在今年 VLSI 会议上展示了其 45 纳米“Fotonix”平台上的单片集成氮化硅边缘耦合器，实现了 32 个通道和 127 微米间距。

# Grating Coupling (GC) 光栅耦合 (GC)

In grating couplers (GCs), light enters from the top and the fiber is positioned at a small angle above the grating. As the light reaches the grating, the periodic structure scatters and bends the light downward into the waveguides.

在光栅耦合器（GCs）中，光从顶部进入，光纤则以微小角度放置在光栅上方。当光到达光栅时，周期性结构会散射并弯曲光线，使其向下进入波导。

The major benefit of grating/vertical coupling is the ability to have multiple rows of fibers, allowing more fibers per optical engine. GCs also do not need to be placed at the bottom of the substrate, making it possible to place the OE on the interposer. Lastly, GC does not need to be positioned with extreme precision and it can be more easily manufactured with a simple two-step etched process. The drawbacks of GC is that single-polarization grating couplers only work for a limited range of wavelengths

光栅/垂直耦合的主要优势在于能够容纳多排光纤，从而在每个光引擎中实现更多光纤连接。此外，光栅耦合器无需置于基板底部，使得光引擎可集成在中介层上。最后，光栅耦合器的定位无需极高精度，通过简单的两步蚀刻工艺即可更便捷地制造。其缺点在于单偏振光栅耦合器仅适用于有限波长范围，且对偏振高度敏感。

Nvidia had a preference for GC due to its several advantages - it enables 2D density, offers a smaller footprint, is easier to manufacture, and allows for simpler wafer-level testing compared to EC. However, the company is also aware of GC's several drawbacks - it generally introduces higher optical loss and has a narrower optical bandwidth than EC (the latter can generally accommodate a broader spectral range).

Nvidia曾更青睐光栅耦合器，因其具备多重优势：可实现二维高密度集成，占用空间更小，制造工艺相对简易，且在晶圆级测试方面比边缘耦合器更为简便。但该公司也清楚意识到光栅耦合器的若干缺陷：通常其光学损耗较高，且光学带宽相较于边缘耦合器更窄（后者通常能适应更宽的光谱范围）。

TSMC also clearly has a higher preference for GC, which is supported in their COUPE platform.

台积电同样明显更偏爱玻璃芯技术，该技术在其COUPE平台中得到了支持。

![](images/aaeddfa5639f439b860f7606b4a1eb8373f55244201fa87db1dc9555c0290409.jpg)

# Laser Type and Wavelength Division Multiplexing (WDM)

# 激光类型和波分复用（WDM）

There are two main ways to integrate lasers into CPO.

有两种主要方法可以将激光器集成到CPO中。

The first approach, on-chip lasers, integrates the laser and modulator on the same photonic chip, typically by bonding III-V (InP) materials onto silicon. While on-chip lasers simplify design and reduce insertion loss, there can be a few challenges:

第一种方案是在芯片上集成激光器，即将激光器和调制器整合在同一块光子芯片上，通常通过将 III-V（磷化铟）材料键合到硅基材料上来实现。尽管片上激光器能够简化设计并降低插入损耗，但仍面临一些挑战：

1. Lasers are known to be the one of the most failure prone components within the system - failures would have a high blast radius if integrated into the CPO engine as it would take down the whole chip;

激光器是系统中故障率最高的组件之一——若将其集成至CPO引擎中，一旦发生故障将造成大范围影响，导致整个芯片失效；

2. Lasers are also sensitive to heat, placing them on a co-packaged OE would expose a laser to high heat as it would be very close to the hottest part of the system, the host silicon, which would only exacerbate the issue;

激光器对热量极为敏感，将其置于共封装光引擎上会使其暴露在高温环境中。由于光引擎紧贴系统中温度最高的主控芯片，热量积聚问题将更为严重；

3. On-chip lasers typically struggle to deliver high enough power output.

片上激光器通常难以提供足够高的功率输出。

The one approach where the industry has come to a consensus is to use an External Light Sources (ELS). The laser is in a separate module connected to the optical engine via fiber. Often times, this laser is in a pluggable form factor like OSFP. This setup simplifies field servicing in the fairly common case of laser failures.

行业已达成共识的一种方法是采用外部光源（ELS）。激光器位于独立的模块中，通过光纤连接至光引擎。在许多情况下，这种激光器采用可插拔式外形，例如OSFP。这种设置在激光器故障这类常见情况下简化了现场维护。

The downside of the ELS is higher power consumption. As seen in the diagram below, in an ELS based system, output power is lost at multiple stages due to various factors like connector losses, fiber coupling losses and modulator inefficiencies. As such, each laser in this system must provide 24.5 dBm of optical power to compensate for losses and ensure reliable transmission. High-output lasers generate more heat and degrade faster under thermal stress, with lasers and thermo-electric coolers accounting for  $\sim 70\%$  of ELS power consumption. While incremental improvements in laser design, packaging, and optical paths help, the issue of high power requirements of lasers has not been fully solved.

ELS的缺点是功耗较高。如下图所示，在基于ELS的系统中，由于连接器损耗、光纤耦合损耗和调制器效率低下等多种因素，输出功率在多个阶段都会出现损失。因此，系统中的每个激光器必须提供24.5dBm的光功率，以补偿损耗并确保可靠传输。高输出激光器产生更多热量，在热应力下退化更快，激光器和热电冷却器约占ELS功耗的 $70\%$ 。尽管激光器设计、封装和光路方面的逐步改进有所帮助，但激光器的高功率需求问题尚未完全解决。

At this year's VLSI conference, Nvidia highlighted several laser partners within its ecosystem: Lumentum for single high-power DFBs, Ayar Labs for DFB arrays, Innolume for quantum-dot mode-locked combs, and Xscape, Enlighttra, and Iloomina for pumped nonlinear resonant combs.

在今年VLSI大会上，英伟达重点介绍了其生态系统内的几家激光器合作伙伴：Lumentum提供单颗大功率分布反馈激光器，Ayar Labs专注分布反馈激光器阵列，Innolume研发量子点锁模光频梳，而Xscape、Enlighttra和Iloomina则专注于泵浦非线性谐振光频梳技术。

Nvidia has also discussed exploring VCSEL arrays as a potential alternative laser solution. While the per-fiber data rate would be lower and there may be some thermal

issues, VCSELs may offer power and cost efficiency and can be suitable for "wide-and-slow" applications. That said, we don't see this as an immediate priority for Nvidia.

英伟达也已讨论探索使用VCSEL阵列作为潜在的替代激光解决方案。尽管单光纤数据传输速率可能会较低，且可能存在一些散热问题，但VCSEL可能在功耗和成本效率上具有优势，适用于“宽而慢”的应用场景。话虽如此，我们认为这并非英伟达当前的首要任务。

![](images/d1324c1e4a8d7ce40293920b29bcd50cb85710c2acb0f0f2f59e5d4606d8ae3f.jpg)

<table><tr><td>Element</td><td>Value</td></tr><tr><td>Optical loss per fiber</td><td>21.6 dB</td></tr><tr><td>TP2 requirement from 800G pluggable MSA*</td><td>0.2 dBm</td></tr><tr><td>Minimum-optical power per fiber</td><td>21.8 dBm</td></tr><tr><td>Optical power per fiber</td><td>23.0 dBm</td></tr><tr><td>Optical power per laser</td><td>24.5 dBm</td></tr><tr><td>*TDECQ=1.4 dB</td><td>数据加V: shuimul</td></tr></table>

Source: CPO status, challenges, and solutions  
来源：CPO现状、挑战与解决方案

Wavelength Division Multiplexing (WDM) is when multiple different wavelengths, or lambdas, of light are transmitted over the same strand of fiber. The two common variants of WDM are Coarse WDM (CWDM) and Dense WDM (DWDM). CWDM typically carries fewer channels spaced relatively far apart (typically  $20\mathrm{nm}$  spacing), while DWDM packs many lanes with very tight spacing (often  $<1\mathrm{nm}$  spacing).

CWDM's wider channel spacing limits its capacity, while DWDM's narrower spacing can accommodate 40, 80, or even more than 100 channels. WDM is important because most implementations of CPO proposed today are limited by the number fibers that can be attached to the optical engines. Limited fiber pairs means each fiber pair must

波分复用（WDM）是指在单根光纤上传输多个不同波长（即lambda）的光信号。  
WDM的两种常见类型是粗波分复用（CWDM）和密集波分复用（DWDM）。  
CWDM通常承载较少的信道，信道间隔相对较宽（典型间隔为20纳米），而DWDM则通过非常紧密的间隔（通常小于1纳米）容纳大量信道。CWDM较宽的信道间隔限制了其容量，而DWDM更窄的间隔则可容纳40、80甚至超过100个信道。  
WDM之所以重要，是因为当今提出的多数CPO实施方案都受限于可连接至光学引擎的光纤数量。有限的光纤对数意味着必须充分利用每一对光纤。

# Modulator Types 调制器类型

When the lasers enter the PIC, they undergo a modulation phase (driven by drivers) where electronic signals are encoded into laser's wavelength. The three primary types of modulators used for this process are Mach-Zender Modulators (MZMs), Micro-Ring Modulators (MRMs), and Electro-Absorption Modulators (EAMs). Each individual lambda (individual wavelength on an individual optical lane) requires one modulator.

激光进入 PIC 后进入调制阶段（由驱动器驱动），电子信号在此过程中被编码到激光波长上。该过程采用的三种主要调制器类型是马赫-曾德尔调制器(MZM)、微环调制器(MRM)和电吸收调制器(EAM)。每个独立波长（单个光通道上的独立波长）都需要一个调制器。

# Mach-Zehnder Modulator (MZM)

# 马赫-曾德尔调制器

MZM encodes data by splitting a continuous-wave optical signal into two waveguide arms whose refractive indices are varied by an applied voltage. When the arms recombine, their interference pattern modulates the signal's intensity or phase.

MZM（马赫-曾德尔调制器）通过将连续波光信号分成两个波导臂进行数据编码，这两个波导臂的折射率会因施加电压而发生改变。当波导臂重新合并时，它们的干涉图样会调制信号的强度或相位。

![](images/8937c67ac2ea207d026d571a01dc86eab1a6f77e6ccb1742c8c0652533a3a400.jpg)  
Source: Luceda Academy 来源：卢塞达学院

MZMs are the easiest of the three to implement and have low thermal sensitivity, reducing the need for precise temperature control. Their high linearity supports advanced modulation formats like PAM4 and coherent QAM (although QAM is not suitable for HPC/AI workloads). MZM's Low chirp improves signal integrity for higher-order modulation and long-distance transmission. MZMs also enable higher bandwidth per channel: 200G per lane has been proven working, and 400G per lane is believed possible with non-coherent PAM modulation.

马赫-曾德尔调制器（MZM）是三者中最易实现的技术，具有较低的热敏性，降低了对精确温控的需求。其高线性度支持PAM4和相干QAM等先进调制格式（尽管QAM不适用于高性能计算/人工智能工作负载）。MZM的低啁啾特性提升了高阶调制和长距离传输的信号完整性，同时支持更高单通道带宽：单通道200G速率已获验证，采用非相干PAM调制时单通道400G速率也被认为具备可行性。

However, MZM's drawbacks are:

然而，MZM的缺点在于：

Large form factor with dimensions measured in millimeter scale (compared to MRM in micron scale), since they require two waveguide arms and a combining region, consuming more chip area and limiting the density of modulators (and thus channels) contained in an OE PIC. MZM sizes are on the order of  $\sim 12,000\mathrm{mm}^2$ , EAMs at around  $250\mathrm{mm}^2$  (5x50mm) with MRMs at between  $25\mathrm{mm}^2$  and  $225\mathrm{mm}^2$  (5-15mm² in diameter). This is one critical drawback of MZMs that

大型尺寸的调制器以毫米为计量单位（相较于以微米计量的MRM），因其需要两个波导臂和一个合并区域，从而占用更多芯片面积，并限制了OEPIC中调制器（进而影响通道）的密度。MZM的尺寸约为12000平方微米，EAM约为250平方微米（5x50微米），而MRM的尺寸介于25平方微米到225平方微米之间（直径5-15微米）。这是MZM的一个关键缺点，可能会限制其扩展。然而，如果考虑包括调制器周围的驱动器和光/电控制电路在内的完整PIC/EIC组合的尺寸，MZM在尺寸上的劣势可能显得不那么显著。

- High power consumption, as the phase-shifting process demands significant energy. It also has higher bias conditions - basically initiating voltages - than MRM (which operates at sub-voltage). However, firms like Nubis are trying to develop clever designs to ameliorate the power disadvantages of MZMs.

高功耗，因为相移过程需要大量能量。它还具有比MRM（工作于亚电压）更高的偏置条件——基本上是启动电压。然而，像Nubis这样的公司正试图开发巧妙的设计，以改善MZM的功耗劣势。

In the startup ecosystem, Nubis is one of the firms that mainly utilize MZM for their scale-up CPO solutions. MZMs are not widely selected in the startup ecosystem due to its large form factor and limited number of lambdas.

在初创企业生态系统中，Nubis是主要利用MZM技术开发其规模化CPO解决方案的公司之一。由于马赫-曾德尔调制器（MZM）体积较大且可用波长数量有限，在初创企业生态系统中并未被广泛选用。

# Micro-Ring Modulators (MRMs)

# 微环调制器 (MRMs)

MRM uses a compact ring waveguide coupled to one or more straight waveguides. An electrical signal alters the ring's refractive index, shifting its resonant wavelength. By tuning resonance to align or misalign with the input light, MRMs modulate the optical

微型环形谐振器(MRM)采用耦合至一条或多条直波导的紧凑环形波导结构。电信号可改变环形波导的折射率，从而使其谐振波长发生偏移。通过调谐谐振使其与输入光对准或失准，MRM能够调制光信号的强度或相位，从而实现数据编码。

A light source is passed into the ring from the input port – for most wavelengths of light, there will be no resonance in the ring such that the light will pass through the device, from the input port to the through port. If the wavelength satisfies the resonance condition, then light will constructively interfere in the ring, and will be instead pulled into the drop port. As illustrated in the normalized power graph below, light of a specific wavelength will cause a sharp peak in transmission power at the drop port and a corresponding drop in transmission at the through port. This effect can be used for modulation.

光源从输入端口注入环形腔——对于大多数波长的光，环形腔内不会发生共振，因此光会穿过器件，从输入端口到达直通端口。若光波长满足共振条件，光将在环形腔内发生相长干涉，从而被耦合至下载端口。如下方的归一化功率图所示，特定波长的光会在下载端口引发尖锐的传输功率峰值，并在直通端口产生相应的传输功率骤降。此效应可用于调制目的。

![](images/8d2ab062f16946fbe3082ad4f4e4ccafe6520ec99e8fe4256ad704c8521ad677.jpg)

![](images/d0f34e9fe6a5a0adb96de6b31f122749c3480e453d8dbf7493554bf63c54c163.jpg)

- Ring resonators display a high- $Q$  notch filter response at the through port and a band-pass response at the drop port  
- This response repeats over a free spectral range (FSR)

Source: Sam Palermo, Texas A&M University

萨姆·帕勒莫，德克萨斯农工大学

Optical Engines typically use multiple MRMs, and each of these rings can be tuned to a different wavelength, enabling wavelength division multiplexing (WDM) using the rings themselves as opposed to requiring an additional set of devices to accomplish WDM.

光引擎通常采用多个微环调制器（MRM），每个微环可调谐至不同波长，从而利用微环自身实现波分复用（WDM），无需依赖额外的WDM设备。

MRMs have a few key advantages:

微环调制器具有若干关键优势：

- The are extremely compact (scale in the tens of microns), allowing far higher modulator density than MZMs. MZM sizes are on the order of  $\sim 12,000\mathrm{mm}^2$ , EAMs at around  $250\mathrm{mm}^2$  (5x50mm) with MRMs at between  $25\mathrm{mm}^2$  and  $225\mathrm{mm}^2$  (5-

其尺寸极为紧凑（微米量级），调制器密度远超马赫-曾德尔调制器（MZM）。MZM尺寸约为12,000平方微米²，电吸收调制器（EAM）约为250平方微米²（5×50微米），而MRM尺寸介于25平方微米²至225平方微米²之间（直径5-15微米²）；

- Rings are very well-suited for WDM applications (including DWDM with 8 or 16 wavelengths), and built-in mux/demux functionality;

微环结构特别适用于波分复用应用（包括8或16波长的密集波分复用系统），并具备内置的复用/解复用功能；

- MRMs can be highly energy efficient (lower power per bit);

MRM可以实现极高的能效（单位比特能耗较低）；

- And finally - rings have low chirp, which improves signal quality.

最后，环形调制器具有低啁啾特性，这提升了信号质量。

However, MRMs also come with a few challenges:

然而，微环调制器也带来了一些挑战：

- MRMs can be 10-100 times more temperature-sensitive than MZMs and EAMs, requiring very precise control systems that are challenging to design and manufacture;

微环调制器的温度敏感性可比马赫- 曾德尔调制器和电吸收调制器高 10 至 100 倍，需要设计制造难度极高的精密控制系统；

They are non-linear, complicating higher-order modulation like PAM4/6/8;

它们具有非线性特性，使PAM4/6/8等高阶调制方案的实施更为复杂；

- MRMs' sensitivity and tight temperature control tolerances can make standardization difficult, since each design has precise requirements.

微环谐振器的灵敏度和严格的温度控制公差使得标准化变得困难，因为每种设计都有精确的要求。

Among the solution providers, Nvidia has a clear preference for MRMs. They claimed to be the first to design and put MRMs in CPO systems. The company believes MRM's key advantages are its compact size and low driving voltage, which helps reduce power consumption. However, MRM technology is also known to be difficult to control, making design precision crucial for successful implementation – which is indeed an strength of Nvidia.

在解决方案提供商中，英伟达对微环谐振器有着明确的偏好。他们声称自己是首个在共封装光学系统中设计和应用微环谐振器的公司。该公司认为，微环谐振器的核心优势在于其紧凑的尺寸和较低的驱动电压，这有助于降低功耗。然而，微环谐振器技术也以难以控制而闻名，因此设计精度对于成功实施至关重要——这确实是英伟达的强项所在。

In terms of fabrication, TSMC's advanced CMOS expertise is well suited for fabricating MRMs with high-precision and great Q-factor. In addition, Tower also bring strong fabrication capabilities to their photonics nodes.

在制造工艺方面，台积电（TSMC）的先进CMOS专业技术非常适合以高精度和优异Q因子制造MRM（微环调制器）。此外，Tower Semiconductor（高塔半导体）亦为其光电子节点带来了强大的制造能力。

MRMs are challenging to implement but is certainly feasible. They can potentially enable higher bandwidth densities than MZMs. That's why TSMC, Nvidia, and many CPO companies such as Ayar Labs, Lightmatter, and Ranovus, focus on this technology roadmap.

MRMs的实现具有挑战性，但无疑是可行的。它们有可能实现比MZMs更高的带宽密度。这正是台积电、英伟达以及许多CPO公司（如Ayar Labs、Lightmatter和Ranovus）聚焦于这一技术路线图的原因。

# Electro-Absorption Modulators (EAM)

# 电吸收调制器 (EAM)

EAMs modulate signals by altering their ability to absorb light based on the voltage applied. More specifically, when low or no voltage is applied to an EAM, the device allows most of the incoming laser light to pass through, making it appear transparent or "open." When a higher voltage is applied, the band gap of a GeSi modulator shifts to

cover the high C-band range (above 1500nm), increasing the absorption coefficient for those wavelengths and attenuating “closing” the optical signal that is passing through the nearby waveguide. This is known as the Franz-Keldysh effect. This switching between “open” and “close” states modulates the intensity of the light, effectively encoding data onto the optical signal.

电吸收调制器（EAM）通过改变自身根据施加电压吸收光的能力来调制信号。具体来说，当向 EAM 施加低电压或无电压时，器件允许大部分入射激光通过，使其呈现透明或“打开”状态。当施加较高电压时，GeSi 调制器的带隙会移动以覆盖高 C 波段范围（1500nm 以上），从而提高对这些波长的吸收系数，并衰减“关闭”通过附近波导的光信号。这被称为弗朗兹-凯尔迪什效应。在“打开”和“关闭”状态之间的切换调制了光的强度，从而有效地将数据编码到光信号上。

![](images/f46359d0a4968104284dcb646c9687ae4d285b196d61a389008aa317d5284d48.jpg)  
(a)  
Waveguide EAM [Liu 2008]

![](images/f23010b56d059225fe7977b63d8d2f0a6e26b78c4be583942fcf80615de57735.jpg)  
[Helman JSTQE 2005]

Source: Texas A&M University, Liu 2008, Helman 2005

来源：德克萨斯农工大学，刘2008年，赫尔曼2005年

The same principle is used today in transceivers that use Electro-Absorption Modulated Lasers (EMLs) for modulation. A continuous wave (CW) distributed feedback (DFB) lasers and an InP based EAM is coupled together to build up a single discrete EML, which can modulate one lane. For example, an 800G DR8 transceiver uses 8 EMLs across 8 individual fiber lanes, each using PAM4 modulation (2 bits/signal) and signaling at  $\sim 56$  GBaud. Unlike GeSi based modulators, the band gap of an InP modulator corresponds to the O-band (1310nm) which is the standard

如今，同样原理被应用于采用电吸收调制激光器（EML）进行调制的收发器中。通过将连续波（CW）分布式反馈（DFB）激光器与基于InP的电吸收调制器（EAM）耦合，可构建出单个分立式EML，该器件能够调制一个通道。例如，一款800G DR8收发器采用8个EML对应8条独立光纤通道，每个通道均使用PAM4调制技术（每信号2比特）并以约56GBaud速率传输信号。与基于GeSi的调制器不同，InP调制器的带隙对应O波段（1310纳米），这是所有数据中心DR光模块的标准波长，从而实现了高度的互操作性。

InP modulators have a few downsides that make it less than ideal for use in CPO. InP wafers tend to be small (3" or 6") and suffer from low yields – both factors drive up unit costs for InP-based devices when compared to Silicon which can be built on 8" or 12" processes. Coupling InP to Silicon is also far more difficult than coupling GeSi to other silicon devices.

磷化铟调制器存在一些缺点，使其在CPO应用中的理想度受限。磷化铟晶圆通常尺寸较小（3英寸或6英寸）且成品率较低——这两点因素共同推高了磷化铟器件的单位成本，相较于可在8英寸或12英寸工艺上制造的硅基器件而言。将磷化铟与硅基材料耦合也远比将锗硅与其他硅基器件耦合更为困难。

EAMs have several advantages compared to MRMs and MZIs:

与MRM和MZI相比，EAM具有多项优势：

- Clearly - both EAMs and MRMs have control logic and heaters that act to stabilize both against variations in temperatures, but EAMs have fundamentally less sensitivity to temperature. Compared to MRMs, EAMs have much better thermal stability above  $50^{\circ}\mathrm{C}$  while MRMs are very sensitive to temperature. A typical stability of 70-90 pm/C for MRMs mean that a  $2^{\circ}\mathrm{C}$  variation shifts resonance by 0.14nm, well beyond the 0.1nm resonance shift at which MRM performance collapses. In contrast, EAMs can tolerate an instantaneous temperature shift of up to  $35^{\circ}\mathrm{C}$ . This tolerance is important in particular for Celestial AI's approach as their EAM modulator resides within an interposer beneath a high-XPU power compute engine that dissipates hundreds of watts of power. EAMs can also tolerate high ambient temperature ranges of around  $80^{\circ}\mathrm{C}$  which may be applicable for chiplet applications which sit next to the XPU and

显然，EAM 和 MRM 都配备有控制逻辑和加热器以稳定温度变化的影响，但 EAM 从根本上对温度的敏感度更低。与 MRM 相比，EAM 在超过  $50^{\circ}\mathrm{C}$  时具有更好的热稳定性，而 MRM 对温度非常敏感。MRM 典型的稳定性为  $70 - 90 \mathrm{pm} / \mathrm{^\circ C}$ ，这意味着  $2^{\circ}\mathrm{C}$  的变化会导致共振偏移 0.14 纳米，远超 MRM 性能崩溃时的 0.1 纳米共振偏移阈值。相比之下，EAM 能够承受高达  $35^{\circ}\mathrm{C}$  的瞬时温度变化。这种耐受性对于 Celestial AI 的方案尤为重要，因为他们的 EAM 调制器位于一个中介层下方，紧邻高功耗 XPU 计算引擎，其功耗高达数百瓦。EAM 还能耐受高达约  $80^{\circ}\mathrm{C}$  的高环境温度，这可能适用于位于 XPU 旁边而非下方的 Chiplet 应用。

- Compared to MZIs, EAMs are much smaller in size and consume less power as the relatively large size of MZIs requires a high voltage swing, amplifying the SerDes to achieve a swing of 0-5V. Mach Zender Modulators (MZMs) are on the order of  $\sim 12,000\mathrm{mm}^2$ , EAMs at around  $250\mathrm{mm}^2$  (5x50mm) with MRMs at between  $25\mathrm{mm}^2$  and  $225\mathrm{mm}^2$  (5-15mm² in diameter). MZIs also require more power usage for the heaters needed to keep such a large device at the desired bias.

与 MZI 相比，EAM 在尺寸上要小得多且功耗更低，因为 MZI 的尺寸相对较大，需要高电压摆幅，通过放大 SerDes 以实现 0-5V 的电压摆动。Mach Zender 调制器(MZM)的尺寸约为  $12,000\mathrm{mm}^2$ ，而 EAM 约为  $250\mathrm{mm}^2$ （5x50mm），MRM 则介于  $25\mathrm{mm}^2$  至  $225\mathrm{mm}^3$  #之间（直径为  $5-15\mathrm{mm}^2$ ）。此外，MZI 还需要更多的功率来驱动加热器，以保持如此大的器件处于所需的偏置状态。

On the other hand, there are a few drawbacks in using GeSi EAMs for CPO:

另一方面，将GeSi电吸收调制器用于共封装光学也存在一些缺陷：

Physical modulator structures built on Silicon or Silicon Nitride such as MRMs and MZIs have been perceived to have far greater endurance and reliability than GeSi based devices. Indeed, many worry about the reliability of GeSi based devices given the difficulty of working with and integrating Germanium-based devices, but Celestial argues that GeSi based EAMs, which are essentially the reverse of a Photodetector, are a known quantity when it comes to reliability given the

采用硅或氮化硅构建的物理调制器结构，如MRM和MZI，被认为具有远高于基于锗硅器件的耐久性和可靠性。实际上，鉴于锗基器件的工艺难度和集成挑战，许多人对基于锗硅器件的可靠性感到担忧，但Celestial公司指出，基于锗硅的电吸收调制器本质上与光电探测器相反，考虑到如今收发器中光电探测器无处不在的现状，其可靠性已是公认的已知特性。

- GeSi modulators' band edge is naturally in the C-band (i.e. 1530nm-1565nm). Designing quantum wells to shift this to the O-band (i.e. 1260-1360nm) is a very difficult engineering problem. This means that GeSi based EAMs will likely form part of a book-ended CPO system and cannot easily be used to participate in an open chiplet-based ecosystem.

GeSi 调制器的带隙边缘自然处于 C 波段（即  $1530\mathrm{nm}-1565\mathrm{nm}$ ）。设计量子阱将其移至 O 波段（即  $1260-1360\mathrm{nm}$ ）是一个极其困难的工程难题。这意味着基于 GeSi 的 EAM 可能仅能构成封闭式 CPO 系统的边缘组件，难以融入开放的芯粒化生态系统。

- Building out a laser ecosystem around C-band laser sources could have diseconomies of scale when compared to using the well-developed ecosystem around O-band CW laser sources. Most datacom lasers are built for the O-band but Celestial points out that there are considerable volumes of 1577nm XGS-PON lasers manufactured. These are typically used for consumer fiber to the home and business connectivity applications.

围绕C波段激光源构建激光生态系统与利用O波段连续波激光源成熟的生态系统相比，可能会存在规模不经济的问题。大多数数据通信激光器是为O波段设计的，但Celestial指出目前存在大量1577nmXGS-PON激光器产能，这类激光器通常用于消费级光纤到户及商业连接场景。

A SiGe EAM has an insertion loss of around 4-5dB vs 3-5 dB for both MRMs and MZIs. While MRMs can be used to directly multiplex different wavelengths, EAMs require a separate multiplexer to implement CWDM or DWDM, adding slightly to the potential loss budget.

SiGe 电吸收调制器的插入损耗约为 4-5dB，而 MRM 和 MZI 的插入损耗均在 3-5dB 之间。虽然 MRM 可直接用于多路复用不同波长，但 EAM 需要单独的复用器来实现 CWDM 或 DWDM，这会略微增加潜在的损耗预算。

Overall, EAMs are not widely used in current CPO implementations, with Celestial AI standing out as one of the few companies actively pursuing this approach.

总体而言，在当前CPO的实现中，电吸收调制器（EAM）并未得到广泛应用，仅有少数公司积极采用这一方案，Celestial AI便是其中的佼佼者。

# OE roadmap - scaling OEs

# 光电引擎发展路线图——光电引擎的规模化发展

The Optical Engines available today typically offer between 1.6T and 3.2T of aggregate bandwidth. Nvidia's Quantum CPO includes a 1.6T engine, with a 3.2T version planned for Spectrum. Broadcom has shown off their 6.4T OE for Bailly, but the form factor is very big (2-3x the width of Nvidia) and it requires two FAUs so its bandwidth density may be similar to what Nvidia's offering. This is the same case for Marvell's 6.4T OE, requiring 2 FAUs, so it occupies a large footprint. Marvell's OE is not going into any production systems that we know of anytime soon either.

当前可用的光引擎通常提供1.6T至3.2T的总带宽。英伟达的QuantumCPO包含一个1.6T引擎，并计划为Spectrum推出3.2T版本。博通已展示其面向Bailly的6.4T光引擎，但其外形尺寸较大（宽度是英伟达的2-3倍），且需要两个光纤阵列单元，因此其带宽密度可能与英伟达的产品相似。美满电子的6.4T光引擎情况相同，同样需要两个光纤阵列单元，故占用空间较大。据我们所知，美满电子的光引擎短期内也不会用于任何量产系统。

<table><tr><td colspan="6">Optical Engine Specifications</td></tr><tr><td>Name</td><td>Company</td><td>Year</td><td>Total number of lambdas</td><td>Lambda Speed - unidirectional (Gbps)</td><td>Bandwidth - unidirectional (Tbps)</td></tr><tr><td>Odin 8</td><td>Ranovus</td><td>2021</td><td>8</td><td>50</td><td>0.4</td></tr><tr><td>Odin 32</td><td>Ranovus</td><td>2022</td><td>32</td><td>50</td><td>1.6</td></tr><tr><td>Tomahawk 3.2T OE</td><td>Broadcom</td><td>2022</td><td>32</td><td>100</td><td>3.2</td></tr><tr><td>XT1600</td><td>Nubis</td><td>2023</td><td>16</td><td>100</td><td>1.6</td></tr><tr><td>XT3200</td><td>Nubis</td><td>2025</td><td>16</td><td>200</td><td>3.2</td></tr><tr><td>TeraPHY (1st Gen)</td><td>Ayar Labs</td><td>2023</td><td>64</td><td>32</td><td>2.0</td></tr><tr><td>OCI chiplet</td><td>Intel</td><td>2024</td><td>64</td><td>32</td><td>2.0</td></tr><tr><td>Bailly 6.4T OE</td><td>Broadcom</td><td>2024</td><td>64</td><td>100</td><td>6.4</td></tr><tr><td>3D SiPho Engine</td><td>Marvell</td><td>2024</td><td>32</td><td>200</td><td>6.4</td></tr><tr><td>TeraPHY (2nd Gen)</td><td>Ayar Labs</td><td>2025</td><td>64</td><td>64</td><td>4.0</td></tr><tr><td>Nvidia 1.6T OE</td><td>Nvidia</td><td>2025</td><td>8</td><td>200</td><td>1.6</td></tr><tr><td>Nvidia 3.2T OE</td><td>Nvidia</td><td>2026</td><td>16</td><td>200</td><td>3.2</td></tr></table>

As we've discussed the 3.2T OE implementation in Nvidia's Spectrum-X photonics switches does not offer more shoreline bandwidth density than pluggables that are driven by long reach SerDes. In other words, optical engine density must scale multiple times to deliver a compelling performance advantage and drive customer adoption. This means scaling both the electrical interface between the host silicon and the OE EIC, as well as scaling the amount of bandwidth coming out of the fibers.

如我们之前所讨论，英伟达 Spectrum-X 光子交换机的 3.2T 光引擎实现并未提供比采用远程 SerDes 驱动的可插拔模块更高的海岸线带宽密度。换言之，光引擎密度必须提升数倍，才能带来显著的性能优势并推动客户采纳。这意味着需要同时扩展主机芯片与光引擎电互连芯片之间的电气接口带宽，以及提升光纤输出带宽的规模。

But what if we were able to design the next generation of interconnect with a free hand - what could be approaches for unlocking greater bandwidth for this generation and beyond?

但如果我们能够放手设计下一代互连技术——有哪些方法可以为这一代及未来的互连释放更大带宽？

# Key approaches for scaling bandwidth扩展带宽的关键路径

Let's discuss the key approaches for scaling bandwidth from co-packaged optical engines:

让我们探讨通过共封装光引擎扩展带宽的关键路径：

1. Continue with electrical SerDes based PHYs: leverage simpler design implementation, reduced area and lower power by using short reach ("SR") SerDes over long reach SerDes. This will eventually still be limited by SerDes speed at the electrical interface where we are running out of runway. This idea here is to go with an interim solution as silicon designers can avoid having to rearchitect their I/O. In addition, using electrical SerDes offers the flexibility to use existing

继续采用基于电气 SerDes 的物理层：通过使用短距（SR）SerDes 替代长距 SerDes，发挥设计实现更简便、面积更小、功耗更低的优势。但这最终仍会受到电气接口 SerDes 速率的制约，因为当前发展空间已趋饱和。这种思路是采用过渡方案，让芯片设计者无需重构其 I/O 架构。此外，使用电气 SerDes 还能灵活兼容现有可插拔光模块和/或铜缆，实现与同一芯片的通用适配。

2. Use a wide I/O PHY such as UCIe operating at a lower Baud rate such as 56G with NRZ modulation. This is less demanding on the optical engine's EIC and may even eliminate the need for expensive hybrid bonding as parasitics are less of an issue at low speeds. However, using a low signal rate means that the number of fibers leaving the optical engine can more quickly become a bottleneck. Wavelength-division multiplexing helps address this by allowing each fiber to carry multiple data streams in parallel.

采用宽幅I/O PHY，例如以56G NRZ调制在较低波特率下运行的UCIe。这对光引擎的电互连芯片要求较低，甚至可能无需昂贵的混合键合，因为低速时寄生效应影响较小。然而，使用低信号速率意味着离开光引擎的光纤数量可能更快成为瓶颈。波分复用技术通过让每根光纤并行传输多个数据流，有助于解决这一问题。

3. Use wide I/O PHY such as UCIe, then have the EIC serialize to a smaller number of optical fiber lanes. Continuing to use a high Baud rate with PAM4 modulation to maximize the speed of each optical lane, add multiple wavelengths if needed using a WDM scheme, allowing multiple lambdas per fiber pair to further increase bandwidth.

采用宽I/O物理层接口，例如UCIe，然后通过电子集成芯片（EIC）将数据串行化为较少量的光纤通道。继续采用高波特率并结合PAM4调制，以最大化每个光通道的速度；如需增加带宽，可采用波分复用（WDM）方案，在每对光纤上添加多个波长，从而通过多个光通道进一步提升带宽。

With the electrical side addressed, the next challenge is how much escape bandwidth can be carried through the fibers. The total fiber bandwidth depends on three key factors: 1) the number of fibers (which defines the optical lanes); 2) the speed per lane,

and 3) the number of wavelengths per fiber - each representing a vector for scaling.

解决了电气侧的挑战后，下一个难题在于光纤能够承载多大的逃逸带宽。光纤总带宽取决于三大关键因素：1）光纤数量（决定光学通道数量）；2）单通道速率；3）每根光纤的波长数量——每个因素都代表着可扩展性的一个维度。

Lately the industry has divided concepts into two main approaches: Fast and Narrow vs Slow and Wide. Fast and Narrow envisions a lower number of fibers per FAU - in the high double digits at most and fast links on each fiber pair, while Slow and Wide is based on the idea of a far greater number of fiber pairs (likely with much finer pitch) and much slower bandwidth per individual fiber pair.

近来行业将概念分为两大主要方向：快速窄带与慢速宽带。快速窄带设想每个光纤阵列单元（FAU）使用较少的光纤数量——最多在两位数高位，且每对光纤采用高速链路；而慢速宽带则基于使用更多光纤对（可能间距更精密）、但每对光纤带宽显著降低的理念。

1. More fiber pairs. Fiber density is limited by fiber pitch and the total number of fibers within a single FAU is limited by what's manufacturable before yield becomes an issue. Currently, the minimum pitch of a fiber is 127 microns  $(\mu \mathrm{m})$ , meaning a maximum of 8 fibers per mm. The industry is working toward  $80 - \mu \mathrm{m}$  pitches and multicore fibers to further scale the number of fibers a certain area can accommodate. However, attaching more fibers bring manufacturability challenges:

更多光纤对。光纤密度受限于光纤间距，单个FAU（光纤阵列单元）内的总光纤数也受限于产量开始成为问题之前的制造极限。目前，光纤的最小间距为127微米（ $\mu \mathrm{m}$ ），这意味着每毫米最多能容纳8根光纤。业界正致力于实现80微米间距及多芯光纤技术，以进一步提升特定面积内可容纳的光纤数量。然而，增加光纤数量会带来制造挑战：

A) Aligning fibers, which still involves a lot of manual process, is prone to yield loss, and the FAU yield suffers with each successive fiber that needs to be aligned; there are automation tools provided by companies like Ficontec, but they still suffer from low throughput,

A) 光纤对准环节仍高度依赖人工操作，易导致良率损失，且每增加一根待对准光纤都会降低现场可更换单元（FAU）的良品率；尽管Ficontec等公司提供了自动化解决方案，但其处理效率仍然较低

B) coupling choices also matter: edge coupling limits the fiber array to a single row, while grating coupling can support multiple rows. Currently the most sizable fiber array we've seen is Nubis' 2D FAU with 36 fibers.

B）耦合方式的选择同样关键：边缘耦合限制了光纤阵列仅能排成单行，而光栅耦合可支持多行排列。目前我们所见规模最大的光纤阵列是努比斯的二维光纤阵列单元，共集成36根光纤。

2. Speed per lane. There are two dimensions that can impact lane speed:

每通道速度。影响通道速度的因素有两个维度：

A) Baud rate: defines the number of symbols sent per second; today's advanced systems operate at 100 Gbaud, while the industry is pushing for 200 Gbaud. A higher baud rate, however, places higher requirement on modulator to switch at higher frequencies; among the various types, MZM is the most capable in this metric and has a relatively clear path toward achieving 200 Gbaud.

A) 波特率：定义每秒传输的符号数量；当前先进系统运行在  $100\mathrm{G}$  波特率，而行业正向  $200\mathrm{G}$  波特率推进。更高的波特率对调制器在更高频率下切换提出更高要求；在各类调制器中，马赫-曾德尔调制器在此指标上能力最强，且具备实现200G波特率的相对清晰技术路径。

B) Modulation: defines the number of bits carried per symbol. NRZ (1 bit per symbol) and PAM4 (2 bits per symbol via 4 different amplitudes) are widely adopted today. Research is extending to PAM6 (~2.6 bits per symbol) and PAM8 (3 bits per symbol). Higher order modulation schemes are accessible by signalling using different phases of light in addition to multiple amplitude levels. DP-16QAM enables two orthogonal planes each with 4 different amplitudes, 4

B) 调制方式: 定义每个符号承载的比特数。不归零编码（每符号 1 比特）与四电平脉冲幅度调制（通过 4 种不同振幅实现每符号 2 比特）目前被广泛采用。研究正向六电平脉冲幅度调制（约每符号 2.6 比特）和八电平脉冲幅度调制（每符号 3 比特）延伸。更高阶调制方案可通过结合多振幅电平与光信号不同相位来实现。双偏振 16 正交幅度调制利用两个正交平面, 每个平面包含 4 种振幅与 4 种相位的组合, 共可生成 256 种信号——实现每信号承载 8 比特。

3. Wavelength Division Multiplexing (WDM). Optical fibers can carry multiple wavelengths of light simultaneously. For example, a fiber with 8 wavelengths, each carrying data a 200Gbit/s, can transmit an aggregate capacity of 1.6 Tbit/s. Commercially available DWDM solutions today typically offer 8-lambda or 16-lambda configurations. Researchers are also exploring broad-spectrum, band multiplexing, and interlaying techniques to increase the lambda counts. One key challenge in scaling the number of wavelengths is developing reliable laser sources that can generate multiple lanes of light reliably and efficiently. Ayar Labs' Supernova light source has a laser capable of 16 wavelengths (the laser is supplied by Sivers). Scintil's wafer-scale InP laser similarly provides up to 16 wavelengths, and Xscape Photonics is working to develop a tuneable comb laser with up to 64 wavelengths. Among modulators, MRM are most well suited for handling multiple wavelengths and has built in multiplexing (mux) and demultiplexing (demux) functionality.

波分复用（WDM）。光纤能够同时传输多个波长的光。例如，一根具有8个波长的光纤，每个波长以200Gbit/s的速率传输数据，其总传输容量可达1.6Tbit/s。目前市面上的DWDM解决方案通常提供8波长或16波长配置。研究人员也在探索宽光谱、波段复用和层叠技术，以增加波长数量。增加波长数量面临的一个关键挑战是开发可靠、高效的激光光源，以稳定地产生多路光束。Ayar Labs的Supernova光源配备了一台能够产生16个波长的激光器（该激光器由Sivers提供）。Scintil的晶圆级InP激光器同样最多可提供16个波长，而Xscape Photonics则致力于开发可调谐梳状激光器，其波长数量可达64个。在调制器中，微环谐振器（MRM）最适合处理多个波长，并内置了复用（mux）和解复用（demux）功能。

The table below outlines several approaches to scale optical engines to 12.8T and beyond.

<table><tr><td colspan="17">Approaches to Scaling Optical Engines to 12.8T and Beyond</td></tr><tr><td>Description</td><td>Fiber pitch</td><td># fibers / mm per row</td><td># fibers per row</td><td>Implied FAU edge (mm)</td><td>Number of rows</td><td>Total fibers in FAU</td><td># Optical lanes</td><td># laser fibers</td><td>Modulation scheme</td><td>Lane Speed (Gbps) uni-directional</td><td># Wavelengths /lambda per channel</td><td>Bandwidth per optical lane (Gbps)</td><td>Total # modulators ie, lambdas</td><td>Bandwidth density (Gbps/mm)</td><td>Bandwidth density (Tbps/mm)</td><td>Total OE SW (Tbps)</td></tr><tr><td></td><td></td><td></td><td>(a)</td><td></td><td>(b)</td><td>(c) = (a) x (b)</td><td>(d)</td><td>(e) = (d) / 4</td><td></td><td>(f)</td><td>(g)</td><td>(h) = (f) x (g)</td><td colspan="2">(i) = (d) x (g)</td><td>(j) = (d) x (h)</td><td></td></tr><tr><td colspan="17">Micro Ring Modulator</td></tr><tr><td rowspan="4">Scaling fibers (50G MRM)</td><td>0.127</td><td>7.9</td><td>9</td><td>1.1</td><td>1</td><td>9</td><td>4</td><td>1</td><td rowspan="4">NRZ</td><td>50</td><td>1</td><td>50</td><td>4</td><td>200</td><td>0.2</td><td>0.2</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>2</td><td>36</td><td>16</td><td>4</td><td>50</td><td>1</td><td>50</td><td>16</td><td>800</td><td>0.8</td><td>0.8</td></tr><tr><td>0.127</td><td>7.9</td><td>27</td><td>3.4</td><td>3</td><td>81</td><td>36</td><td>9</td><td>50</td><td>1</td><td>50</td><td>36</td><td>1,800</td><td>1.8</td><td>1.8</td></tr><tr><td>0.127</td><td>7.9</td><td>36</td><td>4.6</td><td>4</td><td>144</td><td>64</td><td>16</td><td>50</td><td>1</td><td>50</td><td>64</td><td>3,200</td><td>3.2</td><td>3.2</td></tr><tr><td rowspan="3">Scaling fibers (200G MRM)</td><td>0.127</td><td>7.9</td><td>9</td><td>1.1</td><td>1</td><td>9</td><td>4</td><td>1</td><td rowspan="3">PAM4</td><td>200</td><td>1</td><td>200</td><td>4</td><td>800</td><td>0.8</td><td>0.8</td></tr><tr><td>0.127</td><td>7.9</td><td>9</td><td>1.1</td><td>2</td><td>18</td><td>8</td><td>2</td><td>200</td><td>1</td><td>200</td><td>8</td><td>1,600</td><td>1.6</td><td>1.6</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>1</td><td>18</td><td>8</td><td>2</td><td>200</td><td>1</td><td>200</td><td>8</td><td>1,600</td><td>1.6</td><td>1.6</td></tr><tr><td rowspan="3">Scaling colors (50G MRM)</td><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>1</td><td>18</td><td>8</td><td>2</td><td rowspan="3">NRZ</td><td>50</td><td>4</td><td>200</td><td>32</td><td>1,600</td><td>1.6</td><td>1.6</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>1</td><td>18</td><td>8</td><td>2</td><td>50</td><td>8</td><td>400</td><td>64</td><td>3,200</td><td>3.2</td><td>3.2</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>1</td><td>18</td><td>8</td><td>2</td><td>50</td><td>16</td><td>800</td><td>128</td><td>6,400</td><td>6.4</td><td>6.4</td></tr><tr><td rowspan="2">Scaling colors (200G MRM)</td><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>1</td><td>18</td><td>8</td><td>2</td><td rowspan="2">PAM4</td><td>200</td><td>4</td><td>800</td><td>32</td><td>6,400</td><td>6.4</td><td>6.4</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>1</td><td>18</td><td>8</td><td>2</td><td>200</td><td>8</td><td>1,600</td><td>64</td><td>12,800</td><td>12.8</td><td>12.8</td></tr><tr><td rowspan="3">Scaling colors and fibers (50G MRM)</td><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>2</td><td>36</td><td>16</td><td>4</td><td rowspan="3">NRZ</td><td>50</td><td>4</td><td>200</td><td>64</td><td>3,200</td><td>3.2</td><td>3.2</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>2</td><td>36</td><td>16</td><td>4</td><td>50</td><td>8</td><td>400</td><td>128</td><td>6,400</td><td>6.4</td><td>6.4</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>2</td><td>36</td><td>16</td><td>4</td><td>50</td><td>16</td><td>800</td><td>256</td><td>12,800</td><td>12.8</td><td>12.8</td></tr><tr><td rowspan="2">Scaling colors and fibers (200G MRM)</td><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>2</td><td>36</td><td>16</td><td>4</td><td rowspan="2">PAM4</td><td>200</td><td>4</td><td>800</td><td>64</td><td>12,800</td><td>12.8</td><td>12.8</td></tr><tr><td>0.127</td><td>7.9</td><td>18</td><td>2.3</td><td>2</td><td>36</td><td>16</td><td>4</td><td>200</td><td>8</td><td>1,600</td><td>128</td><td>25,600</td><td>25.6</td><td>25.6</td></tr><tr><td colspan="17">Mach Zender Modulator</td></tr><tr><td rowspan="4">Scaling fibers (200G MZM)</td><td>0.127</td><td>7.9</td><td>9</td><td>1.1</td><td>1</td><td>9</td><td>4</td><td>1</td><td rowspan="9">PAM4</td><td>200</td><td>1</td><td>200</td><td>4</td><td>700</td><td>0.7</td><td>0.8</td></tr><tr><td>0.127</td><td>7.9</td><td>12</td><td>1.5</td><td>2</td><td>24</td><td>11</td><td>3</td><td>200</td><td>1</td><td>200</td><td>11</td><td>1,400</td><td>1.4</td><td>2.1</td></tr><tr><td>0.127</td><td>7.9</td><td>12</td><td>1.5</td><td>3</td><td>36</td><td>16</td><td>4</td><td>200</td><td>1</td><td>200</td><td>16</td><td>2,100</td><td>2.1</td><td>3.2</td></tr><tr><td>0.127</td><td>7.9</td><td>16</td><td>2.0</td><td>5</td><td>80</td><td>36</td><td>9</td><td>200</td><td>1</td><td>200</td><td>36</td><td>3,500</td><td>3.5</td><td>7.1</td></tr><tr><td rowspan="5">Scaling fibers (400G MZM)</td><td>0.127</td><td>7.9</td><td>12</td><td>1.5</td><td>1</td><td>12</td><td>5</td><td>1</td><td>400</td><td>1</td><td>400</td><td>5</td><td>1,400</td><td>1.4</td><td>2.1</td></tr><tr><td>0.127</td><td>7.9</td><td>12</td><td>1.5</td><td>2</td><td>24</td><td>11</td><td>3</td><td>400</td><td>1</td><td>400</td><td>11</td><td>2,800</td><td>2.8</td><td>4.3</td></tr><tr><td>0.127</td><td>7.9</td><td>16</td><td>2.0</td><td>3</td><td>48</td><td>21</td><td>5</td><td>400</td><td>1</td><td>400</td><td>21</td><td>4,199</td><td>4.2</td><td>8.5</td></tr><tr><td>0.127</td><td>7.9</td><td>16</td><td>2.0</td><td>5</td><td>80</td><td>36</td><td>9</td><td>400</td><td>1</td><td>400</td><td>36</td><td>6,999</td><td>7.0</td><td>14.2</td></tr><tr><td>0.127</td><td>7.9</td><td>16</td><td>2.0</td><td>8</td><td>128</td><td>57</td><td>14</td><td>400</td><td>1</td><td>400</td><td>57</td><td>11,199</td><td>11.2</td><td>22.8</td></tr></table>

Source: SemiAnalysis

来源：SemiAnalysis

# CPO adoption pace and deployment challenges CPO的采用速度与部署挑战

Nvidia's first CPO products will be for backend scale out switches with their InfiniBand CPO available in 2H 2025 and Ethernet CPO switch available in H2 2026. We think this initial phase will primarily serve as a market test and a preparatory phase to bring up supply chain maturity. We expect total shipment volume to range from 10-15k units in 2026.

英伟达的首批CPO产品将面向后端扩展交换机，其InfiniBand CPO将于2025年下半年上市，以太网CPO交换机将于2026年下半年推出。我们认为这一初始阶段主要将作为市场测试和供应链成熟度的准备阶段。预计2026年的总出货量将在1万至1.5万台之间。

There will have to be a more compelling rationale for adopting CPO for deployments to advance further and faster and become truly ubiquitous. Two possibilities could be a dramatic total cost of ownership advantage from adopting CPO, or if the electrical LR SerDes needed to drive the signal from the switch ASIC to the front panel of a

为了推动部署进一步加速并实现真正的普及，采用共封装光学（CPO）技术必须展现出更具说服力的理由。两种可能情况是：采用CPO能显著降低总体拥有成本，或者驱动从交换机ASIC到机箱前面板信号所需的电长距离串行器/解串器在传输速度或距离上遭遇难以突破的技术瓶颈。

Offsetting any TCO benefits are two major things that datacenter operators dislike about deploying CPO-based systems: the lack of interoperability and serviceability challenges.

数据中心运营商对部署基于共封装光学系统的不满主要集中于两大方面：互操作性的缺失和服务维护上的挑战，这两点可能抵消其总体拥有成本优势。

The challenges of CPO extend to outside the package and into the whole system. Managing fibers, front plate density, external lasers are all essential parts that are challenges. To enable CPO the chip company needs to provide an end-to-end solution which the customer can deploy. This is a continuation of the trend we are seeing, especially with Nvidia, who is focused on system design to scale performance.

CPO的挑战不仅限于封装内部，更延伸至整个系统层面。光纤管理、前面板密度及外部激光器等关键部件都构成实际挑战。要真正实现CPO应用，芯片公司需要提供客户可直接部署的端到端解决方案。这正是当前行业趋势的延伸，以英伟达为代表的厂商正通过聚焦系统设计来提升性能扩展性。

# Proprietary solutions vs standards

# 专有解决方案与标准化方案对比

One key challenge to CPO adoption is achieving interoperability while overcoming the industry's deep-rooted reliance on the well-established and highly interoperable pluggable optics model.

CPO采用面临的一个关键挑战是在克服行业对成熟且高度互操作的可插拔光模块根深蒂固的依赖的同时，实现互操作性。

There are three key flavors of interoperability: (1) electrical, (2) optical, and (3) mechanical. For pluggables, interoperability:

1. Is typically handled by the OIF (Optical Internetworking Forum),

通常由光互联网论坛（OIF）处理

2. is typically handled by IEEE (and sometimes the OIF). IEEE plays a central role through its IEEE 802.3 standard, which defines the Ethernet Physical Medium Dependent (PMD) layers. These specifications cover key parameters such as modulation formats, lane speeds, lane counts, reach and media types, and wavelengths for optical signals. By conforming to these standardized PMDs, transceivers from different vendors can operate interchangeably, ensuring true plug-and-play compatibility across a multi-vendor ecosystem,

通常由 IEEE（有时也包括 OIF）负责处理。IEEE 通过其 IEEE 802.3 标准发挥着核心作用，该标准定义了以太网物理介质相关（PMD）层。这些规范涵盖了调制格式、通道速率、通道数量、传输距离与介质类型以及光信号波长等关键参数。通过遵循这些标准化 PMD，来自不同供应商的收发器可以互换使用，确保了多厂商生态系统内真正的即插即用兼容性，

3. and is typically handled by MSAs (Multi-Source Agreements). MSAs define specialized solutions and ensure multi-vendor interoperability outside of official IEEE standards.

通常由MSA（多源协议）负责。MSA定义了专门的解决方案，并在官方IEEE标准之外确保多厂商互操作性。

Through the combination of OIF, IEEE standards and MSAs, pluggable transceivers achieve broad interoperability and a robust multi-vendor ecosystem. For CPO:

通过结合OIF、IEEE标准以及多源协议，可插拔光模块实现了广泛的互操作性和强大的多供应商生态系统。而在CPO领域：

1. It's critical that CPO modules be compliant electrically, as otherwise they cannot speak with state-of-the-art SerDes.

2. Compatibility on optical is helpful because it can then be compatible with standard pluggables elsewhere in the cluster.

实现光互连的兼容性是有益的，因为它可以与集群中其他位置的标准可插拔模块兼容。

3. It is important to understand that CPO is in the "wild west" phase, with some solutions and architectural decisions leading towards completely proprietary form factors. This is what the new OIF high-density interconnect efforts (such as the CPX paradigm) are trying to address.

重要的是要认识到，共封装光学（CPO）技术目前正处于“野蛮生长”阶段，一些解决方案和架构决策正朝着完全专有的外形尺寸方向发展。这正是新成立的光互联论坛（OIF）高密度互连项目组（例如CPX范式）试图解决的问题。

Once  $(1) + (2) + (3)$  are covered, CPO can become operationally very similar to pluggables, which will help enable widespread adoption.

一旦  $(1) + (2) + (3)$  的条件得到满足, CPO 在操作上就会与可插拔模块非常相似, 这将有助于推动其广泛采用。

However, at this moment, CPO is not yet embracing standards to the same extent that puggables are and cannot yet guarantee interoperability to extent optical transceivers can. Part of the challenge is that vendors are pushing system level solutions rather than selling the silicon alone to the box makers. This is because the challenges of CPO extend to outside the package and into the whole system. Managing fibers, front plate density, modulator architecture and external lasers are all essential parts that are challenges. To bootstrap CPO adoption, companies like Nvidia need to start by

然而，目前CPO技术尚未达到与可插拔模块同等程度的标准统一，也未能像光收发器那样确保广泛的互操作性。其中部分挑战在于供应商更倾向于推广系统级解决方案，而非仅向设备制造商出售芯片。这是因为CPO面临的挑战已延伸至封装之外，涉及整个系统。光纤管理、前面板密度、调制器架构以及外部激光器都是关键且具有挑战性的环节。为推动CPO技术的普及，像英伟达这样的公司需要从提供端到端解决方案着手。

One approach to this end could be to adopt standardized solutions at the component level where co-packaged OEs followed a standardized fiber interface with photonic components—such as lasers, modulators, and photodiodes—that align with Ethernet standards or MSAs for wavelength, speed, and modulation. This would enable true interoperability, letting customers mix and match products from various vendors without having to source all their equipment from one vendor. If OEs are socketable, operators could easily swap them out in the case of failure. Such standardization would also create a more competitive and robust multi-vendor market that could drive down costs for customers. It would also allow customers to choose various vendors based on lead times, prices, or unique features without being beholden to one vendor.

为此目的采取的一种方法可能是在组件层面采用标准化解决方案，即共封装光学引擎遵循标准化的光纤接口，其上配备与以太网标准或MSA在波长、速度和调制方式上对齐的光子组件，如激光器、调制器和光电二极管。这将实现真正的互操作性，使客户能够混合搭配来自不同供应商的产品，无需从单一供应商处采购所有设备。如果光学引擎采用插槽式设计，运营商在故障情况下可以轻松更换。这种标准化将创建一个更具竞争力和健壮性的多供应商市场，从而降低客户的成本。它还将允许客户根据交货期、价格或独特功能选择不同供应商，而无需受制于单一供应商。

# Serviceability and reliability

# 可维护性与可靠性

An issue that must be addressed before CPO can be widely adopted comes from fiber coupling. Connecting fiber to a silicon photonics device in a pluggable optical module is relatively straightforward, whereas coupling fiber to an optical engine for CPO is much more challenging. In CPO systems, fibers must be precisely aligned with submicron accuracy to couple light into very small waveguides (often submicron in both

width and height) on the chip, while pluggables present less hassle as they use prealigned, standardized connectors. Furthermore, in CPO based systems, fiber coupling happens within the cramped and thermally active switch chassis, unlike pluggables where the fiber coupling happens far away from the device's main package.

在共封装光学（CPO）技术获得广泛应用之前，必须解决的一个问题源自光纤耦合。将光纤连接到可插拔光模块中的硅光子器件相对简单，但为CPO系统将光纤耦合至光学引擎则困难得多。在CPO系统中，光纤必须以亚微米级的精度对准，以便将光耦合到芯片上尺寸极小（宽度和高度通常均在亚微米级别）的波导中；而可插拔模块因采用预对准的标准连接器，操作更为便捷。此外，在基于CPO的系统中，光纤耦合需要在狭窄且存在热效应的交换机机箱内部进行，这与可插拔模块中光纤耦合远离设备主封装的情况截然不同。

While copper-based electrical communication suffers from inferior insertion loss and signal integrity when compared to optical, copper is generally reliable in other ways. Optical devices are inherently temperature sensitive. Changes in operating temperature can alter laser wavelengths, reduce component efficiency, and negatively affect reliability, often requiring specialized temperature control or calibration mechanisms. Additionally, photonic components also naturally degrade over time, gradually losing optical efficiency due to aging, contamination, or mechanical stress, further challenging long-term reliability. Environmental factors, such as dust, humidity, and mechanical disturbances, disproportionately impact optical systems, which are more vulnerable than copper-based electrical links.

相较于光学传输，基于铜线的电通信在插入损耗和信号完整性方面存在劣势，但在其他方面铜缆通常表现可靠。光学器件本身对温度敏感。工作温度的变化会改变激光波长、降低元件效率，并对可靠性产生负面影响，因此常需专门的温控或校准机制。此外，光子组件也随时间自然老化，因使用年限、污染或机械应力逐渐丧失光学效率，这进一步挑战长期可靠性。尘埃、湿度和机械干扰等环境因素对光系统的影响尤为显著，相比基于铜线的电气链路，光学系统更为脆弱。

These environmental and operational challenges extend directly to the physical fibers themselves. Fiber performance is highly sensitive to physical disturbances, particularly bending, which not only increases optical insertion loss but also accelerates breakages and failures. In a chassis containing multiple fiber arrays—typically two per engine, one for the connector and one from the ELS for the light source—each array must be routed with strict topological considerations. Every individual fiber link requires a

unique length, accounting for variations in the distance from the faceplate to each optical engine and the routing constraints imposed by adjacent arrays.

这些环境和操作挑战直接延伸到了物理光纤本身。光纤性能对物理干扰极为敏感，特别是弯曲问题——这不仅会增加光插入损耗，还会加速断裂和故障。在包含多个光纤阵列的机箱中（通常每个引擎配备两个阵列：一个用于连接器，另一个来自光源的ELS），每个阵列的布置都必须严格遵守拓扑结构要求。每一条独立的光纤链路都需要精确的定制长度，必须同时考虑从面板到各个光学引擎的距离差异，以及相邻阵列布设带来的空间限制。

We can see in the close-up image of the Quantum-X CPO switch below that the fiber ribbons coming out of the OEs need to be routed through the fiber cassettes to manage the fiber properly. FAUs are detachable to provision for breakages that need replacing. But the more complicated routing of fiber within the switch means that fiber/FAU replacement is far more onerous than replacing a broken pluggable transceiver which is simply a hot swap at the front of the face plate. In the case of the CPO switch, the engineer will need to go inside the box/chassis, remove the broken FAU, and then properly re-attach the new FAU through the cassette. This needs to be done without disturbing the other fibers. While Nvidia has been emphasizing the reliability benefits of CPO, serviceability is another element that is worth discussing at more length.

从下方 Quantum-X CPO 交换机的特写图片中可以看到，来自光引擎的光纤带需要通过光纤盒进行布设，以实现对光纤的有效管理。光纤连接单元设计为可拆卸式，以便在出现断裂需要更换时进行操作。然而，交换机内部更复杂的光纤布线意味着光纤/光纤连接单元的更换远比更换损坏的可插拔光模块更为繁琐——后者仅需在前面板进行简单的热插拔操作。对于 CPO 交换机而言，工程师需要打开机箱/机柜内部，拆下损坏的光纤连接单元，然后通过光纤盒仔细重新安装新的单元。整个更换过程必须确保其他光纤不受干扰。尽管英伟达一直强调 CPO 在可靠性方面的优势，但可维护性这一要素同样值得深入探讨。

![](images/f2e4fdf7bc1ea2f093b245ebc8e45193f59a4ff2b270b5d173c2fc3b17e139ac.jpg)

Source: Nvidia 来源：英伟达

# Part 4: CPO Products of Today and Tomorrow

# 第四部分：当前及未来的共封装光学产品

In this part, we will start by introducing CPO products that are on the market today or are shortly coming to market, starting with Nvidia and Broadcom's portfolios and moving to explaining the offerings from various CPO focused companies. We cover Intel CPO, MediaTek's CPO work, Ayar Labs, Nubis, Celestial AI, Lightmatter, Xscape Photonics, Ranovus and Scintil, describing each provider's solution in detail and weigh in on important puts and takes for each company's approach. Finally, we will circle back to discuss the supply chain, covering manufacturing, testing and assembly of the key CPO components such as Optical Engines and External Laser Sources.

在本部分中，我们将首先介绍目前已上市或即将上市的共封装光学产品，从英伟达和博通的产品组合入手，进而阐述专注于共封装光学的各家公司的产品方案。我们将详细探讨英特尔共封装光学方案、联发科的共封装光学研发成果，以及艾亚实验室、努比斯、天体人工智能、光物质、Xscape光子学、朗诺瓦斯与闪铄等企业的解决方案，深入分析各提供商的技术路径及其重要考量因素。最后，我们将回归产业链视角，探讨光学引擎与外部激光源等关键共封装光学组件的制造、测试与集成环节。

At GTC 2025, Nvidia debuted their first CPO-based switches for scale-out networks. Three different CPO-based switches were announced. We will walk through each of them in turn, but we first present a neat table aggregating all the important specifications:

在GTC2025大会上，英伟达推出了他们首批面向横向扩展网络（Scale-out）的共封装光学（CPO）交换机。此次共发布了三款不同的CPO交换机。我们将逐一详细介绍它们，但首先，我们以一个清晰的表格汇总所有重要规格：

<table><tr><td colspan="4">Nvidia CPO Roadmap</td></tr><tr><td>Switch Model</td><td>Quantum 3450 CPO</td><td>Spectrum 6810 CPO</td><td>Spectrum 6800 CPO</td></tr><tr><td>Launch Date</td><td>2H 2025</td><td colspan="2">2H 2026</td></tr><tr><td>Networking Standard</td><td>InfiniBand</td><td colspan="2">Ethernet</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Switch ASIC</td><td>Quantum-3</td><td colspan="2">Spectrum-6</td></tr><tr><td>Throughout per Package</td><td>28.8 Tbps</td><td colspan="2">102.4 Tbps</td></tr><tr><td>Number of Switch Packages</td><td>4</td><td>1</td><td>4</td></tr><tr><td>Switch Aggregate Bandwidth</td><td>115.2 Tbps
(not all-to-all)</td><td>102.4 Tbps</td><td>409.6 Tbps
(not all-to-all)</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>SerDes speed (Gb/s uni-di)</td><td>200 Gbps</td><td colspan="2">200 Gbps</td></tr><tr><td>Optical Connectivity</td><td>DR Optics</td><td colspan="2">DR Optics</td></tr><tr><td>Physical MPO Ports</td><td>144</td><td>128</td><td>512</td></tr><tr><td>Bandwidth and Logical Port Configurations Available</td><td>144 Ports of 800G</td><td>512 Ports of 200G
256 Ports of 400G
128 Ports of 800G</td><td>512 Ports of 800G</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Bandwidth per Optical Engine (OE)</td><td>1.6 Tbps</td><td colspan="2">3.2 Tbps</td></tr><tr><td>Number of OEs</td><td>72</td><td>32</td><td>128</td></tr><tr><td>External Light Sources (ELSs)</td><td>18</td><td>16</td><td>64</td></tr></table>

Source: SemiAnalysis  
来源：SemiAnalysis

# Quantum-X Photonics Quantum-X 光子学

The first CPO switch to come to market by 2H 2025 will be the Quantum X800-Q3450. It features 144 Physical MPO ports which enables 144 logical ports of 800G or 72 logical ports of 1.6T, for aggregate bandwidth of 115.2T. Its resemblance to a spaghetti

首款将于2025年下半年面市的CPO交换机将是QuantumX800-Q3450。其配备144个物理MPO端口，可实现144个800G逻辑端口或72个1.6T逻辑端口，总带宽达115.2T。其形似意大利面条怪的模样令作者们垂涎欲滴。

![](images/ec5560bef126e00fb3ab3fa40ff99c8fe6c624f0a3bc9b91e45bf44513a099b4.jpg)  
Source: Nvidia 来源：英伟达

The Quantum X800-Q3450 achieves this high radix and high aggregate bandwidth by using four Quantum-X800 ASIC chips with 28.8 Tbit/s bandwidth each in a multi-plane configuration. In this multi-plane configuration, each physical port is connected to each of the four switch ASICs, allowing any physical port to talk to another one by spraying the data across all four 200G lanes via the four different switch ASICs.

Quantum X800-Q3450 通过采用四颗各提供 28.8 Tbit/s 带宽的 Quantum-X800 ASIC 芯片构成多平面配置，从而实现高基数和超高聚合带宽。在此多平面配置中，每个物理端口均与四颗交换芯片相连，使得任意物理端口皆可通过四颗独立交换芯片，将数据分散至四条 200G 通道实现互联通信。

When it comes to the maximum cluster size for a three-layer network, this delivers the same end result as theoretically using four times as many 28.8T switch boxes but with 200G logical port sizes – both allow a maximum cluster size of 746,496 GPUs. This difference is that when using the X800-Q3400 switch, the shuffle happens neatly inside the switch box, while setting up the same network with discrete 28.8T switch boxes will require far more individual fiber cables going to a greater number of

在涉及三层网络的最大集群规模时，这实际上达到了与理论使用四倍数量的 28.8T 交换机（配备 200G 逻辑端口）相同的最终效果——两者均能实现最大 746,496 个 GPU 的集群规模。区别在于：使用 X800-Q3400 交换机时，数据混洗规整地在交换机内部完成；而采用离散的 28.8T 交换机构建相同网络，则需要更多独立光纤电缆连接至更广泛的目的地节点。

![](images/4a312bdc226d8b26b798beb5a443f1e8e3453314cb30766c8246e954aab076e3.jpg)  
Source: SemiAnalysis来源：SemiAnalysis

Each ASIC in the Quantum-X800-Q3450 is surrounded by six detachable optical sub- assemblies, with each sub-assembly housing three optical engines. Each optical engine delivers 1.6 Tbit/s of bandwidth, resulting in a total of 18 optical engines per ASIC and an aggregate optical bandwidth of 28.8 Tbit/s per ASIC. Note that these sub- assemblies are detachable, so purists may consider this to be technically “NPO” not strictly “CPO.” While there is a bit of extra signal loss associated with the detachable OE, in effect we believe this will not considerably impact performance.

Quantum-X800-Q3450 中的每个 ASIC 都被六个可拆卸的光学子组件所环绕，每个子组件内含有三个光学引擎。每个光学引擎提供 1.6 Tbit/s 的带宽，因此每个 ASIC 共计拥有 18 个光学引擎，总的光学带宽达到每 ASIC 28.8 Tbit/s。需要注意的是，这些子组件是可拆卸的，因此严格来说，这可能被归为"NPO"（近封装光学）而非纯粹的"CPO"（共封装光学）。虽然可拆卸光学引擎会带来一些额外的信号损耗，但我们认为这实际上不会对性能产生显著影响。

![](images/23b3bb93b17b7661f204b3dd57ddbfa071ecd53b12ad65bcc09d9ebd0242b1eb.jpg)

Source: Nvidia 来源：英伟达

Each engine operates with 8 electrical and optical channels, driven by 200G PAM4 SerDes on the electrical side and on the optical side, 8 Micro-Ring Modulators (MRMs) use PAM4 modulation to achieve 200G per modulator. This design choice was one of the big takeaways of the announcement: that Nvidia and TSMC can ship 200G MRMs in production. This matches the fastest MZMs today and disproves the industry notion that MRMs are limited to NRZ modulation. It's quite an impressive engineering achievement by Nvidia to reach this milestone.

每个光引擎都配备8条电气与光学通道，电气侧采用200G PAM4-SerDes驱动，光学侧则通过8个微环调制器（MRM）运用PAM4调制技术实现每个调制器200G的传输速率。这一设计决策成为本次发布的重要亮点：英伟达与台积电已实现200GMRM的量产交付。该性能与当前最快速的马赫-曾德尔调制器（MZM）持平，有力驳斥了业界认为MRM仅支持NRZ调制的固有认知。英伟达达成此项技术里程碑，堪称非凡的工程成就。

![](images/6dcfcb52e8cd69e1da0e69aed2c0f8f564d86fcdf594bbbac3d6e40709974751.jpg)  
Source: Nvidia 来源：英伟达

Each optical engine integrates a Photonic Integrated Circuit (PIC) built on a mature N65 process node, and an Electronic Integrated Circuit (EIC) fabricated on an advanced N6 node. The PIC leverages the older node because it contains optical components such as modulators, waveguides, and detectors—devices that do not benefit from scaling, and often perform better at larger geometries. In contrast, the EIC includes drivers, TIAs, and control logic, which benefit significantly from higher transistor density and improved power efficiency enabled by advanced nodes. These two dies are then hybrid bonded using TSMC's COUPE platform, enabling ultra-short, high-bandwidth interconnects between the photonic and electronic domains.

每个光学引擎都集成了一颗基于成熟的N65工艺节点构建的光子集成电路（PIC），以及一颗采用先进N6节点制造的电子集成电路（EIC）。PIC采用较老的工艺节点，因为它包含调制器、波导和探测器等光学组件——这些器件无法从工艺微缩中受益，通常在较大的几何尺寸下性能更优。相比之下，EIC包含驱动器、跨阻放大器和控制逻辑，这些组件能显著受益于先进节点带来的更高晶体管密度和更优能效。这两颗芯片随后通过台积电的COUPE平台进行混合键合，实现了光子与电子域之间超短距离、高带宽的互连。

![](images/99989386e0169e26f6d63111235c8ce555c6e42e184aed0cd0199ade2efe8ab2.jpg)  
Source: Nvidia 来源：英伟达

Two copper cold plates sit atop the ASICs in the Quantum-X800-Q3450 as part of a closed-loop liquid cooling system that efficiently dissipates heat from each of the switch ASICs. The black tubing connected to the cold plates circulates coolant fluid, helping to maintain thermal stability. This cooling system is essential in maintaining thermal stability not only for the ASICs but also for the adjacent, temperature-sensitive co-packaged optics.

在 Quantum-X800-Q3450 交换机中，两个铜制冷板位于 ASIC 芯片顶部，构成闭环液冷系统的组成部分，能够高效消散每个交换芯片 ASIC 产生的热量。连接冷板的黑色管道循环冷却液，有助于维持热稳定性。该冷却系统不仅对保持 ASIC 芯片的热稳定性至关重要，同样影响着相邻温度敏感型共封装光学器件的稳定运行。

![](images/542431e5dbf4c80ba3a9e58d94de89d5f3571cdd4828b6704e4fd22eec6f7196.jpg)

Source: Nvidia 来源：英伟达

# Spectrum-X Photonics

Spectrum-X Photonics is set for release in the  $2^{\text{nd}}$  half of 2026, with two separate switch configurations products to be released, an Ethernet Spectrum-X variant of the X800-Q3450 CPO switch with 102.4T aggregate bandwidth, the Spectrum 6810 offering 102.4T aggregate bandwidth, and its larger cousin the Spectrum 6800 offering 409.6T aggregate bandwidth by using four discrete Spectrum-6 multi-chip modules (MCMs).

Spectrum-X Photonics预计将于2026年下半年推出，届时将发布两种独立的交换机配置产品：基于X800-Q3450CPO交换机开发的以太网版Spectrum-X（具备102.4T聚合带宽），提供102.4T聚合带宽的Spectrum 6810，以及其更大型的兄弟产品Spectrum 6800——后者通过采用四个独立的Spectrum-6多芯片模块（MCM）实现409.6T聚合带宽。

The Quantum X800-Q3450 CPO switch utilizes four discrete switch packages connected to the physical in a multi-plane configuration, and each switch package is a monolithic die containing the 28.8T switch ASIC together with required SerDes and other electrical components. In contrast, Spectrum-X Photonics switch silicon is a multi-chip module (MCM) with a much larger reticle size 102.4T switch ASICs at the

Quantum X800-Q3450 CPO 交换机采用多平面配置，将四个独立的交换机封装连接至物理层，每个交换机封装均为单晶片，内嵌 28.8T 交换机 ASIC 及必要的 SerDes 与其他电子元件。与之相对，Spectrum-X 光子交换机硅芯片采用多芯片模块（MCM）设计，其核心为具有更大光罩尺寸的 102.4T 交换机 ASIC，周围环绕八个 224G SerDes I/O 小芯片——每侧各两个。

![](images/60c28746e024d000fd7b67622b2f56761b00afd7f8239097814a86b3d3ae54ff.jpg)  
Source: Nvidia 来源：英伟达

Each Spectrum-X photonics multi-chip module switch package will have 36 optical engines in a single 102.4T switch package. This package will use Nvidia's second generation optical engine with 3.2T bandwidth, with each optical engine having 16 optical lanes of 200G each. Note that only 32 optical engines are active, with the additional 4 being there for redundancy purposes in case an OE fails. This is due to the OEs being soldered on the substrate, so they are not easily replaceable.

每个 Spectrum-X 光子多芯片模块交换机封装将包含 36 个光引擎，集成于单个 102.4T 交换机封装内。该封装将采用英伟达的第二代光引擎，提供 3.2T 带宽，每个光引擎包含 16 条光通道，每条通道速率为 200G。需注意的是，实际工作的光引擎为 32 个，额外配置的 4 个用于冗余备份，以防某个光引擎发生故障——这是因为光引擎焊接在基板上，不易更换。

Each I/O chiplet delivers 12.8T of total unidirectional bandwidth, comprising of 64 SerDes lanes, and interfaces with 4 OEs each. This is what allows the Spectrum-X to deliver far more aggregate bandwidth than Quantum-X Photonics, with much more shoreline and area for the SerDes.

每个I/O芯片组提供12.8T总单向带宽，包含64条SerDes通道，并与4个光引擎分别对接。正是这种设计使得Spectrum-X能够提供远高于Quantum-X Photonics的总带宽，同时为SerDes预留了更多的布线边缘空间和布局面积。

![](images/cfb2fb061060a8f2b028190aa5c578349322e54df43aae6c44856cd6eb727a6f.jpg)  
Source: SemiAnalysis 来源：SemiAnalysis

The Spectrum-X 6810 Switch Box uses one unit of the above switch package to deliver 102.4T of aggregate bandwidth. The larger Spectrum-X 6800 Switch Box SKU is a high-density chassis with an aggregate bandwidth of 409.6T achieved by utilizing four of the above Spectrum-X switch packages which are also connected to the external

Spectrum-X 6810 交换机箱采用上述交换单元中的一块，可提供总计 102.4T 的带宽。规模更大的 Spectrum-X 6800 交换机箱型号是一款高密度机箱，通过使用四块上述 Spectrum-X 交换单元，并以多平面配置连接至外部物理端口，实现了总计 409.6T 的带宽。

![](images/e3922ffe1686db1f03b0bb306e510430aa5c7b68269ff8d95b070701eb9024bd.jpg)  
Source: Nvidia 来源：英伟达

Much like the four ASIC 115.2T Quantum X800-Q3450, the Spectrum-X 6800 uses an internal breakout to physically connect each port to all four ASICs.

与115.2T Quantum X800-Q3450等四颗ASIC设备类似，Spectrum-X6800亦采用内部分支连接设计，将每个端口物理连接至全部四颗ASIC。

![](images/ae889154cc7e621dd97e41e3bb510f2ba102dc0674d512fbbb1f22ddb18ef34a.jpg)

Source: SemiAnalysis 来源：SemiAnalysis

# The Broadcom CPO Switch Portfolio

# 博通CPO交换机产品组合

<table><tr><td colspan="4">Broadcom CPO Roadmap</td></tr><tr><td>Switch Model</td><td>Humbolt</td><td>Bailly</td><td>Davison</td></tr><tr><td>Launch Date</td><td>2022</td><td>2024</td><td>2026</td></tr><tr><td>Networking Standard</td><td>Ethernet</td><td>Ethernet</td><td>Ethernet</td></tr><tr><td>Scale-out or Scale-up</td><td>Scale-out</td><td>Scale-out</td><td>Scale-out</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Switch ASIC</td><td>Tomahawk 4</td><td>Tomahawk 5</td><td>Tomahawk 6</td></tr><tr><td>Switch ASICs per Package</td><td>1</td><td>1</td><td>1</td></tr><tr><td>Throughput per Package</td><td>25.6 Tbps</td><td>51.2 Tbps</td><td>102.4 Tbps</td></tr><tr><td>Number of switch packages</td><td>1</td><td>1</td><td>1</td></tr><tr><td>Switch Aggregate Bandwidth</td><td>25.6 Tbps (half-electrical)</td><td>51.2 Tbps</td><td>102.4 Tbps</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>SerDes speed (Gb/s uni-di)</td><td>100G</td><td>100G</td><td>200G</td></tr><tr><td>Optical Connectivity</td><td>DR Optics</td><td>FR4 Optics</td><td>DR4 Optics</td></tr><tr><td>Bandwidth and Logical Port 
Configurations Available</td><td>256 Ports of 100G 
128 Ports of 200G 
64 Ports of 400G</td><td>128 Ports of 400G 
64 Ports of 800G</td><td>128 Ports of 800G 
64 Ports of 1.6T</td></tr><tr><td></td><td></td><td></td><td></td></tr><tr><td>Bandwidth per Optical Engine (OE)</td><td>3.2 Tbps</td><td>6.4 Tbps</td><td>6.4 Tbps</td></tr><tr><td>Number of OEs</td><td>4</td><td>8</td><td>16</td></tr></table>

Source: SemiAnalysis 来源：SemiAnalysis

Broadcom was among the first companies to offer real CPO-enabled systems and as such is considered a leader in CPO. Broadcom's first-generation CPO device, known as Humboldt, served largely as proof of concept. Dubbed "TH4-Humboldt", it is a

25.6Tbit/s Ethernet switch that equally divides its total capacity between traditional electrical connections and CPO. Of that, 12.8Tbit/s is handled by four 3.2Tbit/s optical engines, each delivering 32 lanes of 100 Gbit/s. This hybrid design of copper and optics has some prominent uses cases. In one scenario, top-of-rack (ToR) switches rely on electrical interfaces for short-distance copper connections to nearby servers, while their optical ports uplink to the next tier of switching. In another scenario, at the aggregation layer, electrical ports interconnect the various switches within a rack, and optical links extend to switching tiers above or below that layer.

Broadcom是首批提供真正支持CPO系统的公司之一，因此被视为该领域的领导者。Broadcom的首代CPO设备代号Humboldt，主要作为概念验证产品。这款名为"TH4-Humboldt"的设备是一款25.6Tbit/s以太网交换机，将其总容量均分给传统电连接和CPO。其中12.8Tbit/s由四个3.2Tbit/s光引擎处理，每个引擎提供32条100Gbit/s通道。这种铜缆与光学的混合设计具有若干重要应用场景：在机架顶层（ToR）交换机场景中，设备通过电接口短距离铜缆连接邻近服务器，同时通过光端口上行连接至下一级交换层；在汇聚层场景中，电端口实现机架内各交换机的互连，而光链路则延伸至该层上下方的交换层级。

# TH4-Humboldt: First Generation System

![](images/4d8e882f23591866bf618bc6418ab814fd6d74f3e8dad8df8f1e7319b7638def.jpg)

# Product Features:

25.6T Ethernet Switch  
Half CPO, Half Electrical connectivity  
Four 3.2T optical engines (32x100Gbps DR connectivity)  
Optical engine is a PIC bonded to a SiGe EIC  
Each optical engine has  $\sim 250$  optical components

SiGe dissipates additional 3 pJ/bit power consumption compared to CMOS solutions

# TH4-Humboldt: SiPh PIC + SiGe EIC + TSV

![](images/5a2feb4d564e2c1fcab18223c01a99e253995f63494758af3f0482f6f202605c.jpg)

11 | Broadcom Proprietary and Confidential. Copyright © 2023 Broadcom. All Rights Reserved. The term "Broadcom" refers to Broadcom Inc. and/or its subsidiaries.

BROADCAST

Source:Broadcom 来源：博通

Broadcom's second-generation CPO device, Bailly, is a 51.2 Tbit/s Ethernet switch that—unlike its half-optical predecessor—relies entirely on optical I/O. It consists of eight 6.4Tbit/s optical engines, each delivering 64 lanes of 100 Gbit/s. Another notable change is that instead of using a SiGe EIC, it now uses a 7nm CMOS EIC. Moving to a CMOS EIC allowed for a more complex, integrated design with additional control logic, which in turn enabled higher lane counts—scaling from the previous 32 lanes up to 64 lanes in the new optical engine.

博通公司的第二代CPO设备Bailly是一款51.2Tbit/s以太网交换机，与上一代半光学方案不同，它完全依赖光学I/O。该设备由八个6.4Tbit/s光学引擎组成，每个引擎提供64条100Gbit/s通道。另一显著变化是它不再采用SiGeEIC，转而使用7纳米CMOS EIC。改用CMOS EIC使得设计能够实现更复杂、更高度的集成，并增加控制逻辑，从而在新型光学引擎中将通道数量从之前的32条提升至64条。

![](images/7a07bffbc1ba2a5595ee3adaba54d82f2b96f5e4f495d0b688650ee08a6aab2f.jpg)

# Product Features:

51.2T Ethernet Switch  
All Optical CPO connectivity  
Eight 6.4T optical engines (64x100Gbps FR4 connectivity)  
Optical engine is a PIC bonded to a CMOS EIC  
- Each optical engine has ~ 1000 optical components

12 | Broadcom Propietary and Confidential. Copyright © 2023 Broadcom. All Rights Reserved. The term "Broadcom" refers to Broadcom Inc. and/or its subsidiaries.

BROADCAST

Source:Broadcom来源：博通

Another notable shift from the first to the second generation is the transition from a TSV process to fan-out wafer-level packaging (FOWLP). In this design, the EIC leverages through-mold vias (TMVs) to route signals up to the PIC while copper pillar bumps connect it to the substrate. A major reason for adopting FOWLP is that it's already proven in the mobile handset market and widely supported by OSATs, giving the technology greater scalability. ASE/SPIL was the OSAT partner for this FOWLP process.

从第一代到第二代另一个显著转变是从TSV工艺转向扇出型晶圆级封装（FOWLP）。在此设计中，EIC利用模塑通孔（TMV）将信号传输至PIC，同时通过铜柱凸块连接至基板。采用FOWLP的主要原因在于其已在移动手机市场得到验证，并获OSAT厂商广泛支持，使该技术具备更强的可扩展性。ASE/SPIL正是此FOWLP工艺的OSAT合作伙伴。

![](images/d04bc51adfa674e05150a0af6f90140135467355a6b8abd752445e4788f7654a.jpg)  
FOWLP: Fan-out Wafer-level Packaging

![](images/34a1125604d2d3a7f6c9473c85b90bbc4a7e65049991b8f44298422a41742525.jpg)

# FOWLP Improved Scalability of PIC to EIC bonding

13 | Broadcom Proprietary and Confidential Copyright © 2023 Broadcom. All Rights Reserved. The term "Broadcom" refers to Broadcom Inc. and/or its subsidiaries.

BROADCASTCOM

Source:Broadcom来源：博通

Broadcom revealed at Hot Chips 2024 an experimental design that integrates a 6.4 Tbit/s optical engine onto a package with one logic die, two HBM stacks, and a SerDes tile. They proposed using a fan-out approach that places HBM on the east and west edges of the substrate, allowing room for two optical engines on the same package. By moving from CoWoS-S to CoWoS-L, you move to substrates that exceed  $100\mathrm{mm}$  on an edge. As such, they will be able to accommodate up to four optical engines and achieve 51.2 Tbit/s of bandwidth.

博通在2024年Hot Chips大会上展示了一款实验性设计，将一台6.4Tbit/s的光引擎与一块逻辑芯片、两组HBM堆栈以及一个SerDes区块集成在同一封装内。他们提出采用扇出式方案，将HBM置于基板的东侧和西侧边缘，从而为同一封装上搭载两台光引擎腾出空间。从CoWoS-S转向CoWoS-L封装技术后，基板单边尺寸将突破100毫米。届时，封装内可容纳多达四台光引擎，实现51.2Tbit/s的总带宽。

![](images/b982c7f84bbdb5cf994b8991c7040e69c4aca637d2631227eb93e0d6c03ecb97.jpg)

# - Can escape four optical engines along single oceanfront

# - Much more reliable and cost effective

Optics is farther away from high power dissipation GPU  
- Known Good Optical Engines can be attached last to the package  $\rightarrow$  high manufacturing yield

24 | Broadcom Proprietary and Confidential. Copyright © 2023 Broadcom. All Rights Reserved. The term "Broadcom" refers to Broadcom Inc. and/or its subsidiaries.

![](images/955e3b78abed1619e3808fc0b0bf4f9e7fb17b2731179afa6084c4cb37988278.jpg)

Source:Broadcom 来源：博通

![](images/6d456851817a73254f342656a702818cdd970c8de4d9bf2286d445aecc23b7e5.jpg)  
Scale-Up Optical Oceanfront Density Roadmap

Source:Broadcom来源：博通

This year, Broadcom is launching its Tomahawk 6-based Davisson CPO switches, which incorporates sixteen 6.4T OEs. The switch ASIC is fabricated using TSMC's N3 process node and delivers 102.4 Tbit/s of bandwidth per package. Broadcom uses contract manufacturers (CMs) such as Micas and Celestica for box assembly.

Additionally, NTT Corp (Japan) is reportedly purchasing Broadcom's TH6 bare dies and building its own CPO systems using proprietary OEs and optical solutions not

sourced from Broadcom. This approach expands the potential business opportunities for TH6-based CPO systems and encourages a more open vendor ecosystem.

今年，博通推出了基于Tomahawk6平台的DavisonCPO交换机，该产品集成了十六个6.4T光引擎。这款交换机ASIC采用台积电N3工艺节点制造，每个封装可提供102.4Tbit/s的带宽。博通委托Micas和Celestica等合约制造商进行整机组装。此外，据报道，日本NTT公司正在采购博通的TH6裸片，并利用自有的光引擎和未从博通采购的光学解决方案，构建其自身的CPO系统。这种方式扩展了基于TH6的CPO系统的潜在商业机会，并促进了更为开放的供应商生态系统。

![](images/a83e79300616d429a3d8de75d67269f504f692034749e0429672a37d134cfc23.jpg)  
Source: SemiAnalysis 来源：SemiAnalysis

As we see greater value for CPO in scale-up fabrics, we believe the first mass-produced CPO system delivered by Broadcom will be in their customers' AI ASICs. Broadcom's experience with CPO makes them an attractive design partner for customers who see CPO on their ASIC roadmap in the medium term. We understand this was a key factor that led OpenAI to choose Broadcom. Interestingly, Google, Broadcom's largest ASIC customer, is the hyperscaler that is most hesitant to deploy CPO in their datacenters. Google's infrastructure philosophy places more emphasis on reliability over absolute performance, and CPO's reliability is a deal breaker for them.

随着我们看到CPO在纵向扩展架构中展现出更大价值，我们相信博通首批量产的CPO系统将应用于其客户的AI专用芯片。博通在CPO领域的技术积累，使其成为那些中期规划中考虑采用CPO技术的芯片客户的理想设计合作伙伴。据我们了解，这正是促使OpenAI选择博通的关键因素。有趣的是，作为博通最大芯片客户的谷歌，却是超大规模数据中心运营商中对部署CPO最为审慎的。谷歌的基础设施理念更侧重于可靠性而非绝对性能，而CPO的可靠性问题对他们而言是决定性障碍。我们认为谷歌短期内不会采用CPO技术。

Future generations of Broadcom CPO endpoints are also moving to the TSMC's COUPE platform - a clear signal that the features COUPE offers provides a path to bandwidth scaling. This will not only be a change in how they package the OE, but also Broadcom's previous generations have used edge coupling as well as MZMs - both of these choices were simpler from an implementation standpoint, but also less scalable as we discussed above. COUPE is biased towards grating coupling and MRMs which is a dramatic change from their existing approach. Despite Broadcom having the most CPO experience, this change in technical approach means that Broadcom must essentially start fresh on some aspects of their technology. The question is how much help TSMC can provide to make designing easier for Broadcom.

博通未来几代的CPO端点也将转向台积电的COUPE平台——这明确表明COUPE提供的功能为带宽扩展开辟了道路。这不仅意味着光学引擎封装方式的改变，而且博通以往几代产品还采用了边缘耦合和MZM调制器——从实施角度来看，这两项选择都更为简单，但如上所述，其可扩展性也较弱。COUPE倾向于光栅耦合和MRM调制器，这与博通现有方案相比是重大变革。尽管博通拥有最丰富的CPO经验，这种技术路线的转变意味着博通在某些技术层面几乎需要从零开始。关键在于台积电能在多大程度上协助博通简化设计流程。

# Intel's CPO Roadmap 英特尔的CPO路线图

![](images/02d164b0114af0ff21faa3bdba10c5830086ed6639aae76fd558fb6bb351eb0a.jpg)  
Source: Intel来源：英特尔

Intel unveiled its CPO roadmap in this year's Intel Foundry Direct Connect and outlined a 4-stage development roadmap

英特尔在今年的英特尔代工直连大会上公布了其CPO技术路线图，并概述了包含四个阶段的发展路径。

2023: In 2023, Intel outlined a concept for advanced electrical package-to-package I/O connectivity as a precursor to optical integration. This milestone focused on enabling high-bandwidth, short-reach electrical links directly between chip packages (bypassing traditional PCB traces) to support multi-die systems. It set the stage for integrating photonics by establishing a package-level I/O infrastructure that could later be augmented with optical channels.

2023年：2023年，英特尔提出了先进电气封装间互联的概念，作为光学集成的先导。这一里程碑着眼于实现芯片封装之间的高带宽、短距电气直连（绕过传统PCB走线），以支持多芯片系统。通过建立可后续增强光学通道的封装级I/O基础设施，为光子学集成奠定了基础。

2024: Intel demonstrated its first-generation CPO solution featuring direct fiber attach. In this approach, optical engine chiplets are coupled directly to optical fibers without any external connector, simplifying the link. At OFC 2024, Intel showcased a 4 Tbit/s (bi-directional) Optical Compute Interconnect (OCI) chiplet co-packaged with a concept Xeon CPU, running error-free data over a single-mode fiber link and delivering 64 lanes at 32 Gbit/s each. The optical interface achieved great efficiency at  $\sim5$  pJ/bit.

2024年：英特尔展示了其首款采用直连光纤的CPO解决方案。该方案将光学引擎芯片直接耦合到光纤，无需任何外部连接器，从而简化了链路。在2024年OFC大会上，英特尔展示了一款4Tbit/s（双向）光计算互连芯片与概念型至强CPU共同封装的方案，通过单模光纤链路实现无误码数据传输，以64通道、每通道32Gbit/s的速率运行。该光学接口能效表现卓越，达到约5pJ/比特。

2025: Intel's second-generation CPO solution incorporates a detachable optical package connector instead of permanent fiber pigtails. Intel engineers developed a glass optical bridge that slots into the side of the package, containing embedded 3D waveguides and mechanical alignment features to interface the on-package photonics with standard fiber connectors. This optical package connector design enables modular assembly, marking a transition toward a more connectorized, serviceable form factor.

2025年，英特尔的第二代CPO解决方案采用了可分离式光模块连接器，而非固定式光纤尾纤。英特尔工程师研发了一种玻璃光学桥接器，可嵌入封装侧面，其中包含嵌入式三维波导与机械对准结构，用于实现封装集成光子器件与标准光纤连接器的对接。这种光模块连接器设计支持模块化组装，标志着向更具连接性、可维护性的形态规格演进。

2027: Intel is targeting a breakthrough in 3D-integrated photonics: vertically stacking photonic components using vertical expanded beam coupling. In this envisioned 3rd-generation design, optical I/O would be routed vertically between die layers (for example, between a photonic interposer layer and logic die) via short free-space or in-glass optical paths. By coupling light vertically through the package, Intel aims to further reduce electrical bottlenecks and enable ultra-high bandwidth chiplet fabrics

2027年：英特尔致力于实现3D集成光子学的突破：采用垂直扩展光束耦合技术实现光子组件的垂直堆叠。在这一前瞻性的第三代设计方案中，光学输入输出将通过短距离的自由空间或玻璃内光路，在芯片层之间（例如光子中介层与逻辑芯片层之间）实现垂直传输。通过封装内部的垂直光耦合，英特尔旨在进一步减少电气瓶颈，在本十年末期实现超高带宽的小芯片互联架构。

# MediaTek CPO plans 联发科技CPO规划

MediaTek, as a custom ASIC design house, is working to integrate CPO capabilities into its design platform. They aim to offer PIC/EIC designs that can work seamless with their custom accelerators. They think that at 200G-per-lane generation, NPC (Near-Packaged Copper) can be an effective solution with fiber pitches  $>900~\mu \mathrm{m}$ ; as data rates rise to the 200-300G range, CPC with denser pitches  $>400~\mu \mathrm{m}$  may become preferable. However, once speeds reach 400G-per-lane or higher, moving toward CPO architecture - with even denser fiber pitches at  $\sim 130~\mu \mathrm{m}$  and more compact interconnect IPs - will likely be necessary.

作为定制化ASIC设计厂商，联发科技正致力于将CPO功能集成至其设计平台，旨在提供可与其定制加速器无缝协作的光子集成电路/电子集成电路设计方案。该公司认为，在单通道200G速率阶段，光纤间距大于900微米的近封装铜缆方案具备应用价值；当数据速率提升至200-300G区间，光纤间距大于400微米的高密度铜缆方案可能更具优势。然而当速率达到单通道400G及以上时，则需要向CPO架构演进——通过采用约130微米的超高密度光纤间距与更紧凑的互连IP方案来实现技术突破。

# CPO Focused Companies 专注于 CPO 领域的公司

While Nvidia, Broadcom and Marvell are forging ahead on their own path, creating their own proprietary solutions, several CPO focused companies are exploring yet another set of approaches. The question for these companies is how they will compete with major switch silicon and GPU/ASIC providers—particularly since most of these incumbents have already announced or demonstrated proprietary solutions. AMD remains the exception: it has not showcased any offerings, though it is known to be

尽管英伟达、博通和美满电子正沿自身路线推进，研发专有解决方案，几家专注于CPO技术的公司却在探索另一套方法。这些公司面临的关键问题是，如何与主流的交换芯片及GPU/ASIC供应商竞争——尤其是考虑到多数现有厂商已公布或展示了各自的专有方案。AMD目前仍是例外：该公司虽未公开任何产品，但已知其正在内部开发光子IP技术。

For OE chiplet providers such as Ayar Labs, Lightmatter, Celestial AI, Nubis, and Ranovus, the challenge is to overtake the established players and deliver solutions compelling enough to be integrated. Ayar Labs, Celestial AI and Ranovus supply full "bookended" systems, meaning customers must adopt their complete end-to-end solutions. Nubis, by contrast, is focusing on more open, standards-based solutions, aiming to streamline implementation and make adoption simpler. On the other hand, there are more radical approaches that form an important part of some companies' product roadmaps – namely the optical interposers from Lightmatter and photonic bridge from Celestial AI. These solutions require a fundamental rethink of both package and host silicon design to unlock their full potential. However, with these approaches comes with elevated costs and significant uncertainty, especially regarding seamless integration with CMOS-based silicon and high-volume manufacturing.

对于像Ayar Labs、Lightmatter、Celestial AI、Nubis和Ranovus这样的OE小芯片供应商来说，挑战在于要超越现有玩家，提供足够吸引人的解决方案以实现集成。Ayar Labs、Celestial AI和Ranovus提供完整的“书挡式”系统，这意味着客户必须采用他们完整的端到端解决方案。相比之下，Nubis则专注于更开放、基于标准的方法，旨在简化实施流程，使采用更为便捷。另一方面，还有一些更为激进的方案，它们构成了某些公司产品路线图的重要组成部分，即来自Lightmatter的光学中介层和Celestial AI的光子桥。这些解决方案需要对封装和主硅设计进行根本性的重新思考，以充分发挥其潜力。然而，这些方法伴随着高昂的成本和巨大的不确定性，特别是在与基于CMOS的硅片无缝集成和大规模制造方面。

Let's start our tour through each of these companies' architecture and go to market plans.

让我们开始逐一了解每家公司的架构及市场进入计划。

Ayar Labs' product is their TeraPHY optical engine chiplet, which can be packaged into XPU, switch ASIC, or memory. The first generation of TeraPHY can deliver 2Tbit/s of uni-directional bandwidth while using just 10W of power. The second gen TeraPHY provides 4Tbit/s of unidirectional bandwidth. It is the world's first UCIe optical retimer chiplet, performing E/O conversion within the chiplet for transmitting the host signal optically onward. The choice of UCIe should make it attractive for customers as it has a standardized interface that can be easily implemented into their host chips.

Ayar Labs的核心产品是TeraPHY光学引擎芯粒，可封装集成至XPU、交换芯片ASIC或内存模组中。初代TeraPHY能以仅10瓦功耗提供2Tbit/s单向带宽；第二代产品则将单向带宽提升至4Tbit/s。作为全球首款采用UCIe标准的光学重定时器芯粒，其在芯粒内部完成电光转换，以光信号形式传输主机数据。选择UCIe标准接口能显著提升客户吸引力——其标准化设计便于客户将其无缝集成至自有主控芯片。

![](images/821dd560fc978561e1cf5b2b7ffaddf6f659f34ebb0b0487bbe36bbda7c47a79.jpg)

Ayar Labs manufactured the first two generations of TeraPHY on GlobalFoundries'  $45\mathrm{nm}$  process as a monolithic solution that integrates both electronics and silicon photonics, while the third generation of TeraPHY instead adopts TSMC COUPE. This close integration of ring modulators, waveguides, and control circuitry helps reduce electrical losses. However, the mature monolithic nodes used in the first two generations constrain the performance of the EIC and is why the first few generations

Ayar Labs 的前两代 TeraPHY 在 GlobalFoundries 的 45 纳米工艺上作为单片方案制造，集成了电子器件与硅光子技术；而第三代 TeraPHY 则改用 TSMC COUPE 工艺。环形调制器、波导及控制电路的高度集成有助于降低电损耗，但前两代所采用的成熟单片工艺节点限制了电子集成电路性能，这也正是早期几代 TeraPHY 调制速率较低的原因。

# Making Optical I/O a Reality

![](images/73658e0020708c95b02b0c3ba314b11e23ce0ca54fdf3b94aaab2f94cdeb55da.jpg)  
Dense optics: Micro-ring modulators

![](images/97cf0a97ae4d903a3221bedb53cec1d6b543a3821295944e5a4cd7a95c07f81a.jpg)  
Monolithic integration with electronics

![](images/084425b4e80b63b57d2edad8b468078217efe083cd7defb13b46a52a876f5dfd.jpg)  
High volume scalable manufacturing

![](images/4d1cd79d76c0d50fb803771f4494a62390c778779d7422cb63111a0ba9882e06.jpg)  
Advanced packaging and fiber attach techniques

![](images/a5eaf0a63240a251c7c4f0b787cf8e4e7b7fff9fd5af8663711232409d2d0f46.jpg)  
Disaggregated multi-wavelength laser sources

![](images/38b8eb8d524fdf961945fdbc5a4d069630bfb827d81fc8c47da5896109bffdb6.jpg)  
Ecosystem and standardization: electrical I/O, wavelengths, data rates

Source: Ayar Labs

来源：Ayar Labs

In the 4 Tbit/s unidirectional second generation code-named “Eagle”, TeraPHY integrates eight 512 Gbit/s I/O ports, each powered by a 32 Gbit/s NRZ x 16-wavelength architecture, modulated by MRM. The external laser source, called SuperNova, is supplied by Swedish company Sivers. The laser combines 16 lambda (“colors”) into one fiber using DWDM. Each port then uses one single-mode fiber pair for transmit (Tx) and receive (Rx), meaning each 4T chiplet connects to a total of 24 fibers - 16 for Rx/Tx and 8 for laser inputs. The company employs edge coupling (EC)

在代号为"Eagle"的4000千兆位每秒单向传输第二代方案中，TeraPHY芯片集成了八个512千兆位每秒输入输出端口，每个端口采用32千兆位每秒  $\mathrm{NRZ} \times 16$  波长架构并经由MRM调制驱动。外部激光源由瑞典Sivers公司提供的SuperNova系统供应，该激光器通过密集波分复用技术将16个波长信道汇聚至单根光纤。每个端口采用单模光纤对实现收发双向传输，这意味着每颗4T计算芯片通过总计24条光纤连接——其中16条用于收/发通道，8条用于激光输入。该公司在其封装工艺中采用边缘耦合方案，同时也具备支持光栅耦合技术的能力。

For scaling bandwidth per chiplet, the company noted that fiber density (currently 24 per chiplet) could realistically double over the next few years as connector technology advances. Additionally, bandwidth per port/fiber could double as well by increasing the per-wavelength data rate, contributing to an overall 4x bandwidth expansion in the near future roadmap.

为实现小芯片的带宽扩展，该公司指出，随着连接器技术的进步，光纤密度（目前为每小芯片24根）在未来几年内有望实现翻倍增长。同时，通过提高每波长数据速率，每个端口/光纤的带宽也可能翻倍，共同推动近期技术路线图中实现整体带宽4倍的提升。

The SuperNova laser is MSA (Multi-Source Agreement) compliant, allowing it to interoperate with other CW-WDM standard optical components.

SuperNova 激光器符合 MSA（多源协议）标准，可与其他连续波-波分复用标准光组件实现互操作。

![](images/b5ad127959782d6d9db1a872ba9769cf719626a9d1b469ddaa31b5822f6cccb2.jpg)  
Figure 3. Ayar Labs' 16-wavelength SuperNova™ light source

Souce: Ayar Labs 来源：Ayar Labs

Ayar's third generation of TeraPHY pivots to using TSMC COUPE and can deliver more than 3x the bandwidth of the second generation at 13.5 Tbit/s uni-directional per each optical engine, with 8 optical engines providing the  $\sim$ 108Tbit/s of total package scale-up bandwidth for the XPU solution featured in the Ayar Labs - Alchip collaboration below. This  $\sim$ 13.5+Tbit/s is achieved using  $\sim$ 200Gbit/s of bandwidth per lambda using PAM4 Modulation.

Ayar 的第三代 TeraPHY 转向采用台积电 COUPE 技术，每个光引擎可提供超过第二代产品 3 倍的带宽，即单向 13.5 Tbit/s。通过 8 个光引擎，可为下文中 Ayar Labs 与 Alchip 合作推出的 XPU 解决方案提供约 108Tbit/s 的总封装级扩展带宽。这约  $13.5 + \mathrm{Tbit} / \mathrm{s}$  的带宽是通过采用 PAM4 调制、每波长约 200Gbit/s 的带宽实现的。

Though Ayar Labs has not disclosed the exact port architecture (i.e. the number of DWDM wavelengths, fibers per FAU, etc), its use of bi-directional optical links means that it will need at most  $\sim 64$  fiber strands for Tx and Rx, and at most dozens more to connect to the external laser source. However – Ayar’s strategy has always been focused on WDM, meaning that that total fiber count per FAU could be as low as 32 in total. Like the first two generations, the third generation of TeraPHY continues to use

Microring Modulators to enable optical chiplets to remain small while enabling CWDM or DWDM as a vector for future bandwidth scaling.

尽管Ayar Labs未公开确切的端口架构（即DWDM波长数量、每个FAU的光纤数等），但其采用的双向光链路意味着最多需要约64根光纤用于收发，最多还需数十根光纤连接外部激光源。然而，Ayar的策略始终聚焦于波分复用（WDM），这意味着每个FAU所需的总光纤数可能低至32根。与第一、二代产品相同，第三代TeraPHY继续采用微环调制器，使光学小芯片保持小巧的同时，支持CWDM或DWDM作为未来带宽扩展的路径。

# New XPU:

# Future Collaboration in AI Accelerator

![](images/bfa54e7f7505a5d2f04bc695bacad24e0c7359dd2660afb3456b5c3539d37bf8.jpg)  
semianalysis

2 Full Reticle AI Accelerators  
4 Protocol Converter Chiplets  
8 Ayar Labs TeraPHY™ Optical Engines  
8HBM  
IPD

![](images/3c4d78be5999610b488329ff0372d89e48da96d338b93f54c05a2efd12607b8d.jpg)

![](images/b2d0b50763936f3092cbfb5e541adb3e80de735182c1acc3aa1ee7ed44633b6f.jpg)

AyarLabs

![](images/a43968769eaba11599ed6542295a28935c92357a3b7832e0600f23f37f95bc76.jpg)

- Optics brought directly on-package  
High bandwidth, high radix  
Low latency, low end-to-end energy  
I/O protocol converter chiplets  
- UClé-A to UClé-S  
Scale-up protocol endpoint  
- IPD - Integrated Passive Device  
Improving package step response  
- Customize capacitors

Ayar Labs Optical Engines on a common substrate with Alchip's solutions

Silicon Heart of AI

Source: Ayar Labs, Alchip

来源：Ayar Labs，Alchip

Ayar Labs has also partnered with Alchip and GUC to enable integration of their chiplet into Alchip and GUC's XPU solutions. The above example illustrates an XPU with two reticle size compute dies and 8 TeraPHY optical engines, which could enable up to 108 Tbit/s uni-directional of bandwidth.

Ayar Labs 还与 Alchip 和 GUC 合作，使其小芯片能够集成到 Alchip 和 GUC 的 XPU 解决方案中。上述示例展示了一款配备两个光罩尺寸计算芯片和 8 个 TeraPHY 光学引擎的 XPU，可实现高达 108 Tbit/s 的单向带宽。

At Hot Chips 2025, Ayar Labs shared results a slow thermal cycling link test - showing over four hours of thermal cycling at a rate of about 5C/min, demonstrating strong link BER throughout.

在 Hot Chips 2025 大会上，Ayar Labs 分享了慢速热循环链路测试结果——显示在约  $5^{\circ} \mathrm{C}$  /分钟的变化速率下进行了超过四小时的热循环测试，全程保持极低的链路误码率。

![](images/39967e8bc08e124611cf39aed893482ca41b487d8aa3f097761cb368decb7e5c.jpg)  
System EVT: Thermal Cycling Link Test

![](images/54751561222e41534f0c9c3d72c5532a87bdf3ec1b9819ff31570a0b6470bed7.jpg)

AyarLabs

Source: Ayar Labs

来源：Ayar Labs

However, studying the MRM's resilience against rapid changes in temperature is just as important as demonstrating the stability of the link over a wide temperature range over a long period of time. In the same Hot Chips talk, Ayar explained how they opted to emulate a fast temperature ramp by sweeping laser wavelength in lieu of having an on-package ASIC that can actually perform the 0 to 500W step. Control circuits detect whether the ring resonance drifts – this can be caused by either the incoming laser changing wavelength or by a change in ring temperature, so they sweep the laser wavelength at rate that corresponds to an equivalent change in temperature. For example a  $20\mathrm{nm/s}$  sweep would simulate a 64C change over 0.2 seconds, amounting to

然而，研究微谐振器模组在温度快速变化下的稳定性，与证明其在宽温范围内长期工作的稳定性同样重要。在同一场Hot Chips演讲中，Ayar阐述了他们如何选择通过扫描激光波长来模拟快速温升，而无需依赖能真正实现0到500W阶跃变化的封装内专用集成电路。控制电路会检测环形谐振腔的共振是否发生漂移——这种漂移可能源于入射激光波长的改变，也可能由环形腔温度变化引起，因此他们以对应等效温度变化的速度扫描激光波长。例如，每秒20纳米的扫描速度可模拟0.2秒内64摄氏度的变化，相当于每秒320摄氏度。这项研究表明，在高达每秒800摄氏度的温度变化下，系统未出现任何比特错误。

# On Study:  
ged 500W ASIC Link Thermal Tr

![](images/373878e287718a7ebac555d6ad8f207429ab72a9a6abb67365198f57fa555cff.jpg)

![](images/801f5172da6166b09f78ac5d8fb8e10c78128cb2133e67985e7652832be46b7a.jpg)

# on Study: Links up to  ${800}^{ \circ  }\mathrm{C}/\mathrm{s}$  (E

![](images/72543efdbb38009ae8e337a0c24f625f10ebbbb16b7032822b2c84e992bd5a3d.jpg)

Source: Ayar Labs

来源：Ayar Labs

Ayar Labs has a wide array of strategic backers including GlobalFoundries, Intel Capital, Nvidia, AMD, TSMC, Lockheed Martin, Applied Materials, and Downing.

安亚实验室拥有广泛的战略支持者，包括格芯、英特尔资本、英伟达、超威半导体、台积电、洛克希德·马丁、应用材料和道宁公司。

# Nubis 努比斯

Nubis was recently acquired by Ciena in October 2025. Similar to Ayar, Nubis offers optical engine chiplets to integrate with customer host silicon, but with an emphasis on single wavelength connections. Nubis has focused on interoperability – both protocol and mechanical (I.e., pluggable) – which has determined their technology choices. Nubis also has a broader mission to address the I/O wall in general, and their

努比斯于2025年10月被西雅那公司收购。与安亚类似，努比斯提供可与客户主机芯片整合的光引擎芯粒，但侧重于单波长连接。努比斯专注于互操作性——包括协议和机械（即可插拔）方面——这决定了其技术选择。努比斯的使命更广泛，旨在全面解决I/O墙问题，其解决方案涵盖光与铜两种技术。

Their existing optical engine product is the Vesta 100 1.6T NPX optical engine. It is a socketable module that offers 1.6T of bi-directional bandwidth with 16 lanes of 100G. The module has a footprint of  $6 \times 7 \mathrm{~mm}$ . Nubis, unlike other companies, are using MZMs in large part due to the interoperability, reliability, and maturity of the modulator. The other major design choice is that the Nubis is designed to be compatible with IEEE/OIF standards-compliant electrical interfaces as they believe most ASIC developers will continue to utilize these technologies.

该公司现有的光引擎产品为Vesta1001.6TNPX光引擎。这款可插拔模块提供1.6T双向带宽，含16条100G通道，尺寸为6x7毫米。与其他公司不同，努比斯主要采用马赫-曾德尔调制器，因其具备互操作性、可靠性和成熟的技术优势。另一项重要设计选择是：努比斯产品兼容符合IEEE/OIF标准的电气接口，该公司认为大多数ASIC开发商将继续沿用这些技术。

A key point of differentiation for Nubis is how they couple fiber. Nubis couples the surface of the PIC, and specifically they use a thin piece of glass to help route and align the fibers. Unlike edge coupling where optical fibers are connected to the chip's edge, Nubis's 2D fiber array approach involves connecting optical fibers from the top of the silicon photonics die.

Nubis 的一个关键差异化特点在于其光纤耦合方式。该技术采用表面耦合方案，特别使用薄玻璃片辅助光纤的布线与对准。与边缘耦合技术（即光纤连接至芯片边缘）不同，Nubis 的二维光纤阵列方法实现了从硅光芯片顶部进行光纤连接。

Looking at the diagram below: the PIC (green at bottom) contains modulators, photo detectors and waveguides with EICs mounted on top. The red poles are optical fibers, while the block that contains the optical fibers is a glass block (FAU) which is used as a fiber holder. The FAU has laser-drilled holes at the top of the block to ensure exact fiber positioning. By employing a 2D fiber array, they are able to connect 36 optical fibers (16 for transmit, 16 for receive, 4 for lasers) to the PIC and avoid the need for WDM to get more lambdas over fewer fibers. This makes the Nubis FAU one of the

观察下方示意图：位于底部的绿色部分为光子集成电路(PIC)，集成了调制器、光电探测器以及波导，其上搭载了电子集成电路(EIC)。红色柱状体为光纤，而容纳光纤的模块为玻璃块(FAU)，用作光纤固定器。FAU在模块顶部设有激光钻孔，以确保光纤的精确定位。通过采用二维光纤阵列，他们能够将36根光纤（16根用于发送、16根用于接收、4根用于激光源）连接至PIC，无需借助波分复用技术即可在较少光纤上实现更多波长传输。这使得Nubis FAU成为当前已量产产品中密度最高的方案之一。

![](images/2d071968c56706dbf17cec536f1a0acf865ed15fdb328de35836d4118904ede3.jpg)  
Source: Nubis  
来源：Nubis

While 2D fiber arrays are on the roadmap for companies like TSMC and a key advantage to vertical coupling, no one apart from Nubis is shipping this yet which

distinguishes them, though others plan to move to 2D arrays later on.

尽管台积电等公司已将二维光纤阵列列入规划蓝图，这也是垂直耦合的一个关键优势，但目前除Nubis外尚未有其他厂商实现产品出货——这使其独树一帜，不过其他公司也计划在未来转向二维阵列技术。

The optical fibers go up and they bend sideways by employing special optical fibers, termed FlexBeamGuide, developed by Sumitomo Electric that is able to exhibit high reliability and low loss whilst being bent at a 90-degree angle.

这些光纤向上延伸，并通过采用由住友电工开发的特殊光纤实现侧向弯曲，这种名为FlexBeamGuide的光纤能够在90度弯曲时展现出高可靠性和低损耗。

Another benefit of using a 2D array rather than edge coupling is that you are less physically limited by the number of fibers that can be connected. As seen in the diagram below, using Nubis's 2D Fiber array structure, multiple rows of optical engines can be placed around the ASIC, increasing bandwidth density provided the package permits that.

采用二维阵列而非边缘耦合的另一个优势在于，物理上可连接的光纤数量限制更小。如下图所示，利用Nubis的二维光纤阵列结构，只要封装允许，可以在ASIC周围布置多排光引擎，从而提升带宽密度。

![](images/f600383a74bac094a0aeceadc5f597b86a7db7f555d4b86e1897417cc268908f.jpg)

![](images/383dea0cc987775dc714d19058369e89e5ed1d357ee4e08a2f1f2f091d573d67.jpg)

![](images/5557c8db9ada071bf9d526b8613abb5ab6ae7fb30b65d109a7f202dc191b6381.jpg)

In April 2025, Nubis announced the availability of its next generation PIC, a 16 x 200G per lane silicon photonics IC with unidirectional beachfront density of 0.5Tbps/mm (which matches electrical host interface densities). In addition, Nubis announced a partnership with Samtec whereby Nubis would sample a 32x 200G (6.4T) optical module snap-in compatible with Samtec Si-Fly HD Co-Packaged copper connector. Compared to alternative CPO approaches, this approach enables a common copper and optical footprint; this also over time could create an open pluggable ecosystem for deploying CPO.

2025年4月，Nubis宣布推出其下一代光子集成电路（PIC），这是一款每通道16x200G的硅光子IC，其单向海滩密度达到0.5Tbps/毫米（与主机电气接口密度相匹配）。此外，Nubis还宣布与Samtec达成合作，将提供一款兼容Samtec Si-Fly HD共封装铜连接器的32x200G（6.4T）光学模块样品，该模块支持卡扣式安装。相较于其他共封装光学方案，这种方法实现了铜缆和光学的通用封装；随着时间的推移，这有望打造一个开放的、可插拔的生态系统，以促进共封装光学的部署。

Lastly, in copper, Nubis has also announced and demonstrated at OFC their linear redriver chip, Nitro, for active copper cables (ACC's) that can extend the reach of 200G over copper to several meters. This is done in partnership with Amphenol who will build ACC's based on the Nitro linear redriver.

最后，在铜缆技术方面，Nubis同样在OFC上宣布并展示了其线性重驱动芯片"Nitro"，该芯片专为有源铜缆设计，可将200G信号在铜缆上的传输距离延长至数米。这是与安费诺公司合作完成的，安费诺将基于Nitro线性重驱器制造有源铜缆。

# Celestial AI

Celestial AI is an IP, products, and systems company specializing in optical interconnect solutions for AI scale-up networks. The main goal of the company's technology is to build photonic devices (modulators, PDs, waveguides, etc.) into interposers coupled with an interface with the outside world (GC with an FAU). The diagram below is a good representation of Celestial AI's suite of photonics-based

Celestial AI 是一家专注于 AI 扩展网络光互连解决方案的知识产权、产品和系统公司。其核心技术目标是将光子器件（调制器、光电探测器、波导等）集成至中介层中，并与外部世界接口（带光纤阵列单元的光栅耦合器）相耦合。下图很好地展示了 Celestial AI 基于光子的互连解决方案套件，该公司将其称为"光子织物  ${}^{\mathrm{TM}}$  (PF)。

# Celestial AI product portfolio

# Connectivity products: PFLinkTM

# PF Chiplets

Package-level UALink compatible

XPU/Switch connectivity

# PFIP

Silicon-level XPU connectivity  
AMS IP (E-O-E1 technology)  
- OMIB™ (optical multi-chip interconnect bridge)  
Assembly, advanced packaging, fiber attach unit (FAU)

# 3 PF-NIC

MCM2 package for server-level connectivity

![](images/ab55e7d052a44d1436806b53b42e28e98c585033c06fd764a26de0121752778b.jpg)

![](images/6e5b53430e1813105308ec48e8b871821ae855c0db5fa786400057f430a79c66.jpg)  
semianalysis

# System products

![](images/5a9904ea8331ed4f86e3a85f3781b67e4b8f52c414685b78fe3bcae74d1c4f8c.jpg)

![](images/9c6e54f0e2ba14b5c5a5c2d012c3e78ba9c59bd74628e3734ecd1c0fb8501bd7.jpg)  
PF SwitchesTM and appliances

PF Module MCM2 package for scale-up fabric and in-network memory

# 5 PF Switches3

Rack-scale scale-up switch

PF Appliances

Rack-scale scale-up switch with in-network memory

# Software

Link, system and fleet level for link management, telemetry, RAS, and insights

Proposed acquisition of Celestial AI by Marvell remains subject to closing

© 2025 Celestial AI. All rights reserved.

MARVELL INDUSTRY ANALYST DAY 2025

24

Source: Celestial AI

来源：Celestial AI

# Celestial AI Photonic Fabric™ scale-up networks

# Ethernet connectivity

for scale-out networks

# Photonic Fabric

for scale-up networks

Reach: 50 meters

Bandwidth/package: 100s of Tbps

Energy: 2.5 pJ/bit (full E-O-E link)

Latency: XPU-XPU: <150 ns

$/Gbps: <$0.05 PFLinkTM

Memory semantic FLITs (flow control units) In-network memory

In-network collectives processing

$\sim 15\%$

XPU-to-XPU

traffic

\~85%

XPU-to-XPU

traffic

![](images/3dbbc34b2a17d290778302d0e8518eca7a04a1227bb2f9a7bf84f2760116f94c.jpg)

semianalysis

![](images/0c7b5573d3970ba1b59554cf0ec4dc757bf160646dc06e009bbe0161ae8e877f.jpg)

ToR switch

![](images/e00d7352883780442c325f6a5ec0e1742c4fa66d4f29c4f4d8def5656318af02.jpg)

Scale-out network

Ethernet or InfiniBand

Network Addressing

Memory addressing

Photonic Fabric™ scale-up network

$^{1}$ Gen2 PFLink™, including SerDes, Tx/Rx electronics and photonics, laser power <50m reach; E-O-E = Electrical-Optical-Electrical

2Celestial Al estimates

# High-bandwidth, low-latency, low-power connectivity for massive XPU clusters

Photonic Fabric™ (PF) Chiplets are TSMC 5nm chiplets incorporating die-to-die interfaces like UCIe and MAX PHY, enabling XPU-to-XPU, XPU-to-Switch, and XPU-to-Memory connectivity. They can be co-packaged by customers alongside their XPUs, delivering higher bandwidth density and lower power consumption than CPO products based on electrical SerDes interfaces. Celestial AI develops these chiplets on a per-customer basis to accommodate specific D2D interfaces and protocols. The first generation of PF Chiplet supports a bandwidth of 16 Tbit/s, while the second generation will deliver 64 Tbit/s.

光子织物TM（PF）芯粒采用台积电5纳米工艺，集成了UCIe和MAXPHY等芯粒间接口，可实现XPU间、XPU与交换机以及XPU与存储器之间的连接。客户可将其与自身的XPU协同封装，相比基于电学SerDes接口的共封装光学（CPO）产品，能提供更高的带宽密度和更低的功耗。Celestial AI根据客户的具体需求开发这些芯粒，以适配特定的D2D接口和协议。第一代PF芯粒支持16Tbit/s的带宽，而第二代将提供64Tbit/s的带宽。

Optical chiplets offer a strong power advantage compared to traditional copper traces. Traditional copper cables with linear SerDes at 224G require  $\sim 5$  pJ/bit. With two ends required, the total power consumption is  $\sim 10$  pJ/bit. Celestial AI's solution requires just  $\sim 2.5$  pJ/bit for the entire electrical-optical-electrical link (plus  $\sim 0.7$  pJ/bit for the external laser).

相较于传统铜缆，光子芯粒具有显著的能效优势。在224G线性SerDes下，传统铜缆每比特功耗约5皮焦；由于需要两端连接，总功耗达到约10皮焦/比特。而CelestialAI的技术方案，其完整电-光-电链路功耗仅需约2.5皮焦/比特（外加约0.7皮焦/比特的外置激光器功耗）。

Next, the Photonic Fabric™ Optical Multichip Interconnect Bridge™ (OMIB™) is essentially a CoWoS-L style or EMIB style packaging solution. It adds photonics directly onto the embedded bridge in the interposer so that the bridge can move data directly to point of consumption. It offers higher overall chip bandwidth than PF

接下来是光子互连架构  $\mathrm{TM}$  光学多芯片互连桥接技术  $\mathrm{TM}$ （ $\mathrm{OMIB}^{\mathrm{TM}}$ ）。该技术本质上采用类 CoWoS-L 或 EMIB 封装方案，将光子元件直接集成在转接板内的嵌入式桥接结构中，使桥接器能够将数据直接传输至使用终端。相比光子小芯片架构，该方案能提供更高的整体芯片带宽，因为它不受芯片边缘带宽限制的约束。

In traditional interposers or substrates with metal interconnects, placing I/O at the center of the chip is impractical because it would create excessive routing complexity and severe crosstalk issues due to high-density signal congestion. However, with the OMIB optical interposer, Celestial AI is able to place the interposer right beneath the ASIC, bypassing shoreline limitations and enabling faster, more efficient data movement with minimal crosstalk.

在传统采用金属互连的转接板或基板上，将输入输出接口置于芯片中心并不现实，因为这会导致布线极度复杂，且高密度信号拥堵会引发严重的串扰问题。然而，借助OMIB光学转接板技术，Celestial AI能够将转接板直接置于专用集成电路下方，从而绕过边缘布局的限制，实现更快、更高效的数据传输，同时将串扰降至最低。

Optical interposers allow I/O to be placed anywhere on the chip, as optical waveguides experience negligible signal degradation over distance, removing the traditional constraint of shoreline as we know it. They also eliminate crosstalk since light signals in different waveguides do not interfere like electrical signals in densely packed copper traces as they are highly confined within the waveguide core with only a small evanescent field outside in the cladding. This ground-up rearchitecting of I/O design and placement fully takes advantage of the potential that optics provides.

光学中介层允许I/O放置在芯片的任何位置，因为光波导在距离上产生的信号衰减可以忽略不计，从而消除了我们所熟知的海岸线这一传统限制。它们还消除了串扰，这是因为不同波导中的光信号不会像密集铜导线中的电信号那样相互干扰，光信号被高度限制在波导芯层中，外部包层中仅有微小的倏逝场。这种对I/O设计和布局的彻底重构，充分利用了光学技术所蕴含的潜力。

# OMIB: Embedded Photonic Fabric

# Optical Multi-Chip Interconnect Bridge (OMIB)

![](images/2274e1e7976a6b9d5d6bd12e2b6749ab97d33f054263ef238256b45082edd31a.jpg)

# OMIB Benefits:

Optical Integration in multi-kW package  
Each die has a high number of high-speed I/O  
NO Beachfront limitations: Available for I/O and Memory  
- Reduces package-to-package I/O latency and power  
- Compatible with CoWoS & glass panel integration  
Highest package I/O density (80+ fiber FAUs, HVM process)  
EAM thermally stable modulation

![](images/2e197f238984bcc81bbdef075e9a36f09093dd55bf33d4c9e54f20ff9f847473.jpg)

![](images/0e51fdf83aabfec3ab7cd89ba56b29add99b7e84359314e79c0c843b07d5292b.jpg)

# Highest Density Optical Interconnectivity to Multi-Chip Packages

Source: Celestial AI

来源：Celestial AI

# Celestial AI Photonic Fabric™ chiplet

![](images/5e3d7087a3563ce4ce17cd2d24cce6c16f4240dc868982a1dcb4c140905cb7a7.jpg)

Source: Celestial AI, Marvell

来源：Celestial AI,Marvell

The idea of an optical interposer or channeling optical signals through an advanced package has a few similarities to Lightmatter's solution in that they both route optical signals below the logic chips thereby avoiding shoreline constraints, but there are a few key differences. Celestial AI adopts a photonic bridge that is akin to a silicon

bridge (think like the CoWoS-L silicon bridge) whereas Lightmatter uses a large multi-reticle photonic interposer that sits below a number of individual chips. Lightmatter's concept is more ambitious in scope - aiming for  $4,000 \mathrm{~mm}^{2}$  interposer sizes in its M1000 3D Photonic Superchip while also aiming to support optical circuit switching within the interposer and a very high 114 Tbit/s of total aggregate bandwidth.

光学中介层或将光信号通过先进封装进行传输的概念，与Lightmatter的解决方案有几分相似之处，因为两者都将光信号布设在逻辑芯片下方，从而避免了海岸线约束。不过，它们也存在一些关键差异。Celestial AI采用的是光子桥接技术，类似于硅桥接（可以将其想象为CoWoS-L硅桥），而Lightmatter则使用一种大型多光罩光子中介层，它位于多个独立芯片之下。Lightmatter的概念在范围上更为宏大——其M1000 3D光子超级芯片的目标是实现4000平方毫米的中介层尺寸，同时致力于在中介层内部支持光路交换，并实现高达114Tbit/s的总聚合带宽。

![](images/9df3bd630fa2d16f52e9cf5ea8120a2c68632a9a7479973056656a85c199d408.jpg)  
Celestial AI Photonic Fabric™ Link: PFLink™

![](images/394af0950b7011b7f49f66e856f34e77ff622deb5fe49bb50452dfc3759a1be5.jpg)

# Photonic I/O Reach

① Within chip mm  
2 Within package (Die-to-Die or Die-to-Chiplet) mm  
3 Package-to-package m  
4 Package-to-fabric systems m

MARVELL Essential technology, done right 9

Source: Celestial AI, Marvell

来源：Celestial AI, Marvell

Lastly, Celestial AI offers the Photonic Fabric™ Memory Appliance (PFMA), a high-bandwidth, low-latency scale-up fabric with in-network memory built on TSMC 5nm with 115.2T total bandwidth that can connect 16 ASICs at 7.2T scale-up bandwidth per each ASIC. Notably, PFMA is the world's first silicon device with on-die optical I/O located in the center of the chip, leaving scarce perimeter physical I/O's for memory

controllers. This positions the PFMA as a “warm” memory tier between host CPU memory and storage for KVCache offloading.

最后，Celestial AI 公司推出了光子结构内存设备，这是一款高带宽、低延迟的纵向扩展结构，内置网络内存，采用台积电 5 纳米工艺，总带宽达 115.2T，可连接 16 颗 ASIC，每颗 ASIC 的纵向扩展带宽为 7.2T。值得注意的是，这款内存设备是全球首款在芯片中心集成片上光输入/输出的硅器件，从而将稀缺的周边物理输入/输出资源留给内存控制器。这使得内存设备能够作为主机 CPU 内存与存储之间的“温”内存层，用于卸载键值缓存。

A key differentiator of Celestial AI's technology is its use of an Electro Absorption Modulator (EAM). Part 3 of this article described in more detail how EAMs work and discusses the advantages and trade-offs when it comes to EAM. We repeat the bulk of this discussion here as understanding the pros and cons of EAMs is key to understanding Celestial's go to market.

Celestial AI 技术的一个关键差异化在于其采用的电吸收调制器技术。本文第三部分已详细描述了电吸收调制器的工作原理，并讨论了其优势与取舍。我们在此重复大部分讨论内容，因为理解电吸收调制器的优缺点，是理解 Celestial AI 市场战略的关键。

EAMs have several advantages compared to MRMs and MZIs:

与MRM和MZI相比，EAM具有多项优势：

- Clearly - both EAMs and MRMs have control logic and heaters that act to stabilize both against variations in temperatures, but EAMs have fundamentally less sensitivity to temperature. Compared to MRMs, EAMs have much better thermal stability above  $50^{\circ}\mathrm{C}$  while MRMs are very sensitive to temperature. A typical stability of 70-90 pm/C for MRMs mean that a  $2^{\circ}\mathrm{C}$  variation shifts resonance by 0.14nm, well beyond the 0.1nm resonance shift at which MRM performance collapses. In contrast, EAMs can tolerate an instantaneous temperature shift of up to  $35^{\circ}\mathrm{C}$ . This tolerance is important in particular for Celestial AI's approach as their EAM modulator resides within an interposer beneath a high-XPU power compute engine that dissipates hundreds of watts of power. EAMs can also tolerate high ambient temperature ranges of around  $80^{\circ}\mathrm{C}$  which may be applicable for chiplet applications which sit next to the XPU and

显然，EAM 和 MRM 都配备有控制逻辑和加热器以稳定温度变化的影响，但 EAM 从根本上对温度的敏感度更低。与 MRM 相比，EAM 在超过  $50^{\circ} \mathrm{C}$  时具有更好的热稳定性，而 MRM 对温度非常敏感。MRM 典型的稳定性为  $70-90 \mathrm{pm} / \mathrm{^\circ C}$ ，这意味着  $2^{\circ} \mathrm{C}$  的变化会导致共振偏移 0.14 纳米，远超 MRM 性能崩溃时的 0.1 纳米共振偏移阈值。相比之下，EAM 能够承受高达  $35^{\circ} \mathrm{C}$  的瞬时温度变化。这种耐受性对于 Celestial AI 的方案尤为重要，因为他们的 EAM 调制器位于一个中介层下方，紧邻高功耗 XPU 计算引擎，其功耗高达数百瓦。EAM 还能耐受高达约  $80^{\circ} \mathrm{C}$  的高环境温度，这可能适用于位于 XPU 旁边而非下方的 Chiplet 应用。

- Compared to MZIs, EAMs are much smaller in size and consume less power as the relatively large size of MZIs requires a high voltage swing, amplifying the SerDes to achieve a swing of 0-5V. Mach Zender Modulators (MZMs) are on the order of  $\sim 12,000\mathrm{mm}^2$ , EAMs at around  $250\mathrm{mm}^2$  (5x50mm) with MRMs at between  $25\mathrm{mm}^2$  and  $225\mathrm{mm}^2$  (5-15mm² in diameter). MZIs also require more power usage for the heaters needed to keep such a large device at the desired bias.

与 MZI 相比，EAM 在尺寸上要小得多且功耗更低，因为 MZI 的尺寸相对较大，需要高电压摆幅，通过放大 SerDes 以实现 0-5V 的电压摆动。Mach Zender 调制器(MZM)的尺寸约为  $12,000\mathrm{mm}^2$ ，而 EAM 约为  $250\mathrm{mm}^2$ （5x50mm），MRM 则介于  $25\mathrm{mm}^2$  至  $225\mathrm{mm}^3$  #之间（直径为  $5-15\mathrm{mm}^2$ ）。此外，MZI 还需要更多的功率来驱动加热器，以保持如此大的器件处于所需的偏置状态。

On the other hand, there are a few drawbacks in using GeSi EAMs for CPO:

另一方面，使用锗硅电吸收调制器也存在一些缺陷：

Physical modulator structures built on Silicon or Silicon Nitride such as MRMs and MZIs have been perceived to have far greater endurance and reliability than GeSi based devices. Indeed, many worry about the reliability of GeSi based devices given the difficulty of working with and integrating Germanium-based devices, but Celestial argues that GeSi based EAMs, which are essentially the reverse of a Photodetector, are a known quantity when it comes to reliability given the

采用硅或氮化硅构建的物理调制器结构，如MRM和MZI，被认为具有远高于基于锗硅器件的耐久性和可靠性。实际上，鉴于锗基器件的工艺难度和集成挑战，许多人对基于锗硅器件的可靠性感到担忧，但Celestial公司指出，基于锗硅的电吸收调制器本质上与光电探测器相反，考虑到如今收发器中光电探测器无处不在的现状，其可靠性已是公认的已知特性。

- GeSi modulators' band edge is naturally in the C-band (i.e. 1530nm-1565nm). Designing quantum wells to shift this to the O-band (i.e. 1260-1360nm) is a very difficult engineering problem. This means that GeSi based EAMs will likely form part of a book-ended CPO system and cannot easily be used to participate in an open chiplet-based ecosystem.

GeSi 调制器的带隙边缘自然处于 C 波段（即  $1530\mathrm{nm}-1565\mathrm{nm}$ ）。设计量子阱将其移至 O 波段（即  $1260-1360\mathrm{nm}$ ）是一个极其困难的工程难题。这意味着基于 GeSi 的 EAM 可能仅能构成封闭式 CPO 系统的边缘组件，难以融入开放的芯粒化生态系统。

- Building out a laser ecosystem around C-band laser sources could have diseconomies of scale when compared to using the well-developed ecosystem around O-band CW laser sources. Most datacom lasers are built for the O-band but Celestial points out that there are considerable volumes of 1577nm XGS-PON lasers manufactured. These are typically used for consumer fiber to the home and business connectivity applications.

围绕C波段激光源构建激光生态系统与利用O波段连续波激光源成熟的生态系统相比，可能会存在规模不经济的问题。大多数数据通信激光器是为O波段设计的，但Celestial指出目前存在大量1577nmXGS-PON激光器产能，这类激光器通常用于消费级光纤到户及商业连接场景。

A SiGe EAM has an insertion loss of around 4-5dB vs 3-5 dB for both MRMs and MZIs. While MRMs can be used to directly multiplex different wavelengths, EAMs require a separate multiplexer to implement CWDM or DWDM, adding slightly to the potential loss budget.

SiGe 电吸收调制器的插入损耗约为 4-5dB，而 MRM 和 MZI 的插入损耗均在 3-5dB 之间。虽然 MRM 可直接用于多路复用不同波长，但 EAM 需要单独的复用器来实现 CWDM 或 DWDM，这会略微增加潜在的损耗预算。

Overall, Celestial AI has been working to innovate its custom links – they don’t rely on any gearbox components, offering better latency and power efficiency, and are adaptive to different types of protocols. As mentioned earlier, Celestial AI is the only major player that is mainly using EAMs for modulation. One key implication is that they will also have some work ahead of them integrating their EAM design into a foundry whereas other CPO companies can lean on TSMC COUPE where MRMs and related heaters are already part of the PDK.

总的来说，Celestial AI 一直在努力创新其定制链路——它们不依赖任何齿轮箱组件，提供了更低的延迟和更高的能效，并能够自适应不同类型的协议。如前所述，Celestial AI 是主要使用 EAM 进行调制的唯一主要参与者。一个关键的影响在于，他们还需要将 EAM 设计整合到代工厂中，而其他 CPO 公司可以依靠台积电的 COUPE 技术，其中 MRM 和相关加热器已经是 PDK 的一部分。

# Celestial AI Silicon Photonics Differentiation

![](images/f2981adf596aef95cfe8b7b753293d9234307b1649b3af139a0876d5ce075577.jpg)

![](images/f7b7464f5a00557db60a616368d7c51e2b42aa0195b3de492aece2c75d4e1f22.jpg)

![](images/a2aaa7a2170a04e3d0da1ddbdfbf0c043f80d88e73368672d3ece88feac87d7a.jpg)  
C

Metric  
MZI  
Ring Modulator  

<table><tr><td>Size (Area)</td><td>~12,000μm²
(1,200x10μm)</td><td>~225μm²
(15x15μm)</td></tr><tr><td>Thermal Stability*</td><td>Yes (&gt;50°C)</td><td>No (&lt;1°C)</td></tr><tr><td>Speed (Data Rate)</td><td>56+Gbps</td><td>56+Gbps</td></tr><tr><td>Power</td><td>High Power</td><td>Low Power</td></tr><tr><td>Optical Bandwidth</td><td>Optically Broadband</td><td>Narrow Band (&lt;1nm)</td></tr><tr><td>XPU Integration</td><td>Low BW Density</td><td>Thermal Incompatibility</td></tr></table>

EAM

$\sim 250\mu \mathrm{m}^2$  (5x50μm)

Yes  $(>50^{\circ}C)$

56+Gbps Low Power

30nm Ideal

celestial A!

![](images/78643912d599279e5bd2f62f4fd1d8c3fcd48d91fb84c0e2182b95fda7271625.jpg)

* Modulator device inherent thermal dynamic stability, required for integrated XPU operating temp variations

EAMs: Electro Absorption Modulators The Solution for Scale-Up Interconnect

#

© 2025 Celestial AI. All rights reserved.

Source: Celestial AI

来源：Celestial AI

![](images/106c2bf8e195d362046365deb17ce3cc2f5b39f69eed6ade6adef25e09be1527.jpg)  
EAM Thermal Stability  $>85^{\circ}C$  range with DC Bias

In the immediate term, Celestial AI is committing to an ambitious timeline for the release of the chiplet. Marvell announced in the transaction summary that their estimated revenue run rate from Celestial at the end of January 2028 (the end of Marvell's Fiscal Year 2028 – i.e. F1/28) is expected to reach $500 million. At the Barclay's Global Technology Conference, they further added that this run rate is expected to double to $1B by the end of Calendar Year 2028 (with most of CY28 falling into Marvell's FY ending Jan 2029 – i.e. F1/29), implying a 2-year period from now to

短期内，Celestial AI 已承诺制定一个雄心勃勃的时间表来发布这款芯粒。Marvell 在交易摘要中宣布，预计到 2028 年 1 月底（即 Marvell 2028 财年结束日——即 F1/28），其来自 Celestial 的年度化收入运行率将达到 5 亿美元。在 Barclay's 全球技术大会上，他们进一步补充说，这一运行率预计到 2028 日历年年底将翻倍至 10 亿美元（2028 日历年的绝大部分时间落入 Marvell 2029 年 1 月结束的财年——即 F1/29），这意味着从现在起到 2027 年底的两年内，该产品将实现商业可行性。

As part of the deal terms, an additional $2.25B of payout to Celestial AI's equity holders is contingent upon the company achieving a cumulative revenue of at least $2.0 billion by January 2029 (the end of Marvell's Fiscal Year 2029 – i.e. F1/29). This first milestone towards that full payout is achieving $500M of cumulative revenue by January 2029 for one third of the payout. The $1B revenue run rate expected exiting F1/29 is half of the earn-out amount – implying that Celestial will need to add additional customers to the order book to achieve the $2B earn-out target.

作为交易条款的一部分，另有22.5亿美元的款项将支付给CelestialAI的股东，前提是公司在2029年1月（即迈威尔科技2029财年末，F1/29）之前实现累计至少20亿美元的营收。实现全额支付的第一项里程碑是，在2029年1月之前达到5亿美元的累计营收，对应三分之一的支付额度。预计在F1/29财年末实现10亿美元的年化营收率仅占盈利支付总额的一半，这意味着Celestial需要在订单簿中增加更多客户才能实现20亿美元的盈利支付目标。

<table><tr><td>Transaction consideration</td><td>$3.25 billion payable at closing, consisting of $1.0 billion in cash, as well as approximately 27.2 million shares of Marvell common stock, having a value of $2.25 billion
Up to $2.25 billion in contingent consideration tied to milestone achievements. The first milestone representing one-third of the earnout consideration, will be achieved if Celestial AI reaches cumulative revenue of at least $500 million by the end of Marvell&#x27;s fiscal¹ year 2029. The full earnout would be paid if Celestial AI&#x27;s cumulative revenue by the end of Marvell&#x27;s fiscal¹ year 2029 exceeds $2.0 billion.</td></tr><tr><td>Financial impact</td><td>Accretive to non-GAAP earnings 2H fiscal¹ 2028
Expect revenue to reach $500 million annualized run rate by Q4 fiscal¹ 2028
$1 billion annualized run rate revenue by Q4 fiscal¹ 2029
Adds high-value Photonic Fabric™ optical scale-up platform</td></tr><tr><td>Management and governance</td><td>David Lazovsky (CEO), Preet Virk (COO), Philip Winterbottom (CTO) to join Marvell
Celestial AI leadership to help drive integration of Photonic Fabric™ across Marvell roadmap</td></tr><tr><td>Financing</td><td>Combination of cash and stock at close
Additional contingent payments based on performance milestones
Financed with cash on hand</td></tr><tr><td>Expected close</td><td>Expected to close in the first quarter of calendar 2026
Subject to satisfaction of customary closing conditions, including applicable regulatory approvals</td></tr></table>

1Marvell's fiscal year is the 52- or 53-week period ending on the Saturday closest to January 31; as an example, FY2026 refers to the period February 1, 2025, through January 31, 2026

© 2025 Marvell. All rights reserved.

MARVELL Essential technology, done right 12

Source: Celestial AI, Marvell

来源：Celestial AI,Marvell

In connection with the Celestial AI acquisition, Marvell filed an 8-K report on December 2, 2025 issuing Amazon warrants with an exercise price of $87.0029 through December 31, 2030. These warrants vest "based on Amazon's purchases of Photonic Fabric products, indirectly or directly, through December 31, 2030", strongly suggesting that AWS's Trainium will be the target product as this starts to ramp in late 2027. At Marvell's Industry Analyst Day, Celestial AI discussed how a major hyperscaler selected them for optical interconnectivity for advanced AI systems that will move into volume production in that hyperscaler's next generation processor. This, together with the earn-out timing and product revenue guidance in the transaction summary suggests that Celestial AI is targeting to deploy its solution

在与Celestial AI 收购案相关的文件中，Marvell于2025年12月2日提交了8-K报告，宣布发行行权价为87.0029美元、有效期至2030年12月31日的亚马逊认股权证。这些权证的归属条件"基于亚马逊在2030年12月31日前直接或间接采购光子织物产品的情况"，这强烈暗示AWS的Trainium芯片将成为目标产品，因为该产品预计将在2027年底开始放量。在Marvell的行业分析师日活动上，Celestial AI曾透露某超大规模云服务商已选择其光互连技术用于先进AI系统，该技术将应用于该云服务商的下一代处理器并进入大规模生产。结合交易摘要中的盈利实现时间节点和产品收入指引，这些信息表明Celestial AI的目标是在Trainium4芯片中部署其解决方案。

# Item 8.01 Other Events,

On December 2, 2025, the Company announced that it entered into a definitive agreement to acquire Celestial AI Inc. In connection with this acquisition, which is subject to customary closing conditions, the Company entered into a Transaction Agreement with Amazon.com, Inc. ("Amazon", including its affiliates) and related Warrant, under which the Company issued to Amazon a warrant (the "Warrant") to acquire up to 1,045,171 shares (the "Warrant Shares") of Company common stock (the "Common Stock"). The Warrant Shares vest based on Amazon's purchases of photonic fabric products, indirectly or directly, through December 31, 2030.

Subject to certain conditions, including vesting, the Warrant may be exercised, in whole or in part and for cash or on a net exercise basis, at any time before December 2, 2031, at a purchase price per share of Common Stock equal to $87.0029 (the "Exercise Price"). The Exercise Price and the Warrant Shares issuable are subject to customary antidilution adjustments.

The Transaction Agreement includes customary representations, warranties and covenants of the parties and sets forth certain provisions relating to Amazon's equity interest in the Company.

The Warrant and the Warrant Shares have not been registered under the Securities Act, in reliance on the exemption from registration provided by Section 4(a)(2) of the Securities Act and rules and regulations of the U.S. Securities and Exchange Commission promulgated thereunder.

Source: Marvell SEC Filings

来源：Marvell美国证监会备案文件

Let's conclude our discussion on Celestial AI by elaborating further on its first scale-up solutions to come to market which will be oriented around its 16Tbit/s Photonics Link that will be connected to a chiplet. An FAU is connected to the channel waveguides via the grating coupler. A Scale-up switch ASIC – possibly Marvell's 115.2T scale-up ASIC – will be optically connected to an XPU via the Photonics link and the PF chiplet. Though Celestial expects most of its initial go-to-market revenue to be contributed by its chiplet, it positions itself as a systems company and has pitched several optical-based memory expansion solutions that can come to market

让我们进一步阐述Celestial AI即将上市的首个扩展解决方案，以此结束关于该公司的讨论。该方案将围绕其与芯粒连接的16Tbit/s光子链路构建。光纤阵列单元通过光栅耦合器连接到通道波导。一个扩展交换机专用集成电路——可能是Marvell的115.2T扩展ASIC——将通过光子链路和PF芯粒与XPU实现光互连。虽然Celestial预计其初期市场收入主要来自芯粒产品，但公司定位为系统方案提供商，并已规划了多款基于光互连的内存扩展解决方案，将在首个扩展网络方案上市后陆续推出。

Using optics to increase the scale-up world size through multiple switch layers is not a new concept, though of course it has yet to come close to being productized. Such a concept could have topologies that mirror the NVL576 concept of the GB200, where there are two switch layers and each switch layer is connected to the other via OSFP transceiver modules and optical fiber. Celestial AI's approach of using multiple switch layers is similar but skips the use of actual transceivers.

利用光学技术通过多层交换机扩展规模化域的大小并非全新概念，虽然目前这一构想远未接近产品化阶段。此类概念可设计出类似 GB200 NVL576 架构的拓扑结构，其中包含两层交换机，每层交换机通过 OSFP 收发器模块和光纤相互连接。Celestial AI 采用的多层交换机方案与之相似，但跳过了实际收发器的使用环节。

The biggest difference from the NVL576 concept, however, is that the scale-up ASIC can double as both a router and a memory endpoint, whereas an NVSwitch only routes high-bandwidth links between GPUs. This is an important distinction because Celestial AI's pitch is that its scale-up solution is able to sidestep the silicon beachfront constraint that limits the number of HBM stacks one can attach to the XPU.

与 NVL576 方案相比，最大的区别在于其扩展型 ASIC 可兼具路由器和内存终端的双重功能，而 NVSwitch 仅负责在 GPU 之间路由高带宽链路。这一差异至关重要，因为 Celestial AI 强调其扩展方案能够规避限制 XPU 可连接 HBM 堆栈数量的硅片前沿制约。

To achieve this, the HBM stack attached to the XPU is replaced with a chiplet that connects to the Photonic Fabric, which is a shared HBM pool. The shared HBM pool is a Photonic Fabric Appliance (PFA) a 2U-rack-mountable system made up of 16

为实现该特性，附着在XPU上的HBM堆栈被替换为连接光子架构的芯粒，该架构实为共享式HBM资源池。该共享HBM池通过光子架构设备实现——这是一种2U机架可安装系统，由16个光子架构ASIC组成，每个ASIC均配置单端口。

Each ASIC is a 2.5 layer package integrated with two 36GB HBM3E memory and eight external DDR5.

每个 ASIC 采用 2.5 层封装结构，集成两个 36GB 的 HBM3E 内存模块和八个外部 DDR5 接口。

![](images/6a48ecec481edc397d05dc90be958c5b34b67dfd055e615654be938c6503adf3.jpg)  
Source: Celestial AI 来源：CelestialAI

The optical I/O (Photonic Fabric IP) is mounted in the middle of the ASIC, rather than at the beachfront, which frees up the shoreline for other use cases.

光学 I/O（光子织物 IP）被安装在 ASIC 的中央，而非靠边位置，这释放了边缘区域以用于其他用途。

![](images/c21ced6cc32439a03ece43e5427a5724ccdc2ae4d9d3c513df99afbbb5f7f101.jpg)  
Source: Celestial AI  
来源：CelestialAI

Zooming out, each PFA module is a 16-radix switch that can support up to 16 XPUs. Rather than have each XPU fan-out to all 16 ports, all-to-all connectivity occurs inside the switch box, where the Fiber Attach Unit (FAU) connected to each Switch ASIC fans out to each of the 16 switch I/Os. As such, every XPU only has one Fiber link to one switch port outside of the box.

从更宏观的视角看，每个PFA模块都是一个支持最多16个XPU的16端口交换机。其设计并非让每个XPU分别连接所有16个端口，而是通过交换机内部的互联架构实现全连接：每个交换ASIC所连接的光纤连接单元（FAU）会分别接入16个交换机I/O端口。因此，每个XPU只需通过一根光纤与机箱外的一个交换机端口相连。

![](images/c1d698dbfa5f67c601d8dcc498ccf8a903c93e3316a1c107b508070655852626.jpg)  
Source: Celestial AI  
来源：Celestial AI

By placing memory external to the XPU and within a shared switching interface, data is aggregated and subsequently accessed from the shared memory pool by every XPU

通过将内存置于XPU外部并置于共享交换接口内，数据得以汇总，随后通过全归约通信集合中每个XPU从共享内存池中访问。

![](images/69848d1475c3538542c3d58558a7086b3e2354d978698810290f7b958852e768.jpg)  
Figure 4: Memory architecture of the PFA

# Lightmatter

Lightmatter is well known for its Optical Interposer product, the Passage™ M1000 3D Photonic Superchip, but is also introducing a number of solutions to cater to the

various phases of the CPO roadmap, with a number of chiplets being taped out at TSMC.

Lightmatter 以其光互连芯片产品 Passage™ M1000 三维光子超级芯片而闻名，同时也在推出一系列解决方案以适应 CPO（共封装光学）技术发展路线图的各个阶段，其中多款芯粒已在台积电进入流片阶段。

The first solution to come to market will be optical engines for Near Packaged Optics (NPO) in 2026/2027. In an NPO solution, the Optical Engine would be soldered to the baseboard, with copper connecting LR SerDes on the XPU to the Optical Engine. Lightmatter's optical engine will support up to 3 FAUs with 40 fiber strands per FAU, for a total of 120 fiber strands. The NPO strategy is premised on the idea that Hyperscalers' first step in adopting CPO will be to first gain operational experience with NPO, which derisks the product given the Hyperscaler need not "commit" to CPO as it can elect to ultimately use either optical or copper scale-up solutions to interface with LR SerDes on the XPU or switch.

最先于2026/2027年面市的将是面向近封装光学（NPO）解决方案的光学引擎。在NPO方案中，光学引擎将通过焊接到基板的方式实现安装，并以铜互连方式连接XPU上的长距SerDes与光学引擎。Lightmatter的光学引擎最多可支持3个光纤阵列单元（FAU），每个FAU对应40根光纤束，总计可达120根光纤。该NPO战略基于这样的认知：超大规模数据中心运营商采用CPO的第一步将是通过NPO积累实际运营经验，这种方案能降低产品风险——因为运营商无需“绑定”CPO方案，最终既可选择基于光学的扩展方案，也可选择基于铜互连的扩展方案来对接XPU或交换芯片上的长距SerDes。

As Lightmatter's optical engine solution is based on TSMC COUPE and the GF 45nm SPCLO process, many vectors of scaling are on the table. In addition to delivering 200Gbit/s (uni-directional) per lane via 100Gbaud PAM4, it can also support 200Gbit/s on PAM4 with DWDM8 or 100Gbit/s on PAM4 using DWDM16 to achieve 3.2T per fiber.

由于Lightmatter的光学引擎解决方案基于台积电COUPE和格芯45纳米SPCLO工艺，多种扩展方案皆在考虑范围内。除了通过100G波特PAM4实现每通道200Gbit/s（单向）传输外，该方案还能支持采用DWDM8的PAM4实现200Gbit/s，或通过DWDM16的PAM4实现100Gbit/s，从而达到每光纤3.2T的传输能力。

While some of the other CPO companies have opted to use the merchant laser source ecosystem, Lightmatter has developed its own external laser source known as GUIDE, which is currently sampling. While other laser sources singulate InP wafers to create discrete laser diodes, GUIDE, the industry's first Very Large Scale Photonics (VLSP) laser, which is a new class of laser that integrates hundreds of InP lasers onto a single silicon chip to support up to 50 Tbit/s of bandwidth. Lightmatter claims to bring a unique control technology to manage these many InP lasers that also has the benefit of increasing overall reliability by overprovisioning the number of InP lasers and allowing "self repair" by swapping in still functioning diodes. The Nvidia Quantum-X CPO Switch featuring 144 ports of 800G requires 18 ELSs, and Lightmatter claims that two GUIDE laser sources could cater to this same overall bandwidth requirements.

在其他一些CPO公司选择采用商业激光源生态方案的同时，Lightmatter公司自主研发了名为GUIDE的外置激光源，目前正处于样品测试阶段。传统激光源通过分离磷化铟晶圆来制造分立式激光二极管，而GUIDE作为业界首款超大规模光子集成（VLSP）激光器，开创了将数百个磷化铟激光器集成到单颗硅芯片的新范式，可支持高达50Tbit/s的带宽。Lightmatter宣称其独特的控制技术能精准管理这些磷化铟激光器阵列，该技术通过超量配置激光器数量实现"自我修复"机制——当部分二极管失效时可自动切换至备用单元，从而将整体可靠性提升至新高度。以搭载144个800G端口的英伟达Quantum-X CPO交换机为例，传统方案需要18个外置激光源，而Lightmatter表示仅需两套GUIDE激光系统即可满足同等总带宽需求。

Lightmatter aims to align with the COUPE roadmap offering CPO solutions in earnest in 2027 and 2028 then focus on its flagship Passage™ M1000 solution in 2029 and beyond.

Lightmatter计划遵循COUPE技术路线图，于2027至2028年全力推进CPO解决方案商业化，随后在2029年及未来聚焦其旗舰产品Passage™M1000方案的深度部署。

Lightmatter's M1000 3D Photonic Superchip, is a  $4,000 \mathrm{~mm}^{2}$  optical interposer that is placed below the host compute engine and takes care of signal conversion from electrical to optical. The M1000 was demonstrated in a live rack-scale demonstration at SC25, and Lightmatter has made it available as a reference design. Passage uses TSVs to deliver electrical signals and power between the XPU and the optical engine, and uses SerDes to connect the two. By placing the ASIC directly on the optical interposer, Passage eliminates the need for large, power-hungry SerDes. Instead, it utilizes 1,024 compact, lower-power SerDes ( $\sim 8\mathrm{x}$  smaller than conventional SerDes) to

enable a total I/O bandwidth of 114Tbit/s (each SerDes operating at 112Gbit/s). By placing the ASIC directly on top of the optical interposer, the chip shoreline constraint is also relieved.

Lightmatter的M1000三维光子超级芯片是一款4000平方毫米的光学中介层，放置于主计算引擎下方，负责将电信号转换为光信号。该芯片在SC25大会上进行了现场机架级演示，并已作为参考设计提供。Passage技术采用硅通孔在XPU和光引擎之间传输电信号与电力，并使用串行解串器连接两者。通过将专用集成电路直接置于光学中介层之上，Passage技术无需使用庞大且高功耗的串行解串器，转而采用1024个紧凑型低功耗串行解串器（尺寸约为传统器件的1/8），每个以112Gbit/s速率运行，实现总计114Tbit/s的输入输出带宽。这种直接堆叠架构同时缓解了芯片海岸线的布局限制。

ZIGHTMATTER

# PASSAGE™

![](images/297fc6c1140caf91e0712127a002a623af04636232cfdcf5dd1c665f5bd9e0cc.jpg)

PASSAGE ENABLES PER-CHIP PERFORMANCE SCALING.

MASSIVE RADIX, BANDWIDTH ENABLING 128K NODES + FOR NEXT-GEN LLMS

Source: Lightmatter 来源：Lightmatter

WE PARTNER WITH CHIP COMPANIES AND HYPERSCALERS.

The system incorporates built-in OCS that manages redundancies – if one communication route fails, traffic can be rerouted through an alternate path to ensure uninterrupted operation in such a large-scale system. Additionally, neighboring tiles are electrically stitched together, enabling them to communicate electronically using

该系统内置光线路交换机，可管理冗余配置——当某条通信路径出现故障时，流量能够通过备用路径重新路由，确保如此大规模系统的持续运行。此外，相邻计算单元通过电气互连技术（如UCIe接口）实现电子通信。

Passage uses MRMs with diameters of  $\sim 15\mu \mathrm{m}$ , each integrated with a resistive heater, and achieves 56 Gbit/s NRZ modulation. The module consists of 16 horizontal buses, each capable of carrying up to 16 colors (wavelengths). These colors will be supplied by GUIDE, which delivers 16 wavelengths per fiber on a 200 GHz grid.

该传输通道采用直径约15微米的微环调制器，每个调制器均集成电阻加热器，可实现56Gbit/s的NRZ调制。模块包含16条水平总线，每条总线最多可承载16种波长。这些波长将由光波导单元提供，该单元能在200GHz栅格上为每根光纤输送16个波长。

Passage utilizes 256 optical fibers, each carrying 16 wavelengths unidirectionally (or 8 wavelengths bi-directionally) via DWDM, delivering between 1 Tbit/s and 1.6 Tbit/s of bandwidth per fiber. To improve yield, they have minimized the number of fibers attached to the chip, reducing complexity and manufacturing challenges. Additionally, they have implemented a fiber attach system that allows faulty fibers to be easily disconnected from the panel and replaced, enhancing reliability and serviceability. The table below reflects the different modes that Passage supports currently.

Passage采用256根光纤，通过DWDM技术每根光纤单向传输16个波长（或双向传输8个波长），单纤带宽可达1Tbit/s至1.6Tbit/s。为提高良率，他们最大限度减少了连接至芯片的光纤数量，从而降低复杂性和制造难度。此外，他们设计的光纤连接系统支持将故障光纤从面板便捷断开并更换，显著提升了系统的可靠性与可维护性。下表展示了Passage当前支持的不同工作模式。

<table><tr><td>Bandwidth</td><td>Modulation</td><td>Number of Wavelengths</td><td>Transmission Type</td><td>CWDM/DWDM</td></tr><tr><td>56 Gbps</td><td>NRZ</td><td>16</td><td>Bi-directional</td><td>DWDM</td></tr><tr><td>56 Gbps</td><td>NRZ/PAM4</td><td>16</td><td>Uni-directional</td><td>DWDM</td></tr><tr><td>112 Gbps</td><td>PAM4</td><td>16</td><td>Uni-directional</td><td>DWDM</td></tr><tr><td>224 Gbps</td><td>PAM4</td><td>4</td><td>Bi-directional</td><td>CWDM</td></tr><tr><td>224 Gbps</td><td>PAM4</td><td>4</td><td>Uni-directional</td><td>CWDM</td></tr></table>

Source: Lightmatter 来源：Lightmatter

One of the key debates regarding PASSAGE is the thermal stability of the MRMs used given that the optical interposer is located directly beneath a very hot XPU. By comparison, other approaches to CPO do not envision the modulators being placed directly beneath the XPU, and as such are easier to thermally manage. In response to this point, Lightmatter has explained that the control loops used for MRMs in PASSAGE can handle 2,000C per second of excursion and can handle temperatures of between 0 to 105C – that is to say a 60 to 80C temperature transition could occur within 10ms without disrupting the optical links.

关于PASSAGE的一个主要争议在于其所使用的MRM（微环调制器）的热稳定性，因为光学中介层直接位于温度极高的XPU下方。相比之下，其他CPO（共封装光学）方案并未设想将调制器直接放置在XPU之下，因此热管理更为简便。针对这一质疑，Lightmatter公司解释说，PASSAGE中用于MRM的控制环路可以处理每秒 $2000^{\circ}\mathrm{C}$  的瞬时偏移，并能适应  $0^{\circ}\mathrm{C}$  至  $105^{\circ}\mathrm{C}$  的温度范围——这意味着，即使在10毫秒内发生  $60^{\circ}\mathrm{C}$  至  $80^{\circ}\mathrm{C}$  的温度跃变，光学链路也不会中断。

The SC25 demonstration video depicted an illustration of temperature variation of between 25C to 105C showing a wide range of operating temperatures, though this particular but with the 80C transition taking around one minute – for a fairly low 1.33C per second excursion, but a separate demonstration also at SC25 using an on-chip thermal aggressor reached the 2,000C/s rate, with the MRM stabilizer heater

SC25 演示视频展示了从  $25^{\circ} \mathrm{C}$  到  $105^{\circ} \mathrm{C}$  的温度变化，工作温度范围很广，但其中  $80^{\circ} \mathrm{C}$  的温度转变大约花费一分钟——即每秒变化  $1.33^{\circ} \mathrm{C}$  的较低速率。然而，在 SC25 的另一个演示中，采用芯片上的热攻击器达到了  $2000^{\circ} \mathrm{C} / \mathrm{s}$  的速率，而 MRM 稳定加热器在 MRM 本身仅实现了  $-2^{\circ} \mathrm{C}$  至  $+2^{\circ} \mathrm{C} / \mathrm{s}$  的极低范围变化。

![](images/0a1c97734bea6a5a5f57211f81dca6270f9f3f9c6fb3d7bc222d0d7582dc1147.jpg)  
Source: Lightmatter

![](images/9937579f03366cdc9768b7c65031082512f762debda70be3233e9e2a8f3faab7.jpg)  
来源：Lightmatter

# Xscape Photonics 艾斯凯普光子学

Xscape Photonics is an innovative company that is working on ChromX, a programmable laser that offers 4 to 16 wavelengths, with plans to provide up to 128 wavelengths in the future. By offering up to 128 different colors, ChromX will be able achieve significantly higher bandwidth as compared to existing lasers that only offer 4 to 8 wavelengths. ChromX relies on an external III-V laser alongside an on-chip multicolor generator that helps to generate multiple wavelengths for WDM.

Xscape Photonics 是一家创新型公司，致力于开发 ChromX——一款可编程激光器，可提供 4 至 16 种波长，并计划在未来实现最高 128 种波长。通过提供多达 128 种不同颜色，ChromX 将能够实现比现有仅提供 4 至 8 种波长的激光器显著更高的带宽。ChromX 依赖外部 III-V 族激光器以及片上多色生成器来生成用于波分复用（WDM）的多种波长。

![](images/5736460ef7ca5e4dcafd35e9407c89031727b294b448e2b619125a62e268b55a.jpg)

Source: Xscape Photonics

来源：Xscape Photonics

The fact that the laser is programmable offers flexibility to provide wavelengths for different types of workloads to meet different bandwidth and distance requirements. Interestingly, their solution requires only one laser whereas existing CPO solutions require multiple lasers that have extremely high power and electricity consumption. Moreover, all wavelengths are carried over a single fiber which avoids the complexity that plagues most CPO systems that require multiple fibers significantly reducing fiber coupling issues.

激光可编程的特性提供了灵活性，可为不同类型的应用负载提供不同波长，以满足不同的带宽和距离需求。有趣的是，他们的解决方案仅需单个激光器，而现有CPO解决方案则需要多个功耗极高的激光器。此外，所有波长均通过单根光纤传输，避免了多数CPO系统因需多根光纤而引发的复杂性问题，从而显著减少了光纤耦合问题。

# Ranovus

Ranovus is focused on both optical chiplet technology as well as laser design and manufacturing. They have taped out products across a few different paths, a monolithic CPO product at GlobalFoundries (originally taped out at AMF before GF acquired AMF) and a TSMC COUPE based products that naturally integrate PICs and

Ranovus 专注于光学芯粒技术以及激光器设计与制造领域。该公司已通过多种技术路线完成产品流片，包括 GlobalFoundries（GF 收购 AMF 前原在 AMF 完成流片）的单片 CPO 产品，以及基于台积电 COUPE 技术、能自然集成不同制程光子集成电路与电子集成电路的产品。

Its Odin Optical Engine uses Microring Resonator modulators and can deliver up to 64 lanes of 100Gbit/s using PAM4 modulation.

其奥丁光学引擎采用微环谐振器调制器，利用PAM4调制技术可实现多达64条100Gbit/s通道的数据传输。

![](images/8fab0184a2e26f6b45e8825cb3315d5b32ed7539ecb68fd883518270d50f822a.jpg)

MediaTek® ASIC co-packaged with 6.4Tbps RANOVUS' Odin® direct-drive CPO 3.0

Source: Ranovus

来源：Ranovus

Ranovus' go to market is centered around providing the interoperable solutions that customers want. For now, this means 100G PAM4 DR optics, but the use of Microring Resonators for modulation enables a pivot to other schemes such as 56 Gbaud NRZ but using WDM combining 4 lambdas to deliver 400G per fiber pair.

Ranovus 的市场推广策略核心在于提供客户所需的互操作性解决方案。当前，这意味着 100G PAM4 DR 光模块，而利用微环谐振器进行调制，使得能够灵活转向其他方案，例如使用波分复用技术，在每对光纤上结合 4 个波长以提供 400G 传输速率的 56 Gbaud NRZ。

Ranovus has demonstrated interoperability with AMD on its 800G chiplet and has partnered with MediaTek to offer the Odin direct-drive CPO 3.0 as a chiplet solution for future custom silicon XPU's from Hyperscalers.

Ranovus已与AMD就800G小芯片实现互操作性认证，并与联发科合作推出Odin直驱CPO3.0方案，为超大规模服务商的未来定制硅XPU提供小芯片解决方案。

# Scintil 闪动

Scintil's main product is LEAF Light, a Photonic System-on-Chip (PSoC) that can be delivered in die format (KGD) or assembled in modules, integrating 8 or 16 lasers of different colors spaced at 200 GHz or 100 GHz intervals, enabling multiple wavelengths to be carried on a single fiber through DWDM. They have developed electronic controls that would allow them to accurately maintain 100 GHz or 200 GHz spacing between wavelengths, even under temperature variation. There is a package reference design for an ELSFP module - similar to an OSFP - defined by the OIF, making it easier for customers to integrate this external laser source. Scintil's solution works well with co-packaged optics based on ring modulators.

Scintil 的主打产品是 LEAF Light，这是一款光子片上系统（PSoC），可以以裸片（KGD）或组装成模块的形式提供，集成了 8 或 16 个不同颜色的激光器，间隔为 200 GHz 或 100 GHz，实现通过 DWDM 技术在单根光纤上传输多个波长。他们开发了电子控制系统，即便在温度变化的情况下也能精确保持 100 GHz 或 200 GHz 的波长间隔。目前有一个由 OIF 定义的 ELSFP 模块封装参考设计——类似于 OSFP，这使得客户更容易集成这种外部激光源。Scintil 的解决方案与基于环形调制器的共封装光学器件兼容良好。

# LEAF Light™ Integrated Laser Source

# LEAF Light - First single chip DWDM laser Source for AI-Scale Co-Packaged Optics

- Solutions for 8 or 16 wavelengths,  
Industry's most precise frequency spacing:  $\pm 10$  GHz  
High stability: no mode hopping, no signal loss  
Reliable: no AR coatings, no current through the grating  
High power: Up to  $20\mathrm{mW}$  per multiplexed optical carrier  
Efficient:  $\sim 20\%$  wall-plug efficiency at operating temp

![](images/8831c825ab3b5cff369afd3666aedf6e617037f791b07e1ec4ac882d45dd040b.jpg)  
semianalysis

![](images/7187bd065786b45fce31f30218ad29261f65cebb4c536e0b91103d5cf00aff0d.jpg)  
16 wavelengths with  $+/-$  10 GHz spacing

Source:Scintil来源：Scintil

Scintil's process is called SHIP (Scintil Heterogeneous Integrated Photonics). The essence of the technology is to integrate III-V lasers onto standard silicon photonics in a wafer-level process. The process begins with a standard silicon photonics wafer - complete with waveguides, detectors, and mux/demux - fabricated using a conventional foundry flow. The wafer is then flipped and bonded to a new handle, allowing the original substrate to be removed and revealing the buried oxide layer. Unpatterned III-V material is subsequently bonded onto this newly exposed surface. The III-V is then patterned with lithography and etched to fabricate lasers, resulting in a monolithically integrated silicon photonics chip with on-board lasers. This contrasts with traditional InP-based lasers patterned using E-beam writers, where achieving precise wavelength control for DWDM can be more challenging, making it difficult to support tightly spaced channels.

Scintil的工艺名为SHIP（Scintil异质集成光子学）。该技术的核心是在晶圆级工艺中将III-V族激光器集成到标准硅光芯片上。工艺流程从标准的硅光子晶圆开始——这种晶圆已通过传统代工流程制作完成，包含波导、探测器和复用/解复用器。随后将晶圆翻转并键合到新的承载基板上，以便移除原始衬底并露出埋置的氧化层。接着将未图形化的III-V族材料键合到新露出的表面。通过光刻技术对III-V族材料进行图形化处理并进行蚀刻，最终制作出激光器，从而形成单片集成的硅光子芯片，其上内置激光器。这与传统基于电子束曝光制作的InP激光器形成对比，后者在实现DWDM精确波长控制方面更具挑战性，难以支持密集通道间隔。

![](images/9145dba6d3756b5885b298f238c38755f8a6a093d2f88d5e51d4624b4a964113.jpg)

![](images/55847fb768867fe63abb5c85b6a5cad23b1016088e9a74b12b83f92dff1abdca.jpg)  
Begin with standard silicon photonic wafer  
Start with standard silicon photonics

![](images/bc26fc90405eb26f41e7bf78b3f3e2aa0279b92dcabc27c31001b558613b30fb.jpg)

![](images/6e1e266835343ced2f8c8d03bc548080eed87fa7164fb6db49a39430f9c01f0c.jpg)  
Handle exchange and remove the original SOI substrate  
Buried Oxide Layer (BOX)

![](images/f8de65a063a24f725e56f17ae1784c16a869e1ccf4aded3fcdfba618f2b4816c.jpg)

![](images/8b39b26c60f13810a7a925cf56be2115b00ae236db5f5a504262b44f588b508d.jpg)  
Bond of III-V material  
Bond non patterned III-V die where lasers are needed

![](images/61f2f6eeddd6052e6788de05a3cd34d045130fea86334d670e86a500564fd778.jpg)

![](images/6049656ebad15700a1e025d14deabbe53c274c445e04b38bc5ac4a0c4c1f360f.jpg)  
Fabricate lasers at the wafer level  
The III-V die are patterned to form the lasers, at the wafer level

Source:Scintil来源：Scintil

Developing a DWDM DFB laser array is challenging because each wavelength's frequency must be precisely generated. To achieve a 100 GHz channel separation, the advanced capabilities of silicon photonics foundries and photolithographic processes shall be leveraged to accurately and repeatedly pattern the grating in silicon.

Moreover, because the lasers are produced at the wafer level, hundreds of devices can be fabricated on each wafer, enabling high-volume and scalable production.

开发DWDM DFB激光器阵列具有挑战性，因为需要精确生成每个波长的频率。为实现  $100\mathrm{GHz}$  的信道间隔，必须利用硅光子代工厂和光刻工艺的先进能力，在硅材料中精确且可重复地刻写光栅。此外，由于激光器在晶圆级别制造，每个晶圆上可制备数百个器件，从而实现大规模且可扩展的生产。

One key advantage of Scintil's solution is power efficiency. The Scintil solution can generate and multiplex multiple colours (8 or 16) on single chip, unlike solutions using multiple discrete lasers along a combiner splitter, which require very high-power lasers to achieve the target power per multiplexed color. The Scintil solution offers superior power efficiency and increased bandwidth density, while halving the energy required for each transmitted bit. This is in comparison to existing co-packaged solutions, (including what Nvidia is currently adopting for Q3450 CPO switches), which use a single wavelength with high modulation speed rather than multiple

Scintil解决方案的一个关键优势在于功耗效率。该方案能在单芯片上生成并复用多种波长（8或16色），而采用多个分立激光器配合合分波器的解决方案则需要极高功率的激光器才能实现每个复用波长的目标功率。相比现有共封装解决方案（包括英伟达当前Q3450CPO交换机采用的方案）采用单一波长配合高调制速率的方式，Scintil方案通过多波长低调制速率实现了更优的功耗效率，带宽密度提升的同时使每比特传输能耗降低一半。

# Part 5: Nvidia's CPO Supply Chain

# 第五部分：英伟达CPO供应链

We have discussed the role key components play in CPO systems, in this section we will discuss specific companies in the supply chain and component BOM cost with a focus on Nvidia's suppliers, naming key suppliers for Laser Sources, ELS Modules, FAU, FAU Alight Tools, FAU Assembly, Shuffle Box, MPO Connectors, MT Ferrules, Fibers, and E/O Testing.

在探讨了关键部件在共封装光学系统中的作用后，本节将聚焦供应链中的具体企业及其组件物料成本结构，特别关注英伟达的供应商网络。我们将逐一指出激光光源、ELS模块、FAU、FAU对光工具、FAU组装、光纤配线箱、MPO连接器、MT套圈、光纤及光电测试等环节的核心供应商。

# Optical Engines 光引擎

Nvidia's X800-Q3450 CPO switch features 115.2T total throughput and is designed for use with the scale-out network. The initial version will use 72 optical engines each operating at 1.6Tbit/s; later versions will likely transition to 36 optical engines at 3.2Tbit/s each, costing ~$1,000 per unit (including FAUs). As a result, the total BOM cost for the optical engines amounts to around $35-40k (for the 3.2T OE version).

英伟达X800-Q3450CPO交换机总吞吐量为115.2T，专为横向扩展网络设计。其初始版本将搭载72个光引擎，每枚运行速度为1.6Tbit/s；后续版本预计升级为36个光引擎，每枚速率达3.2Tbit/s，单位成本约1000美元（含现场可更换单元）。按此测算，3.2T光引擎版本的整体物料成本约在3.5万至4万美元区间。

![](images/5f18a5d5904f316475c798e01335ebc08dff088a1437e5a5bce25b7370db79dd.jpg)  
Source: Nvidia 来源：英伟达

# External Laser Source (ELS)

# 外部激光源 (ELS)

The Nvidia X800-Q3450 CPO switch uses 18 ELS modules for laser sources, with each containing 8 Continuous Wave (CW) DFB laser chips. CPO systems need to use relatively higher-power laser sources, with each CWDFB chip delivering  $\sim 350\mathrm{mW}$  of power.

英伟达X800-Q3450CPO交换机采用18个ELS模块作为激光源，每个模块包含8个连续波（CW）DFB激光芯片。CPO系统需要使用相对较高功率的激光源，每个CWDFB芯片的功率输出约为  $350\mathrm{mW}$  。

Key industry players capable of producing CW laser units include Broadcom (U.S.), Furukawa (Japan), Lumentum (U.S.), Coherent (U.S.), Yujie (China), and Shijia (China). Lumentum, Coherent, Furukawa and Broadcom usually charge higher prices than Chinese vendors (Yujie and Shijia). We expect Lumentum to be the sole supplier for Nvidia's initial batches of CPO switch shipments, and Coherent may enter as the second supplier in late 2026. Chinese manufacturers could see opportunities down the road, as CW laser sources are considered relatively standardized and commoditized in general, but there is still somewhat of a moat around building the

具备连续波激光单元量产能力的关键行业参与者包括博通（美国）、古河电工（日本）、Lumentum（美国）、Coherent（美国）、源杰科技（中国）和仕佳光子（中国）。Lumentum、Coherent、古河电工和博通的定价通常高于中国供应商（源杰科技和仕佳光子）。我们预计Lumentum将成为英伟达首批CPO交换机产品的独家供应商，Coherent可能于2026年末作为第二供应商加入。中国制造商未来可能迎来发展机遇，因为连续波激光源总体被视为相对标准化和商品化的部件，但构建CPO应用所需的高功率激光源仍存在一定的技术壁垒。

![](images/593d0441936469a82e15ef27157fd766685a69256a98d6fa5447f3e62737950a.jpg)  
Source: Nvidia 来源：英伟达

# Fiber Attach Units (FAUs)

# 光纤连接单元

FAUs are crucial passive components responsible for coupling optical fibers with the Optical Engine. High-quality FAUs and their precise alignment are critical to ensure optimal optical performance. One current challenge in the FAU assembly process is that the testing equipment used to measure coupling loss cannot yet be fully automated. As a result, the testing process still relies heavily on manual labor, which slows down overall production speed and is more costly. Corning estimated an average

光纤连接单元是至关重要的被动元件，负责实现光纤与光引擎的耦合。高品质的光纤连接单元及其精确对准对于确保最佳光学性能至关重要。当前光纤连接单元组装过程中的一个挑战是，用于测量耦合损耗的测试设备尚无法完全实现自动化。因此，测试过程仍然严重依赖人工操作，这降低了整体生产速度，并增加了成本。康宁公司估算，在 Spectrum X CPO 系统中，每个光纤连接单元的测试平均需要 10-15 分钟。

Apart from materials and component costs, labor is a big part of FAU cost - skilled labor is essential to ensure high quality assembly and alignment of fibers in the FAU units. Each 1.6T OE on the X800-Q3450 has an FAU with 20 fibers: 8 transmit, 8 receive and 4 for the external laser. Per system that is a total of 1,440 fibers, including 1152 for Tx/Rx.

除了材料和组件成本外，人工是光纤连接单元成本的重要组成部分——熟练劳动力对于确保光纤在连接单元内的高质量组装和对准至关重要。X800-Q3450上的每个1.6T光引擎都有一个包含20根光纤的连接单元：8根用于发射，8根用于接收，4根用于外部激光器。每套系统的光纤总数为1,440根，其中包括1,152根用于发射/接收的光纤。

![](images/4f7f7cb1dc12dd16f5e537f6b2a06736e02d019f2004510c3671b41bfddbbac5.jpg)  
Source: Nvidia 来源：英伟达

The leading companies in FAU are TFC Optical (300394.SH), Senko (9069.JP), and FOCI (3363.TW). TFC has a strong chance of supplying FAUs for the X800-Q3450 CPO switch, while Senko is regarded as the very likely candidate for both the Spectrum X CPOs and Broadcom's Tomahawk 6 CPO systems. FOCI, meanwhile, is likely to focus more on Nvidia's large-up CPO solutions.

FAU领域的领先企业包括天孚通信（300394.SZ）、扇港（9069.JP）和光圣（3363.TW）。天孚通信极有可能为X800-Q3450CPO交换机供应FAU，而扇港则被视为NVIDIA Spectrum-X CPO和博通Tomahawk6CPO系统的最有力候选供应商。与此同时，光圣预计将更专注于英伟达大型CPO解决方案领域。

TFC's core strength lies in its robust manufacturing capabilities and access to a large pool of skilled but cost-effective labor in China, a critical factor in maintaining competitiveness, as we discussed in the above paragraph. Additionally, TFC began collaborating with Nvidia on CPO designs around three years ago, and that early partnership is now bearing fruit, with TFC expected to play a key role in Nvidia's ongoing CPO roll-out efforts.

TFC的核心优势在于其强大的制造能力和对中国大量熟练且具成本效益劳动力的利用，这是保持竞争力的关键因素，正如我们在上段所讨论的。此外，TFC约三年前开始与英伟达在共封装光学设计方面展开合作，这一早期合作如今正结出硕果，预计TFC将在英伟达持续推进的共封装光学部署中扮演关键角色。

Senko has a signature SEAT (Senko Elastic Averaging Technology) platform where they offer detachable FAU solutions for CPO systems. The company is collaborating closely with GFS on edge-coupling technology, integrating Senko mirrors directly into the wafer trenches. This approach enables wafer-level testing for edge coupling, which has been a key advantage for grating-coupling so far.

Senko拥有一项标志性的SEAT（Senko弹性平均技术）平台，可为CPO系统提供可分离的FAU解决方案。该公司正与GFS在边缘耦合技术方面紧密合作，将Senko反射镜直接集成到晶圆槽中。这一方法实现了边缘耦合的晶圆级测试，而这至今仍是光栅耦合技术的一个关键优势。

Other notable players in the space include Sumitomo, and Advanced Fiber Resources (AFR), among others. AFR is believed to have a close relationship within Broadcom's

该领域的其他知名企业还包括住友电工和先进光纤资源等。据信，先进光纤资源与博通的供应链关系密切。

SiPho chips feature waveguide channels at the micron scale, each requiring precise alignment with the light coming out of the entering the systems. Thus, coupling machines with exceptionally high accuracy are needed during the processes. FiconTEC (Germany) currently leads the industry in providing high-precision coupling machines. Their machines can be sold at over $300k per unit; yet they are still highly sought after by clients for their superior accuracy. Meanwhile, All Ring Tech (Taiwan) also provides automated fiber attach equipment. The company has devoted c.10% of its workforce to the space and expects its coupling equipment revenue to gain traction starting in 2026. Lastly, GMT Global (Taiwan) designs FAU bonding, alignment, and inspection machines that correct the wavelength of light to ensure accurate transmission via the FAU. The company aims to price its machines ~75% lower than comparable Japanese machines, whose price typically charge $200-250K. The firm expects to have some pile runs in Q4 2025.

硅光子芯片的波导通道处于微米尺度，每个通道都需要与进出系统的光线精确对准。因此，制造过程中需要极高精度的耦合设备。FiconTEC（德国）目前在该领域提供高精度耦合设备方面处于行业领先地位。其设备单价可超过30万美元，但由于精度卓越，仍备受客户青睐。同时，台湾的All Ring Tech也提供光纤自动接合设备。该公司约有  $10\%$  的员工专注于这一领域，并预计其耦合设备收入将从2026年开始显著增长。此外，台湾的GMT Global公司设计FAU（光纤阵列单元）键合、对准及检测设备，能够校正光波长以确保通过FAU的传输准确无误。该公司目标是将设备定价设定在同类日本设备（通常售价20-25万美元）的约  $75\%$  以下，并预计在2025年第四季度实现小批量生产运行。

![](images/25056f2fb2f0db2c20f2c74c8d81d8ba797ded011bbc8150025c0e09fa5f403e.jpg)

Source: Nvidia 来源：英伟达

# Fiber Shuffle Box 光纤交换箱

In the case of Nvidia's X800-Q3450 CPO switch, more than 1,000 optical fibers emerge from the OEs, so a shuffle box is needed to organize them and route them to their destinations. Traditionally, this shuffle box alignment process was done manually, with technicians physically arranging the fibers. However, some leading companies have developed automated machines capable of performing the alignment with higher accuracy and efficiency.

以英伟达的X800-Q3450 CPO交换机为例，其光学引擎引出上千根光纤，需要通过交换箱进行布线整理并导向目标端口。传统上，这种光纤对位工序依赖人工操作，由技术员手动排布光纤。然而，部分行业领军企业已研发出能实现更高精度与效率自动对位的专用设备。

The price of a shuffle box is typically linked to the number of fibers it manages. For example, T&S Communications sells a 48-fiber shuffle box for ~$150, a 300-fiber version for ~$1,000, and a 500-fiber model for ~$1,600. For the X800-Q3450 with thousands of fibers, the shuffle box would cost Nvidia more than $3,000 to procure.

The primary BOM components in a shuffle box include MT ferrules and fibers.

交换箱的定价通常与其管理的光纤数量直接挂钩。例如，T&S通信公司销售的48纤交换箱约150美元，300纤版本约1000美元，500纤型号约1600美元。对于拥有数千根光纤的X800-Q3450交换机，英伟达采购配套交换箱的成本将超过3000美元。交换箱的主要物料清单组件包括MT陶瓷插芯和光纤。

T&S Communications (300570.SH) is a leading player in the shuffle box industry. The company has developed automated machines to align fibers within shuffle boxes. The technologies are patented, and it may take time and additional costs for competitors to bypass them. T&S's major customer is Corning, and the two companies often work in tandem to serve clients. For instance, Corning helps clients (Nvidia, Broadcom, etc.) to design the fiber networks for their CPO solutions, and subcontract the shuffle box part to T&S.

天孚通信（300570.SZ）是光纤配线箱行业的领军企业。该公司已研发出用于光纤配线箱内光纤自动对准的自动化设备，这些技术已申请专利，竞争对手可能需要投入时间和额外成本才能绕过。天孚通信的主要客户是康宁，两家公司通常协同服务客户。例如，康宁帮助客户（英伟达、博通等）设计其CPO解决方案中的光纤网络，并将配线箱部分外包给天孚通信。

Molex is another notable player and also entered the market quite early. However, due to lower manufacturing efficiency, its product price is usually  $\sim 20\%$  higher than T&S's.

Molex同样是值得关注的参与者，并较早进入市场。然而，由于其生产效率较低，其产品价格通常比T&S高出约  $20\%$  。

![](images/34fac0ffdf6a619bd434306b45e14876d99b11702ef9fd2071c1d74e948e0fe6.jpg)

Source: Nvidia 来源：英伟达

# MPO Connectors MPO 连接器

On the outskirts of the shuffle box, there are MPO connectors, which connect fibers housed within the shuffle box to an external port. Fiber Optic MPO cables can then plug into this port to connect the switch with other distant switches or to distant NICs. The manufacturing process of MPO connectors primarily involves injection molding, vacuum adhesive filling, and fiber threading of the MT ferrules inside the unit. For the X-800 Q3450 CPO switch, there are 144 MPO connectors needed.

在交换箱的外围区域，布设有MPO连接器，它们将交换箱内部的光纤与外部端口相连。随后，光纤MPO线缆可插入该端口，使交换机与远端其他交换机或远端网卡实现连接。MPO连接器的制造过程主要涵盖注塑成型、真空灌胶以及单元内MT插芯的穿纤环节。对于X-800Q3450CPO交换机而言，总共需要144个MPO连接器。

There are multiple players that can produce MPO connectors, including US Conec (U.S.), T&S Communications (China), Senko (Japan), Broadex (China), and Optec (China). They also need to work with the fiber network contract manufacturers (such as Corning) to supply their components into the overall network designs.

能够生产MPO连接器的厂商包括US Conec（美国）、T&S Communications（中国）、Senko（日本）、Broadex（中国）和Optec（中国）。这些厂商还需要与光纤网络合约制造商（如康宁）合作，将其组件纳入整体网络设计方案中。

MT ferrules are critical components used in FAUs, shuffle boxes, as well as MPO connectors. They are used to align multiple fibers in a parallel manner. Many companies can manufacture MT ferrules, including US Conec (U.S.), T&S (China), Senko (Japan), Fukushima (Japan), FOCI (Taiwan), Sumitomo (Japan), and TFC (China). MT ferrules are not particularly difficult to manufacture, but achieving the required precision and robustness still needs a lot of engineering. Companies compete on molding capabilities for producing ferrules that minimize insertion loss during fiber connections.

MT套圈是FAU、混洗盒以及MPO连接器中至关重要的组件，其作用是以并行方式对齐多根光纤。目前全球多家企业具备MT套圈的生产能力，包括US Conec（美国）、T&S（中国）、扇港（日本）、Fukushima（日本）、FOCI（台湾）、住友电工（日本）和TFC（中国）。MT套圈的制造工艺本身并不特别复杂，但要达到所需的精度和耐用性仍需要深厚的工程积累。各家企业的竞争焦点主要体现在注塑成型技术上，通过优化套圈制造工艺来最大限度地降低光纤连接时的插入损耗。

Among these firms, US Conec also has over three decades of experience developing the technology, and is expected to be one of the major suppliers for Nvidia's Q3450 CPO systems. Fukushima also has strong mold design and manufacturing capabilities, allowing it to produce high-quality MT ferrules at competitive prices. Meanwhile, FOCI, TFC, and T&S primarily produce MT ferrules for their own in-house FAUs and shuffle boxes – the rationale is to vertically integrate as much of the process as possible to enhance quality control and cost efficiency.

这些公司中，美国康耐克（US Conec）亦拥有超过三十年的技术研发经验，预计将成为英伟达Q3450 CPO系统的主要供应商之一。福岛（Fukushima）具备强大的模具设计与制造能力，使其能以具有竞争力的价格生产高质量MT套圈。与此同时，FOCI、TFC和T&S主要为其内部FAU和交换盒生产MT套圈——其核心理念是通过尽可能多地垂直整合生产流程，以提升质量控制和成本效益。

<table><tr><td>Item</td><td>Unit Cost</td><td>Quantity</td><td>Extended Price</td><td>BOM (%)</td><td>Power (W)</td><td>Extended Power (W)</td></tr><tr><td>Switch Chip</td><td></td><td>4</td><td rowspan="8" colspan="2"></td><td>400.0</td><td>1,600</td></tr><tr><td>Optical Engines</td><td></td><td>72</td><td>7.0</td><td>504</td></tr><tr><td>FAUs (included in OE)</td><td></td><td>72</td><td>0.0</td><td>0</td></tr><tr><td>External Laser Source (ELS)</td><td></td><td>18</td><td>8.0</td><td>144</td></tr><tr><td>MPO connectors and jumper cables</td><td></td><td>144</td><td>0.0</td><td>0</td></tr><tr><td>Shuffle box</td><td></td><td>1</td><td>0.0</td><td>0</td></tr><tr><td>Fibers (per meter)</td><td></td><td>2000</td><td>0.0</td><td>0</td></tr><tr><td>Others</td><td></td><td></td><td colspan="2">手调研纪要和海外</td></tr><tr><td>Total</td><td></td><td></td><td>$70,640</td><td>100%</td><td></td><td>3,548</td></tr><tr><td>Gross Margin</td><td>semianalysis</td><td></td><td>$134,216</td><td>60%</td><td></td><td></td></tr><tr><td>Selling Price</td><td></td><td></td><td>$176,600</td><td></td><td></td><td></td></tr><tr><td>3y Service and Warranty</td><td></td><td></td><td>$28,256</td><td></td><td></td><td></td></tr><tr><td>Selling Price with Service</td><td></td><td></td><td>$204,856</td><td></td><td></td><td></td></tr><tr><td colspan="7">Bill of Material estimates are based on current scale of production and could improve as production scales up</td></tr></table>

Source: SemiAnalysis AI Networking Model  
来源：SemiAnalysis AI 网络模型

# Manufacturing, Assembling, and the Testing Processes

# 制造、组装与测试流程

OE fabrication: As discussed above, TSMC will play a crucial role in fabricating the PICs, EICs and integrating them and of the CPO system. Their COUPE platform appears to be the solution of choice for next generation CPO endpoints. Global Foundries, and Tower are the foundries who have strong SiPho capabilities, but their lack of leading edge CMOS and advanced packaging constrain their ability to provide the higher bandwidth OEs of the future.

光电制造：如上所述，台积电将在制造光子集成电路、电子集成电路及其集成，以及CPO系统的制造中发挥至关重要的作用。其COUPE平台似乎将成为下一代CPO端点的首选解决方案。GlobalFoundries和Tower是具备强大硅光能力的代工厂商，但它们缺乏尖端CMOS技术和先进封装能力，这限制了其为未来提供更高带宽光电引擎的能力。

and system packaging (laser and coupler integration & testing).

先进封装：外包半导体封测（OSAT）厂商将专注于后端工艺：包括光引擎封装、光引擎测试和系统级封装（激光器与耦合器的集成及测试）。

ASE/SPIL (3711.TW), Amkor ($AMKR), and Shunsin (6451.TW) are primary providers of such solutions. Among them, ASE stands out as a key supplier in Nvidia's supply chain, including involvement in the future Rubin-rack CPO systems, while Shunsin maintains close ties with Broadcom.

日月光控股（3711.TW）、安靠科技（ $\$ 6$ AMKR）和讯芯科技（6451.TW）是该领域的主要供应商。其中日月光作为英伟达供应链中的关键伙伴，未来将参与 Rubin 平台共封装光学系统的生产；而讯芯科技则与博通保持着密切合作关系。

Other notable names are Fabrinet (\(FN), TFC Optical (300394.SH), and Foxconn (2354.TW). Fabrinet has long served as the module assembler for Nvidia's in-house optical module units and is now actively building capabilities in OE packaging, testing, and full system assembly. Fabrinet is also viewed as one of the potential candidates for Broadcom's CPO system assembly work, alongside Micas and Foxconn.

其他值得关注的厂商包括菲尼萨网络（$FN）、太辰光（300394.SZ）及鸿海精密(2354.TW)。菲尼萨长期为英伟达内部光模块单元提供模块组装服务，目前正积极布局光引擎封装测试及全系统集成能力。该公司与迈艾世嘉、鸿海精密同被视为博通共封装光学系统组装的潜在合作伙伴。

TFC has been working closely with Nvidia on CPO design for the past 3-4 years and will be a main supplier for FAUs. The company has been investing in advanced packaging facilities in Suzhou, China, signaling its ambition to secure a larger role in the CPO supply chain.

TFC在过去三到四年间与英伟达就共封装光学（CPO）设计保持紧密合作，并将成为光加速单元（FAU）的主要供应商。该公司已在中国苏州投资建设先进封装工厂，彰显其意在CPO供应链中占据更重要地位的雄心。

Electro-optical (E/O) testing equipment: During the testing process, the service vendors mentioned above use electro-optical (E/O) testing tools to ensure system reliability. However, the industry is still developing and has yet to fully converge on a standardized testing methodology for photonic engines. Each vendor is developing

电光(E/O)测试设备：在测试过程中，上述服务商采用电光(E/O)测试工具来确保系统可靠性。然而当前行业仍处于发展初期，尚未就光子引擎的标准化测试方法达成共识。各厂商正在开发多种解决方案，以在这片新兴领域抢占先机。

Other key equipment providers in the CPO supply chain include Keysight, Ficontec, Teradyne, Advantest, FormFactor, Chroma, Anritsu, and Multilane. Among them, Keysight is a large player in the field - they are known for providing high-speed testing equipment with premium quality (and premium price!). For example, they recently announced two new oscillosopes for 1.6T optical transceiver testing. Due to their position in the market, they can well benefit from the CPO trend.

共封装光学供应链中的其他关键设备供应商包括是德科技、Ficontec、泰瑞达、爱德万测试、FormFactor、致茂电子、安立和Multilane。其中是德科技是该领域的重要参与者——这家企业以提供高品质（同时高价位！）的高速测试设备而闻名，例如近期针对1.6T光模块测试推出的两款新型示波器。凭借其市场地位，该公司有望充分受益于共封装光学技术的发展趋势。

Ficontec has a strong foundation in photonics testing and is now also actively expanding its electrical testing capabilities. One of its key strengths is wafer-level photonic testing – which improves the efficiency of the traditionally inefficient photonic testing process. For example, the company recently introduced a new high-throughput wafer-level testing tool for PICs, compatible with existing semi ATE architecture. The machine is claimed as the industry's first double-sided wafer testing machine. In addition to testing equipment, Ficontec also provides FAU assembly and coupling machines, which we'll explore in more detail in the next section.

Ficontec在光子测试领域拥有坚实基础，现正积极拓展电气测试能力。其核心优势之一是晶圆级光子测试技术——这项技术显著提升了传统低效光子测试流程的效率。例如，该公司近期推出了新型光子集成电路（PIC）高通量晶圆级测试设备，兼容现有半导体自动化测试架构。该设备号称业界首款双面晶圆测试机。除测试设备外，Ficontec还提供光纤阵列单元（FAU）组装与耦合设备，我们将在下节深入探讨。

Teradyne is also a large player in the field, with a strong historical presence in electrical testing, but the company has been "very serious" about getting into photonic testing. For example, the company has also recently acquired a startup specializing in packaged optical testing, a move that reflects its strategic push to build out

Teradyne 同样是该领域的重要参与者，在电气测试领域积淀深厚，但该公司对进军光子测试展现出“高度认真”的态度。例如，其近期收购了一家专注封装光测试的初创企业，这一战略举措彰显了公司构建共封装光学（CPO）测试能力的决心。

Chroma has been supplying photonic testing equipment for laser diodes used in 3D sensing and optical communications, and it has the potential to leverage this expertise to enter the CPO space. However, the company's pace of innovation currently lags some of its competitors.

Chroma 一直为 3D 传感和光通信领域的激光二极管提供光子测试设备，并具备利用此项专长进军 CPO 领域的潜力。然而，该公司当前的创新步伐略落后于部分竞争对手。

<table><tr><td colspan="6">Nvidia CPO Supply Chain Market Map</td></tr><tr><td>Laser Source</td><td>ELS Module</td><td>FAU</td><td>FAU Align Tools</td><td>FAU Assembly</td><td>Shuffle box</td></tr><tr><td>LITE</td><td>TFC</td><td>TFC</td><td>finconTEC</td><td>Fabrinet</td><td>T&amp;S</td></tr><tr><td>COHR</td><td>O-Net</td><td>Senko</td><td>All Ring</td><td>FOCI</td><td>Browave</td></tr><tr><td>AVGO</td><td>Innolight</td><td>FOCI</td><td></td><td>Foxconn</td><td>Molex</td></tr><tr><td>Furukawa</td><td>Eoptolink</td><td>Sumitomo</td><td></td><td>ASE</td><td></td></tr><tr><td>Yuanjie</td><td></td><td></td><td></td><td></td><td></td></tr><tr><td></td><td></td><td></td><td></td><td></td><td>更多</td></tr><tr><td>MPO Connector</td><td>MT Ferrule</td><td>Fibers</td><td>Foundries</td><td>OSAT/ Assembly</td><td>E/O Testing</td></tr><tr><td>US Conec</td><td>T&amp;S</td><td>Corning</td><td>TSMC</td><td>Amkor</td><td>ficonTEC</td></tr><tr><td>Senko</td><td>Senko</td><td>Sumimoto</td><td>Tower</td><td>ASE/SPIL</td><td>Keysight</td></tr><tr><td>T&amp;S</td><td>US Conec</td><td>Nittobo</td><td>GR</td><td>Fabrinet</td><td>Teradyne</td></tr><tr><td>Browave</td><td>Fukushima</td><td></td><td>海外投研数据</td><td>TFC</td><td>Formfactor</td></tr><tr><td></td><td>FOCI</td><td></td><td></td><td></td><td>Chroma</td></tr><tr><td></td><td>Sumitomo</td><td></td><td></td><td></td><td>Multilane</td></tr><tr><td colspan="6">Vendors highlighted green are key players in the sectors &amp; confirmed to be part of Nvidia&#x27;s CPO supply chain
For more information on market shares and competitive dynamics, contact sales@semianalysis.com.</td></tr></table>

Source: SemiAnalysis AI Networking Model  
来源：SemiAnalysis AI 网络模型

# 推荐 SemiAnalysis 给您的读者

Bridging the gap between the world's most important industry, semiconductors, and business.

连接全球最重要的产业——半导体与商业之间的桥梁。

Recommend

推荐

![](images/f846e7e3f47adddc0d35876d466c10a27a65d58fd4de83baad8d40caad93e8f8.jpg)

51 Likes

51次点赞

7 Restacks

7次转存

Previous

之前

![](images/58518c1fe9e0e1799c5b9151c36872f07a6506b4c4fbeaa5029c4598a612069a.jpg)

A guest post by

特约稿件：

Patrick Zhou

帕特里克·周

Networking

@SemiAnalysis

网络@SemiAnalysis

Subscribe to Patrick

订阅帕特里克

# Discussion about this post

# 关于此帖的讨论

Comments

![](images/142e44a643b238fef9d5b07e5c531f645b49b0f6ec9cfce0632eef3afc8034f4.jpg)

Restacks

再次转发

![](images/602ac15265dea3c87adf39123e5f9bd66534c7f12dad8bd3a1fed0ddf43c3cc8.jpg)

Write a comment...

What is your opinion of POET Technologies and their role as a supplier of ELS? Do you know if they are still a supplier to Celestial AI, or if Celestial AI will source their ELS from more established suppliers for their ramp under Marvell ownership?

您如何看待 POET Technologies 及其作为嵌入式激光器源供应商的角色？是否了解他们是否仍然是 Celestial AI 的供应商？在迈威尔科技持有 Celestial AI 的情况下，Celestial AI 在扩大生产规模时是否会从更成熟的供应商处采购嵌入式激光器源？

![](images/23f50d8a246a7c8635fb1f4389f49ad65c77c32e7597714a5cfdbceb9e5025d0.jpg)

LIKE

![](images/d11afcb7eed2a00c4ec41b24fd64c141836e1d715c7f526eb496b75c26a62733.jpg)

REPLY

SHARE

© 2026 Dylan Patel  $\cdot$  Privacy  $\cdot$  Terms  $\cdot$  Collection notice Substack is the home for great culture