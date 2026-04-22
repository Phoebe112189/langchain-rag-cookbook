---
eid: 8ccc912da971ced3844a24f45ddb456cf5cc98f3
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
什么是HBM？
=======


HBM（High Bandwidth Memory，高带宽内存）是为满足巨量数据处理需求而设计的DRAM技术，提供超高数据传输速率。HBM通过使用堆叠内存芯片以及硅通孔（Through-Silicon Via,TSV）技术与微凸点（Microbump）互连来实现更高的带宽和更低的功耗，从而解决传统内存技术在处理高性能计算和图形密集型应用时面临的带宽瓶颈问题。

为什么需要HBM？
---------

在HBM发明出来之前，GPU的核心逻辑芯片和周围的存储芯片安装在同一块基板上，并通过基板中的引线和微粒进行连接，如图所示。由于在这种封装模式中逻辑芯片和存储芯片位于同一平面上，所以这种封装模式也称为2D封装技术。

图1 2D封装的显卡


随着计算需求的增长，尤其是在高性能计算、图形处理和数据分析等领域，GPU需要拥有快速读取内存中大量数据的能力，此时传统的DRAM内存技术遇到了几个关键的挑战：

•带宽不足

处理器的速度在不断提升，但内存带宽的增长速度跟不上处理器的需求，从而影响整个系统的效率。2D封装通常受限于芯片边缘可用的连接点数量。这限制了带宽和输入/输出（I/O）密度，因为所有的连接都必须在芯片的外围布局。随着数据处理需求的增加，这种布局方式越来越难以满足高速、大容量的数据传输需求。

•信号延迟和功耗问题

在2D封装中，信号必须在较长的铜线或其他导体上传输，这增加了信号延迟和功耗。长距离传输导致信号完整性下降，尤其在高频操作下更为明显。此外，更长的信号路径意味着更高的电阻和电容，从而增加了功耗。

•空间限制

为了增加带宽，系统设计者可能需要增加更多的内存模块，这在空间受限的系统中是不切实际的。以目前主流的GDDR5为例，GPU核心周围分布着12/16颗存储芯片，这样就消耗了大量PCB面积。随着集成电路功能的增加，2D封装在物理空间上的限制变得越来越明显。

•热量分布

2D封装中的热管理是一个重大挑战，尤其是在高功率密度的应用中。热量需要通过封装传递到散热器或其他冷却装置，这个过程效率不高，容易导致芯片过热，影响性能和可靠性。

•系统复杂性

为了解决带宽和功耗问题，系统设计可能会变得更加复杂，需要使用更多的内存条，更复杂的布线和更大的主板空间，从而增加了设计和制造的成本和复杂性。

HBM包括哪些关键技术？
------------

为了解决上述问题，由SK海力士、AMD、三星等半导体厂商共同研发出了更高显存带宽、更低功耗、更小体积的HBM存储芯片。HBM的设计逻辑如图2所示，先进封装技术、微凸点互连技术和硅通孔（TSV）技术在其中起到了关键作用。

图2 HBM芯片设计架构图


### 先进封装技术

在传统2D封装技术中，如图3所示，逻辑芯片和存储芯片通过引线连接到基板，再通过基板实现芯片之前的互联。在2D封装中，信号必须在较长的引线上传输，这增加了信号延迟和功耗。长距离传输导致信号完整性下降，尤其在高频操作下更为明显。此外，更长的信号路径意味着更高的电阻和电容，从而增加了功耗。

图3 传统2D封装示意图


HBM使用先进的封装技术，如2.5D和3D封装，如图4所示。在3D封装中，HBM将多个DRAM存储芯片与逻辑运算芯片叠在一起。这种堆叠方式允许芯片在垂直方向上连接，大大增加了单位面积内的存储密度和带宽。堆叠的层可以达到四层或更多，每一层通过硅通孔（TSV）和微凸点互连技术与其他层连接。在2.5D封装中，堆叠好的HBM芯片和核心运算单元被安装在硅中介层（interposer）上，并通过硅中介层里的硅通孔进行连接，进一步在提升存储带宽的同时降低功耗。

图4 先进封装技术


### 硅通孔（TSV）和微凸点互连技术

硅通孔（Through-Silicon Via）技术是HBM实现垂直互连的关键。TSV是一种在硅片内部钻孔并填充导电材料的技术，用于创建垂直连接。这些垂直连接允许电信号和热量在堆叠芯片之间传递，从而提高了数据传输速率并改善了热管理。

微凸点互连（Microbump Interconnect）技术用于连接堆叠在一起的内存芯片。微凸点是微小的金属凸点，位于芯片的接触面上，用于建立物理和电气连接。这种连接方式对于高密度堆叠非常关键，因为它提供了稳定且高效的数据传输路径。

图5 硅通孔（TSV）和微凸点互连技术


HBM的性能迭代
--------

HBM技术的发展历程见证了性能的跨越式提升，每一代HBM都在带宽、容量和能效上设立了新的标准。


HBM VS GDDR
-----------

HBM和GDDR（Graphics Double Data Rate）是两种不同的内存技术，它们在高性能计算和图形处理领域有着重要的应用。尽管两者都是为了提供高速数据传输而设计，但它们在架构、性能、功耗和成本等方面有着显著的差异。HBM通过2.5D/3D封装技术和硅通孔技术，获得了远高于GDDR的带宽和空间利用率；通过更短的信号传输路径，获得了更低的功耗。但由于较高的技术复杂性，HBM带来了更高的制造成本；同时，HBM的堆叠层数和每层容量目前受到技术限制，GDDR的容量和性能可以通过增加数据宽度和提高时钟速度来进一步扩展。


总的来说，HBM因其高带宽和低功耗而适用于高性能计算和高端图形处理，但成本较高；而GDDR因其成本效益和成熟性而被广泛应用于消费级图形卡。随着技术的发展，两种内存技术都在不断进步，以满足不同应用场景的需求。

HBM的典型应用场景有哪些？
--------------

HBM由于其高带宽、低功耗和紧凑的封装设计，在多个高性能计算场景中得到了典型应用：

#### 数据中心和云计算

数据中心和云计算平台需要处理大量的数据流和复杂的工作负载，如虚拟化、大数据分析和机器学习。HBM可以提供足够的带宽来支持这些高吞吐量的应用。

#### 人工智能（AI）和机器学习

AI和机器学习模型，特别是深度学习，对内存带宽有非常高的需求，因为它们涉及到大量的矩阵运算和权重更新。HBM通过快速数据传输来支持这些计算密集型任务。

#### 高性能计算（HPC）

在科学研究和工程仿真等领域，高性能计算集群需要处理庞大的数据集和执行复杂的计算任务。HBM在这些情境下提供了必要的内存性能，尤其是对于大规模并行处理和计算密集型应用。

#### 高端图形处理

由于其极高的带宽，HBM特别适合于高端图形处理单元（GPU）和游戏控制台中。它被用于支持复杂的图形渲染、实时射线追踪和大规模并行图形计算，这些场景中大量数据需要快速传输到GPU。

#### 网络和通信

网络设备，如路由器和交换机，以及5G基础设施等通信技术，需要快速处理和转发大量数据包。HBM能够满足这些设备对高速内存的需求。

#### 专业计算和工作站

用于视频编辑、3D渲染、科学计算和数据分析的专业工作站，需要高性能的GPU和CPU以及匹配的快速内存。HBM提供的带宽和响应速度正好适合这些应用。

处理器技术篇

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
