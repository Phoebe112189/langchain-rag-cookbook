---
eid: a8cd3a9f98a2befc55084298e92a7135f78fa25b
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
CERN未来数据存储需求激增：应对粒子物理实验数据挑战


欧洲核子研究中心（CERN）是全球规模领先的科学实验基地，拥有世界上最强大的粒子加速器——大型强子对撞机（LHC）。

本文关于CERN粒子物理实验所产生的海量科学数据在数字存储和数据管理方面的挑战和解决方案。

CERN存储与数据管理团队负责设计、运营和维护大规模开源存储服务，管理来自LHC等37个研究项目的实验数据。该团队还负责支持全球数据分发和管理，服务范围涵盖约200个全球计算中心，并支持终端用户在笔记本电脑、台式机和计算机集群等边缘设备上进行数据访问和分析。

此外，该团队还负责支持云和基础设施存储，包括用户目录、块存储和对象数据访问。Ceph为计算服务提供块设备，例如批处理和交互式集群，而CERNBox则提供集成数据分析存储，支持终端用户在边缘设备上访问数据。EOS是一个大规模分布式存储系统，存储了大部分设施数据，使用了超过10万个HDD，存储容量超过1EB。CERN的磁带归档系统有约750PB的数据，分布在5个库系统中，使用了180个磁带驱动器。


目前，CERN仅在需要高效处理元数据和部分高IOPS应用的场景中，最小限度地使用SSD和其他NVMe存储设备。为了深入理解粒子物理学，CERN需要定期升级其设施。以下图表展示了LHC多年来及未来（至2040年）粒子碰撞强度（即光度）的历史和发展路线图。


粒子碰撞强度的增加导致实验期间生成的数据量增加，这些数据需要被存储、归档并与全球研究人员分享。以下图表显示了从2010年至2024年间CERN HDD和磁带存储容量的增长情况。


展望未来，至2024年之后，CERN实验期间生成的数据量预计会进一步增长。到2037年，HDD需求可能达到5至10EB。随着归档数据量的增加，磁带存储的安装容量预计会更多地增加，到2032年可能需要超过6EB的磁带存储容量。

CERN正在密切关注技术的发展，并准备从使用传统磁记录（CMR）的HDD转向采用垂直磁记录（PMR）和鱗狀磁记录（SMR，其中轨道部分重叠写入以增加轨道密度和HDD存储容量）。SMR驱动器在读取性能上没有显著的降低，但在仅需一次写入数据的应用中最为有用，因为在SMRHDD上重新写入数据需要额外的步骤，会减慢写入性能。

此外，随着可用性的提高，CERN计划探索热辅助磁记录（HAMR）HDD。目前，Seagate提供的HAMR驱动器已达到32TB的容量。我还与负责人讨论了双臂式HDD，这种驱动器可以提高硬盘数据速率，可能有助于支持其物理实验产生的大数据流。

对于未来的归档计划，CERN将继续使用磁带，但他们也在考虑其他数据归档技术，包括Cerabyte的光学存储方法（使用陶瓷盘）和Project Silica的光学存储方法（使用石英玻璃）。他们还密切关注使用DNA存储进行归档应用的可能性。

CERN正在采用开源软件进行持续创新，其中软件定义存储可以在最小硬件成本下实现最大性能。他们还致力于优化昂贵的磁带基础设施的使用，并为终端用户提供新的数据访问和共享方式，“边缘”访问。CERN还希望与开放科学FAIR服务、数据管理以及全球研究基础设施进行集成。

位于瑞士日内瓦附近的CERN进行的大型物理实验，包括LHC，预计在未来10年以上，这些物理实验产生的数据量将大幅增长，特别是在其科学数据归档需求方面。这将推动管理软件以及存储硬件需求的创新。

\-----

Source:Tom Coughlin; CERN Digital Storage Demand Will Soar With More Intense Physics Experiments; Jun 18, 2024


\--【本文完】\---

近期受欢迎的文章：

1.  [NVIDIA产品和技术进展（HPC/AI）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496515&idx=1&sn=0e995c9a5f1483b72d45e279548eca1a&chksm=ce882848f9ffa15e5e8d8e2adb09992bfa07bad2715b49e21785c2e4cc183fe65f3962214eb7&scene=21#wechat_redirect)

2.  [《Ceph：存储界的Linux》讲座问答](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495743&idx=2&sn=ff462d64c7c6c91cabdc65d1926319c3&chksm=ce882b34f9ffa22225df322bfc3fb88291d2d52e11394f0fd2874f3efaccb80c29219dca0b82&scene=21#wechat_redirect)

3.  [【论文】优化元数据交换：通过DAOS提升ADIOS元数据I/O性能](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496815&idx=1&sn=1bf942030f8ac23dc25534c413667d29&chksm=ce882f64f9ffa672f5ca74ae3d5718c62198442a2f960b904a67925339a8a7fce148bc42b8c0&scene=21#wechat_redirect)

4.  [《2023年HPC-AI市场报告与2024年至2028年预测》概要](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495676&idx=1&sn=f2a2de3a18a9d7e609293afe7f90e3ad&chksm=ce8834f7f9ffbde1c8db27f6b7b851229b9839cf0144043611e8a1e5fd705bc011caaf294188&scene=21#wechat_redirect)

5.  [【论文】DAOS与Lustre对象数据存储性能比较](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493109&idx=1&sn=00dec93890e66f2861297e162116d6f3&chksm=ce883efef9ffb7e8e379f440fff31ff820f07902865e5aa6c26c37fce76b1ab2e52ea21cc4dd&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
