---
eid: 4829f810e9c8dd0ab1cb750f9b5dd6fae15fe31f
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
华为推出 CloudMatrix 384 超节点，对标英伟达 GB200 NVL72


提醒：更新下载，已领请忽略！

《服务器基础知识全解终极版（第二版)》（含PPT和PDF）完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“**架构师技术全店资料打包汇总(全)”的读者，请在微店留言获免费取更新。**

服务器基础知识全解终极版（第二版)（共227页），内容图文并茂，由浅入深，介绍全面，是世面罕见的服务器学习资料，内包括服务器基础知识、CPU、内存、GPU、硬盘、智能网卡等9个章节。本次主要更新内容：

*   1、CPU更新（Intel/AMD架构演进，国产CPU架构）

*   2、GPU更新（英伟达GPU架构，从Fermi到Hopper，Rubin Ultra）

*   3、内存技术、操作系统、存储技术等更新

*   4、已知问题修正

*   5、更新内容40+页PPT


——————  正文开始  ——————

近期，华为公布了AI基础设施架构的新进展，推出全球最大规模超节点——基于昇腾 910C 打造的 CloudMatrix 384。华为内部人士称其为核弹级的产品，或将彻底终结算力焦虑。未来，CloudMatrix超节点可以构建超过万片的大集群来提供算力。


据悉，华为CloudMatrix 384在规模、性能和可靠性上对标英伟达GB200 NVL72，并且在某些指标上比英伟达的机架级解决方案更为先进。其工程优势体现在系统系统级创新，不仅限于芯片层面，更在网络架构、光互连技术和软件堆栈实现了全方位突破。


尽管华为在芯片制程上落后一代，但其扩展解决方案可以说比英伟达、AMD 现有产品领先一代。那么，华为CloudMatrix 384（CM384）的规格究竟如何？


CloudMatrix 384 由 384 颗昇腾 910C 芯片通过全连接拓扑结构互联而成。这种设计通过规模效应实现性能跃升：尽管单颗昇腾芯片的性能仅为英伟达 Blackwell GPU 的三分之一，但五倍于后者的芯片数量足以弥补这一差距。


完整的 CloudMatrix 系统现在可以提供300 PFLOP 的密集型 BF16 计算能力，几乎是 GB200 NVL72 的两倍。其总内存容量超过后者 3.6 倍，内存带宽提升 2.1 倍，标志着华为及中国 AI 系统能力已全面跻身国际领先行列。


更重要的是，CM384 深度契合中国产业优势，即依托国产网络设备构建通信基础，通过自主基础设施软件保障系统可靠性，随着良率持续提升，未来可扩展至更大规模集群。


不过，这款产品也存在短板：其功耗达到 GB200 NVL72 的 3.9 倍，每 FLOP 计算功耗高出 2.3 倍，每 TB/s 内存带宽功耗高 1.8 倍，每 TB HBM 显存容量功耗亦高出 1.1 倍。不过这些尚未构成实质性技术瓶颈。


中国无能源之忧，唯硅基之困


西方业界的普遍观点认为，人工智能发展受限于电力供应，但在国内，情况却恰恰相反。过去十年间，西方国家主要致力于将以煤炭为主的电力基础设施转向更环保的天然气和可再生能源。而国内的情况截然不同：随着生活水平提升和持续高强度投资，社会对电力产能的需求巨大。


中国能源结构仍以煤炭为主，但太阳能、水电、风电装机规模全球领跑，核电部署亦处于加速期。反观美国，其核电产能仍停滞在1970年代水平。简单来说，美国升级和扩建能源网络的能力已逐渐丧失，而中国仅在 2011 年至今的十年间，就新增了相当于整个美国电网规模的发电能力。


当能源供给相对充裕时，设计中放弃追求功率密度、转而通过规模扩张（包括采用光互连技术）来提升算力就成为合理选择。CM384 系统的设计甚至考虑了机架外的系统级限制。


CloudMatrix 384系统架构


接下来我们将深入解析 CloudMatrix 384 的架构设计，包括Scale Up网络、Scale Out网络、功率预算和成本构成。


完整的 CloudMatrix 系统分布在 16 个机架上，其中12个计算机架各部署32颗昇腾910C芯片（总计384颗）。在这 16 个机架中，有 4 个机架用于纵向扩展交换机。为实现超大规模算力集群，华为采用跨多机架的Scale Up方案，为此华为不得不使用光学器件，像华为这样通过全连接架构实现数百颗 GPU 的Scale Up并非易事。


与 DGX H100 NVL256“Ranger”的相似之处


早在 2022 年，英伟达曾发布 DGX H100 NVL256 “Range” 平台，但最终因成本过高、功耗超标，且受限于双层网络架构所需的大量光模块导致可靠性问题，未能投入量产。反观CloudMatrix Pod需要 6912 个 400G 低功耗光模块（LPO），其中绝大多数用于Scale Up网络。


CloudMatrix 384 Scale Up拓扑解析


核心参数


华为昇腾910C GPU的单向Scale Up带宽达2800 Gbit/s，与英伟达GB200 NVL72单GPU的7200 Gbit/s带宽处于同级别技术梯队。它们在连接方案上呈现显著差异：英伟达NVL72依赖高密度直连铜缆构建Scale Up网络，华为则采用为每GPU部署7个400G光收发器，以堆叠方式达成2800 Gbit/s的Scale Up带宽。这种方案虽在成本控制、功耗优化及工程实现（气流管理、安装维护便利性）方面存在显著挑战，但确保了功能指标的达成。


其Scale Up网络采用单层架构实现全GPU互联，依托16800台模块化交换机构建单层扁平化拓扑。这些交换机集成华为自研线卡与交换矩阵平面，其数据包喷洒机制类似于博通Jericho3线卡与Arista模块化交换机内Ramon3交换矩阵卡的组合方案。


Scale Up光互联与无铜设计


部署5000个光模块用于Scale Up时，系统可靠性成为首要挑战，需配备高质量容错训练软件以应对大规模光模块的潜在故障。


每个CloudMatrix 384 Pod共配置6912个400G光模块/收发器，其中5376个用于Scale Up网络，1536个用于Scale Out网络。单个Pod包含384颗昇腾910C芯片，单芯片Scale Up带宽达2.8 Tbps，需配置7个400G收发器。384颗GPU总计需384×7=2688个收发器。因采用单层扁平化拓扑，交换机侧需镜像部署同等数量的光收发器，最终形成 5376 个 400G 收发器（384×7×2）。


成本分析表明，若采用单价低于200美元的400G LPO光模块（功耗约6.5W），Scale Up网络的总体拥有成本（TCO）约为NVL72机架的6倍，功耗更是超过10倍。即便按单GPU维度比较，CloudMatrix方案虽与NVL72成本相当，但功耗是其2倍，而理论算力是后者的30%。


CloudMatrix 384 Scale Out拓扑


CloudMatrix 384采用双层八轨优化拓扑架构。每台Scale Out的CloudEngine模块化交换机配备768个400G端口，其中384个端口向下连接384个GPU，剩余 384 个端口向上互联。


GPU侧需384个400G收发器（每GPU配1个）；Leaf层因需将半数端口用于上行连接（GPU与Spine层），收发器数量需翻倍。因此，Scale Out网络共需1536（384×4）个400G收发器。


LPO Transceivers


在降低集群功耗方面，华为采用线性可插拔光模块（LPO）进行光传输。LPO 技术通过革新信号传输机制，省略传统光模块中必需的数字信号处理器（DSP），直接将电信号由主机端驱动至光器件进行调制传输，从而规避了传统方案中 “模拟信号→数字信号（时序校准 / 恢复）→模拟信号” 的双向转换损耗。


此举简化了模块设计，降低30%以上功耗及成本。然而，因需部署大量收发器，CloudMatrix384集群整体功耗仍显著高于NVL72。


Chip Level


华为昇腾910B与910C加速器代表了国产GPU的最高水平，在外部技术约束下仍实现了突破性性能表现。但单芯片层面，其性能仍不及英伟达产品。作为 910B 的迭代产品，昇腾 910C 通过 2.5D 封装技术将两颗 910B 芯片的中介层（Interposer）集成于单一基板，实现单芯片计算性能与内存带宽的翻倍提升。


系统级功耗预算


由于Scale Up与Scale Out网络大规模采用光收发器，CloudMatrix 384集群功耗极高。SemiAnalysis估算单个CM384超级节点功耗接近500千瓦，是英伟达GB200 NVL72机架的4倍以上。


单GPU能效对比


从单颗GPU维度看，华为GPU的整体功耗约为英伟达NVL72中B200 GPU的70%-80%。就超级节点整体性能而言，华为的FLOPS比NVL72高出70%，但其架构设计导致每FLOP能耗高出2.3倍；每TB/s内存带宽能耗高出1.8倍；每TB HBM内存容量能耗高出1.1倍。


来源：SDNLAB

原文链接：

https://semianalysis.com/2025/04/16/huawei-ai-cloudmatrix-384-chinas-answer-to-nvidia-gb200-nvl72/


**相关阅读：**

*   **[海思昇腾920芯片解析：达芬奇架构进化与AI算力跃迁](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759181&idx=1&sn=4c1cd87ea5b8f4f10d48e4c3b0943c0b&scene=21#wechat_redirect)**

*   **[昇腾920芯片 vs. 英伟达芯片：技术、架构革新与生态博弈](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759189&idx=1&sn=f74dac59fda3dd80c6f39c2ccef7f3b4&scene=21#wechat_redirect)**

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
