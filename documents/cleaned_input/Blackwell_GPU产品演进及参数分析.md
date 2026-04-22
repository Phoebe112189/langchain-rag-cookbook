---
eid: d4fb0cd38846c49c5078798058ae34bc5870d701
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Blackwell GPU产品演进及参数分析


以下文章来源于智能计算芯世界 ，作者浩仔

[

![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM4ONlceHMYss7hGyk8VbObFSZv6HkSrboyxiaL4ygDCtfg/0)

**智能计算芯世界** .

聚焦人工智能、芯片设计、异构计算、高性能计算等领域专业知识分享。

](#)


2024 年 3 月，Nvidia 发布新的 Blackwell 系列 GPU 和 GB200 NVL72 架构，引发整个产业链的热议和分析研究。然而，因其前所未有的计算和功率密度，NVL72 系统设计带来极大复杂性，包括电力输送、过热、水冷供应链提升、快速断开连接漏水、各种电路板复杂性、Blackwell 的 CoWoS-L 封装技术设计问题，整个 2024 年都伴随着 GB200 交付延迟的消息。

本文内容来自“[Blackwell GPU产品演进及参数分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247533140&idx=1&sn=6e5005b2032a673809be838de08796d6&scene=21#wechat_redirect)”，附PPT和PDF，“[Blackwell GPU性能/TCO深度分析：B100、B200、GB200 NVL72](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247533105&idx=1&sn=3226f61587f4751e9ae8a24e3f7df45f&scene=21#wechat_redirect)”。

Blackwell架构与技术创新

*   先进制造工艺：采用 3nm 或 4nm 先进制程工艺，晶体管密度大幅提高，从而在相同芯片面积上集成更多的核心与功能，为性能提升和功耗降低奠定了基础。


*   **优化的 CUDA 核心设计：CUDA 核心经过重新设计，对于混合精度计算的吞吐量显著提升，更好地满足 AI 和机器学习任务中大量的混合精度运算需求。**
*   **新一代光线追踪技术：专用的光线追踪（RT）核心算法得到改进，能够更快速、准确地生成逼真的光线追踪效果，如实时的光影、反射和阴影等，提升了图形渲染的真实感。**
*   **DLSS 升级：推出了新一代的深度学习超级采样（DLSS）技术，利用 AI 对低分辨率图像进行实时上采样，在不损失视觉质量的前提下，有效提高游戏帧率。**

###

### 性能提升

*   **算力大幅增强：以 B200 为例，相比 Hopper 系列的 H100，FP16/BF16 算力从 989TFlops 升级到 2250TFlops，提升了 2.25 倍；FP8 算力从 1979TFlops 升级到 4500TFlops。**
*   **内存带宽显著增加：从 Hopper 系列 H100 的 3.4TB/s 和 H200 的 4.8TB/s 增加到 Blackwell 系列的 8.0TB/s，更高的内存带宽直接提高了推理吞吐量和交互性，使 GPU 在处理大规模数据和复杂模型时更加高效。**
*   **NVLink 升级：从 Hopper 的 NVLink Gen4 双向 50GB/s 升级到 Blackwell 的 Gen5 双向带宽 100GB/s，同样是 18 个 NVLink 端口，总双向带宽达到 1800GB/s，大大增强了多 GPU 之间的通信速度和协同工作能力。**

###

### 产品形态丰富

*   **GB200 Superchip：包含一个 Grace 72 核的 ARM CPU 和 2 个 B200，拥有 384GB 的 GPU 内存，带宽为 16TB/s，通过 NVLink C2C 实现 CPU 与 GPU 900GB/s 带宽互联，在 AI 计算方面具有强大的性能。**
*   **GB200 NVL2：包含 2 块 Grace CPUs 和 2 块 B200 GPU，采用风冷设计，基于 NVIDIA MGX 平台实现单节点 2 块 B200 GPU，适用于对散热要求较高的场景。**
*   **GB200 NVL4：为低功耗的单服务器解决方案，集成了 4 个 B200 和 2 个 Grace CPU，总共包含 1.3TB 的一致性内存，相比 GH200 NVL4，GPU 整体性能提升 2.2 倍，训练性能提升 1.8 倍。**
*   **GB200 NVL72：扩展为机架规模，单个机架包含 72 个 B200 芯片全互联，具备强大的计算能力和高速的互联网络，适用于大规模的 AI 训练和推理任务。**


**相关阅读：**

*   **[海思昇腾920芯片解析：达芬奇架构进化与AI算力跃迁](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759181&idx=1&sn=4c1cd87ea5b8f4f10d48e4c3b0943c0b&scene=21#wechat_redirect)**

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
