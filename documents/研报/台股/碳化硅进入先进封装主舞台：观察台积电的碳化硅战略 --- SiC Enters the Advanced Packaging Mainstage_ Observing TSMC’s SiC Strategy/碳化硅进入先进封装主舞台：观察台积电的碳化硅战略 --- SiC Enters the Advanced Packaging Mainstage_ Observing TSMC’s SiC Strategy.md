# Observing TSMC's SiC Strategy : SiC Enters the Advanced Packaging Mainstage

# 观察台积电的碳化硅战略：碳化硅进入先进封装的主舞台

Original Articles By SemiVision Research (Nvidia, TSMC, Globalwafers, Wolfspeed)  
SemiVision Research 原创文章（英伟达、台积电、环球晶圆、Wolfspeed）

![](images/141ab851a9de2d78a03261aed9f127689035299b473c6dbe13acb12dad1be797.jpg)

SEMIVISION

SEP 21, 2025 2025年9月21日·PAID·付费

![](images/98e16fae6bdd7fc84d4477be43ee37f7c69bab2db3b00f1f0ac362c310cbc88b.jpg)

20

![](images/0c2e275c6803759983c5836453886d991b848848c3eb91a467911fbdf282d11c.jpg)

Share 分享

#

![](images/640cdb0a823d55d67b2a7df060093bd3886ef1156594a98ce51f4cb889637238.jpg)

![](images/bcedcc0d6b6af89025230ca6932240c022e8869d1c5b6986b0e7bf831b4c2660.jpg)

As the complexity and power demands of AI chip designs continue to escalate, Power Delivery Networks (PDNs) and thermal management have emerged as unavoidable core challenges for the industry. Traditional power delivery through PCBs or ABF substrates is becoming increasingly inadequate due to long power paths and high parasitic inductance, leading to IR drops and

![](images/0c869eec76c3daf1e7fc91d00c786ab634d6a450275a4c5bce0a7768d29bf3ad.jpg)

transient voltage droops. With single GPUs now requiring over 1000A of current, these legacy approaches are approaching their limits.

随着AI芯片设计的复杂性和功耗需求不断增加，电源传输网络（PDNs）和热管理已成为行业不可避免的核心挑战。传统通过PCB或ABF基板进行供电的方法，由于电源路径长和寄生电感高，逐渐变得不够用，导致压降和瞬态电压波动。如今，单个GPU的电流需求已超过1000A，这些传统方法正逐渐接近其极限。

![](images/d06f041efac9fad867fc7b76cf0c7cbfcf18a22f18eee1e7de1c3d214cbd2f91.jpg)

To address these challenges, foundries and OSAT (Outsourced Semiconductor Assembly and Test) providers are actively proposing solutions across different integration levels. For instance, Marvell has introduced the PIVR (Package-Integrated Voltage Regulator), embedding the VRM directly into the package to

![](images/02316ea9fb81bb95295380c82ee98f2c072c8a5fe35212bbe34a5ceaa0e3b8c9.jpg)

shorten the power path and reduce PDN impedance, enabling faster voltage response. ASE, through its VIPack and FOCoS-Bridge (with TSV) platforms, is optimizing PDN, signal interconnects, and thermal performance simultaneously —especially for Chiplet + HBM packages that demand high bandwidth and I/O, enabling reduced power loss without compromising performance.

为应对这些挑战，晶圆厂和OSAT（封装测试）供应商积极提出不同集成层级的解决方案。例如，Marvell推出了PIVR（封装集成电压调节器），将VRM直接集成到封装中，以缩短电源路径并降低PDN阻抗，从而实现更快的电压响应。ASE通过其VIPack和FOCoS-Bridge（带有TSV）平台，同时优化PDN、信号互连和热性能——特别是针对需要高带宽和I/O的Chiplet + HBM封装，实现降低能耗而不影响性能。

![](images/2d0919c4c24cde7a76866fdb4102e3ee14d2e229eec5290606a28fe3fc448a28.jpg)

# Leveraging VIPack™:

an advanced packaging platform designed to enable vertically integrated package solutions, featuring six technology pillars and underpinned with ASE's Integrated Design EcosystemTM (IDE)

2.5D/3D IC

![](images/0ded53a8962ff6475b30d6a29a0dea3c5131ba326f9c996c93e0868056679a3a.jpg)  
Co-Packaged Optics  
FOPoP  
FOCoS

TSMC, on the other hand, is pursuing a more diversified integration strategy. In its CoWoS-L platform, TSMC embeds IVRs and eDTCs (embedded Deep Trench Capacitors) to enhance on-die decoupling density and power stability, while also developing BSPDN (Backside Power Delivery Network) to physically separate power and signal layers. This reduces voltage drop and frees up valuable front-side routing resources. TSMC is also pioneering thermal codeign, incorporating Direct Liquid Cooling (DLC), microchannel technologies, and exploring new materials for TIM (Thermal Interface Material) and underfill,

![](images/a916cf83344a519618723702b4d74472133e995e44be4c30194281871e49c844.jpg)

with the goal of enabling reliable operation of kilowatt-class AI chips.

台积电则采取了更为多元化的集成策略。在其 CoWoS-L 平台中，台积电嵌入了 IVR（电压调节器模块）和 eDTC（嵌入式深沟电容器），以增强芯片内的去耦密度和电源稳定性，同时还开发了 BSPDN（背面电源传输网络），以在物理上分离电源层和信号层。这不仅减少了电压降，还释放了宝贵的前端布线资源。台积电还在引领热设计的协同创新，结合直接液冷（DLC）、微通道技术，并探索新型 TIM（热界面材料）和灌封材料，以实现干瓦级 AI 芯片的可靠运行。

![](images/c3de9a83bed9d845dcafe318a5a274723e527e94f81321c12f024c21536777f0.jpg)  
更多一手调研纪要和海外投行报告加V：shuibu9870

![](images/3d1b9c8b9466283459890878781fbee658d28a4e6d3e44d1bdee772d94d5fa65.jpg)

Under these trends, NVIDIA and other hyperscalers are beginning to view materials as a critical pillar in AI chip and system design, actively pushing the supply chain to explore diversified material options. Among these, Silicon Carbide (SiC) has suddenly become a focal point of attention.

在这些趋势下，英伟达等超大规模云服务提供商开始将材料视为 AI 芯片和系统设计中的关键支柱，积极推动供应链探索多样化的材料选择。其中，碳化硅（SiC）突然成为关注的焦点。

Proven over the past three decades in the power electronics sector, SiC has emerged as a star material due to its wide bandgap (WBG), high thermal conductivity, high breakdown field strength, excellent thermal stability, and high Young's modulus. It has already been successfully commercialized in electric vehicle inverters, industrial power modules, and high-voltage grid systems. Now, with the explosive growth in AI computing demand, SiC's role is rapidly expanding into advanced packaging and heterogeneous integration.

在过去三十年的电力电子领域中，碳化硅（SiC）凭借其宽禁带（WBG）、高热导率、高击穿场强、优异的热稳定性和高杨氏模量，已成为一颗明星材料。它已在电动汽车逆变器、工业电源模块和高压电网系统中成功实现商业化。如今，随着人工智能计算需求的爆炸性增长，碳化硅的应用正迅速扩展到先进封装和异构集成领域。

![](images/5ee5ed86dc32ef1370d4295ca523d1bb6d040fc30f618eb0eccca605f17eaa71.jpg)

![](images/ff114207e7dd5ab06158275ef5521147779aed056cad340dd2e849cff56baca2.jpg)  
Evolution Roadmap of Next-Generation Power Semiconductor Materials

![](images/b0da8deb05b0154b26bc8342e8fe7818a6870e3260d534b466e7c701274e849c.jpg)

SiC holds the potential to become the substrate material for high-voltage ICs (HVICs) and on-chip power delivery, supporting developments in BSPDN and IVR architectures. It also shows great promise as an optical interposer, offering a thermally conductive, low-loss platform for silicon photonics (SiPh) and lithium niobate (LN) modulators. Furthermore, its high rigidity and thermal conductivity are beneficial for large-area 3D stacking of Chiplets and HBM, helping reduce package warpage while enhancing mechanical reliability.

碳化硅有望成为高压集成电路（HVIC）和片上电源的基板材料，支持BSPDN和IVR架构的发展。它在光学中介层方面也展现出巨大潜力，提供一种热导性强、低损耗的平台，用于硅光子（SiPh）和铌酸锂（LN）调制器。此外，其高刚性和热导率对于大面积芯片堆叠（Chiplets）和高带宽存储（HBM）具有积极作用，有助于减少封装翘曲，同时提升机械可靠性。

These unique properties position SiC as a key material linking PDN, thermal, and optical interconnect domains, driving strong investment and development efforts from the Taiwanese supply chain. The goal: to establish new industrial advantages in the age of AI and HPC.

这些独特特性使 SiC 成为连接 PDN、热学和光互连领域的关键材料，并推动台湾供应链进行大量投资和研发。目标是在 AI 和 HPC 时代建立新的产业优势。

Driven by generative AI and large-scale model training, companies like NVIDIA, AMD, Google, and AWS are successively launching ultra-large-scale GPUs and ASICs priced at tens of thousands of dollars each. These chips contain hundreds of billions or even trillions of transistors, with power consumption often exceeding 1 kW—placing demands on thermal management, power delivery, and signal interconnects that far exceed those of traditional HPC and server chips.

在生成式人工智能和大规模模型训练的推动下，英伟达（NVIDIA）、AMD、谷歌（Google）和亚马逊（AWS）等公司相继推出了超大规模GPU和ASIC，每台价格高达数万美元。这些芯片包含数百亿甚至数万亿个晶体管，功耗常常超过1千瓦——对热管理、电源供应和信号互连提出了远超传统高性能计算（HPC）和服务器芯片的要求。

![](images/815ac616aa411e3e9722fec78b2b918816f9eb1b1f43dfb157dfb38a5526b901.jpg)

# Key Players Power Requirement Roadmap for AI

AI accelerator & processors increasing power demand from 300W to 3000W (10x) in 2~3 years  
$\rightarrow$  Nvidia A100 (400 W) to H100 (700 W) to current B200 (1000 W) to R300 (3000W) in 2028

![](images/7b3e72322c6deccb0f0048d88ab0d3ebddb9a32b8a5c027e9e472ce93f63a054.jpg)

![](images/8857b7dc3952af79e0f58715487e58a8312f1eeab8830f6cf6b89c46236fb627.jpg)

This exponential growth has revealed three critical bottlenecks in process and packaging technologies:

这种指数级增长暴露了工艺和封装技术中的三个关键瓶颈：

# Thermal Challenges: 热挑战：

Al chips now generate heat flux densities that push conventional thermal interface and substrate materials to their limits. Whether it's silicon

interposers, glass cores, or ABF substrates, existing materials are increasingly unable to meet the thermal conductivity and long-term reliability requirements.

AI芯片现在产生的热通量密度已将传统的热界面材料和基板材料推向极限。无论是硅中介层、玻璃芯或ABF基板，现有材料在热导率和长期可靠性方面的需求越来越难以满足。

This challenge also extends to optical components such as lasers and modulators, whose performance is highly temperature-sensitive—minor thermal fluctuations can lead to bandwidth degradation and system-level errors. To tackle these thermal limitations, TSMC is focusing on evolving its CoWoS-L platform through reticle scaling, expanding package sizes from 5.5X to 9.5X to support higher integration density. TSMC is also advancing its SoW-X (System on Wafer) architecture to further enhance 3DFabric integration, while exploring CoPoS (Chip on Panel on Substrate) and other ultra-large-area packaging technologies to open up new possibilities for 3D integration and heterogeneous packaging.

这一挑战也扩展到激光器和调制器等光学元件，其性能对温度高度敏感——微小的热波动可能导致带宽下降和系统级错误。为应对这些热限制，台积电正专注于通过光罩缩放不断优化其 CoWoS-L 平台，将封装尺寸从 5.5 倍扩大到 9.5 倍，以支持更高的集成密度。台积电还在推进其 SoW-X（晶圆系统）架构，以进一步增强 3DFabric 的集成，同时探索 CoPoS（芯片在面板上的封装）及其他超大面积封装技术，以开拓 3D 集成和异构封装的新可能性。

![](images/2d204b194d56476f7b106de09c871a83d18866dfad02ef0f8085e132ba0cbbd2.jpg)

# TSMC-SoW™ (System-on-Wafer) Boosts AI Compute

![](images/79c4de2da483409167e7563a8a58d326a09a910e9238703c7b6ee9bcb88d9cc6.jpg)

Unleash Innovation

Wafer-scale integration maximizes computing power  
SoW-X technology for wafer-scale logic and HBM integration will be ready in 2027

# 1X

![](images/1d366db95541f7842cf210f48fa61efb55fa65f81574e941c4fcdd0c5d6f4b9b.jpg)

CoWoS (SoC)

3.3-ret., 8x HBM

80x80mm substrate

![](images/c1abe3112c13c51d84e89cad5f87d89f300624d391f6375d04905c30b04414f5.jpg)

CoWoS (SolC)

5.5-ret., 12x HBM

100x100mm substrate

![](images/db9afa92a50c036fff780ff37272bf8bc1d5d08b5ded8db8f6504a0a0da9e830.jpg)

![](images/7312a5bc19e80a847fd11977cc8fd9269a1129191181800f24a005fcae30ec95.jpg)  
7X

CoWoS (SolC)

9.5-ret., 12x HBM

120x150mm substrate

![](images/fb096c454a9498633a41bce262c2345476104452a1335d0b540e66f6c780b13d.jpg)

13

![](images/88f3bcfa5106f4024433ed5a2d651903ed0d4055ea94babc8f82a91bff426cca.jpg)  
>40X

TSMC Property

© 2025 TSMC, Ltd.

These strategies reflect TSMC's comprehensive response to AI/HPC power and thermal demands—advancing across materials, architectures, and process nodes.

这些策略反映了台积电对人工智能/高性能计算电力和散热需求的全面应对——在材料、架构和工艺节点方面不断推进。

![](images/58c54e733feacba7c539d3bf74e3cbf20f7b282ce43eb18788fdf979739c969b.jpg)

# Power Delivery Bottlenecks:

# 电源传输瓶颈：

As AI chip power demands rise, power delivery through packaging layers or PCBs alone is no longer sufficient. Backside Power Delivery Networks (BSPDNs), Integrated Voltage Regulators (IVRs), and vertical power delivery architectures are becoming essential. These approaches require substrate materials with high voltage endurance and low-resistance conduction capabilities.

随着AI芯片的功耗需求增加，仅通过封装层或PCB进行电源传输已不再足够。背面电源传输网络（BSPDNs）、集成电压调节器（IVRs）以及垂直供电架构正变得至关重要。这些方法需要基板材料具有高耐压性能和低电阻导电能力。

# Electro-Optical Integration Demands:

# 光电集成需求：

To overcome the physical limits of SerDes bandwidth, optical interconnects have become a critical direction for Al chip architecture. Efficient integration of silicon photonics (SiPh) components, germanium photodetectors, and lithium niobate  $\left(\mathrm{LiNbO}_{3}, \mathrm{LN}\right)$  modulators with logic chips and high-bandwidth memory is essential for advancing 3D packaging and heterogeneous integration. According to SemiVision, current SerDes technologies are hitting a ceiling at 448G, and breaking through this limit will require next-generation

![](images/e7cd1945ac3ab41dec33447e078d59ea9edcb3b6a14c317c772149d248987bd2.jpg)

photonic materials and platforms. TSMC is now actively developing next-gen silicon photonics to meet the extreme bandwidth, latency, and power efficiency requirements of AI/HPC systems—while tightly integrating this with advanced packaging, forming a new electro-optical architecture.

为了突破 SerDes 带宽的物理极限，光互连已成为人工智能芯片架构的关键方向。高效集成硅光子（SiPh）器件、锗光电探测器和铌酸锂（ $\mathrm{LiNbO}_3$ ，LN）调制器与逻辑芯片和高带宽存储器，对于推动 3D 封装和异构集成至关重要。据 SemiVision 报道，目前的 SerDes 技术已在 448G 处遇到瓶颈，突破这一限制将需要下一代光子材料和平台。台积电（TSMC）正积极开发下一代硅光子技术，以满足 AI/高性能计算系统对极端带宽、低延迟和高能效的需求，同时将其与先进封装紧密结合，形成一种新的光电架构。

As artificial intelligence (AI) and high-performance computing (HPC) drive explosive demand for memory bandwidth, chip interconnect density, and power-thermal management, the traditional monolithic silicon SoC architecture and the size limits of silicon interposers have increasingly become bottlenecks in system design. TSMC's 3DFabric strategy addresses these challenges through diversified packaging solutions such as InFO, WMCM, and SoW, with the CoWoS family at the forefront—focusing on how to integrate high I/O density, low latency, efficient heat dissipation, and

![](images/287c0fcc591ad98331f2bbdba21bb800c8cf7bc3399591165c1c3e2f30996abc.jpg)

robust reliability within advanced packages.

随着人工智能（AI）和高性能计算（HPC）推动对存储带宽、芯片互连密度和功耗热管理的爆炸性需求，传统的整体硅片系统级芯片（SoC）架构以及硅中介层的尺寸限制，日益成为系统设计中的瓶颈。台积电的3DFabric战略通过多样化的封装解决方案，如InFO、WMCM和SoW，以及以CoWoS系列为代表的技术，解决了这些挑战——重点在于如何在先进封装中集成高I/O密度、低延迟、高效散热和强大可靠性。

In CoWoS-S, the use of silicon interposers combined with TSVs provides exceptional signal and power integrity. However, once the interposer size surpasses the reticle boundary, yield and mechanical fragility risks rise sharply. To mitigate these limitations, CoWoS-R introduces an RDL-based organic interposer architecture, leveraging polyimide/polymer dielectrics with fine copper routing to redistribute signals and power. This not only sustains strong electrical performance but also alleviates thermal expansion mismatches and mechanical stress. Building on this, CoWoS-L integrates local silicon interconnect dies with higher-order RDL structures, enabling ultra-large interposers and more complex chiplet-HBM integration for future

![](images/acbe9bf9c4f4e7a99dbe21b816c4d33d0cab5da70122524e133a089351b45b75.jpg)

AI/HPC designs.

在 CoWoS-S 中，采用硅中介层结合 TSV 技术，提供了卓越的信号和电源完整性。然而，一旦中介层尺寸超过光罩边界，良率和机械脆弱性风险会急剧上升。为缓解这些限制，CoWoS-R 引入了基于 RDL 的有机中介层架构，利用聚酰亚胺/聚合物介电层和精细铜布线来重新分配信号和电源。这不仅保持了强大的电气性能，还减轻了热膨胀不匹配和机械应力。在此基础上，CoWoS-L 集成了局部硅互连芯片与更高阶的 RDL 结构，实现了超大中介层和更复杂的芯片组-HBM 集成，满足未来 AI/HPC 设计需求。

Recently, breakthroughs in materials have emerged as a potential game-changer. TSMC is exploring the use of single-crystal silicon carbide (SiC) as an interposer or substrate, aiming to capitalize on SiC's superior thermal conductivity and mechanical robustness to enhance heat dissipation and reliability, while overcoming the inherent size and material limitations of silicon interposers. At the same time, panel- and PCB-level packaging approaches such as CoWoP and CoPoS are surfacing as complementary or competitive alternatives to CoWoS, particularly for large-form-factor, cost-

![](images/1047ac9ef9046fc35271bca0de22e354c2a4c8f22eec8deb223cf025a39725eb.jpg)

sensitive markets that still demand high performance.

近年来，材料方面的突破已成为潜在的变革者。台积电正在探索使用单晶碳化硅（SiC）作为中介层或基板，旨在利用 SiC 优越的导热性和机械强度，提升散热和可靠性，同时克服硅中介层在尺寸和材料上的固有限制。与此同时，面板级和 PCB 级封装技术如 CoWoP 和 CoPoS 正逐渐浮现，作为对 CoWoS 的补充或竞争方案，特别适用于对成本敏感、但仍需高性能的大型封装市场。

This article will systematically examine the role of RDL in the CoWoS family with respect to power integrity, signal integrity, reliability, and stress control, assess the feasibility of SiC as an interposer or substrate, and evaluate whether emerging form factors such as CoPoS and CoWoP may redefine the trajectory of TSMC's 3DFabric ecosystem.

本文将系统性地探讨RDL在CoWoS系列中的作用，涉及电源完整性、信号完整性、可靠性和应力控制，评估碳化硅（SiC）作为中介层或基板的可行性，并评估新兴的封装形式如CoPoS和CoWoP是否可能重新定义台积电（TSMC）3DFabric生态系统的发展轨迹。

For Paid Members, SemiVision will discuss topics on

对于付费会员，SemiVision将讨论以下主题：

![](images/7c31aa86e36242d2139115c2295901dd6e55afb9588f9fc30dec81bfb2111811.jpg)

The Role of SiC: A Cross-Domain Enabler

碳化硅的作用：跨领域的推动者

The Value of SiC in Optical Waveguides

碳化硅在光学波导中的价值

Development Background of SiC Waveguides for AR Glasses

用于 AR 眼镜的碳化硅波导的开发背景

Broadband Single-Mode Planar Waveguides in Monolithic 4H-SiC (Bosma et al.)

单片 4H-SiC 中的宽带单模平面波导 (Bosma 等)

Racetrack Microresonator-Based EO Phase Shifters on a 3C-SiC-on-Insulator

Platform

基于赛道微谐振器的EO相位调制器，采用3C-SiC绝缘平台

SiC Substrate-Integrated Waveguides for High-Power MC above 110 GHz

用于  $110 \mathrm{GHz}$  以上高功率微波通信的碳化硅基板集成波导

Emerging SiC Applications Beyond Power Electronic Devices (La Via et al.)

超越电力电子器件的新兴碳化硅应用 (La Via 等)

![](images/436976c97d14d4390f37e1a629bb059236dcded6665e15172f9c6454fa28424f.jpg)

Possible Layout of Passive and Active Components in an Optical Interposer (SiC)光学中介层中被动和主动元件的可能布局（碳化硅）

Possible Layout of Passive and Active Components in an Optical Interposer (SiC)光学中介层中被动和主动元件的可能布局（碳化硅）

Familiarity of SiC in Foundry Equipment碳化硅在晶圆厂设备中的熟悉程度

Why TSMC Think about the opportunities and challenges of SIC issues 为什么台积电会考虑碳化硅（SiC）的问题中的机遇与挑战

Intersection of SiC and TSMC Advanced Packaging: Material Properties, Supply Chain, AI Mega-Chip Demands, and Strategic Outlook碳化硅与台积电先进封装的交汇点：材料特性、供应链、AI 超级芯片需求与战略展望

Core Value of SiC in Packaging Applications 碳化硅在封装应用中的核心价值

Next Phase: 12-inch SiC Wafer Breakthrough  
下一阶段：12英寸碳化硅晶圆的突破

![](images/79cd569daeff404ee5aa1e1117d6f22aec4afdcd93a9f5d85172bea9520f7bb0.jpg)

Wolfspeed's Business Challenges and the Rise of China's SiC Industry 沃尔夫斯 peed 的业务挑战与中国碳化硅产业的崛起

Global Competitive Landscape 全球竞争格局

TSMC's Role in 12-inch SiC Adoption 台积电在 12 英寸碳化硅应用中的角色

6-inch Era: The Starting Point for Power Electronics  
6 英寸时代：电力电子的起点  
8-inch Era: Cost Scaling and Supply Chain Expansion  
8英寸时代：成本扩展与供应链扩张

Market Size Forecast 市场规模预测

Core Requirements of AI Megachips: Thermal, Power, Optical, and 3D Integration

AI巨型芯片的核心需求：热管理、功率、光学与3D集成

![](images/427bfd8572d766a82a2616f27ca179ea82a1d316c3da4f6c756ecb3a4682307a.jpg)

Competitive Strategies: Intel vs. Samsung

竞争策略：英特尔与三星

Challenges of 12-inch SiC: Yield, Cost, and CTE Mismatch

12英寸SiC的挑战：良率、成本与热膨胀系数不匹配

# The Role of SiC: A Cross-Domain Enabler 碳化硅的作用：跨领域的推动者

In the midst of these three converging challenges, Silicon Carbide (SiC) is emerging as a potential ultimate solution due to its high thermal conductivity, mechanical strength, and wide bandgap properties. SiC is not only a candidate for thermal substrates, but also for:

在这三大挑战交汇之际，碳化硅（SiC）凭借其高导热性、机械强度和宽禁带特性，正逐渐成为潜在的终极解决方案。SiC不仅是热基板的候选材料，还适用于：

- Optical interposers 光学中介层  
- Electrical interposers 电气中介层  
- Vertically integrated power delivery platforms垂直集成的电源管理平台

![](images/513405495a326b5b18fb7e1f79175db8cfdd160bd3f3c190066ee4e82c5272e2.jpg)

# - HVIC (High-Voltage Integrated Circuit) support layers 高压集成电路（HVIC）支持层

This positions SiC as a hybrid integration enabler, capable of linking power delivery, thermal dissipation, and optical interconnects into a unified platform. 这使得碳化硅成为一种混合集成的推动者，能够将电源管理、热散发和光学互连整合到一个统一的平台中。

<table><tr><td>Category</td><td>Challenge</td><td>Industry Response / Technology Direction</td><td>Role of SiC</td></tr><tr><td>Thermal Management</td><td>- Heat flux density exceeds limits of traditional substrates (e.g., Si interposer, glass, ABF) - Optical components (lasers, modulators) suffer from temperature instability</td><td>- TSMC: CoWoS-L scaling (5.5X → 9.5X) - SoW-X architecture and CoPoS exploration - Thermal co-design: DLC, microchannels, new TIM/underfill materials</td><td>- High thermal conductivity - Suitable as thermal base for optical devices - Enhances structural reliability in 3D stacking</td></tr><tr><td>Power Delivery (PDN)</td><td>- Over 1kW per chip demands high-efficiency power routing - PCB/substrate power insufficient - IR drop, droop risk from high parasitics</td><td>- BSPDN (Backside Power Delivery Network) - Integrated Voltage Regulator (IVR) - Vertical PDN stack</td><td>- Supports HVIC and on-chip power integration - High breakdown field, low resistance path material</td></tr><tr><td>Optical-Electrical Integration</td><td>- SerDes nearing 448G bandwidth ceiling - Need for low-loss, high-speed photonic integration</td><td>- Optical Interconnects as architectural shift - Integration of SiPh, Ge photodetectors, LN modulators - TSMC developing next-gen SiPh tightly coupled with advanced packaging</td><td>- Platform for optical interposers - High rigidity and thermal conductivity aid photonic packaging stability</td></tr></table>

As the world's largest foundry and a leader in advanced packaging, TSMC is proactively exploring this material transition. Its platforms—CoWoS, SolC,

![](images/e127e72c2b7338b0721a4ab9a8d7c36afc87ef00944bbb14e348bbe09ab1bbb9.jpg)

and InFO—have already established a robust ecosystem for high-performance packaging. More recently, TSMC introduced the COUPE platform, offering a clearer strategic vision for the development of large-scale AI chips:

作为全球最大的晶圆代工厂和先进封装的领导者，台积电积极探索这一材料转型。其平台——CoWoS、SolC 和 InFO——已经建立了一个强大的高性能封装生态系统。最近，台积电推出了 COUPE 平台，为大规模人工智能芯片的发展提供了更为清晰的战略愿景：

- Electro-optical Integration:

# 光电集成：

Integrating components such as silicon photonics (SiPh), lithium niobate (LN) thin films, and lasers at the packaging level to reduce optical interconnect latency and power consumption.

在封装层面集成硅光子（SiPh）、铌酸锂（LN）薄膜和激光器等组件，以降低光学互连的延迟和功耗。

Vertical Power Delivery: 垂直供电：

Combining BSPDN (Backside Power Delivery Network) with on-die inductors and capacitors to shorten power transmission paths and enhance

![](images/0adeb39989ee28e23bda01981a44c36bf96d39a9a4af0624145a3e9176bd1084.jpg)

PDN efficiency.

将背面供电网络（BSPDN）与芯片内的电感和电容相结合，缩短供电路径，提升PDN（电源分配网络）效率。

Heterogeneous Integration:

# 异构集成:

Utilizing 3D packaging and chiplet architectures to stack logic, memory, and photonic components in a tightly integrated form.

利用3D封装和芯片级架构，将逻辑芯片、存储芯片和光子组件紧密集成堆叠在一起。

![](images/35de3073967a3d4b9250c0bc213498164146a967efb6ef574a0b642d295b951b.jpg)

![](images/b2a5340c8ad6473dcd0b8259921c98c24fcb8331707e97868803dabc5dddea59.jpg)  
TSMC's COUPE Platform for AI Chips

![](images/9506866bb48b1b3c2be4de0fc9883b4f737c28d2009049931af9bf7bbbd74a34.jpg)

If SiC substrates are introduced into COUPE or future platforms like CoWoS- Next or SolC-X, TSMC could be the first to simultaneously address the triad of thermal, electrical, and optical challenges, thereby creating a unique competitive edge in AI packaging. This move would not only shift material choices but also reshape the entire AI semiconductor supply chain.

如果将碳化硅（SiC）基板引入 COUPE 或未来的平台，如 CoWoS-Next 或 SolC-X，台积电可能会成为首家同时解决热、电和光挑战的企业，从而在 AI 封装领域形成独特的竞争优势。这一举措不仅会改变材料选择，还将重塑整个 AI 半导体供应链。

Meanwhile, Intel is actively advancing PowerVia backside power delivery and Foveros/EMIB technologies, while Samsung is investing heavily in HBM stacking and glass core substrates. In comparison, if TSMC succeeds in bringing SiC into mass production, it could establish a commanding lead in thermal management and electro-optical integration.

与此同时，英特尔正积极推进PowerVia背面供电技术和Foveros/EMIB技术，而三星则在高带宽存储（HBM）堆叠和玻璃芯片基板方面投入大量资金。相比之下，如果台积电成功实现碳化硅的量产，有望在热管理和光电集成方面取得压倒性优势。

Currently, industry sources report that NVIDIA is collaborating with TSMC to explore SiC as an interposer material, aiming to meet the increasing bandwidth and power demands of AI/HPC packaging. However, whether this approach can be successfully commercialized remains to be seen, as SiC still faces uncertainties in cost, process maturity, and large-die wafer yield.

Currently, in addition to NVIDIA, which is actively exploring the use of ceramic materials, AMD is reportedly pursuing similar ideas. However, the two companies differ in their material selection strategies.

Looking at the current roadmap for advanced packaging technologies, vertical interconnect (via) solutions remain at the core:

![](images/637982dc1e6c0acb26b6bf522c3dbf8868778423a3fa7070c38e5eefe294ad6a.jpg)

TSV (Through-Silicon Via):

The most mature and widely adopted solution, especially for 2.5D/3D stacking and HBM (High Bandwidth Memory) integration.

TGV (Through-Glass Via):

Uses glass as a substrate, offering low signal loss and low thermal expansion, making it suitable for large-area substrates. However, improvements in process yield and reliability are still ongoing.

TMV (Through-Mold Via):

A low-cost solution implemented through molding technology, commonly used in substrate-level packaging, well-suited for high-volume production.

TSV (SiC):

A recent focus in the industry. Leveraging Silicon Carbide's (SiC) high thermal conductivity and voltage tolerance, this approach aims to overcome thermal and PDN (Power Delivery Network) bottlenecks present in traditional silicon or glass substrates.

At the cutting edge of research, SemiVision has identified multiple papers presented at IEEE and other international academic conferences evaluating the feasibility of TSV (SiC). These studies cover topics such as power integrity, thermal management, and reliability analysis, and the results suggest that SiC

![](images/a42da69940fb3b21bd9ecdfe0b7b4a4ed4c67c471205c3dfaa33f06f4cd56fce.jpg)

has real potential as a packaging substrate—particularly for high current density and large-scale AI chip PDN optimization.

Meanwhile, TSMC has also demonstrated a clear direction in its patent portfolio, with several patents focusing on the integration of SiC substrates with TSV structures. These filings emphasize how SiC can improve both PDN conductivity and thermal dissipation, further supporting the high-power demands of next-generation AI GPUs.

![](images/9b33cbe6a3bd0b1a316cf5b1f118035b16f675bdd06e27206bf5029c2832ad24.jpg)

Although the SiC interposer has clear strategic potential, mass production requires overcoming three key challenges:

1. Defect density control in large-size SiC wafers  
2. Process compatibility with existing TSV/TGV technologies  
3. Cost structure and yield improvement

The resolution of these issues will directly determine how quickly and broadly SiC can be adopted in NVIDIA's and TSMC's advanced packaging roadmaps.

![](images/81210f2ae3d78f12e439d62778111753efd03110706c7da84d6b2395a7e8ba40.jpg)

# The Value of SiC in Optical Waveguides

# Waveguide Technology Best Suited for AR Glasses Design Goals

Currently, the optical solutions for AR glasses include freeform optics, BirdBath, and optical waveguides. Among them, diffractive optical waveguides are considered one of the most promising technologies. Because they are compact, lightweight, and transparent, they can be used to make AR glasses with an appearance similar to traditional eyewear.

![](images/332c09788fbaa7918ff33fb72fb37ac1ab9ea7882577b3329e8d18596826d2c4.jpg)

A diffractive waveguide works by utilizing the principle of Total Internal Reflection (TIR), which traps light within the material itself, like a tiny transparent tunnel, guiding light from the display to the viewer's eyes.

When light enters from a denser material (such as glass) into a less dense medium (such as air), TIR occurs. When the angle of incidence at the boundary between the two materials is sufficiently large, the light will be completely reflected back. The angle at which this reflection occurs is called the "critical angle." The higher the refractive index of the material, the smaller the critical angle becomes. This is the working principle of waveguide lenses.

![](images/ba6c8b2ab35bc42a7c3cff8c2205e48df1ab9e4bfc5424400a840fb869d07427.jpg)

# Development Background of SiC Waveguides for AR Glasses

In AR head-mounted devices based on waveguide technology, light from the display enters the edge of the waveguide through a coupler, propagates within the waveguide via Total Internal Reflection (TIR), and exits at the position of the out-coupler to reach the user's eye.

As the refractive index of the material increases, TIR can occur at smaller incident angles. In other words, the higher the refractive index, the wider the range of incident angles that can be internally reflected, thereby enabling a wider field of view (FOV).

![](images/eb76b54ab3d3e407c0697a45dd0270c0c0e17c9d0798067329947a5930e55085.jpg)

![](images/689cfafd083c1a9ab283beb0ffca5785fe55e3ae895646e121c6b7870ad9e9b1.jpg)

FOV is the key to enhancing immersion in AR glasses. Using waveguide materials with a higher refractive index can expand the FOV.

In the optical systems of AR glasses, diffractive waveguides are one of the most promising display technologies, capable of delivering a wide field of view (FOV) while significantly reducing lens thickness—bringing AR devices closer to the form factor of ordinary eyeglasses. Traditionally, waveguide materials have been glass or resin, with refractive indices around 1.8–2.0, limiting the tradeoff between wide FOV and lightweight modules. By contrast, Silicon Carbide (SiC), with its high refractive index (2.6–2.7), offers unique advantages for optical waveguide applications.

First, under the same design conditions, an SiC waveguide can achieve an ultra-wide  $70^{\circ} - 80^{\circ}$  FOV with a single-layer structure, while keeping the lens thickness at only  $\sim 0.55$  mm and the weight at just  $2.7\mathrm{g}$ , significantly reducing the wearing burden. Second, SiC's high refractive index and excellent optical uniformity effectively mitigate the long-standing issue of "rainbow effects" in diffractive waveguides, greatly improving display purity and image quality.

In addition, SiC's high thermal conductivity ( $\sim$ 490 W/m $\cdot$ K) allows it to efficiently dissipate the heat generated by Micro LED light sources during high-brightness operation, ensuring stable optical performance. Its extreme hardness (Mohs 9.5) also provides outstanding scratch resistance and durability, meeting the long-term, everyday use requirements of consumer-grade products.

![](images/943fd4ce25b29cc1405327f6ed55ecfdc7df5a338d2959ccf5be0b9eff507699.jpg)

Taken together, applying SiC to optical waveguides addresses multiple challenges in AR glasses, including lightweight design, extended battery life, high-definition display, and durability. This makes SiC widely regarded as a key breakthrough material. Consequently, the combination of "Micro LED + SiC waveguide" is increasingly seen as the mainstream technological pathway for future AR displays, accelerating the industry's march toward scalability and maturity.

![](images/b8320d458015d3eb97b60a35ed4782d32d4dd68f741b8d69cca9dc1c5dac81db.jpg)

![](images/3e06958a52a4ad5a8fe8f0a82ef47b52f4c980d4134d06f3b7ec639cac8a6cdb.jpg)

The concept of applying SiC materials to waveguides and interposers is not only feasible but also indispensable in high-frequency, low-loss heterogeneous integration. Here, the interposer should be regarded as an Optical Interposer, with one of its core functions being to support passive optical signal transmission through SiC waveguide structures, while integrating active components where needed—such as Ge or III-V photodetectors (PDs) compatible with MOS/CMOS, and electro-optic modulators (EOMs) based on lithium niobate (LN) or LN thin films.

In practice, this can be implemented as follows:

# 1. Integration of LN Modulator on SiC Waveguides

○ Pattern or epitaxially grow an LN modulator structure inside the SiC waveguide (or use heterogeneous bonding/film transfer).  
○ Achieve phase or intensity modulation with waveguide-mode matching to minimize  $V\pi \cdot L\pi$  and increase bandwidth.

# 2. Integration of Photodetectors (PDs)

○ Place detectors such as Ge PDs at the waveguide end or branch points to receive modulated optical signals.  
○ Careful coupling interface design is critical: mode-size converters, tapers, reflective mirrors, or graded-index structures can reduce coupling loss.

![](images/7a2d010abd2566367c37790ea561f9877698a2f9ddc6f82bd7c87b6aa52ea8df.jpg)

# 3. Coexistence of Electrical and Optical Architectures in the Interposer

Power delivery, driver signal lines, and passive/active components (e.g., decoupling capacitors) should be arranged in layers or regions that do not conflict with the optical waveguide.  
o. Leverage SiC's high thermal conductivity for heat dissipation, and design appropriate thermal structures close to active devices to minimize modulation and detection errors caused by temperature fluctuations.

# 4. Environmental and Process Robustness

○ Address challenges such as differences in refractive index temperature coefficients between SiC waveguides and LN/PDs, coefficient of thermal expansion (CTE) mismatch, packaging-induced mechanical stress, optical scattering and waveguide surface roughness, as well as fabrication precision of surfaces and sidewalls.

![](images/708c6f350fd83e57ac04894fcf066fc3b58e959d405dae0d4199a5339e5dcc3c.jpg)

This Optical Interposer architecture can significantly improve bandwidth, latency, and power efficiency in AI/HPC systems:

- Lower loss compared to pure electrical interconnects  
- Shorter coupling distance compared to passive optical waveguides plus external modules  
- Better balance of thermal and electrical performance compared to conventional interposers

![](images/a778523dadb6054335c68f426576d7fe7dba4730cb1386a3f2e8085d5a19f29e.jpg)

As the integration and manufacturability of SiC waveguides with LN modulators and photodetectors mature, this hybrid architecture is highly likely to become the mainstream direction for Co-Packaged Optics (CPO) and Optical I/O in future AI GPU/ASIC platforms.

These keywords and technologies are connected in the following ways:

SiC (Silicon Carbide):

A wide-bandgap semiconductor material, highly valuable in power electronics and RF/high-frequency applications because of its high voltage tolerance, high-temperature resistance, and lower loss. Historically, it has been used in power devices, EVs, chargers, and industrial equipment. In some semiconductor forums in China, diagrams have shown mentions of using "waveguide/interposer" with SiC, which suggests applying SiC in interposer layers or waveguide structures to carry optical/electrical signals.

Waveguide:

Waveguides can be optical waveguides or RF waveguides, designed to transmit optical or RF signals. Using SiC as a waveguide material could target RF, millimeter-wave, or terahertz applications, such as 5G/6G, small base stations, radar, automotive sensors, and satellite communications.

![](images/9a736a04a556c9dcbf8abd75841c04d4045a6e9445319af77a2ee28c4a67453a.jpg)

- Interposer:

Interposers are widely used in 2.5D/3D packaging to closely connect different chips, wafers, or chiplets. Their roles include shortening signal transmission paths, enabling high-speed I/O, and handling power/signal distribution within the package. Traditional interposers are often made of silicon (Si) or glass, though other materials are sometimes adopted.

- 8-inch / 12-inch ( $\varnothing 200\mathrm{mm}$  /  $\varnothing 300\mathrm{mm}$ ) SiC wafers for waveguide/interposer applications:

This indicates scaling to mature manufacturing levels for packaging, which presents significant challenges in terms of material processing, surface planarity, cost, and yield.

Many recent studies support these requirements, highlighting the feasibility of integrating both active and passive optical components (e.g., LN modulators, Ge/III-V photodetectors) into a SiC-based optical interposer for Al/HPC applications.

![](images/7800bf8c1491723b485ebfbc9dd0186642a31ec74a6ac25936920a1c104c5461.jpg)

# Broadband Single-Mode Planar Waveguides in Monolithic 4H-SiC (Bosma et al.)

Waveguides and p-i-n structures fabricated in monocrystalline 4H-SiC can be used for optical signal transmission and color center control with low loss.

This work demonstrates that SiC optical waveguides can operate in the near-infrared/visible band and can be integrated with electronic components (e.g., p-i-n structures). This aligns with the concept of a SiC optical interposer combining both passive and active elements.

![](images/30b254cede5b9217d739dda0f9f32be4953cee53866638eaa9b92db4cf530f13.jpg)

# Racetrack Microresonator-Based EO Phase Shifters on a 3C-SiC-on-Insulator Platform

On a 3C-SiC-on-insulator platform, racetrack-shaped microresonators have been fabricated as electro-optic (EO) phase shifters.

This represents a form of active modulator. Although current performance (e.g.,  $\mathbf{V}\pi \cdot \mathbf{L}\pi$ ) has not yet reached commercial state-of-the-art levels, it shows the potential of SiC as a modulator material.

# SiC Substrate-Integrated Waveguides for High-Power MC above 110 GHz

Substrate-integrated waveguides (SIW) fabricated on SiC wafers show low loss and high power-handling capabilities, suitable for microwave/millimeter-wave frequencies above 110 GHz.

This demonstrates that SiC can serve as both a substrate and waveguide structure for high-frequency signal applications—not just for passive transmission. Such SIW structures overlap in potential with the interposer + waveguide functionality you described.

Emerging SiC Applications Beyond Power Electronic Devices (La Via et al.)

![](images/430c5c438ec6cddf7b6b21d25c8da4696d9f8a0dd9b468dcd05f5dedf7610257.jpg)

Explores the material and structural requirements of SiC in optical waveguides and photonic applications—for example, SiC-on-insulator (SiCOI) stacks and exposing waveguides to low-index cladding materials for optical confinement.

It highlights that SiC optical waveguides must ensure good index contrast (vs.  $\mathrm{SiO}_2$  or air), and that thickness, surface roughness, and waveguide fabrication quality (etching, polishing) are key. These factors are also essential for integrating LN modulators or photodetectors.

# Possible Layout of Passive and Active Components in an Optical Interposer (SiC)

Passive Waveguides:

SiC core surrounded by low-index cladding (e.g.,  $\mathrm{SiO}_2$  or air trenches) to form optical confinement.

Waveguide cross-sections are typically sub-micron to ensure single-mode propagation.

Functions: routing, splitters, filters, micro-ring resonators.

Active Modulator (LN / EO Modulator) Integration:

Integrate LN thin films or chips with SiC waveguides using microtransfer printing or heterogeneous bonding.

![](images/8e7e9f90889b57d1d77522bda1fe892d6088aa857f1e56a97d8a9437fb4119b3.jpg)

• Structures can be Mach-Zehnder or micro-ring, providing phase or amplitude modulation.  
Drive voltage and bandwidth must align with SiC waveguide/interposer optical loss and dispersion characteristics.

# Photodetector (PD) Integration:

○ Ge or III-V materials (e.g., InGaAs) can be fabricated as PDs and flip-chipped onto SiC waveguide ends.  
Key considerations: optical-electrical coupling loss, latency, and power consumption.  
• Critical interfaces include fiber coupling, mode converters, and tapered waveguides.

# Familiarity of SiC in Foundry Equipment

In CMP (Chemical Mechanical Polishing) processes, achieving a high-planarity surface often requires removing metal layers (Cu, W, Al) or dielectric layers  $(\mathrm{SiO}_2,\mathrm{SiN})$ . Over-polishing risks damaging underlying structures.

# - SiC as a Stop Layer:

Due to its high chemical inertness, SiC has an extremely low removal rate in common CMP slurries, effectively preventing damage to underlying materials.

![](images/96b56875f65820cc727e22b2124246d9ae1ccb972c42857f5dfbd5262820709b.jpg)

With high hardness and superior mechanical selectivity compared to  $\mathrm{SiO}_2 / \mathrm{SiN}$ , SiC enables precise process control in Cu CMP or STI CMP. SiC also serves as a barrier layer, significantly suppressing Cu diffusion, making it ideal for Cu damascene structures—improving BEOL reliability. Applications include Cu damascene CMP and integration of low-k dielectrics with Cu interconnects, where SiC or SiCN variants reduce RC delay while serving as a stop layer.

# SiCN in Advanced Packaging (Hybrid Bonding)

In Hybrid Bonding (die-to-die or wafer-to-wafer direct bonding), SiCN plays a key role.

This technology is central to 3D ICs, HBM, SolC, and co-packaged optics (CPO).

- Functions of SiCN:

- Deposited above Cu pads to prevent oxidation and diffusion.  
- Acts as a stop layer during CMP opening to avoid over-polish damage.  
○ Tunable refractive index and dielectric constant, suitable as a low-  $k$  dielectric protection layer.  
• Helps reduce thermal stress and stress migration, enhancing reliability.

Industrial Applications:

![](images/6e59078cbf82fc2e6af921bd003c431c4fd92ce5b95dbe22c6544bc24aaab532.jpg)

○ TSMC's SolC and Intel's Foveros incorporate SiCN in hybrid bonding pad designs.  
In HBM stacks, SiCN strengthens die-to-die interface reliability.  
In CPO/OIO (Optical I/O), SiCN protects photonic device electrodes, reduces interface loss, and supports high-speed interconnects.

SiC and SiCN are not just power electronics materials—they are emerging as key enablers for optical interposers, photonic integration, and hybrid bonding in Al/HPC packaging.

# Why TSMC Think about the opportunities and challenges of SIC issues

Therefore, this report will take the intersection of SiC and TSMC as its core focus, and conduct an in-depth exploration of the following topics:

- Material properties of SiC and a comparison between single-crystal and polycrystalline forms;  
- Technological progress and current supply chain status of 12-inch SiC wafers;  
- Core requirements of AI mega-chips in thermal management, power delivery, and optical interconnects;

![](images/f133ffc381f26b3e0a04ee9725f0d7da4b7bbb45bfc8c0d182014cccff891ba0.jpg)

- The four major roles of SiC in advanced packaging: thermal substrate, optical interposer, electrical interposer, and vertical power delivery substrate;  
- Alignment between TSMC's platforms (CoWoS, SolC, COUPE) and SiC;  
- Strategic comparison with competitors such as Intel and Samsung;  
- Challenges of 12-inch SiC in terms of yield, cost, and CTE mismatch;  
- Future market scale and strategic implications.

Through the above analysis, we will see that silicon carbide is no longer just synonymous with the power electronics era, but is gradually becoming the core substrate material of the AI boom era. In this process, TSMC is not only a technology driver but could also become the central integrator of the entire industry ecosystem.

![](images/13568b1d0b175e4e82ce2c233412e5c08c6b5ac84c5b45635bcd53d00a218c71.jpg)

![](images/c7a9ae67502f08704d889079fb1904ff524e7b3b32217f82b0fe8bbddc628e4b.jpg)

# Intersection of SiC and TSMC Advanced Packaging: Material Properties, Supply Chain, AI Mega-Chip Demands, and Strategic Outlook

Artificial Intelligence (AI) training and inference models are expanding at an astonishing pace, posing unprecedented challenges for chip power

consumption, thermal management, and interconnect bandwidth. On one hand, increasing computational density has driven chip power consumption to several hundred watts or even beyond a kilowatt. On the other hand, data centers are striving to reduce energy consumption and latency, fueling the rise of new interconnect technologies such as co-packaged optics (CPO). To strike a balance between performance, power, and cost, advanced packaging technologies are playing a pivotal role. While silicon-based packaging remains mainstream, the limitations of silicon in thermal conductivity and dimensional scalability are becoming more evident, pushing leading foundries such as TSMC to explore wide-bandgap (WBG) materials like silicon carbide (SiC) as packaging substrates or interconnect layers.

![](images/e0dc039867897ee67d605ff3cfb7bef5e4cac27c4a53b354b1bc2e503fd9480c.jpg)

This report focuses on the “intersection of SiC and TSMC”, systematically examining:

SiC material properties  
12-inch SiC wafer technologies and supply chain status  
- Thermal and power delivery requirements of Al mega-chips  
- The four major roles of SiC in advanced packaging  
- Alignment between TSMC's platforms and SiC  
Competitor strategies  
- Challenges of 12-inch SiC (yield, cost, CTE mismatch)  
- Future market scale and strategic implications

# Silicon Carbide (SiC) Material Technology Foundation

As one of the representative wide-bandgap semiconductors (WBGs), silicon carbide (SiC) was initially applied mainly in high-voltage, high-current power electronics. However, with the continuous growth in the scale and power consumption of AI/HPC chips, SiC has increasingly emerged as a promising candidate material for advanced semiconductor packaging and substrates, thanks to its superior physical properties.

![](images/d3ba8425c9487487dd13f6d0fbbff404f84f5d61049412719c25e52b0905fec2.jpg)

To understand the potential of SiC in AI mega-chip packaging, it is first necessary to review its material fundamentals and contrast them with other mainstream substrate materials.

# Material Properties of SiC

# Bandgap and Breakdown Field

- Wide Bandgap: The bandgap of 4H-SiC is about  $3.2 \mathrm{eV}$ , significantly wider than silicon  $(1.1 \mathrm{eV})$  and gallium arsenide  $(1.4 \mathrm{eV})$ , which translates into higher voltage endurance.  
- Breakdown Field: SiC has a breakdown field of about  $3 \mathrm{MV} / \mathrm{cm}$ , more than ten times that of silicon. This is why SiC-based power devices can withstand voltages from hundreds to thousands of volts.  
- Value in Packaging Applications: The high breakdown field makes SiC suitable as a substrate for vertical power delivery (BSPDN, HVIC), preventing leakage or breakdown under high voltage conditions.

![](images/6948da170b26d4a868be936a0076b828ca24d405d2d53ffaa944c1688b880568.jpg)

![](images/eb747c23ec5f10fb7fbf18e0adffe9e725333b01dfc2f46e1f0b325007b48deb.jpg)

# Thermal Conductivity

- SiC's thermal conductivity ranges between  $370 - 490 \mathrm{~W} / \mathrm{m} \cdot \mathrm{K}$  (depending on polytype and purity), which is much higher than silicon ( $150 \mathrm{~W} / \mathrm{m} \cdot \mathrm{K}$ ) and glass ( $0.9 - 1.5 \mathrm{~W} / \mathrm{m} \cdot \mathrm{K}$ ).  
- Compared to copper ( $\sim$ 400 W/m·K) and diamond ( $>1000$  W/m·K), SiC falls short of diamond but combines semiconductor processability with strong heat conduction.  
- Application in AI Chip Cooling: This property is sufficient to support the heat dissipation of hundreds-of-watts GPU dies, providing a strong reason to replace Si interposers or ABF substrates.

# Mechanical Strength and Thermal Expansion

- SiC's Young's modulus reaches 410 GPa, with hardness second only to diamond, meaning it can withstand the mechanical stress of multi-layer stacking and large-area dies.  
- Its coefficient of thermal expansion (CTE) is about  $4.0 \mathrm{ppm} / \mathrm{K}$ , between silicon  $(2.6 \mathrm{ppm} / \mathrm{K})$  and copper  $(16.7 \mathrm{ppm} / \mathrm{K})$ . While this creates challenges for heterogenous integration, they can be addressed with buffer layers and low-stress bonding techniques.

![](images/a3acf83e55a0777302defeee51a3b4bd04c45bbf3f4ff1ad02677da7bc03d702.jpg)

![](images/7923c376ca6edf59a858f7e16d3ff143ba28b6c12a0cd11496f7b473a7b9ea4d.jpg)

# The trade-off between performance and cost:

- Single-crystal SiC = high performance, low yield, high cost.  
- Polycrystalline SiC = cost-effective, scalable, but limited in optical/electrical uniformity.

![](images/19c74d1ae03218a03866352106857059e932a6d6e659449b9d86e374da4c46dd.jpg)

- SiC sits uniquely between diamond-level thermal/mechanical properties and silicon-like processability, making it the only realistic candidate that can simultaneously support heat dissipation, structural integrity, and electrical conduction.  
- Diamond outperforms in thermal conductivity but is prohibitively expensive.  
- Glass is cost-efficient but mechanically weak and poor in heat conduction.  
- Si remains balanced and mature, but limited compared to SiC for extreme thermal and high-power packaging needs.

# Core Value of SiC in Packaging Applications

# Thermal Substrate

SiC efficiently transfers heat from GPUs/Al ASICs to external cooling systems, addressing the thermal bottlenecks of conventional Si interposers.

# Optical Waveguide Interconnects

SiC can be co-integrated with silicon photonics and LN modulators to form a high-speed optoelectronic interconnect platform.

# Vertical Power Delivery Integration

Leveraging its wide bandgap (WBG) characteristics, SiC can embed capacitors/inductors to realize HVIC, supporting BSPDN architectures.

# Multi-layer Stacking Support

With its high mechanical strength, SiC can sustain large-area packaging of chiplets and HBM stacks.

# Technical Challenges

- Yield and Cost: 12-inch single-crystal SiC wafers still suffer from high defect density and immature slicing processes.  
• CTE Mismatch: Differences with HBM and GPU dies require additional buffering designs.  
- Processing Difficulty: High hardness significantly raises the cost of via drilling and CMP polishing.

![](images/b08f63514c2e6c20b6ff8b6c02e02bb6abac012890a5d3307920f7216293c0f2.jpg)

- Supply Chain Constraints: 12-inch SiC remains in R&D or small-volume pilot production, lacking a fully scaled ecosystem.

SiC combines high thermal conductivity, high mechanical strength, and high voltage tolerance, positioning it as a potential "3-in-1 substrate material" for the Al boom—simultaneously solving thermal management, power delivery, and optoelectronic interconnect challenges.

However, the cost-performance divide between single-crystal and polycrystalline SiC will shape near- to mid-term adoption. Compared with silicon and glass, SiC is far more expensive, but its market alignment with AI GPUs/ASICs valued at tens of thousands of dollars each supports a rational "high-cost, high-value" trajectory.

![](images/5f2c257b580d5434dff0dc23736ebfbaf7c010343263ce6eaf27f01cb1919c3b.jpg)

![](images/65d96ec1f2383a857b130f05d1fef418d54eb4c034560a0cf867170393198f46.jpg)

# Next Phase: 12-inch SiC Wafer Breakthrough

With breakthroughs in 12-inch SiC wafer technology, companies like TSMC are poised to introduce it into advanced packaging platforms such as CoWoS-Next, SolC-X, and COUPE. This marks a critical turning point for material applications.

# Industry Progress of 12-inch SiC Substrates

As Al megachips continue to scale in both power consumption and die size, traditional 6-inch and 8-inch SiC wafers are no longer sufficient to meet the demands of next-generation packaging and substrates. The emergence of 12-inch (300 mm) SiC wafers signals that the materials industry is entering a new era.

![](images/a7c9ae3067e57cf374abbdaba1415db7b647a4032a506ea19929d8eba00f53bf.jpg)  
30 year of SiC industry continuous improvement

![](images/c1e1d5f341c16f107c443d43d7b5d6af28bc41d1db300b136574753b0ab1b1c1.jpg)

![](images/76b0c886558a1b48cd1aafa65bb2a86073118929aae9d170f1a7beb1b9a76bb8.jpg)

For leading players such as TSMC, Intel, and Samsung, this is not only an evolution of the materials supply chain but also the foundation for solving

![](images/9c605092ea2e498b07f4ca210afda729373844ace13deb353a8f850d98266567.jpg)

# thermal, electrical, and optical challenges in advanced packaging.

- Current status: 6-inch wafers dominate today's commercial market.  
- 8-inch wafers are rapidly expanding, serving as the cost-scaling milestone.  
- According to Mordor Intelligence, 6-inch SiC wafers held about  $54.4\%$  global market share in 2024. While 8-inch is still emerging, it is forecasted to grow at a  $29.7\%$  CAGR between 2025–2030.  
- ≥12-inch SiC wafers remain largely in the academic R&D and prototype stage, highlighting that 8-inch will be the key stepping stone before full industry migration to 12-inch.

# Global SiC Wafer Technology Roadmap

As AI/HPC chip areas and power requirements surge, 12-inch (300 mm) SiC wafers have become the focal point of industry attention. Traditional 6-inch and 8-inch formats can no longer support ultra-large interposer and substrate requirements. Reports indicate that:

6-inch SiC: Still mainstream in 2024.  
8-inch SiC: Expanding rapidly, already in pilot and early volume adoption.  
12-inch SiC: In early R&D, considered the next critical inflection point.

# Leading industry movers include:

![](images/456b90d99b3bef3d551830a853ff8fb6f12b1ad98eed94ffafeaf40854fda35d.jpg)

![](images/1ddd1306ee67073f89540dee168f88c383fdc7acac6441491f47b49fdfd35df2.jpg)

- Wolfspeed (U.S.): The world's largest SiC materials supplier.

- Its Mohawk Valley 8-inch fab (New York) began operations in April 2022 and reached  $20\%$  utilization by June 2024.  
The company is now planning a 12-inch R&D line at its Palmour facility, with a target of shipping 12-inch wafers to process fabs by

![](images/16036b86965ee63b618a7e92166d66c6a03ef0ec8987213c6512895787b9079a.jpg)

# summer 2025.

However, Wolfspeed faces growing competition from the rise of Chinese SiC manufacturers.

# Wolfspeed's Business Challenges and the Rise of China's SiC Industry

News and industry analyses point to multiple factors behind Wolfspeed's current struggles, with the rise of Chinese SiC suppliers being one of the most critical sources of pressure.

# 1. Rising Cost and Price Competition

# 成本上升与价格竞争

- The rapid expansion of Chinese SiC substrate and wafer suppliers has increased global supply and intensified competition.

中国碳化硅基板和晶圆供应商的快速扩张，增加了全球供应量并加剧了竞争。

- With the maturing of China's manufacturing ecosystem and falling costs, SiC substrate/wafer prices have shown a sharp downward trend. Some reports indicate that SiC substrate prices dropped by about  $30\%$  in 2024

![](images/ce7238583fdcb04bca198caa2d45eddf85017928950b4a778518e33e12ed2c95.jpg)

amid China's capacity expansion.

随着中国制造生态系统的成熟和成本的下降，碳化硅基板/晶圆的价格呈现出明显的下降趋势。一些报告显示，2024年碳化硅基板价格在中国产能扩张的背景下下降了约  $30\%$

- Wolfspeed, after committing heavy capital investments in 8-inch fabs and epitaxy capacity, now bears a heavy cost burden. When orders or selling prices fail to meet expectations, profit margins shrink severely.

Wolfspeed 在投入大量资金建设 8 英寸晶圆厂和外延生产能力后，目前承担着沉重的成本压力。当订单或销售价格未能达到预期时，利润空间会大幅缩减。

# 2. Weaker-than-Expected Demand

# 2.需求低于预期

- Although demand for SiC in AI, EVs, and renewable energy is theoretically growing, several automotive OEMs have delayed or reduced orders, dragging down Wolfspeed's sales outlook.

尽管在人工智能、电动车和可再生能源领域对碳化硅的需求理论上在增长，但一些汽车原始设备制造商（OEM）已推迟或减少订单，拖累了Wolfspeed的销售前景。

![](images/86d7c84195977e80fc4cc53b206d35624e448508e2e911cc46704ac5a4856851.jpg)

- Its aggressive expansion and capital spending have thus become a timing risk.

其激进的扩张和资本支出因此成为一个时机风险。

- The company's stock price collapse reflects investor concerns over its future profitability.

公司股价的崩盘反映出投资者对其未来盈利能力的担忧。

# 3. Heavy Financial Structure and Debt Burden

# 3. 沉重的财务结构和债务负担

- Wolfspeed carries about $6.5 billion in debt, creating significant pressure from interest payments and capital costs.

沃尔夫斯peed负债约65亿美元，带来巨大的利息支付和资本成本压力。

- With only about \(1.3 billion in cash reserves, its ability to cover ongoing capex and operating costs is constrained.

其现金储备仅约13亿美元，限制了其应对持续资本支出和运营成本的能力。

4. Policy, Subsidies, and Market Uncertainty  
4. 政策、补贴与市场不确定性

![](images/6395c3755d2775f28f01fd9270b16f8e072546e4eee2e8cea334534a04820d0a.jpg)

- Wolfspeed has relied in part on U.S. federal or local subsidies. If these incentives fail to materialize as expected, or if policy shifts occur, its financial plans may be disrupted.

沃尔夫斯 peed 在一定程度上依赖美国联邦或地方的补贴。如果这些激励措施未能如预期实现，或政策发生变化，其财务计划可能会受到干扰。

- By contrast, Chinese policies strongly promote self-sufficiency in SiC, with heavy subsidies and investment flows into local companies. While not directly targeted at Wolfspeed, these policies intensify competitive and cost pressures.

相比之下，中国政策大力推动硅碳（SiC）的自主研发，提供大量补贴和投资流向本土企业。虽然这些政策并非直接针对Wolfspeed，但却加剧了竞争和成本压力。

# Global Competitive Landscape

# 全球竞争格局

- ROHM / SiCrystal (Japan/Europe): Brought 8-inch production online at a new Japanese fab in 2024, with some capacity shifted to 8-inch by year-end. Collaborates with San'an, and patents suggest a roadmap toward 12-inch. ROHM / SiCrystal（日本/欧洲）：在2024年在日本新建的工厂实现了8英寸产线的投产，年底前部分产能转向8英寸。与三安合作，专利显示其向12英寸的路线图。

![](images/e66682b5c12a5be89fa0d51e755f5b6840e816fa8decb84a8f39c524fce8b2cb.jpg)

![](images/73fd28f9924c2b886688f91e9b35f6ab724fb5c859865363d09652fb61ec7088.jpg)

# SiCrystal

A ROHM Group Company

# High Quality

# Single Crystalline Silicon

# Carbide Substrates

since 1997

- Chinese players (San'an, SICC):

中国企业（三安、SICC）：

![](images/df7bd4943d72717f42a1b8af363720885eac805ba559a80baf1d86da4681d4af.jpg)

# 三安光电

San An Optoelectronics

# SICC

• Scaling both 6-inch and 8-inch wafer production, while accelerating 12-inch development.

同时扩大6英寸和8英寸晶圆的生产规模，并加快12英寸的研发进度。

○ SiCC launched the world's first 12-inch SiC wafer in 2024, expanding in 2025 to cover n-type, semi-insulating, and p-type wafers, supported

![](images/d925284c98d0194ebfc86cbd1eb88b19b870a715009e0efb7bc79198ed547613.jpg)

heavily by Chinese government funding.

SICC 在 2024 年推出了全球首款 12 英寸 SiC 晶圆, 2025 年扩大产品线, 涵盖 n 型、半绝缘和 p 型晶圆, 得到了中国政府的大力支持。

- Soitec (France): Its SmartSiC technology bonds high-quality single-crystal SiC (BPD-free) onto conductive poly-SiC substrates, enabling epi-ready wafers with improved flatness and reduced RDS(on). Currently mass-producing 150/200 mm SmartSiC at Bernin 4, with 300 mm (12-inch) pilot lines planned. Partners with Resonac (Showa Denko) for crystal and epi, while sourcing poly-SiC substrates from Mersen and Tokai Carbon.

索泰克（法国）：其SmartSiC技术将高品质的单晶SiC（无BPD）与导电多晶硅C基底结合，制造出具有更好平整度和降低RDS(on)的片上晶圆，已在伯尔尼4厂实现150/200毫米的量产，计划推出300毫米（12英寸）试产线。与Resonac（昭和电工）合作进行晶体和外延生产，同时从Mersen和东海碳素采购多晶硅C基底。

![](images/7dc5431a05670f6044b363f2cbf0b4df04c0d1e615960244895f787561dd6b55.jpg)

SmartSiC™ = Smart Cut™ & SiC  
![](images/40fd0a05bd42cd7629807bffe85e38bcb333bb89cdb94ea777350e3a3e0af556.jpg)  
© Soke 2022. No copying or distribution permitted.

PAGE9

# sitec

- Others: Coherent (II-VI), Dow Corning, and Japanese firms like Showa Denko are pursuing 12-inch SiC projects, focusing on epitaxy and substrate processing as potential critical supply nodes.

其他公司：Coherent（II-VI）、陶氏康宁以及日本的昭和电工等企业也在推进12英寸SiC项目，重点关注外延和基底加工，作为潜在的关键供应节点。

# Market Status: 8-inch and 12-inch SiC

# 市场现状：8英寸和12英寸SiC

![](images/f1a2c15d2a2671756ffd56619514046095d1bec4f14802003e54a3f0a3546c09.jpg)

- 8-inch SiC wafers: Currently limited global supply, with Wolfspeed as the only short-term high-volume producer. Other vendors are not expected to ramp meaningful capacity until late 2025 or beyond.  
8英寸SiC晶圆：目前全球供应有限，Wolfspeed是唯一的短期大量生产商。其他供应商预计要到2025年末或更晚才会大规模扩产。  
12-inch SiC wafers: Still in early R&D, with production yields and costs yet to stabilize.  
12英寸SiC晶圆：仍处于早期研发阶段，生产良率和成本尚未稳定。

# TSMC's Role in 12-inch SiC Adoption 台积电在 12 英寸碳化硅应用中的角色

- In September 2025, reports indicated TSMC was actively exploring 12-inch single-crystal SiC thermal substrates with equipment makers and compound semiconductor partners.

2025年9月，有报道称台积电正积极与设备制造商和化合物半导体合作伙伴合作，探索12英寸单晶硅C热基板。

- These wafers demonstrate thermal conductivity of  $400 - 500 \mathrm{~W} / \mathrm{m} \cdot \mathrm{K}$ , far exceeding ceramic substrates (200 - 230 W/m·K) and second only to

![](images/09f61ab516a5a08b7bf23f4a44a2cbd1c987c8cc54e7e9feca4a9f611d01594a.jpg)

diamond.

这些晶圆的热导率为  $400 - 500 \mathrm{~W} / \mathrm{m} \cdot \mathrm{K}$ , 远超陶瓷基板 (200-230 W/m·K), 仅次于金刚石。

TSMC's roadmap: 台积电的路线图：

• Initial trials with conductive SiC for thermal substrates. 最初使用导电 SiC 进行热基板的试验。  
○ Later integration of semi-insulating SiC for electro-optical interposers. 随后将半绝缘 SiC 集成到光电中介层中。

- Current barrier: wafer slicing still produces wavy surfaces, requiring breakthroughs in yield and cost optimization.

目前的障碍：晶圆切割仍会产生波浪状表面，需在良率和成本优化方面取得突破。

![](images/1542ef85b753ef989a4e34ea6512c72309831de4cf5b3bbcd7c6a2df31236871.jpg)

![](images/07210c7159bcb180ab8392d85748df7c138975dcf8d468b988c2cf4f4b3c75c8.jpg)

![](images/dc07ae2cc01e4c430e2db16f7b8f93fb6f6014899e70df15cba5bd7c8f4a1a8a.jpg)

# 6-inch Era: The Starting Point for Power Electronics

# 6英寸时代：电力电子的起点

Early SiC applications were primarily focused on EV inverters, high-voltage power modules, and industrial power conversion.

早期的碳化硅应用主要集中在电动车逆变器、高压功率模块和工业电力转换领域。

- Companies such as Wolfspeed, ROHM, and II-VI were among the first to mass-produce 6-inch single-crystal SiC wafers.

如 Wolfspeed、ROHM 和 II-VI 等公司是最早实现 6 英寸单晶碳化硅晶圆量产的企业。

- These wafers were sufficient for MOSFETs and Schottky Barrier Diodes (SBDs) but fell short of the needs of AI/HPC packaging, as their size, cost, and yield could not support large-area substrates.

# 8-inch Era: Cost Scaling and Supply Chain Expansion

After 2020, ROHM, San'an, and TYSiC (TianKehanDa) successively entered 8-inch wafer production.

- 8-inch SiC improved manufacturing efficiency and expanded the ecosystem.  
- However, for large-area AI packaging, it remained limited:

○ The effective area was still insufficient to support interposer designs spanning several hundred mm².

# 12-inch Era: The Inevitable Choice for AI Megachips

The arrival of 12-inch SiC wafers offers AI/HPC vendors the possibility of supporting larger chiplets, HBM stacks, and photonic modules.

- While still in the R&D or small-volume pilot stage, 12-inch has already become a focal point for the semiconductor supply chain.

![](images/a3c378d8add060ec68b12819ddc7772e64d1cf57e260f7688be4a14b76f43d2d.jpg)

# Yield Challenges and Technical Bottlenecks

# Defect Density

- Single-crystal growth of SiC remains difficult.  
- Micropipe defects and high dislocation densities on 12-inch wafers continue to be a major issue.  
- This directly leads to low yields, making it difficult to sustain large-scale production.

# Processing Difficulty

- With hardness approaching that of diamond, SiC is extremely costly to process in slicing, CMP polishing, and via drilling.  
- For AI packaging, which requires high-density TSVs and thermal vias, this is a significant challenge.

# Thermal Expansion Mismatch

- SiC's CTE ( $\sim$ 4 ppm/K) differs from silicon (2.6 ppm/K), glass (0.5 ppm/K), and copper (16 ppm/K).  
- When integrated with GPU dies or HBM stacks, additional buffer layers, underfill materials, or hybrid bonding are required to relieve stress.

![](images/780e8c3098e78221ed9d2eca232c028f08f33685d690dd947e610c8f8efa9a9f.jpg)

![](images/f444c4a762f49981d552af8d69262c0bca4827468b2da8a03a2a25438087094d.jpg)

# Market Size Forecast

The global SiC wafer market is projected to reach $970 million in 2025 and expand to $2.65 billion by 2030, representing a 22.24% CAGR. Growth drivers include the adoption of 800 V EV platforms, industrial power supply, high-frequency communications, and government subsidies.

As shown in forecasts, the market will grow multiplicatively between 2025- 2030.

- 6-inch wafers will remain dominant.  
- 8-inch wafers are expected to attract more investment as capacity expands and yields improve.  
12-inch wafers are not yet in mass production but ongoing R&D by academia and industry is paving the way.

# Capacity Bottlenecks and Investment Outlook

# Capacity Constraints

- Global 12-inch SiC wafer production remains limited to small-scale R&D.  
- Wolfspeed, ROHM, and Chinese suppliers will continue to focus mainly on 8-inch wafers through 2026-2027.

# Investment Trends

- The U.S. and Japanese governments are actively subsidizing SiC production lines to ensure supply chain security in the EV and HPC era.  
- China is accelerating self-sufficiency, with plans to achieve 12-inch SiC mass production by 2027.

# Implications for the AI Industry

![](images/1793ecab160ddfd4fd886889a3e5bd2796b5521479073234f3b4dc2fb2e20b98.jpg)

- If 12-inch SiC wafer capacity fails to scale on time, it may become a bottleneck for HPC and AI packaging.  
- TSMC, Intel, and other packaging leaders may need to secure long-term supplier agreements or even directly invest in SiC suppliers to ensure reliable supply.

The 12-inch SiC substrate is at a turning point from R&D to industrialization. While yield and processing costs remain bottlenecks, the value of AI megachip applications makes its economics justifiable.

Key suppliers (Wolfspeed, ROHM, San'an, TYSiC, etc.) are accelerating investments, supported by U.S., Japanese, and Chinese policies.  
- For TSMC, the 12-inch SiC wafer is not just a new material—it is the foundation for ensuring that CoWoS-Next and COUPE platforms maintain leadership in the AI era.  
Whoever achieves 12-inch SiC mass production first will secure an edge across the three battlefronts of thermal management, power delivery, and optical interconnects.

![](images/9cb42fd97246bee196351246fbe845de8e2fc520a9e8537ca19be47029da2999.jpg)

![](images/1c230fbdedc1c4302c077c25e00884c6ec33ecfb322fe54906a45fe24b98399b.jpg)

# Core Requirements of AI Megachips: Thermal, Power, Optical, and 3D Integration

Driven by Generative AI and High-Performance Computing (HPC), single-chip design and manufacturing are pushing beyond historical limits. For example, NVIDIA's GB200 and GB300 GPUs now approach or even exceed 1 kW per chip, with package size and interconnect complexity far surpassing conventional logic devices.

In this environment, designers of AI megachips must confront four fundamental challenges—thermal management, power delivery, optical interconnect, and 3D stacking. These are not only decisive factors for system performance, but also key criteria in materials selection.

Modern AI/HPC chips now exceed 800–1000 mm² in area, with power consumption in the hundreds of watts to kilowatt-class, placing unprecedented demands on substrate materials.

# 1. Thermal Management

At such high power densities, traditional silicon interposers ( $\sim$ 150 W/m·K thermal conductivity) cannot dissipate heat effectively. If heat is not removed rapidly, chips face performance degradation, reduced lifetime, and severe bandwidth loss in optoelectronic devices.

![](images/84f83d1dd1daf67ffcee4dd4abf443626643c430a24d51499969a42bcce31f5e.jpg)

AI packaging must handle both internal cooling (GPU + HBM stacks) and external cooling (liquid cold plates, immersion systems), while keeping optical modules (lasers, modulators, etc.) within  $\pm 0.1^{\circ} \mathrm{C}$  stability.

- SiC, with thermal conductivity of  $400 - 500 \mathrm{~W} / \mathrm{m} \cdot \mathrm{K}$  (approaching copper levels), serves as an excellent thermal substrate, capable of rapidly channeling heat to external systems while stabilizing optoelectronic device temperatures.

# 2. Power Delivery

Power currents for megachips can exceed 1,000 A. Traditional PCB/ABF substrates introduce long current paths, leading to IR drop and transient voltage noise.

- Solutions include Backside Power Delivery Networks (BSPDN), which move power planes to the wafer backside, reducing path length and improving integrity.  
- Future designs will integrate embedded decoupling capacitors (e.g., 3D deep trench capacitors, DTCs) and inductors directly within the substrate, enabling a "complete power delivery ecosystem" at the package level.  
- With its wide bandgap and high breakdown field, SiC is suitable for HVIC (High-Voltage IC) substrates, allowing embedded

![](images/44ad4ed0ef9f5eb95f56a7b9fccb16e92cc0617ba0733b7b0893f84e9364cb46.jpg)

capacitors/inductors to support multi-layer BSPDN, enabling shorter and more efficient power delivery.

# 3. Optical Interconnect

As AI clusters scale to hundreds of GPUs, traditional high-speed copper SerDes (112G/224G) face physical limits, with latency and power skyrocketing.

- Optical interconnects—Co-Packaged Optics (CPO) and Optical I/O (OIO)—are emerging as the shared direction for NVIDIA, Intel, and Broadcom.  
Key requirements include laser temperature stability, high-bandwidth modulators, low-loss waveguides, and seamless substrate integration.

# Role of SiC:

- With high resistivity and low dielectric constant, SiC enables low-loss high-speed signal transmission.  
- Its high thermal conductivity supports TFLN  $\left(\mathrm{LiNbO}_{3}\right)$  modulators to maintain  $>140 \mathrm{GHz}$  bandwidth under high power.  
- As an optical interposer material, SiC can host both silicon photonics and LN modulators, shortening optical paths between sources and receivers.

At multi-Tb/s bandwidths, copper wiring becomes prohibitively inefficient. CPO modules place optical devices within the 3D package, connecting fibers directly

![](images/b737b7dd10deba03302e47ffdcca6e45389dc0eefb087998c7baa8724af74114.jpg)

# to switches/GPUs.

- By reducing DSP count and electro-optical conversion steps, interconnect energy can drop below 1 pJ/bit.  
Studies show Broadcom and Cisco's early CPO designs save  $30 - 50\%$  power, while Ayar Labs demonstrated 16 Tbps at  $< 5 \mathrm{pJ} /$ bit.

The challenge: photonic circuits inside packages introduce thermal coupling—heat alters optical paths, while silicon-based cooling shifts laser wavelengths. Thus, materials with high thermal conductivity and electrical insulation, like SiC, are essential for optical interposers.

# 4. 3D Stacking

AI GPUs typically stack 6-12 HBM chips tightly with the logic die, forming advanced 2.5D/3D packages.

- This demands substrates with sufficient area, thickness, and mechanical strength.  
- Large-area stacks suffer from warpage, while ABF lacks sufficient rigidity and silicon interposers are expensive and size-limited.  
- SiC, with a Young's modulus  $\sim 410$  GPa and extreme hardness, can withstand large chiplet + HBM stacks. Combined with 3D hybrid bonding, SiC substrates provide both mechanical support and thermal dissipation.

![](images/bc94d4822314c1779fcccc628f46c0b2f7a57f407f608abbb23c064d0d567dd8.jpg)

Thus, integrating SiC into unified chip packages addresses both structural reliability and thermal challenges for large-scale stacking.

# 5. Materials Innovation Outlook

Traditional copper and tungsten interconnects face scaling bottlenecks (resistivity increase, electromigration). The industry is exploring molybdenum (Mo) for its lower resistivity and higher thermal stability to improve PDN performance.

In packaging, backside power delivery via through-silicon backside vias is under study. However, removing silicon heat spreaders introduces new thermal challenges, reinforcing the need for materials like SiC to balance power and heat management.

![](images/e816d1b667a600d1e121cd9cd7abd0bbec9ceead1b315887da4da3c7452e03a2.jpg)

# TSMC Advanced Packaging Platforms and SiC Alignment

TSMC's CoWoS® (Chip-on-Wafer-on-Substrate) employs silicon interposers to enable 2.5D high-bandwidth integration, while SolC® (System on Integrated Chips) leverages TSVs and hybrid bonding for vertical stacking, improving interconnect density and reducing wiring length. As chip density increases, thermal management becomes a critical challenge. Exploring SiC thermal substrates offers a pathway to enhanced cooling.

![](images/723283fb24a3078bf866d54815bb121faaded182fc345cf0ed0167c6a85eed65.jpg)

![](images/e3cabc844818c6f6f568230664187dd0839a25817eead0150b5ca7671f8c169b.jpg)

TSMC has been investigating the use of conductive SiC as a thermal substrate, with a roadmap to adopt semi-insulating SiC as an interposer in the future. If manufacturing and cost barriers can be overcome, SiC could replace portions of silicon or ceramic in CoWoS/SolC interposers and base layers.

# Integration Potential Across TSMC's Platforms

- CoWoS® (Chip-on-Wafer-on-Substrate)

○ 2.5D packaging connects large GPUs and HBM via silicon interposers.

In CoWoS-Next, SiC could replace silicon/ceramic as the interposer, with superior thermal conductivity overcoming silicon's thermal bottleneck.  
○ SiC layers could also integrate passive components (inductors, capacitors) via stacking, improving power delivery networks (PDN) efficiency.

# - SolC® (System on Integrated Chips)

○ TSMC's 3D vertical stacking platform, covering both multi-die and heterogeneous integration.  
• COUPE (CoMPact Universal Photonic Engine) is built on SolC, using hybrid bonding to directly stack EIC (electronic ICs) with PIC (photonic ICs).  
In SolC-X or future variants, SiC could serve as a high-voltage, high-thermal-conductivity support layer, enabling backside power delivery networks (BSPDN) and embedding 3D inductors/capacitors for complete on-die/on-package power systems.

# COUPE® (Compact Universal Photonic Engine)

![](images/f7c25934ae3d0e79bc7f98853f7c6449d4c5fb23dc4164c4d24eec0b9d933571.jpg)

![](images/34844ef9b51833e14b7a96c7cc2072b38447320ed4023dc6f77d349d661b21c2.jpg)

○ TSMC's next-gen co-packaged optics platform, designed for ultra-high-bandwidth optical interconnect.

Based on SolC, COUPE integrates modulators, fibers, and ASICs via Cu-Cu and hybrid bonding.

SiC could serve as the optical interposer material:

- Semi-insulating SiC provides a stable optical waveguide platform, dissipates heat rapidly, and reduces photonic device thermal drift.

- Conductive SiC can be used as integrated power/ground layers.

This would extend the technical lifetime of TSMC's CoWoS, SolC, and COUPE platforms, ensuring they meet the thermal, electrical, and optical demands of AI packaging.  
However, as of today, COUPE still relies on CoWoS as its key base, with SiC integration remaining at the R&D stage.

# Competitive Strategies: Intel vs. Samsung

# Intel

- Actively advancing multi-layer advanced packaging, including Foveros and EMIB, and was an early mover in co-packaged optics (CPO).  
- In 2024, Intel showcased its first Optical Compute Interconnect (OCI) chiplet system, a co-packaged optical I/O chip enabling 64 channels × 32 Gbps bidirectional optical transmission within CPU/GPU systems.  
- This approach, leveraging on-die photonic links, significantly enhances bandwidth and energy efficiency, positioning OCI as a critical technology for AI cluster scaling.  
However, Intel has not announced plans to adopt SiC substrates, continuing to rely mainly on silicon and alternative dielectrics.

![](images/85dae144ba3a804fa1a2b8ca9795b5c773b559d796e9b7982554c63a66c833fb.jpg)

![](images/d6123ef68727def412ee1b8bfed663bdd08acf939c703622d4719ab4c4fe5606.jpg)

# EMIB Meets Photonics: Building Reliable CPO for Zettascale AI Networks

SEMIVISION·6月3日

Read full story  $\rightarrow$

# Samsung

- Pursuing a different path in interconnect materials.  
- Reports in 2025 indicated that Samsung plans to adopt glass interposer layers for AI chip 2.5D packaging by 2028.  
- Glass offers higher dimensional stability, precision, and lower cost compared with silicon interposers, improving both AI GPU/ASIC packaging performance and production efficiency.  
- This strategy highlights Samsung's focus on cost reduction and interconnect stability, and a decision not to pursue SiC adoption in the near term.

![](images/13f6f6829116bef2a30140c0c76c4d2f91a7037ea83c6cab54be14bb237a4301.jpg)

![](images/1d18facad62885bf5812990b4a19f3f4dced66c64b675d7117d9c0a81d075192.jpg)

# Overall Comparison

- Intel: Focused on optical interconnect leadership (OCI, CPO), enhancing bandwidth and efficiency for AI systems.  
- Samsung: Focused on glass interposers and panel-level packaging for cost-efficient scaling of Al chips.  
- Both remain anchored in silicon, glass, and copper-based solutions for advanced packaging in the near term.

- By contrast, TSMC and select high-end applications (e.g., NVIDIA) are exploring SiC as a differentiated enabler in the domains of thermal, power, and optical integration.

Challenges of 12-inch SiC: Yield, Cost, and CTE Mismatch

![](images/385eee46f936ecc939512c575c91b46949447cb5834226d6feaecfce27c63ddd.jpg)

While the value of 12-inch SiC is undeniable, its industrialization still faces multiple bottlenecks:

# 1. Crystal Defects and Yield

- Growing single-crystal SiC is extremely challenging. Micropipe defects and high dislocation density remain significant issues at 12-inch wafer size, with yields still low even at  $150 \mathrm{~mm}$ .  
- These defects directly reduce product yield, posing a major barrier for high-reliability AI packaging applications.  
- Growth requires ultra-high temperatures and costly consumables (graphite, SiC furnace cores). SiC is brittle and hard to cut, further lowering yield and raising costs.  
- Entegris has noted that due to high equipment and consumable costs, SiC devices can cost up to  $8 \times$  more than silicon devices.  
- In 8-inch production, SiC yields are  $15 - 20\%$  lower than 6-inch, though improvements in hot-zone design and defect analysis are narrowing the gap.  
- Consumables such as graphite components must be replaced after only a few cycles, and contamination can scrap entire wafers.

# 2. Processing Difficulty and Cost

![](images/34a8864404dcffe60ae6ba2e3e31964410aea7331e7978d48afcd6ec1cfe18a1.jpg)

- SiC's hardness approaches diamond. Growth is slow (a 4-6 inch boule yields only 15-20 wafers).  
- Etching, CMP polishing, and via drilling are time- and energy-intensive, raising costs far above silicon or glass.  
- High hardness makes TSV/thermal via formation for advanced packaging especially challenging.  
- Producing 12-inch SiC requires new equipment designs.

For example, a 200 mm SiC growth furnace costs  $15 - 20 million, versus$ 8- 12 million for 150 mm, with 8-inch wafers offering ~2.2× chip output.  
Yet 12-inch wafers often suffer wavy surface morphology, demanding new slicing, grinding, bonding adhesives, and packaging techniques to improve flatness and yield.

# 3. Coefficient of Thermal Expansion (CTE) Mismatch

- SiC's CTE is  $\sim 4.0$  ppm/K, compared to  $\sim 2.6$  for silicon,  $< 1$  for glass, and  $\sim 16$  for copper.  
- In heterogeneous packaging (chiplet + HBM), these mismatches induce warpage and stress accumulation.

![](images/1622c4719dfb181ee3d8f0d69eeb2e8420e7f84c892785dc3f318c80da041f81.jpg)

- Solutions include buffer layers, invar structures, or void-free underfill to mitigate stress.  
Organic interposers have high CTE but are low-cost and mature.  
- Glass interposers, with CTE of  $3 - 4 \mathrm{ppm} / {}^{ \circ } \mathrm{C}$ , fall between silicon and organics, reducing warpage and offering  $30 - 40 \%$  cost savings, with current yields at  $\sim 80 - 85\%$  and expected improvement.  
- TSMC is exploring hybrid SiC + glass use—deploying SiC in critical thermal zones, while using glass or organic substrates in large-area interconnects to balance thermal performance and cost.

# 4. Capacity and Economics

- Global 12-inch SiC remains in small-scale R&D, with no true mass-production capacity yet.  
- Despite its high price, SiC is economically feasible in AI GPUs/ASICs costing tens of thousands of dollars each, where customers tolerate higher material costs.  
- However, without improved yields and expanded capacity, AI packaging adoption will be constrained.  
- Industry consensus: for leaders like TSMC, stable supply and yield matter more than material cost.

![](images/2310bd430ee490fcbf36e0a80c5fc385f63c34c874659c303e9f7b326a090f7b.jpg)

- If 12-inch SiC capacity remains insufficient, foundry leaders may be forced to lock in suppliers or co-invest directly to secure demand.

# Future Market Scale and Strategic Implications

The SiC wafer market is projected to grow at a  $22.24\%$  CAGR between 2025 and 2030.

- Asia is the largest market, accounting for  $\sim 63.4\%$  of revenue in 2024, driven by vertically integrated strategies that attract investment across the value chain.  
- Chinese firms (e.g., San'an Optoelectronics) are building fully integrated production lines to reduce costs, while U.S. and European players focus on defect density reduction and long-term supply agreements.  
- Ultimately, the SiC market must balance cost, yield, and performance.  
• 8-inch mass production will be the critical inflection point, while 12-inch adoption depends on process maturity.

# Growth Drivers and Regional Initiatives

The SiC substrate market is entering a high-growth phase, expected to be several times larger by 2030 than it is today. The main growth drivers are:

- EVs and high-voltage power devices (6-8 inch wafers)

![](images/7e52a4b7082d1f0691ed605b19e82caa4e4f225908b29c2adb22f4493eb3f255.jpg)

- AI/HPC packaging (8-12 inch wafers)

Government support is also accelerating adoption:

United States: CHIPS Act funding supports SiC production.  
- Japan & U.S.: Subsidies for SiC materials and equipment.  
China: Promotes self-sufficiency, with plans to achieve 12-inch SiC mass production by 2027.

# Strategic Implications for AI Packaging

- If 12-inch SiC capacity lags, it may become a bottleneck for AI packaging.  
- Whoever achieves high-yield 12-inch SiC mass production first will gain a decisive edge in thermal management, power delivery, and optical interconnect.  
- For TSMC, adopting SiC substrates is not only about extending the lifecycle of CoWoS, SolC, and COUPE platforms, but also about securing leadership in the next wave of AI packaging competition.  
- The critical next step lies in overcoming the yield and capacity challenges of 12-inch SiC, alongside building a resilient supply chain ecosystem.

# Strategic Implications for TSMC

![](images/8a8c0c1d789ca596d441db9e426e9a1f7d9a490c56fd594470560f530546f4a9.jpg)

Through CoWoS®, SolC®, and COUPE®, TSMC has built a comprehensive heterogeneous integration platform. The introduction of SiC as a thermal substrate or as an optical/electrical interposer would further reinforce its leadership in AI and high-performance computing (HPC) packaging. Advancing 12-inch SiC technology offers several strategic advantages:

![](images/b5085507db2021ca761bd0134c0002a54dda91c07f70940832983fc062ea8107.jpg)

![](images/8607abbce580735e4c19ebef548f774420abee78d374154a72efbf3b59aab1ad.jpg)

# 1. Thermal Management and Performance Gains

○ SiC's high thermal conductivity enables efficient heat dissipation from Al chips, reducing temperature gradients and increasing both frequency

and power limits.

# 2. Differentiated Packaging Capability

In an era where customers focus on power and bandwidth, offering SiC substrates can create competitive barriers, differentiating TSMC from Intel and Samsung, which emphasize glass-based solutions.

# 3. Vertical Supply Chain Control

- By collaborating with suppliers such as Soitec to develop 12-inch SiC, TSMC can secure material sources and strengthen bargaining power, while also expanding partnerships with power semiconductor companies (e.g., automotive chipmakers).

# 4. Integration with Photonic Platforms

- The COUPE platform requires a high-thermal-conductivity, insulating optical interposer. Semi-insulating SiC wafers are promising candidates. Combined with SolC and CoWoS, TSMC could deliver a complete optoelectronic heterogeneous integration solution.

# Risks and Challenges

- Entering SiC packaging requires substantial equipment and R&D investment, while 12-inch yield rates remain uncertain. Any delay in mass production could impact customer adoption timelines.

![](images/d6ccb5fd52f7051f17dd09d2b0622026c1e94a73a00a4b2e02ad43566c0fdb52.jpg)

- The global wafer supply chain is reshaping. Chinese players are leveraging pricing strategies to drive down SiC costs. If prices fall sharply, TSMC may need long-term contracts with customers to share risks and ensure return on investment.

# Strategic Outlook

With its high thermal conductivity, wide bandgap, and high breakdown field, SiC is evolving from power semiconductors into advanced packaging materials. TSMC is actively exploring SiC's potential as a thermal substrate, optical interposer, electrical interposer, and vertical power delivery substrate, enabling AI chips to achieve higher power density, better heat dissipation, and faster optical interconnects.

Although 12-inch SiC yield, cost, and CTE mismatch remain significant barriers, progress is being made:

- SICC introduced the first 12-inch SiC wafer.  
- Soitec's SmartSiC has entered mass production, addressing defect and cost challenges.

Meanwhile, international competitors such as Intel and Samsung are pivoting toward glass interposers, showing that material choices remain diverse. Yet,

![](images/e463375cdaba310fb806f7cebea2a15622509f08d767e5546be9f1a02d694942.jpg)

SiC's superior heat dissipation and high-voltage endurance stand out as unique strengths.

Driven by AI and EV markets, the global SiC wafer market is expected to grow to $2.65 billion by 2030. If TSMC can secure materials and packaging technology leadership, it will maintain its competitive edge in the next wave of semiconductor competition.

# Key Challenges in AI Megachip Packaging and the Role of SiC

Power Delivery Challenge: BSPDN and PDN Voltage Drop

As AI GPUs and custom ASICs scale larger, the current demand per chip can exceed 1,000 A. Traditional power delivery through PCBs or ABF substrates suffers from excessively long power paths and large parasitic inductance, causing IR drop and transient voltage droop—now critical bottlenecks for Power Integrity (PI).

To address PDN voltage drop issues, the industry is advancing Backside Power Delivery Networks (BSPDN):

- Intel has introduced PowerVia, delivering power directly through backside metal layers to shorten transmission distance.  
- TSMC is exploring the combination of SolC + BSPDN, further reducing voltage fluctuations and improving both efficiency and stability.

![](images/fdd9c9b2825674969ce272f2a360d64d2aefda6c0a4d5aebfb8260f3ddf971fb.jpg)

![](images/182352f8803b91a22bcb31bc95bf375f10865ccf2be72122ff5bb3c4ed6bde60.jpg)

![](images/f890a748a907cb6c68c3a87a7db9cc35d195aae68549ef941576c34c3865c123.jpg)

# The Thermal Frontier of BSPDN: IITC 2025 Highlights from NYCU

SEMIVISION·6月13日

Read full story  $\rightarrow$

Looking ahead, AI GPUs/ASICs will need to integrate deep trench capacitors (DTCs), inductors, and other passive devices directly into the package or substrate, reducing reliance on external power delivery.

This is where SiC can play a pivotal role:

- With its high breakdown field and wide bandgap properties, SiC can serve as the substrate for High-Voltage Integrated Circuits (HVICs).  
- This enables support for on-chip power architectures, reducing transmission losses and delivering higher efficiency in AI megachip packaging.

![](images/756b879e33b6b8ef73797f8a8b79c502f390f63e1980d6e145fcf175e0337b95.jpg)

This shows that SiC is not just a substitute material, but the only substrate candidate capable of simultaneously addressing all four challenges—thermal, electrical, optical, and mechanical—in AI megachip packaging.

# TSiCV (Through-SiC Via) Technology and Highlights from Three Papers

# 1. Background: 3D Interconnect and Vertical Via Technologies

To meet the demands of high-performance computing, artificial intelligence (AI), and communications systems for high frequency, wide bandwidth, and low power consumption, semiconductor packaging has evolved from traditional 2D IC integration toward 2.5D/3D heterogeneous integration.

3D packaging enables vertical signal and power transmission by forming through-vias within the substrate. Common via technologies include:

![](images/393b051815f64183e1e7da425562b3b54324c6fe2341c4dbad2885dca9f20c4b.jpg)

Summary of Three Research Papers on TSiCV Technology: Electrical Properties, Fabrication Processes, and Optimization Methods, with Comparisons to TSV/TGV/TCV and Potential Applications in AI Co-Packaged Optics (CPO) and Photonics

Paper 1: RF Modelling of Through-SiC Vias and Fabrication of SiC-based Interposer

1. Research Objective and Background

![](images/24beb776033827a35c6e8c65aeeefe69b6cee10767fb7c749a1659d78a1b2e16.jpg)

- Through-SiC via (TSiCV) structures take the form of metal-insulator-semiconductor systems, with RF performance strongly dependent on substrate resistivity, dielectric constant, insulation thickness, and geometric dimensions.  
- The authors extended a TSV-based analytical model to simulate and measure TSiCVs in high-resistivity  $(\geq 10^{6} \Omega \cdot \mathrm{cm})$  and low-resistivity (0.02  $\Omega \cdot \mathrm{cm}$ ) SiC substrates.  
- Since SiC's dielectric constant ( $\sim$ 9.66) is lower than silicon's ( $\sim$ 11.9), TSiCVs exhibit lower capacitance at the same dimensions, which benefits insertion loss reduction.

# 2. Geometry and Material Properties

![](images/75f562400a5f0ca69e9c8de42c2ec8283d6521a456ea30bc083e8e5f3ef9eceb.jpg)

![](images/d4fa543dd2947b380ed0802baaca8787359f4932a83e9321e4c9ee8d55a8d7e5.jpg)

- TSiCVs:  $\sim 20 \mu \mathrm{m}$  diameter,  $40 - 80 \mu \mathrm{m}$  pitch,  $100 \mu \mathrm{m}$  depth, insulation thickness  $0.1 - 1 \mu \mathrm{m}$ .  
- Conventional TSVs:  $\sim 75 \mu \mathrm{m}$  diameter,  $150 \mu \mathrm{m}$  pitch.  
- The smaller size and higher thermal conductivity of SiC make it more suitable for high-density advanced packaging.

# 3. Electrical Modeling and Results

- An equivalent circuit model was built using series R/L and parallel C/G elements to analyze the effects of insulation thickness and via pitch on characteristic frequency and insertion loss.

- Example: For  $20~\mu \mathrm{m}$  diameter vias at  $40~{\mu\mathrm{m}}$  pitch with  $0.1~{\mu\mathrm{m}}$  insulation thickness, the characteristic frequency was  $\sim 34\mathrm{GHz}$ .  
- High-resistivity SiC behaves nearly like an insulator, with negligible carrier loss.  
- Low-resistivity SiC induces slow-wave modes, reducing phase velocity and significantly increasing insertion loss.  
- Using a conical oxide layer (thicker insulation near the top) reduces electric field concentration and lowers insertion loss.

# 4. Conclusion

- For RF applications, high-resistivity TSiCVs demonstrate transmission performance comparable to, or even better than, silicon TSVs.  
- With optimized via pitch and insulation thickness, insertion loss can be kept below  $0.5 \mathrm{~dB} / 10 \mathrm{~mm}$ .  
- This study establishes a theoretical foundation for applying SiC packaging in mmWave and high-frequency communications.

# Paper 2: TSiCV-Based Silicon Carbide Interposer Technology

# 1. Fabrication Process

![](images/81c90b4e80ccfb69fea944eafa68c463e3b4be5427e6baabdce37f525ac0006d.jpg)

# - Process integration:

Since SiC front-end processing requires high-temperature annealing at  $1600 - 2100^{\circ} \mathrm{C}$ , the conventional via-first approach used in silicon cannot be applied. Instead, the study adopted via-middle or via-last integration flows. For passive interposer boards (without active devices), vias can be directly etched into unfinished SiC substrates.

# Via etching:

High-hardness SiC was etched using high-power reactive ion etching (RIE) with  $\mathsf{SF}_6 / \mathsf{O}_2 / \mathsf{He}$  gases. Coil power and platen power were found to be the dominant factors affecting etch rate. In experiments, vias with  $40 - 120~\mu \mathrm{m}$  diameters achieved etch rates of  $1.1 - 2.0~\mu \mathrm{m / min}$ . Mask selectivity improved with larger via sizes:  $\sim 21:1$  for  $40~\mu \mathrm{m}$  vias, and  $\sim 31:1$  for  $120~\mu \mathrm{m}$  vias.

# Via insulation:

For small, high-aspect-ratio TSiCVs, inorganic PECVD layers of  $\mathrm{SiO}_2 / \mathrm{Si}_3\mathrm{N}_4$  were used.  
- For larger diameters ( $\geq 80 \mu \mathrm{m}$ ), organic polyimide or BCB polymer filling was adopted. BCB was vacuum-compressed to fully fill the via, followed by re-opening using an excimer laser.  
• Breakdown strength: BCB  $\sim$ 5.1 MV/cm, inorganic oxide layers  $\sim$ 4-7 MV/cm.

![](images/760008e09abe0714785c77522a67f5119f0a8e90379aa3bfff66f1c0f3de502f.jpg)

- Metallization & backside processing:

After depositing a Ti/Cu seed layer on the insulation, vias were filled via electroplating. Backside grinding and CMP or dry etching were performed to expose the vias. Finally, redistribution layers (RDLs) and solder bumps were formed.

# 2. Performance and Applications

- The study demonstrated  $40 - 120 \mu \mathrm{m}$  vias fabricated in  $200 \mu \mathrm{m}$ -thick SiC substrates, meeting both current-carrying and thermal dissipation requirements for high-power modules.  
- Owing to SiC's high thermal conductivity and mechanical strength, these interposers are applicable to automotive electronics, high-temperature sensors, and RF data converters.  
- The process flow is similar to silicon TSV, but since SiC etching is largely physical, it requires higher equipment capability and substrate flatness.  
- Future targets include scaling via diameters down to  $\sim 10 \mu \mathrm{m}$ , enabling higher-density 3D integration.

# Paper 3: Investigation and Modeling of Etching Through Silicon Carbide Vias (TSiCV) for SiC Interposer and Deep SiC Etching for Harsh Environment MEMS by DoE

1. Design and Experiment (DoE)

![](images/d9392dfd964aae6fef56f847be3c770d228aaef09443a0cd3b92828437a3705e.jpg)

- The study conducted 29 Design of Experiment (DoE) runs to evaluate the impact of RIE parameters on etch rate and sidewall angle.  
- Results showed that coil power was the most critical factor:

- For an  $80 \mu \mathrm{m}$  via, increasing coil power from  $1000 \mathrm{~W}$  to  $2000 \mathrm{~W}$  improved the etch rate from  $\sim 1.42 \mu \mathrm{m} / \mathrm{min}$  to  $1.81 \mu \mathrm{m} / \mathrm{min}$ .  
A  $120 \mu \mathrm{m}$  via achieved up to  $2.0 \mu \mathrm{m} / \mathrm{min}$  under optimized conditions.

As via density increased, etch rates decreased due to limited plasma distribution.  
- Helium (He) flow reduced micro-trenching effects, while platen power increased etch rate but lowered mask selectivity.

# 2. Insulation and Metallization

- The paper compared cross-sections of PECVD  $\mathrm{SiO}_2$  vs. BCB-filled TSiCVs:

• BCB could achieve filling thicknesses  $>8 \mu \mathrm{m}$ , making it suitable for large-diameter vias.  
- PECVD oxide layers were thinner, better suited for small-diameter vias.

- Following Ti/Cu seed layer deposition, copper electroplating was performed, wafers were thinned, and RDLs were fabricated.  
- A MEMS pressure sensor was integrated on a SiC interposer for testing:

![](images/e4e303cd9487238e30190c6113676224f077c25543bff3b04288bb37eb98b32d.jpg)

○ Series resistance increased by only  $\sim 1\Omega$  
- Output bias shift was  $< 0.5 \mathrm{mV}$ , demonstrating minimal parasitic impact.

# 3. Conclusion

- The DoE-derived model provided predictive insights into the etching process, showing etch rates of up to  $2 \mu \mathrm{m} / \mathrm{min}$  under optimized parameters, and up to  $3 - 4 \mu \mathrm{m} / \mathrm{min}$  when coil power exceeded the tested DoE range.  
- By integrating RIE etching, polymer/oxide insulation, electroplating, and backside processing, the study proved that SiC interposers can support 3D integration in harsh-environment MEMS, offering both high reliability and excellent thermal performance.

# Comparison of TSiCV with TSV, TGV, and TCV

# Electrical Performance and Thermal Management

# Dielectric properties:

The dielectric constant of SiC ( $\sim$ 9.66) is slightly higher than glass but lower than silicon. Combined with high-resistivity substrates, TSiCVs can effectively reduce via capacitance and transmission loss. On high-resistivity SiC, TSiCV insertion loss and phase velocity approach ideal levels. In contrast, silicon TSVs—due to substrate conductivity—are prone to slow-

![](images/e2b9fb8df2486c43bd571dc0ebde5d339049983b81b4f627d0547b985d474aa2.jpg)

wave modes, requiring high-resistivity silicon and thick insulation to mitigate loss.

# - Thermal conductivity and heat dissipation:

SiC has  $2 - 3 \times$  higher thermal conductivity than silicon, enabling TSiCVs to carry larger currents and handle higher heat loads. Glass TGVs, with extremely low thermal conductivity, require copper pillar arrays or thermal spreaders for high-power applications. Ceramic TCVs exhibit both high thermal conductivity and temperature tolerance, making them well-suited for power modules.

# - Mechanical reliability:

Both SiC and ceramics offer high hardness and thermal stability, resistant to high temperature and corrosion. Glass TGVs, however, are prone to radial cracking due to CTE mismatch with copper and require careful thermal ramp rates (<6.5 °C/min) to avoid fracture.

# High-frequency applications:

TGVs, being insulating with low dielectric loss, are excellent for mmWave and RF communications, though PDN noise suppression is challenging without ground vias or EBG structures. TSiCVs on high-resistivity SiC also enable low-loss, high-frequency transmission, while offering better thermal performance than TGVs, making them suitable for applications requiring both heat dissipation and RF performance.

![](images/a7fd12be0049229430c131551a4824458099ea0477d5dd2f54a1b14bcb216b24.jpg)

# Potential Applications of SiC in Co-Packaged Optics (CPO)

# CPO Demands and Technical Challenges

With the exponential growth of AI model scale and datacenter traffic, Co-Packaged Optics (CPO) has emerged as a key solution by integrating electronic ICs (EICs) and photonic ICs (PICs) within the same package. By replacing copper interconnects with optical fibers, CPO dramatically increases bandwidth density while reducing power consumption and latency.

![](images/f69a3d7a1708b63cc741c916af4a84f6033198f74533888707547ca52c096105.jpg)

International initiatives such as DARPA and PhotonixFAB are actively advancing this trend. According to ASE, vertical interconnects in photonic systems are typically achieved using silicon TSVs or tall copper pillars to stack PICs with EICs. However, CPO packaging involves multiple elements—lasers, optical interfaces, fiber arrays—making assembly highly complex and imposing stringent thermal management and power integrity requirements.

# Why Introduce SiC Interposers?

# 1. Thermal bottlenecks and power demand

○ As AI GPU power continues to rise, conventional silicon interposers struggle with thermal resistance. Reports indicate that SiC substrates are being explored to overcome this limitation.  
Media sources suggest that NVIDIA plans to replace silicon interposers with SiC in CoWoS packaging, while TSMC has engaged multiple partners to co-develop SiC interposer technology.  
- With  $2 - 3 \times$  the thermal conductivity of silicon, SiC can lower GPU junction temperatures by  $20 - 30^{\circ} \mathrm{C}$  and reduce thermal resistance by nearly  $70\%$ .  
Moreover, 12-inch SiC substrates offer  $\sim 90 \%$  more area than 8- inch, enabling integration of more chiplets to support  $7 \times$  reticle- size CoWoS packages.

![](images/e07d83103141027d8b3b1d349690b075b9e8a0dbf1492d435648d03146fbcf2e.jpg)

# 2. Power delivery efficiency

o Reports note that SiC interposers can support smaller, more efficient voltage regulation modules, shortening PDN paths and improving power integrity—aligning well with the needs of high-power Al chips.

# 3. High-frequency and photonic interconnects

○ SiC's high-resistivity substrates and low dielectric constant enable low-loss, high-speed transmission within the package.  
- Its mechanical hardness and thermal stability allow it to withstand the heat load of photonic laser modules and support MEMS optical devices.  
Studies further show that high-resistivity TSiCVs maintain low insertion loss and fast phase velocity across 0-100 GHz, which is critical for future optical and mmWave interconnects.

# 4. Industry trends and challenges

Supply-chain reports suggest a transition phase: silicon interposers will remain in use for Rubin GPUs (2025-2026), with SiC interposers introduced from 2027 onward.  
o Barriers include SiC's diamond-like hardness, which makes processing extremely difficult and costly (requiring high-power RIE and specialized grinding).

![](images/15c613986237a8c6147c3bf999866bd84b7bdfe95ecd7900e0e4b89900716e48.jpg)

However, as volumes increase and technology matures, costs are expected to decline.

# Role and Outlook of SiC in CPO Packaging

# Thermal management and system reliability

CPO packages combine Al processors and photonic engines, both of which generate substantial heat.  
○ SiC interposers provide superior thermal pathways, stabilizing PIC operating temperatures and preventing laser wavelength drift or failure.

# Vertical interconnect and photonic integration

- By employing TSiCVs, SiC interposers can form vertical vias to connect stacked dies or photonic engines, capable of handling high currents and high-frequency signals.  
Given their superior RF performance compared to silicon TSVs, TSiCVs help enhance CPO bandwidth capacity.

# - Integration of power, optics, and compute

SiC can also be used to manufacture power devices or MEMS sensors.  
One study demonstrated a SiC MEMS pressure sensor mounted on a SiC interposer, showing TSiCV packaging's potential for harsh-

![](images/1c3ff0788cbc779531e68034d2f7a533e9fae585ef7d152f3d12cb4647644627.jpg)

environment sensing.

In the future, if voltage regulators, photonic engines, and AI chips can all be integrated on a single SiC interposer, this would enable highly functional electro-optical-power 3-in-1 modules.

![](images/46db0c8c4dc50e2b3396db8497c5e1c5c1260336edb245202cbdd92046240eed.jpg)

![](images/6a49b93442b7dec175c4e9a1348ef3599ac85609608c3fb36b6b11ceb3dda663.jpg)

# Conclusion

- The three papers together present a complete research pathway for Through-SiC Vias (TSiCV)—from theoretical modeling, to process development, to experimental validation. High-resistivity SiC offers low-loss, high-speed RF performance, making it suitable for mmWave and RF applications. Etching requires high-power RIE, with DoE optimization achieving etch rates of  $2 - 3 \mu \mathrm{m} / \mathrm{min}$ . Insulation can be achieved with inorganic oxide layers or BCB polymers, and metallization enables functional interposers. Practical demonstrations also showed the integration of SiC interposers with MEMS modules.  
- Compared with TSV, TGV, and TCV, TSiCV uniquely combines high thermal conductivity, favorable resistivity, and mechanical robustness, delivering solutions that balance both heat dissipation and signal integrity in high-power, high-frequency domains. However, manufacturing cost and processing complexity remain major challenges.  
- As AI and datacenters move toward Co-Packaged Optics (CPO), packaging must handle higher power densities and faster electro-optical interconnects. Recent industry reports reveal that NVIDIA and TSMC plan to adopt SiC interposers around 2027 to overcome thermal management bottlenecks. With its superior thermal conductivity and RF performance, SiC is poised to play a critical role in future CPO/Al hardware, especially in high-power systems requiring the co-integration of Al processors, photonic chips, and power modules.

![](images/c2a47f33d61b42d7d38107ad4b5cd64a3a11b3b5d3763f380aa84f7a123375de.jpg)

Si CMOS + GaN/SiC

![](images/afdadcb6f6cb1ed02b6f2facd769ca13bdb487af77faa7eef4babef2f95fe0a0.jpg)

![](images/eed96733ed45f9ba97c35dceb1da244f82d73454e3e70cc0e89e8da87acd740a.jpg)

# Top schematic illustration:

- Left and right sides show Source/Drain, with standard CMOS devices such as P-well and N-well in the middle.  
- Below is the power device block integrating wide-bandgap (WBG) materials such as SiC or GaN.

- The Bonding  $\mathrm{SiO}_2$  interface is highlighted, showing how heterogeneous materials are combined through wafer bonding.  
- The technology path represents BCD (Bipolar-CMOS-DMOS) integration with WBG devices, targeting high-voltage, high-efficiency power applications.

# Bottom cross-sectional SEM image:

- Clearly shows the stacked structure of a GaN HEMT device over the CMOS layer.  
- M1-M6 denote the metal interconnect layers; the GaN transistor is placed on top and integrated with Si CMOS through bonding metal.  
- Labels such as GaN interconnect and HEMT interface demonstrate the heterogeneous stacking of power devices and logic control.

# Significance:

- Demonstrates monolithic integration of GaN/SiC with Si CMOS.  
- The core objective is to combine high-speed logic (CMOS) with high-voltage power devices (GaN/SiC) on the same chip or module, thereby improving power conversion efficiency—ideal for AI/HPC power management and EV applications.

![](images/50aecc07c88c11920b136924506a1f7d5c7575b8c5647d5e0beb110aec4cb220.jpg)

- This reflects a major industry trend, with companies such as Intel, TSMC, STMicro, and Navitas actively developing such solutions.

# PDN and Thermal Management – Industry Solutions Overview: Marvell × ASE × TSMC

1) Marvell: Package-Integrated Power and Multi-Chip Packaging Platform

PIVR (Package-Integrated Voltage Regulator) Solution

In mid-2025, Marvell officially launched its PIVR (Package-Integrated Voltage Regulator) architecture, which places the VRM under, near, or inside the package—closer to the load.

This approach shortens the power delivery path, lowers PDN impedance, and reduces IR drop and transient droop. Marvell emphasizes that this method improves efficiency and ROI for hyperscale cloud operators in AI/Cloud platforms.

This direction is consistent with the "embedded IVR in CoWoS-L" concept (though here it is presented as Marvell's general-purpose platform). In addition, Marvell and Empower Semiconductor announced a collaboration to deliver pre-validated IVR power modules as drop-in packages that can be co-integrated with custom XPU packaging—accelerating adoption by hyperscale customers.

The key point: IVR requires fewer capacitors, enables near-load regulation, and improves both bandwidth and efficiency.

![](images/25355a00e2cb1ea19a74b669a511d7e8fbd523fad9a108bc68c8267ea269c02c.jpg)

- Multi-Chip / RDL Platform (Chiplet + HBM + Passive Integration)

Marvell also introduced an advanced packaging platform for custom AI accelerators, supporting integration of passive components (e.g., decoupling and filtering capacitors) directly into the package.

This reduces PDN noise inside the package while maintaining expandability for HBM3/3E integration via RDL and multi-chip design.

The goal is to shorten time-to-market (TTM) while providing supply chain flexibility.

The Shift Toward "Power-at-the-Load" (PoL)

With PIVR, point-of-load regulation is moving from the board level into the package level. By relocating fast, high-frequency VRMs right next to—or directly under—the load, the PDN target impedance requirement is significantly reduced.

IVR-Compatible Low-Capacitance / Small-Package Strategy

High-bandwidth regulation reduces the need for large bulk capacitors. Only a small number of compact capacitors are required inside the package to meet PDN targets.

This strategy complements the CoWoS-L / eDTC approach, where embedded decoupling capacitors further enhance system-level PDN stability.

TSMC: CoWoS-L with Embedded IVR / eDTC + BSPDN + Advanced Cooling (DLC, Microchannel, TIM/Underfill)

![](images/6bc658608643b7cc68c1d87c3db6ab28ee6460608fe56906fd6668068f1af715.jpg)

![](images/d6d8c5e1fa072f05456766d037845ed4014ab68887bf9898318b4f3aaa23d015.jpg)

# Next-Gen Optics Need Next-Gen Materials: CPO Challenges and the Path Forward

SEMIVISION·5月27日

Read full story  $\rightarrow$

# CoWoS-L with Embedded IVR / eDTC

At its technology forum and IEDM presentations, TSMC highlighted its roadmap for kilowatt-class IVR and eDTC (embedded Deep Trench Capacitor), aimed at boosting vertical power density and near-load decoupling. These solutions are explicitly targeting the  $>1000\mathrm{A} - 2000\mathrm{A}$  era of AI GPUs. External reports note that TSMC's IVR can deliver up to  $5 \times$  the vertical power density of discrete VR solutions—perfectly aligned with the industry's move toward embedded IVR / eDTC within CoWoS-L.

# BSPDN (Backside Power Delivery Network)

For advanced nodes, TSMC is also pushing SPR (Super Power Rail) backside power, conceptually similar to Intel's PowerVia: moving thick power rails to the wafer backside while signal routing remains on the front side. This reduces IR drop, eases frontside routing congestion, and also enables dual-sided cooling —matching the BSPDN direction noted earlier.

# Thermal Solutions: DLC, Microchannel, TIM/Underfill

Together with ecosystem partners (system OEMs, cold-plate suppliers), TSMC is evaluating direct-to-chip liquid cooling (DLC) and microchannel structures to

![](images/b28773980aaf0c35bf37a1d4cb620821ffa5128cacb22673341b7d9fdd46baff.jpg)

bring coolant closer to the heat source and lower thermal resistance. Such approaches are often co-designed with BSPDN packaging, as backside metal layers and backside cooling are synergistic.

TIM (thermal interface materials) and underfill selection are also being revisited, with new requirements for higher thermal conductivity, adhesion strength, CTE matching, and vacuum fill reliability as package size grows and cooling architectures evolve.

# Integration Perspective: IVR + eDTC + BSPDN

- Power delivery, decoupling, and routing unified at the package / wafer backside.  
- Thermal path co-optimized: DLC and microchannels bring coolant closer to hot spots, while TIM/underfill upgrades reduce interfacial thermal resistance and stress.

# Material  $\times$  PDN  $\times$  Thermal: A Three-in-One Approach

- SiC × PDN: As a high-voltage, high-thermal-conductivity substrate, SiC can act as the foundation for HVIC and packaging bases. Coupled with IVR / eDTC, it enables near-load power delivery with dense decoupling. For large-scale 2.5D/3D packages (Chiplet + HBM), SiC's high thermal conductivity and rigidity help suppress warpage and dissipate heat.

![](images/2c06c667bd75d4f1bd0113c3aa95f4177e3921490954fa62c46785846bb8d6bc.jpg)

- SiC × Optical Interconnect: In CPO / SiPh / LN modulator contexts, SiC's high thermal conductivity and high resistivity balance thermal stability with low high-frequency loss. This aligns naturally with ASE's CPO / SiPh platforms and TSMC's COUPE / SolC roadmap.

NVIDIA and hyperscalers are already treating power and thermal as first-principles design problems, pushing the supply chain (TSMC / ASE / Marvell / Empower, etc.) to co-innovate in package-level PDN and liquid/microchannel cooling. This urgency explains why SiC substrates have become a hot topic and are accelerating toward proof-of-concept (PoC) adoption.

# GlobalWafers: 12-Inch SiC Wafer Breakthrough

In mid-September, GlobalWafers announced a new 12-inch SiC wafer technology, highlighting SiC's superior thermal conductivity ( $\sim$ 490 W/m $\cdot$ K). This directly addresses the industry's growing focus on SiC as a thermal substrate.

Earlier, some had proposed plating or coating approaches for integrating SiC into thermal layers. However, experiments showed poor heat transfer efficiency and high interfacial thermal resistance, leading to disappointing results.

![](images/4b5a12357572a895e50e597a3103cb081e4958f177295c43aef764a0996080bd.jpg)

![](images/bd524477653b009d273580bcefe4e64bb943e9b82edcdd1c1bb11e5575d1b0d4.jpg)

GlobalWafers' new concept instead resembles a carrier wafer architecture: inserting a full SiC carrier wafer directly into the package stack as a structural and thermal layer.

- This eliminates interface resistance issues from coating schemes.  
- It maximizes SiC's intrinsic conductivity, ensuring massive GPU + HBM heat flux can be conducted and spread efficiently.

# Division of Functions: Conduction vs. Heat Dissipation

- Electrical interconnect remains on the silicon interposer, preserving mature electrical compatibility.  
- The SiC carrier wafer focuses purely on heat conduction—acting as a "thermal acceleration layer."

This "electrical-thermal separation" strategy reduces yield risk and avoids disrupting the mature silicon interposer supply chain.

Effectively, a new SiC carrier layer is added at the package bottom, relieving vertical thermal bottlenecks. Initial tests show it can significantly reduce heat buildup under high workloads, stabilizing GPU performance—particularly critical for  $>1000$  W-class HPC / AI server chips.

![](images/ba12e2d73a035d8ad7b2ca7abca96dc9342721db6daa96071e7501fd81b48e20.jpg)

# SEMICON Taiwan 2025 Material Forum Review

SEMIVISION·9月16日

Read full story  $\rightarrow$

substack

![](images/2087f7dcd39955b97301a0407004e65c32a22a6a61fc4e82982158d60eecd089.jpg)

SEMIVISION

# Recommend SEMIVISION to your readers

更多一手调研纪要和海外投行报告加V：shuibu9870

![](images/47823e15aef1091357b31f5705267b5424466b488d46d11cab13f534732a6a14.jpg)

SemiVision is a semiconductor industry research institution committed to transforming analysis into vision through comprehensive insights into the semiconductor ecosystem.

# Recommend

![](images/ab28401c6eef61d97fe3f0f19a1ffb2c499e9149c213c279cbde8d3dbf949b4c.jpg)

20 Likes · 7 Restacks

Previous

Next  $\rightarrow$

![](images/059ea5be63db89a231ab13570bc26dcb7227ace70d46017e68ca624da2eb9e49.jpg)

© 2025 TSPA Semiconductor  $\cdot$  Privacy  $\cdot$  Terms  $\cdot$  Collection notice

Substack is the home for great culture