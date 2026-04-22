---
eid: d8aaf0241fd2cc0f4e72fe911403eb646055a677
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["us_macro"]
---
谷歌OCS光交换技术，揭秘无需“交换芯片”的光通信机制


**提醒：**购买**架构师技术全店资料打包汇总(全)****”，**后续可****免费**赠送**全微店所有内容更新。已获取的读者请忽略，近期**赠送可获取清单****（44本）：**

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

数据中心网络知识全解（PPT）

人工智能基础知识全解（含实践）

CPU基础知识全解（PPT）

GPU基础知识全解（PPT）

......


谷歌在数据中心网络中大规模部署OCS光交换机，通过OCS光交换机替换了传统的Spine交换机，OCS光交换机的特点是不需要交换芯片，单纯通过光的反射、折射等物理原理来实现光信号的路由与交换 。这一特性使得它在数据传输上展现出卓越的性能。无需交换芯片，意味着它摆脱了芯片处理速度的限制，极大地降低了数据传输延迟。


在大规模AI数据中心场景中，OCS 光交换机的优势被进一步放大。传统的 Spine 交换机在面对大量数据并发时，容易出现带宽瓶颈，而 OCS 光交换机凭借其独特的光交换技术，能够轻松应对高流量需求。它可以同时处理多个波长的光信号，实现了更高密度的数据传输，大大提升了数据中心网络的整体带宽。


不仅如此，OCS 光交换机还具有出色的能耗表现。没有了芯片的高能耗，它在运行过程中消耗的电力大幅降低，为谷歌数据中心节省了可观的能源成本。从运维角度来看，其结构相对简单，减少了因芯片故障带来的维护难题，提高了数据中心网络的稳定性和可靠性。


谷歌大规模部署 OCS 光交换机，是对未来数据中心网络架构发展方向的一次大胆探索。随着数据量的持续爆发式增长，OCS 光交换机有望成为推动数据中心高效、稳定运行的关键力量 ，下面我们就一起看看那OCS 光交换机的实现原理：


光交换机负责在光纤间建立和断开连接，高性能的光交换能够实现毫秒级或更快的切换速度，对于满足数据中心动态流量需求至关重要。


根据实现技术的不同，光交换技术一般可分为 3D MEMS（Micro-Electro-Mechanical System ）技术、数字液晶 DLC（Digital Liquid Crystal）技术、直接光束偏转 DLBS（Direct Light Beam Steering）技术。


光交换的主要性能指标包括：


*   切换速度：切换速度是光交换的重要性能指标，直接影响到数据中心网络的动态响应能力。高性能的光交换应具备毫秒级的切换速度，以满足高频率的流量变化需求。


*   插入损耗：插入损耗是光信号通过光交换时的功率损耗，较低的插入损耗有助于提高信号质量和传输距离。


*   回波损耗：回波损耗是光信号在通过光交换时入射光功率反射光功率的比值，较高的回波损耗有助于减少信号反射和干扰。


*   耐用性和可靠性：光交换的耐用性和可靠性是确保数据中心网络稳定运行的关键，高性能的光交换应具备较长的使用寿命和较低的故障率。


**1\. 3D MEMS 光交换**


MEMS 光交换由输入光纤准直器阵列（FAU: Fiber array unit）、输入 MEMS 微镜阵列，输出 MEMS 微镜阵列、输出光纤准直器阵列及配套驱动、控制软硬件构成。其中输入输出 MEMS 微镜单元为二维双轴反射型微镜面阵，两片 MEMS 微镜阵列构成 N\*N 的矩阵开关阵列。结构如下图所示：


输入光信号经过光纤阵列并以一定角度依次入射 MEMS 微镜阵列对应微镜单元，每个微镜单元拥有独立的驱动控制，通过施加不同的电信号实现所需的转角；输入 MEMS 微镜阵列通过调整微镜单元的转角将入射信号偏转到目的输出微镜阵列对应的微镜单元，完成选路或交叉，输出微镜阵列负责将光信号偏转，正入射到输出光纤准直器阵列对应端口，实现最佳耦合输出使得光交换插损最优。


MEMS 微镜阵列由半导体工艺实现，MEMS 微镜单元由反射镜、驱动结构和电互联组成，镜面直径约几百微米，驱动结构驱动 MEMS反射镜实现二维偏转，从而实现光路偏转功能；常见的驱动方式有磁电驱动、静电梳齿驱动及热电驱动等，磁电驱动采用洛伦兹工作原理，微镜单元的线圈在电流通过时，磁场产生洛伦兹力驱动镜面旋转，驱动电压较低，线性度较好，但需要磁铁阵列，封装相对复杂.


此外，由于驱动时线圈需要通电，且不同转角对应的电流不同，容易产生发热与温漂问题；热电驱动通过改变微镜驱动臂的温度，驱动臂不同材料热膨胀温度系数不同实现微镜偏转，驱动臂温度较高容易形变产生应力，功耗较高、响应速度较慢、转角精度较差；通常 MEMS 微镜采用静电驱动，在构成的垂直梳齿结构的固定梳齿和可动梳齿之间施加电压，在交错的梳齿之间静电力作用下，可动梳齿发生位移，驱动微镜旋转。不同的偏置电压使镜面发生不同的偏转角度，如下图所示。


图 MEMS 光交换：（a）微镜阵列示意图，（b）阵元组成与原理示意图


**2\. 数字液晶技术 DLC 光交换**


液晶是一种特性介于固态和液态之间的物质相态。液晶材料既具备液体的流动性，液晶分子的排列又具备晶体的长程有序性，形成一种兼有晶体和液体的部分性质的中间态。液晶分子在排列上的有序性和各向异性，使得液晶材料具备和晶体材料一样的折射率各向异性、介电常数各向异性等物理特性。在液晶盒两端施加电压时，液晶分子会发生偏转，导致液晶的双折射系数发生变化，产生相位延迟，这一现象是液晶的电光效应。利用这一特性可以实现 LCLM (液晶光模块)，在外部电场调制下入射光的偏振态经过液晶盒会发生旋转。数字液晶光交换系统利用液晶的电光效应与晶体光楔的级联相结合，能够将 N 个端口的输入光任意调度到 N 个端口进行输出，完成 N × N 的液晶光开关的功能。数字液晶光交交换利用液晶的电光效应与晶体光楔的级联产生光束偏转，能够将 N 个端口的输入光任意交换到任意 N 个输出端口，完成 N × N 的液晶光交换功能。


数字液晶光交换构成与关键部件功能包括：光纤准直器阵列 FAU（提供 N\*N 端口信号光的输入与输出）、偏振处理模块（对入射光进行 S 偏振与 P 偏振的分束与合束），LCLM 液晶光模块阵列（LC 可调延迟器与双折射晶体光楔的组合经过多层级联而成，实现 N\*N 信号光偏转），如下图 所示。


数字液晶光交换切换原理是：LC 可调延迟器基于电光响应特性对入射光的偏振态进行旋转，不同偏振态的入射光经过双折射晶体光楔后会产生不同的出射角度，从而实现光束偏转，其中偏转角度为固定的离散值。


其中，1 层 LC 可调延迟器与晶体光楔的组合可以实现 2 个离散角度的偏转（2 态调制）。系统交换维度扩展到 M 维端口切换则需要共 L 层组合，满足 2^L>M。例如，对于 256 端口，需要对应 8 层可调 LC 和晶体光楔的组合，可以是 x 方向切换 4 层+y 方向切换 4 层，完成二维的 256 端口切换。该技术对装调工艺要求很高，预计最大可支持 512 端口。


**3\. 直接光束偏转 DLBS 光交换**


直接光束偏转光交换是将光纤准直器直接固定在压电陶瓷驱动器上，每个准直器尾部与压电陶瓷相连，排列成二维准直器阵列，将两个二维准直器阵列面对面放置，构成光开关矩阵，利用压电陶瓷机电耦合效应，驱动准直器位移与角度倾斜，使两阵列对应端口匹配对准，完成通道连接，实现光交换功能。


该方案中，光信号从输入准直器阵列端口输入，直接传输至输出准直器耦合输出，过程中无需经过其他光学系统反射或透射，光信号传输光程短，利于降低光信号传输及耦合损耗；而随着通道数增加，交叉矩阵规模增大，对角端口等大角度交叉对准时，要求光纤准直器的转角与位移增大，这对压电陶瓷驱动的性能要求提高，且实现位移所需的空间体积增加，相应的增加了光信号传输距离，插损进一步增加，一定程度上制约了光交叉连接的规模光束直接偏转技术的核心是固态驱动技术，利用压电陶瓷机电耦合效应特性，将电能转换成机械能来产生位移，直接驱动准直器或者透镜的移动，以改变光束的传输方向，并实现对应准直器组件的直接耦合。DLBS 光交换原理如下图所示。


**4.光交换技术比较**


下表总结了三种不同技术方案的技术对比情况：


综上所述，光交换机实现了任意输入 N 端口到输出 N 端口的无阻塞交换，属于端口交换，其优点是与信号波长、调制格式及速率无关，协议透明，具有极高的调度效率。


注：本文内容参考自：通信百科

\*原文摘自开放数据中心委员会ODCC的“ODCC-2024-AI网络光交换机技术报告”


**相关阅读：**

*   [DeepSeek行业应用实践报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756366&idx=1&sn=23b4908faa4eef786318d98908dd9f9c&scene=21#wechat_redirect)

*   [清华大学：DeepSeek与AI幻觉](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756365&idx=1&sn=06c8cb2343ec89c8ac287f0667dfe737&scene=21#wechat_redirect)

*   [DeepSeek入门宝典：技术解析篇](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756201&idx=1&sn=e4618695a271f8dbeb85c947eed1d6e4&scene=21#wechat_redirect)

*   [清华大学：DeepSeek技术五部曲（合集）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756200&idx=1&sn=2672878484045e92ada7c4e75eedc78d&scene=21#wechat_redirect)

*   [DeepSeek一体机大潮来袭！](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756123&idx=1&sn=4beb3c2391fa11fa966924561577e802&scene=21#wechat_redirect)

*   [一文读懂DeepSeek：大模型行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756120&idx=1&sn=da2df524d300f77c99f088eaa8f1219e&scene=21#wechat_redirect)

*   [DeepSeek超级引擎，引爆通信产业](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756096&idx=1&sn=93645cf214e6bf2dfb5774a0e5ffa98b&scene=21#wechat_redirect)

*   [DeepSeek模型蒸馏与本地部署](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756099&idx=1&sn=bead31dddf65efe6acee5b55151c0012&scene=21#wechat_redirect)

*   [DeepSeek人工智能：大模型概念、技术与应用实践（2025）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650756093&idx=1&sn=1fe99a04a908034de9d1d3c0c79bfa7d&scene=21#wechat_redirect)

*   [智灵动力：DeepSeek模型本地部署指南](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755965&idx=1&sn=4f3aec5223db19ea9fda8a8369b5ad98&scene=21#wechat_redirect)

*   [清华大学：普通人如何抓住DeepSeek红利](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755771&idx=1&sn=82daf7e9ebf2d171a6d67008f8a7290e&scene=21#wechat_redirect)

*   [全面解析DeepSeek的蒸馏技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755878&idx=1&sn=dba405c22a644c64a7a49853b645d3a7&scene=21#wechat_redirect)

*   [DeepSeek研究框架（2025）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755713&idx=1&sn=da4e6edbc41eb16d539e0117c3bd3f82&scene=21#wechat_redirect)

*   [DeepSeek技术创新分析、启发及原理验证](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755713&idx=2&sn=f9b03bf1e9a596c56855585171f69b80&scene=21#wechat_redirect)

*   [揭秘DeepSeek：蒸馏技术存在天花板，依赖合成数据训练有风险](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755658&idx=1&sn=decd69521e46ee1302b3d16481d78cad&scene=21#wechat_redirect)

*   [揭秘DeepSeek内幕：清华教授剖析AI模型技术原理](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755374&idx=1&sn=5d2361b75ad8586168454862e821bea7&scene=21#wechat_redirect)

*   [DeepSeek爆火详细报告（附下载）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755309&idx=1&sn=38d167a9791701ed57841ca862a946b0&scene=21#wechat_redirect)

*   [清华大学：DeepSeek从入门到精通（2025）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755235&idx=1&sn=a9ccf6d242f9eb45e65678e0b557cbdf&scene=21#wechat_redirect)

*   [DeepSeeK：开启AI算法变革元年（2025）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650755195&idx=1&sn=27fb16b79d0b999ecab69267e7ae5fb0&scene=21#wechat_redirect)


**相关文章：**

*   [SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650752851&idx=1&sn=2c74c4fe210f17d6e43b93e727da7221&scene=21#wechat_redirect)

*   [存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751595&idx=1&sn=74af7f297c71ebca43244f1d9121fa40&scene=21#wechat_redirect)

*   [服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751588&idx=1&sn=e1339235d6340498f2de6ee1110232f3&scene=21#wechat_redirect)

*   [深入浅出磁盘RAID关键技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754788&idx=1&sn=781ae8da864d2d5207f491b4f5ee201e&scene=21#wechat_redirect)


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前44本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
