---
eid: 98580964c92cf134be8c3799006321a9829353a7
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
深入剖析：RDMA在高速网络的应用与实现方式


远程直接内存访问（RDMA）作为超高速网络内存访问技术的领军者，彻底颠覆了传统程序对远程计算节点内存资源的访问模式。其卓越性能的核心在于巧妙地绕过了操作系统内核层（如套接字、TCP/IP协议栈）对数据传输的干预，实现了网络通信范式的革新性跃迁。这一战略性的架构优化有效地减轻了与内核操作相关的CPU开销，使得数据可以直接从一个节点的网络接口卡（NIC）内存读写至另一个节点，这种硬件设备在特定场景下也被称为主机通道适配器（HCA）。

**相关阅读：**

**[初识RDMA网络传输技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740326&idx=1&sn=089910b94e30a4917d98809e22583d4a&chksm=83e8d007b49f5911f64621f4d02bfbafd30d22935e695714cbe0f9653d151d6e7036f5e079e1&token=520391728&lang=zh_CN&scene=21#wechat_redirect)**

[InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)

[英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

[一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

[RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

[GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

[InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

[一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

[关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

[**InfiniBand与RoCE对比分析：AI数据中心网络选择指南**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247517803&idx=1&sn=0cc2da78dec2f560254b17d9594a50b7&scene=21#wechat_redirect)


在硬件实现方面，RDMA技术主要依托三种关键技术手段得以具体实施：InfiniBand、RoCE和iWARP。其中，InfiniBand与RoCE两种技术因其出色的性能表现及广泛应用，已被前沿技术专家广泛认可为行业主流选择。通过这两种技术，特别是在训练大型模型等对带宽和延迟有严苛要求的应用场景中，能够充分利用RDMA所赋予的高效低延迟特性构建高性能的高速网络系统，从而显著提高数据传输效率，并整体上优化系统的运行性能。

揭秘InfiniBand：卓越带宽的巅峰之作
----------------------

目前，InfiniBand生态系统已经覆盖了100G和200G高速传输的主流技术。在这其中，增强数据速率（EDR，100G）和高数据速率（HDR，200G）成为该领域的一些专有名词。InfiniBand技术正迅速演进。

尽管InfiniBand拥有出色的性能，但由于其昂贵的成本，它经常被很多IT专业人士忽视，导致其在一般应用中的普及率相对较低。然而，在各大高校和科研机构的超级计算机中心，InfiniBand几乎成为不可或缺的标配，尤其是对于支持关键的超级计算任务而言。

与传统交换机不同，InfiniBand网络采用了独特的“胖树”网络拓扑结构，以确保任意两个计算节点之间的网络卡能够实现无缝通信。这种胖树结构包括两个层次：核心层负责流量转发并与计算节点分离，而接入层则连接各类计算节点。

在实施InfiniBand网络中的胖树拓扑时，其高昂的成本主要源于具有36个端口的汇聚交换机。其中，一半的端口必须连接到计算节点，而另一半则需要与上层核心交换机相连以实现无损通信。值得注意的是，每根电缆的价格大约为1.3万美元，并且为了保证无损通信，冗余连接是必需的。


正如俗话所说：“一分钱一分货”，这正是InfiniBand的真实写照。毫无争议地，它提供了无与伦比的高带宽和低延迟。根据维基百科的资料，相比以太网，InfiniBand的延迟显著更低，分别为100纳秒和230纳秒。这卓越的性能使得InfiniBand成为全球顶尖超级计算机中不可或缺的核心技术之一，受到微软、NVIDIA等行业巨头以及美国国家实验室的广泛采用。

释放RoCE潜力：经济高效的RDMA解决方案探索
------------------------

在计算机网络技术领域中，RoCE（以太网融合上的RDMA）以其较高的性价比崭露头角，特别是在与成本高昂的InfiniBand等技术对比时。尽管RoCE并非低成本选项，但它为用户提供了更为经济的途径，在以太网上实现RDMA功能。近年来，RoCE技术迅速发展，并逐渐成为一种有竞争力的InfiniBand替代方案，尤其在对成本控制要求严苛的应用场景中表现突出。

然而，尽管具备性价比优势，要借助RoCE实现真正的无损网络仍面临挑战，整体网络成本难以低于采用InfiniBand方案的50%。

解锁大规模模型训练潜能：GPUDirect RDMA的关键作用
-------------------------------

在大规模模型训练的过程中，节点间通信的成本至关重要。通过整合InfiniBand与GPU技术，GPUDirect RDMA这一颠覆性解决方案应运而生。该创新技术使得不同计算节点间的GPU能够直接进行数据交互，无需经过内存和CPU层级。简而言之，两个节点上GPU之间的复杂通信过程可直接经由InfiniBand网络接口卡完成，从而绕过了传统路径中必须通过CPU和内存的传输步骤。

在大规模模型训练背景下，GPUDirect RDMA的重要性尤为显著，因为模型通常存储于GPU内存中。传统的将模型复制至CPU并进一步传输至其他节点的过程耗时颇多，而使用GPUDirect RDMA则可以实现GPU间的直接信息交换，大幅度提升大规模模型训练的效率和性能表现。


优化大型模型网络架构：战略配置策略分析
-------------------

在大型模型应用领域，要获得最佳性能，关键在于精密配置，特别是当GPU与InfiniBand网卡协同工作时。这里参考了合作伙伴NVIDIA推出的DGX系统，它倡导了一种GPU与InfiniBand网卡一对一配对的设计理念，并树立了行业标杆。在此架构下，一个标准计算节点能够集成9个InfiniBand网络接口控制器（NIC），其中一个用于连接存储系统，其余8个则分别对应单个GPU卡。

虽然这种配置方式理论上最为理想，但其成本相对较高，因此有必要探寻更具性价比的替代方案。一种有效的折衷策略是采用1:4的InfiniBand网卡与GPU卡的比例。

实际部署中，GPU和InfiniBand网卡均通过PCI-E交换机进行互联，一般情况下每个交换机可支持2块GPU。理想的状况是每块GPU都能精准分配到专属的InfiniBand网卡资源。然而，当两块GPU共享同一个InfiniBand网卡和PCI-E交换机时，会由于对共享资源的竞争而产生挑战。


InfiniBand网卡的数量直接影响着竞争程度及节点间通信效率，这一点可以通过附带图表生动展示。值得注意的是，在仅配备一块100 Gbps网卡的情况下，带宽可达12 GB/s，随着网卡数量增加，带宽几乎呈现线性增长趋势。设想一下，如果采用8块H100 GPU卡搭配8块400G InfiniBand NDR卡的配置方案，则能带来极为震撼的数据传输速率。


为每块GPU配备一张独立的网卡是最理想的配置情况：这样可以最大限度地减少资源争抢，提高节点间的通信效率和整体性能表现。


构建卓越：大型模型网络架构的轨式优化设计
--------------------

在大规模模型运算的前沿领域，构建卓越性能的关键在于精心设计一套定制化的“轨式”网络拓扑结构，该结构是对传统高性能计算（HPC）中胖树架构的一种革新与优化。


此架构示意图生动展示了基础版胖树拓扑与经过轨式优化后的对比。系统内核心组件包括两台MQM8700系列HDR（高数据速率）交换机，它们通过四条HDR电缆实现高速互联，确保了极高的带宽和低延迟通信。每个DGX GPU节点装备了九块InfiniBand（IB）网卡，这些网卡在图中标注为主机通道适配器（HCAs），以满足不同功能需求。

其中特别指派一块IB卡作为存储连接专用接口（Storage Target），其余八块则专为大规模模型训练任务提供服务。具体布线策略如下：HCA1、HCA3、HCA5以及HCA7分别对接至第一个HDR交换机，而HCA2、HCA4、HCA6及HCA8则对应地与第二个交换机建立链接，以此形成了一种对称且高效的多路径传输体系，有力支撑了大规模并行计算环境下复杂模型的高效训练和数据交换。


为了营造高效流畅的网络环境，建议采用如图所示的全无阻塞、深度优化的轨式网络拓扑结构。在该设计中，每个DGX GPU节点均配备了八个InfiniBand (IB) 网卡，且每一个网卡都直接对接到一个独立的交换机单元，这些被称作叶交换机的设备总计部署了八台。连接布局极其精细：例如，HCA1与第一台叶交换机相连，HCA2与第二台相接，以此递增模式确保每张网卡都能专享一条高速链路。

后续的网络架构图清晰地揭示了底层细节，其中两台绿色标识的交换机代表脊交换机，它们负责实现四台蓝色标识的叶交换机之间的高速互联。整个系统通过80条线缆将蓝色和绿色交换机紧密耦合在一起，而蓝色叶交换机则策略性地设置于下层，直接与计算节点建立物理连接。

这种配置的核心优势在于其出色的可扩展性和低延迟特性，它能有效消除潜在的数据传输瓶颈，确保每一张IB卡都能够以最优速率与网络中的任何其他IB卡进行直接通信。这意味着任意GPU能够以前所未有的效率实现无缝、实时的远程内存访问，从而极大地提升了大规模并行计算环境中GPU间的协同工作效率。


在追求高性能且零损失的复杂网络环境中，选用InfiniBand或RoCE作为基础架构的核心决策应紧密贴合您的特定应用需求和现有设施条件。两者皆为业界翘楚，凭借低延迟、高吞吐量以及对CPU资源的极低占用率，在高性能计算（HPC）领域中展现出了卓越的适应性。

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
