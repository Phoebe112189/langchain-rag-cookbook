---
eid: 4ac94d23a0548deb27e1def4aed0e25015a9fb12
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
存储技术未来演进：NVMe over Fabrics (NVMeoF）


众所周知，NVMe 是一个逻辑设备接口规范，NVM代表非易失性存储器（Non-Volatile Memory）的首字母缩略字，是固态硬盘（SSD）的常见的闪存形式。SSD 通常分为两类接口：SATA 和 NVMe。在需要兼容旧组件且性能不是首要考虑因素时，SATA 接口在新一代驱动器中依然可用。SATA 诞生于2000年，原本是为配备旋转盘片和磁头的传统硬盘设计的。


虽然这类设备能够提供稳定的数据吞吐量，但由于包含大量机械组件，每次读/写操作都会带来很明显的延迟。这些硬件上的局限也制约了SATA接口规范和其整体性能。


**相关阅读：**

*   [NVMe over Fabric网络技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736657&idx=1&sn=95969d2a1f04bc94b831904a80883a07&chksm=83e8ce70b49f47668a7422faff962702b4034dd0c1eedb62848ec96790b9b9b2c11d2bd7f469&scene=21#wechat_redirect)

*   [NVMe over Fabric存储网络技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731145&idx=1&sn=7fca88996e9515f46124ea1ea8eda373&chksm=83e934e8b49ebdfece0b2082bd98ac679266662f4aa127774dad152ef0ad8615d548749f4a6d&scene=21#wechat_redirect)

*   [深入剖析NVMe Over Fabrics](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729655&idx=2&sn=5d0c52c98424d3a015b6e9f904e23d82&chksm=83e92ad6b49ea3c0fd1118a635bcc1dab8811d51e8ecf880da0659d3905e66c658ec6494d9a4&scene=21#wechat_redirect)

*   [NVMe over RoCEv2网络技术要求和测试规范](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728792&idx=1&sn=19085cf434c75b72d7ac2c00b9b41ed2&chksm=83e92f39b49ea62f8bae586197dcda6bc959b1e3b108493197d8e7268f1f0334bbfe87d09d75&scene=21#wechat_redirect)

*   [NVMe over Fabric协议和I/O流程](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721245&idx=1&sn=9fd246334425b29bf1a39d0914b22163&chksm=83e90dbcb49e84aafd63699d55e543d07ffff57a1a00bcb05e5b6c0fe83f7e22c5b01da0fc4d&scene=21#wechat_redirect)

*   [NVMe Over Fabrics架构概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650720179&idx=1&sn=be0298f2df3d72e003ba082e7641492b&chksm=83e901d2b49e88c4e9b2ffbc88f6ff7e871cb68586aea9728ccc1069457ee96f069a7e3a8728&scene=21#wechat_redirect)

*   [NVMe over Fabric诞生记——RDMA篇](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719365&idx=1&sn=ad4620bf7a6b338ac03a63575a6fed28&chksm=83e902e4b49e8bf261eee4f36fb743ac878549df1670960959d597eb51501cb0852e054939aa&scene=21#wechat_redirect)

*   [一文浅析NVMe over Fabric技术发展简史](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719203&idx=1&sn=02b5d58466101ec45369879ad58fa1fe&chksm=83e90582b49e8c9483304a336e56d5c145fa617a604aede1f50515d1697725a19bbe9b4eb299&scene=21#wechat_redirect)


对于企业级应用，SAS 接口通常作为SATA的替代选择，两者都是ATA和SCSI接口的进化版，它们都利用串行链路发送既有命令。无论使用SAS还是SATA，都需要在CPU和磁盘之间配置硬盘驱动器控制器。


随着新一代固态硬盘的推出，其理论性能已接近甚至超越RAM，远超传统HDD，因此需要一种全新的访问接口来发挥其潜力。


**NVMe(Non-Volatile Memory Express)**


2011年，NVMe（非易失性存储器Express）接口应运而生。这一接口专为利用低延迟和高闪存性能而设计。其物理连接器则根据应用场景有所不同：在客户端设备上，由于无需热插拔且重量和空间更为关键，因此M.2尺寸是常见选择。而借助Thunderbolt 3接口，PCIe设备可作为USB-C可插拔设备连接，NVMe驱动器也常以这种形式出现（不过，只有当较新的USB标准支持超过SATA的带宽时，这样的设备作为NVMe驱动器才具有实际意义）。


NVMe驱动器确实具备作为PCIe扩展卡插入PCIe插槽的能力，但这种应用相对少见，因为它占用的是那些通常优先用于安装GPU卡的宝贵插槽。在计算服务器环境中，NVMe驱动器更为常见地以M.2（常作为启动设备使用）和U.2（专门用于数据存储）的形式呈现。


从设计角度来看，NVMe规范定义了一种简洁高效的协议，仅包含13条基础命令。为了最大化并行处理能力，这些命令可以在高达64K个I/O队列上执行，每个队列可容纳64K条命令。这种设计使得NVMe的性能远超SATA规范，高出近三个数量级。


图1：NVMe 命令集，来源：Saegate


**远程块存储协议**


就远程访问存储而言，有两种方法：NAS（网络附加存储）和 SAN（存储区域网络）。对于个人用户及小型团队来说，NAS 是一种理想的选择，而大型组织和企业则更倾向于采用 SAN。


NAS 通常用于小型家用文件服务器环境中，它通过一组用户友好的网络协议来挂载存储，最常见的是使用 NFS（网络文件系统）和 SMB（服务器消息块）协议来访问文件系统。NAS 的一个显著特点是它直接处理文件系统层，并充当文件服务器，这与 SAN 有着本质的区别。


相比之下，SAN 设备则专注于提供块存储服务，而将文件系统层的管理交由客户端负责。这就引出了一个问题：客户端是如何访问远程服务器上的块设备的呢？


在深入探讨之前，我们先来了解一下 SCSI（小型计算机系统接口），这是一个自20世纪80年代起就存在的存储访问标准。随着时间的推移，其命令集被广泛应用于多种新型协议，如 SAS（串行连接 SCSI）和 USB 连接 SCSI。在 SAN 中，SCSI 被用作远程访问块存储的协议。具体来说，SCSI 命令会被封装在网络协议中，并在 iSCSI 客户端（发起方）和具有存储资源的 iSCSI 服务器（目标）之间进行交换。实现这一功能的主要传输协议包括 TCP（在 iSCSI 中使用）和光纤通道协议（FCP），而 FCP 本身也可以进一步通过以太网（FCoE）进行封装。这种灵活性和兼容性使得 SAN 成为了大型企业级存储解决方案的首选。


图 2：SCSI 和 NVMe 作为远程块存储协议，来源：Piyush Gupta


iSCSI和NVMe均被用作远程访问块存储的协议，且两者均依赖于Fabric network（结构网络）作为主要的传输方式。这里的“Fabric network”是一个宽泛的概念，用于描述抽象的基础设施层。无论是通过本地网络连接还是利用隧道技术跨数据中心连接，设备的连接方式并不构成主要考量因素。关键在于主机期望网络能在带宽和延迟方面提供最佳性能，以确保数据传输的高效性和实时性。


**NVMe over Fabrics**


最初，NVMeoF是作为独立规范发布的，独立于 NVMe。然而，随着其成功的应用与实施，NVMeoF逐渐融入并成为了NVMe标准体系的重要一环。NVMeoF 的引入使得NVMe命令能够通过多种传输方式得以封装，进而将协议的可用性扩展至跨网络结构的主机与存储之间的数据传输。


这一概念与基于SCSI的协议（如iSCSI或iSER）有着异曲同工之妙。原本为本地存储访问设计的命令集，经过重新设计后，如今能够在存储服务器与主机之间通过网络进行通信。


与iSCSI相似，NVMeoF的发起方和目标方（即客户端和服务器）会建立连接并交换命令。虽然它们的NVMe堆栈主要以软件形式实现，但考虑到目标方通常需要为多个发起方提供服务，而发起方又可能需要访问多个分散的驱动器，因此可以通过将命令解封装转移至专用硬件（例如 DPU）来实现更好的性能。


与SCSI相比，NVMe协议支持并行I/O操作，无需进程间锁定，从而大大提高了效率。此外，NVMe还优化了会话交互：单次数据传输仅需一次往返和两次交互，相较于SCSI的两次往返和四次交互，极大地减少了交互次数。这些优势在NVMeoF中得到了充分体现，由于引入了网络延迟，减少往返时间成为了提升整体性能的关键因素。


**NVMe 传输的分类**


图 3：NVMe 传输的分类


首先我们介绍用于访问主机内本地存储的内存传输。这种传输方式通过本地总线与存储设备进行通信，设备通常与PCIe或其他本地总线技术（如Compute Express Link，简称CXL，或Advanced Extensible Interface，简称AXI）连接。


NVMeoF扩展了NVMe命令集在基于消息的传输中的应用。目前，RDMA和 TCP 传输由NVMe指定，光纤通道上的NVMe（FC-NVMe）则由INCITS（InterNational Committee for Information Technology Standards）组织管理。对于NVMe/TCP，发起方和目标方之间会建立TCP连接，NVM子系统通过此连接进行通信，交换NVMe/TCP协议数据单元。此TCP连接同时用于命令和数据的传输，通常由内核网络堆栈在软件中处理。虽然这种方法具有无需特殊网络配置的便利性，但由于软件处理的引入，它可能会导致性能下降并增加额外的计算资源需求。


相比之下，FC-NVMe利用光纤通道的可靠性、并行性和多队列功能，在现有的FC网络上提供高效的消息传输。与NVMe/TCP相比，FC-NVMe由于协议设计更为精简，因此在CPU开销方面表现更为优秀。


然而，值得注意的是，无论是NVMe/TCP还是FC-NVMe-2，它们均未充分利用能够加速RDMA的现代卸载网卡。为了弥补这一不足，NVMe标准特别指定了RDMA传输方式。RDMA允许数据在应用程序的内存空间与远程主机的内存空间之间直接传输，无需内核的介入。这不仅减少了CPU的开销，还降低了数据传输的延迟，为高性能存储访问提供了强有力的支持。


图4：RDMA绕过内核TCP/IP协议栈，来源：FS


**RDMA（远程直接内存访问）**


这里的核心概念在于应用程序（如使用 NVMe 的数据库）和设备（即 NVMe 驱动器）能够直接读取和写入网卡内存缓冲区，绕过传统的内核网络堆栈。


RDMA网络技术通常基于InfiniBand或以太网。InfiniBand是一个高性能的L2网络标准，RDMA是InfiniBand的一个核心功能。而以太网本身并不直接支持RDMA。


InfiniBand网络专为HPC（高性能计算）数据中心设计，提供高吞吐量、低延迟和QoS（服务质量）功能，它使用自己独有的链路、网络和传输协议。在InfiniBand网络中，RDMA数据包通过其特定的传输协议发送。然而，由于InfiniBand网络设备和NIC的供应商相对较少，基于以太网的RDMA解决方案在市场中更受欢迎。


要在以太网上实现RDMA，网络结构必须支持无损传输。标准以太网并不保证这一点，因此需要进行相应的增强或使用特定的上层传输协议。由于现代网络方法非常灵活，因此在硬件供应商的支持下，可以实现这一目标。


值得注意的包括：


*   融合以太网（RDMA over Converged Ethernet）上的RDMA（v1和v2）和iWARP在传输方式和特性上略有不同。

*   RoCEv1在以太网上使用IB网络层数据包，但由于没有使用IP封装，数据包无法在IP网络中路由。

*   RoCE v2在网络层使用UDP，允许数据包在IPv4或IPv6网络上进行路由。因此，RoCE v2有时被称为可路由RoCE（RRoCE）。

*   iWARP（Internet Wide Area RDMA Protocol）使用TCP作为传输层协议，它提供了固有的可靠性，因此无需对以太网层进行额外增强。然而，与RoCE相比，使用TCP会带来更多的开销和复杂性。


图5：常见RDMA实现的网络层比较，来源：FS


所有这些技术共存，并各自提供不同的优势。在数据中心环境中，为了实现最佳性能，InfiniBand 或 RoCE 通常是首选。在某些特定场景中，专用集群网络也能作为一个可行的网络解决方案。而在 DCB 配置复杂或需要跨越公共互联网部署时，iWARP 技术可能更为合适。


**小结**


NVMeoF 的概念是基于SCSI规范逐步发展而来的。尽管旧有的技术已被证明是可靠且实用的，但随着固态硬盘的广泛应用，人们对更为高效的协议需求日益增长。直接比较不同的协议可能较为复杂，因为不同的应用程序有不同的需求。因此，寻找一个同时支持 NVMe 和 SCSI over RDMA 的设备成为了一个挑战。然而，无论采用何种传输方式，NVMeoF 无疑是当今SAN网络中的领先技术。


原文链接：

https://codilime.com/blog/understanding-nvme-over-fabrics-nvmeof/

来源：SDNLAB

**相关阅读：**

*   [InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)

*   [英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

*   [一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

*   [RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

*   [GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

*   [关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

*   [工业交换机研究框架（2024）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746932&idx=1&sn=829784d2851997f0e2415c24655a7701&chksm=83e8f655b49f7f434d84a7c97c4362debe1fc3d69e113c5ae3e6957d0665232fae6ad441c8d9&scene=21#wechat_redirect)

*   [中国交换机行业短报告（行业概况、分类、架构、市场规模、竞争格局 、产业链等）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745882&idx=1&sn=56b06fc4ec1f8ebe5c9d496a4b3623ac&chksm=83e8ea7bb49f636dceabc3d070b0df3821ed1750431ae395bf10fa78bfabe0ffdf1462a4504c&scene=21#wechat_redirect)

*   [聊聊AI需要什么样的交换机？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745256&idx=1&sn=c9f4806e48bf2ad80846d7b47de02af2&chksm=83e8efc9b49f66dfe801be2e75bec13c3298e5c2590a0138669b437fc6530a3c95ade35ea92c&scene=21#wechat_redirect)

*   [2023年以太网交换芯片行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745243&idx=1&sn=75c3034d8d525420d9ebc06e603e72ac&chksm=83e8effab49f66ec3399e884b20b5c5bff8e493ad2759e2251710736f345124faff29891f05e&scene=21#wechat_redirect)

*   [交换机行业分析（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744465&idx=1&sn=94a51ca7693309f6d315d3588b44585d&chksm=83e8e0f0b49f69e6c3063164632419d2c73d0b519cbe1a44112a28e36de3316183e624aa9de8&scene=21#wechat_redirect)

*   [干货：聊聊交换机和AI有什么关系？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741408&idx=1&sn=aebec1e2d114bef363a60e8e65a542ce&chksm=83e8dcc1b49f55d7bb5f281e41cf4833ae989fb0a3906eb2dc9136f5ddbd9aaeba734de75845&scene=21#wechat_redirect)

*   [交换机产业及厂商分析（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741331&idx=1&sn=bf97fbb59b78d0c7678d95478ebe8d23&chksm=83e8dc32b49f5524f966794ffe2a119cd2b8582409f7d67448d37030ca917e207b228d2d4f32&scene=21#wechat_redirect)

*   [核心交换机链路聚合、冗余、堆叠、热备份](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736866&idx=1&sn=cb63505f20e59ec815cce82624a816ea&chksm=83e8ce83b49f479556309d6d858fbd02861d9066b3335c0101c0bffa17edf71226ad94d854e6&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [面向E级计算的4款高性能处理器概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740548&idx=1&sn=6cfcceeff52b167cebd66fa52e8bbe66&chksm=83e8d125b49f5833adc3309c0002a0293f31256045e289203020a78aaa389042333b79c3e039&scene=21#wechat_redirect)

*   [基于鲲鹏处理器的高性能计算实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739375&idx=1&sn=afccb02deaeb007623e5a5ead7cf4b7f&chksm=83e8d4ceb49f5dd88d512c53aa0a487a039613c8f6e2525bab87423ec64b4456e9ec95ec593e&scene=21#wechat_redirect)

*   [高性能计算关键组件核心知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739369&idx=1&sn=a3f83234fc0fcd4e09d711a22c5c67b6&chksm=83e8d4c8b49f5dde138fe7608a95f4c8d10bc0d72534a6bc99d3c83f60561c0bd46d9a3d7a39&scene=21#wechat_redirect)

*   [一文全解高性能制造仿真技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738975&idx=1&sn=ab3fe53331bbd94cbd6c1fb78ef759be&chksm=83e8d77eb49f5e68618ec0145735877fe9e9a9f29932cd080c2b97f7a0c0ac3af10c29c58475&scene=21#wechat_redirect)

*   [高性能计算：RoCE技术分析及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736522&idx=1&sn=27986044f31655a68b05d390fc74b720&chksm=83e8c1ebb49f48fd4e550e3f86b8e497d33964edc830ba47d05e3b6262a97bbb2170edbfdec8&scene=21#wechat_redirect)

*   [高性能计算：谈谈被忽视的国之重器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735930&idx=1&sn=22157992ad27ee0d3065f318e5623f95&chksm=83e8c35bb49f4a4d16dc3ad99a3b92e8ddeb5437c9e2c43d1cd2717b9f3839b7c4229d5c52b1&scene=21#wechat_redirect)

*   [高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)

*   [高性能网络全面向RDMA进军](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650734046&idx=1&sn=0d247e5b0d01b4ba72d5c76ad7eca354&chksm=83e93bbfb49eb2a95f869dd5c2414095cce0e530a851610ea014ce983c45a8157577cad6fb76&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
