---
eid: 061717595fcbc1721669834fbca2b772c31cd784
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Computex 2024：英伟达AI路线及战略分析


英伟达在台北 ComputeX 2024 大会上展示了英伟达在加速计算和生成式AI领域的最新产品，梳理了未来计算、应用包括AI机器人技术的发展与应用，从 AI硬件、软件、生态、下游应用等全方位梳理英伟达在AI领域的产品与发展路径。

英伟达从加速运算、及GPU两方面改变科技产业发展。

加速运算，解决性能扩展大幅放缓与数据处理量飞速上升的矛盾。如果处理的需求，数据量继续呈指数级增长，但CPU性能不能持续快速扩展，那将经历计算膨胀。近二十年来，英伟达一直在研究加速计算，可以增强CPU，加速专门处理器可以做得更好的工作。

GPU是新的架构，适合用于并行运算场景。专用处理器可以将耗时很长的任务加速到极快的速度。因为CPU和GPU可以同时工作，它们都是自主的，独立的，可以将原本需要 100 个时间单位的任务加速到 1 个时间单位，速度的提升是难以置信的，效果非常显著，速度提升了 100 倍，但功耗只增加了大约三倍，成本只增加了约 50%。


专用处理器可以将需要处理很长时间的事情，加速到很快，并且成本相对较低。例如这里本身100T的事情，原本需要100个小时去处理，但是发明了CPU+GPU的架构，可以并行独立处理，现在只需要1个小时，但是它所需的电力成本只增加了3倍，而成本可能只增加了50%。

软件层面是GPU的最大门槛。从CPU切换到GPU，需要重写底层软件等，使其能够被加速并行计算。为了使加速计算能得到广泛应用，英伟达创新了一系列不同领域的库。虽然加速计算技术能够带来芯片显著的性能提升和成本节约，但也需要软件相匹配，以适应加速器并行运行，这不仅需要重新设计和编码，而且要求深入理解并行计算原理。为此，经过英伟20年里的研究，推出了一系列库。


加速计算的软件门槛：英伟达致力于让世界变得更容易，举例来看：

加速计算领域—cuDNN深度学习库：它专门针对神经网络加速进行了优化，使得深度学习模型的训练和推理过程能消耗更少的资源但以更高的速度完成。此外，英伟达还为人工智能物理模拟提供了专门的库，支持流体动力学等需要遵循物理定律的应用，进一步提高了模拟的效率和准确性；

5G无线电技术加速领域—Aerial库：它利用CUDA技术加速5G无线电技术，使得电信网络能够像软件定义互联网网络一样，通过软件定义和加速实现更高的性能。这不仅提升了整个电信行业的计算能力，也为云计算平台的发展提供了新的可能性；

芯片制造领域—Coolitho计算光刻平台：它通过加速计算技术，显著提高了掩模制作的效率，帮助台积电等公司节省了大量能源和成本。

这些特定领域的库是英伟达生态系统中的关键组成部分。如果没有这些库，全球的深度学习科学家可能无法充分利用CUDA的潜力，因为CUDA与TensorFlow、PyTorch等深度学习框架中使用的算法之间存在显著差异。这些库使得加速计算得以广泛应用，帮助英伟达在市场中保持开放和领先。

上周，谷歌宣布他们将cuDF放进了他们的云端系统，使他们的pandas更快。这是世界上最受欢迎的数据科学库，它被世界上1000万数据科学家使用，每个月下载170次。现在只需要一个键，就可以使用它，发现使用起来很快。当你加速数据处理那么快时，演示不会花费很长时间。

英伟达持续为AI发展做贡献

回顾NV与AI发展历程：

*   2012 年，公司研究人员发现原先的CUDA架构是非常好用的，为了使深度学习成为可能，开始和很多科学家进行合作；

*   2016年，英伟达将公司研发的第一台DGX超级电脑出售给OPEN AI；

*   2017年，世界出现了Transformer，在数千个、数万个Nvidia GPU上训练，并有企业有了成果。例如，OPEN AI宣布了ChatGPT，5天后就拥有了100万用户，2个月后拥有数百万用户。

*   2022 年，OpenAI 发布了 ChatGPT，五天内用户达到一百万，两个月内达到一亿，成为历史上增长最快的应用。


Transformer 使得无监督学习成为可能。所需算力不断增长，需要更大的GPU——Blackwell。

Blackwell架构以美国统计学家和数学家 David Harold Blackwell 的名字命名，是英伟达首个采用 MCM（多芯片封装）设计的 GPU，基于该架构实现的B200是英伟达目前能实现的最大芯片，合计搭载2080亿晶体管（两个基础芯片通过10tb /秒的英伟达芯片对芯片链路连接成一个统一的GPU。和H100架构的6个HBM接口相比，Blackwell的拼接方式进采用了4个HBM接口，这样一来就在存储接口方面节约了芯片面积。

从2016年Pascal架构提供19TFLOPS（FP16）至今，算力参数已经提升到了Blackwell架构提供的20PFLOPS（FP4），整整提升了1000倍。相比于Hopper平台，Blackwell平台具有六项革命性技术，在传统FP8精度下实现Hopper平台2.5倍性能，并新增FP4、FP6精度，FP4精度下实现Hopper平台的5倍性能表现, 能够在拥有高达 10 万亿参数的模型上实现 AI 训练和实时 LLM 推理。

DGX B200：DGX B200搭载8个B200 GPU，提供72PFLOPS训练算力和144PFLOPS推理算力，在推理、训练、加速数据处理中，分别表现出H100的15倍、3倍、2倍性能。根据英伟达在业绩说明会中表示，AI推理需求会不断上升，DGX B200在AI推理端性能的巨额提升将助力英伟达抢占AI推理市场。

GB200：GB200由两个B200和一个Grace CPU结合形成，通过900GB/s的超低功耗NVLink芯片间互连技术连接在一起，提供40PFLOPS（FP4）的算力，384GB内存，1.6TB/s带宽。搭载两个GB200的元件作为Blackwell计算节点，18个计算节点在NVLink Switch的支持下构成GB200 NVL72，最终用Quantum InfiniBand交换机连接，配合散热系统组成新一代DGX SuperPod集群。GB200 NVL72全部采用铜链接用以密集封装、互联GPU，无需采用光学收发器，可以简化操作，同时节省20kw用于计算，大幅提升其AI效能。

第五代NVLink：为了加速万亿参数和混合专家人工智能模型的性能，最新一代NVIDIA NVLink为每个GPU提供突破性的1.8TB/s双向吞吐量，确保最多576个GPU之间的无缝高速通信，适用于最复杂的LLM。

NVIDIA Spectrum-X是全球首款专为AI打造的以太网网络平台，可将网络性能较传统以太网网络平台提升1.6倍。Spectrum-X能够加快AI工作负载的处理、分析和执行速度，进而加快AI解决方案的开发和部署速度。其平台目前有Spectrum-X800，速度为每秒51.2Tbps，256个端口；25年将会推出512个端口的Spectrum-X，即Spectrum-X800 Ultra；26年推出X1600。X800和X800Ultra都是为成千上万个GPU设计的，而X1600是为数百万个GPU而设计的，其性能更强。

Blackwell是第一代NV平台，后续将持续迭代。公司生成式AI的推出，新的产业革命开端有很多合作伙伴。公司希望可以持续强化效能降低成本，扩充AI能力，让公司都能拥有AI；Blackwell会把GPU连接在一起，平台整合成AI工厂，让全世界可以使用。

*   2024年Blackwell芯片现已开始投产；

*   2025年，推出Blackwell Ultra GPU（8S HBM3e 12H）；

*   2026年，推出Rubin GPU（8S HBM4）；

*   2027年，推出Rubin Ultra GPU（12S HBM4），基于Arm的Vera CPU，以及NVLink 6 Switch（3600GB/s）。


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
