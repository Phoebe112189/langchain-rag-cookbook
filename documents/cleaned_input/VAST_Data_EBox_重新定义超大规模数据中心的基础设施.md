---
eid: d1bb63d0acc30c4fe360df4a4ccfb8ecef45a939
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
VAST Data EBox：重新定义超大规模数据中心的基础设施


超大规模数据中心面临数据爆炸式增长、AI/ML工作负载兴起以及对更高性能和更大规模的迫切需求。传统架构难以应对这些挑战，需要全新的基础设施解决方案。VAST Data及其分离式共享一切（DASE）架构应运而生，通过解耦计算和存储资源并采用共享一切的模式，实现卓越的性能、可扩展性和效率。EBox作为DASE架构的关键组成部分，将CNode（计算节点）和DNode（数据节点）的功能集成到单一设备中，简化部署和管理，提高资源利用率和整体性能。

EBox的核心优势包括：

*   高度集成：融合CNode和DNode功能，减少硬件复杂性，节省机架空间。

*   卓越性能：支持高性能计算和存储需求，满足AI和ML等新兴工作负载。

*   灵活扩展：支持独立扩展计算和存储资源，适应不断变化的需求。

*   增强韧性：通过元数据三备份等创新功能，提高数据在大型部署中的可靠性和可用性。


DASE架构：EBox的基石

要理解EBox的设计理念，需要回顾VAST Data的核心架构创新——DASE架构。DASE旨在突破传统数据中心在性能、可扩展性和效率方面的瓶颈。

DASE架构的核心概念：计算与存储分离，以及共享一切模型

*   计算与存储分离：DASE将计算资源（CNode）与存储资源（DBox）解耦，允许根据负载需求独立调整和扩展。CNode负责计算任务，DBox负责数据存储。

*   共享一切模型：所有CNode可以直接访问集群中的所有SSD和SCM存储介质以及所有系统元数据，消除传统架构中因数据访问路径复杂和节点间通信导致的性能瓶颈，实现真正的并行读写操作。每个CNode启动时都挂载集群中的所有存储设备。


DASE架构的卓越特性

卓越的性能：

*   直接数据访问：所有CNode直接访问所有数据，减少数据访问延迟。

*   SCM高速缓存：使用SCM作为高速写入缓冲区和元数据存储，提高数据写入和元数据访问速度。数据写入首先在SCM中完成，然后异步迁移到低成本的超大规模闪存。

*   并行处理：所有CNode独立访问所有数据，并行处理多个读写请求，提高系统整体吞吐量。

*   NVMe over Fabrics（NVMe-oF）：采用NVMe-oF技术，通过RDMA实现CNode和DNode之间的高速数据传输，进一步降低延迟。


卓越的可扩展性：

*   独立扩展：计算和存储资源根据需求独立扩展。

*   横向扩展：通过增加CNode和DBox实现横向扩展。

*   动态负载均衡：系统自动实现负载均衡，保证所有资源得到充分利用。


卓越的效率：

*   全局数据缩减：基于相似性的数据缩减技术，在整个集群范围内进行数据去重和压缩。

*   本地可解码纠删码：提供高水平的数据保护，降低存储开销。

*   资源共享：提高资源利用率，减少资源浪费。

*   写入优化：通过写入空闲空间和智能的垃圾回收机制减少闪存存储的损耗。


CNode和DBox的功能

CNode（计算节点）：

*   运行VAST Data Platform软件。

*   管理全局命名空间和数据访问控制。

*   执行数据缩减、数据保护等数据服务操作。

*   无状态，可随时启动或停止，并通过容器化技术进行部署和管理。每个CNode都挂载了集群中的所有SSD和SCM，可以直接访问所有数据和元数据。


DBox（数据机箱）：

*   提供SSD和SCM存储介质，负责数据持久化存储。

*   通过DNode路由NVMe-oF请求，实现存储介质的高速访问。DNode负责将NVMe-oF请求从网络端口路由到DBox内的SSD。

*   提供DNode、网络接口、风扇和电源的冗余设计，确保数据的高可用性和可靠性。每个DBox都包含两个以Active-Active模式运行的DNode。


EBox基于DASE架构，并将CNode和DBox的功能整合到一个硬件平台中，实现计算和存储的融合。每个EBox运行一个CNode容器和一个DNode容器，使其既具有计算能力，又具有存储能力。EBox采用紧凑设计，减少机架空间占用，同时保持高性能和高效率，尤其适用于需要高密度、高效率和易于扩展的部署环境，例如超大规模企业和云服务提供商的数据中心。EBox的设计也使得VAST Data能够与Supermicro和Cisco等公司展开合作，提供更加定制化的解决方案。


EBox关键技术创新

元数据三副本：确保每次读写操作都在集群内的三个EBox上进行复制，增强数据恢复能力，降低数据丢失风险。

最小集群规模和高可用性：最小集群规模为11个单元，采用DBox-HA数据布局，当一个EBox发生故障时，系统可以自动切换到其他健康的EBox，最大限度地减少停机时间。

软件定义存储的完整性：DASE架构保持完全的软件定义特性，每个CNode容器都挂载集群中的每一个SSD，可以直接访问所有的数据和元数据，消除了传统的分布式系统中常见的节点间通信开销。每个EBox都运行着CNode容器来服务用户请求和管理数据，以及DNode容器来连接EBox的SSD到集群的NVMe fabric。

EBox软件生态与集成

*   EBox运行的软件组件：CNode容器（负责处理用户请求和管理数据）和DNode容器（负责连接EBox的SSD到集群的NVMe fabric）。

*   EBox与VAST Data Platform的协同工作：共享元数据，支持全局命名空间和统一管理。

*   EBox与思科Hyperfabric和Supermicro平台的集成：支持思科Hyperfabric for AI解决方案，与Supermicro合作提供端到端的AI系统。VAST 5.2版本引入了针对EBox的优化和增强功能，包括并行写入、同步复制、数据库复制、S3事件发布和全局命名空间缓存控制。


EBox应用场景与优势

应用场景：

*   AI/ML工作负载

*   超大规模环境

*   高性能计算（HPC）

*   大数据分析

*   边缘计算

*   云环境


优势：

*   增强的数据韧性：元数据三份复制。

*   紧凑的硬件集成：高密度，集成多种高性能硬件。

*   卓越的性能：高吞吐量和低延迟，支持RDMA over RoCE。

*   线性可扩展性：基于DASE架构，可线性扩展。

*   降低功耗和数据中心占用空间。

*   简化的管理：预配置系统，API优先设计和用户友好的GUI。

*   多协议支持：支持NFS、SMB和S3，并将支持NVMe over TCP。

*   与行业合作伙伴的合作：与Cisco和Supermicro等合作。


总结与展望

VAST Data的EBox不仅仅是一个硬件产品，更是VAST Data软件定义存储理念的集中体现。它通过将计算、存储和网络功能融合到一个紧凑的平台中，简化了超大规模数据中心的基础设施，并为未来的数据挑战做好了准备。

VAST Data的愿景是成为超大规模数据中心基础设施领域的领导者，提供一个简单、高效且具有韧性的数据平台。他们致力于通过持续的创新和战略合作，帮助用户应对日益复杂的数据挑战。EBox作为这一愿景的关键组成部分，为用户提供了强大的工具，以实现数据驱动的创新。

EBox产品规格表


类别

规格

产品型号

VAST Data EBox

产品类型

融合计算与存储的超融合节点设备

主要用途

为超大规模数据中心、云服务商和企业提供高性能、高韧性、高扩展性的数据存储和计算

处理器

AMD Genoa 48 核处理器

内存

384 GB

存储

3 个 SCM 驱动器+ 9 个 30TB NVMe  SSD，总容量270TB QLC闪存

扩展槽

2 个 PCIe 插槽（支持 PCIe Gen5  x16），用于前后端网络连接（可支持多种类型的网卡，包括 InfiniBand）

网络接口

NVIDIA CX-7 NIC，支持RDMA over  RoCE，最高400Gbps传输速率

结构与尺寸

紧凑型机架式，集成CBox和DBox功能

关键特性

元数据三副本，最小集群规模 11 个单元，支持  CNode/DNode 软件容器，专为 exabyte  级扩展设计，同构系统，本地可解码纠删码，数据校验和，静态数据加密，相似性数据缩减，重复数据删除，压缩，NVMe-oF  支持，全局命名空间，多协议支持（NFS、SMB、S3、NVMe/TCP），与 NVIDIA BlueField-3 DPU 集成（可选）

适用场景

超大规模数据中心，云服务商，对性能、韧性、可扩展性有高要求的企业级数据中心，AI/ML  工作负载，HPC，大数据分析，边缘计算


\----------

参考资料：

*   Graham, D. (2024, December 16). Introducing the EBox: Compact Power and Resilience for Today’s Data Centers. VAST Data. Retrieved from https://www.vastdata.com/blog/introducing-the-ebox

*   Supermicro for the VAST Data Platform. VAST Data. Retrieved from https://www.vastdata.com/resources/solution-brief/supermicro-for-the-vast-data-platform


\---【本文完】\---

近期受欢迎的文章：

1.  [Cerabyte公司概况](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247498247&idx=2&sn=b842caf2864102917dda4a3882adc79a&scene=21#wechat_redirect)

2.  [2025年及未来展望：HDD、磁带和新兴光学存储技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501683&idx=1&sn=ae55a7386da888541d07cc187b8e711a&scene=21#wechat_redirect)

3.  [云规模存储的颠覆性创新：微软探索新型存储技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500559&idx=1&sn=4776e98ee7e7217069c61e300b32fe75&scene=21#wechat_redirect)

4.  [2024年特别报告：主动归档如何助力现代AI战略](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247499175&idx=1&sn=1d610a33c6eeec1959605d1e4634db7f&scene=21#wechat_redirect)

5.  [FMS 2024全面回顾](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247498605&idx=1&sn=7f49a0227ed613d36a857f26e90c308a&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
