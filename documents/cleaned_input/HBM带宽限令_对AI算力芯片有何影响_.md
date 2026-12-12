---
eid: f5c8ddbbba50c6a37ff46cb61cc5fb9fda1fe0e2
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
HBM带宽限令：对AI算力芯片有何影响？


下载提醒：服务器基础知识全解终极版（第二版)，存储系统基础知识全解（终极版），SSD闪存技术基础知识全解（含PPT和PDF）近期完成更新（已领请忽略），请购买过“架构师技术全店资料打包汇总(全)（46份）”的读者，请在微店留言获免费取更新。

2024年 12月，美国进一步修订管制条例，将技术参数从传统的技术节点（nm）细化升级，限制存储单元面积小于 0.0019µm²或存储密度大于 0.288Gb/mm²的 DRAM，从而控制本身就是多个DRAM 通过 TSV 工艺堆叠封装的 HBM。2025 年 1 月，美国发布新一轮禁令，涵盖HBM2e、HBM3、HBM3e 等尖端规格，基本封锁了中国获取最新 HBM 技术的渠道，同时加强供应链管控，限制使用美国技术的海外企业（如三星、SK 海力士）向中国供货。


H20 应用广泛&重要性高，新限令凸显美国 AI 战略

今年以来国产厂商积极采购，美国迅速禁用以限制中国 AI 进展。H20 是从英伟达H200 裁剪而来，保留了 NVLink4.0 和 NVSwitch3.0 的 900GB/s 的卡间高速互联带宽，并支持 128GB/s 双向带宽的 PCIe Gen5。相较于英伟达 A800、H800 等，H20 在 FP8 算力、显存配置、卡间互联带宽、PCIe 连接等方面都有显著优势。2025 年前三个月，受DeepSeek 低成本 AI 模型需求旺盛推动，H20 订单量激增，包括字节跳动和阿里巴巴在内的中国科技公司已大规模订购英伟达 H20 服务器芯片，总金额高达 160 亿美元，用于人工智能模型的训练与推理。由此可见，美国 HBM 限令聚焦中国云厂商的 AI 训练及推理，未来 HBM 限令可能因为国内厂商使用的高性能 AI 芯片变化而进一步升级，无论是国产还是海外进口 AI 芯片。

主流 AI 芯片 HBM 配置

海外旗舰 AI 芯片普遍配置最新 HBM3e，算力快速增长驱动 HBM 代际升级，带来带宽跃升。以英伟达旗舰产品 GB200 为例，其采用 HBM3e 显存，实现 16384 GB/s 的超高带宽和 384GB 容量，较 H100（HBM3 3430 GB/s）带宽提升近 4 倍，容量增加 3.8倍，下一代 GB300 预计将延续这一技术路线。类似地，AMD MI350X 也搭载 HBM3e，其 6144 GB/s 带宽较前代 MI300X（HBM3，5427 GB/s）提升显著。带宽的跃升式发展在历代 HBM 产品对比中更为明显：从 HBM2（如 V100 的 900 GB/s）到 HBM2e（A100的 2039 GB/s），再到 HBM3/HBM3e，每代技术迭代都带来 50%-100%的带宽提升，从HBM2 的 1000 GB/s 左右大幅跃升至 HBM3e 的 5000 GB/s 以上；显存容量也从 HBM2时代的 32-80GB 大幅提升至 HBM3e 时代的 288-384GB，更好地满足了 LLM 等内存密集型应用需求。AI 芯片算力增长推动 HBM 配置不断升级迭代，通过高多层堆叠等技术创新，在单位面积带宽密度上实现突破，从而带来整体 HBM 带宽的跃升。


国际先进 HBM 持续迭代升级，主流 AI 芯片配置继续提升。随着大模型对算力和存储带宽的需求激增，下一代 HBM 技术正迎来关键升级，主要聚焦于带宽提升、容量扩展、能效优化三大方向。HBM4 标准于 2025 年 4 月 17 日正式发布，其带宽显著提升。HBM4 支持 2048 位接口，传输速度高达 8 Gb/s，总带宽可达 2 TB/s，可满足 10 万亿参数模型需求。代工方面，SK 海力士采用台积电 3nm 工艺（原计划 5nm），三星用4nm 工艺。三星已成功试产 16 层 HBM3 样品，计划用于 HBM4 量产。


HBM 显存带宽需求如何测算？

AI 芯片显存带宽需求可由算力及带宽利用率计算得出大致范围。从算力利用的角度看，AI 芯片所需要的 HBM 带宽可以简化为计算单元需要的数据吞吐量÷实际有效带宽利用率，需要确保在数据吞吐量达到峰值且实际带宽利用率处于较低水平时带宽仍能够喂饱计算单元，避免因 HBM 带宽不足而闲置算力。

其中，数据吞吐量可以进一步分解为算力（TOPS）×每次计算传输数据量，数据传输量主要取决于数据类型，如 INT8=1字节，FP16=2 字节，而实际带宽利用率代表计算单元实际需要从 HBM 读取的数据比例，主要受到数据复用率影响。

因此，AI 芯片所需 HBM 显存带宽主要受到两个变量影响：1）芯片所能达到的算力峰值，与所需带宽成正比；2）芯片数据复用、缓存优化情况，与所需带宽成反比。


以英伟达A100芯片为例，其FP16算力达到312 TFLOPS，假设其最低带宽利用率在 30-40%区间，因此对于显存带宽需求在 1560-2080 GB/s 区间，其使用的 HBM 带宽需要满足上述带宽要求。假设带宽需求取中值 1820 GB/s，对应 4 颗HBM2e 或 3 颗 HBM3。


限令影响 AI 训练/推理效果，国产厂商如何应对？

硬件方面，可使用 Chiplet 封装等技术实现技术跃升。由于美国 HBM 新一轮禁令主要限制显存带宽和互联带宽及其总和，要求均不得达到 H20 的参数，故国内厂商可以通过降低单芯片 HBM 数量、减配、减少互联接口数量等措施应对。

具体而言，主要有三种可能的应对方式：1）减少 HBM3e 的数量，从而降低单芯片的显存带宽；2）减少I/O 接口数量，从而降低接口总带宽；3）将 HBM3e 替换为较低版本的 HBM2，降低总显存带宽。

另外，同样可以使用特殊封装技术以制造先进 AI 芯片，Chiplet 技术是一种利用先进封装方法将不同工艺/功能的芯片进行异质集成的技术。核心思想是先分后合，即先将单芯片中的功能块拆分出来，再通过先进封装模块将其集成为大的单芯片。不同芯粒可以根据需要来选择合适的工艺制程分开制造，再通过先进封装技术进行组装。


软件优化方面，国内云厂商可能选择转向低参数模型+分布式训练模式，以缓解算力瓶颈。低参数模型硬件对存储和计算资源的需求较低，更适合在现有硬件条件下运行，同时训练速度更快，能够在有限的硬件资源下更快地完成训练任务，对于需要快速迭代和优化的 AI 应用场景尤为重要，阿里最新发布天问 3.0 大模型参数量仅 2350 亿。

另外，分布式训练将训练任务分解并分配到多个计算节点上共同完成，从而充分利用算力资源、提高训练速度和效率，从而能够训练更大、更复杂的模型，提高模型的精度和性能。

另外，以英伟达为代表的海外厂商可能采取降规降价的方式应对。未来海外厂商可能推出更多降规版 AI 芯片以符合 HBM 限令要求，具体方式可能有使用非 HBM 内存，如 GDDR 等进行替代，或可用于 AI 推理，减轻国内云厂商算力不足的压力。应对限令冲击，英伟达计划推出降规版 Blackwell 芯片特供中国。

据路透社消息，英伟达计划推出中国特供版 Blackwell 芯片，价格在 6500-8000 美金，低于 H20 的 10000-12000 美金。此款芯片将基于英伟达 RTX Pro 6000D，并使用 GDDR7 内存，以此配合美国对 HBM 的出口管制要求，另外新款芯片不会采用台积电 CoWoS 先进封装技术。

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


*   [SiFive P870高性能CPU，探讨RISC-V的未来](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514773&idx=1&sn=8a1c64046b9b1887cef16bb23375a824&chksm=faa2429fcdd5cb89b097720f0858d211dc2e7526a0fd9c6a0b83a198e46eb6a1a727cc59f36b&scene=21#wechat_redirect)

*   [CPU超频和倍频技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514710&idx=1&sn=6b6996aaf48b1dde697b2e52edd9ecb2&chksm=faa2425ccdd5cb4aebc3d5f55edd01c5f28374cb156acca59e6b17e1e5a12538863cb4ecf702&scene=21#wechat_redirect)

*   [CPU技术路线、分类及全球市场竞争现状](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514529&idx=1&sn=c0a5dd78bac69aafadb2ff6bc369dd40&chksm=faa241abcdd5c8bde016870466a835f5d38357104a9ada4908803a8583d5b045db9b869e2d50&scene=21#wechat_redirect)

*   [CPU处理器散热技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514417&idx=1&sn=271d86a8a68456c06a46992e74209617&chksm=faa2413bcdd5c82d40d026a4b67fcdaadaebeeee27b388ecd16ff0c5a395ad7c7a3ab867e316&scene=21#wechat_redirect)

*   [CPU处理器主要技术指标](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514031&idx=1&sn=f28692def11251906cd93dcb4421f618&chksm=faa24fa5cdd5c6b33d27ac6a3b3f84f302fe27fb5dd0e03e2c9d758f8212e28c2001f33733f6&scene=21#wechat_redirect)

*   [CPU处理器的基本结构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514024&idx=1&sn=45c46ad82d8989fa57288b3b469d6b7d&chksm=faa24fa2cdd5c6b4fad77111de3e3574897fd678dd50872df924190175ab141abc802cede2d7&scene=21#wechat_redirect)

*   [鲲鹏CPU系列技术产业介绍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514023&idx=1&sn=602224fb8be2b821de810943338c7cf9&chksm=faa24fadcdd5c6bb167f230d3943bd57b0fbdd9cbaf285b5f0e7733ee6a353062ac3e0f7acd8&scene=21#wechat_redirect)

*   [英伟达CPU ，吊打Intel和AMD？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512122&idx=1&sn=c9746280ec4c7ec12bc9bccf451a4b2b&chksm=faa24830cdd5c126f985b4f557ba135a52f6831b0c6b28f0cd66cd94068ee520c689b034f70a&scene=21#wechat_redirect)

*   [Intel下一代数据中心CPU：Chiplet设计，性能240%提升](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512116&idx=1&sn=b635dca3648cafecd3379d44cf4de7b1&chksm=faa2483ecdd5c12809b33c8dffd6388a2ec7173d961f123bc13ed16b8207378969cafa52740f&scene=21#wechat_redirect)

*   [Intel揭示2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512115&idx=1&sn=068ca02aa6e384aa3f99f02a74843dd5&chksm=faa24839cdd5c12ff2ace4b2407675bb34ee3afb2c3d948c6c41b48a895b99ff0bbbb796b7bf&scene=21#wechat_redirect)

*   [NVIDIA最强CPU芯片架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512000&idx=2&sn=bc42b268fda8d49bce67818dd214b474&chksm=faa257cacdd5dedc3c0d49138eb1c9b2ecb78a3dccb04782b08fcded97d22b33f68eb6ad348d&scene=21#wechat_redirect)

*   [俄罗斯自研CPU大战华为&英特尔：一项测试领先鲲鹏](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510907&idx=1&sn=c5441ce99fb8303388b16a3c4af74deb&chksm=faa25371cdd5da6770f9e327f5b781b5964507ab06968c5bbea8b8e33b36d60ca973b52e5f74&scene=21#wechat_redirect)

*   [兆芯CPU+GPU技术路线](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509958&idx=1&sn=acf2a44fab4fd9d7bdab4cb6ec82daf7&chksm=faa25fcccdd5d6daa0c69444a70d15fcdd93516f52a2888bb42eb76b848aec71d641a47322bb&scene=21#wechat_redirect)

*   [数据中心CPU芯片，ARM可堪重负？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510739&idx=1&sn=143e86c0355b89cbf4121ba854bdfee1&chksm=faa252d9cdd5dbcf1bef0c6e19500c995b2405057e365eb979abdc5b5dad18fa757a5d351841&scene=21#wechat_redirect)

*   [CPU生态、价值与机遇研究](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509522&idx=2&sn=ba2256c594d6aa141f966c270b0fcb20&chksm=faa25e18cdd5d70e72f516c86415f216503a204ef431b0d4c7ba2abf8d8962a645a20fca9c7b&scene=21#wechat_redirect)

*   [CPU处理器未来技术演进方向](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507779&idx=2&sn=baf06df9ac1303628380aebf62d44e73&chksm=faa22749cdd5ae5f7cd0ecceb3cb272c3d8843550daefd481ffef8315fdcbf7d3594be7dc5cb&scene=21#wechat_redirect)

*   [信创从芯开始，CPU实现国产有多难？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507775&idx=1&sn=5fbadf65a6822088f17e1d594c4fc48e&chksm=faa22735cdd5ae231bec819b3e9f770146131b86973ceb981befd308444deee191961dd83ff6&scene=21#wechat_redirect)

*   [CPU行业专题：国产替代空间及格局](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506997&idx=2&sn=546dfa0eae93a4e6fd217e325020f421&chksm=faa2243fcdd5ad29a98f5162a1927c66c5d41cfa3aaec1de10ed16bffd6f6f9fede178b816e6&scene=21#wechat_redirect)

*   [CPU技术路线、分类及全球市场竞争状态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506254&idx=1&sn=b940a5b6bc83664a9ea49e45fe719d34&chksm=faa22144cdd5a8527111db50b5a4282aba7d5e4eadfdb8506c38c72ef26d327159ea9aecf65a&scene=21#wechat_redirect)

*   [CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

*   [CPU研究框架：CPU国产替代空间广阔](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504939&idx=1&sn=6c80408d84e9cbda529573ad7a722f7e&chksm=faa22c21cdd5a5377065dcafa35d453383f9d9796663cf0e4f1462c4a84c9f344608c9bd169f&scene=21#wechat_redirect)

*   [中流击水：六大国产CPU厂商分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504392&idx=1&sn=8e4b16a219038fbf67e30d074ec8da18&chksm=faa22a02cdd5a31468c8095af22e7cbf372f7ff7dc8b0d90f4286677af4f1d669a426787237c&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
