---
eid: 07fa09c64924dd22b4f1721e7531c51669fd45c1
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
Kioxia发布5TB容量64GB/s高带宽闪存（HBF）模块原型


注：本文内容基于Kioxia官方发布（https://www.kioxia.com/en-jp/about/news/2025/20250820-1.html）及社区反馈，以官方发布内容为准。


JPNP20017项目是由日本新能源和工业技术开发组织（NEDO）资助的研发项目，旨在开发先进的后5G通信系统及核心半导体制造技术，提升日本在全球的竞争力。该项目专注于开发开放式无线接入网络（Open RAN）软件标准及集成基础设施、超高容量光通信技术，以及支持智能制造和自动驾驶等应用的先进半导体制造工艺。Kioxia作为主要参与者，致力于研发下一代存储技术，特别是基于CXL接口的内存，兼具低功耗、高比特密度和比闪存更快的读取速度，以提高存储效率和节能效果。Kioxia已成功开发出5TB、64GB/s的闪存模块，支持节能数据中心建设，助力实现可持续发展目标。项目汇集了楽天移动、古河电气、Rapidus等领先企业，通过多领域协作推动后5G技术创新和产业化，为2030年实现智能社会和低碳发展奠定基础。

项目起源

Kioxia在日本NEDO（新能源与产业技术综合开发机构）主导的JPNP20017项目下，于2025年8月20日成功推出了高带宽闪存（High-Bandwidth Flash，HBF）模块原型。该模块容量达5TB，具备64 GB/s的高吞吐量，功耗低于40W，将NAND闪存的应用范围拓展至“近内存”领域，特别适用于AI推理和移动边缘计算（Mobile Edge Computing，MEC）等场景。

JPNP20017项目旨在应对后5G/6G时代的数据爆炸性增长。随着无线网络向更高速度、更低延迟演进，远程云服务器的高延迟已成为实时应用的瓶颈。移动边缘计算（MEC）作为一种关键解决方案应运而生，它通过将数据处理能力推向更靠近用户的位置，从而支持实时AI决策。然而，MEC面临一项挑战：既需要大容量来处理物联网（IoT）生成的海量数据，又需要高吞吐量来支持生成式AI（GenAI）模型，同时还要兼顾能效和成本。


Kioxia凭借其BiCS NAND技术应对了这一挑战。该项目致力于解决DRAM/HBM高吞吐量但密度低、成本高，以及SSD/HDD大容量但速度慢、延迟高之间的权衡问题。Kioxia开发了一种介于两者之间的闪存模块，旨在打造“类HBM的持久存储”。这项技术将推动多个领域的变革，包括智能工厂的实时优化、自动驾驶的边缘传感器处理和医疗系统的本地数据分析。通过减少对云系统的依赖，该技术能显著降低网络延迟，促进跨行业的数字化转型。

技术设计与创新


菊链架构

传统总线随容量增加性能下降，Kioxia的菊链连接（daisy-chain connection）通过串联多内存板控制器，形成“串珠式”（beads-on-a-string）设计，确保带宽稳定。类似AMD芯片组（chiplet）方法但应用于低成本NAND，形成控制器级微型RAID阵列（RAIF）。每板独立控制器支持线性扩展，如16模块可达80 TB、超1 TB/s吞吐量，避免瓶颈并简化高密度系统互连，增强容错性。


PAM4收发器技术

菊链链接采用高速串行信号，配备定制PAM4（四级脉冲幅度调制，Pulse Amplitude Modulation with 4 levels）收发器，每链接128 Gbps，功耗低。PAM4通过四电压级编码两比特，较二进制NRZ信号数据率翻倍。针对PAM4噪声敏感性，Kioxia采用PCIe 6.0标准中的均衡、纠错和预加重技术，减少串扰，支持紧凑设计，适应工业环境电磁干扰。

闪存性能优化

预取技术（Flash Prefetch Technology）：控制器预读顺序数据，降低读取延迟，适合AI大数据集流处理。

高速接口：控制器到闪存链接从2 Gbps提升至4 Gbps，采用低幅度信号和失真校正。

PCIe 6.0主机接口：8通道64 Gbps，确保无系统瓶颈，预留纠错开销空间。

这些创新依托Kioxia BiCS NAND专长和日本工厂扩建，打造高效、稳健模块，支持混合系统与HBM缓存数据，扩展内存池而无易失性风险。

性能指标

HBF原型性能指标均衡，经严格测试验证：

容量：5 TB，比HBM堆栈高8-16倍，适合AI模型和大缓存，优化NAND分层支持PB级系统。

吞吐量：64 GB/s，超PCIe 5.0 SSD（如Samsung 990 Pro ~14 GB/s）4倍，接近HBM2E单堆栈水平，每通道效率比PCIe 6.0 SSD（如Micron 9650 Pro）高约14%（8 GB/s vs. 7 GB/s）。

功耗：低于40瓦（W），GB/s每瓦效率优异，适合AI集群，优化低压操作和智能电源门控。

延迟：未明确公布，估计高性能NAND约20 μs，优化后可能降至10 μs，较HBM纳秒级高约100倍，但预取技术缓解AI训练、图分析等带宽受限场景的延迟影响。

测试确认模块优化顺序访问，较网络存储快2.3倍，适合流式处理。

竞争格局


原理

规格形态

优势

劣势

最新进展（2025年8月）

Kioxia HBF

菊链NAND，PAM4，PCIe 6.0，持久模块

类SSD模块，PCIe卡，适配数据中心服务器

5 TB，64 GB/s，低成本，持久性；线性扩展

延迟；NAND耐久性限制

原型成功，目标AI/MEC商用

SanDisk HBF

TSV堆叠NAND，GPU/HBM整合

互连器（interposer）堆叠，GPU直接整合

匹配HBM带宽，8-16倍容量（至512 GB/堆栈）；AI成本效益

单元磨损风险硬件报废；互连复杂

与SK hynix合作，2026下半年样品，16层堆栈用于边缘/企业，较Kioxia类SSD设计更接近HBM

Intel Optane (3D XPoint)

相变PCM，交叉点阵列

DIMM、U.2、M.2，服务器/存储兼容

~10 ns延迟，10^12次耐久；桥接DRAM-SSD

成本高昂，市场失败

2022年停产（5.59亿美元损失），2025年支持终止

HBM

TSV堆叠DRAM，宽I/O

堆栈模块，GPU专用

1.2 TB/s（HBM3E），纳秒延迟；GPU高效

容量低（24 GB/堆栈），成本高，易失性

HBM4于2025年4月标准化，NEO   X-HBM支持AI


应用与市场影响

智能工厂通过实时IoT处理优化预测性维护，自动驾驶利用持久性确保断电数据保存，医疗系统本地分析基因数据，符合隐私法规。数据中心中，HBF通过PCIe/CXL构建“近内存”架构，减少网络存储寻址时间，与GPU竞争吞吐量。专家称其克服DRAM-NAND权衡，功耗效率支持绿色技术，预计助力IoT、大数据及生成式AI增长。Kioxia工厂扩建抓住2028年闪存需求三倍增长机遇，重塑供应链。

社区反响

Reddit /r/hardware上，tux-lpi批评延迟未公布：“他们羞于提延迟数字”，估计20 μs限制实时应用。Sopel97反驳：“ML推理延迟不关键，带宽限制更重要”，强调64 GB/s对AI的适配。Helpdesk\_Guy称其“低成本Optane”，Jeep-Eep畅想“游戏也能大放异彩”，TechNerd42看好“80TB/1TB/s对数据库疯狂”。

Hacker News偏未来导向：“80TB/1TB/s？AI让硬件又有趣了”，“十年后这性能将近乎免费”。有人扩展用途：“不只GPU，数据库也适用”，但质疑命名：“文章称HBF不准确，SK hynix与SanDisk做GPU芯片组”。CXL整合被认为是“改变游戏规则”。

ComputerBase.de分析深入：CDLABSRadonP...赞“菊链芯片组设计独特”。但有批评：“HBF未改进延迟与耐久，相比相变或铁电存储逊色”，ETI1120警告SanDisk互连器HBF“单元磨损或致硬件报废”。MemGuru叹息：“为何Intel放弃Optane？这像折中。”。

X上帖子推广为主：@GameGPU\_com称“重新定义AI数据中心存储”，@Chris\_Mellor澄清“与SanDisk HBF不同”。@Hironobu\_Asano疑惑：“Kioxia HBF？SanDisk类HBM，Kioxia类SSD。”@TechBit\_JP赞“5TB 64GB/s对边缘AI震撼”，@SkepticTechie质疑“又一NAND噱头？”。

行业反馈：“定位为AI近内存存储，缩小流式数据差距”，“功耗效率对数据中心大胜”，“CXL可释放全部潜力”。

未来展望

Kioxia计划2026-2027年商用，乘AI热潮，2028年闪存需求三倍增长。CXL整合或使HBF成宏缓存（macro-cache），模拟CPU层级（L1/L2/L3 -> HBM -> HBF -> SSD）。写密集耐久、ECC延迟及混合负载性能需解决，高级纠错或NAND-DRAM混合可缓解。


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
