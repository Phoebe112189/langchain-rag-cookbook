---
eid: 89eb87fabbe26cbd85087ff4d12d58ea943e9250
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
集成芯片与Chiplet（芯粒）技术
==================


本文来自“[集成芯片与芯粒技术白皮书](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514695&idx=1&sn=276403a369f12671df9971c982cfb4dc&chksm=faa2424dcdd5cb5b6b5542779f96d869b010361a5d47966dda62ccb2a89a7870e0770aa062ef&token=1725804941&lang=zh_CN&scene=21#wechat_redirect)”，本文重点介绍了发展集成芯片和芯粒的重要意义。

集成芯片是指先将晶体管集成制造为特定功能的芯粒（Chiplet），再按照应用需求将芯粒通过半导体技术集成制造为芯片。其中，芯粒（Chiplet）是指预先制造好、具有特定功能、可组合集成的晶片（Die），也有称为“小芯片”，其功能可包括通用处理器、存储器、图形处理器、加密引擎、网络接口等。硅基板（Silicon Interposer），是指在集成芯片中位于芯粒和封装基板（Substrate）之间连接多个芯粒且基于硅工艺制造的载体，也有称为“硅转接板”、“中介层”。硅基板通常包含多层、高密度互连线网络、硅通孔 (Through Silicon Via, TSV) 和微凸点 (Micro Bump)，保证了电源、数据信号在芯粒之间和封装内外的传输，而且可以集成电容、电感等无源元件和晶体管等有源电路。


集成芯片的概念源于 2010 年台积电的蒋尚义博士提出的“先进封装”概念，他提出可以通过半导体互连技术连接两颗芯片，从而解决单芯片制造的面积上限，解决板级连接的带宽极限问题。而后，时任美国美满电子公司总裁的周秀文博士（Sehat Sutrardja）将“模块化”设计思想与方法进一步融入。

经过多年学术界和企业的发展，“先进封装”已无法涵盖多芯粒集成后所形成的新系统的科学与技术，于是在 2022 年自然科学基金委召开的双清论坛上，孙凝晖院士、刘明院士以及蒋尚义先生等我国学者在凝练相关基础技术后提出“集成芯片（Integrated Chips）”这一概念替代“先进封装”、“芯粒”等称谓，用于表达其在体系结构、设计方法学、数理基础理论、工程材料制造等领域中更丰富的含义。

从技术上看，目前主要有三条提升芯片性能的发展路径，如图 2.2 所示，三条技术路径从不同维度共同推动集成电路的发展。


第一条路径是通过将晶体管的尺寸不断微缩实现集成密度和性能的指数式提升，也被称为遵循“摩尔定律”的发展路径。1965 年戈登·摩尔指出，集成电路的晶体管数目大约每 18-24 个月增加一倍。摩尔定律、登纳德缩放定律、以及同时期的体系架构创新，包括指令级并行、多核架构等，共同推动了芯片性能随工艺尺寸微缩的指数式提升。


随着集成电路工艺进入 5nm 以下，尺寸微缩接近物理极限，单纯依靠缩小晶体管尺寸提高芯片性能的空间变小，同时带来了成本与复杂度的快速提高。芯片散热能力、传输带宽、制造良率等多种因素共同影响，形成了芯片功耗墙、存储墙、面积墙等瓶颈，限制了单颗芯片的性能提升。可以说，摩尔定律的放缓已成为国际和我国集成电路发展的重大挑战。

第二条路径是通过发展新原理器件，研发新材料，实现单个晶体管器件的性能提升。随着铁电存储器 FeRAM、阻变存储器 RRAM、磁存储器 MRAM、相变存储器 PCM、铁电晶体管 FeFET 等多种新原理器件的发展，结合宽禁带半导体、二维材料、碳纳米管等新材料的研究，探索超越传统CMOS 器件性能 / 能效的新型器件和突破冯诺依曼架构的新型计算范式成为一个重要的研究领域。然而，新原理器件是面向未来的芯片性能提升发展路径，从科学研究到实际应用的周期通常较长，难以在短时间内解决当前高性能集成电路芯片受限的挑战。


随着技术体系和产业生态逐渐构建，集成芯片将发展为芯片性能提升的第三条主路径。芯片的性能主要取决于芯片集成的晶体管规模，而晶体管规模又取决于芯片制造面积。集成芯片路径能够有效突破芯片制造的面积墙瓶颈。芯片的“面积墙”，是指单颗芯片的制造面积受限于光刻机可处理的极限尺寸和良率。一方面，最先进的高性能芯片（如 NVIDIA H100 GPU 等）面积正在接近光刻面积极限。同时，单芯片良率随面积增长快速下降，在高成本的先进工艺下，该问题更加具有挑战性。集成芯片能够通过多颗芯粒与基板的 2.5D/3D 集成，突破单芯片光刻面积的限制和成品率随面积下降的问题，成为进一步提升芯片性能的可行路径。另外一方面，集成芯片技术是一条不单纯依赖尺寸微缩路线提升芯片性能的重要途径，在短期内难以突破自主 EUV 光刻机和先进节点制造工艺的情况下，可以提供一条利用自主低世代集成电路工艺实现跨越 1-2 个工艺节点的高端芯片性能的技术路线。

集成芯片采用系统工程学的原理，发展自上而下构造法的集成电路设计新范式。自上而下意味着芯片结构适配应用特征，自上而下采用“分解 - 组合 - 集成”的方法。根据应用特征，抽象分解成若干标准的芯粒预制件，将众多芯粒预制件，按照结构组合成不同应用领域的芯片，将芯片制造分解为芯粒预制件的制造和多芯粒集成。下例展示了处理器芯片采用集成芯片范式后的新流程：


最早的集成芯片原型是由台积电与美国赛灵思（Xilinx）公司共同完成的一款大容量 FPGA 芯片V7200T，它将四个大规模的 FPGA 芯粒在一块硅基板（Interposer）上连接在一起，形成一个超过2000 个可编程逻辑门的系统。借助这一芯片的开发，台积电也完成了基于半导体工艺的芯片互连封装技术，称为 Chip-on-Wafer-on-Substrate（CoWoS）。目前这一技术作为 2.5D 集成芯片的代表性工艺，广泛的应用于高性能处理器芯片产品中。第一个采用 CoWoS 技术的处理器集成芯片是英伟达公司的 GP100 GPU 芯片，它的结构是通过 CoWoS 工艺将 GPU 芯粒和多个 HBM 芯粒在一个封装体内集成，最大化处理器与存储之间的通信带宽，硅基板尺寸超过 1 个光罩（858mm2）。我国华为海思公司设计的昇腾 910 芯片，也是基于这一技术将 3 种、6 个芯粒的集成，实现了高算力的人工智能处理器。


近年来，随着 TSV、铜 - 铜混合键合等工艺的成熟，3D 集成芯片成为了高性能处理器领域新的发展趋势。美国 AMD 和 Intel 公司均基于 3D 集成芯片技术，设计了面向超算的高性能超算处理器芯片。上述产品将将 6-8 种，超过 20 个芯粒的芯粒集成在一个系统中，最终实现了更大规模（千亿以上规模数量级晶体管）、更复杂的集成。在 2.5D 集成上，基于重分布层（Re-Distribution Layer）的扇出工艺（FanOut）可以实现更大规模的芯粒集成，美国 Tesla 公司基于 FanOut 工艺开发面向人工智能的训练处理器集成芯片 DOJO，RDL 基板的总面积达到 20000mm2，包含 25 个 D1 多核处理器芯粒和光电融合的通信芯粒。

我国研发机构在高集成度上取得了进展。比较有代表性的包含，2022 年中科院计算所智能计算机中心和之江实验室联合开发了“之江大芯片一号”，该芯片成果集成了 16 个芯粒，每个芯粒含 16个 CPU 核，无论是集成的芯粒数和体系结构上的计算核心数，都实现了突破，从体系架构和设计方法学上，验证了利用集成芯片突破单处理器芯片的算力极限技术途径。目前，正在开展“之江大芯片二号”的工作，集成度和性能将进一步提升。


2022 年，复旦大学集成芯片与系统全国重点实验室基于集成扇出封装工艺实现了存算一体 2.5D 芯片，采用片间按层流水的可扩展架构实现了系统算力与存储规模的按芯粒比例的线性增长，避免了“一系统一设计”的高复杂度问题。此外，阿里达摩院联合紫光国芯研发基于 3D 混合键合工艺的智能加速器 -DRAM 堆叠集成芯片，豪威科技的采用三层堆叠工艺将图像传感器芯粒、模拟读出电路芯粒、图像信号处理与 AI 芯粒集成为一个组件，面向像素的不断提升，最小化芯粒间的通信开销。

集成芯片中，由于每个芯粒由不同的单位设计，因此接口的标准化是系统能够高效率组合的关键因素。在 Intel 的主导下，2022 年 3 月，通用高速接口联盟（UCIe）正式成立，旨在构建芯粒技术在芯片上的互联标准。

**芯片技术篇**

*   [算力竞赛，开启AI芯片、光模块和光芯片需求](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515342&idx=1&sn=3574e8d9413cddd10b734c7dceaae241&chksm=faa244c4cdd5cdd2e5087ff7414554c3e13f5081bacf095ec9708950eddab0f4eb4b93058526&scene=21#wechat_redirect)

*   [AI服务器：详解接口互联芯片技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515243&idx=1&sn=6bf7e6ca9fede2d9a9589f44500a00e5&chksm=faa24461cdd5cd77af6c2af8b31823c8d0f43b29eac029a913615ee757ca1de757418e73c6f4&scene=21#wechat_redirect)

*   [2023年电源芯片行业研究报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515167&idx=1&sn=fa3c4a3545847b451e1e09aee326e5bd&chksm=faa24415cdd5cd03ca72f6b9e21c4a99c8ce2bbf8d2858233562f80149a3001bb60be75476e6&scene=21#wechat_redirect)

*   [研究框架：芯片技术出光，开启高速与高集成度时代（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515104&idx=1&sn=980250eb10859365d051d6ce723e4321&chksm=faa243eacdd5cafc8ba6c729e40d39c46fb6b5de5be18c647f9992d9089dae69ee82b2286fad&scene=21#wechat_redirect)

*   [AI服务器：详解接口互联芯片技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515097&idx=1&sn=6b0cc5ed747e951719db4ed4d02302aa&chksm=faa243d3cdd5cac5a4c111903bb8b7bff9fff4f3c811bfcc2c315b45f07ab9ddbba399d28559&scene=21#wechat_redirect)

*   [集成芯片与芯粒（Chiplet）技术白皮书](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514695&idx=1&sn=276403a369f12671df9971c982cfb4dc&chksm=faa2424dcdd5cb5b6b5542779f96d869b010361a5d47966dda62ccb2a89a7870e0770aa062ef&scene=21#wechat_redirect)

*   [一文看懂国产AI芯片玩家](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514533&idx=1&sn=441a923b67799269babe7214a0f5e500&chksm=faa241afcdd5c8b906d4d9f11c2b8ce1766bcc6785a1d766142ad32d334570f6d62137864115&scene=21#wechat_redirect)

*   [2023 AI芯片行业发展简析报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514136&idx=1&sn=9074d53a8deb709ecc73125e2f243c31&chksm=faa24012cdd5c904ceb228a5413b1aee1b7fd887e97ef0015c9ab312eb9291529b29f1606e87&scene=21#wechat_redirect)

*   [芯片封装：向上翻越内存墙，向下发展基础层](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513899&idx=1&sn=a6cc0876841d99fa44ea33e012107eee&chksm=faa24f21cdd5c6379280ff84578d568d4566f61f072bbd11bbf74161e32cb6b7d64fad03c579&scene=21#wechat_redirect)

*   [2023微处理器芯片技术报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513862&idx=1&sn=9b6f5d7d49262bf9e98bfd42817a367a&chksm=faa24f0ccdd5c61ae7781f949bae128e64a3fdef08a5eab966a2de3ba52660f15ae9823767a3&scene=21#wechat_redirect)

*   [芯片四大互连技术简介](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513714&idx=1&sn=f28bbbcdf30b51c1ad5232e3b6ed71a1&chksm=faa24e78cdd5c76efc213effc463ea481fa20d8ada65a6552959150b68154fea32fad808f969&scene=21#wechat_redirect)

*   [研究框架：芯片光刻机（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512756&idx=1&sn=e6311697c0ec069a8ef79be032e7e0fa&chksm=faa24abecdd5c3a87fee0ecf5d64d2478f0859ef22dc14f42c7429579b826aa76164721701ff&scene=21#wechat_redirect)

*   [芯片先进封装技术发展史](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511867&idx=1&sn=8f75812f493ab25c651c6ee09629f93b&chksm=faa25731cdd5de27f14cdbc20210ee9e841689fe6363d9c1e35818f0e5f8192b78b38c7e2398&scene=21#wechat_redirect)

*   [AI芯片第一极：GPU性能、技术全方位分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511286&idx=1&sn=fd179cf00517d2c55f2d900774e05dff&chksm=faa254fccdd5ddea9097d229ca5b6e1ebbdf4b254a0c69fdfd474e55694cb31753762997ea75&scene=21#wechat_redirect)

*   [AI芯片第二极：xPU性能、技术全方位分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512081&idx=1&sn=54728111ef2673cc6b4f663a0c88ac06&chksm=faa2481bcdd5c10df5a7cca7dd6b178c8409e81f4ecbe6c155a811118c3d9fbb4e2c0510aff4&scene=21#wechat_redirect)

*   [自动驾驶芯片概况、架构及企业分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511022&idx=1&sn=82e383a7570a5ea475d3c02fe9ca75e3&chksm=faa253e4cdd5daf254d7baf649c973dc5e749573861f3d52bc82c64a946d622497020251cf5a&scene=21#wechat_redirect)

*   [AI芯片、服务器、边缘域和Chiplet共舞（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509903&idx=1&sn=bc77589f03109b695e02e7fe980c1f1a&chksm=faa25f85cdd5d6939d05bbdcd759333962563cb399ac589643fe7195fea042f2c299c7b20050&scene=21#wechat_redirect)

*   [OrionX AI芯片计算资源池化技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509788&idx=1&sn=ea75b23fd600e6363c30a1ba9f451d4d&chksm=faa25f16cdd5d6003e8dbe6ffc57837bd43f4c5f533fe4f10d068650114f8af5e8423dcff2a4&scene=21#wechat_redirect)

*   [芯片设计全流程概述](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509787&idx=1&sn=47446ed77a0167d5b0231ba4086de0a2&chksm=faa25f11cdd5d6074626ff29d52dc0a2ddbab2a3f58fa84ebdbccd1b8eacb3fafc236251ac26&scene=21#wechat_redirect)

*   [AI芯片发展历史及最新趋势](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508118&idx=1&sn=6bbb1ad175cb31c34793f69b9ef6705d&chksm=faa2589ccdd5d18a8a5e9d37804839b5ec1ff4fa550828b60533faa329413a4ca81fe9fccf66&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
