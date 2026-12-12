---
eid: 82815d736268373aa7ee43ca0ce6dbc8dd9975f2
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Arm v9芯片新架构及实践应用
================


ARM 公司是全球重要的芯片 IP 授权厂商，由于 ARM 生态涵盖面广泛，其经营情况也是全球芯片设计业的重要风向标之一。从当季收入体量看，8.24 亿美元的收入是创出历史新高的，且高于此前给出的预期区间（7.2 亿\-8 亿美元）。

**推荐阅读：**

[国产处理器及ARM发展策略建议](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746562&idx=1&sn=95130d1ec6768d56498759ec690fc1cd&chksm=83e8e8a3b49f61b5aa026a1eb282dafb0621b2cf4cccbfd8a1b1cdae0543397e177c94b152e9&scene=21#wechat_redirect)

[ARM vs x86云数据库性能深度测评与对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746193&idx=1&sn=984ea1bc0d5fc7f2ac1923a0275e05a5&chksm=83e8eb30b49f62262719ab5d4df7e2704644fa823324ce7193340276bb27f408207dcee5d3f1&scene=21#wechat_redirect)

[从Arm v8到v9，服务器发展之路](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745268&idx=1&sn=76c3f16bd65ef7aaddaededee336503b&chksm=83e8efd5b49f66c337c12b8bf0e191e0ed105900cfe56884a59de517f4a90b997673a3aa4e0f&scene=21#wechat_redirect)

[从X86到ARM，跨越CPU架构鸿沟](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745252&idx=1&sn=7b6bf25a5a5bfe2fc705f89f44060699&chksm=83e8efc5b49f66d3d8e91018d473844378216ce70bfa2b1825d0ace4be904b8245037d040d77&scene=21#wechat_redirect)

[ARM与x86：有何区别？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744890&idx=1&sn=16a070431e1b54ea72b58d2e9f99d90e&chksm=83e8ee5bb49f674db5f6a0c1ad2817c0c94ab7b844355a5af2c30f5abd634e14636864df6e56&scene=21#wechat_redirect)

[Arm增长突出，中国服务器市场占比达16%](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742882&idx=1&sn=7f6aa73f59dd8a09c8bb775a9f82fcd1&chksm=83e8e603b49f6f15e1026ec2a1ea8a92c56aa83896b5ddb22153a3a777b19616e7391df92466&scene=21#wechat_redirect)

[分布式软件：X86/ARM CPU混合部署](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740044&idx=1&sn=12fd329afa89faf3465f1564c53deae2&chksm=83e8d32db49f5a3b683947b22f002f8293a4e6746163b0aa683d74421395ccf8346fa81c34c4&scene=21#wechat_redirect)


虽然 ARM 早期投入的重点在通用 CPU 赛道，与 AI 算力需求还存在较大差异。但是，随着公司新的 V9 架构的推出，该架构的机器学习能力在数据中心的训练和推理端、边缘端 AI 等领域都有用武之地。数据中心方面，公司与 NVIDIA 的 GraceHopper、微软的 Cobalt、AWS 的 Graviton 系列等芯片，都有着紧密的合作关系。在智能手机、PC 等端侧产品方面，公司推出的 Arm Cortex-X4正在赋能智能手机芯片，使其具备图片生成、实时翻译等功能，在三星Galaxy S24、Vivo iQoo 12 和小米的 14 pro 等产品中都在得到应用。在AI PC 领域，ARM 也开始取得进展，2023 年 10 月 24 日，高通公司基于ARM 架构打造了一款面向 PC 的骁龙 X Elite 处理器芯片，可以运行 130亿参数的大模型，预计搭载该芯片的 PC 产品将在 2024 年年中上线。

2021年，公司公布了其最新的 ARM V9 架构，除了向前兼容 V8 架构之外，V9架构更加强调 AI、矢量和 DSP 性能改进、安全性等能力。ARM V9 架构主要应用于 A 系列应用处理器、R 系列即时处理器，以及 M 系列微控制处理器。公司最新公告显示，目前市场上主要高端手机，都使用了 V9 架构，尤其是随着人工智能在智能手机端应用的提速，V9 相比于 V8 的优势更为明显，后续应用将提速，此部分的版税收入占比有望提升；数据中心芯片方面，NVIDIA Grace Hopper、AWS Graviton、Microsoft Cobalt 等都应用了 ARM V9 架构。


从中长期来看，随着单芯片 ARM 核数增加、基于 ARM 架构芯片数量的上升以及ARM 应用场景的增加，公司仍将保持增长。据公司公告数据显示，2023 财年，高端芯片采用 ARM 的核数已经从 2016 财年的 8 核，上升到了 192 核；同时，公司的芯片应用范围也从早期的移动领域，拓展到云计算及数据网络、汽车等多个领域。


虽然 ARM 早期投入的重点在通用 CPU 领域，与 AI 算力需求存在较大差异。但是伴随着新的 V9 架构的推出，公司在数据中心的训练和推理端、智能手机等边缘设备端，其授权技术满足 AI 需求的机器学习的能力显著增强。


ARM 在智能手机、PC 等领域开始为 AI 赋能。公司推出的Arm Cortex-X4 正在赋能智能手机芯片，可以具备图片生成、实时翻译等功能，在三星 Galaxy S24、Vivo iQoo 12 和小米 14 pro 等产品中都在得到应用。联发科在 2023 年 11 月发布的天玑9300，就是基于ARM 架构打造。天玑9300采用“全大核”CPU 架构，包含4个Cortex-X4超大核，最高频率可达3.25GHz，以及 4 个主频为 2.0GHz 的 Cortex-A720 大核，其峰值性能相较上一代提升 40%，功耗节省 33%。联发科表示，该芯片可以支持终端运行 10 亿、70 亿、130 亿、最高可达 330 亿参数的 AI 大语言模型。


在 AI PC 领域，ARM 也开始取得进展。2023 年 10 月 24 日，高通公司基于ARM 架构打造了一款面向PC 的骁龙 X Elite处理器芯片，可以运行 130 亿参数的大模型。公司预计搭载该芯片的PC 产品将在 2024 年年中上线。高通的加入，将使得ARM 在 PC 生态链的地位更为稳固。

2021 年，公司公布了其最新的 ARM V9 架构，除了向前兼容V8 架构之外，V9 架构更加强调 AI、矢量和 DSP 性能改进、安全性等能力。ARM V9 架构主要应用于 A 系列应用处理器、R 系列即时处理器，以及 M 系列微控制处理器。此前的 V8架构的成功，公司主要依赖智能手机市场对 ARM 芯片的广泛应用。而新的 V9 架构，预计除了在智能手机市场上继续保持强势地位之外，未来在数据中心、智能汽车等领域，都有望培育新的增长点。


公司最新公告显示，目前市场上的几乎所有的高端手机，都使用了 V9架构，尤其是随着人工智能在智能手机端应用的提速，V9相比于V8的优势更为明显，后续应用将提速，此部分的版税收入占比有望提升；数据中心芯片方面，NVIDIA Grace Hopper、AWS Graviton、Microsoft Cobalt 等都应用了 ARM V9 架构。

公司最新数据显示，2024财年第三财季，公司V9架构版税收入占公司版税收入的比重为15%，而上一个财季该比重为10%，上升比较快速。除了渗透率提升之外，V9 比V8 的价值量高很多，这也是 V9占版税收入比重上升的重要因素。公司经验估计，V9 的单芯片版税总体是此前的 V8 架构的两倍左右。

CPU技术篇

*   [2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)**[](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)
    **

*   [SiFive P870高性能CPU，探讨RISC-V的未来](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514773&idx=1&sn=8a1c64046b9b1887cef16bb23375a824&chksm=faa2429fcdd5cb89b097720f0858d211dc2e7526a0fd9c6a0b83a198e46eb6a1a727cc59f36b&scene=21#wechat_redirect)

*   [CPU超频和倍频技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514710&idx=1&sn=6b6996aaf48b1dde697b2e52edd9ecb2&chksm=faa2425ccdd5cb4aebc3d5f55edd01c5f28374cb156acca59e6b17e1e5a12538863cb4ecf702&scene=21#wechat_redirect)

*   [CPU技术路线、分类及全球市场竞争现状](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514529&idx=1&sn=c0a5dd78bac69aafadb2ff6bc369dd40&chksm=faa241abcdd5c8bde016870466a835f5d38357104a9ada4908803a8583d5b045db9b869e2d50&scene=21#wechat_redirect)

*   [CPU处理器散热技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514417&idx=1&sn=271d86a8a68456c06a46992e74209617&chksm=faa2413bcdd5c82d40d026a4b67fcdaadaebeeee27b388ecd16ff0c5a395ad7c7a3ab867e316&scene=21#wechat_redirect)

*   [CPU性能基准测试研究综述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514054&idx=1&sn=dc2347ede5a772fa590b3442c683655c&chksm=faa24fcccdd5c6dae2eb8e31d8ed2e65ede61896c697ede9455b8d75c62c22eb85fdc1530c8c&scene=21#wechat_redirect)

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

*   [ARM Neoverse系列服务器CPU介绍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509190&idx=1&sn=979fcebc1d099ed7eb7ec7ce96419544&chksm=faa25ccccdd5d5daa7ffe70ef4ca8ea86bf651ac33f7ce0a9ef5bf81b657962b01c1c59ba129&scene=21#wechat_redirect)

*   [全球CPU市场格局（2022）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508645&idx=1&sn=e4fc0755a88351bdc33edde8a145570c&chksm=faa25aafcdd5d3b9700ee1d7b16554e81bd06d2771edacf82c130a6f6de9fd6178c9c162edb0&scene=21#wechat_redirect)

*   [CPU处理器未来技术演进方向](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507779&idx=2&sn=baf06df9ac1303628380aebf62d44e73&chksm=faa22749cdd5ae5f7cd0ecceb3cb272c3d8843550daefd481ffef8315fdcbf7d3594be7dc5cb&scene=21#wechat_redirect)

*   [信创从芯开始，CPU实现国产有多难？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507775&idx=1&sn=5fbadf65a6822088f17e1d594c4fc48e&chksm=faa22735cdd5ae231bec819b3e9f770146131b86973ceb981befd308444deee191961dd83ff6&scene=21#wechat_redirect)

*   [CPU行业专题：国产替代空间及格局](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506997&idx=2&sn=546dfa0eae93a4e6fd217e325020f421&chksm=faa2243fcdd5ad29a98f5162a1927c66c5d41cfa3aaec1de10ed16bffd6f6f9fede178b816e6&scene=21#wechat_redirect)

*   [CPU技术路线、分类及全球市场竞争状态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506254&idx=1&sn=b940a5b6bc83664a9ea49e45fe719d34&chksm=faa22144cdd5a8527111db50b5a4282aba7d5e4eadfdb8506c38c72ef26d327159ea9aecf65a&scene=21#wechat_redirect)

*   [倪光南：RISC-V已成中国CPU领域最受欢迎的架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505891&idx=1&sn=f018e48dcf6605a2d11c94cbe643f85d&chksm=faa22fe9cdd5a6ff0468ea579d1a6c2dc9eeed5558ec0d2dc8e3fa85169c3be43518a1e781c2&scene=21#wechat_redirect)

*   [CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

*   [CPU研究框架：CPU国产替代空间广阔](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504939&idx=1&sn=6c80408d84e9cbda529573ad7a722f7e&chksm=faa22c21cdd5a5377065dcafa35d453383f9d9796663cf0e4f1462c4a84c9f344608c9bd169f&scene=21#wechat_redirect)

*   [中流击水：六大国产CPU厂商分析（2022）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504392&idx=1&sn=8e4b16a219038fbf67e30d074ec8da18&chksm=faa22a02cdd5a31468c8095af22e7cbf372f7ff7dc8b0d90f4286677af4f1d669a426787237c&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
