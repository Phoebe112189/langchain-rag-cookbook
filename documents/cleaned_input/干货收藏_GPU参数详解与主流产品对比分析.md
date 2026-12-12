---
eid: 2e4a7857d6217ad8b649b4cd39ce1d10800f92bd
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
干货收藏：GPU参数详解与主流产品对比分析


提醒：更新下载，已领请忽略！

《服务器基础知识全解终极版（第二版)》、SSD闪存技术基础知识全解（含PPT和PDF）近期完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。由于打包资料持续增加，价格也**即将**会随之上涨，**因此，买的早就是优势。**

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


GPU作为现代计算系统中的核心组件，其性能参数直接影响着图形渲染、科学计算和人工智能等领域的应用效果。本文将全面解析GPU的核心参数体系，包括算力、显存、架构特性等关键指标，并深入分析当前市场上主流GPU产品的参数细节与性能表现。从消费级显卡到数据中心级加速卡，从国际巨头产品到国产GPU新锐，我们将为您提供一个全面的GPU性能评估框架，帮助您理解不同应用场景下如何选择最适合的GPU解决方案。


GPU核心参数体系解析
-----------

GPU（Graphics Processing Unit）作为现代计算系统的核心组件，其性能表现由一系列关键参数决定。理解这些参数的含义及其相互关系，对于正确评估GPU性能、选择适合特定应用场景的产品至关重要。

### 基础计算单元

**CUDA核心/流处理器**是GPU最基本的计算单元，负责执行图形渲染和通用计算任务。NVIDIA称之为CUDA核心，AMD则称为流处理器(Stream Processor)。核心数量直接决定了GPU的并行计算能力——核心越多，GPU同时处理任务的能力越强。例如，RTX 4090拥有16384个CUDA核心，而专业级的RTX 6000 Ada则达到18176个。值得注意的是，不同架构的GPU核心效率可能有显著差异，单纯比较核心数量并不总能准确反映性能差异。

**Tensor核心**是NVIDIA为深度学习任务专门设计的计算单元，能够高效执行矩阵运算。从Volta架构开始引入，Tensor核心可以大幅提升AI训练和推理的性能。例如，A100的Tensor核心支持TF32精度，能在几乎不损失精度的情况下提供接近FP16的计算速度。Tensor核心的代数越高，通常意味着AI计算效率越高，如Ada Lovelace架构的第四代Tensor核心相比Ampere架构的第三代有显著性能提升。

**RT核心**是专用于光线追踪计算的硬件单元，主要存在于消费级显卡中。数据中心级GPU通常不包含RT核心，因为其设计更侧重通用计算而非图形渲染。RT核心通过加速光线与场景几何体的相交测试，使实时光线追踪成为可能。例如，RTX 4090的光线追踪性能相比前代有显著提升，这主要归功于其第三代RT核心的改进。

### 显存系统

**显存容量**决定了GPU能够一次性处理的数据量，对于大型模型训练和高分辨率渲染至关重要。显存不足会导致频繁的数据交换，严重影响性能。例如，A100提供40GB和80GB两种显存配置，而RTX 4090则为24GB GDDR6X。在处理像DeepSeek LLM 67B这样的大型语言模型时，大显存GPU如A100 80GB能够更高效地运行，减少因显存瓶颈导致的训练中断。

**显存带宽**衡量GPU与显存之间的数据传输速率，单位通常是GB/s。高带宽对于需要频繁访问显存的任务(如AI训练)尤为重要。显存带宽由显存类型和位宽决定，HBM2e显存(如A100使用的)提供高达2TB/s的带宽，远高于GDDR6/GDDR6X。可以用公式表示：显存带宽=显存频率×显存位宽/8。例如，RTX 4090的GDDR6X显存带宽为1TB/s左右，而A100的HBM2e显存带宽可达2TB/s。

**显存类型**直接影响带宽和能效。目前主流类型包括：

*   GDDR6/GDDR6X：消费级显卡常用，性价比高，如RTX 4090使用GDDR6X

*   HBM2e/HBM3：数据中心级显卡使用，高带宽但成本高，如A100使用HBM2e，Blackwell Ultra使用HBM3e

*   GDDR7：新一代显存技术，预计将用于RTX 50系列，位宽可能高达512-bit


### 计算性能指标

**浮点性能**以TFLOPS(每秒万亿次浮点运算)为单位，是衡量GPU计算能力的关键指标。根据精度不同，可分为FP64(双精度)、FP32(单精度)、FP16(半精度)等。例如，RTX 4090的FP32性能高达82.58 TFLOPS，而A100的FP16性能为312 TFLOPS。不同精度的性能差异很大，AI训练通常使用FP16或BF16，而科学计算可能需要FP64。

**功耗(TDP)**表示GPU的热设计功耗，影响散热设计和电源需求。高性能GPU如RTX 4090 TDP达450W，而专业卡如RTX 4000 Ada仅140W。功耗不仅影响运行成本，还决定了部署密度——低功耗GPU如T4(70W)可在1U服务器中部署8张。

**制造工艺**以纳米(nm)为单位，影响晶体管密度和能效。先进工艺如4nm(Blackwell)相比上一代5nm(Hopper)能提供更高性能和更低功耗。工艺进步是GPU性能提升的重要驱动力，例如从Ampere(7nm)到Ada Lovelace(4nm)的转变带来了显著的能效提升。

_表：GPU核心参数体系概览_


理解这些核心参数及其相互关系，是评估GPU适用性的基础。在实际应用中，需要根据具体工作负载特点，权衡不同参数的重要性。例如，AI训练通常需要高显存容量和带宽，而推理任务可能更关注能效比；图形渲染则需要强大的CUDA核心和RT核心支持。

国际主流GPU产品参数分析
-------------

国际GPU市场中，NVIDIA凭借其完整的产品线和领先的技术实力占据主导地位，其产品覆盖从消费级到数据中心级的各个细分市场。了解这些主流GPU产品的参数细节，对于正确选择适合特定应用场景的硬件至关重要。

### 数据中心级GPU

**NVIDIA A100**基于Ampere架构，至今仍是AI训练领域的"黄金标准"。其核心优势在于80GB HBM2e显存和高达2TB/s的显存带宽，特别适合大规模模型训练。A100的FP16性能达到312 TFLOPS，支持NVLink互联(600GB/s带宽)，在多卡并行训练时表现尤为出色。例如，在训练类似DeepSeek LLM 67B这样的大型语言模型时，A100集群能够保持高效稳定的性能。A100还支持TF32精度，这种特殊的计算格式能在几乎不损失精度的情况下提供接近FP16的计算速度，显著提升训练效率。

**NVIDIA H100**作为Hopper架构的代表，相比A100有显著提升。它采用80GB HBM3显存，带宽提升至3.35TB/s，特别优化了Transformer架构的处理效率。H100引入了Transformer Engine，能够自动在FP8和FP16精度之间切换，在保持模型精度的同时最大化性能。在实际应用中，H100训练大型语言模型的速度可达A100的2-3倍。H100也是首个支持PCIe 5.0和NVLink 4.0的GPU，卡间互联带宽高达900GB/s。

**Blackwell架构GPU**是NVIDIA在2025年推出的新一代产品，包括B100、B200和旗舰B300。Blackwell Ultra B300配备288GB HBM3e显存，FP8精度算力高达15 PFLOPS，是H100的3.75倍。Blackwell引入了新的精度格式，FP4 Tensor Core可提供惊人的30 PFLOPS算力。在实际应用中，Blackwell Ultra NVL72机柜(含72颗B300 GPU)完成6710亿参数DeepSeek-R1模型的推理仅需15秒，而H100系统需要1.5分钟。Blackwell还优化了能效比，虽然单卡TDP高达1000W，但单位算力的功耗显著降低。

**NVIDIA T4**是面向推理场景的节能型GPU，仅70W TDP却提供16GB GDDR6显存。其优势在于高密度部署——1U服务器可容纳8张T4，对TensorRT的良好支持使其成为在线推理服务的理想选择。T4的INT8性能达到130 TOPS，特别适合需要低延迟响应的应用场景，如实时图像识别、语音处理等。虽然不适合训练大型模型，但在部署优化后的推理模型时，T4能提供出色的性价比。

### 消费级与工作站GPU

**RTX 4090**作为消费级旗舰，拥有16384个CUDA核心和24GB GDDR6X显存，FP32性能高达82.58 TFLOPS。虽然定位为游戏显卡，但其强大的计算性能使其在AI领域也表现出色。对于已经训练好的模型进行推理，RTX 4090反应迅速；对于参数量在7B-13B的中等规模模型微调，也能胜任。但需注意，4090不支持NVLink，多卡并行效率低，且450W的高功耗对散热系统要求严格。作为消费级产品，其驱动也未针对AI应用进行特别优化，长期运行的稳定性可能不如专业卡。

**RTX 6000 Ada**是Ada Lovelace架构的专业旗舰，拥有18176个CUDA核心和48GB GDDR6 ECC显存，FP32性能91.1 TFLOPS。相比消费级的4090，RTX 6000 Ada增加了ECC纠错功能，提升了长时间运行的稳定性；支持NVLink(80GB/s带宽)，适合组建双卡工作站；专业驱动也针对AI应用进行了优化。在处理复杂的AI计算时，如运行DeepSeek模型或对中等规模模型进行微调，RTX 6000 Ada能提供更流畅的体验。但其价格也远高于4090，适合预算充足的专业用户。

**RTX 4000 Ada**是RTX 6000 Ada的"青春版"，配备20GB ECC显存，适合AI入门与中小规模部署。它保留了Ada Lovelace架构的核心特性，如第四代Tensor Core和第三代RT Core，但CUDA核心数和显存容量有所缩减。对于运行经过量化的DeepSeek模型推理，或对1B-7B参数量的模型进行微调实验，RTX 4000 Ada是一个性价比不错的选择。其TDP仅140W，对电源和散热要求相对宽松，适合空间有限的工作站环境。

### 架构对比与演进

从Ampere到Hopper再到Blackwell，NVIDIA的数据中心GPU架构持续演进，每一代都带来显著的性能提升：

_表：NVIDIA数据中心GPU架构演进对比_


消费级与专业级GPU的差异不仅体现在硬件规格上，更反映在软件支持和稳定性上。专业卡如RTX 6000 Ada配备ECC显存防止数据错误，驱动经过更严格的测试认证，支持多卡协同工作；而消费卡如RTX 4090虽然原始算力强劲，但缺乏这些企业级功能，不适合关键业务场景。

值得注意的是，NVIDIA在GTC 2025还预告了下一代Rubin架构GPU，计划于2026年推出。Rubin将采用HBM4显存，FP4精度算力预计达50 PFLOPS，是Blackwell Ultra的3.3倍。这一持续快速的技术演进，使得GPU在AI和高性能计算领域的应用边界不断扩展。

国产GPU产品参数与性能对比
--------------

随着中国科技实力的提升和国际环境的变化，国产GPU产业近年来迅速发展，在人工智能、高性能计算等领域涌现出一批具有竞争力的产品。国产GPU虽然在整体性能上与行业龙头仍有差距，但在特定应用场景下已展现出独特优势，并逐步构建起自主生态。

### 主流国产GPU产品线

**华为昇腾910B**基于自研达芬奇架构，采用7nm工艺制造，FP16峰值算力高达376 TFLOPS，与英伟达A100处于同一水平。其功耗控制在350W，能效比表现优异，支持400GB/s的HBM内存带宽。昇腾910B兼容华为自研的MindSpore框架，在实际应用中表现出色——与百度在自动驾驶领域合作时，优化算法性能提升2倍以上，功耗降低80%。不过，昇腾系列目前良品率仍有提升空间，可能影响大规模部署的稳定性。

**寒武纪MLU590**采用MLUv02扩展架构，云端和端侧应用兼顾，FP16算力314 TFLOPS，配备80GB显存和惊人的2TB/s带宽。其独特之处在于灵活的扩展性：以TP(单个IPU核心)和MTP(多个IPU核心组成的Cluster)为基本单元，可根据需求配置从端侧到云端的各种算力规模。MLU590在分布式计算和大规模模型训练中表现突出，通过MLU-Link技术可实现高效的多卡多机并行。

**海光K100系列**包括K100 AI版和标准版两个变种。K100 AI版专注于AI训练，提供196 TFLOPS的FP16算力，64GB显存和896GB/s带宽；标准版则侧重高精度通用计算，FP64性能更优。海光DCU兼容"类CUDA"环境，支持ROCm版的飞桨框架，便于现有CUDA应用的迁移。通过硬件和软件协同优化，海光K100在大模型场景化落地方面展现出较强实力。

**天数智芯**推出了训练与推理两条产品线：天垓100专注训练，提供147 TFLOPS(FP16/BF16)算力，虽然显存带宽仅64GB/s，但卡间互联带宽高达1.2TB/s，在分布式训练中优势明显；智铠100则专攻推理任务，提供200 TFLOPS的推理算力，功耗仅150W，能效比极高，适合安防、金融等对功耗敏感的场景。天数智芯产品兼容CUDA生态和主流深度学习框架，降低了用户的迁移成本。

### 性能参数对比分析

国产GPU在关键性能指标上已取得长足进步，不同产品各有所长：

**算力表现**：华为昇腾910B以376 TFLOPS(FP16)领跑，寒武纪MLU590以314 TFLOPS紧随其后，两者均已达到国际旗舰水平。海光K100 AI版(196 TFLOPS)和天数天垓100(147 TFLOPS)虽然绝对值较低，但在特定优化场景下能发挥出接近理论值的实际性能。天数智铠100虽专注推理，200 TFLOPS的推理算力也能满足大多数行业应用需求。

**显存系统**：寒武纪MLU590的80GB显存和2TB/s带宽最为突出，甚至超过英伟达A100的80GB HBM2e(2TB/s)。海光K100系列的64GB显存和896GB/s带宽适合显存密集型任务，华为昇腾910B的64GB显存和392GB/s带宽在强大算力加持下也能应对多数深度学习场景。天数智芯产品的显存配置(32GB)相对较小，但通过高效的卡间互联弥补了这一不足。

**功耗效率**：国产GPU在能效设计上各有侧重。华为昇腾910B、海光K100 AI版和寒武纪MLU590均采用350W高功耗设计，追求极致性能；海光标准版降至300W，在算力和能效间取得平衡；天数天垓100以250W实现较好能效比；而专注推理的智铠100仅150W，是低功耗应用的理想选择。

**相关阅读：**

*   **[海思昇腾920芯片解析：达芬奇架构进化与AI算力跃迁](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759181&idx=1&sn=4c1cd87ea5b8f4f10d48e4c3b0943c0b&scene=21#wechat_redirect)**

*   **[DeepSeek的终局剖析：大模型赛道机遇与挑战](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650759551&idx=1&sn=06357ed021e42dcd9bbcca7cdb287abf&scene=21#wechat_redirect)**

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
