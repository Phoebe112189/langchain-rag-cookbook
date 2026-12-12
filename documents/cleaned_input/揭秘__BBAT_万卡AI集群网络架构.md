---
eid: 1e3e44663a849fe861bca4b5f1cd38b3524b893c
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
揭秘：“BBAT”万卡AI集群网络架构
===================


随着大模型从千亿参数的自然语言模型向万亿参数的多模态模型升级演进，超万卡集群亟需全面提升底层计算能力。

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


   **字节megascale集群网络**


注：该拓扑图是字节上一代网络拓扑，新一代架构类似，交换机及接口速率翻倍提升

网络拓扑集群规模宏大，集成了超过10,000个GPU，依托一个精心设计的三层类CLOS网络架构实现高效互联。该网络的核心在于采用Broadcom Tomahawk 5芯片自研中心交换机，每颗芯片性能为51.2Tbps带宽，并集成64个800Gbps高速端口。网络架构中，每层交换机均维持1:1的收敛比，即32个端口专用于下行链路，另32个端口则负责上行链路，确保高带宽与低延迟并存。这一设计使得集群内任意节点均能在极少的网络跳数内实现无缝通信。

每台服务器配置了八个400Gbps网络接口卡，通过多轨方式连接至八个独立的ToR（Top of Rack）交换机，形成高效的ToR交换机群组。值得注意的是，ToR交换机利用先进的AOC（Active Optical Cable）技术，将单个800G下行端口灵活分割为两个400G端口，以优化资源利用。

在三层架构中，Spine交换机配置32个下行端口，专门服务于ToR交换机；而Core交换机则拥有64个下行端口，用于连接Spine交换机。具体而言，每个ToR-group（包含8个ToR交换机）能够支持接入64台服务器（即512张GPU）。进一步地，一个Spine-block由32个Spine交换机组成，每个Spine交换机全连接至所有ToR交换机，覆盖4个ToR-group，总计支持2048张GPU。最终，Core-pod通过Core交换机的64个端口连接两个Spine-block，实现高达4096张GPU的聚合能力。多个Core-pod通过Core交换机全互联，共同构建出超大规模的万卡级GPU集群。

为优化网络性能，实施了精细的路由设计与流量调度策略，有效减少ECMP（等价多路径）哈希冲突。得益于上行链路带宽是下行链路的两倍，交换机级别的设计进一步降低了冲突概率。同时，策略性地安排数据密集型训练任务在同一ToR交换机下运行，不仅大幅减少了通信跳数，还进一步降低了ECMP哈希冲突的风险。

在拥塞控制方面，我们创新性地融合了Swift与DCQCN算法的优势，开发出一种新型拥塞控制机制。该机制结合了往返时间（RTT）的精确测量与显式拥塞通知（ECN）的快速响应能力，既提升了网络吞吐量，又有效减轻了与PFC（优先级流控制）相关的拥塞问题，确保了网络的高效稳定运行。

   **百度HPN网络**


百度HPN网络采用了创新的HPN-AIPod架构，该架构基于8导轨设计，构建了一个3级无收敛（即收敛比为1:1）的CLOS网络拓扑。在这一架构中，每台服务器配置了8张高性能网卡，每张网卡均独立连接至一个TOR（Top of Rack）汇聚组的8个TOR交换机上，从而实现了高度灵活且高效的网络连接。这种设计使得每个TOR汇聚组能够支持的最大GPU数量达到512张（即888的配置）。

进一步地，8个Leaf交换机作为汇聚层的核心组件，通过8个独立的通道向上连接至不同的网络层级。在每个通道内部，Spine交换机与Leaf交换机之间实现了full mesh全互联，确保了通道内的高效数据流通。通过这种设计，整个集群的最大GPU支持能力可超过16,000张，极大地提升了网络规模和扩展性。

尽管主要的网络通信流量通常集中在同一通道内，但跨通道通信的需求仍然存在。为了解决这个问题，百度HPN网络引入了SuperSpine交换机，它将不同通道的Spine交换机连接起来，形成了一个跨越所有通道的互联网络。这一设计不仅打破了通道间的壁垒，还进一步增强了整个集群的通信能力和容量。

在路由选择方面，百度HPN网络采用了联合亲和性调度和DLB（动态负载均衡）技术，以有效解决交换机哈希冲突问题。通过智能的路由选择和负载均衡策略，网络能够确保数据包在网络中的高效传输，同时降低延迟和丢包率，为用户提供更加稳定、可靠的网络服务，针对数据包的乱序问题则是通过网卡的重排序能力来解决。

   **阿里HPN7网络**


阿里HPN7网络采用了创新的两层双平面架构，摒弃了传统的三层CLOS架构，实现了单个Pod内对高达15,000个GPU（即万级GPU）的高效互联。该网络拓扑中，每个Pod精心划分为15个segment，每个segment集成了1024张主GPU与64张备用GPU，以确保高可用性和可扩展性。

每台服务器均配备了先进的9个NIC（1个前端网卡+8个后端网卡），其中每个NIC支持2×200Gbps的超高带宽。特别地，一个NIC（即NIC0）专用于前端网络连接，而其余八个NIC则全力支撑后端网络，确保LLM（大型语言模型）训练期间的数据洪流得以顺畅流通。这八个NIC通过2\*8=16个端口与16个ToR（Top of Rack）交换机实现全连接，极大提升了数据交换的灵活性和效率。

HPN7网络使用阿里自研51.2Tbps以太网单芯片交换机，这些交换机在Tier1层级中配置了128个活动200Gbps下行端口与8个备份端口，以及60个上行400Gbps端口，实现了接近1:1的超额认购比（精确为1.067:1），有效保障了网络资源的充分利用与高效管理。

为了进一步提升整体集群容量，HPN7网络在Tier1之上增设了Core层（收敛比15:1），通过该层将多个Pod紧密连接，构建出强大的第三层网络架构。这一设计不仅增强了网络的可扩展性，还为实现更大规模的GPU集群提供了坚实的基础。

在路由选择方面，HPN7网络部署了先进的主机-交换机协作系统，该系统能够确保所有主机实时掌握最新的链路状态信息，并据此计算出正确的不相交路径，从而有效避免网络拥堵和哈希冲突。

此外，HPN7网络还实现了一套简单而高效的应用层负载均衡方案，以最大化RDMA连接的利用率。该方案通过为每个连接维护一个计数器来监控当前活动工作队列元素（WQEs）中的总字节数，从而精准评估连接的拥塞状态。一旦发现连接拥塞，系统将自动调整工作队列的消耗速度，以确保网络的平稳运行。

   **腾讯星脉2.0网络架构**


腾讯在RoCE技术基础上，全面升级并推出了星脉网络计算架构2.0版本。该架构集成了腾讯自主研发的网络设备与高性能AI算力网卡，同时引入了创新的TiTa和TCCL网络协议，专为超大规模（超过10万张GPU）的组网需求设计。相较于前代，星脉2.0的网络通信效率实现了60%的显著提升，直接推动大模型训练效率提升20%，展现了卓越的性能优势。

在网络拓扑层面，星脉2.0采用了高效的Fat-Tree架构，单个集群即可支持高达1.6万个计算节点（总计超过10万个GPU），充分满足大规模计算需求。每个计算节点由一台服务器构成，内置8个GPU及8张400Gbps高速网卡，提供总计3.2Tbps的通信带宽，确保数据传输的极致流畅。

整体架构精心划分为Block-Pod-Cluster三级结构，以实现灵活高效的资源管理。Block作为最小单元，包含256个GPU，为基础计算单元提供坚实支撑；Pod则代表典型的集群规模，由16至64个Block组成，灵活适应不同规模的计算需求；而Cluster作为最高层级，最大可支持16个Pod，即涵盖65,536至262,144个GPU，展现出强大的扩展能力和计算潜力。

在拥塞控制方面，星脉2.0搭载了腾讯自主研发的TiTa协议2.0版本，该协议实现了从交换机到端侧网卡的迁移，并引入了先进的主动拥塞控制算法。这一算法能够智能感知网络状态，主动调整数据包的发送速率，有效预防网络拥堵的发生。同时，通过拥堵智能调度机制，实现网络拥塞的快速自愈，确保网络环境的持续稳定与优化，为大规模计算任务提供可靠保障。

本文内容参考： 竹言见智《Meta、BAT、字节、零一万物万卡集群构建汇总》，转自：牛逼的IT。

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
