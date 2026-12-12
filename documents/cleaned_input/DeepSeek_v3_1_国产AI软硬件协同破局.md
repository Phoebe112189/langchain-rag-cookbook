---
eid: 21f4f68a61eb6ed96a393a136bf14cd415f6629d
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
DeepSeek-v3.1：国产AI软硬件协同破局


提醒：已领读者请忽略！

数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。

之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。

DeepSeek-V3.1正式发布，采用专为下一代国产芯片设计的UE8M0 FP8 Scale参数精度。该技术通过无符号指数位与零尾数位的组合，将动态范围扩展至76个数量级，大幅降低内存占用，使国产芯片如昇腾910B可高效运行128K上下文模型。配合微缩放技术，实现以算法补硬件的协同范式，显著提升效能。

国产芯片生态正积极适配FP8精度。摩尔线程MTTS5000和燧原L600已原生支持FP8,寒武纪、海光通过软件优化兼容，沐曦及华为下一代芯片也将集成FP8单元。软硬协同推动国产算力提升，华为昇腾已实现工业物联网端侧决策，海光DCU日均调用达4.7亿次，验证了商业可行性。

UE8MOFP8契合大语言模型的长尾特征，语言任务困惑度较INT8提升15-20%,并通过简化计算降低电路复杂度。政策层面，国家超算互联网将DeepSeek纳入标准算力库，运营商优先采购国产芯片模块，能源巨头全国产化部署加速生态闭环。

尽管面临芯片架构自主性、边缘场景INT8优势及软件栈成熟度等挑战，DeepSeek通过应用需求倒逼硬件创新，逐步构建生态护城河。若突破IP自主与跨厂商标准等问题，国产算力有望在2030年前实现全球竞争力跃升。

DeepSeek-V3.1 正式发布，采用 UE8M0 FP8 Scale 参数精度。DeepSeek 称，UE8MOFP8是针对即将发布的下一代国产芯片设计。本次升级主要有三大亮点，包括更强的Agent能力、混合思考模式和更高的思考效率。同时，DeepSeek还上调了API接口调用价格。

1、DeepSeek-V3.1的技术革新与国产芯片协同

DeepSeek发布的V3.1大模型，其核心突破之处在于采用UE8M0 FP8 Scale参数精度。UE8M0 FP8通过无符号指数位(8位)与零尾数位的组合，将动态范围扩展至2^(-127)到2^128的76个数量级。从工程价值来看，它精准匹配了国产芯片的算力瓶颈。国产芯片由于受到先进制程的限制，发展受限，而UE8M0 FP8中指数加法替代浮点乘法的设计，使得同面积芯片能够塞入更多整数计算单元。并且，传统FP32模型每个参数需4字节，而UE8M0 FP8仅需1字节，内存占用减少50%-75%,国产芯片(如昇腾910B)可更高效运行128K上下文模型。再配合微缩放技术(每32元素共享缩放因子)的“动态精度分配”机制，达成了以算法补硬件的协同范式，让中端芯片在特定场景下能够跑出高端芯片的效能，为全球算力博弈开拓了新战场。

2、国产芯片生态的适配竞赛

DeepSeek官方明确UE8M0 FP8是针对“下一代国产芯片”设计，这引发了行业对硬件厂商的高度关注。目前，国产Al芯片中已有多家厂商支持或计划支持FP8精度(尤其是适配DeepSeek UE8M0 FP8格式)。摩尔线程MTT S5000和燧原L600已实现原生硬件FP8支持，显著提升算力并降低功耗；寒武纪思元590、海光DCU等通过软件优化兼容FP8,性能提升30%-40%。沐曦曦云C600(计划2025Q4量产)和华为下一代昇腾910D(预计2025年末送样)也将原生集成FP8单元。这一协同生态通过算法与硬件联合优化，推动国产算力在降低存储开销、提升能效比方面接近国际水平，但需注意部分产品仍处于量产过渡或软件适配阶段。资本市场对此反应强烈，科创板芯片板块集体走强。这反映出国产算力生态正从“单点突破”向“软硬协同”的战略升级转变：华为昇腾适配V3模型后，在工业物联网领域实现了端侧决策；海光DCU日均调用DeepSeek模型达4.7亿次，验证了国产组合在商业应用上的可行性。

3、技术重构产业竞争力

UE8MO FP8重塑了计算范式。传统INT8的线性精度适用于均匀数据，例如计算机视觉领域，而UE8M0的指数分布特性与大语言模型权重的长尾特征完美契合(90%权重集中于±0.1区间)。实测结果显示，其在语言任务上的困惑度较INT8提升15-20%,并且通过将乘法简化为指数加法，显著降低了电路复杂度。这使得国产芯片在同等制程下能够集成更多计算单元。在政策层面，国家超算互联网将DeepSeek纳入标准算力库，三大运营商优先采购国产芯片推理模块，像中国海油等能源巨头全国产化部署案例，进一步加速了生态闭环的形成。

4、未来挑战与突围的关键

尽管UE8M0 FP8为国产Al打开了新局面，但挑战依然严峻。部分国产芯片架构尚未完全实现自主，在边缘场景中，INT8因功耗优势仍占据主导地位，FP8软件栈的成熟度也有待优化。DeepSeek此举的本质是以应用需求倒逼硬件创新，通过主动适配国产芯片的最优性能点，逐步构建起生态护城河。这场协同进化若能够突破IP自主、混合精度优化、跨厂商标准统一等核心问题，国产算力有望在2030年前迎来全球竞争力的实质性提升。

**相关阅读：**

**[北京大学：人工智能走进2.0阶段（2025）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650760960&idx=1&sn=16c251de2df7ab1f280f884988c562cf&scene=21#wechat_redirect)**

[2024年中国信创产业现状调研（领域细分）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750943&idx=1&sn=437f9b8aac1352234835757b460a0ab3&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[精华：信创框架报告（收藏）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650747264&idx=1&sn=029b105b9c39b0e00428e6a6b489785b&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[一文详解信创技术（硬件篇）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746025&idx=1&sn=2065ed780a8cf9dba1fbaf4a2de85c20&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[一文详解信创技术（软件篇）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746304&idx=1&sn=0c9182b5be68b49f32eb65270044f9d6&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[大模型场景下智算平台的设计与优化实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750456&idx=1&sn=39eaaf0ba5b46eb8548ee9ac3b2a5f2e&chksm=83e8fb99b49f728ff0581de7e72cc5531cc961e954dd7d068a239b3d9f52383cda8698b88ab8&scene=21#wechat_redirect)

[国产AI算力：万卡集群，多芯混合](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750325&idx=1&sn=b29fc51155290c24eb90d771fd56b918&chksm=83e8fb14b49f72022b4e3e600b484e90f904125282e6279781fef2f7801cbaebc07ec716bc2d&scene=21#wechat_redirect)

[新硬件驱动分布式事务处理系统](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750326&idx=1&sn=671ee666559a858a2190db54b7eb0288&chksm=83e8fb17b49f7201091fc0e72fd71523d650e5375c86733fda50cf37852fe803caa80d7ec0cc&scene=21#wechat_redirect)

[从技术路径，纵观国产大模型逆袭之路](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247520900&idx=1&sn=96cb506866cb2e75c77352eeb6bf7c3a&chksm=faa26a8ecdd5e398b2750fe8e9b5f0ddc3d00dbfccc537288da6b76f7d852e7bcb7dc2b8a8c0&scene=21#wechat_redirect)

[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)

[SiFive P870高性能CPU，探讨RISC-V的未来](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514773&idx=1&sn=8a1c64046b9b1887cef16bb23375a824&chksm=faa2429fcdd5cb89b097720f0858d211dc2e7526a0fd9c6a0b83a198e46eb6a1a727cc59f36b&scene=21#wechat_redirect)

[CPU超频和倍频技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514710&idx=1&sn=6b6996aaf48b1dde697b2e52edd9ecb2&chksm=faa2425ccdd5cb4aebc3d5f55edd01c5f28374cb156acca59e6b17e1e5a12538863cb4ecf702&scene=21#wechat_redirect)

[CPU技术路线、分类及全球市场竞争现状](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514529&idx=1&sn=c0a5dd78bac69aafadb2ff6bc369dd40&chksm=faa241abcdd5c8bde016870466a835f5d38357104a9ada4908803a8583d5b045db9b869e2d50&scene=21#wechat_redirect)

[CPU处理器散热技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514417&idx=1&sn=271d86a8a68456c06a46992e74209617&chksm=faa2413bcdd5c82d40d026a4b67fcdaadaebeeee27b388ecd16ff0c5a395ad7c7a3ab867e316&scene=21#wechat_redirect)

[CPU性能基准测试研究综述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514054&idx=1&sn=dc2347ede5a772fa590b3442c683655c&chksm=faa24fcccdd5c6dae2eb8e31d8ed2e65ede61896c697ede9455b8d75c62c22eb85fdc1530c8c&scene=21#wechat_redirect)

[CPU处理器主要技术指标](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514031&idx=1&sn=f28692def11251906cd93dcb4421f618&chksm=faa24fa5cdd5c6b33d27ac6a3b3f84f302fe27fb5dd0e03e2c9d758f8212e28c2001f33733f6&scene=21#wechat_redirect)

[CPU处理器的基本结构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514024&idx=1&sn=45c46ad82d8989fa57288b3b469d6b7d&chksm=faa24fa2cdd5c6b4fad77111de3e3574897fd678dd50872df924190175ab141abc802cede2d7&scene=21#wechat_redirect)

[鲲鹏CPU系列技术产业介绍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514023&idx=1&sn=602224fb8be2b821de810943338c7cf9&chksm=faa24fadcdd5c6bb167f230d3943bd57b0fbdd9cbaf285b5f0e7733ee6a353062ac3e0f7acd8&scene=21#wechat_redirect)

[英伟达CPU ，吊打Intel和AMD？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512122&idx=1&sn=c9746280ec4c7ec12bc9bccf451a4b2b&chksm=faa24830cdd5c126f985b4f557ba135a52f6831b0c6b28f0cd66cd94068ee520c689b034f70a&scene=21#wechat_redirect)

[Intel下一代数据中心CPU：Chiplet设计，性能240%提升](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512116&idx=1&sn=b635dca3648cafecd3379d44cf4de7b1&chksm=faa2483ecdd5c12809b33c8dffd6388a2ec7173d961f123bc13ed16b8207378969cafa52740f&scene=21#wechat_redirect)

[Intel揭示2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512115&idx=1&sn=068ca02aa6e384aa3f99f02a74843dd5&chksm=faa24839cdd5c12ff2ace4b2407675bb34ee3afb2c3d948c6c41b48a895b99ff0bbbb796b7bf&scene=21#wechat_redirect)

[NVIDIA最强CPU芯片架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512000&idx=2&sn=bc42b268fda8d49bce67818dd214b474&chksm=faa257cacdd5dedc3c0d49138eb1c9b2ecb78a3dccb04782b08fcded97d22b33f68eb6ad348d&scene=21#wechat_redirect)

[俄罗斯自研CPU大战华为&英特尔：一项测试领先鲲鹏](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510907&idx=1&sn=c5441ce99fb8303388b16a3c4af74deb&chksm=faa25371cdd5da6770f9e327f5b781b5964507ab06968c5bbea8b8e33b36d60ca973b52e5f74&scene=21#wechat_redirect)

[兆芯CPU+GPU技术路线](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509958&idx=1&sn=acf2a44fab4fd9d7bdab4cb6ec82daf7&chksm=faa25fcccdd5d6daa0c69444a70d15fcdd93516f52a2888bb42eb76b848aec71d641a47322bb&scene=21#wechat_redirect)

[数据中心CPU芯片，ARM可堪重负？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510739&idx=1&sn=143e86c0355b89cbf4121ba854bdfee1&chksm=faa252d9cdd5dbcf1bef0c6e19500c995b2405057e365eb979abdc5b5dad18fa757a5d351841&scene=21#wechat_redirect)

[CPU生态、价值与机遇研究](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509522&idx=2&sn=ba2256c594d6aa141f966c270b0fcb20&chksm=faa25e18cdd5d70e72f516c86415f216503a204ef431b0d4c7ba2abf8d8962a645a20fca9c7b&scene=21#wechat_redirect)

[ARM Neoverse系列服务器CPU介绍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509190&idx=1&sn=979fcebc1d099ed7eb7ec7ce96419544&chksm=faa25ccccdd5d5daa7ffe70ef4ca8ea86bf651ac33f7ce0a9ef5bf81b657962b01c1c59ba129&scene=21#wechat_redirect)

[全球CPU市场格局（2022）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508645&idx=1&sn=e4fc0755a88351bdc33edde8a145570c&chksm=faa25aafcdd5d3b9700ee1d7b16554e81bd06d2771edacf82c130a6f6de9fd6178c9c162edb0&scene=21#wechat_redirect)

[CPU处理器未来技术演进方向](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507779&idx=2&sn=baf06df9ac1303628380aebf62d44e73&chksm=faa22749cdd5ae5f7cd0ecceb3cb272c3d8843550daefd481ffef8315fdcbf7d3594be7dc5cb&scene=21#wechat_redirect)

[信创从芯开始，CPU实现国产有多难？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507775&idx=1&sn=5fbadf65a6822088f17e1d594c4fc48e&chksm=faa22735cdd5ae231bec819b3e9f770146131b86973ceb981befd308444deee191961dd83ff6&scene=21#wechat_redirect)

[CPU行业专题：国产替代空间及格局](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506997&idx=2&sn=546dfa0eae93a4e6fd217e325020f421&chksm=faa2243fcdd5ad29a98f5162a1927c66c5d41cfa3aaec1de10ed16bffd6f6f9fede178b816e6&scene=21#wechat_redirect)

[CPU技术路线、分类及全球市场竞争状态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506254&idx=1&sn=b940a5b6bc83664a9ea49e45fe719d34&chksm=faa22144cdd5a8527111db50b5a4282aba7d5e4eadfdb8506c38c72ef26d327159ea9aecf65a&scene=21#wechat_redirect)

[倪光南：RISC-V已成中国CPU领域最受欢迎的架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505891&idx=1&sn=f018e48dcf6605a2d11c94cbe643f85d&chksm=faa22fe9cdd5a6ff0468ea579d1a6c2dc9eeed5558ec0d2dc8e3fa85169c3be43518a1e781c2&scene=21#wechat_redirect)

[CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

[CPU研究框架：CPU国产替代空间广阔](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504939&idx=1&sn=6c80408d84e9cbda529573ad7a722f7e&chksm=faa22c21cdd5a5377065dcafa35d453383f9d9796663cf0e4f1462c4a84c9f344608c9bd169f&scene=21#wechat_redirect)

[中流击水：六大国产CPU厂商分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504392&idx=1&sn=8e4b16a219038fbf67e30d074ec8da18&chksm=faa22a02cdd5a31468c8095af22e7cbf372f7ff7dc8b0d90f4286677af4f1d669a426787237c&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
