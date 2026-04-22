---
eid: cb8a21ad02a88f0b2583f54bee96b4c5576757f1
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
英伟达NVLink Fusion，剑指何方？


提醒：更新下载，已领请忽略！

《服务器基础知识全解终极版（第二版)》、SSD闪存技术基础知识全解（含PPT和PDF）近期完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。由于打包资料持续增加，考虑已买读者权益价格也**即将**会随之上涨，**因此，买的早就是优势。**

本次主要更新内容：

*   1、CPU更新（Intel/AMD架构演进，国产CPU架构）

*   2、GPU更新（英伟达GPU架构，从Fermi到Hopper，Rubin Ultra）

*   3、内存技术、操作系统、存储技术等更新

*   4、已知问题修正

*   5、更新内容40+页PPT


在2025年台北国际电脑展（Computex）上，英伟达（NVIDIA）推出的NVLink Fusion计划成为业界焦点。这一举措犹如一颗投入平静湖面的石子，激起层层涟漪，引发了人们对英伟达战略布局和AI未来发展走向的深入思考：英伟达推出NVLink Fusion到底要干什么？

一、NVLink Fusion核心架构

（一）技术原理基础


NVLink Fusion基于英伟达已验证的NVLink - C2C（Chip - to - Chip）互连技术，采用先进封装技术，能效比NVIDIA芯片上的PCIe Gen 5高出25倍，面积效率提高90倍 ，可实现每秒900GB乃至更高的一致互联带宽。其核心在于通过开放硬件接口，允许第三方CPU与英伟达AI芯片（如Grace CPU、Blackwell GPU）混合部署，实现异构计算环境下的无缝通信。


（二）两种关键配置方式


1\. 自定义CPU连接英伟达GPU：通过NVLink实现CPU与GPU间的数据通信，带宽可达到PCIe 5.0的14倍（约128GB/s） 。这意味着在异构计算系统中，数据能够以更快的速度在CPU和GPU之间传输，大大提升了数据交互效率，为深度学习模型训练和复杂AI任务的高效执行提供了可能。比如在自然语言处理模型训练中，数据需频繁在CPU和GPU间流动，高带宽连接能减少等待时间，加快训练进程。


2\. 英伟达CPU连接非英伟达加速器：例如Grace或未来的Vera CPU将支持通过NVLink Fusion与第三方加速器互联，可通过在加速器设计中集成NVLink IP或在封装中加入支持互联的chiplet实现。这种配置为构建混合架构的“超级芯片”提供了可能，使不同厂商的硬件资源得以整合，发挥各自优势。


（三）生态系统构建


NVLink Fusion技术通过与众多合作伙伴协同，搭建起一个庞大且多元的生态系统。联发科、美满电子（Marvell）、力积电（Alchip）、Astera Labs、新思科技（Synopsys）和Cadence等成为首批采用NVLink Fusion的公司，富士通和高通也计划基于该技术设计定制CPU 。这些合作伙伴从不同环节参与到生态中，如芯片设计、系统集成等，共同推动技术的发展与应用落地，使得NVLink Fusion技术的影响力不断扩大。


二、NVLink Fusion技术优势


（一）显著提升数据传输速率与降低延迟


在AI服务器中，GPU和CPU之间的通信速度是制约系统性能的关键因素。NVLink Fusion凭借高速互联协议，大幅提升了不同硬件组件之间的数据传输速率。实测数据显示，在70B模型推理中，NVLink 3.0的单次all reduce延迟仅为603μs，而PCIe 4.0高达11369μs，总通信开销减少约90% 。低延迟特性让GPU在处理数据时无需长时间等待，提高了GPU利用率，进而提升了整个系统在AI训练和推理任务中的性能。在图像识别的实时推理场景中，低延迟可实现图像的快速处理与识别，满足实际应用中的及时性需求。


（二）灵活的异构计算能力


NVLink Fusion打破了以往硬件使用的局限性，实现了GPU与第三方CPU或定制化AI加速器的无缝集成，极大地增强了异构计算能力。这种灵活性使得数据中心在硬件整合时，能根据不同的业务需求和预算，选择最合适的硬件组合，避免了以往因硬件兼容性问题导致的资源浪费和性能瓶颈。比如，对于一些对计算精度和速度要求不同的科研计算任务，可灵活搭配硬件，实现资源的最优配置。


（三）助力构建大规模AI计算平台


随着AI模型规模不断增大，对计算平台的扩展性和性能要求也越来越高。NVLink Fusion支持多达数百个GPU、半定制ASIC，以及更多的CPU，为构建大规模AI计算平台提供了有力支撑。以大型互联网公司的搜索引擎算法训练为例，需要处理海量的数据和复杂的计算任务，NVLink Fusion技术可使多个GPU协同工作，同时结合半定制ASIC的优势，满足大规模数据处理和复杂模型训练的需求，确保平台在处理大规模AI任务时具备高效性和稳定性。


（四）降低总体拥有成本（TCO）


从长远来看，NVLink Fusion通过提升计算效率、优化硬件配置，降低了企业在AI计算方面的总体拥有成本。虽然在初期可能需要一定的技术整合成本，但在后续的使用过程中，其高效的数据传输和灵活的硬件配置，减少了硬件升级和维护成本，同时提高了工作效率，为企业带来了更高的投资回报率。例如在金融行业的风险预测模型训练中，高效的计算能力可缩短模型训练时间，更快地为决策提供支持，间接降低了因决策延迟带来的潜在风险和成本。


打破封闭，构建开放生态

长久以来，英伟达的NVLink技术仅服务于自家芯片，是其内部GPU与CPU之间数据连接与交换的“独家桥梁”。而NVLink Fusion的诞生，彻底打破了这一封闭局面。它允许非英伟达的CPU和GPU，与英伟达产品及其NVLink技术结合使用，让系统架构师能够在英伟达的机架级架构中，将非英伟达的CPU或加速器与英伟达产品协同运用。

这一开放性举措旨在构建一个更加庞大且多元的AI生态系统。通过吸引更多合作伙伴加入，包括芯片设计商、系统集成商等，英伟达能够整合各方优势资源。像联发科、美满电子（Marvell）、力积电（Alchip）、Astera Labs、新思科技（Synopsys）和Cadence等成为首批采用NVLink Fusion的公司，富士通和高通也计划基于该技术设计定制CPU 。众多伙伴的参与，能加速技术迭代，共同推动AI技术的发展，也巩固了英伟达在AI生态中的核心地位，让其成为连接各方的关键枢纽。

抢占ASIC数据中心市场份额

一直以来，在通用人工智能训练的GPU领域，英伟达占据着主导地位。但在特定应用的芯片设计领域，其竞争对手看到了拓展的空间，谷歌、微软和亚马逊等科技巨头都在开发自己的定制处理器。

NVLink Fusion则体现了英伟达在基于ASIC的数据中心市场分一杯羹的决心。以往，ASIC被视为英伟达的竞争对手，而现在英伟达通过NVLink Fusion，允许将英伟达处理器与不同类型的CPU及专用集成电路（ASIC）结合使用 ，以此进入这个传统上竞争激烈的市场。通过这种方式，英伟达可以为那些没有完全采用英伟达架构，但又希望集成部分英伟达GPU的客户提供服务，从而扩大市场份额，拓展业务边界。

提升异构计算效率，应对性能挑战

在AI服务器中，GPU和CPU之间的通信速度是影响系统可扩展性、峰值性能和电源效率的主要障碍之一。NVLink作为英伟达自研的高带宽互联技术，原本就能够在一个系统或服务器机架中连接多个GPU，让它们像单一加速器一样共享计算与内存资源，第五代NVLink更支持每块GPU高达1.8TB/s的带宽（双向各900GB/s） 。

而NVLink Fusion带来了更灵活的配置。一方面，它能实现自定义CPU连接英伟达GPU，通过NVLink实现CPU与GPU间的数据通信，带宽可达到PCIe 5.0的14倍（约128GB/s），显著提升异构计算系统的效率；另一方面，英伟达CPU也能连接非英伟达加速器 ，例如Grace或未来的Vera CPU将支持通过NVLink Fusion与第三方加速器互联。这种异构计算能力的提升，能满足日益复杂的AI工作负载需求，无论是大规模的模型训练，还是实时性要求高的推理任务，都能应对自如。

引领数据中心架构变革

随着AI技术的快速发展，数据中心面临着从根本上重新架构的需求。黄仁勋表示人工智能正深度融入每个计算平台，数据中心首次需要从根本上重新架构 。

NVLink Fusion为这种变革提供了技术支撑。通过NVLink Fusion，云提供商能够使用任何ASIC、英伟达的机架级系统和英伟达端到端网络平台，将AI工厂扩展到数百万个GPU 。超大规模企业可以与英伟达合作伙伴生态系统合作，集成英伟达机架级解决方案，以便在数据中心基础设施中无缝部署。这意味着未来的数据中心架构将更加灵活、高效，以适应AI发展的需要，而英伟达凭借NVLink Fusion，无疑在这场数据中心架构变革中抢占了先机，引领着行业发展方向。

英伟达推出NVLink Fusion，是其在AI领域的一次重大战略布局。通过构建开放生态、抢占市场份额、提升异构计算效率以及引领数据中心架构变革，英伟达有望在未来的AI竞争中继续保持领先地位，推动整个AI产业迈向新的发展阶段。


**相关阅读：**

*   **[海思昇腾920芯片解析：达芬奇架构进化与AI算力跃迁](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759181&idx=1&sn=4c1cd87ea5b8f4f10d48e4c3b0943c0b&scene=21#wechat_redirect)**

*   **[申威芯片技术分析报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759826&idx=1&sn=fe149a64b6f14ab75d8f7e00adf2ade1&scene=21#wechat_redirect)**

*   **[昇腾910 AI芯片技术全面概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759702&idx=1&sn=4ded4f8a07a617d39eb1415cb52d553b&scene=21#wechat_redirect)**

*   **[干货收藏：GPU参数详解与主流产品对比分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759698&idx=1&sn=8c01e5608d264052ef3681421da6cd1f&scene=21#wechat_redirect)**

*   **[寒武纪AI芯片分析报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759463&idx=1&sn=eb025882141b9d6f1b5620708e091d9d&scene=21#wechat_redirect)**

*   **[智算中心网络常见组网拓扑分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759387&idx=1&sn=3c263ac1069c3c127f1a1842b21d26d6&scene=21#wechat_redirect)**

*   **[中国智算中心：布局、分布与发展态势](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759382&idx=1&sn=322d921893e8625cdf7df51240c9e0ef&scene=21#wechat_redirect)**

*   **[SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759368&idx=1&sn=01879a89201aa80cf64c3abe61163448&scene=21#wechat_redirect)**

*   **[昇腾310芯片参数及技术概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759193&idx=1&sn=23f1a0368043d338a1209a49109ff1ea&scene=21#wechat_redirect)**

*   **[InfiniBand，撼动不了以太网？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515681&idx=1&sn=48589a00763aa234e22f07424b513ff8&chksm=faa2462bcdd5cf3dbe7a117c2a5d73c5c3cec9d3e0f801c51d32ee28078edde141ff7ac8624a&scene=21#wechat_redirect)**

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


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前46本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
