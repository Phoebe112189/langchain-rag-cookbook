---
eid: d3a5fe2b6a67ed5b21b51918606b82ab98205c00
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
RDMA数据传输与负载均衡技术
===============


在生成式大模型训练中，服务器之间需要频繁地进行大量数据的传输和交换。传统的传输控制协议/互联网协议（TCP/IP） 在数据传输的过程中需要在用户空间与内核空间之间多次拷贝，降低了数据传输效率。相比之下，RDMA允许应用程序直接访问远程节点的内存，不经过内核，具有高吞吐、低延迟、无CPU占用等优点，可提升模型训练效率，更为适合生成式大模型训练。

**相关阅读：**

*   **[初识RDMA网络传输技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740326&idx=1&sn=089910b94e30a4917d98809e22583d4a&chksm=83e8d007b49f5911f64621f4d02bfbafd30d22935e695714cbe0f9653d151d6e7036f5e079e1&token=520391728&lang=zh_CN&scene=21#wechat_redirect)**

*   [InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)

*   [英伟达Quantum-2 Infiniband平台技术A&Q](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510133&idx=1&sn=6fc630ae5c11d680f3c224a5db7d0571&chksm=faa2507fcdd5d969ca578b27a414a93da4ddde464efb7741514d109c655bb6ad9e4a6336899e&scene=21#wechat_redirect)

*   [一颗Jericho3-AI芯片，用来替代InfiniBand？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508114&idx=1&sn=0119183534ceb14642a309a3bb854816&chksm=faa25898cdd5d18ed9bf725bc86bec470f94bf8cbd3f1c53eaa0e298d7bf883e1c799fe43ffc&scene=21#wechat_redirect)

*   [RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502818&idx=1&sn=098ea9fb709d23160862866739101a5a&chksm=faa233e8cdd5bafe29f8657943d4cb0ef2d1a58ed5096bae8a5d65f7c4dd4ee0f690b4f5f277&scene=21#wechat_redirect)

*   [GPU集群：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746941&idx=1&sn=f155bcaae02c4c9c0c97d1ab58598a60&chksm=83e8f65cb49f7f4ac27bea816c8344120a267a8cce49e166cd74b64da42982eb2645be38f99c&scene=21#wechat_redirect)

*   [InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746639&idx=1&sn=d12e2887add2d520f89bbc44221fe231&chksm=83e8e96eb49f60784eaa307da8d45c3a71940d9051ab152ba165beffcb5004080d5610dcde79&scene=21#wechat_redirect)

*   [一文了解InfiniBand和RoCE网络技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746445&idx=1&sn=f323ccd4c68aef2243f930207ad87411&chksm=83e8e82cb49f613a7bcd235ac3f155d6d40853fe0df8a2e1fe37f014cc4a95fb755679557cb1&scene=21#wechat_redirect)

*   [关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)

*   [**InfiniBand与RoCE对比分析：AI数据中心网络选择指南**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247517803&idx=1&sn=0cc2da78dec2f560254b17d9594a50b7&scene=21#wechat_redirect)

*   [NVMe SSD性能影响因素一探究竟（下）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745269&idx=1&sn=23a2f2904d74ffb3421e8061a6f84a2b&chksm=83e8efd4b49f66c2675fe4f418ee36981ac631ef72b54babfaf8fedafff533f10e6ad3df7e2e&scene=21#wechat_redirect)

*   [NVMe SSD性能影响因素一探究竟（上）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744514&idx=1&sn=a835729cd73c94e7eec3f42fe4525069&chksm=83e8e0a3b49f69b56d25d464c2bfcbeb514d0acf8a70aa7e7a693607ca0dd730db7180cd2656&scene=21#wechat_redirect)

*   [收藏：NVMe协议基础原理介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)

*   [NVMe技术基础知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730197&idx=1&sn=a32b39df0b33994743b0b9bf3a7f25bc&chksm=83e928b4b49ea1a2d0662838452ac96307337fe7f0557e23dceef30898740d32cba0eb97551c&scene=21#wechat_redirect)
    [](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)[基于RDMA/NVMe低时延存储系统设计](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736294&idx=1&sn=ebfad80545aa1639917f36432ae04e54&chksm=83e8c0c7b49f49d121a37a3809b5c3c7d2589cd41b78881436e5d2e17d8881bc51614cf001b3&scene=21#wechat_redirect)

*   [NVMe over Fabric网络技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736657&idx=1&sn=95969d2a1f04bc94b831904a80883a07&chksm=83e8ce70b49f47668a7422faff962702b4034dd0c1eedb62848ec96790b9b9b2c11d2bd7f469&scene=21#wechat_redirect)

*   [NVMe over Fabric存储网络技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731145&idx=1&sn=7fca88996e9515f46124ea1ea8eda373&chksm=83e934e8b49ebdfece0b2082bd98ac679266662f4aa127774dad152ef0ad8615d548749f4a6d&scene=21#wechat_redirect)

*   [NVMe网络协议发展趋势（附全文）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729147&idx=2&sn=f822df53569792fb45c5b2f8cd654a83&chksm=83e92cdab49ea5cc3b1587bd5e0b05f2790e6d97e1829ac488440e1202032e2f020bbbd8da0f&scene=21#wechat_redirect)

*   [NVMe技术开启SAN存储革命](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729487&idx=2&sn=685e85c7617b230236aa712338a10b1a&chksm=83e92a6eb49ea37826e7a7cbc3c180f37a0403f63b59a779fe707bb08d5389067cf380bca1f7&scene=21#wechat_redirect)

*   [最详尽的NVMe/TCP技术疑问解答](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721178&idx=1&sn=750956d3c2d89f58031d6fb44f95da7c&chksm=83e90dfbb49e84edad6f3e312ef3f970d3f616e05a62d7e67f43341904f1cebc53e01c1137d3&scene=21#wechat_redirect)

*   [NVMe over RoCEv2网络技术要求和测试规范](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728792&idx=1&sn=19085cf434c75b72d7ac2c00b9b41ed2&chksm=83e92f39b49ea62f8bae586197dcda6bc959b1e3b108493197d8e7268f1f0334bbfe87d09d75&scene=21#wechat_redirect)


RDMA 主要包括 3 种类型协议：InfiniBand （简称IB）、基于以太网的 RDMA（RoCE）以及基于TCP/IP协议栈的RDMA（iWARP）。3种协议都符合 RDMA 标准，使用相同的上层接口，具体如图所示。

IB 从链路层到传输层定义了一套全新的层次架构，是为高性能计算设计的专用技术。IB 在部署时需要专用设备，如 IB 专用交换机、IB 专用网卡、IB专用线缆等，无法与现有的以太网设备兼容。相比于传统以太网，IB具备高带宽、低延迟的数据传输能力以及无损网络的特征，可满足大型数据中心和超级计算中心对高性能网络的需求。但是，IB 体系独立封闭，采购维护成本高昂，现阶段主要被用于高性能计算领域，如超级计算机、数据中心和科学研究机构等。

现网中部署着大量基于以太网的产品。为了扩大RDMA的应用范围，IB行业协会 （IBTA） 组织定义了基于以太网（Ethernet） 的RoCE技术标准，允许在不依赖IB专用硬件的情况下使用RDMA。

RoCE通过扩展以太网协议栈，使标准以太网设备支持RDMA操作，实现了高性能远程内存访问与以太网易用性和广泛部署特点的结合。现阶段RoCE有两个主要版本：Ro‐CEv1和RoCEv2。RoCE v1发布于2010年，是基于以太网链路层实现的RDMA协议，但由于它不支持路由，也没有拥塞控制机制，难以在数据中心规模使用。RoCEv2 版本是对RoCEv1版本的重大改进，它基于以太网的用户数据报协议（UDP）。RoCEv2支持路由，并且定义了基于显式拥塞通知（ECN）/拥塞通知报文 （CNP） 的拥塞控制机制。相同场景下，RoCE虽然较IB性能有所降低，但是因其性价比更高，目前已经在一些超大规模数据中心商用部署。


iWARP 是国际互联网工程任务组 （IETF） 提出的基于TCP的RDMA协议。由于TCP是面向连接的可靠协议，这使得iWARP在面对有损网络场景时相比于RoCEv2和IB具有更好的可靠性。但是大量的TCP连接会耗费很多的内存资源，另外TCP复杂的流控等机制会导致性能问题，限制了其应用范围，现阶段并未大规模使用。

综上所述，IB 在高性能计算领域表现出色，可提供卓越的性能、低延迟和可扩展性，目前在高性能计算领域占据较大优势。相比之下，RoCE则更容易集成到现有以太网基础设施中，并具有较低的成本，是现阶段大模型训练网络的主流方案。

2023 年，由众多云计算和网络科技巨头组成超以太联盟，针对IB的封闭生态和原有RoCE的不足，提出了下一代人 工 智 能 （AI） 和 HPC 网 络 的 协 议：超 级 以 太 网 传 输（UET。基于 IP 和以太网进行设计，在基于多路径和数据包喷洒负载均衡、Incast管理机制、高效的速率控制算法、允许乱序数据包传递的应用程序编程接口 （API） 等方向进行了创新，以减少针对特定网络和负载对拥塞算法的复杂参数调优，支持百万节点的大规模网络扩展。

RDMA 的大规模组网通常采用基于 Fat-Tree 的 Clos 架构。基于Fat-Tree的Clos架构的基本理念是使用大量的商用交换机，在服务器之间构造出多个等价路径，交换机对流进行ECMP实现负载均衡，进而形成大规模的无阻塞网络。

与传统数据中心的流量分布不同，大模型训练网络中多为大象流，数量相对较少。这使得传统的ECMP存在哈希极化现象，即多个流可能分配到同个链路上，负载不均造成流冲突。同时，由于ECMP还是一个无状态的局部决策，不关心不同流的大小差异，在流数目不多且大小流长尾严重时，容易造成多条路径中某些路径拥塞而另一些路径空闲，从而造成带宽浪费和影响传输效率。因此，负载均衡是大规模AI集群网络面临的又一挑战。针对ECMP存在问题，有以下两种负载均衡优化方案：

第1种方案是改变流的属性，把流分散到多个等价路径上。在交换机ECMP不变的情况下，改变流的标签，或增加流的熵（将流分割成更小的流或基于报文头的其他位置字段做哈希），让流变得更多从而能通过哈希散开。代表性方法有PLB，在主机端利用拥塞探测感知拥塞的流，对拥塞流的流标签进行更改，引导交换机对流进行重新等价多路径ECMP/加权多路径 （WCMP） 哈希，从而为拥塞流选择新路径。

第2种方案是基于网络状态的流量调优。通过实时收集网络拓扑和流量等信息，由集中软件定义网络（SDN）控制器为每条流计算出最优路径，或由交换机进行自适应路由选择，包括集中式流量工程、自适应路由技术和网络级负载均衡技术等。

1） 集中式流量工程：SDN控制器实时收集网络拓扑和任务放置信息，基于约束最短路径算法为各个流计算最优路径。

2） 网络级负载均衡技术：根据大模型训练的流量特征，综合网络拓扑等整网信息，计算出最优的流量转发路径。

3） 自适应路由技术：交换机根据出口队列负载评估拥塞情况，为每个数据包选择最不拥塞的端口进行数据传输，以实现负载均衡。由于同一流的不同数据包可能由不同网络路径传输，到达目的节点时可能出现乱序，因此需要网卡侧在RoCE传输层完成对无序数据的转换，再将有序数据传递给应用程序。

此外，目前一些研究也指出：原生RoCE协议中规定数据包顺序到达的设计弊端是制约负载均衡的关键因素。未来应从根本上改进传输协议，采用数据包喷洒等技术，使得数据包可以通过多路径顺序传输，然后再利用可编程交换机或智能网卡重新对数据包排序，以充分利用网络的多个可用路径实现负载均衡。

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
