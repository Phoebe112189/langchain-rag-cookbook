---
eid: 00398709a34f5c863e2c5bb2ba7f33d535841202
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
大模型即服务（MaaS）：技术现状和面临挑战


本文来自“[**模型即服务：MaaS框架与应用研究报告（2024年）**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519391&idx=1&sn=1175453d07ff66c8ef6fec5bdf880228&chksm=faa27495cdd5fd83a9e4af2eb50d1edd7531afcdabd3bb2d3d97c71a96e4d820bc08a701ed83&token=642691505&lang=zh_CN&scene=21#wechat_redirect)”，随着以大模型为核心的人工智能技术的深入发展，模型即服务(MaaS，Model as a Service)作为一种新型人工智能服务模式焕发新生。本章将明确MaaS的概念及主要的服务能力范围，剖析大模型时代MaaS快速发展的必然性，阐述MaaS在解决大模型规模化落地方面的重要意义。

**1、MaaS起源与概念**

MaaS基本形态早已形成。2012年美国数据科学家DJ·帕蒂尔(DJ Patil)首次提出MaaS概念1,即“将机器学习算法打包成可重复使用的服务，使企业能够快速地构建、部署和监控模型，无须开发和维护底层基础架构”,以此来适应AI模型需求快速增长的情况。

此时MaaS多以AI能力开放平台的形式存在，平台之上承载人脸识别、光学字符识别(OCR)等特定场景的AI能力。该类AI能力由若干个模型及规则、数据库等组合构成，但覆盖功能和场景有限，应用方式较为单一，主要以工具包(SDK)等方式嵌入至业务系统。传统AI模型落地成本低且泛化性不足，MaaS所带来的增益尚不明显。

大模型背景下MaaS概念是指将AI模型及其相关能力打包成可重复使用的服务，使企业能够快速高效地构建、部署、监控、调用模型，无须开发和维护底层基础能力。与早期MaaS概念相比能力范围有所拓展，一方面机器学习算法扩展至包括深度学习、大模型等在内的所有AI模型；另一方面基于模型服务，用户不仅可直接调用服务进行推理，也可基于服务进行AI应用的构建，扩大模型服务的使用范围。MaaS主要提供三部分：

一是提供包括模型训练、调优和部署等在内的全栈平台型服务，以支持低门槛的模型开发与定制，用户无需关注AI算力、框架和平台即可生产和部署模型；

二是提供包括大小模型及公私域数据集的丰富资产库服务，以支持模型和数据集的灵活快速调用，用户无须生产和部署模型即可调用模型和数据集服务；

三是提供基于AI模型的应用开发工具服务，以支持快速打造场景化应用，用户无须搭建开发工具即可进行AI应用开发。


MaaS主要具备三个显著特性。技术低门槛，有助于将模型普惠更广泛的用户群体；模型可共享，推动行业资源的有效利用和技术进步；应用易适配，使得模型服务能够快速融入业务场景。

MaaS围绕模型生产、模型调用、模型应用开发等过程，提供包括平台服务、模型服务、数据集服务、AI应用开发服务在内的全栈服务，并对模型等资产进行统一管理，提升规模化生产效率，培育和打造新质生产力，为各行业带来变革。

MaaS通过提供全流程平台工具降低技术门槛。在模型训调方面，降低了学习新型训练或调优算法的成本；在模型部署及运营管理方面，对于部署上线过程复杂等问题，提供快速部署服务，并匹配全生命周期运营监控工具，降低了模型部署和运维的技术难度。

MaaS通过提供集约化的模型库和数据集，解决重复造轮子的资源浪费问题。在管理方面，当模型从单点试验向规模化落地发展时，模型的量变将引起效率的质变，通过模型共享可减少开发资源的浪费，通过模型等数字资产的统一管理有助于提升风险可控性，资源的高效利用和规范管理将成为企业长远发展的保障；在落地方面，通过直接调用模型服务和数据集，减少了数据处理、选择模型以及模型调优部署的过程，加快了开发进度，快速响应业务需求。

MaaS通过提供模型应用的高效开发能力，适配企业规模化场景需求。在面临单个模型无法解决复杂业务需求的情况下，提供检索增强生成(RAG)、大小模型协同、插件编排等多种方式以增强模型能力，并以智能体(AI Agent)等方式向用户提供更优质的服务。MaaS让更多用户可以生产个性化的模型应用，为AI模型规模化落地提供有效路径。

**二、MaaS发展现状及挑战**

MaaS作为一种智能化服务新模式得到迅速发展，本章将围绕产业图谱及落地方式阐述当前MaaS的产业发展现状，并分析MaaS落地面临的挑战。

**(一)MaaS产业发展现状**

MaaS在人工智能产业链中处于中游位置，基于平台服务、模型及数据集服务、应用开发服务的供给能力，形成了初步的产业图谱，且各类参与方积极发挥自身优势，形成不同落地模式。

**1.MaaS产业图谱初步形成**

MaaS基于算力基础设施的支持，面向场景提供多种应用，具备从模型生产到模型调取并打造成AI应用的全流程能力。


MaaS产业图谱中，平台服务构成了MaaS生态系统的基座能力。国外如Google的AI Platform、微软的AzureMachine Learning以及亚马逊的Amazon SageMaker等平台，提供了从数据处理到模型训练、验证、部署及监控的流水线服务。


国内如阿里云PAI平台、腾讯云太极平台、百度千帆大模型平台和华为的ModelArts平台等，均支持多种机器学习算法和大模型，并提供低代码开发环境与高效的模型训练及部署能力，能够适应多样化的模型定制需求。

**2.MaaS两种落地方式**

MaaS具备公有云和私有云两种落地方式，公有云模式下模型资源更加丰富，但私有云模式下模型资源的行业领域属性更专业。

公有云方式下，通过丰富的资源可吸引更多用户而提升产品知名度，有助于进一步商业转化。其模型面向社会大众提供服务，模型的种类和数量更多，通用性更强，但是对于业务需求较高的特定场景，部分模型难以直接应用。

私有云方式下，企业内研发团队专注于研究符合垂直领域场景需求的模型，旨在通过调用模型服务以直接解决业务需求，且模型资产和数据隐私性强，各团队在模型共享的过程中可降低资产泄露的风险。


**(二)MaaS发展面临的挑战**

随着MaaS的快速发展，平台、模型等服务能力迅速得以完善，但MaaS在规范性、生态建设等方面仍存在不足，模型服务的易用性仍有待提升。

模型服务质量缺乏规范性。目前产业界已发布多个MaaS产品，并汇聚了大量的模型服务，但服务内容和服务质量难以统一和衡量，无法确保用户获得满意的服务。一方面模型服务本身的可用性要求尚未建立统一规范，另一方面服务规模化落地所必须的稳定性、可靠性和安全性等并未形成标准体系。

模型服务易用性不足。由于模型卡片的建设尚不完善，导致模型信息的不透明现象较为普遍。用户无法获取清晰、准确的模型信息，从而难以选择所需模型。此外，模型的可解释性也相对较弱，使得用户难以理解模型的运作机制和输出结果。因此，加强模型卡片的信息透明度，增强模型的可解释性，提升模型服务易用性，是当前面临的重要挑战。

MaaS基建成本控制能力需加强。MaaS的体系构建离不开坚实的基建支撑，涵盖云计算基础设施如算力资源和数据中心的搭建，以及专业技术人才的培育，这些都需要巨额的资金投入。因此MaaS建设方应考虑有效地管理和利用基建资产，降低运营成本提高运营效率，从而降低和控制建设成本。

合规管理体系亟需进一步完善。MaaS在合规性方面面临数据规范与权责确认的双重考验。就数据合规而言，既要关注用户在使用模型服务时个人数据的隐私安全，也要确保用于模型训练和优化的数据来源合法合规。

**相关阅读：**

**[英伟达最新GPU和互联路线图（2024）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519042&idx=1&sn=a6d8a92b4a3c981b0009231549151faa&chksm=faa27348cdd5fa5ef596524288f594de30adc565d7209696e01c35cc2e0f27eb47d143244012&token=597158320&lang=zh_CN&scene=21#wechat_redirect)
**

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
