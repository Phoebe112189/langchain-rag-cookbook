---
eid: 5b683d9bb2d15102c5731abc279038d2673e2651
research_type: T3
priority: 7
is_stale: true
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
NVLink Fusion如何巩固NVIDIA在AI基础设施的主导地位？


在2025年台北Computex上，NVIDIA首席执行官黄仁勋揭晓了NVLink Fusion，一款重新定义AI基础设施的硅技术。这项技术被誉为“全球最先进的计算互连架构”，将NVIDIA专有的NVLink互连技术扩展至第三方CPU和定制加速器（ASIC），打破了NVLink此前主要局限于NVIDIA自有芯片的限制（早期与IBM的合作除外）。


NVLink Fusion不仅是技术突破，更是战略转型。黄仁勋称，计算领域正经历“结构性变革”，AI正融入每一计算平台，数据中心亟需重新架构。NVLink Fusion支持客户将NVIDIA的CPU或GPU替换为自有硬件，赋能模块化、定制化的AI数据中心。然而，NVIDIA依然牢牢掌控核心主导权。


技术解析

NVLink技术背景


NVLink于2016年随NVIDIA的Pascal架构首次亮相，专为GPU间或CPU至GPU的高速数据传输设计。其带宽比PCIe Gen5高出14倍，延迟更低，并支持缓存一致性互连。此后，NVIDIA通过NVLink交换机持续增强其性能，实现了如NVL72（72个GPU）这样的大规模机架架构集群。NVLink是NVIDIA的核心竞争力，AMD和Broadcom等竞争对手难以企及。此前，NVLink主要服务于NVIDIA自有芯片，IBM是罕见的外部合作案例。

NVLink Fusion技术组成

NVLink Fusion整合了两种关键技术：


1\. NVLink C2C（芯片间互连）

这是短距离互连技术，专为印刷电路板（PCB）上的芯片间通信设计，类似于C2M或VSR类型的以太网SerDes。其特点是低功耗、占用芯片面积小，适用于CPU与GPU间无显著信号反射的场景。

NVIDIA现已将NVLink C2C作为IP模块开放许可，第三方厂商如富士通和高通可借此将自有CPU与NVIDIA GPU互连，实现对GB200或GB300架构中NVIDIA Grace CPU的替代。Synopsys和Cadence提供IP模块和设计服务，助力合作伙伴开发支持NVLink C2C的芯片。

值得一提的是，NVIDIA早在2022年GTC上便启动了C2C许可计划，而NVLink Fusion是其全新升级的品牌延续。截至2025年5月，尚未有公开的第三方芯片采用NVLink C2C，原因在于芯片设计周期较长，首批产品或已在早期计划中。


2\. NVLink 5

这是面向机架级连接的长距离互连技术，类似于KR类型的以太网SerDes，适用于跨线缆和背板的复杂场景。它需要强大的数字信号处理（DSP）来校正信号反射，因此芯片面积更大、功耗更高。

NVIDIA对NVLink 5采取严格的专有控制，不开放IP许可，而是提供一款融合芯片（fusion chiplet），该芯片一端集成NVLink C2C，另一端支持NVLink 5，功能类似非对称中继器。这一芯片使第三方GPU或ASIC能够接入NVIDIA的高速互连网络，与Grace CPU协同工作，赋能定制AI加速器的机架级扩展——这是此前无法实现的功能。

NVIDIA未公开融合芯片的规格，如尺寸、功耗或NVLink通道数量，也未明确其与加速器的连接方式（是否基于NVLink C2C）。这一创新芯片是NVLink Fusion的核心亮点，但也体现了NVIDIA对技术的严密掌控。

性能指标

NVLink Fusion在GB200 NVL72和GB300 NVL72等高密度计算机架中，为每块GPU提供高达1.8 TB/s的双向带宽，比PCIe Gen5快14倍。黄仁勋在Computex上宣称，单条NVLink骨干网络可实现130 TB/s的理论吞吐量，超越“整个互联网的流量”。这一数据基于5000根同轴线缆的全互连网络，但实际吞吐量受协议开销和竞争影响，低于理论值。全球互联网流量平均约为100-200 TB/s，因此部分人士认为黄仁勋的说法略显夸张，但技术实力仍令人叹服。

NVIDIA的专有NVLink PHY（物理层，负责原始比特传输）是其优势所在。相较于需适配极端温度范围（-40°C至+125°C）的标准以太网PHY，NVIDIA的PHY针对数据中心典型温度（20-90°C）优化性能。结合业界领先的200Gbps SerDes技术（仅Broadcom可媲美），NVIDIA在互连性能上遥遥领先。

关键限制

NVLink Fusion采用“非此即彼”的设计：

*   系统厂商可选择集成第三方CPU或第三方GPU/加速器，但不可在同一节点同时使用两者。例如，搭配富士通或高通CPU与第三方ASIC（使用融合芯片）的配置不受支持，因为NVLink C2C的传输距离无法覆盖节点外的连接，NVIDIA也不会为此提供融合芯片。

*   这一限制并非技术障碍，而是NVIDIA的许可策略，确保每个节点必须包含NVIDIA芯片（GPU或CPU），从而维持生态控制。NVIDIA的商业逻辑清晰：作为芯片供应商，他们无意完全退出任何配置。


软件支持

NVLink Fusion依托NVIDIA Mission Control，一款统一的操作与编排软件平台，专为AI数据中心设计。它自动化部署配置、验证基础设施并编排关键任务负载，显著缩短市场化时间。

支持的配置


支持的配置包括：

*   第三方CPU（如富士通、高通）通过NVLink C2C与NVIDIA GPU互连，替代GB200/GB300中的Grace CPU。

*   第三方ASIC或GPU通过集成NVLink 5融合芯片与NVIDIA Grace CPU连接，实现机架级扩展。

*   不支持的配置：同时使用第三方CPU和第三方ASIC（含融合芯片）。NVIDIA明确拒绝为此提供融合芯片，原因在于NVLink C2C的短距离限制及许可政策。这一限制被视为NVIDIA确保芯片核心地位的战略选择。


合作伙伴生态

NVLink Fusion通过广泛的合作生态，赋能伙伴构建NVIDIA所谓的“半定制AI基础设施”或“AI工厂”。以下是主要参与者：

CPU合作伙伴

1\. 富士通（Fujitsu）


富士通正开发FUJITSU-MONAKA，一款基于2纳米工艺、Armv9架构的CPU，强调极致能效。其定制ARM核心性能超越NVIDIA的Grace CPU，通过NVLink C2C与NVIDIA GPU无缝互连，目标是打造可扩展、自主且可持续的AI系统。富士通表示，这将推动“世界领先的计算技术”发展。分析认为，NVLink Fusion为富士通带来巨大机遇，迅速进入高利润市场。

2\. 高通（Qualcomm）

高通重返数据中心市场，推出一款专为NVLink Fusion设计的未命名定制CPU，聚焦高性能、低功耗推理应用。该CPU与NVIDIA的机架级架构集成，助力AI创新。高通首席执行官Cristiano Amon对此充满信心，称其为“极具颠覆性的CPU”，并看好增长潜力。尽管传闻高通与NVIDIA关系微妙，高通仍通过NVLink Fusion获得高利润市场的入场券，并与沙特阿拉伯的HUMAIN合作开发数据中心解决方案。

芯片与加速器合作伙伴

联发科（MediaTek）：将与NVIDIA的汽车领域合作扩展至AI，开发支持NVLink Fusion融合芯片的可扩展、高效加速器。

Marvell：致力于重塑AI工厂集成，提供高带宽、高可靠性的先进AI基础设施解决方案。

Alchip Technologies：通过设计与制造生态（包括先进工艺与封装）推广NVLink Fusion，加速下一代AI模型的训练与部署。

Astera Labs：提供低延迟、高带宽的定制连接解决方案，支持原生内存语义，缩短超大规模客户的市场化时间。

据分析，Alchip、Marvell和Astera Labs在开发自有200G SerDes技术时遇到瓶颈。Astera Labs曾因Synopsys、Cadence及Alphawave的SerDes性能不足而转用Synopsys的SerDes。通过采用NVIDIA的优越PHY，这些伙伴可能暂停自有SerDes开发，但换取了进入NVIDIA生态的巨大回报。

技术与EDA合作伙伴


Synopsys与Cadence：提供IP模块、设计服务及工具，助力开发支持NVLink Fusion的硬件。Cadence提供全面的IP组合，包括芯片基础设施和关键IP；Synopsys强调其AI芯片设计解决方案和标准接口IP是“关键赋能者”。NVIDIA的200G PHY可能削减两者的IP市场份额，但其核心EDA业务未受影响。

合作伙伴的战略收益

NVLink Fusion为伙伴提供了进入NVIDIA主导的AI生态的快速通道。富士通和高通等CPU厂商可接入高性能NVLink网络，触达高利润市场。加速器伙伴则能基于NVIDIA的系统与网络平台扩展定制芯片，促进创新与市场开拓。尽管NVIDIA通过强制芯片要求维持控制，这一合作仍为伙伴带来显著战略优势。

战略意图与市场影响

NVIDIA的目标

NVIDIA通过NVLink Fusion实现多重战略目标：

*   赋能定制AI基础设施：满足超大规模客户与企业的多样化计算需求，超越单一解决方案的局限。

*   标准化异构数据中心：帮助客户在NVIDIA机架架构上整合不同芯片，加速部署。

*   提升GPU需求：通过支持第三方CPU，NVIDIA GPU可适配更广泛的基础设施，开拓新市场。

*   对抗竞争标准：针对UALink（英特尔、AMD等支持）和CXL，NVLink Fusion提供高性能的替代方案，抢占市场先机。


“开放但掌控”的模式

NVIDIA将NVLink Fusion宣传为“开放平台”。黄仁勋表示，它“为伙伴开放NVIDIA的AI平台与丰富生态，助力构建专用AI基础设施”。然而，实际操作中，节点必须包含NVIDIA芯片，关键的NVLink 5 PHY技术仅通过专有融合芯片提供，第三方CPU与GPU的组合配置也被禁止。这种模式被形容为“开放但掌控”或“足够开放以吸引伙伴，足够封闭以保持依赖”，确保NVIDIA在生态中的核心地位。

竞争策略


NVLink Fusion是对UALink和CXL的直接回应。有分析师称黄仁勋以“超乎寻常的战略”扼杀了UALink，凭借NVIDIA“完全优越”的200G PHY技术。相比UALink依赖的IEEE 802.3dj以太网PHY，NVIDIA的SerDes在数据中心环境下性能更优，而Broadcom（另一家200G PHY强企）未参与UALink加剧了其劣势。英特尔、AMD和Broadcom未出现在NVLink Fusion的首批伙伴名单中，凸显竞争态势。一则戏谑评论称，UALink的“L”代表“失败者”（LOSER）。

商业影响

*   优势：通过兼容第三方CPU与加速器，NVIDIA GPU需求激增，市场渗透力增强，竞争力对抗新架构与互连标准提升。

*   风险：Grace CPU需求可能下降，但分析人士认为，GPU收入远超CPU，战略收益远大于损失。

*   客户收益：超大规模客户可构建半定制AI基础设施，标准化异构数据中心，加速部署并通过伙伴协作推动创新。


更广的背景

NVLink Fusion是2025年Computex的焦点，体现了NVIDIA主导全球AI基础设施的雄心。他们推动“AI工厂”建设，与富士康合作在中国台湾打造AI超级计算机，建立新总部，并发布Grace Blackwell（GB300）、DGX Cloud Lepton和DGX Spark等更新。台湾作为焦点，结合台积电（TSMC）和芯片出口地缘政治动态，凸显NVIDIA在去中心化AI创新中的角色。

市场反响

积极评价

投资者与技术爱好者对NVLink Fusion赞誉有加，称其为“重塑AI ASIC市场的惊人战略”。一些人视其为对竞争对手的“终极一击”，显著扩展NVIDIA的市场影响力。每GPU 1.8 TB/s的带宽被认为是万亿参数AI模型及未来AGI任务的关键。富士通和高通等伙伴受益匪浅，迅速进入高利润市场，依托NVIDIA生态无需从零构建。


质疑与批评

并非所有人都买账。批评者质疑“开放”标签的真实性，指出NVIDIA强制芯片要求和许可限制，第三方CPU与GPU的组合完全不可行。这种模式被视为“权力游戏”，确保NVIDIA始终是AI基础设施核心。黄仁勋宣称NVLink骨干网络超越互联网流量的130 TB/s引发争议，因其为理论峰值，实际受协议开销与竞争制约。全球互联网流量约100-200 TB/s，使部分人认为这是“高管惯用的夸大其词”。

其他担忧包括1.8 TB/s带宽的功耗、与UALink或CXL的延迟对比，以及NVIDIA数据中心GPU主导地位可能引发的反垄断问题。一位评论者甚至直斥NVLink Fusion为“无稽之谈”，反映市场观点的两极化。

技术讨论

技术社区聚焦于PHY技术。 NVIDIA的200G SerDes远超UALink的IEEE 802.3dj以太网PHY，因其针对数据中心优化（20-90°C vs. -40°C至+125°C）。这一PHY优势被视为NVLink Fusion压制UALink的技术基础。然而，功耗效率与延迟对比数据匮乏，实际性能评估尚待更多实测。由于发布不久且面向企业，尚未见全面的对比分析。英特尔、AMD和Broadcom的缺席进一步凸显与UALink的竞争。

发布状态

NVLink Fusion现已可用。联发科、Marvell、Alchip Technologies、Astera Labs、Synopsys和Cadence等伙伴正积极提供芯片设计服务与解决方案，开发相关芯片与产品。

总结

2025年Computex发布的NVLink Fusion是AI数据中心领域的技术与战略里程碑。其1.8 TB/s带宽（比PCIe Gen5快14倍）为万亿参数AI模型与未来AGI任务奠定基础。通过支持第三方CPU与加速器，NVIDIA扩展了NVLink生态，但通过专有融合芯片与许可限制保持掌控。这一“开放但掌控”的模式对抗UALink和CXL，联合富士通、高通、联发科等伙伴，巩固NVIDIA的生态主导地位。

NVLink Fusion的成功取决于伙伴采纳与超大规模客户的接受度，功耗、延迟及开放程度的争议仍将影响其市场表现。无论如何，NVLink Fusion不仅是技术产品，更是NVIDIA重塑AI基础设施未来的战略宣言。

\----------

参考资料：

*   Irrational Analysis. (2025, May 22). NVLink Fusion: Jensen Murders UALink with Galaxy-Brain Strategy. Irrational Analysis. https://irrationalanalysis.substack.com/p/nvlink-fusion-jensen-murders-ualink

*   Smith, R. (2025, May 19). NVIDIA announces NVLink Fusion: Bringing NVLink to third-party CPUs and accelerators. ServeTheHome. https://www.servethehome.com/nvidia-announces-nvlink-fusion-bringing-nvlink-to-third-party-cpus-and-accelerators/

*   PC Watch編集部. (2025, May 20). 富士通とQualcommがNVIDIA「NVLink Fusion」対応CPUを開発へ. PC Watch. https://pc.watch.impress.co.jp/docs/news/event/2015083.html

*   Livingstone, C. (2025, June 2). Nvidia’s Jen-Hsun Huang boasts that one spine of its new NVLink Fusion tech can move more traffic than the entire internet. PC Gamer. https://www.pcgamer.com/hardware/nvidias-jen-hsun-huang-boasts-that-one-spine-of-its-new-nvlink-fusion-tech-can-move-more-traffic-than-the-entire-internet/

*   Maruccia, A. (2025, May 20). Nvidia NVLink Fusion delivers 14x more bandwidth than PCIe Gen5 for AI data centers. TechSpot. https://www.techspot.com/news/107981-nvidia-nvlink-fusion-delivers-14x-more-bandwidth-than.html

*   Paliwal, N. (2025, May 18). Synopsys Interconnect IPs enabling scalable compute clusters. Synopsys. https://www.synopsys.com/blogs/chip-design/interconnect-ip-scalable-compute-clusters.html


\---【本文完】\---

近期受欢迎的文章：

1.  [Sequoia AI Ascent 2025：AI的万亿美元机遇（概要）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247504000&idx=1&sn=5a5fd07eb95473baef2515043c139bf4&scene=21#wechat_redirect)

2.  [释放CXL潜力：革新服务器内存与性能（SNIA网络研讨会）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503615&idx=1&sn=ad9ef0707bb9c8ae0b3ffa438a4be887&scene=21#wechat_redirect)

3.  [LLM KV Cache卸载：加速机制与存储优化](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503490&idx=1&sn=195a2ba1f6f8562c86c68041e1d47470&scene=21#wechat_redirect)

4.  [《AI超级计算机发展趋势》报告](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503635&idx=1&sn=8a3637874eb926d5c03d183613af798a&scene=21#wechat_redirect)

5.  [FAST'25 论文集总结（Machine Learning）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503348&idx=1&sn=66498c9e6c4c9283612d4e3132e19582&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
