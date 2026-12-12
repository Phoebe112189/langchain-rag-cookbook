---
eid: c0b09e5cde63566da9b4fcdaa322e374de3dbb4e
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
DeepSeek私有化部署选型考虑：模型参数、运行参数、算力硬件、配套生态及软件栈


本文来自“DeepSeek私有化部署需求提升带来大模型一体机机会”，“DeepSeek大模型一体机行业深度：驱动因素、行业现状、产业链及相关公司深度梳理”。

私有化部署方案的选型考虑包括模型参数、运行参数、算力硬件、配套生态及软件栈支持等。首先需要根据企业实际业务场景需求确定合适的模型参数和运行参数，再基于推理性能、并发需求和投入成本等多维度考虑确定算力硬件，同时也需要重点考量 AI 计算卡的配套生态和软件栈支持。

本文所有资料都已上传至“智能计算芯知识”星球。如“《60+份AI Agent技术报告合集》”，“《清华大学：DeepSeek报告13部曲合集》”，“浙江大学：DeepSeek技术18篇（合集）”，“285+份DeepSeek技术报告合集”，“《100+份AI芯片技术修炼合集》”，“800+份重磅ChatGPT专业报告”，“《12+份Manus技术报告合集》”，加入星球获取严选精华技术报告。

1 私有化部署大模型的一般流程

以昇腾 Atlas 800I A2 (8\*64G)裸金属服务器为例，企业级部署 Deepseek-R1 模型的流程大致如下：

1、软件栈准备：

1）安装与配置服务器的底层操作系统，如 Ubuntu、Debian、openEuler 等。

2）安装昇腾 NPU（AI 计算卡）固件及驱动。

3）安装与配置昇腾提供的各类配套软件包，包括 Mindle（推理引擎）、CANN（异构计算架构）、MindSpore（AI 框架）等。


2、模型获取：下载对应参数大小（671B 满血版或 70B 等蒸馏模型）的模型代码及权重，并转换为相应精度（FP8 或 FP16 等）。

3、推理服务部署：配置环境变量，启动推理服务容器并验证。

4、性能调优：调优推理引擎等软件栈的参数配置，从而达到最优推理效率。

5、安全与监控：进行网络安全设置、管理日志信息、配置监控看板等。

2 私有化部署方案的选型考虑一：模型参数和运行参数

企业级私有化部署 LLM 模型，首先需要考虑模型参数和运行参数。模型参数（满血版 or 蒸馏版）和运行参数（长下文长度、批次大小等）的大小决定了后续需要多少算力硬件，需要综合考虑企业实际业务场景需求。复杂决策场景，如金融研究分析、医疗影像诊断、法律文书分析等，需要较强的模型推理和上下文记忆能力，对于模型参数（70B以上）和上下文长度（32K 以上）的要求较高。一般复杂场景，如企业内部知识库、线上客服等，对于模型参数和运行参数的要求相对较低。


3 私有化部署方案的选型考虑二：算力硬件

AI 计算卡的性能直接决定了模型的推理性能和推理效率，从模型部署的最低算力硬件要求出发，显存容量是 AI 计算卡选型时所考虑的首要因素。AI 计算卡参数配置包括显存容量、显存带宽、计算能力、互联带宽等。其中，计算能力、显存带宽、互联带宽等直接影响模型推理的性能和效率，而显存容量则直接决定了模型能否正常部署。


3.1 显存容量

从满足模型部署的最低要求出发，首先需要考虑显存容量是否足够。不同的参数和计算精度的模型所需占用的显存容量不同，计算公式为模型参数×计算精度。以常见企业级生产部署环境为例：DeepSeek-R1-70B 模型，FP8 计算精度，序列长度（模型一次能处理的最大 token 数）8192，批次大小（Batch size，决定了模型一次处理的请求数量）16，一共需要约 70GB 的显存容量\=模型参数：70B×模型精度：1 字节（FP8）。

此外还需要考虑一部分其他显存花销：

1）激活值缓存：模型运行时产生的中间计算结果，与模型参数和精度相关，计算公式为模型参数\*模型精度\*动态系数（0.1-0.5，取决于模型参数）。常见企业级生产部署环境下，一共需要约 17.50GB 的激活值缓存\=模型参数：70B×模型精度：1 字节（FP8）×动态系数：0.25。

2）输出张量缓存：模型生成结果所需的临时存储空间，与批次大小、序列长度和词表大小相关，计算公式为批次大小×序列长度×词表大小×模型精度÷（1024³ ）。常见企业级生产部署环境下，一共需要约 15.66GB 的输出张量缓存\=批次大小: 16×序列长度: 8192×词表大小: 128256×模型精度: 1 字节（FP8）÷（1024³ ）。

3）固定开销：AI 计算卡和模型初始化时的固定显存开销，包括软件栈缓存、算子编译缓存等，每个 AI 计算卡需要约 1.00GB。

综上，常见企业级生产部署环境下，一共需要约 104.16GB 的显存容量\=模型占用:70.00GB+激活值缓存:17.50GB+输出张量缓存:15.66GB+固定开销:1.00GB。


根据上述计算结果，1 张 NVIDIA H200（显存容量：141GB）或 2 张 NVIDIA H20（显存容量:96GB）或 2 张华为 Ascend 910B （显存容量：64GB）均可满足 70B 模型部署最低要求。但是若考虑到生产/开发/测试环境的隔离以及安全性与高可用性冗余等因素，实际业务场景下的模型部署最低要求可能会有所提高。

3.2 AI 算力大小、显存带宽、互联带宽等

在满足显存容量要求的前提下，AI 计算卡的计算能力、显存带宽、互联带宽等直接决定模型推理的性能和效率。

计算能力决定算力天花板。计算能力代表芯片在单位时间内完成矩阵乘法、卷积等核心运算的峰值能力，即每秒浮点运算次数的理论峰值。不同 AI 计算卡的计算架构与配套软件栈的优化情况存在差异，其实际计算效率会存在不同程度的折扣。

显存带宽决定数据传输效率。显存带宽代表显存与计算核心间的数据传输峰值速率，当模型参数或激活值的数据量（主要由 batch size 决定）超过带宽供给能力时，则模型推理性能与效率的瓶颈由显存带宽决定。

互联带宽则决定多卡互联的效率。在实际企业生产环境中，多为服务器内多卡互联的场景，互联带宽决定了服务器内多张 AI 计算卡之间的数据传输峰值速率。

硬件选型需要综合考虑推理性能、并发需求和投入成本。在企业级私有化部署的算力硬件选型中，除了需要满足显存容量的最低要求，还需要综合考虑模型推理的性能和效率（多少 token/s）以及并发需求量（多少并发量），具体包括 AI 计算卡的数量以及计算能力、显存带宽和互联带宽等参数，此外可能还需要考虑生产/开发/测试环境的隔离以及安全性与高可用性冗余等因素。根据拓维信息官方公众号，企业级部署DeepSeek-R1-70B 模型的推荐配置为 512G 显存容量，相当于 8 张华为 Ascend 910B （显存容量：64GB）的计算性能。


4 私有化部署方案的选型考虑三：配套生态及软件栈支持

AI 计算卡的配套生态及软件栈直接影响算力利用效率，同样很大程度上决定 AI 大模型的推理性能和效率。配套生态及软件栈支持主要包括算力硬件的固件及驱动和面向AI 大模型部署的各类配套软件包，其决定了算力使用效率、算力兼容性、模型部署及后续维护更新的难易程度，也是 AI 大模型部署解决方案选型时所考虑的重要一环。

AI 计算卡的固件及驱动决定了其底层计算效率，由芯片厂商提供与维护。以华为昇腾为例，固件的主要功能包括昇腾计算芯片自带的 OS、电源器件和功耗管理器件控制软件，分别用于后续加载到 AI 处理器的模型计算、处理器启动控制和功耗控制。驱动主要用于管理查询昇腾 AI 处理器，同时为上层 CANN 软件提供处理器控制、资源分配等接口。

配套软件包的作用在于帮助开发者优化基于 AI 计算卡训练和推理的效率和流程，更方便快捷地开发 AI 应用。以华为昇腾硬件平台为例，部署 Deepseek-R1 时可能需要的配套软件包有异构计算架构（CANN）、推理引擎（Mindle）、集合通信库（HCCL）、基础设施管理平台（DCS 套件）等。


异构计算架构：整合 CPU、GPU、NPU 等不同处理器协同工作的计算模式，通过分工协作（如 GPU 加速并行计算、CPU 处理逻辑控制）来最大化硬件效能，适配 AI 大模型对海量算力的需求。典型代表包括英伟达 CUDA、华为昇腾 CANN。以 CANN（Compute Architecture for Neural Networks）为例，其是昇腾针对 AI 场景推出的异构计算架构，向上支持多种 AI 框架，包括 MindSpore、PyTorch、TensorFlow 等，向下服务 AI 处理器与编程，发挥承上启下的关键作用，是提升昇腾 AI 处理器计算效率的关键平台。


推理引擎：专为模型部署设计的优化工具，将训练模型转换为硬件高效执行的格式，集成量化压缩（FP32→INT8）、算子融合、内存复用等技术，显著降低推理延迟与资源消耗。典型代表包括vLLM、SG-Lang、英伟达NIM、华为 MindIE。以 MindIE（Mind Inference  Engine，昇腾推理引擎）为例，其是华为昇腾针对 AI 全场景业务的推理加速套件。通过分层开放 AI 能力，支撑用户多样化的 AI 业务需求，使能百模千态，释放昇腾硬件设备算力。向上支持多种主流 AI 框架，向下对接不同类型昇腾 AI 处理器，提供多层次编程接口，帮助用户快速构建基于昇腾平台的推理业务。

集合通信库：面向分布式训练的底层通信优化库，提供 AllReduce（梯度聚合）、Broadcast（参数同步）等高性能接口，利用 RDMA/NVLink 高速互联技术降低多节点通信延迟。典型代表如英伟达 NCCL、华为 HCCL。以 HCCL（ Huawei Collective  Communication Library）为例，其是基于昇腾 AI 计算卡的高性能集合通信库，提供单机多卡以及多机多卡间的数据并行、模型并行集合通信方案。


基础设施管理平台：集成了算力硬件虚拟化、异构算力管理、资源分配、弹性扩缩容、运维管理等一系列功能的 AI 大模型工具箱，支持 AI 大模型的全生命周期管理。市场参与者包括芯片厂商、云厂商、ICT 厂商等，典型代表包括英伟达 DGX SuperPOD、华为 DCS 套件、京东云 vGPU 算力池化平台、新华三灵犀平台。以华为 DCS 套件为例，其通过整合 ICT 硬件及进行系统级优化，提供统一运维管理、硬件资源虚拟化、异构算力资源管理和调度、灾备和安全等功能及服务。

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
