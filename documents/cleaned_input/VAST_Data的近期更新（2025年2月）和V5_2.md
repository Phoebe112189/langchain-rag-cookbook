---
eid: 7fbf774c21c70efb0f50f3c412e452104f113a7c
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
VAST Data的近期更新（2025年2月）和V5.2


VAST Data近期对其存储平台进行了重大扩展，这标志着其在统一存储领域的进一步发展。此次更新的核心在于新增了块访问支持和Kafka事件代理功能，旨在为AI、ML和分析工作负载提供实时数据流。

VAST Data的存储阵列基于其独特的“分离式共享一切”（DASE）架构，支持对文件和对象数据的并行访问。其软件堆栈包括DataCatalog、DataBase、DataSpace和DataEngine。此前，该系统已支持将数据更改事件的实时通知发送到外部Kafka集群。现在，它在DataEngine中添加了自己的Kafka事件代理，用于接收、存储和分发此类事件。

新增块存储功能：

通过提供块级数据访问，VAST Data现在能够支持传统的结构化数据应用程序，如关系数据库（SQL或NoSQL）、ERP和CRM系统，以及虚拟化（VMware、Hyper-V、KVM）和容器化工作负载。

这意味着，客户可以将所有传统的结构化数据工作负载迁移到VAST Data存储阵列上，从而实现块、文件、对象、表格和流式存储的整合。这一举措无疑将使VAST Data与Dell PowerMax、Hitachi Vantara VSP One和IBM DS8000等传统块存储阵列展开直接竞争。

对于希望简化数据中心架构并降低复杂性的客户来说，这是一个极具吸引力的选择。VAST Data还支持从SAN启动，这有助于企业简化服务器部署和管理，减少对本地硬盘的依赖。这种方法增强了灾难恢复能力，提高了冗余性，并实现了新虚拟或裸机服务器的快速配置，同时确保了跨IT环境的一致性能。

新增Kafka事件代理：

VAST Data将Kafka事件代理集成到其DataEngine中，这使其能够提供实时数据流功能。这一功能对于需要实时智能和自动化的AI代理至关重要。

VAST Data声称，其事件代理能够实现对新数据点的即时计算激活，从而使AI代理和应用程序能够对事件做出快速响应，并有助于实现决策自动化。VAST Data宣称，其事件代理在同等硬件上的性能比Kafka高出10倍以上，并且具有无限的线性扩展能力，目前能够在最大的集群部署中每秒处理超过5亿条消息。

VAST Data强调，传统的Kafka实现方式往往会造成数据孤岛，阻碍无缝分析。而其新的事件代理能够消除这些孤岛，实现事件流、分析和AI的融合。

统一数据访问：

VAST Data致力于提供统一的数据访问，使其能够在一个单一的系统中支持所有工作负载。该公司声称，通过其事件代理，它能够统一事务、分析、AI和实时流式处理工作负载。VAST Data认为，在AWS云中，客户需要21种不同的服务才能实现VAST Data所提供的功能。

在统一块、文件和对象数据访问方面，VAST Data的竞争对手包括Red Hat Ceph和StorOne。Quantum Myriad和HPE Alletra MP X10000也基于键值存储，支持文件或对象访问协议，并可扩展以添加块或其他协议。

VAST Data对块数据访问的支持使其首次与Infinidat的高端SAN存储展开直接竞争。尽管NetApp的ONTAP阵列提供统一的文件和块访问，但一些客户更倾向于购买独立的块存储阵列，这表明并非所有客户都希望使用单一的统一阵列。


块存储功能

VAST Data在其DataStore中增加了块存储功能，将其扩展为一个多协议存储平台。此功能旨在统一企业AI和混合工作负载。

块存储支持与其他文件、对象和数据库访问协议处于同一层级。VAST Data平台原生支持所有这些数据抽象，使用“元素”（任何协议访问的基本数据单元）这一更通用的抽象概念。

VAST Data的创新之处在于其统一的架构，支持文件、对象和块存储在同一平台上共存。这种多协议支持消除了传统存储系统中常见的数据孤岛。通过这种统一性，企业可以通过单一系统访问和管理所有类型的数据，而无需在性能、可扩展性或经济性方面做出妥协。

主要功能和优点

*   多协议支持：该平台支持多种存储访问协议，如NFS、SMB、块和对象。这种通用性确保了与各种IT环境的无缝集成。

*   企业数据服务：VAST Data平台提供全套企业数据服务，如快照、多租户、QoS、加密和细粒度的RBAC。

*   与虚拟化平台无缝集成：VAST Data平台为VMware、Hyper-V和其他虚拟机管理程序等环境提供强大的支持。多租户和QoS等功能支持IT团队隔离工作负载、保证性能并简化数百或数千台虚拟机中的资源管理。

*   针对Kubernetes和容器化应用程序进行了优化：通过为Kubernetes、Openshift和其他容器编排系统启用持久块存储，VAST Data平台为DevOps工作流程、测试环境和生产级应用程序提供所需的可扩展性和性能。

*   混合工作负载的统一基础设施：该平台将虚拟化和容器化工作负载整合到单一架构中，从而减少运营开销、简化配置并确保各种应用环境中的最佳性能。

*   从SAN启动：通过支持从SAN启动，企业可以减少对本地硬盘的依赖，从而简化服务器部署和管理。这种方法增强了灾难恢复能力，提高了冗余度，并有助于快速配置新的虚拟服务器或裸机服务器，同时确保整个IT环境中的性能一致。

*   NVMe over TCP：VAST选择NVMe over Fabrics（NVMe-oF）作为现代块协议，而非iSCSI、光纤通道或其他传统的基于SCSI的块协议。NVMe over TCP使用TCP/IP作为传输协议，因此它可以在标准数据中心网络上运行，延迟几乎与VAST集群内部运行的NVMe over RDMA一样低，而无需任何特定的网络配置。VAST Data的架构副总裁Sagi Grimberg也是NVMe over TCP规范的主要作者。

*   与VAST DataBase集成：每个卷都是集群命名空间中包含的一个元素。将每个卷唯一地放置在文件夹中意味着VAST Data平台的所有文件夹级别数据服务（包括快照、克隆、复制、加密密钥管理和QoS）也可以应用于块卷。VAST Data将块存储与VAST DataBase紧密集成，每个Topic都被存储为VAST DataBase中的一个表，不仅支持生产者到消费者的事件流，还支持对SQL中数据流的实时分析。

*   利用全局命名空间：VAST Data通过其全局命名空间将块存储卷整合到统一的管理框架中。每个卷都作为命名空间中的一个元素，这意味着所有文件夹级别的数据服务（如快照、克隆、复制、加密密钥管理和QoS）都可以应用于块卷。这种集成简化了数据管理，并确保跨不同存储类型的策略一致性。

*   无一致性组的快照：VAST集群在同一时间拍摄的所有快照本质上是一致的。这消除了对显式一致性组的需求，简化了快照管理并确保数据在时间点上的一致性。


技术优势

DASE架构的应用：VAST Data的分离式共享一切（DASE）架构是其块存储支持的关键。DASE架构将计算和存储分离，同时支持所有计算节点访问所有存储资源。这意味着块存储可以像文件和对象存储一样，从DASE架构中受益，实现独立的计算和存储扩展，优化资源利用率和降低成本。

可扩展性和性能：

*   VAST Data的块存储设计支持高达32000个NVMe子系统（虚拟阵列），高达100万个卷元素和高达100万个主机。

*   通过利用闪存存储和NVMeoF，VAST Data能够为块存储提供高性能和低延迟访问。

*   企业级数据服务：VAST Data的块存储支持包括全套企业级数据服务，如快照、复制、多租户、QoS、加密和细粒度的RBAC。

*   简化管理：通过支持从SAN启动，VAST Data简化了服务器部署和管理，减少了对本地硬盘的依赖，并增强了灾难恢复能力和冗余度。

*   VAST Data的块存储实现利用了其DASE架构，其中I/O服务器通过NVMeoF连接到JBOF。


市场影响

通过增加块存储，VAST Data的目标是传统的结构化数据应用，如关系数据库（SQL或NoSQL）、ERP、CRM系统、虚拟化（VMware、Hyper-V、KVM）和容器化工作负载。

对块存储的本地支持扩展了VAST Data的可寻址市场，并使其能够与NetApp和EMC等已建立的SAN供应商竞争。

块存储的增加将VAST Data置于与Infinidat高端SAN存储的直接竞争中。

VAST Data正在通过提供一个统一的平台来处理多种数据类型和工作负载，从而颠覆存储和数据库市场。

统一存储解决方案：VAST Data的块存储支持使其能够与NetApp和DELL等传统SAN供应商竞争，提供一个可以处理多种工作负载的统一存储平台。

AI和现代工作负载优化：VAST Data的平台针对AI和现代工作负载进行了优化，提供高性能、可扩展性和低成本。块存储的增加使得VAST Data能够支持传统的结构化数据应用，如关系数据库和虚拟化环境，进一步扩大了其市场范围。


VAST Event Broker

VAST Event Broker是一种与Kafka API兼容的实时事件流引擎，它消除了对Kafka集群的需求，同时开启了性能、可扩展性和简单性的新纪元。它不仅是传统事件代理的替代品，更是一项改变游戏规则的架构转变，将事件流、分析和AI整合到了一个统一的高性能数据平台中。VAST Event Broker通过将实时事件流直接集成到VAST Data Platform中，消除了这些约束。现在，组织可以实时地摄取、存储、分析和处理所有数据（包括结构化和非结构化数据），而无需管理分散的系统。VAST Event Broker通过将事件日志流式传输到系统进行处理，实时发布和处理遥测数据，向用户提供事件驱动的更新，并将数据流式传输到模型进行实时训练或推理。

主要优势：

统一的实时平台：无需Kafka集群，VAST Event Broker将事件流整合到一个单一的智能数据平台中，消除了对外部代理的需求并降低了运营复杂性。

10倍的性能和线性可扩展性：VAST Event Broker在同类硬件上提供比Kafka高10倍以上的性能优势，具有线性可扩展性，能处理高达每秒5亿条消息。

无需数据移动即可进行实时分析：借助VAST，事件主题可以立即作为VAST DataBase中的SQL表访问，实现实时查询、深度关联和机器学习管道。

全面的保真度：任何查询，任何时间。VAST Event Broker支持高保真、长期事件保留，且不会降低性能。

消除低效的数据管道：VAST Data通过合并事件流、分析和AI，消除了数据管道低效率问题，从而消除了数据的重复、缓慢的ETL和复杂的调整。

实时数据处理：VAST Event Broker支持AI代理实时处理传入数据，实现实时智能和自动化。

与VAST Data Platform集成：VAST Event Broker无缝集成事件流、分析和AI，消除了传统事件流架构的限制。

服务器功能：VAST DataEngine引入服务器功能和实时触发器，动态进行数据处理。

统一平台：VAST Data将存储、数据库和虚拟化计算引擎服务无缝结合到统一的AI操作系统中。

工作原理：

VAST Event Broker作为VAST DataEngine的核心组件运行，提供无缝且高效的事件流解决方案。它利用VAST的CNode，CNode是平台计算骨干，协议和数据引擎在其中以原生方式运行。通过将Kafka兼容的Event Broker直接嵌入到这些CNode中，VAST消除了对外部代理的需求，实现了低延迟、高吞吐量的事件摄取、处理和分发。生产者将事件发布到由VAST管理的Kafka兼容主题，Event Broker有效摄取、处理和存储事件，利用VAST的高性能DataBase基础设施。使用者订阅主题，实时处理消息，为分析、AI和自动化工作流提供动力。使用者组分配工作负载，确保最佳的并行处理和容错能力。事件主题作为VAST DataBase表存储，受益于内置的数据缩减、存储优化和简化的事件保留策略。


VAST Data Platform V5.2更新

核心硬件架构创新：EBox超融合平台

设计理念：

EBox（Everything Box）架构旨在统一计算和存储资源，实现超融合。通过容器化CNode（控制平面）和DNode（数据平面）功能，实现跨异构环境的动态资源分配。

硬件特性：

统一的SSD挂载：每个SSD均可被所有CNodes访问，消除硬件依赖性，实现亚毫秒级低延迟。

DBox-HA布局：数据采用双奇偶校验纠删码分布，确保硬件故障时的持续运行。

支持高容量SSD（如62TB和122TB级），提升存储密度。

Ceres低功耗NVMe外壳，提升性能同时降低功耗和空间占用。

部署灵活性：

支持裸金属、虚拟化和公有云环境（如Google Cloud Platform），实现混合基础设施的一致架构。

支持在Supermicro和Cisco等厂商的通用服务器上部署。

云原生部署：EBox架构不仅支持传统的裸金属环境，还可以在虚拟化环境和公有云环境中部署。

架构优势：

通过DASE（Disaggregated and Shared Everything）架构，实现水平扩展。

至少11个节点即可确保容错能力。

性能优化与协议增强

写入性能提升：

SCM-QLC分层：并行写入SCM和QLC NAND闪存，实现4倍写入加速。

动态相似性执行和增加的线程并行性，进一步优化写入性能。

I/O调度器改革，提升随机I/O性能30%。

元数据与复制：

低延迟元数据目录（VAST Catalog），实现<100µs元数据查找延迟。

高级复制功能：包括同步和异步复制，增强数据弹性和业务连续性。

同步复制：实现RPO/RTO低于100毫秒，确保零数据丢失。

数据恢复能力和全局同步：Version 5.2引入了跨集群同步复制，RPO/RTO低于100毫秒。更新以原子方式提交到配对的集群，从而确保区域中断期间的零数据丢失。

协议扩展：

原生NVMe over TCP（NVMe/TCP）支持，扩展至块存储工作负载。

Apache Kafka集成：将Kafka作为原生存储协议，实现实时SQL分析。

S3事件发布：通过DataEngine实现Kafka集成的工作流。

数据优化与智能管理

数据缩减：数据感知压缩：动态选择最优编码方式，额外节省30%存储容量。

全局数据空间：提供跨本地和云集群的统一数据视图，使用LRU算法缓存热数据集。

事件驱动自动化：S3事件驱动工作流：实现对象存储操作触发的自动化处理。

VAST DataEngine：实现无服务器功能，自动化复杂工作流程，实现实时洞察和事件驱动的AI处理。

智能分析：

通过嵌入式ML进行预测分析，利用DataBase柱状格式和机器学习模型。

实时异常事件检测，覆盖块和流访问模式。

审计日志捕获详细遥测数据，支持合规性报告。

安全与管理增强

访问控制：

增强基于视图的策略引擎，统一管理多协议权限。

RBAC支持协议特定权限。

数据保护：同步复制：实现RPO=0保护，用于延迟敏感应用。

运营简化：

全局命名空间管理，确保跨地理分布集群的数据一致性。

增强的全局命名空间控制确保了跨地理分布集群的高效数据访问和一致性，这对于多站点部署至关重要。

通过统一策略管理，简化运营。

通过自适应数据缩减，降低TCO。

\----------

参考资料：

Howard Marks. “The Latest VAST Release is All About the Protocols.” VAST Data, February 19, 2025. https://www.vastdata.com/blog/the-latest-vast-release-is-all-about-the-protocols.

Chris Mellor. "VAST Data Expands Into Block Storage and Event Broking." Blocks and Files, February 19, 2025. https://blocksandfiles.com/2025/02/19/vast-data-expands-into-block-storage-and-event-broking/.


\---【本文完】\---

近期受欢迎的文章：

1.  [2024年主存储市场报告](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502167&idx=1&sn=bba73ee5d7ed173a4c0e0fc3e26305d4&scene=21#wechat_redirect)

2.  [专访AMD GPU副总裁：解读AMD在HPC和AI领域的战略](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502542&idx=1&sn=30839fab3229ecbcfa73a79d87343c74&scene=21#wechat_redirect)

3.  [Perplexity CEO演讲：AI如何推动人类探索的深度](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502525&idx=1&sn=0951afad1376fd78d59742315697e3f8&scene=21#wechat_redirect)

4.  [摩根士丹利：ASIC加速发展，NVIDIA主导地位难以撼动](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502594&idx=1&sn=12557fd1fcd5cd1ab424dc9928698c64&scene=21#wechat_redirect)

5.  [AI应用前景不明朗，硬件需求却持续增长：谷歌云的投资策略](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502502&idx=1&sn=461a30e794ff3dcd0f9503d4d699ed86&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
