---
eid: d5adf14183835f0c4c1aa33a4b57c1f39710224f
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
释放CXL潜力：革新服务器内存与性能（SNIA网络研讨会）


主要内容

1\. CXL核心技术特性

*   Compute Express Link（CXL）是一种基于PCIe物理层的高速互连标准，通过定制协议实现内存扩展、池化和处理器间缓存一致性通信，针对数据中心和HPC场景优化。

*   CXL 3.x（3.0/3.1/3.2）的关键技术进展：


*   协议与物理层优化：


*   基于PCIe 6.0，CXL 3.x将比特率翻倍，保持低延迟，支持大规模内存网络扩展。


*   提供单节点内硬件强制缓存一致性，支持Load/Store语义，确保低延迟与高带宽平衡。


*   引入全局持久性刷新（GPF），支持持久性内存的可靠数据管理。


*   内存层级与分级管理：


*   CXL新增内存层级，包括服务器内CXL内存（DDR4/5，延迟170–210ns）和跨机架内存网络池（延迟270–510ns，容量更大）。


*   CXL热范围监控单元（CHMU）（CXL 3.2）通过将页面访问跟踪卸载至内存设备，支持通用的OS级内存分级管理。CHMU动态迁移高频访问页面至低延迟内存，适配直连或池化拓扑，降低软件开销。


*   内存网络与交换机支持：


*   CXL交换机支持多上行（连接CPU）和多下行（连接设备）端口，构建可扩展的内存网络。CXL 3.x通过交换机层次结构实现跨机架动态内存分配，支持可组合计算。


*   支持内存共享（Memory Sharing）和池化（Memory Pooling），通过后失效机制优化多节点资源分配。


*   异构内存与持久性支持：


*   CXL抽象化内存类型（DDR、HBM、MRAM等），降低处理器对特定接口依赖，支持持久性内存（如NAND），适配读写时间差异。


2\. 性能与应用场景

*   CXL通过扩展内存容量和带宽显著提升性能，特别适用于内存密集型负载。

*   关键性能数据和应用场景：


*   延迟与带宽：


*   直连CXL内存模块延迟170–210ns（DDR为100ns），内存网络池化延迟270–510ns，仍远低于SSD。


*   16通道PCIe Gen 5 CXL设备提供50–64 GB/s带宽，等效于额外DDR5通道（51 GB/s），缓解CPU内存控制器排队延迟。


*   实测性能：


*   内存数据库（IMDB）：Micron/AMD测试（MS SQL + TPC-H）显示，CXL减少44–88% SSD分页I/O，提升23%性能。


*   机器学习：Apache Spark SVM测试表明，CXL扩展容量后，性能提升2.21倍，容量优势抵消略高延迟。


*   HPC：CloverLeaf测试将20%内存映射至CXL，增加33%带宽，性能提升17%。


*   LLM训练：NYCU研究展示，CXL支持CPU内存卸载，扩展内存后LLM训练性能无损，可支持更大模型和更多GPU。


*   目标应用：


*   IMDB（SAP HANA、Redis）：更大内存容量支持实时处理。


*   AI与大数据：支持大规模数据集和快速模型训练，通过无序I/O或CPU-GPU一致性优化数据传输。


*   HPC：适用于气候建模、基因组学等大数据任务。


*   金融建模：实时处理市场数据，提升高频交易效率。


3\. 安全特性

*   CXL 3.x强化安全性，满足云环境机密计算需求：


*   可信安全协议（TSP）：


*   支持CXL设备参与机密计算，兼容Intel TDX和AMD SEV-SNP，定义CPU-设备安全接口。


*   保护CXL内存中的专有模型参数，防止CSP或外部攻击访问，确保多租户隔离。


*   扩展PCIe的TDISP，适配CXL缓存一致性特性。


*   链路级加密：


*   保护内存网络池化或跨机架数据传输安全。


4\. 生态系统与行业动态

*   CXL生态系统逐步成熟，需软硬件协同推进：


*   硬件支持：


*   AMD、Intel CPU支持CXL，BIOS和OS支持增强，Supermicro等服务器及Micron、SMART Modular的CXL模块（E3形态、AIC）已上市。


*   CXL 1.1用于服务器内扩展，CXL 2.0支持机架内池化设备，连接4–5台服务器。


*   生态进展：


*   Type-3（内存扩展）为主流，Type-1（缓存）和Type-2（一致性加速器）采用较慢，存储和处理应用待下一波扩展。


*   GPU直接支持CXL可能性低，但系统内存扩展通过无序I/O或一致性优化AI数据传输。


*   行业反馈：


*   Meta重视池化和xPU内存网络，Google依赖VM优化减少孤立内存需求。


*   IBM/Georgia Tech研究显示，CXL在高访问场景下优于DDR。


*   SAP HANA有相关研究，但IMDB采用CXL尚未广泛公布。


*   实测案例：


*   Level1 Techs验证Supermicro服务器+CXL插件卡，延迟约300ns，带宽50 GB/s。


*   机架级池化设备即将商用。


5\. 标准与未来展望

*   CXL联盟（2019年成立）加速标准制定：


*   规范进展：


*   CXL 3.2（2024年12月）增强内存网络扩展、安全性和分级管理，下一版本开发中。


*   利用PCIe光学互连进展，支持光封装分离式计算。


*   未来方向：


*   跨机架共享：CXL 3.x实现机架间内存共享，提升可组合性。


*   光互连：基于PCIe光学接口，扩展内存网络距离。


*   市场预测：2027年CXL市场超10亿美元，2028年达34亿美元，增长受生态成熟度限制。


*   架构变革：推动内存分离、处理器阵列和内存网络，支持异构内存，简化处理器设计。


*   活动：


*   CXLDevCon（2025年4月）、FMS（2025年8月）、AI Infra Summit（2025年9月）、SC'25（2025年11月）展示技术进展。


*   SNIA提供CXL.mem编程工作坊。


CXL令人振奋，但其未来方向如何？

Jim Handy，Objective Analysis


CXL对不同用户具有不同意义，提供了广泛的功能。以下是其关键应用：

保持缓存一致性（Coherency）CXL发布之初，与其它竞争性互连技术一同强调缓存一致性。这一功能至关重要，可确保CPU、GPU和xPUs等处理器与共享内存资源无缝协作。

解决闲置内存（Stranded Memory）问题为满足峰值应用需求的服务器通常配置最大内存容量，导致未使用的DRAM成为闲置资源，造成成本浪费。CXL通过内存池化（Memory Pooling）技术，动态分配内存至多个服务器，减少浪费。

扩展内存容量传统系统受内存通道电容负载限制，内存扩展能力有限。CXL支持几乎无限的内存附加，突破这一瓶颈。

提升内存带宽CXL通过有效增加内存通道，显著提升带宽，相较于标准DDR连接内存更适合高吞吐量应用。

支持持久性内存（Persistent Memory）CXL的开发与英特尔Optane持久性内存同步进行。尽管Optane已停产，CXL仍包含支持持久性内存和存储级内存（SCM）的机制，以适应其独特的读写特性。这对未来持久性内存的经济性落地至关重要。

内存无关性（Memory Agnosticism）CXL可与多种内存类型对接，包括DDR、HBM甚至NAND闪存（尽管后者成本效益较低）。这种灵活性使处理器无需管理内存刷新等细节，让设计者专注于提升处理器性能。

处理器间通信CXL（特别是CXL 3.0）支持处理器间（例如CPU到GPU）的高速数据传输，并通过内存网络（Memory Fabrics）实现大规模处理器阵列的高效通信与内存池化资源访问。

CXL接口

CXL利用PCIe物理层（Physical Layer），受益于其高速设计和扩展潜力。与PCIe不同，CXL采用定制协议，支持分离式内存（Disaggregated Memory）、内存池化（Memory Pooling）以及内存网络（Memory Fabrics）的交换机功能。该协议还支持处理器间通信的缓存一致性共享内存（Coherent Shared Memory），并适配持久性内存（Persistent Memory）的非对称读写时间需求，区别于DDR的对称性要求。

CXL设备架构

CXL DRAM设备与SSD架构相似。SSD通常包括PCIe接口、控制器和多个NAND闪存通道。类似地，CXL内存设备采用PCIe物理层与CXL协议，包含控制器和DRAM芯片。例如，SMART Modular Technologies的CXL内存模块（例如E3.S CMM）与SSD布局相似，由控制器管理DRAM芯片。主要区别在于DRAM接口速度更快，但架构相似性简化了制造流程。

CXL的当前观点

业界对CXL的主要用例尚未达成共识。例如：

*   Meta强调内存池化以解决闲置内存问题。

*   Google认为池化不重要，其专有软件通过优化虚拟机分配最大限度减少闲置资源。

*   IBM与佐治亚理工学院的一篇论文指出，DDR通道的排队延迟会阻碍高频内存访问，CXL尽管延迟较高，但仍是更快替代方案。这对需要大容量内存的AI系统尤为重要，CXL支持大规模内存附加。GPU和TPU因其HBM或高带宽需求，受益于CXL的长距离、高带宽传输设计，而非短随机访问。超大规模数据中心（Hyperscalers）重视CXL通过网状网络（Mesh Networks）连接处理器的能力，提升系统灵活性。


市场预测

我们预测CXL市场起步较慢，预计2027年收入突破10亿美元，至2028年达到34亿美元。长期来看，CXL将带来重大变革：

*   分离式内存：内存成为可共享的池化资源，与虚拟化处理器和可组合存储相辅相成。

*   处理器阵列与网状网络：CXL将支持可扩展的互连系统。

*   内存无关性：系统将支持多种内存类型（例如DDR5、DDR6、MRAM、Resistive RAM），无需特定处理器接口。


权衡

CXL提升内存带宽但引入延迟。Mahesh Natu将讨论CXL热范围监控单元（CXL Hot-Range Monitoring Unit，CHMU），该单元帮助识别可容忍高延迟以换取高带宽的软件区域，以及需要低延迟的区域。这种平衡对性能优化至关重要。


CXL的益处、实现与生态系统

Torry Steed，SMART Modular Technologies


本次演讲聚焦CXL当前的实际应用：其使用方式、市场上的设备以及行业取得的实际成果。

CXL的主要益处

CXL提供三大核心优势：

*   提升每CPU内存容量传统系统受限于每个内存通道的DIMM数量（因负载限制）和CPU支持的通道数（因引脚限制）。CXL通过串行PCIe接口，使外部CXL.mem设备直接连接至CPU，相当于增加DIMM插槽。这种简单而强大的方式显著扩展了特定应用的内存容量。

*   降低内存成本高密度DRAM模块（例如128GB或256GB DIMM，采用3DS或硅通孔技术（Through-Silicon Via））因制造复杂性具有价格溢价。CXL指出使用更经济的低密度DIMM实现相同或更大容量，降低每Gigabit平均售价（Average Selling Price，ASP）。这种灵活性使用户可优先考虑容量或成本节约。

*   性能提升尽管CXL引入控制器和轻微延迟（如Mahesh在内存层次讨论中所述），它仍能提升性能。CPU核心数增长快于内存控制器，导致高负载下排队延迟增加。CXL通过PCIe提供额外内存访问路径，减少排队并提升有效带宽。以下将通过实际案例说明。


受益于CXL的应用

多项工作负载利用CXL的优势：

*   内存数据库（In-Memory Databases）：更大内存容量使整个数据库驻留于DRAM，避免慢速存储访问，显著提升性能。

*   高性能计算（High-Performance Computing，HPC）：物理模拟或生物技术研究（如基因分析）涉及海量数据集，CXL的内存扩展保持数据可访问性，提高效率。

*   人工智能（AI）：尽管GPU处理大部分AI任务，从DRAM提供数据远快于存储。CXL的容量扩展支持此需求，CXL 3.0进一步实现分离式内存（Disaggregated Memory），优化AI工作负载。

*   金融科技（FinTech）：实时数据处理（如股市、天气或灾难数据）受益于CXL的高带宽和容量，提升交易模型效率。


CXL当前部署

CXL现已可投入使用：

*   CXL 1.1：支持直接连接的CXL内存扩展设备（例如E3.S CMM或AIC形式），提升服务器内存容量和带宽。这些设备已可现货购买。

*   CXL 2.0：引入一级内存池化交换（Switching）。目前少数CXL交换机支持内存池化设备，可连接机架内4–5台服务器，共享内存资源。

*   CXL 3.x（3.0、3.1、3.2）：如Mahesh所述，这些版本支持PCIe Gen 6以提升带宽，并实现完全分离式内存池（Disaggregated Memory Pools）及动态共享。尽管面向未来，但以当前技术为基础。


可用硬件

*   服务器内扩展：服务器支持CXL内存，采用E3.S CMM或AIC形式。AIC类似GPU卡，使设计用于GPU扩展的系统可承载CXL内存，为内存数据库或HPC提供超大内存配置。

*   机架级池化：使用CXL交换机的内存池化设备正在兴起，允许多台服务器在机架内共享内存。


性能洞察

延迟：

*   直接连接的DDR5 DIMM具有约100纳秒（ns）的往返延迟。

*   直接连接的CXL.mem模块（无交换机）因序列化/反序列化增加开销，延迟约100–200纳秒。

*   机架级CXL带交换机延迟增至约300–500纳秒，形成CXL内存内的微层级，仍比SSD访问快数个数量级。

*   实际测试（例如CPU服务器上的CXL AIC）显示延迟约200–300纳秒，符合理论预期。


带宽：

*   DDR5-6400 DIMM每通道提供约51GB/s带宽。

*   16通道CXL.mem设备（PCIe Gen 5）理论上提供64GB/s，实际测试（使用英特尔内存延迟检查器）达约50GB/s，相当于增加一个内存通道。


实际成果

Micron与AMD白皮书：测试CXL在三类应用的性能：

*   内存数据库：内存容量翻倍减少存储分页，性能提升23%。

*   机器学习：尽管CXL延迟较高，增加的容量显著提升性能，容量是主导因素。

*   HPC：带宽敏感工作负载将大部分数据映射至DRAM，部分使用CXL增加带宽，性能提升17%。


国立阳明交通大学研究：比较有无CXL的大型语言模型训练。CXL将数据卸载至CPU附加内存，保持性能，同时支持更大任务和更多GPU，因内存容量增加。

Level1Techs YouTube评测：测试现货Supermicro系统与CXL AIC，延迟约300纳秒，带宽约50GB/s，验证标准BIOS和硬件的实用性。

当前生态系统

CXL现受以下支持：

*   支持CXL 1.1/2.0的CPU。

*   BIOS和操作系统对CXL支持日益增强。

*   现货服务器、主板和CXL设备（如E3.S CMM、AIC）。


这使得实验变得简单。机架级池化设备即将来临，CXL 3.x将解锁更多功能，如完全分离式内存。

结论

CXL现已落地，提供更大容量、成本节约和性能提升。内存数据库、HPC、AI和金融科技的实际成果验证其优势。现货系统和设备已可用，机架级池化即将来临，CXL 3.x将带来更多可能。


CXL联盟更新

Mahesh Natu，CXL Consortium


背景

CXL联盟于2019年3月成立，发布了CXL 1.0规范。此后进展迅速：一年内推出CXL 1.1，CXL 2.0引入多项重要功能，2024年12月发布CXL 3.2规范。目前，下一版本的开发工作正在进行。

本次演讲将聚焦CXL 3.x系列（3.0、3.1、3.2）的关键进展，涵盖三个领域：扩展性、内存层次优化和安全性。欲了解更多详情，请访问CXL联盟网站上的网络研讨会。

1\. 扩展性

Jim提到CXL的扩展能力。CXL 1.1支持单节点，引入缓存和Load/Store语义（Cache and Load/Store Semantics）。CXL 2.0扩展至机架级系统，支持内存池化（Memory Pooling），允许计算节点共享中央内存池，并新增对持久性内存（Persistent Memory）的支持。CXL 3.x进一步扩展至通道级系统，引入交换机层次结构（Switch Hierarchies），实现可组合、动态的CXL内存网络（Memory Fabrics）。这一进展融合了Gen-Z等其它联盟的概念，统一业界对CXL的支持。

2\. 内存层次优化

传统内存层次包括缓存、DRAM、闪存和硬盘。CXL增加灵活性，引入新层级，如服务器内的CXL.mem（支持DDR5或更经济的DDR4）以及通过结构连接的高容量CXL内存（Fabric-Attached CXL Memory），后者因距离CPU较远而具有较高延迟和较低带宽。

管理多层内存对软件构成挑战，应用程序不应需因延迟特性差异而更新。在CXL 3.2中，我们推出CXL热范围监控单元（CXL Hot-Range Monitoring Unit，CHMU），一种与供应商无关的操作系统级解决方案。CHMU将频繁访问内存页的跟踪任务卸载至内存设备，降低CPU开销。设备暴露统计数据，软件可动态将热点页移至低延迟内存（如靠近CPU的DRAM）。CHMU的可配置架构支持针对不同工作负载和拓扑的优化，涵盖直接连接设备至池化内存，提升性能并通过混合高性能（例如DDR5）和经济型（例如DDR4）内存降低总体拥有成本（Total Cost of Ownership，TCO）。

3\. 安全性

随着工作负载迁移至云端，客户要求云服务提供商（Cloud Service Providers，CSPs）确保数据安全，抵御攻击。CXL采用类似PCIe的受信域模型（Trusted Domain Model），对设备内存（例如CXL.mem）进行分区，防止其它虚拟机（Virtual Machines，VMs）访问。此机制扩展至CXL加速器（例如xPUs），支持安全计算卸载而不损害机密性。多年的努力确保这一解决方案安全且易于部署，预计不久将获业界采用。


CXL相关问答

问：CXL交换机如何在实时场景下物理实现多个主机与多个端点的连接？

答：CXL交换机的连接机制类似于PCI Express。CXL交换机可配置多个上行端口（Upstream Ports）连接至多个CPU，以及多个下行端口（Downstream Ports）连接至多个设备。PCIe已在此领域建立了成熟的技术框架，因此CXL在架构上实现这些连接并无显著技术障碍。

问：针对解构计算（Disaggregated Computing），是否正在开展基于标准的CXL/PCIe光互联（Co-Packaged Optics）工作？

答：PCI Express正在研究通过光接口（Optical Interface）传输PCIe的技术。一旦该技术成熟，CXL预计将直接复用相关成果。CXL通常利用PCIe的物理层（Physical Layer）和形式规范，因此我们预期CXL将顺应这一趋势发展光互联技术。

问：可信安全协议（Trusted Security Protocol，TSP）是否会与英特尔信任域扩展（Intel Trust Domain Extensions，TDX）和AMD安全加密虚拟化-安全嵌套分页（AMD Secure Encrypted Virtualization-Secure Nested Paging，SEV-SNP）结合使用？

答：TSP与TDX和SEV-SNP均兼容。英特尔和AMD在TSP规范制定中深度参与。TSP定义了TDX的CPU部分与设备之间的接口，该接口独立于CPU架构，是TSP构建的核心。设备供应商可根据TSP规范开发兼容TDX和SEV-SNP的设备。其它支持机密计算（Confidential Computing）的CPU供应商的类似技术也可能与TSP兼容。

问：什么是TDISP？它与TSP有何区别？

答：TDISP（Trusted Execution Environment Device Interface Security Protocol，可信执行环境设备接口安全协议）由PCI Express开发，旨在解决PCIe设备的安全问题，支持TDX等技术检查PCIe设备，验证其健康状态，并纳入信任域（Trusted Domain）。TSP为CXL设备提供类似功能。由于CXL具备缓存一致性（Cache Coherency），其安全问题更复杂，但相关解决方案已开发完成并准备部署。

问：为何业界尚未广泛采用CXL Type-1或Type-2设备？

答：CXL Type-1和Type-2的采用正在逐步展开，只是尚未普及。初期关注主要集中在Type-3设备，用于纯内存扩展（Memory Expansion）。目前，存储设备正逐渐向CXL迁移，展现明确优势。此外，带处理功能的内存设备（Memory with Processing）也开始出现，预示着下一波CXL采用浪潮。

CXL生态系统的完善需要时间，CXL作为一项新兴技术，硬件制造商正在进行大量未公开的工作，同时软件支持也需逐步到位。生态系统的整合是一个渐进过程，网络研讨会上展示的预测显示CXL初期增长较为缓慢，需等待支持网络完备后才能实现快速增长。

问：内存数据库（In-Memory Databases，IMDBs）被认为是CXL的重要用例，但为何未见SAP HANA、Oracle或MS-SQL等宣布支持CXL的内存数据库？

答：目前尚未看到具体公告，但SAP HANA已发布相关论文（参见 https://www.vldb.org/pvldb/vol17/p3827-ahn.pdf），可能正在开展相关工作。IMDBs因追求最大内存容量而受益于CXL的扩展能力，因此CXL对其具有显著潜力。

问：GPU会否支持CXL？若不支持，AI用例是否受限？

答：目前不预期GPU直接支持CXL与CXL内存交互。在完全解构的场景下，GPU可能通过中间层共享数据。更重要的是，系统内存扩展（Memory Expansion）本身对AI用例有帮助，相关证据已显现，但具体影响需进一步观察。

虽然未与GPU厂商深入探讨，但CXL的优势之一是便于填充GPU板载的图形双倍数据率内存（Graphics Double Data Rate，GDDR）或将数据导入高带宽内存（High Bandwidth Memory，HBM），这为GPU应用提供了潜在机会，尽管目前尚未广泛讨论。

GPU当前有两个CXL用例：

*   内存扩展：GPU可利用CXL的无序输入输出（Unordered IO）功能直接访问CXL Type-3内存，扩展内存容量。

*   缓存一致性通信：GPU通过CXL缓存一致性与CPU通信，实现快速数据交换。


两者均需大量软件支持，实施复杂，但这些用例确实存在，启用后可带来显著收益。

\----------

参考资料：Handy, J., Natu, M., & Steed, T. (2025, April 2). Unlocking CXL's potential: Revolutionizing server memory and performance \[Video\]. YouTube. https://www.youtube.com/watch?v=WniuumzUtj4


\---【本文完】\---

近期受欢迎的文章：

1.  [深度剖析：数据中心与服务器支出趋势及市场洞察](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503502&idx=1&sn=05e447f203e06539a19a0f7fe425d851&scene=21#wechat_redirect)

2.  [UCIe与下一代AI芯片互连技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502909&idx=1&sn=efc158429a0eab2881f944ac5409714c&scene=21#wechat_redirect)

3.  [Ayar Labs推出8 Tbps UCIe光互连芯片助力AI Scale-Up架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503313&idx=2&sn=02cd30853a2c187556dfe2483c6bc908&scene=21#wechat_redirect)

4.  [OpenAI研究科学家：从Transformer的历史塑造AI的未来（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503235&idx=1&sn=ee4bf45ffe773dc3ea468cb2ad1d4670&scene=21#wechat_redirect)

5.  [从第一性原理出发理解深度学习（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503465&idx=1&sn=10a27988b7c8ec1528f3ebaea68870d4&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
