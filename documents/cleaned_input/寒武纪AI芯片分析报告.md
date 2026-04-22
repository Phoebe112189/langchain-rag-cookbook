---
eid: 1b5a9ba66cfae6e24f3c7d1b77e5ef7269ef3685
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
寒武纪AI芯片分析报告
===========


以下文章来源于智能计算芯世界 ，作者浩仔

[

![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM4ONlceHMYss7hGyk8VbObFSZv6HkSrboyxiaL4ygDCtfg/0)

**智能计算芯世界** .

聚焦人工智能、芯片设计、异构计算、高性能计算等领域专业知识分享。

](#)


提醒：更新下载，已领请忽略！

《服务器基础知识全解终极版（第二版)》、SSD闪存技术基础知识全解（含PPT和PDF）近期完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。由于打包资料持续增加，考虑已买读者权益价格也**即将**会随之上涨，**因此，买的早就是优势。**

本次主要更新内容：

*   1、CPU更新（Intel/AMD架构演进，国产CPU架构）

*   2、GPU更新（英伟达GPU架构，从Fermi到Hopper，Rubin Ultra）

*   3、内存技术、操作系统、存储技术等更新

*   4、已知问题修正

*   5、更新内容40+页PPT


高性能计算(HPC)技术、方案和行业全面解析（第二版）

闪存技术、产品和发展趋势全面解析(第二版)
---------------------

Infiniband架构和技术实战(第二版)

数据备份和数据管理技术全面解析

人工智能芯片技术深度分析

InfiniBand架构和技术实战总结(第二版)

Infiniband技术规范和协议解析

**知识全解系列**

**存储系统基础知识全解（PDF）**

**存储系统基础知识全解（PPT版）**

服务器基础知识全解(PPT版)

服务器基础知识全解(PDF版)

SSD闪存技术基础知识全解（PPT版）

SSD闪存技术基础知识全解（PDF版）

（持续更新中...）


一、引言


在人工智能飞速发展的时代，AI芯片作为核心驱动力，其技术进展和应用实践备受关注。寒武纪作为人工智能芯片领域的佼佼者，凭借一系列创新技术和产品，在市场中占据重要地位。本报告将深入剖析寒武纪历代芯片和技术，着重探讨其技术亮点、技术线路图、核心技术，以及最新产品的应用与实践。


二、寒武纪历代芯片与技术总结


（一）终端智能处理器IP系列


1\. 寒武纪1A：2016年推出的世界首款终端人工智能专用处理器IP，是寒武纪的开山之作。其高性能硬件架构在主流智能算法能耗比上全面超越传统CPU、GPU ，支持视觉、语音、自然语言处理等多种智能任务，广泛应用于智能手机、安防监控、可穿戴设备、无人机和智能驾驶等各类终端设备。寒武纪1A集成进华为海思麒麟970芯片，随华为手机Mate10发布，开启了全球手机行业引入人工智能概念的先河。


2\. 寒武纪1H16与寒武纪1H8：2017年发布的第二代终端人工智能专业处理器IP。寒武纪1H16相比寒武纪1A，性能显著提升，拥有更高的能效比和更广泛的通用性，可满足不同场景下的高性能需求；寒武纪1H8则主要面向低能耗的场景视觉应用领域，在同样处理能力下能耗更低，更适合对能耗有严格要求的设备和场景。


（二）思元系列云端芯片


1\. 思元100：寒武纪早期面向云端应用的芯片，为云计算和数据中心提供基础的AI算力支持，在智能视频分析等领域有一定应用，具备高效的并行计算能力，能够处理大规模数据。


2\. 思元270：进一步提升了算力和性能，在数据处理能力上有显著增强，广泛应用于大规模数据分析、智能视频分析等领域，为云端的AI应用提供更强大的计算动力。


3\. 思元370：寒武纪首款采用chiplet技术的AI芯片，集成了390亿个晶体管，最大算力高达256TOPS（INT8） 。通过芯粒集成技术，把制程代际和功能不同的芯粒组合形成芯片，有效提升了芯片的集成度和性能。支持通过MLU - Link™高速网络组建大规模训练集群，满足大型AI模型训练对高算力和高速通信的需求。


（三）边缘智能芯片思元220


思元220是寒武纪专门用于深度学习的SoC边缘加速芯片，采用TSMC 16nm工艺 。具有高算力、低功耗和丰富的I/O接口，在物联网领域发挥重要作用，如智能交通中的车辆识别和监测、工业制造中的产品质量检测等场景，能够在边缘端实现高效的AI推理，减少数据传输压力和延迟。


三、技术亮点剖析


（一）智能处理器微架构设计


寒武纪拥有第五代智能处理器微架构（MLUarch04），针对人工智能应用和算法进行深度定制。支持多种精度计算，包括定点和浮点运算，能在有限功耗下高效支持人工智能训练和推理任务。这种专门设计的微架构，使得芯片能够更好地适配各类AI算法，提升计算效率和性能表现。


（二）计算单元优化


计算单元经过特殊优化，可高效执行二维、三维以及高维的卷积运算，同时能出色处理各类矩阵和张量运算。率先将稀疏运算器应用于大规模量产的商用智能处理器，在进行AI计算时，能够识别和利用数据中的稀疏性，跳过不必要的计算，从而提高计算效率并减少资源消耗，降低能耗和成本。


（三）访存优化技术


一系列软件无感的访存带宽压缩技术，可显著降低智能芯片访问DRAM的需求、延迟和功耗。采用混合式多级片上存储/片上缓存技术，并针对特定应用领域进行定制化优化，进一步提升了访存效率，使芯片在数据读取和存储过程中更加高效，减少数据传输瓶颈，提升整体性能。


（四）指令流水线技术


掌握标量、向量、矩阵、张量混合式的指令流水线技术，有效提高了指令执行效率。支持变长张量为基本操作数，使芯片在处理不同规模和类型的张量数据时更加灵活高效，能够快速响应各种复杂的AI计算任务。


四、技术线路图分析


（一）短期规划


持续优化现有芯片产品，提升性能和能效比。例如，对思元系列芯片进行制程工艺改进和架构优化，进一步降低功耗，提高算力密度。加强与现有客户的合作，拓展在数据中心、智能安防、智能驾驶等核心领域的应用，巩固市场份额。加大在软件生态建设方面的投入，完善Cambricon NeuWare软件平台，支持更多主流人工智能编程框架和工具，降低开发者使用门槛，吸引更多开发者基于寒武纪芯片进行应用开发。


（二）中期规划


推出新一代采用更先进制程工艺（如5纳米或更先进）的AI芯片，在性能上实现质的飞跃，满足不断增长的人工智能应用对算力的需求。针对新兴的应用场景，如元宇宙、脑机接口等领域，研发专用的AI芯片解决方案，提前布局未来市场。深化与上下游企业的合作，构建更完善的AI芯片产业生态，加强产学研合作，培养专业人才，提升技术创新能力。


（三）长期规划


探索前沿技术，如量子 - AI融合芯片技术，为未来人工智能的发展提供全新的算力支持。拓展国际市场，与国际巨头竞争，将寒武纪打造成为全球领先的AI芯片供应商，推动人工智能技术在全球范围内的普及和应用，引领行业技术发展方向。


五、核心技术解析


（一）MLU架构


自主研发的MLU架构是寒武纪芯片的核心技术之一。该架构针对AI算法的计算特性和访存特性，设计了高效的指令集、流水线、运算部件和访存部件。与通用处理器相比，MLU架构在处理AI任务时具有更高的性能、灵活性和能效比。


针对AI中不同特征的访存数据流设计专用的数据通路和运算部件，实现不同数据流之间的隔离，同时向软件暴露灵活的片上存储空间访问功能，提高处理效率。


（二）Chiplet芯粒技术


在思元370芯片中应用的Chiplet芯粒技术，是寒武纪的又一核心竞争力。芯粒是按特定功能进行分解的小芯片，芯粒集成技术把制程代际和功能不同的芯粒像搭积木一样组合形成一个芯片使用。


这种技术可以有效解决芯片制造过程中的成本和技术难题，通过将不同功能的芯粒进行组合，实现更高的集成度和性能，同时降低研发和制造成本，提高产品的市场竞争力。


（三）NeuWare软件栈


Cambricon NeuWare软件栈是寒武纪芯片的重要支撑。它支持TensorFlow、PyTorch等主流框架 ，为开发者提供了便捷的开发环境。通过开源社区吸引开发者，不断丰富软件生态，使得基于寒武纪芯片的应用开发更加容易，促进了寒武纪芯片在不同领域的广泛应用，加强了寒武纪在AI芯片市场的生态优势。


六、最新产品应用与实践


（一）数据中心领域


寒武纪的思元系列云端芯片在数据中心中得到广泛应用。如百度等互联网企业在进行大规模数据分析、自然语言处理、图像识别等AI任务时，采用寒武纪思元芯片作为算力支撑。思元370芯片的高算力和高效的数据处理能力，能够满足数据中心对海量数据的快速处理需求，帮助企业提高业务效率，降低运营成本。在智能推荐系统中，通过对用户行为数据的实时分析和处理，为用户提供更精准的推荐服务。


（二）智能安防领域


在智能安防领域，寒武纪的芯片为视频监控设备赋予了强大的智能分析能力。通过对监控视频的实时分析，能够实现人脸识别、行为分析、事件预警等功能。在城市安防监控系统中，利用寒武纪芯片的高性能计算能力，可以快速识别出可疑人员和异常行为，及时发出警报，为城市安全提供有力保障。同时，低功耗的特点也使得芯片能够应用于各类小型安防设备中，实现更广泛的安防覆盖。


（三）智能驾驶领域


寒武纪的终端智能处理器IP和边缘智能芯片在智能驾驶领域也有应用实践。在自动驾驶辅助系统中，芯片可以对摄像头采集的图像数据进行快速处理和分析，识别道路标志、车辆、行人等目标物体，为自动驾驶决策提供数据支持。在智能座舱系统中，实现语音交互、手势控制等功能，提升驾驶体验和安全性。与汽车制造商合作，不断优化芯片在智能驾驶场景下的性能和稳定性，推动智能驾驶技术的发展。


七、结论


寒武纪凭借其在AI芯片领域的技术创新和产品布局，在市场中取得了显著成绩。从终端到云端、从边缘到数据中心，寒武纪的芯片产品和技术覆盖了广泛的应用领域，为人工智能的发展提供了强大的算力支持。通过对历代芯片和技术的不断迭代，以及对核心技术的持续研发和创新，寒武纪在技术亮点、技术线路图规划等方面展现出了强大的竞争力。


随着人工智能技术的不断发展和应用场景的不断拓展，相信寒武纪将继续在AI芯片领域发挥重要作用，为行业的发展做出更大贡献，同时也将面临来自市场竞争和技术挑战等多方面的考验，需要不断创新和突破，以保持领先地位。


**相关阅读：**

*   **[海思昇腾920芯片解析：达芬奇架构进化与AI算力跃迁](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759181&idx=1&sn=4c1cd87ea5b8f4f10d48e4c3b0943c0b&scene=21#wechat_redirect)**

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
