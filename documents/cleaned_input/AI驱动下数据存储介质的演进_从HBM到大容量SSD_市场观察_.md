---
eid: 09d1993b21ffe175120ad410991acc8a56300c8d
research_type: T2
priority: 5
is_stale: true
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
AI驱动下数据存储介质的演进：从HBM到大容量SSD【市场观察】
================================


主要内容

*   **HBM**


*   HBM3E：SK海力士发布了支持16层DRAM堆叠技术的HBM3E，容量高达48GB，相比前代产品在AI训练和推理任务中性能提升显著。

*   HBM4：预计16层DRAM堆叠技术将在下一代HBM4中得到更广泛应用，并于2026年开始量产。


*   **大容量SSD**


*   Solidigm 122TB PCIe SSD：采用QLC NAND闪存技术，专为AI训练和推理工作负载设计，具备高存储密度、小巧体积和低功耗的特点。

*   群联 122.88TB PCIe Gen 5 SSD：采用2Tb 3D QLC NAND芯片，支持NVMe 2.0接口标准，性能优异，适用于AI驱动的数据处理场景。

*   美光 60TB Micron ION 6550 SSD：提供多种规格，采用美光第八代NAND闪存技术，具备高存储容量和低功耗的特点。


*   **存储厂商**


*   VAST：VAST公司与NCSA和MITRE合作，提供基于QLC和SLC SSD的JBOD存储架构和S3对象存储解决方案，以支持AI应用。

*   全闪存存储：Pure Storage等厂商积极推广全闪存存储系统，以抢占市场份额。


*   **SSD VS HDD**


*   成本对比：尽管全闪存二级存储的每TB成本逐渐逼近HDD，但企业级SSD的每GB成本仍远高于HDD。

*   功耗对比：SSD的功耗低于HDD，但NAND闪存芯片的生产能耗较高，导致SSD的碳足迹更大。

*   存储密度对比：SSD的存储密度远高于HDD，但成本也更高。

*   应用场景分析：QLC NAND SSD更适合读多写少的应用场景，HDD则更适合频繁写入的应用。HDD将继续在成本敏感的二级存储市场占据重要地位，而SSD更适合作为满足GPU中HBM高性能存储需求的主存储。


\==========

除了对GPU等处理器的需求不断增长外，AI还加速了数据中心网络性能、存储容量和带宽的需求。

HBM

在SC24会议期间，多家存储设备与系统公司纷纷展示了其最新的产品和技术。SK海力士（SK hynix）发布了HBM3E，该产品支持高达16层的DRAM堆叠技术，最大容量可攀升至48GB。与前代采用12层DRAM堆叠的产品相比，新一代的HBM3E在AI训练中能够带来18%的性能提升，而在推理任务中更是能实现32%的性能飞跃。


SK海力士预测，16层的DRAM堆叠技术将在下一代的HBM4中得到更为广泛的应用，并预计将于2026年开始量产。

此外，三星（Samsung）和美光（Micron）也在积极布局HBM的生产。

SSD

多家公司宣布推出面向数据中心的大容量SSD产品。

SK海力士的Solidigm部门推出了一款容量高达122TB的PCIe SSD，该SSD采用了QLC NAND闪存技术。这款SSD的存储容量是其之前61.44TB SSD的两倍之多。D5-P5336驱动器专为满足AI训练和推理工作负载的需求而设计，具备高存储密度、小巧体积和低功耗的显著特点。该公司声称，与HDD+TLC闪存相比，这款SSD在NAS应用中可将功耗降低多达84%。在存储功率密度方面，它提供了比30TB TLC NAND闪存高出3.4倍的每瓦特TB数，并且每个机架单元最多可支持4PB的存储容量。目前，该驱动器正处于样品测试阶段，预计将在2025年初正式上市。


群联（Phison）近期动作不断，不仅推出了自有品牌SSD，还发布了多款新品。其中，一款最大容量达到122.88TB的PCIe Gen 5 SSD尤为引人注目。这款SSD采用了2Tb 3D QLC NAND芯片，支持NVMe 2.0接口标准、Opal加密技术，并拥有128个命名空间，其每日写入量可达0.3次（DWPD），平均无故障时间（MTBF）高达250万小时。其顺序读写性能分别可达14.6GB/s和3.3GB/s，随机读写性能（4KB数据块）可达3M IOPS，（16KB数据块）则可达35K IOPS，非常适合用于AI驱动的数据处理场景。预计这款SSD将于2025年第二季度以U.2和E3.L两种规格面向市场推出。除了旗舰级产品外，群联还提供了容量较小的61.44TB D200V SSD以及更加耐用的15TB SA50V 2.5” SATA III SSD。此外，群联还宣布与VDURA达成合作，并发布了业界首款PCIe Gen 6 Redriver PS7161，预计将于2025年1月正式出货。

美光（Micron）推出了面向数据中心的60TB SSD产品——Micron ION 6550。这款PCIe Gen 5 SSD提供了E3.5、U.2和E1.L三种规格，目前正处于认证阶段。其主要应用场景涵盖网络数据湖、数据接收、数据预处理以及检查点等。该产品采用了美光第八代NAND闪存技术，支持每机架单元超过1.2PB的存储容量，并具备16KB随机写入1次随机驱动写入（DWPD）的能力。此外，它还支持OCP 2.5标准，功耗仅为20W，在L1空闲状态下的功耗更是低至4W。

存储厂商

VAST公司近期与美国伊利诺伊大学香槟分校的国家超级计算应用中心（NCSA）携手合作，将为NCSA的Harbor主机和软件文件系统提供强有力的存储支持。与此同时，VAST的联邦政府事业部正与MITRE紧密合作，共同为NVIDIA DGX SuperPOD打造存储解决方案，以支撑MITRE的联邦AI沙箱项目。VAST的业务中有高达70%与AI紧密相关。其存储系统主要采用了由QLC和SLC SSD构建的JBOD（Just a Box of Disks，磁盘盒）存储架构，这一架构在NVIDIA GPU加速的系统中得到了广泛应用。此外，VAST还支持通过RDMA技术实现CPU直连的S3对象存储。

Pure Storage等其他厂商同样在积极推广全闪存存储系统，以期在市场中占据更有利的位置。

SSD VS HDD

关于SSD与HDD在大容量数据存储领域的差异。借助数据压缩、去重等先进技术，全闪存二级存储在AI应用中的每TB成本已逐渐逼近HDD。西部数据（WDC）与希捷（Seagate）也确认，HDD同样能应用数据减重技术。在发布30TB Mozaic HAMR HDD时，Seagate宣布其每TB功耗仅为0.32W。相比之下，Solidigm 122TB SSD的工作功耗为25W（低功耗模式下更低），即功耗为0.20W/TB，较Mozaic HDD降低了约38%。然而，NAND闪存芯片的生产能耗远高于HDD，这导致SSD的碳足迹更大。

在数据中心内，4U的HDD机架通常能容纳24块HDD，部分特殊机架的容量甚至可达60块。60块30TB HDD能提供1.8PB的存储容量，仅需4U空间，即0.45PB/U的存储密度。而Solidigm宣称其存储密度高达4PB/U，几乎是前者的近9倍。这对于某些对存储密度要求极高的应用场景而言，无疑是一个巨大的优势。然而，SSD的成本明显高于HDD，即便HAMR HDD的问世，这一成本差距可能依然显著。

最新数据表明，企业级SSD的每GB成本远高于HDD。SSD的原始存储容量成本大约是HDD的10倍，预计未来十年内，即便HAMR硬盘的区域密度不断提升，这一成本差距也将维持在5倍左右。预计122TB的SSD成本约为10000美元，即每TB约82美元，而30TB的HDD成本应在每TB 13至16美元之间。

值得注意的是，无论是SSD还是HDD，在提升存储容量密度方面都面临着日益严峻的挑战。NAND闪存已不像过去那样，能简单地通过增加层数来大幅降低成本。近两年，3D闪存的层数增长几乎陷入停滞。目前，NAND闪存容量的提升主要依靠减小存储单元直径、缩短单元间距以及增加每个存储单元的比特数（如采用QLC技术）。然而，QLC NAND闪存的耐久性较差，写入寿命有限，尽管Solidigm声称其产品能满足5年的预期工作负载。因此，QLC NAND SSD更适合读多写少的应用场景，而HDD则更适合频繁写入的应用。HDD将继续在众多AI及其他数据密集型应用中扮演成本效益较高的二级存储角色，而SSD则更适合作为满足GPU中HBM高性能存储需求的主存储。

当然，在一些对存储密度和功耗要求较高、而对价格相对不那么敏感的应用场景中，这些大容量SSD也有可能被用作二级存储。目前，多家厂商已推出了容量介于60TB至122TB之间的QLC SSD，主要面向AI应用的二级存储市场。预计这些产品将对HDD的二级存储市场造成一定冲击，特别是在那些更看重存储密度和机架功耗的应用场景。

\----------

参考资料：Coughlin, T. (2024, November 27). AI drive prompts higher capacity SSDs. Forbes. https://www.forbes.com/sites/tomcoughlin/2024/11/27/sc24-shows-ai-drive-prompts-higher-capacity-ssds/


\---【本文完】\---

近期受欢迎的文章：

1.  [AI基础设施再升级：SC24存储厂商技术发布全景](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501166&idx=1&sn=e6364c1cbca4143720636f54625cfb53&scene=21#wechat_redirect)

2.  [CXL技术深度剖析：机遇、挑战与市场展望](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500790&idx=1&sn=0146432e6a01c04f33ef3384557cf35f&scene=21#wechat_redirect)

3.  [NVIDIA发展战略研究（2024）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500891&idx=1&sn=192e0a054ec1fdc0edb6e75d30028ae5&scene=21#wechat_redirect)

4.  [大规模AI计算时代的存储：挑战与优化](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500920&idx=1&sn=1fbb4e01edd20b5546b0ae3e308054e4&scene=21#wechat_redirect)

5.  [Gartner 2024年《文件和对象存储平台魔力象限》](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247499808&idx=1&sn=7651f7e5e41af0793d723f63cc6e3f93&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
