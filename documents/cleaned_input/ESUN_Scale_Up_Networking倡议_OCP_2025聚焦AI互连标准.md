---
eid: 6a8e9776d6887040baa01321f36d29522c749498
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
ESUN Scale-Up Networking倡议：OCP 2025聚焦AI互连标准


当前，计算领域正处于创新范式转型期，正在将重点从超大规模计算基础设施，转移到满足前沿规模需求的云原生AI基础设施。这一转变对电源、冷却、安全和网络等方面提出了根本性变革要求，促使主要行业参与者积极采纳开放协作和技术标准化。OCP全球峰会2025以“引领AI未来”为主题，已成为界定下一代具备韧性、可扩展性及可持续性的AI超算基础设施的关键平台。


Scale-Up Networking的界定：ESUN项目启动

大型语言模型（LLM）的爆炸性增长，使Scale-Up Networking成为关注焦点。Scale-Up Networking专用于单个机器或紧密耦合集群内部加速器（XPU或GPU）之间的互连，它要求超高带宽和极低延迟，以确保同步数据传输。

为应对这一挑战，开放计算项目（OCP）基金会宣布成立用于 Scale-Up Networking 的以太网（ESUN: Ethernet for Scale-Up Networking）工作组。ESUN作为一个开放技术平台，旨在借鉴并优化成熟的以太网生态系统，从而应对现代AI系统在Scale-Up 层面对独特高性能的严苛要求。

此项倡议的首批成员涵盖了多家超大规模运营商和核心硬件供应商：AMD、Arista、ARM、Broadcom、Cisco、HPE Networking、Marvell、Meta、Microsoft、NVIDIA、OpenAI和Oracle。这一协同行动体现了业界的广泛共识，旨在将以太网奠定为 Scale-Up AI基础设施的基石。

ESUN的焦点与范围

ESUN的核心技术焦点在于Scale-Up系统的网络功能，具体涵盖：

*   定义并优化L2/L3以太网帧和交换机制。

*   制定协议报头和错误处理机制的标准。

*   确保鲁棒性、无损性及容错性的单跳和多跳拓扑结构。


尤为关键的是，ESUN仅聚焦于开放、基于标准的以太网交换和帧格式，并明确排除了主机侧协议栈、非以太网协议、应用层解决方案及专有技术方案。该工作组的目标是与外部标准化组织（例如超以太网联盟（UEC）和IEEE 802.3以太网标准委员会）保持技术同步。

ESUN是对现有SUE传输（SUE-T）工作组的有效补充。后者主要负责处理XPU端点的核心功能，例如工作负载划分、内存排序和负载均衡。Broadcom曾贡献SUE 1.0版规范，据称已从UALink联盟董事会退出，转而致力于加入ESUN倡议。

Microsoft（Azure）：为尖端AI重新定义基础设施

微软通过其Azure硬件与基础设施部门，正在推进全栈优化，范围涵盖质量、速度和系统韧性，以支撑尖端AI工作负载。Azure的投入体现在其大规模容量扩张上：新增超过2吉瓦 (GW)的功率容量，并启用了全球最高性能AI数据中心。Azure提供的服务包括专用的AI产品组合，例如Azure AI Foundry、Azure OpenAI Foundry模型、Azure AI内容安全和Azure机器学习。

微软对OCP的贡献涵盖关键基础设施领域：

1.  电源分配与稳定：微软正在应对超大规模数据中心中空前的功率密度挑战。基于Mt. Diablo解耦电源架构，他们正积极部署固态变压器（SST: Solid State Transformer），以实现供电链路的精简化。此外，微软正与OpenAI和NVIDIA合作，主导一项电源稳定性倡议。其已发布的论文表明，全栈创新能将瞬时功率过冲降低40%，有效规避运营风险。他们已在OCP全球峰会2025上发起成立了一个专门的电源稳定工作组，旨在推动行业开放协作。

2.  冷却创新：为顺应不断演进的需求，微软正持续重构其冷却基础设施。微软向OCP贡献了下一代热交换单元（HXU: Heat Exchanger Unit）。这是一种模块化设计，能够使现有风冷数据中心实现液冷部署，从而支撑高性能AI系统，性能可提升至现有模型的2倍，并保持超过99.9%的冷却服务可用性。他们也在探索设施级水冷和芯片级冷却创新，例如微流体技术。

3.  网络与集群韧性：微软正在积极探索网络优化方案，包括采用Scale-Up、横向扩展（Scale-Out）以及广域网（WAN）解决方案。他们对OCP网络项目下ESUN工作组的启动表示热烈支持。此外，微软正推动OCP实现集群运营韧性的标准化，并与AMD、Arm、Google、Intel、Meta和NVIDIA等公司合作，以简化系统部署、统一固件管理并增强诊断/RAS能力。

4.  安全与可持续性：微软引入了新的安全协议，包括将开源硅信任根（Silicon Root of Trust）项目Caliptra升级至2.1版本，并将其功能扩展为一个完整的安全子系统。他们还为Caliptra新增了Adams Bridge 2.0模块，以支持抗量子加密算法。在可持续发展方面，微软正与AWS、Google、Meta等合作，通过产品类别规则（PCR: Product Category Rules）倡议实现碳排放测量方法的标准化。他们还在推动废热回收（WHR: Waste Heat Recovery）解决方案、开发经济建模工具，并创建大规模生命周期评估（LCA: Life Cycle Assessment）的开放方法论。


Meta：开放硬件、网络解构与ESUN领导力

作为OCP的联合创始成员，Meta将开放硬件视为驱动创新的关键催化剂，它能将传统数据中心技术解构为更灵活、更高效的核心模块。Meta公布了其先进的网络操作系统FBOSS (Fabric-Based Operating System)，并基于OCP-SAI标准引入了新的硬件平台。

Meta在峰会上宣布了多项数据中心网络建设的重要进展：

1.  网络架构（Fabric）：Meta已将解耦调度架构（DSF: Decoupled Scheduling Fabric）升级为双层架构，支持无阻塞网络，可在单栋数据中心建筑内互连多达18,432个XPU。同时，Meta设计了非调度架构（NSF: Non-Scheduling Fabric），它基于浅缓冲区OCP以太网交换机，旨在提供低往返时延、自适应路由能力，并作为Prometheus（注：Meta公司内部正在开发的吉瓦级AI超级计算集群项目）等吉瓦级 (GW) AI集群的基础构建模块。

2.  新硬件平台：Meta推出了Minipack3N，这是一款基于NVIDIA Spectrum-4交换ASIC的51.2 Tbps以太网交换机，其系统设计与Minipack3和Cisco 8501 OCP交换机保持一致。

3.  光通信技术：Meta丰富了其光通信产品组合，发布了2x400G FR4 LITE（500米）光学模块，旨在为数据中心内部的大多数应用场景优化并降低成本。他们还引入了用于AI主机侧网卡（NIC）连接的400G DR4 OSFP-RHS光学模块，并以交换机侧的2x400G DR4 OSFP光学模块作为配套。

4.  ESUN承诺：Meta是ESUN的创始参与者。其贡献包括在定义AI集群ESUN要求方面的技术领导力，确保互操作性，并分享从自身数据中心部署高级以太网网络架构中学到的经验教训。


Cisco与Arista：将以太网作为决定性因素加以倡导

Cisco自豪地成为ESUN协作的初始成员。Cisco将Scale-Up视为实现AI计算节点间超高带宽通信的核心驱动要素。Cisco的参与凸显其对开放、互操作和高性能AI网络规模化部署的承诺，相信以太网提供了必要的基础。

Cisco近期发布了51.2T Cisco 8223路由器P200，这是一种深缓冲路由芯片，专为支持横跨多个数据中心、拥有数十万GPU的AI集群而设计。在ESUN工作组中，Cisco的初期重点任务包括：推动XPU网络接口与基于Silicon One的以太网交换机之间的互操作性，并制定高效的L2/L3报头标准，以实现无损、低延迟的 Scale-Up 互连。

Arista认为，业界需要一种超高速、低延迟的互连网络架构（Fabric），它能使AI处理单元作为一个统一的计算系统运行，同时保有基于开放标准解决方案的全部优势。Arista坚信以太网将是 Scale-Up Networking 领域持久的赢家和决定性因素（Equalizer）。Arista的观点强调，ESUN旨在通过模块化框架来支持任何上层传输协议（如SUE-T），充分利用已定义的以太网报头、开放式以太网数据链路层以及无处不在的以太网物理层（PHY）。这种框架既能促进创新，又能避免技术碎片化。


AI生态系统与开放数据中心愿景

ESUN的启动标志着行业向以太网解决方案的重大战略转向，此前该市场领域一直由InfiniBand等专有互连技术所主导。聚焦以太网的决定，旨在利用其成熟的软硬件生态系统，加速技术采纳、降低整体成本，并提升大规模GPU集群互连的互操作性。

OCP正在扩大其影响力，吸纳了AMD、ARM和NVIDIA的代表进入董事会，以进一步打通从芯片到数据中心的开放式生态系统。OCP的未来战略重心将是“开放数据中心战略倡议”。这一战略扩展包括与SNIA（存储网络行业协会）等组织建立联盟，以统一AI集群的存储架构；并与ASHRAE合作，共同制定数据中心冷却和可持续性的相关标准。此外，OCP正式发布了数据中心碳排放和设备碳足迹的报告框架，该框架由Google、Meta、Microsoft和Schneider Electric等主要的超大规模服务提供商合作开发。

OCP全球峰会2025所揭示的协作成果，展示了应对前沿AI基础设施的空前规模和复杂性的共同策略，确保开放标准和互操作性始终居于全球创新的核心地位。

\----------

参考资料：

*   Open Compute Project Foundation. (2025, October 13). Introducing ESUN: Advancing Ethernet for scale-up AI infrastructure at OCP. https://www.opencompute.org/blog/introducing-esun-advancing-ethernet-for-scale-up-ai-infrastructure-at-ocp

*   Borkar, R., & Dighe, S. (2025, October 13). Accelerating open-source infrastructure development for frontier AI at scale. Microsoft Azure. https://azure.microsoft.com/en-us/blog/accelerating-open-source-infrastructure-development-for-frontier-ai-at-scale/

*   Bagga, J., Fang, T., Sunkad, R., Puri, R., Moeller, O., Wu, L., Vijayanath, V., Vasudevan, V., & Jani, D. (2025, October 13). OCP Summit 2025: The open future of networking hardware for AI. Meta AI. https://engineering.fb.com/2025/10/13/data-infrastructure/ocp-summit-2025-the-open-future-of-networking-hardware-for-ai/

*   Lund, M. (2025, October 13). Cisco joins forces with OCP in the Ethernet for Scale-Up Networking (ESUN) collaboration. Cisco Blogs. https://blogs.cisco.com/news/cisco-joins-forces-with-ocp-in-the-ethernet-for-scale-up-networking-esun-collaboration

*   Ullal, J. (2025, October 13). The sun rises on scale-up Ethernet. Arista Blogs. https://blogs.arista.com/blog/the-sun-rises-on-scale-up-ethernet


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
