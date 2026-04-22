---
eid: 4170a26cba61a277ce46514b4a545ffcc9e2a170
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
AI算力网络，为什么需要RDMA？
=================


------------------------------------------------------------------------------------------------------------------------------------------------------------------

过去，RDMA的主要应用领域是高性能计算（HPC）。那时，大部分HPC建设的重点在于超级计算项目，在云计算和企业数据中心的应用并不广泛。然而，情况在2022年末发生了变化，随着AI/ML成为重点投资领域，数据中心的开支迅速向AI/ML倾斜。


这一转变的速度和规模是前所未有的，到了2023年底，RDMA基础网络的部署速度甚至超过了2022年和2021年的总和。这次激增让RDMA技术迅速普及，成为了AI/ML领域扩张的关键支撑。650 Group预计，**到 2028 年，RDMA 网络市场规模将超过 220 亿美元。**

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

[NVMe SSD性能影响因素一探究竟（下）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745269&idx=1&sn=23a2f2904d74ffb3421e8061a6f84a2b&chksm=83e8efd4b49f66c2675fe4f418ee36981ac631ef72b54babfaf8fedafff533f10e6ad3df7e2e&scene=21#wechat_redirect)

[NVMe SSD性能影响因素一探究竟（上）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744514&idx=1&sn=a835729cd73c94e7eec3f42fe4525069&chksm=83e8e0a3b49f69b56d25d464c2bfcbeb514d0acf8a70aa7e7a693607ca0dd730db7180cd2656&scene=21#wechat_redirect)

[收藏：NVMe协议基础原理介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)

[NVMe技术基础知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730197&idx=1&sn=a32b39df0b33994743b0b9bf3a7f25bc&chksm=83e928b4b49ea1a2d0662838452ac96307337fe7f0557e23dceef30898740d32cba0eb97551c&scene=21#wechat_redirect)
[](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)[基于RDMA/NVMe低时延存储系统设计](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736294&idx=1&sn=ebfad80545aa1639917f36432ae04e54&chksm=83e8c0c7b49f49d121a37a3809b5c3c7d2589cd41b78881436e5d2e17d8881bc51614cf001b3&scene=21#wechat_redirect)

[NVMe over Fabric网络技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736657&idx=1&sn=95969d2a1f04bc94b831904a80883a07&chksm=83e8ce70b49f47668a7422faff962702b4034dd0c1eedb62848ec96790b9b9b2c11d2bd7f469&scene=21#wechat_redirect)

[NVMe over Fabric存储网络技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731145&idx=1&sn=7fca88996e9515f46124ea1ea8eda373&chksm=83e934e8b49ebdfece0b2082bd98ac679266662f4aa127774dad152ef0ad8615d548749f4a6d&scene=21#wechat_redirect)

[NVMe网络协议发展趋势（附全文）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729147&idx=2&sn=f822df53569792fb45c5b2f8cd654a83&chksm=83e92cdab49ea5cc3b1587bd5e0b05f2790e6d97e1829ac488440e1202032e2f020bbbd8da0f&scene=21#wechat_redirect)

[NVMe技术开启SAN存储革命](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729487&idx=2&sn=685e85c7617b230236aa712338a10b1a&chksm=83e92a6eb49ea37826e7a7cbc3c180f37a0403f63b59a779fe707bb08d5389067cf380bca1f7&scene=21#wechat_redirect)

[最详尽的NVMe/TCP技术疑问解答](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721178&idx=1&sn=750956d3c2d89f58031d6fb44f95da7c&chksm=83e90dfbb49e84edad6f3e312ef3f970d3f616e05a62d7e67f43341904f1cebc53e01c1137d3&scene=21#wechat_redirect)

[NVMe over RoCEv2网络技术要求和测试规范](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728792&idx=1&sn=19085cf434c75b72d7ac2c00b9b41ed2&chksm=83e92f39b49ea62f8bae586197dcda6bc959b1e3b108493197d8e7268f1f0334bbfe87d09d75&scene=21#wechat_redirect)


**RDMA/RoCE**


RDMA（远程直接内存访问）允许两台服务器直接读写对方的内存，而无需经过任何一台服务器的处理器、缓存或操作系统。通过绕过这些步骤，RDMA可以释放CPU，降低延迟，并提供更快的数据传输。网络、存储和计算应用均受益于此技术。


RDMA在每个服务器的网卡（NIC）中实现。通过绕过操作系统和网络内核，两台服务器之间的网络性能和数据交换会更快。RDMA最初是为用于大规模并行计算的HPC集群而设计的。大规模并行计算是AI/ML的工作方式，而RDMA是这类部署中重要的组成部分。


RoCEv2是基于以太网的RDMA实现，它使用了以太网的网络基础设施来传输RDMA数据。在RoCE的早期版本中，需要融合以太网，但在后来的版本中，RoCE也可以在标准的以太网上运行。在业内，人们正在投入大量精力改进以太网的拥塞控制机制，以减少数据包的丢失。


值得一提的是，数据中心中已安装的以太网交换机端口数量超过了4亿个。鉴于其广泛的存在，以太网将在AI/ML网络中发挥越来越大的作用，未来会有越来越多的RDMA操作通过以太网完成。


**服务器市场的变化**


随着客户从通用服务器转向专为AI/ML设计的服务器，整个服务器市场的格局正在经历重大变革。**预计到2028年，AI/ML服务器的数量将从2023年的100万台激增至600万台以上。**


与此同时，**AI/ML服务器的市场规模有望接近3000亿美元。**数据中心市场从未见证过如此快速的转变，AI/ML的兴起将促使数据中心的总体支出翻一番。预计到2028年，这600万台AI/ML服务器中的绝大多数都将配置后端网络或AI架构，以实现计算节点间的互联。


在服务器市场中，每台服务器所搭载的GPU和AI ASIC的数量将随产品迭代而持续增长。如今，配备8个GPU的服务器最为常见。预计不久后将出现配置16个乃至32个GPU的服务器。


随着训练模型的参数规模从数十亿扩展至数万亿，单个GPU的内存容量亦将持续扩大。面对如此庞大的数据规模，提高服务器间数据传输效率成为了扩展系统能力、达成训练模型远大目标的核心要素。RDMA技术将在这些服务器中发挥关键作用，因为能否有效访问其他服务器的内存和资源，直接影响到系统的可扩展性。


**JCT和性能指标**


直接访问其他服务器上内存的能力有助于提高AI模型的整体性能。借助RDMA技术，数据能快速送抵GPU，从而有效缩短作业完成时间（Job Completion Time，简称JCT）。


在AI/ML集群的早期阶段，一个主要问题是GPU核心经常处于闲置状态，一旦出现数据包丢失或者数据无法及时送达GPU，整个集群就可能陷入停滞，所有计算资源都处于空闲状态。RDMA技术有效地解决了这一网络瓶颈，最终优化了AI/ML集群的JCT和各项性能指标。虽然以太网和InfiniBand之间可能存在额外的性能差异，但相比传统网络，RDMA无疑是巨大的进步。


**NIC市场**


所有InfiniBand NIC都支持RDMA，但目前并非所有以太网NIC都能支持RDMA/RoCE。那些希望在AI/ML领域占有一席之地的传统以太网NIC制造商，必须在其产品中加入RoCE功能，以此参与市场竞争。随着NIC速度迈入400Gbps及以上的时代，我们预计多数以太网NIC产品都将具备RoCE支持。功能的增强与端口速率的提升，将推高以太网NIC的平均售价（ASPs）。


各厂商在以太网NIC中集成的RoCE能力将存在差异，这主要取决于所采用的处理器类型、额外的卸载引擎以及研发团队的专业水平，这些因素将导致不同NIC供应商的产品性能形成多个层级。随着新一代产品的不断推出，我们预期各大厂商会对其产品线及RoCE性能指标进行持续优化，逐步缩小彼此间的性能差距。性能指标的一致性增强，将最终促进更好的设备间互操作性，同时也为用户提供更为丰富的选择空间。


**AI/ML后端网络**


大多数AI/ML服务器使用后端网络。后端网络独立于数据中心的其他网络，既可以选择InfiniBand，也可以选择以太网。后端网络只关注AI/ML集群，负责将集群内的每一台服务器相连。其主要关注点在于实现GPU到GPU，或是GPU到内存的高速连接。后端网络是现有网络架构的有益补充，它不仅增加了每台服务器的端口数量，还大幅提升了网络设备的市场潜力。


AI/ML应用可能涉及多个后端网络，各自针对不同的任务需求。举例来说，虽然RDMA技术既能在以太网，也能在InfiniBand上运行，但除此之外，别的GPU提供商或AI ASIC都可以使用其他网络来创建更高性能的解决方案。


**市场规模**


2021年之前，RDMA的市场规模每年在4亿至7亿美元之间，主要受HPC应用的驱动。**2023年，由于AI/ML部署的激增，市场对RDMA的需求激增至60亿美元以上，预计到2028年这一数字将突破220亿美元。**随着运营商加大对AI/ML资本支出（CAPEX）的投入，以及对未来趋势的指引，RDMA相关的项目预算在未来几年内有望进一步上调。


RDMA市场可以细分为两个不同的类别。


首先是技术类别。目前RDMA主要与InfiniBand技术一起部署，但随着时间推移，以太网中将出现更多RDMA网络。其次，从硬件角度看，市场关注点主要落在NIC和交换机上。在InfiniBand领域，NIC和交换机的采购通常是一体化的；而在以太网领域，交换机的采购往往由不同的团队负责，与NIC的购买节奏不同。这种服务器团队与网络团队各自为营的现象在AI/ML领域依然存在，尽管AI/ML本身具有融合性，但企业内部的组织壁垒并未消除。因此，我们预见到每个客户在其AI/ML网络中将形成对NIC和交换机供应商的独特偏好，而且潜在的AI/ML项目可能会选择与客户传统计算部署不同的NIC和交换机供应商。


**总结**


RDMA和RoCE在AI/ML网络中发挥着关键作用。没有它们，AI/ML的扩展速度将无法满足客户需求的快速增长。随着服务器市场迅速转向AI/ML，逐渐远离传统计算领域，RDMA与RoCE将迎来巨大的市场机遇，预计未来几年内，其市场规模将呈现爆炸性增长。


尽管在技术选择上会存在客户和供应商的偏好差异，但RDMA无疑将得到广泛应用和快速发展。以太网和InfiniBand将并存，市场与客户应避免将其看作二选一的局面。实际上，多数客户将在InfiniBand和以太网网络中同时采用RDMA技术，很少有客户只局限于单一类型的网络或供应商。


AI/ML应用场景广泛，涵盖从基础训练、强化学习到推理等多个领域。确保RDMA跨多种技术平台的兼容性，有助于客户实现业务规模的拓展，让他们能够集中精力于AI/ML工作负载本身，而非底层网络。


原文链接：

https://650group.com/blog/rdma-networks-are-a-key-enabler-to-ai-ml-deployments/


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
