---
eid: 151aaf45a2625d1fdd1dd5e3625a24ae7a257cab
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
UALink 1.0发布：AI与HPC互连技术的开放革命


参考阅读：

*   [Synopsys推出业界首个超以太网和UALink IP解决方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501698&idx=2&sn=2f42e63353d9356f5022b9b5929949e6&scene=21#wechat_redirect)

*   [GPU互连新标准：UALink联盟能否打破NVIDIA垄断？](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500722&idx=1&sn=1787c11fdfb13055531bcd045824dabb&scene=21#wechat_redirect)

*   [UALink（Ultra Accelerator Link）（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496731&idx=2&sn=44d2d25626907ffa7bc799b91490f3f1&scene=21#wechat_redirect)

*   [UB-Mesh：一种分层局部化的n维全互连数据中心网络架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503202&idx=1&sn=3b6e86f8a6fdfa2bace891a8e570b281&scene=21#wechat_redirect)

*   [NVlink：突破AI与HPC的数据传输瓶颈](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494687&idx=2&sn=511fa0e78e19b8c71a7818089a421600&scene=21#wechat_redirect)

*   [AMD携手Broadcom，PCIe Gen7交换机与AFL技术，剑指NVIDIA NVLink](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494231&idx=2&sn=b91a3043bc7a754d07f281106fcdae79&scene=21#wechat_redirect)


下载UALink\_200 Rev 1.0 Specification：

https://ualinkconsortium.org/specification/

在AI和HPC驱动的时代，LLM训练和复杂科学计算对计算资源的需求激增，推动了大规模并行处理的广泛应用。为满足加速器（如GPU、NPU）间低延迟、高带宽的通信需求，传统基于字节流的网络抽象正逐步让位于以内存为中心的语义设计。与此同时，计算设备的多样化——包括CPU、GPU、NPU、DPU及专用加速器（DSA）——对统一互连协议提出了更高要求。然而，现有互连层级（如内存总线、PCIe、网络）在性能与可扩展性间的权衡仍未完全破解。

互连技术的发展也正从专有方案向开放标准演进。以NVIDIA NVLink为代表的封闭技术虽性能卓越，却因供应商锁定和高成本受限。行业逐渐转向开放标准，以提升互操作性、降低成本，并构建更具竞争力的生态系统。在此背景下，UALink 1.0应运而生，为AI与HPC的互连需求提供了全新解法。

UALink 1.0的开放使命

UALink 1.0是由Ultra Accelerator Link Consortium（UALink联盟）推动的开放标准互连技术，于2025年4月1日最终确定并于4月8日正式发布。联盟成立于2024年5月，成员包括AMD、Intel、Google、Microsoft、Broadcom、Cisco、Meta等行业巨头，旨在打破NVLink等专有技术的供应商锁定，提供高速、低延迟、可扩展的AI和HPC加速器互连解决方案。其核心目标是通过统一的协议和接口，支持高达1024个加速器的加速器Pod构建，满足大规模AI训练和HPC工作负载的需求。

UALink 1.0采用直接加载/存储访问模型，支持系统物理地址（SPA）访问本地内存、网络物理地址（NPA）访问跨节点内存，并可选扁平全局寻址，为多节点系统提供高效数据路径。虽然不具备硬件缓存一致性（依赖软件维护），其I/O一致性模型确保数据最新性和缓存更新，支持加载、存储及原子操作。技术上，它基于修改后的以太网SerDes（IEEE 802.3dj），每通道数据速率达212.5 GT/s（有效200 Gbps），通过最多4条Lane配置实现设备级800 Gbps双向带宽（总计1.6 Tb/s），峰值带宽效率达93%，端口到端口延迟低于100 ns。


在扩展性上，UALink 1.0支持单Pod内1024个加速器的连接，适用于超大规模任务。一个Pod由UALink Fabric连接的加速器和Pod控制器管理，支持点对点直接连接或交换机拓扑，站点（4条Lane）可灵活分叉为x4、x2或x1链路。能效方面，相较传统方案，每个加速器节省150-200W功耗，优化TCO，ASIC面积较以太网节省1/2至1/3。安全性则通过UALinkSec提供硬件级加密和认证，采用AES-GCM（256位密钥），确保多租户云环境下的数据机密性和完整性。

UALink 1.0的开放生态不仅提升硬件互操作性，还降低了对单一供应商的依赖，推动技术创新与市场竞争。其亮相标志着互连技术从封闭走向开放的关键转变，预计符合标准的硬件将在发布后12-18个月内面市，为下一代AI与HPC工作负载提供强劲支持。

协议栈与技术创新

在UALink 1.0采用分层架构，涵盖协议层（UPLI）、事务层（TL）、数据链路层（DL）和物理层（PHY）。这种设计不仅支持低延迟、高带宽的通信需求，还为大规模AI和HPC场景提供了灵活性和可靠性。


协议层（UPLI）

UALink协议级接口（UPLI，UALink Protocol Level Interface）是协议栈的顶层，负责定义加速器间逻辑信令和事务交换机制。它是一个点对点的片上接口，连接发起者（Originator）和完成者（Completer），支持多种事务类型，包括读取（Read）、写入（Write）、原子操作（Atomic）、UPLI写入消息（UPLI Write Message）以及供应商自定义命令（Vendor Defined Command）。这些事务通过一组请求和响应消息完成数据的传递和控制信息的交换。

UPLI的核心在于其通道设计，分为四类：

*   请求通道（Request Channel）：用于发起读取、写入或原子操作请求，携带源加速器ID（ReqSrcPhysAccID）、目标加速器ID（ReqDstPhysAccID）和端口ID（ReqPortID）等关键信号。这些信号不仅标识请求的源和目标，还支持路由和时分复用（TDM，Time Division Multiplexing）。

*   读取响应/数据通道（Read Response/Data Channel）：返回读取请求的数据及状态信息，确保发起者获取最新结果。

*   写入响应通道（Write Response Channel）：提供写入请求的完成状态，确认数据已正确存储。

*   发起者数据通道（Originator Data Channel）：传输写入数据、原子操作的操作数或UPLI写入消息的内容。


为了提升效率，UPLI将请求与响应分离，每条请求通过事务标签（Transaction Tag）与对应响应匹配，避免数据混淆。流控制采用基于信用的机制（Credit-Based Flow Control），接收方为每个通道分配初始信用，发送方根据信用动态调整传输速率。此外，每个通道配备独立的奇偶校验信号，确保数据完整性。系统复位信号（UPLIReset\_N）用于初始化接口逻辑，而连接握手协议则协调发起者与完成者间的状态同步，确保通信可靠启动。

事务层（TL）

事务层（TL，Transaction Layer）位于UPLI之下，负责将UPLI事务封装为标准化的64字节数据片（TL Flit），便于后续传输。它连接两个UPLI接口（一个来自发起者，一个来自完成者），将入站的UPLI数据流（beat）组织为TL数据片，并通过出站通道发送。

TL数据片的结构设计颇具灵活性：每个数据片分为上下32字节半数据片（Half Flit），进一步细化为16个4字节扇区（Sector）。半数据片分为两类：

*   控制半数据片（Control Half Flit）：包含请求、响应和流控信息，是事务的“指挥中心”。

*   数据半数据片（Data Half Flit）：承载读取响应数据、写入数据或原子操作数，是实际数据的“搬运工”。


为了优化传输顺序，若最后一个数据半数据片出现在下半部分，TL会通过“交换”机制（Swap）将其移至上半部分，确保非空操作（non-NOP）的控制半数据片始终位于下半部分。这种设计避免了数据片结构的混乱，提高了传输效率。TL还支持压缩和未压缩的请求/响应格式，可选集成发送缓存（Tx Address Cache）和接收缓存（Rx Address Cache），进一步减少带宽开销。流控方面，TL通过Credit机制管理通道资源，一个控制半数据片甚至可以打包多个请求，提升吞吐量。

数据链路层（DL）

数据链路层（DL，Data Link Layer）负责将TL的64字节数据片组装为640字节的DL数据片（DL Flit），并在接收端执行逆向拆解。DL数据片内置前向纠错（FEC，Forward Error Correction）和循环冗余校验（CRC，Cyclic Redundancy Check），确保数据在物理链路上的可靠传输。

DL支持两种逻辑通道：

*   TL数据片通道：承载核心事务数据。

*   DL UART消息通道：用于管理与调试，如固件通信。


为应对丢包问题，DL实现了链路级重传机制（Link Level Replay）：当接收方检测到错误时，会请求发送方重传未确认的数据片。此外，DL定义了多种消息类型，包括TL速率通知（TL Rate Notification）、设备ID请求（Device ID Request）和UART流传输消息（UART Stream Message），这些消息在链路管理和调试中起到关键作用。流控方面，DL独立于TL，采用自身的缓冲区管理机制，避免因接收缓冲区溢出而丢弃数据片。

协调子层（RS，Reconciliation Sublayer）作为DL与物理层间的桥梁，将DL数据片适配为64B/66B块流，确保数据格式与物理层无缝衔接。

物理层（PHY）

物理层（PHY，Physical Layer）是协议栈的最底层，基于IEEE 802.3以太网PHY标准，提供高速串行通信能力。它支持1、2或4条Lane，运行速率可选212.5 Gbps（对应200GBASE-KR1/CR1等）或106.25 Gbps（对应100GBASE-KR1/CR1等），满足不同带宽需求。

PHY包含三个子层：

*   物理编码子层（PCS，Physical Coding Sublayer）：实现64B/66B编码，优化数据格式。

*   物理介质适配（PMA，Physical Medium Attachment）：处理信号调制与适配。

*   物理介质依赖子层（PMD，Physical Medium Dependent）：管理物理介质接口。


PHY采用前向纠错（FEC）降低误码率，PCS/PMA通过码字交织模式减少FEC延迟。RS在发送端生成连续的64B/66B块流，接收端则解析这些块流。一个数据片代码序列（Flit Code Sequence）由80个64B/66B块组成，其中数据数据片在DL层产生和终止，控制数据片则由RS处理。空闲代码（Idle Code）可在数据数据片间插入，维持链路活性，而对齐标记（Alignment Marker）的定期发送则确保Lane间的同步。

性能优化的关键特性

UALink 1.0的设计针对AI和HPC的苛刻需求进行了深度优化，其技术特性在带宽、延迟、扩展性、寻址路由以及安全性等方面展现出显著优势，为构建下一代计算系统提供了强大支持。

高带宽与低延迟

UALink 1.0在性能上追求极致，每通道信号速率达到212.5 GT/s，对应有效数据速率200 Gbps。在四通道（4 Lane）配置下，每个UALink站点（Station）的最大双向带宽可达1.6 Tb/s（即800 Gbps单向）。在大规模系统中，例如一个包含1024个加速器的Pod，其系统级总带宽预计超过100 TB/s，能够轻松应对AI训练和HPC任务中海量数据的传输需求。

延迟方面，UALink 1.0将端口到端口延迟目标设定在100 ns以下，略优于基于NVLink 4.0经验估计的NVLink 5.0延迟（约100-120 ns）。这一优势得益于其高效的协议栈设计，尤其是事务层（TL）的TL Flit打包机制。通过将请求、响应和数据高效封装为64字节的数据片（Flit），并结合流控制优化，UALink实现了高达93%的带宽效率，确保数据密集型任务的高吞吐量和低延迟响应。这种性能特性使其在处理LLM（LLM）训练等实时性要求高的场景中表现出色。

扩展性

UALink 1.0在扩展性上的设计充分考虑了多节点系统的需求。一个典型的系统节点可以包含主机CPU和多个加速器，通过实现特定的互连技术（如CXL、PCIe或AMD Infinity Fabric）实现节点内通信。而跨节点的加速器通信则通过UALink交换机实现，支持同一Pod内最多1024个加速器的互联。这种跨域通信能力使得UALink不仅适用于单一服务器，也能扩展到数据中心级别的大规模集群。

每个UALink站点包含4条Lane，可根据实际需求动态分叉为一个x4链路、两个x2链路或四个x1链路。这种灵活的分叉设计，结合无阻塞交换机架构和10位路由ID（支持1024个独立地址），显著提升了网络的扩展能力和资源利用率。此外，UALink支持将一个Pod划分为多个虚拟Pod（Virtual Pod），虚拟Pod内的加速器可以自由通信，但与其他虚拟Pod隔离。这种分区机制不仅优化了资源分配，还为多租户场景提供了逻辑隔离的基础。

寻址与路由

UALink 1.0的寻址机制为加速器间的直接通信提供了灵活支持。加速器可以通过系统物理地址（SPA，System Physical Address）访问同一系统域内的内存，或通过网络物理地址（NPA，Network Physical Address）访问跨系统域的内存。为简化地址转换，设计中还可选支持扁平的全局寻址模型（Flat Global Addressing Model），减少多节点环境下的寻址开销。

路由方面，UALink交换机采用基于目标加速器ID的单播路由策略。请求通道（Request Channel）和写入响应通道（Write Response Channel）分别携带源加速器ID（ReqSrcPhysAccID和WrRspSrcPhysAccID）与目标加速器ID（ReqDstPhysAccID和WrRspDstPhysAccID），确保事务从发起者到完成者的精准传递。路由表基于10位目标ID进行查找，支持每个站点的独立配置，并在出错时通过日志记录异常事务。这种设计不仅提高了数据导向的效率，还便于事务追踪和系统调试。

安全性

安全性是UALink 1.0的一大亮点，其内置硬件级加密与认证功能（UALinkSec），在端口级别实现，为多租户和敏感应用场景提供了强有力的保障。加密采用AES-GCM算法，密钥长度为256位，认证标签（Tag）大小可选为8字节或0字节（禁用认证时）。所有属于同一虚拟Pod的加速器间通信均经过加密，确保数据的机密性，同时可选的认证机制提供完整性保护，抵御篡改、欺骗和重放攻击。

虚拟Pod的划分进一步增强了安全性。不同租户或应用的加速器被逻辑隔离，防止未经授权的访问。UALink的安全设计旨在通过硬件强制隔离，保护租户应用免受基础设施提供商潜在软硬件漏洞的影响。例如，在云环境中，租户数据在传输过程中始终保持加密，即使底层网络或交换机存在安全隐患，也无法被轻易窃取或篡改。这种特性对于金融、医疗等对数据隐私要求极高的领域尤为关键。

硬件实现

UALink 1.0的硬件设计以兼容性和实用性为核心，充分利用以太网技术的成熟基础，同时针对AI和HPC加速器场景进行定制优化，为后续商用部署打下坚实基础。


PHY实现

UALink 1.0的物理层（PHY）基于IEEE 802.3dj以太网PHY标准，支持1、2或4通道（Lane）配置，运行速率最高达212.5 Gbps，对应200GBASE-KR1/CR1（单通道）、400GBASE-KR2/CR2（双通道）和800GBASE-KR4/CR4（四通道）规范，同时兼容106.25 Gbps的较低速率选项，如100GBASE-KR1/CR1、200GBASE-KR2/CR2和400GBASE-KR4/CR4，适配不同带宽需求的系统。

每个UALink站点（Station）包含4条Lane，可动态分叉为一个x4链路、两个x2链路或四个x1链路，但为确保通信一致性，一个Pod内的所有站点必须统一分叉模式。

PHY采用64B/66B编码，通过前向纠错（FEC，Forward Error Correction）提升可靠性，特别定义了精简交织FEC（Reduced Interleave FEC）操作模式，支持1路、2路和4路交织，其中1路交织针对200Gbps速率优化延迟。例如，在200GBASE-KR1/CR1配置下，可选支持1路或2路码字交织模式，减少FEC处理开销。

设计参考了IEEE 802.3标准条款，包括100GBASE-R（Clause 81、82、91、135）、200GBASE-R（Clause 117、119、120、176）和800GBASE-R（Clause 170、172、176），既降低了开发难度，又确保与现有以太网生态的兼容性。这种定制化的PHY设计在保持高吞吐量的同时，为AI加速器的高实时性需求提供了硬件支持。

交换机设计

UALink交换机是加速器间通信的关键枢纽，仅负责连接加速器，不支持与其他交换机互连。

每个请求或响应由源加速器生成，通过入口链路进入交换机，经单播路由中继至单一出口链路，由目标加速器接收。路由基于目标加速器ID实现，通过内部路由表完成精准导向。

性能上，建议交换机核心维持200 Gbps的后FEC线路速率，支持成对加速器通信及少量（8至32个）加速器并发通信时的线路速率。延迟目标根据规模优化：128通道交换机小于200 ns，256通道小于250 ns，512通道小于300 ns，反映了对大规模系统性能的细致考量。

硬件支持物理分区功能，一个物理交换机可划分为多个逻辑交换机，用于构建虚拟Pod或独立路由域。配置方面，交换机提供分叉模式、路由表和端口功能的灵活设置，所有站点和端口需统一配置为相同宽度。

交换机平台通常运行交换机管理代理（Switch Management Agent），提供调试和监控功能，例如支持事务注入和错误模拟，以验证系统健壮性。这些特性使交换机在路由效率和扩展性上表现出色，能够支持从单一节点到数据中心级别的大规模部署。

\----------

参考资料：UALink Consortium. (2025). Ultra Accelerator Link Consortium, Inc.™ UALink\_200 Rev 1.0 Specification. UALink Consortium. https://ualinkconsortium.org/specification/


\---【本文完】\---

近期受欢迎的文章：

1.  [HPC/AI存储：VDURA V5000 存储平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502843&idx=1&sn=2a21db3fb6531689e86be109e801ee82&scene=21#wechat_redirect)

2.  [Pure Storage FlashBlade//EXA技术分析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503011&idx=1&sn=2d5ee0a52908fc9bda63b260715445f5&scene=21#wechat_redirect)

3.  [Pliops与vLLM集成技术分析：提升LLM推理性能](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247503072&idx=1&sn=8dd9555bb53abec1104337974a50c189&scene=21#wechat_redirect)

4.  [IBM FlashSystem C200：技术解析与评估](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502915&idx=1&sn=535a30aba91bae49d408a61acda1a8d5&scene=21#wechat_redirect)

5.  [SanDisk：技术、产品和战略全面分解](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502719&idx=1&sn=199e374f3598b99f9774ce7865314cd6&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
