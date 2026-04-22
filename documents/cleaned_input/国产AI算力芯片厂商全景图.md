---
eid: 0c19360abe6218e0802819a6abe81a51487ff608
research_type: T3
priority: 10
is_stale: false
strategic_alert: true
topic_tags: ["ai_supplychain"]
---
国产AI算力芯片厂商全景图
=============


------------------------------------------------------------------------------------------------------------------------------------------------------------------

AI 算力芯片主要包括 GPU、FPGA，以及以 VPU、TPU 为代表的 ASIC 芯片。其中以 GPU 用量最大，据 IDC 数据，预计到 2025 年 GPU 仍将占据 AI 芯片 8 成市场份额。然而，相较传统图形 GPU，通用型算力 GPU 在芯片架构上缩减了图形图像显示、渲染等功能实现，具有更优的计算能效比，因而被广泛应用于人工智能模型训练、推理领域。

**参考链接：**

*   [一文看懂国产AI芯片玩家](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745238&idx=1&sn=f6ddda6c951199616eaa889b8ff743ee&chksm=83e8eff7b49f66e1e7cd1d41e304ad12b30535928fbdcda545c36f9c3a88343649621189b7ae&scene=21#wechat_redirect)

*   [英伟达GPU龙头稳固，国内逐步追赶（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742844&idx=1&sn=7bb7bed583160b5f4e53845448ff9c17&chksm=83e8e65db49f6f4b1dd2c8b997365322c38d5ec0f0b28b0dc9cdbc8c49fbd16e1095aea00a09&scene=21#wechat_redirect)

*   [字节跳动：万卡训练大模型集群技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750563&idx=1&sn=fc40494a854f8df197573b02fd68bbd5&chksm=83e8f802b49f7114ae3b76c908bdfb9ae84946781ecf1f426c05f487f30d7d240bce7b5e74c1&scene=21#wechat_redirect)


**国产AI算力行业报告：浪潮汹涌，势不可挡（2024）**

AI系列之HBM：AI硬件核心，需求爆发增长

2024中国“百模大战”竞争格局分析报告(2024）

2024年中国虚拟现实（VR）行业研究报告

**AI算力研究：英伟达B200再创算力奇迹，液冷、光模块持续革新**

英伟达官宣新一代Blackwell架构，华为算力GPU需求破百万片

《人工智能技术行业应用图谱合集》

1、中国电信业人工智能行业应用发展图谱(2024) 2、中国汽车业人工智能行业应用发展图谱（2024）

网络大模型十大问题白皮书（2024）


AI 芯片可以分为云端 AI 芯片 、边缘和终端 AI 芯片；根据其在实践中的目标，可分为训练（ training ）芯片和推理（ inference ）芯片。云端主要部署高算力的 AI 训练芯片和推理芯片，承担训练和推理任务，具体有智能数据分析、模型训练任务和部分对传输带宽要求比高的推理任务；边缘和终端主要部署推理芯片，承担推理任务，需要独立完成数据收集、环境感知、人机交互及部分推理决策控制任务。

1、性能与生态：AI算力芯片壁垒

评价 AI 芯片的指标主要包括算力、功耗、面积、精度、可扩展性等，其中算力、功耗、面积（PPA）是评价 AI 芯片性能的核心指标：


（1）算力：衡量 AI 芯片算力大小的常用单位为 TOPS 或者 TFLOS，两者分别代表芯片每秒能进行多少万亿次定点运算和浮点运算，运算数据的类型通常有整型 8 比特（INT8）、单精度 32 比特（FP32）等。AI 芯片的算力越高，代表它的运算速度越快、性能越强。

（2）功耗：功耗即芯片运行所需的功率，除了功耗本身，性能功耗比是综合衡量芯片算力和功耗的关键指标，它代表每瓦功耗对应输出算力的大小。

（3）面积：芯片的面积是成本的决定性因素之一，通常来讲相同工艺制程之下，芯片面积越小良率越高，则芯片成本越低。此外，单位芯片面积能提供的算力大小亦是衡量 AI 芯片成本的关键指标之一。

英伟达的 GPGPU 是全球应用最为广泛的 AI 芯片，决定其性能的硬件参数主要包括：微架构、制程、CUDA 核数、Tensor 核数、频率、显存容量、显存带宽等。其中，微架构即 GPU 的硬件电路设计构造的方式，不同的微架构决定了 GPU的不同性能，作为英伟达 GPU 的典型代表，V100、A100、H100 GPU 分别采用Volta、Ampere、Hopper 架构；CUDA 核是 GPU 内部主要的计算单元；Tensor核是进行张量核加速、卷积和递归神经网络加速的计算单元；显存容量和带宽是决定 GPU 与存储器数据交互速度的重要指标。


2、国产AI 算力芯片全景图

全球 AI 芯片市场被英伟达垄断，然而国产 AI 算力芯片正起星星之火。目前，国内已涌现出了如寒武纪、海光信息等优质的 AI 算力芯片上市公司，非上市 AI 算力芯片公司如沐曦、天数智芯、壁仞科技等亦在产品端有持续突破。


1、寒武纪

寒武纪 AI 芯片思元 290 面向云端训练，思元 370 面向云端训推一体，两款芯片均采用 7nm 制程工艺。此外，思元 370 是寒武纪首款采用 chiplet 技术的 AI 芯片，最大算力高达 256TOPS；训练侧新品思元 590 在研发中。


寒武纪云端产品已打入阿里云等头部互联网客户，并与头部银行等金融领域客户进行了深度技术交流，同时亦得到了头部服务器厂商的认可。展望2023 年，随着 ChatGPT 为代表的 AI 大模型不断涌现，AI 算力需求有望加速增长，从而驱动 AI 算力芯片需求增长。寒武纪作为国内领先的 AI 芯片公司，产品研发、市场拓展、客户导入均有较强先发优势，有望深度受益 AI 发展的浪潮与 AI 算力芯片国产化趋势，在 23 年取得快速成长。

2、海光信息

海光信息拥有成功研发 x86 处理器或 ARM 处理器的经验。海光信息的 DCU 芯片深算一号采用 7nm 工艺，兼容“类 CUDA”环境，软硬件生态丰富，已于 2021年实现规模化出货，未来将广泛应用于大数据处理、人工智能、商业计算等领域。


3、沐曦集成电路

沐曦集成电路首款异构 GPU 产品 MXN100 采用 7nm 制程，已于 2022 年 8 月回片点亮，主要应用于推理侧；应用于 AI 训练及通用计算的产品 MXC500 已于 2022 年 12 月交付流片，公司计划 2024 年全面量产。


4、天数智芯

天数智芯的 Big Island 云端 GPGPU 是一款具有自主知识产权、自研 IP 架构的 7nm 通用云端训练芯片，这款芯片达到 295TOPSINT8 算力。


5、壁仞科技

壁仞科技发布首款 GPGPU 芯片BR100，BR100 芯片采用 chiplet 技术，其 16 位浮点算力达到 1000T 以上、8 位定点算力达到 2000T 以上。


6、燧原科技

公司最新发布的第二代推理产品云燧 i20 是面向数据中心应用的第二代人工智能推理加速卡，采用 12nm 工艺，通过架构升级大大提高了单位面积的晶体管效率，算力可媲美 7nm GPU，达到 256TOPS。


7、昆仑芯

昆仑芯新品 AI 芯片 R200 于 2022智算峰会上正式发布，基于新一代昆仑芯自研架构 XPU-R，通用性和性能显著提升，采用 先进工艺。配合百度飞桨平台，获得更友好开发的环境。


8、平头哥

平头哥有两条研发主线，一是利用 ARM 的 IP 为阿里云数据中心研发芯片，在云端提供普惠算力，即倚天系列和含光系列；另一边集中在 RISC-V 处理器架构的研发，如玄铁系列，主要应用是在 AIoT 领域。公司技术团队由原中天微、高通、AMD、华为海思等拥有丰富研发经验的人员构成。平头哥于 2019 年 9 月发布首颗数据中心芯片含光 800，采用 12nm 工艺，性能峰值算力达 820 TOPS。


9、昇腾计算产业链

华为主打 AI 芯片产品有昇腾310 和910B。310 偏推理，当前主打产品为 910B，拥有FP32 和 FP16 两种精度算力，可以满足大模型训练需求。910B 单卡和单台服务器性能对标 A800/A100。

昇腾计算产业是基于昇腾 AI 芯片和基础软件构建的全栈 AI 计算基础设施、行业应用及服务，能为客户提供 AI 全家桶服务。主要包括昇腾 AI 芯片、系列硬件、CANN、AI 计算框架、应用使能、开发工具链、管理运维工具、行业应用及服务等全产业链。

根据电子发烧友统计，在国产 AI 算力芯片中，寒武纪推出的云端训练侧产品思元 290达到 512TOPS INT8 算力，训推一体产品思元 370 达到 256TOPS INT8 算力；海光信息 DCU 产品深算一号部分参数对标英伟达 A100。

国内非上市公司中，天数智芯的训练侧产品 BI 达到 295TOPS INT8 算力；沐曦的推理侧产品MXN100 已于 2022 年 8 月回片点亮。互联网巨头亦强势入局 AI 芯片，腾讯领投的燧原科技推出推理侧产品云燧 i20，INT8 算力达 256TOPS；百度孵化的昆仑芯推出训推一体 AI 芯片 R200，INT8 算力达 256TOPS；背靠阿里的平头哥亦早在 2019 年就推出推理侧 AI 芯片含光 800。

**相关阅读：**

[大模型场景下智算平台的设计与优化实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750456&idx=1&sn=39eaaf0ba5b46eb8548ee9ac3b2a5f2e&chksm=83e8fb99b49f728ff0581de7e72cc5531cc961e954dd7d068a239b3d9f52383cda8698b88ab8&scene=21#wechat_redirect)

[国产AI算力：万卡集群，多芯混合](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750325&idx=1&sn=b29fc51155290c24eb90d771fd56b918&chksm=83e8fb14b49f72022b4e3e600b484e90f904125282e6279781fef2f7801cbaebc07ec716bc2d&scene=21#wechat_redirect)

[新硬件驱动分布式事务处理系统](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750326&idx=1&sn=671ee666559a858a2190db54b7eb0288&chksm=83e8fb17b49f7201091fc0e72fd71523d650e5375c86733fda50cf37852fe803caa80d7ec0cc&scene=21#wechat_redirect)

[从技术路径，纵观国产大模型逆袭之路](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247520900&idx=1&sn=96cb506866cb2e75c77352eeb6bf7c3a&chksm=faa26a8ecdd5e398b2750fe8e9b5f0ddc3d00dbfccc537288da6b76f7d852e7bcb7dc2b8a8c0&scene=21#wechat_redirect)

[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)**[](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)
**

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

[中流击水：六大国产CPU厂商分析（2022）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504392&idx=1&sn=8e4b16a219038fbf67e30d074ec8da18&chksm=faa22a02cdd5a31468c8095af22e7cbf372f7ff7dc8b0d90f4286677af4f1d669a426787237c&scene=21#wechat_redirect)


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
