---
eid: e2524b33cc67a771bb9368ea5dcecd05ed726165
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
关于RDMA你想知道的一切：深入解析与技术洞见（SNIA网络研讨会）


内容总结

1\. RDMA定义与核心机制

*   定义：RDMA支持网络上远程服务器间数据传输，无需任一端CPU参与，通过NIC直接访问应用程序内存，实现零拷贝网络和内核绕过（Kernel Bypass）。

*   DMA基础：DMA通过专用DMA控制器在I/O外设与内存间传输数据，释放CPU。RDMA扩展此机制至远程服务器，NIC作为DMA控制器。

*   关键优势：


*   零拷贝：数据直接从NIC传输至应用程序内存，无中间拷贝（如套接字缓冲区）。


*   低延迟高吞吐量：接近硬件线速，2015年40Gbps链路测试显示RDMA较TCP延迟降低88%（2KB I/O），CPU利用率降低65%，无吞吐量崩溃，低抖动。


*   内核绕过：绕过TCP/IP协议栈，节省多次数据拷贝（发送/接收各约3次）。


2\. RDMA操作类型

*   通道语义（Channel Semantics）：


*   SEND/RECV：双方主动参与，发送方无需知远程存储位置，接收方需预提交接收队列缓冲区（RQ Buffer）。若无缓冲区，数据包丢弃，触发RNR NAK，RNIC根据rnr\_retry\_cnt重试。


*   内存语义（Memory Semantics）：


*   READ/WRITE：NIC直接从/向远程预注册内存读写，无远程CPU参与，依赖远程密钥（RKey）。


*   ATOMIC：支持分布式应用同步，类似读写操作，直接操作远程内存。


*   操作特性：内存语义操作完全绕过远程CPU和内核，通道语义需双方协调。


3\. RDMA核心对象

*   队列对（Queue Pair，QP）：


*   包含发送队列（SQ）和接收队列（RQ）。SQ提交SEND、RECV、READ、WRITE、ATOMIC操作；RQ接受远程SEND操作的缓冲区。


*   类型：可靠连接（RC，类似TCP）、不可靠连接（UC）、可靠数据报、不可靠数据报（UD，类似UDP）。RC支持全操作，UD仅支持SEND。


*   工作队列元素（WQE）：包含操作码、读写本地/远程地址、数据长度等。


*   完成队列（Completion Queue，CQ）：


*   RNIC通知应用程序操作完成。支持轮询模式（Polling Mode，低延迟，高CPU占用）和中断模式（Interrupt-Based Mode，低CPU占用，延迟稍高）。


*   QP与CQ映射灵活，非一对一。


*   内存区域（Memory Region，MR）：


*   注册至RNIC的内存，固定物理位置以供DMA。返回本地密钥（LKey）和远程密钥（RKey），分别用于本地和远程访问。


*   分散聚集元素（Scatter-Gather Element，SGE）：WQE中的SGE列表支持非连续内存访问，优化复杂数据结构。


*   保护域（Protection Domain，PD）：


*   管理QP、MR等资源访问权限，确保操作安全。跨PD访问触发完成错误。


*   共享接收队列（Shared Receive Queue，SRQ）：


*   替代QP专用RQ，优化内存使用，简化多QP接收管理。


*   扩展可靠连接（Extended Reliable Connection，XRC）：


*   减少大型集群QP数量，一个XRC发起QP可与远程节点多进程通信，连接数降至节点数×进程数。


4\. RDMA协议栈

*   主要协议：InfiniBand：专用二至四层协议，早期用于HPC，扩展性逊于TCP/IP。

*   RoCE：


*   RoCE v1：无三层路由。


*   RoCE v2：支持IPv4/IPv6三层路由，基于UDP封装，NIC级延迟1-10微秒，需无损以太网（通过DCB和PFC实现）。


*   Soft RoCE：软件模拟，适用于无RDMA硬件，CPU参与增加延迟。


*   iWARP：基于TCP，兼容现有以太网，路由灵活但延迟稍高。


*   数据包头部：


*   iWARP：以太网+IP+TCP。


*   RoCE：以太网+IP+UDP。


*   InfiniBand：本地路由（LRH）+全局路由（GRH）+有效载荷+CRC。


*   RNIC处理头部，主机无逐包开销（对比TCP逐包处理）。


*   连接建立：带外方式（Out-of-Band），InfiniBand/RoCE使用GSI QP1通过管理数据报（MAD）完成三方握手（连接请求、回复、就绪）。iWARP基于TCP连接。


*   支持普通套接字模拟连接。


5\. 拥塞控制机制

*   优先级流控（PFC）：二层机制，拥塞时暂停优先级流量，RoCE v2核心组件，iWARP可选。

*   数据中心量化拥塞通知（DCQCN）：结合ECN和PFC，动态调整速率，隔离拥塞源，广泛用于存储网络。

*   健壮拥塞控制（Robust Congestion Control，RoCC）：基于交换机队列大小计算公平速率，队列近上限时触发PFC。

*   SHAPE：接收端动态分配带宽配额，无需PFC，依赖重传。

*   往返时间拥塞控制（RTCC）：基于RTT调整速率，适合延迟敏感计算应用。

*   无损需求：RDMA对丢包敏感，需上述机制确保无损以太网，跨数据中心部署复杂。


6\. RDMA应用程序开发

*   RDMA Verbs：


*   慢路径Verbs（Slow-Path Verbs）：配置设备，如创建/销毁QP、CQ、PD、MR、SRQ，依赖主机CPU和内核驱动。


*   快路径Verbs（Fast-Path Verbs）：数据操作（SEND/RECV、READ/WRITE、ATOMIC），用户态直接访问NIC，绕过内核。


*   跨协议一致（InfiniBand/RoCE/iWARP），确保应用程序可移植。


*   典型流程：


*     1. 初始化上下文，注册MR（获取LKey/RKey）。


*     2. 建立连接（带外，使用RDMA CM事件通道处理连接请求/建立事件）。


*     3. 通过SEND/RECV交换RKey。


*     4. 执行READ/WRITE操作，NIC直接DMA至远程内存。


*   注意事项：


*   SEND前需确保对端提交RECV缓冲区。


*   READ/WRITE需正确RKey和地址，安全需认证/授权。


*   调试支持：LKey和RKey指向同一内存，LKey供本地RNIC，RKey供远程访问，可用于内存问题排查。


7\. 性能与优化

*   MTU影响：更大MTU（3KB-9KB）减少数据包处理开销，提升吞吐量，类似TCP。

*   轮询 vs 中断：


*   轮询：持续检查CQ，低延迟，高CPU占用。


*   中断：事件触发，低CPU占用，延迟较高（中断生成/处理开销）。


*   消息而非数据包：RDMA以消息为单位测量性能（Messages per Second），无主机逐包处理，性能依赖RNIC而非CPU核心。

*   集群优化：XRC减少QP数量，SRQ优化内存和接收管理。


8\. 应用场景

*   存储：


*   NVMe over Fabrics：通过RDMA直接传输数据至NIC，目标端复用NVMe队列，节省计算资源（如存储服务器直接读写计算内存）。


*   支持冗余、灾难恢复、可扩展性，适配本地集群和混合云。


*   需认证/授权确保RDMA读写安全。


*   对象存储（S3）：存在专有RDMA方案，无通用标准。


*   计算：


*   HPC：InfiniBand主导顶级超算，RDMA减少数据拷贝。


*   AI/ML：训练/推理中通过RDMA高效传输神经网络层数据。


*   企业应用：SAP HANA、SQL/NoSQL、ERP、ETL基准测试显示RDMA优于TCP。


*   虚拟化/容器：


*   虚拟机：SR-IOV绕过虚拟机管理器直接访问NIC。


*   容器：通过PCIe提供裸金属性能。


*   可直接使用QP或添加中间层（如过滤驱动）抽象硬件差异。


*   通用性：RDMA适配存储、计算、GPU通信，需根据用例优化协议栈和队列配置。


9\. RDMA与相关技术对比

*   TCP/IP：


*   TCP涉及多层协议栈（分包、排序、拷贝、失败重传），每包需CPU处理。


*   RDMA跳过协议栈，NIC直接DMA，节省拷贝和CPU开销。


*   CXL：


*   RDMA：远程DMA，跨网络操作。


*   CXL：单系统内高速缓存一致性通信（如CXL.mem直接访问内存）。


*   二者无竞争，互补支持不同场景。


10\. 限制与注意事项

*   延迟非完全确定：受网络拥塞、数据包干扰等影响。

*   无损网络需求：RoCE v2需PFC/DCQCN等机制，跨数据中心部署复杂。

*   安全：RDMA读写需认证/授权，防止未授权访问。

*   标准化缺失：如S3 over RDMA无行业标准，依赖专有方案。


Rohan Mehta（Senior Software Engineer，Microsoft）

今天的议程如下：首先简要介绍RDMA的定义、历史背景及工作原理；随后深入探讨编写RDMA应用程序所需的关键技术细节，并附上每个要素的示例追踪；最后讨论RDMA在当今世界的应用场景，重点关注存储协议栈及其与RDMA的集成，最后总结关键要点。

首先从基础开始。什么是DMA（Direct Memory Access，直接内存访问）？它是一种机制，支持设备内部数据在I/O外设与内存之间传输，而无需CPU参与。通常由设备上的专用微控制器或芯片——DMA控制器完成。目前使用DMA控制器的示例应用包括：存储控制器，用于在存储设备与主内存间传输数据；GPU，用于在GPU与主内存间传输数据；以及某些打印机和扫描仪，用于执行其任务。DMA控制器并非全新芯片，它已存在很长时间，旨在释放CPU以执行实际计算任务。


现在我们知道，NIC通常是促成网络数据传输的主要设备。当NIC成为具备DMA控制器的I/O设备或外设时，该机制便成为RDMA。这支持数据从网络上的一个远程服务器传输到另一个远程服务器，而无需任一端的CPU参与。与典型的网络通信模型类似，我们尝试标准化网络通信的语言，这成为协议栈（Protocol Stack）。定义协议栈的层次、各层次的语义，并为其命名。目前主要有三种或四种RDMA协议栈：InfiniBand、iWARP、RoCE，后续将详细讨论。

RDMA的主要优势包括零拷贝网络，支持NIC直接将数据从NIC传输到应用程序内存空间，或反之，无需在内核网络协议栈中进行任何中间拷贝（如套接字缓冲区）。实现方式通常是将接收内存缓冲池（RX Memory Buffer Pool）的内存指针提供给应用程序内存空间，后续将详细介绍RDMA的工作细节。所有这些操作无需CPU、缓存参与，有时甚至无需上下文切换，具体取决于应用程序是否已在内核模式下运行。这些传输可与其他系统操作并行进行，几乎达到硬件线速，从而实现极低延迟和高吞吐量。

以下是基于2015年对40Gbps网络链路的RDMA与TCP性能对比简要说明。如今性能已显著提升，但RDMA相较TCP的优势依然存在。RDMA在吞吐量上保持一致的线速，CPU利用率极低，尤其在小I/O尺寸下，相较TCP降低约65%。RDMA具有低抖动和无吞吐量崩溃的特点，性能非常稳定，与TCP不同。延迟对比也十分显著，对于2KB的I/O尺寸，RDMA可改善高达88%。虽然测试针对2KB I/O，但对于数KB甚至MB的较大I/O尺寸，性能差距仍保持在35%至65%左右。更多实验结果可参考下方论文。


RDMA历史时间线简述：DMA概念与计算机架构或首批x86微控制器同样古老，但RDMA概念于90年代初提出并随后展开研究。1999年，InfiniBand贸易协会成立，2000年发布InfiniBand架构规范1.0版，引入InfiniBand传输协议独有的二层至四层语义。当时InfiniBand在高性能计算（HPC）行业获得一定关注，部分高频交易公司成为早期采用者，但其扩展性不如TCP/IP和以太网架构普及。InfiniBand需完全独特的二层、三层、四层协议栈，这促成了RDMA over Converged Ethernet（RoCE）的开发。RoCE于2010年推出，2014年发布RoCE v2，显著提升基于现有以太网数据中心网络的性能。这推动了RDMA在过去十年后半段在数据中心的快速普及。NVMe over Fabrics进一步加速了RDMA在存储数据中心的应用。RDMA持续发展，在AI/ML应用、高性能计算、云计算等领域发挥关键作用。


简述消息传递编程模型（Message-Passing Programming Model）。这是分布式系统中实现节点或进程间安全、有效、可靠数据传输的关键，无需双方共享资源。示例包括进程间通信（IPC）、八卦协议（Gossip Protocols）、并发机制等。由于消息传递模型对底层传输层通常透明，RDMA应用程序可轻松适应此设计。RDMA应用程序在分布式环境中运行非常简单。MPI（Message Passing Interface）等标准进一步简化了开发，覆盖OSI网络模型第五层及以上，提供与RDMA兼容的完整应用栈。因此，可更换任意RDMA传输协议，而上层RDMA应用程序仍可正常运行。


RDMA与TCP的工作方式对比。先看TCP的数据流：发送端应用程序将数据提交至操作系统内核及TCP/IP协议栈，协议栈将数据分包为所需I/O尺寸，排序后通知NIC准备传输。数据包通过NIC经由网络传输至目标端。接收端以类似但相反的方式处理：通常采用中断方式读取每个数据包，将内容复制到本地套接字缓冲区，传输至内核TCP/IP协议栈，重新排序，进行后处理，等待失败或丢失的数据包，最终将数据提供给应用程序。每一步骤均需大量CPU参与，因各层涉及逐包处理和数据拷贝。在分布式系统中扩展此场景，流量通常通过HTTP协议，读写命令同样需在源端分包、分割，在目标端重新排序、请求失败数据包并合并所有数据包。


RDMA消除了这些中间层。应用程序内存可直接与支持RDMA的NIC通信，绕过整个网络协议栈及所在操作系统。由于网络协议栈通常位于内核，RDMA有时称为内核绕过（Kernel Bypass）。根据应用程序的分布式程度，从应用程序到NIC的数据发送可节省多达三次拷贝，接收端亦然。由于网络协议栈通常驻留在内核，内核绕过对发送端和接收端均有益。


以下是TCP与RDMA的并列对比。TCP的网络协议栈涉及多层，而RDMA可选择跳过所有这些层。


Michal Kalderon（Distinguished Engineer, Software Architect，Marvell）

现在我们深入RDMA的技术细节，了解其实际工作原理。接下来的几页将讨论RDMA操作、与NIC通信的RDMA对象、连接建立方式、编写应用程序的API以及RDMA在网络上的表现。


首先介绍RDMA NIC支持的操作，分为两类：通道语义操作（Channel Semantics Operations），包括发送和接收；内存语义操作（Memory Semantics Operations），包括读取、写入和原子操作。对于通道语义（发送/接收），通信双方（服务器和客户端）均需主动参与。发送方发送消息时无需知道数据在远程端的存储位置，接收方需执行相应操作以确保能够处理到达的数据。对于内存语义（读取/写入和原子操作），RDMA的CPU和内核绕过特性得以体现。RDMA NIC可直接从远程内存读取数据到本地内存，或写入指定远程内存位置，甚至无需远程CPU唤醒或执行任何处理。原子操作则用于分布式应用同步。


这些RDMA操作如何实现？应用程序通过RDMA API与NIC通信，主要使用以下对象：队列对（Queue Pair，QP）、完成队列（Completion Queue，CQ）和内存区域（Memory Region，MR）。还有其他对象，但我们先重点介绍这三个。

队列对（QP）由应用程序或RDMA NIC消费者用于向NIC提交操作，包括发送、接收、读取、写入和原子操作。QP包含发送队列（Send Queue，SQ）和接收队列（Receive Queue，RQ），但这与发送和接收操作不同。发送队列用于提交读取、写入、发送或原子操作至RDMA NIC；接收队列用于提交缓冲区以接受远程发送操作。每个应用程序可拥有多个QP，用于并行处理。例如，在全集群连接中，多个应用程序需与不同节点通信，可通过多个QP实现。提交至QP的内容称为工作队列元素（Work Queue Element，WQE）。WQE包含多个参数，主要包括操作码（Operation Code）、本地读写地址、远程读写地址及数据长度，RDMA NIC据此了解应用程序意图。


接下来是完成队列（CQ）：CQ是RDMA NIC通知应用程序QP上工作请求完成的方式。应用程序可拥有多个CQ，QP的发送队列和接收队列可映射至同一CQ或不同CQ，映射关系并非一对一。应用程序读取完成队列元素（Completion Queue Element，CQE）有两种方式。第一种是轮询模式（Polling Mode），应用程序持续循环检查CQ，读取CQE以确认完成状态及结果。此方式延迟低、吞吐量高，但CPU密集，因需持续轮询。第二种是中断模式（Interrupt-Based Mode），降低CPU使用率，应用程序仅在收到事件通知时读取CQ，需向RDMA NIC注册以接收CQ更新通知。


再介绍内存区域（MR）：MR是注册至RDMA硬件的内存区域，用于数据传输的直接访问。注册MR时，需向RDMA设备（即NIC）提供读写权限，内存被固定（Pinned）至物理位置以供NIC执行DMA。注册完成后，NIC返回本地密钥（Local Key，LKey）和远程密钥（Remote Key，RKey）标识符，用于应用程序指定读写内存位置。通过LKey或RKey结合偏移量和长度，NIC可确定数据写入的确切位置。提交至QP的WQE包含分散聚集元素（Scatter-Gather Element，SGE）列表，SGE可指向不同MR及其偏移量。例如，两个SGE可分别指向MR1的第一个缓冲区和MR2的第二个缓冲区。此分离能力使RDMA能灵活处理复杂数据结构，优化通信性能。


以上是三个主要对象，接下来介绍其他相关对象。保护域（Protection Domain，PD）是一个逻辑实体，用于管理和控制RDMA资源访问，将可协同工作的对象分组。例如，PD关联一个QP和一个MR。NIC需验证某个QP的命令是否写入同一PD的MR，否则请求失败并返回完成错误。另一个对象是共享接收队列（Shared Receive Queue，SRQ）。SRQ可替代QP的专用接收队列。创建QP时，可选择不分配独立接收队列，而使用SRQ，以提高内存使用效率，减少每个QP独立管理接收队列的开销，同时简化数据到达检查。


以上是主要对象简介，后续介绍应用程序编写时会进一步讨论QP。现在谈连接管理。QP是应用程序与NIC通信的对象，也是连接的体现。两端的两个QP通信构成点对点连接，可为可靠连接。QP有四种类型：可靠连接（Reliable Connection，RC），类似TCP，确保发送数据到达并得到确认；不可靠连接（Unreliable Connection，UC），用于如视频流传输，支持部分数据包丢失；可靠数据报（Reliable Datagram）；不可靠数据报（Unreliable Datagram，UD），类似UDP。RC支持所有RDMA操作，而UD仅支持发送操作。


连接通过带外方式（Out-of-Band）建立。对于InfiniBand和RoCE，可使用专用QP或任意机制创建QP连接，确保双方获取足够信息以发送RDMA数据包。每种网络协议（InfiniBand、RoCE、iWARP）有不同连接初始化方案。带外方式也支持通过普通套接字模拟连接建立。


扩展可靠连接（Extended Reliable Connection，XRC）是InfiniBand规范的后续补充，显著减少大型集群连接所需的QP数量。在XRC中，一个XRC发起QP可与远程节点的所有进程通信，将集群连接总数降低至进程数的倍数。


以图像说明RC连接：假设两个节点各有三个进程，需每个QP与另一节点的每个进程通信，QP总数为节点数乘以进程数平方，例如18个。XRC简化此过程（为清晰仅展示单向，实际为对称）。接收端QP与SRQ关联，RQ在XRC域外创建，可由其他进程附加。例如，QP1发送请求至节点2的QP3接收端，可多路复用至正确进程的SRQ，从而将QP总数降至节点数乘以进程数。


接下来是RDMA Verbs：Verbs是RDMA NIC功能抽象定义，类似API。操作系统根据NIC支持的功能和暴露能力提供VerbsAPI。无论使用InfiniBand、以太网还是iWARP（基于TCP），Verbs和API一致，应用程序可跨协议运行。Verbs分为两类：慢路径Verbs（Slow-Path Verbs），主要用于配置和设置，例如设备操作（打开/关闭RDMA NIC设备）、分配/释放PD、注册/注销MR、创建/销毁/修改QP、创建/销毁/调整CQ、创建/销毁SRQ；快路径或数据路径Verbs（Fast-Path/Data-Path Verbs），实现RDMA核心功能。


慢路径Verbs由主机CPU、内核及特权驱动执行，用于配置。但在快路径Verbs中，用户应用程序直接访问NIC，NIC可直接访问内存执行DMA，绕过内核和CPU。快路径Verbs包括两类操作：通道语义（发送/接收）和内存语义（RDMA读取/写入和原子操作）。发送操作将消息发送至对端消耗接收队列缓冲区，接收操作提交接收队列缓冲区以处理到达的发送请求。编写RDMA应用程序需确保发送前目标已提交对应接收缓冲区。RDMA操作（写入、读取、原子）也属快路径Verbs。此外还有快路径内存操作，如绑定内存窗口（Memory Window Binding，临时访问MR部分）和快速注册MR（Fast-Register MR，通常由特权驱动或上层协议在快速模式下执行）。


现在我们了解了对象、连接方式和API。接下来展示典型简单应用程序的实现及网络上的表现。

典型应用程序阶段：主机初始化上下文，注册读写内存区域；建立连接；使用发送/接收模型交换内存区域密钥（LKey和RKey）；随后提交读写操作。以下逐一介绍客户端和服务器应用程序及网络上的表现。


初始阶段无任何对象创建。服务器端（可为服务器/客户端、目标/发起者或应用间场景）创建RDMA事件通道（RDMA Event Channel）以接收RDMA连接管理（RDMA Connection Manager，RDMA CM）事件，如连接请求或连接建立通知。随后绑定地址并创建监听器，等待客户端连接请求。客户端同样创建事件通道，接收事件如地址解析或连接建立通知。客户端创建连接标识符（Connection Identifier）处理连接，解析对端地址和路由，在连接前创建RDMA对象：QP、CQ、PD。此阶段服务器仅监听，未创建对象；客户端已创建QP和CQ，可能已提交接收队列缓冲区以准备连接建立后的发送请求。


初始化下一阶段：客户端发送连接请求，等待连接建立事件。服务器端等待连接，收到请求后创建PD、CQ和QP，接受连接请求并等待连接建立。双方收到“已建立”事件后即可提交操作。此阶段后，服务器和客户端均拥有QP、CQ，可能有即将交换密钥的MR，以及可能已提交的接收队列缓冲区。


连接建立在网络上的表现：连接为带外设置，InfiniBand和RoCE使用特定QP，即GSI QP1（源和目标QP1）。假设发起方本地QP编号为100，欲连接目标端，发送连接请求（目标QP1，源QP1），使用管理数据报（Management Datagram，MAD）——用于管理和配置连接的消息类型。目标端回复连接响应（源和目标QP1），提供目标QP编号（IQPN）和通信ID。发起方发送“就绪”MAD，服务器知晓接收队列缓冲区已提交，可发送命令。此三方握手在Wireshark中可见，显示连接请求、回复和就绪的MAD头部，基于IP/UDP和InfiniBand头部。


连接建立后，进入第二阶段：通过发送/接收模型交换对端MR密钥。假设服务器有黄色缓冲区（带RKey），客户端有橙色缓冲区（带RKey），需交换密钥以执行RDMA操作。使用发送操作，准备包含密钥信息的发送队列缓冲区，放入SGE后发送。以8KB发送（MTU 2KB）为例，发起方发送首包、中间包和末包。在可靠连接中，仅末包（例如PSN 4）需确认，Wireshark中可见基本传输头部（Base Transport Header）标记为发送首包。


密钥交换后（服务器获橙色密钥，客户端获黄色密钥），即可执行绕过CPU和内核的读写操作。写入时，服务器在WQE中提供远程密钥和地址，NIC直接将缓冲区DMA至客户端内存。以8KB写入（MTU 2KB）为例，显示首包、中间包和末包，RDMA扩展传输头部（RDMA Extended Transport Header）携带RKey、虚拟地址和DMA长度，仅末包需确认。读取时，发起方发送请求，目标端返回数据，Wireshark中显示类似头部。


以下是三种常见RDMA传输协议：InfiniBand、RoCE和iWARP。二层、三层、四层差异明显。iWARP包含以太网和IP头部后接TCP头部；RoCE包含以太网、IP和UDP头部；InfiniBand包含本地路由（Local Route Header，LRH）和全局路由（Global Route Header，GRH）头部，后接有效载荷、CRC和校验和。


重点介绍RoCE v2，目前最广泛部署的RDMA协议。其最大特点是支持三层路由（Layer 3 Routing），因支持IPv4和IPv6，RDMA流量可穿越三层网络，具备路由能力，相较RoCE v1（无路由能力）有重大提升。UDP封装避免TCP严格可靠性要求，仍可基于WQE定义的MTU尺寸传输大量数据。RoCE提供高性能和低延迟（NIC级1至10微秒），但需无损以太网（Lossless Ethernet），通过数据中心桥接（Data Center Bridging，DCB）和优先级流控（PFC）实现。RoCE数据包易受丢包影响，需强大拥塞控制（Congestion Control），后续介绍。最近开发了Soft RoCE，软件模拟RoCE，适用于无RDMA硬件场景，但需CPU参与，损失部分优势并增加延迟。


拥塞控制在RDMA网络中至关重要，因RDMA网络易受丢包影响。以下介绍几种关键机制。优先级流控（PFC）是二层机制，通过在拥塞时暂停特定优先级流量（发送暂停帧至源端）防止丢包，在RoCE v2中广泛使用，iWARP中可选。数据中心量化拥塞通知（DCQCN）结合显式拥塞通知（Explicit Congestion Notification，ECN，TCP标志）和PFC，根据拥塞反馈动态调整流量速率，ECN在PFC触发前检测拥塞，隔离问题源，避免暂停整个链路，广泛用于存储网络。健壮拥塞控制（Robust Congestion Control，RoCC）利用交换机队列大小计算公平数据速率，队列接近上限时发送PFC帧，确保稳定性和公平吞吐量。SHAPE为接收端流量类别分配带宽配额，动态调整无需PFC，需重传保证可靠性。往返时间拥塞控制（RTCC）基于RTT测量调整传输速率，适用于延迟敏感的计算应用。


应用场景方面，RDMA在存储和计算领域表现卓越。在存储（本地或云端），RDMA支持冗余、灾难恢复、可扩展性和性能，多种文件系统通过RDMA网络支持，适用于本地集群扩展或混合云方案。现代化以太网需考虑RDMA。超级计算机（前十多采用InfiniBand）是早期采用者，仍依赖RDMA。AI训练和推理通过RDMA避免不必要数据拷贝。企业级基准测试（如SAP HANA、SQL/NoSQL数据库、ERP、ETL）显示RDMA优于TCP。


计算方面，优势取决于应用环境（虚拟机或容器）。虚拟机中，单根I/O虚拟化（Single Root I/O Virtualization，SR-IOV）支持直接与NIC通信，绕过虚拟机管理器。容器为裸金属性能设计，通过PCIe与NIC通信。需映射应用程序到NIC的层级（用户态或内核态，RDMA驱动位于内核态），决定高效转换方式。可修改应用程序：直接使用发送/接收QP，或添加中间层（如过滤驱动）抽象不同计算SKU差异以扩展。此方式与存储、计算节点或GPU通信无关，需根据用例调整。


存储协议方面，假设本地NVMe方案，NVMe主机接口的提交和完成队列可作为发送/接收QP与NIC通信。NVMe通过PCIe提供并行性，需避免冗余工作，尽可能对齐提交/完成队列与RDMA。在云环境中，NVMe over Fabrics通过RDMA直接传输数据至NIC，目标端使用NVMe队列。存储解决方案提供商可通过RDMA读写操作（存储服务器直接写入计算内存用于读取，或从计算内存拉取数据用于写入）节省计算资源。需关注安全性，RDMA读写需适当认证/授权。众多现实用例受益于RDMA，希望本次研讨帮助评估应用程序和基础设施需求以有效利用RDMA。


总结今日内容：我们了解了RDMA及其优势，除低延迟和高吞吐量外，RDMA通过零拷贝网络绕过内核网络协议栈，使应用程序尽可能高效，接近线速吞吐量。介绍了RDMA对象：QP、CQ、SQ、SRQ、PD。学习了典型应用程序如何使用这些对象创建或修改RDMA应用。了解了RDMA数据包在网络上的表现，并讨论了计算和存储领域的用例。


问答环节

问：DMA芯片是否集成在较新的CPU上，还是始终为独立芯片？

答：早期系统设计使用外部DMA控制器（DMA Controller）。现代系统已转向集成DMA控制器设计。关于DMA控制器演变的详细信息可在线查阅，DMA相关Wikipedia条目是不错的起点。

问：对于RoCE v2，路由范围是在机架内、数据中心内，还是也包括跨站点？

答：RoCE v2基于三层网络运行，通常需通过PFC、DCQCN及研讨中讨论的其他拥塞控制机制实现无损网络环境（Lossless Network）。这些机制在数据中心等受控网络域内较易实施和管理。理论上，RoCE v2可跨多个数据中心，但由于跨远距离维持无损条件的复杂性，实际中不常见。

问：您提到WQE包含操作码（Opcodes），它们具体指什么，如何定义？

答：WQE操作码即幻灯片16、30中提到的RDMA操作：SEND、RECV、WRITE、READ、ATOMIC。每种操作可设置额外字段。

问：连接建立后，延迟是否确定（Deterministic）？

答：与所有网络协议类似，RDMA受网络拥塞、数据包干扰及其他网络条件影响，延迟可能波动。

问：缓冲机制如何工作？若服务器发送数据，客户端因缓冲区大小限制无法接收全部数据怎么办？

答：针对两类RDMA操作分别说明：

(a) 通道语义（Channel Semantics）：SEND和RECV。应用程序需确保接收端在发送前提交接收队列缓冲区（RQ Buffer），通常由客户端在发起连接请求前完成。若发送时接收端无缓冲区，数据包将被丢弃，并发送RNR NAK消息至发送端。QP配置参数rnr\_retry\_cnt指定RNIC在收到RNR NAK后重试发送的次数。

(b) 内存语义（Memory Semantics）：READ、WRITE、ATOMIC。此情况不会发生，因数据直接写入预注册内存的指定位置。

问：数据包头部如何/在何处处理？

答：数据包头部由RNIC（RDMA NIC）处理。

问：对象存储（S3）如何基于RDMA实现高层次功能，是否仍涉及HTTP/S？

答：目前存在基于RDMA的对象存储（S3）专有解决方案，但尚无行业标准支持非厂商特定的互操作实现。

问：单核x86与ARM服务器单核在TCP/IP下的每秒数据包传输量对比如何？

答：测量RDMA性能时，以每秒消息数（Messages per Second）为单位，而非TCP的每秒数据包数（Packets per Second），因RDMA无主机逐包处理。性能更多依赖RNIC而非主机核心，因其绕过CPU处理。如需RoCE与TCP性能对比，可参考“NVMe-oF超越性能标杆数字”研讨会。

问：为何中断模式（Interrupt Method）延迟较高？

答：取决于操作模式：

轮询模式（Polling Mode）：CPU持续检查完成队列（CQ）新事件，消除中断信号等待延迟，事件处理更快，但CPU利用率高，因即使无事件也持续活跃。

中断模式（Interrupt-Based Mode）：通过中断通知CPU新事件，事件发生时中断信号触发，CPU暂停当前任务处理事件。此方式CPU效率高，因可执行其他任务，但中断生成、传递和处理增加延迟。

问：RDMA与CXL是互补还是竞争关系？

答：二者无直接关联。RDMA用于远程DMA操作（即通过网络执行），CXL用于单系统内高速、缓存一致性通信（Cache-Coherent Communication）。CXL.mem支持设备直接访问单系统或小规模紧耦合系统内存。若问题针对DMA而非RDMA，答案略有不同。

问：RDMA演示中NIC的MTU设为1KB。RDMA流量是否受益于更大MTU（3KB-9KB），还是取决于RoCE应用程序的流量大小？

答：与TCP类似，RDMA流量通过更大MTU可减少数据包处理开销，提升吞吐量。

问：应用程序发送读写请求时，如何获取远程端的RKey信息？第二个问题：是否可调整LKey指向同一缓冲区以调试内存相关问题？我对RDMA较陌生，若问题不准确，请见谅。

答：RKey可通过通道语义（SEND/RECV）交换，此情况下无需RKey，消息到达对端首个提交的接收队列缓冲区。LKey指本地内存。每个注册内存的LKey和RKey指向同一位置。LKey供本地RNIC访问内存，RKey提供给远程应用程序访问内存。

问：SGE代表什么？

答：分散聚集元素（Scatter Gather Element），分散聚集列表（Scatter Gather List，SGL）中的元素，用于引用非连续内存。

\----------

参考资料：SNIA. (2025). Everything you wanted to know about RDMA but were too proud to ask \[Webinar\]. Storage Networking Industry Association. https://www.snia.org/educational-library/everything-you-wanted-know-about-rdma-were-too-proud-ask-2025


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
