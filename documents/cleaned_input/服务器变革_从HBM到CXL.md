---
eid: e1fd99d3949143e36f8609363a1bc709579deb60
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
服务器变革：从HBM到CXL
==============


提醒：更新下载，已领请忽略！《服务器基础知识全解终极版（第二版)》（含PPT和PDF）近日完成更新，请购买过“[服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754944&idx=1&sn=43255a8f03334140df2c2c5f1d819fb8&scene=21#wechat_redirect)”和“**架构师技术全店资料打包汇总(全)”的读者，请在微店留言获免费取更新。**

服务器基础知识全解终极版（第二版)（共227页），内容图文并茂，由浅入深，介绍全面，是世面罕见的服务器学习资料，内包括服务器基础知识、CPU、内存、GPU、硬盘、智能网卡等9个章节。本次主要更新内容：

*   1、CPU更新（Intel/AMD架构演进，国产CPU架构）

*   2、GPU更新（英伟达GPU架构，从Fermi到Hopper，Rubin Ultra）

*   3、内存技术、操作系统、存储技术等更新

*   4、已知问题修正

*   5、更新内容40+页PPT


本文参考自“**从云到端，AI产业的新范式（2024）**”，文章参考“[服务器变革：存储从HBM到CXL](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519717&idx=1&sn=5b7a624389fce615de76ebc5eee7b52e&scene=21#wechat_redirect)”，通常单台传统服务器价格在1万美金以内，而搭载8张H100算力卡的DGX H100AI服务器价值量可达40万美金（300万人民币左右）。

关于最新超算算力市场现状，请参阅文章：[Hyperion Research ISC 2024市场报告：超算市场稳中有进，未来5年增长率达8.2%](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650749656&idx=1&sn=37492dc1340261225317ad45b07d8a01&scene=21#wechat_redirect)。

自然语言的运算、图形的处理需要大量存储器协助运算及存储， 并且AI服务器对数据传输速率有着更高要求，催生了存储及PCB价值量的增长。

从供应链角度出发，探讨存储、PCB，以及更上游的封测、制造环节的产业机遇。


AI三要素包括算力、互联和存储，从服务器供应链角度看，存储是AI时代变革重点。

处理器性能不断提升，“内存墙”成为计算机系统的瓶颈。计算机系统的运行受到处理器和内存的配合影响，但处理器性能因摩尔定律不断提升，而内存DRAM的传输带宽没有跟随工艺的演进而快速增长，导致访存时延迟高、效率低，严重制约处理器性能发挥，即出现“内存墙”。在AI和视觉等领域，需要大量的内存带宽来支持复杂的计算操作，若内存性能落后，会导致实际算力下降50%甚至90%。

HBM是目前用于打破“内存墙”的重要技术之一。高带宽存储器（HBM）是一种基于3D堆栈工艺的高性能DRAM，可以提供更高的内存带宽和更低的能耗，适用于高存储器带宽需求的应用场合，如HPC、网络交换设备等。最新的HBM3E产品可提供超过1TB/s的数据带宽，具有8Gb/s的I/O速率，缓解了因内存部件延迟而阻碍算力增长的问题。

HBM技术细节请参考“**[HBM三足鼎立：海力士、三星和美光争夺战](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247519158&idx=1&sn=1c5c7fa790b6ee1b79b4e99b8b6ac721&chksm=faa273bccdd5faaa0ced1a81dd6109b28af6bf3161bcca152fa89186c254984785500baaf616&scene=21#wechat_redirect)**”。


根据Yole Group统计，2023年海力士以55%的营收占比在HBM市场占据主导权，其后是三星和美光，营收占比分别为41%和3%。美光早期在堆栈式DRAM的探索中最先选择了HMC技术，在数据传输时延迟和速度方面存在劣势，但其及时转向，在2020年推出首款HBM2产品，此后跃过HBM3，直接投入研发HBM3E，并于2023年7月发布24GB 8-HighHBM3E。

三家原厂最新的HBM3E产品对比来看，低能耗是美光的主要竞争优势，三星拥有更小的堆叠间隙，有利于更高层数堆叠，SK海力士则得益于其开发的MR-MUF技术，散热性能优异。


AI服务器需求核心在于更大带宽的存储，带来了存储技术路线变革：

1）CXL（compute express link）：全新的互联技术标准，其带来的DRAM池化技术可以大大节约数据中心的建设成本，同时带动DRAM的用量。

2）MCR/MDIMM（Multiplexer Combined Ranks）：大大提高内存带宽，AMD已经在MemCon 2023上表达了它帮助推动JEDEC的MRDIMM开放标准 的承诺，英特尔也与SK hynix和瑞萨合作，基于与MRDIMM类似的概念，开发了多路合并阵列（MCR）DIMM。

3）PCIe 5.0（Peripheral Component Interconnect Express 5.0）：新一代总线技术，构建了更加高速的串行通信系统标准。


MCR/MRDIMM可以很好的满足AI服务器对内存带宽的高需求，该技术将多个DRAM内存模块组合在一起，通过将两个Rank形成伪多内存通道（Pseudo Channel），并使用专门的控制器（接口芯片）来管理它们之间的数据传输，并大大提高内存带宽，理论上，MCR/MRDIMM内存的带宽是DDR5的两倍。

澜起科技已于2022年完成MCR控制芯片（MRCD/MDB）研发。


美光在HBM市场起步晚于三星和SK海力士，但于2023年7月率先发布HBM3E完成新产品反超。后续产品规划上，根据美光披露的产品路线图，其预计将于2025年发布36GB 12-High HBM3E用以完善其HBM3E产品线，并于2026年推出革命性产品36GB 12-High HBM4，带宽预计将超过1.5TB/s。

预计在2027年前，美光将对HBM4产品容量进一步升级，发布48GB 16-High HBM4。2028年，美光预计发布带宽升级至2 TB/s 以上的HBM4E。2023-2028年内，美光几乎年均推出一款HBM系列新产品，展示出其对高速增长HBM市场的勃勃雄心。


澜起科技拥有两大产品线，互连类芯片产品线和津逮服务器平台产品线。其中，互连类芯片产品主要包括内存接口芯片、内存模组配套芯片、PCIe Retimer芯片、MXC芯片、CKD芯片等，津逮服务器平台产品包括津逮CPU和混合安全内存模组。

新品序列基本在2023年完成研发及送样，未来业绩核心驱动一是DDR5芯片不断迭代保持价值量，二是新品逐步上量打开成长空间。高性能运力产品方面Retimer，MRCD/MDB已经实现出货，并在推进开展DDR5第四子代RCD、第二子代MRCD/MDB芯片和PCIe 6.0 Retime芯片的研发。


聚辰股份是国产EEPROM龙头厂商。产品主要包括EEPROM、音圈马达驱动芯片、智能卡芯片和NOR Flash，并广泛应用于智能手机、汽车电子、白色家电等众多领域。公司持续拓宽EEPROM产品的应用领域，与澜起科技合作开发的SPD EEPROM产品于2021年第四季度实现量产。


内存迈入DDR5世代，SPD EEPROM必需性突显。除内存接口芯片RCD、DB外，串行检测集线器（SPD）是内存管理系统的关键组成部分，适用于DDR5系列LRDIMM、RDIMM、UDIMM、SODIMM等内存模组。伴随DDR5内存渗透率不断提升，SPD EEPROM将迎来更广阔的的市场空间。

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
