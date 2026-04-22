---
eid: 7f98a8ef510a96be2b690f5e920793239a72d8ff
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
英伟达Rubin288整机柜，升级为“正交CLOS”架构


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


Rubin288 是英伟达推出的下一代高密度GPU整机柜产品，其核心特点在于能够在单一机柜中容纳多达288颗GPU，这相比前代产品NVL72的密度提升了整整四倍。

为了克服前代产品中Cable Tray架构带来的低良率问题，Rubin288采用了正交架构设计，那么到底什么是正交架构，什么是非正交架构呢？其实这两种硬件架构模式在机框式交换机中早已经非常普及了，下面我就以机框式交换机来举例说明这两种架构的区别：

   **非正交CLOS架构：**

业务线卡与交换网板互相平行，板卡之间通过背板走线连接。背板走线会带来信号干扰，背板设计也限制了带宽的升级，同时，背板上PCB的走线要求很高，从背板开孔就成了奢望，这直接导致纯前后的直通风道设计瓶颈一直无法突破。


非正交的CLOS架构，一般也是定位于园区网核心场景，像华为的S12700E-08这种交换网卡与业务卡一样放在前面板的框式交换机，一般都是采用非正交的CLOS架构：


   **正交CLOS架构：**

如下图所示，交换机业务板卡与交换网板采用完全正交设计(90度)，跨线卡业务流量通过正交连接器直接上交换网板，背板走线降低为零（较大规避信号衰减），较大提升了系统带宽和演进能力，整机容量可平滑扩展至百Tbps。但同非正交背板设计一样，由于背板的存在，限制了带宽的升级，同时也增加了散热的难度（有的厂商会在背板上开洞用于前后直通风散热）。


非正交的CLOS架构，像华为的S12700E-08这种交换网卡与业务卡一样放在前面板的框式交换机，一般都是采用非正交的CLOS架构：

目前H3C的S10500X系列框式交换机、锐捷的RG-N18010-E系列交换机就是采用该硬件架构，交换网卡都在设备的背部安装（一般都在风扇框里面）。


锐捷RG-N18010-E交换机内部构造图：


   **正交零背板架构：**

业务线卡与交换网板互相垂直通过高速连接器直接相连，无中板。正交零背板设计能减少背板走线带来的高速信号衰减，提高了硬件的可靠性，无背板设计能够解除背板对性能提升的限制，当需要更大带宽的时候，只需要更换相应板卡即可，大大缩短业务升级周期，并且因为没有了背板的限制，交换机直通风道散热问题迎刃而解，形成了贯穿前后板卡的高速、通畅的气流。


目前CloudEngine 16800系列数据中心交换机、H3C的S12500X系列框式交换机、锐捷的RG-N18010-XH都是采用该硬件架构。

下面是锐捷RG-N18010-XH内部结构示意图：


了解完非正交、与正交架构的区别后，我们在来看看为什么Rubin288要升级为正交架构，首先我们先看下NV72的非正交架构，整个机柜包含18个计算节点和9个交换节点，每个计算节点包含4颗GPU，每个交换节点包含2颗28.8T的NVLINK Swtich芯片，构成了一个单机柜72个Blackwell芯片全互联的架构。


每个GPU有18个NVLINK Port，9个交换节点，刚好共计18颗NVLINK Swtich 芯片，因此每个GPU的Port连接一个NVSwitch芯片，累计整个系统单个NVSwitch有72个Port，故整个机器刚好构成NVL72，把72颗GPU芯片全部连接起来。


由于NV72的计算节点和交换节点都是叠着放在的，交换节点放在计算节点的中间，从交换节点的内部照片我们可以看到，每颗交换芯片都通过铜缆（绿色的线缆）连接至计算节点。


NVL72 的铜互联背板设计对整机柜的可靠性提出了非常大的挑战。即便目前部分问题已被解决，但从实际部署的角度来看，其在上线运行过程中仍可能面临更多稳定性问题。这种痛点在大多数电信设备厂商中并不陌生——传统中背板失效往往导致整机柜故障，而更换难度极高。由此可见，NVIDIA 在 NVL72 设计上仍然缺乏相关经验。

正如上文所提到的，非正交架构存在大量稳定性缺陷，因此在数据中心级设备领域已被逐步淘汰，取而代之的是正交无背板架构。基于此，我推测 Rubin 这一代计算节点和交换节点采用了正交方式构建，以下为示意图：


计算节点与交换节点通过铜接插件直接互联，并通过机柜上的专用锁紧连接器和板卡锁扣进行固定。由于单个计算节点的宽度为两个标准机柜，因此可以轻松容纳 8 颗 Rubin 和 2 颗 CPU。


在网卡配置方面，ScaleOut 网卡不会通过 PCIe 接入到计算板上，而 FrontEnd 网卡则可能会放置一两块。如此设计下，ComputeTray 占用 36U 的空间即可容纳 288 颗 Rubin。SwitchTray 则会配备下一代 CX9/10 网卡，整体架构如下图所示：


   Rubin正交架构优势

相较于 NVL72，Rubin 的正交架构具备显著优势：

1\. 高可靠性与可维护性

计算板和交换板均可实现 N+1 冗余配置，当出现故障时，可以直接热插拔更换整个板子，性能下降仅为 1/N。这大大降低了运维难度，相比 NVL72 更加高效。

2\. 网络架构优化

在 ScaleUP 域内构建两层交换网络将面临诸多可靠性和性能方面的挑战，这些问题几乎无法完全解决。因此，我推测 Rubin 将继续采用一层交换架构。此外，直接将 ScaleOut 网卡接入 ScaleUP 域并保留一层 ScaleUP 交换网络是最佳选择。这一路径早在几年前我在设计 NetDAM 时就已经验证过，证明了其可行性与优越性。

综上所述，Rubin 的正交架构不仅提升了系统的稳定性和可维护性，还解决了传统中背板设计中的诸多痛点。这一设计思路体现了现代高性能计算设备的发展趋势，同时也为未来的大规模部署奠定了坚实基础。

正交架构允许机柜内的计算节点和交换节点直接相互连接，无需传统线缆进行互联，极大地简化了产品的复杂度，并显著提高了产品的良率。据估计，正交架构的产品良率比Cable Tray架构高出不止一个数量级。

尽管正交架构带来了诸多优势，但它也对散热和供电提出了更高的要求。预计未来的机柜需要达到兆瓦级别的供电能力，同时液冷技术将成为必然选择，以应对如此高密度的计算需求。

本文参考：公众号 zartbot文章

转自：牛逼的IT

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
