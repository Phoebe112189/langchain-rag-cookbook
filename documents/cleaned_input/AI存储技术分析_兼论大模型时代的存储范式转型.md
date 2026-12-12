---
eid: 9bd321670b586124954010df5357a01f6b42aae5
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
AI存储技术分析：兼论大模型时代的存储范式转型


提醒：更新下载，已领请忽略！

更新下载！《服务器基础知识全解终极版（第二版)》（含PPT和PDF）近日完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。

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

**存储系统基础知识全解（PDF）**

**存储系统基础知识全解（PPT版）**

服务器基础知识全解(PPT版)

服务器基础知识全解(PDF版)

SSD闪存技术基础知识全解（PPT版）

SSD闪存技术基础知识全解（PDF版）

（持续更新中...）


一、AI存储技术的核心特性：从数据管道到智能中枢

AI存储技术的本质是构建数据与算力之间的高效桥梁，其核心特性可概括为"三高一低"：

1\. 超高带宽：华为OceanStor A800在MLPerf测试中实现单框500GB/s带宽，是传统存储的8倍。这种性能提升源于其正交免背板架构和DataTurbo文件加速引擎，通过硬件层的信号完整性优化和软件层的协议栈精简，实现了端到端的零拷贝传输。

2\. 超高并发：SuperMicro Petascale存储服务器通过400G InfiniBand互联，单节点可提供3000万IOPS的随机读写能力。这种能力得益于其全闪存架构和NVMe over Fabrics协议，配合分布式元数据管理，有效解决了传统存储的锁竞争问题。

3\. 超大规模：AI训练需要处理EB级数据，华为存储支持512控制器横向扩展，单套系统可管理10万卡级GPU集群。其数据编织技术通过全局元数据目录，实现了跨地域、跨介质的数据统一视图，解决了传统存储的孤岛问题。

4\. 低时延：在推理场景中，首Token时延直接影响用户体验。OceanStor A800通过多级KV Cache缓存技术，将首Token时延降低78%，单卡推理吞吐量提升60%。这种优化源于其存储与计算的深度协同，通过硬件加速单元实现数据预处理和特征提取的卸载。

二、AI存储架构演进：从分层到融合的范式革命

当前AI存储架构呈现三大演进方向：

1\. 分布式存储的深度优化

协议栈革新：传统NFS/SMB协议已无法满足AI需求，Lustre、BeeGFS等并行文件系统通过RDMA直连GPU，实现了接近本地存储的访问性能。华为OceanStor A800则采用自研的AI-FS协议，支持张量、向量等新型数据格式，内置RAG知识库消除大模型幻觉。

数据布局优化：基于访问热度的动态分层技术成为标配。例如，热数据采用3D QLC SSD（如西部数据产品），冷数据使用HAMR（热辅助磁记录）硬盘，通过智能缓存策略实现性能与成本的平衡。

2\. 存算一体架构的突破

数字存算：三星LPDDR6-PIM技术将计算单元集成到内存控制器，在保持高带宽的同时降低数据搬运功耗。联发科3nm芯片通过数字存内计算实现12TOPS/mm²的算力密度，能效比提升3倍。

模拟存算：清华大学团队提出的POSIT编码格式，在4T Gain Cell存储单元上实现浮点计算重构，能耗降低40%。这种技术特别适合卷积神经网络等计算密集型任务。

3\. 云边协同架构的兴起

边缘端：后摩智能的端侧AI芯片通过Flash内计算和2.5D封装，在3D NAND上直接运行大模型推理，解决了边缘设备的存储瓶颈。

云端：AWS的FSx for Lustre与S3的集成，实现了训练数据的高速缓存和长期归档的无缝衔接，成本降低50%。

三、AI存储需求图谱：从算力匹配到智能驱动

AI存储的需求可分为三个维度：

1\. 性能需求

训练阶段：需要顺序带宽大于10GB/s（如GPT-4训练需20GB/s），随机IOPS大于100万（小文件加载场景）。传统SAN存储的1GB/s带宽和10万IOPS已无法满足需求。

推理阶段：要求微秒级时延和百万级QPS。例如，智能客服系统需要单节点支持10万并发请求，传统NAS的毫秒级时延和千级QPS成为瓶颈。

2\. 数据管理需求

版本管理：AI模型训练通常需要保存数千个检查点，传统文件系统的元数据操作性能不足。华为存储的全局元数据目录支持每秒百万次元数据操作，满足大规模版本管理需求。

数据安全：AI数据包含大量敏感信息，存储内生安全成为刚需。华为的防勒索引擎通过AI行为分析，将攻击检测准确率提升至99.99%。

3\. 智能驱动需求

数据预处理：存储系统内置数据清洗、标注和特征提取模块，如华为的RAG知识库，可在存储层直接生成训练数据集，减少CPU负载30%。

智能调度：基于强化学习的存储资源调度算法，可根据训练任务的实时负载动态调整数据布局，提升算力利用率20%。

四、传统存储的局限与AI存储的范式超越


五、技术演进路线图与产业实践

1\. 短期（1-3年）：

*   全闪存存储成为主流，3D QLC SSD渗透率超过50%。

*   存算一体芯片在边缘端大规模商用，如后摩智能的端侧大模型推理芯片。

*   存储系统内置数据治理工具，实现从数据湖到训练集的自动化流水线。


2\. 中期（3-5年）：

*   光子存储技术（如Lightmatter Envo）进入商用，实现PB级数据的秒级传输。

*   量子存储技术取得突破，解决大模型参数的超密集存储问题。

*   存储系统与AI框架深度融合，支持动态计算图的存储优化。


3\. 长期（5-10年）：

*   神经形态存储架构成为主流，模拟人脑的突触可塑性实现数据的智能存储。

*   基于区块链的存储系统实现数据主权的去中心化管理。

*   存储介质与生物芯片结合，实现DNA存储与神经网络计算的直接交互。


六、结论：重构数据与算力的共生关系

AI存储技术的演进本质上是数据与算力关系的重构。传统存储作为独立的基础设施层，已无法满足大模型时代的需求。未来的AI存储将呈现"四个融合"特征：

1\. 存算融合：存储单元直接参与计算，消除冯·诺依曼瓶颈。

2\. 软硬融合：硬件架构与软件栈深度协同，实现端到端优化。

3\. 云边融合：构建全局统一的存储资源池，支持任意地点的数据访问。

4\. 数智融合：存储系统具备数据智能处理能力，成为AI应用的核心组件。

对于AI及大模型方案设计者，需在以下方面进行技术布局：

*   架构选型：优先选择支持NVMe-oF和存算一体的存储系统。

*   数据策略：建立分层存储体系，采用智能缓存和数据生命周期管理。

*   性能优化：通过RDMA、GPU Direct等技术减少数据搬运开销。

*   安全防护：部署存储内生安全方案，防范AI驱动的新型攻击。


华为OceanStor A800等标杆产品的实践表明，AI存储的性能突破不仅依赖硬件创新，更需要从架构设计、协议栈优化到智能算法的全栈协同。只有构建数据与算力的共生关系，才能释放大模型的真正潜力。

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
