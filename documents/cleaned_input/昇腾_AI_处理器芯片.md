---
eid: 1cd0e5a82a4bdfeb60f93844d85cb9fff9e79c76
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
昇腾 AI 处理器芯片
===========


本文来自“ZOMI”，参考自“国内AI芯片：昇腾AI处理器”，“国内AI芯片：昇腾AI计算模式”，“国内AI芯片：昇腾AI核心单元”和“《100+份AI芯片技术修炼合集》”，昇腾 AI 处理器是华为基于达芬奇架构专为AI计算加速而设计的处理器，它支持云边端一体化的全栈全场景解决方案，具有高能效比和强大的 3D Cube 矩阵计算单元，支持多种计算模式和混合精度计算。

昇腾 AI 处理器的架构包括了 AI Core、AI CPU、多层级片上缓存/缓冲区和数字视觉预处理模块 DVPP，这些组件通过 CHI 协议的环形总线实现数据共享和一致性而组成的 SoC。此外，本节还将探讨卷积加速原理，即昇腾 AI 处理器如何通过软硬件优化实现高效的卷积计算加速，包括矩阵计算单元和数据缓冲区的高效组合以及灵活的数据通路设计，以满足不同神经网络的计算要求。

本文所有资料都已上传至“智能计算芯知识”星球。如“《60+份AI Agent技术报告合集》”，“《清华大学：DeepSeek报告13部曲合集》”，“浙江大学：DeepSeek技术20篇（合集）”，“《280+份DeepSeek技术报告合集》”，“《100+份AI芯片技术修炼合集》”，“800+份重磅ChatGPT专业报告”，“《12+份Manus技术报告合集》”，加入星球获取严选精华技术报告。

昇腾 AI 处理器
---------

华为公司针对 AI 领域专用计算量身打造了“达芬奇架构”，并于 2018 年推出了基于“达芬奇架构”的昇腾 AI 处理器，开启了华为的AI之旅。

从基础研究出发，立足于自然语言处理、机器视觉、自动驾驶等领域，昇腾 AI 处理器致力于打造面向云边端一体化的全栈全场景解决方案，同时为了配合其应用目标，打造了异构计算架构 CANN（Computer Architecture for Nerual Network），为昇腾 AI 处理器进行加速计算。全栈指技术方面，包括 IP、芯片、加速计算、AI 框架、应用使能等的全栈式设计方案。全场景包括公有云、私有云、各种边缘计算、物联网行业终端及消费者终端设备。围绕全栈全场景，华为正以昇腾 AI 处理器为核心，以算力为驱动，以工具为抓手，全力突破 AI 发展的极限。

自 2018 年伊始，如图所示昇腾 AI 处理器的训练和推理系列型号陆续推出。推理系列的处理器则是面向移动计算场景的强算力 AI 片上系统（SoC，System on Chip）。训练系列的处理器主要应用于云端，可以为深度学习的训练算法提供强大算力。


在设计上，昇腾 AI 处理器意图突破目前 AI 芯片功耗、运算性能和效率的约束，目的是极大提升能效比。昇腾 AI 处理器采用了华为自研的达芬奇架构，专门针对神经网络运算特征而量身定做，以高性能的 3D Cube 矩阵计算单元为基础，实现针对张量计算的算力和能效比大幅度提升。每个矩阵计算单元可以由一条指令完成 4096 次乘加计算（如图所示），并且处理器内部还支持多维计算模式，如标量、矢量、矩阵等，打破了其它 AI 专用芯片的局现象，增加了计算的灵活度。同时支持多种类混合精度计算，在实现推理应用的同时也强力支持了训练的数据精度要求。


达芬奇架构的统一性体现在多个应用场景的良好适配上，覆盖高、中、低全场景，一次开发可支持多场景部署、迁移和协同。从架构上提升了软件效率。功耗优势也是该架构的一个显著特点，统一的架构可以支持从几十毫瓦到几百瓦的芯片，可以进行多核灵活扩展，在不同应用场景下发挥出芯片的能耗优势。

AI 处理器架构
--------

昇腾 AI 处理器本质上是一个片上系统（System on Chip，SoC），主要可以应用在和图像、视频、语音、文字处理相关的应用场景。上图是早期昇腾其处理器的逻辑架构，其主要的架构组成部件包括特制的计算单元、大容量的存储单元和相应的控制单元。无论是训练还是推理的芯片以及上层的硬件型号，基于基于 DaVinci AI 技术架构如图所示。


该处理器大致可以划为：芯片系统控制 CPU（Control CPU），AI 计算引擎（包括 AI Core 和 AI CPU），多层级的片上系统缓存（Cache）或缓冲区（Buffer），数字视觉预处理模块（Digital Vision Pre-Processing，DVPP）等。芯片可以采用 LPDDR4 高速主存控制器接口，价格较低。目前主流 SoC 芯片的主存一般由 DDR（Double Data Rate）或 HBM（High Bandwidth Memory）构成，用来存放大量的数据。HBM 相对于 DDR 存储带宽较高，是行业的发展方向。其它通用的外设接口模块包括 USB、磁盘、网卡、GPIO、I2C 和电源管理接口等。

### 昇腾 910

昇腾 910 处理器的目标场景是云端的推理和训练，其架构如图所示，包含 Davinci Core、DVPP、HBM、DDR4 等组件。


昇腾 910 处理器采用了芯粒(chiplet)技术，包含六个 die: 1 个计算芯粒(包含 32 个 Davinci Core、16 个 CPU Core 和 4 个 DVDP)，1 个 IO 芯粒，和 4 个 HBM 芯粒(总计 1.2TB/s 带宽)。针对云端训练和推理场景，昇腾 910 处理器做的优化包括:

1.  高算力: 训练场景通常使用的 Batch Size 较大，因此采用最高规格的 Ascend-Max，每个 Core 每个周期可以完成 16_16_16=4096 次 FP16 乘累加。

2.  高 Load/Store 带宽: 训练场景下计算反向 SGD 时，会有大量对 Last Level Cache 和片外缓存的访问，因此需要配备较高的 Load/Store 带宽，因此昇腾 910 除了 DDR 还采用了 HBM 技术。

3.  100G NIC: 随着 DNN 的模型尺寸愈发庞大，单机单卡甚至单机多卡已经不能满足云端训练的需求，为了支持多卡多机组成集群，昇腾 910 集成了支持 ROCE V2 协议的 100G NIC 用于跨服务器传递数据，使得可以使用昇腾 910 组成万卡集群。

4.  高吞吐率的数字视觉与处理器(DVPP): DVPP 用于 JPEG、PNG 格式图像编解码、图像预处理(对输入图像上下采样、裁剪、色调转换等)、视频编解码，为了适配云端推理场景，DVPP 最高支持 128 路 1080P 视频解码。


### 昇腾 310

昇腾 310 处理器的目标场景是边缘推理，比如智慧城市、智慧新零售、机器人、工业制造等，其架构如上图所示，主要包含 Davinci Core、DVPP、LPDDR4 等组件。


相比昇腾 910，昇腾 310 的定制化 IP 相对较少，但是提供了更多外设接口。

达芬奇架构针对通用卷积的计算特征和数据流规律，采用功能高度定制化的设计，将存储、计算和控制单元进行有效的结合，在每个模块完成独立功能的同时实现了整体的优化设计。AI Core 高效组合了矩阵计算单元与数据缓冲区，缩短了存储到计算的数据传输路径，降低延时。

同时 AI Core 在片上集成了大容量的输入缓冲区和输出缓冲区，一次可以读取并缓存充足的数据，减少了对核外存储系统的访问频次，提升了数据搬移的效率。同时各类缓冲区相对于核外存储系统具有较高的访问速度，大量片上缓冲区的使用也极大提升了计算中实际可获得的数据带宽。

同时针对神经网络的结构多样性，AI Core 采用了灵活的数据通路，使得数据在片上缓冲区、核外存储系统、存储转换单元以及计算单元之间可以快速流动和切换，从而满足不同结构的神经网络的计算要求，使得 AI Core 对各种类型的计算具有一定的通用性。

小结与思考
-----

*   昇腾 AI 处理器的创新：华为推出的昇腾 AI 处理器基于达芬奇架构，专为 AI 领域设计，提供云边端一体化的全栈全场景解决方案，以高能效比和强大的 3D Cube 矩阵计算单元为特点，支持多种计算模式和混合精度计算。

*   昇腾 AI 处理器架构：昇腾 AI 处理器是一个 SoC，集成了特制的计算单元、存储单元和控制单元，包括 AI Core、AI CPU、多层级片上缓存/缓冲区和数字视觉预处理模块 DVPP，通过 CHI 协议的环形总线实现模块间的数据共享和一致性。

*   卷积加速原理：昇腾 AI 处理器针对卷积计算进行软硬件优化，利用 AI Core 的矩阵计算单元和数据缓冲区，缩短数据传输路径，降低延时，并通过灵活的数据通路满足不同神经网络的计算要求，实现高效能的卷积计算加速。


**相关阅读：**

**[2024 AMD：CPU、GPU和UA技术进展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749608&idx=1&sn=e39a2c65c4770989794d61e0fe3f7dbe&chksm=83e8fcc9b49f75df303d2675ec21a1771ca0c0742a1c84267d7fb7326ec35535ae8133f50abf&scene=21#wechat_redirect)
**

**[模型变革：从云到端，云端融合（2024）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749371&idx=1&sn=b9535c6ecf4461793ff4fe872a6d4792&chksm=83e8ffdab49f76cca83d107cffaa6912ac75e27d9ba12a0ed62ee8a73380306f67e09cdce52b&scene=21#wechat_redirect)
**

[AI智算网络两大主流架构及差异分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749370&idx=1&sn=a05086816cebd84b00e46d22720989b8&chksm=83e8ffdbb49f76cd71965a6d8cd716722d636e32021c65af0e684f7c728c92a66a7a447bdcbe&scene=21#wechat_redirect)

[中国算力网络市场发展现状（2024）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749336&idx=1&sn=9c67e4fa161d6ff9ba7e6fd96979930a&chksm=83e8fff9b49f76ef1dd877905af48d71b47d7de1a1635fa22af393e12048892a6c3a6bca1fd2&scene=21#wechat_redirect)

****[模型即服务：MaaS框架与应用研究报告（2024年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519391&idx=1&sn=1175453d07ff66c8ef6fec5bdf880228&chksm=faa27495cdd5fd83a9e4af2eb50d1edd7531afcdabd3bb2d3d97c71a96e4d820bc08a701ed83&token=642691505&lang=zh_CN&scene=21#wechat_redirect)****

**[英伟达最新GPU和互联路线图（2024）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519042&idx=1&sn=a6d8a92b4a3c981b0009231549151faa&chksm=faa27348cdd5fa5ef596524288f594de30adc565d7209696e01c35cc2e0f27eb47d143244012&token=597158320&lang=zh_CN&scene=21#wechat_redirect)**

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


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前46本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
