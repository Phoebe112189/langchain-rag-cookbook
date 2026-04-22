# 删除报告：NVLink_InfiniBand_ROCE_DDC集群网络技术分析.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/NVLink_InfiniBand_ROCE_DDC集群网络技术分析.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__NVLink_InfiniBand_ROCE_DDC__46b07067.md

## 统计
- 原始行数: 165
- 正则后行数: 110
- 最终行数: 110
- 正则删除行数(估算): 32
- LLM二次删除行数: 0
- 最终删除行数(估算): 32
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZAW02S76OyTluIEWCfrlTsR08ZyWejXMaZGxTjLEV79QKVFmF2oqk8vddWdYaZEsyy4I1eHdoy2Mg/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCtQmYX7YePRmyKCsDCMkgEwibYf4IFehXVjuHBFF4oVMdupyOQgJYOJsQyEl9lVSZpfF5hgY5hckQ/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)
- 提醒：已领读者请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzK6U0yibR7YeAKicFEBvicKiczRWmXJPQXJtnG8l46MSM7SXHIQJHbjibl0A/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzWkKSPnLeam4msfTdg5HLt8XicJhicRUUPBKCQc7dtSVr564E0STXrl7g/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 更多InfiniBand技术，请参考文章“[英伟达Quantum-2 Infiniband技术A&Q](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741365&idx=1&sn=424bafbc4f4f47be771f1a048a1061ef&chksm=83e8dc14b49f55020f9a3a47416f17262c6a2eabb09388fd2e92e5863a397a87e886c6c1e334&scene=21#wechat_redirect)”，“[InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738979&idx=1&sn=9b6487854b850d365c7d46b15877dd91&chksm=83e8d742b49f5e54160b8e12e3a23448c650b30e8b6b4f4f6c317a515a2c087fef4bcebd6316&scene=21#wechat_redirect)”，“[关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)”，“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)”，“[收藏：InfiniBand与Omni-Path架构浅析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731960&idx=1&sn=9a75b2328528bbecd7a9c3f459029c6c&chksm=83e933d9b49ebacf8861739c32368b2ee45c9b2aff6403c7063f409dbad5a25297f60549633e&scene=21#wechat_redirect)”，“[InfiniBand网络设计和研究（电子书更新）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728949&idx=1&sn=72bd3aa4533ae9b43da4b1af190fa16b&chksm=83e92f94b49ea6827d2f40067a60231d22274b842cbb1fc8f0bdd665fc3980c96d0234344cbf&scene=21#wechat_redirect)”，“[200G HDR InfiniBand有啥不同？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650727428&idx=1&sn=b8b250b920e85209b0e794c3ea62b59f&chksm=83e92265b49eab7300e26c2d1e7ad008be8d923ee6230db67f0d589babeb637c1e12bfaeff94&scene=21#wechat_redirect)”，“[Infiniband架构和技术实战(第二版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721504&idx=1&sn=0e59ad0365af067a5c9afda8a235cd52&chksm=83e90a81b49e83972b0f0a5d876086e64593c3cb5e036ed24d64482b8dc55c12743dc4bffea8&scene=21#wechat_redirect)”，“[关于InfiniBand架构和知识点漫谈](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650720137&idx=1&sn=01668c9f212811aa47fa0fa415f380df&chksm=83e901e8b49e88fee7bf16284ee24eba86c7692dc3bcef1c7b9b9782e710bcce75fefed0e407&scene=21#wechat_redirect)”等等。
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzv5pMmqAZ1zANadoC3jvjN4Dmrq6Ktmqw8ol448hc40Xp1YYskhpFrg/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzasG96oun32N0y3wOafGaReRPhbrzEJzf6As3HWIanHoKV2wmLCAib0w/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzm7iaVfGrCZphJ0TaZiaKCibZkJiaadQ0icSTGjfsJ2hyhiaiabVXYKsW2zG3g/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 更多ROCE技术细节，请参考文章“[RoCE、IB和TCP等网络知识及差异对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745233&idx=1&sn=1e697dc99fea5f9f77dd180582b870bb&chksm=83e8eff0b49f66e620f2a3c04b7ea98cc2d617ad8e5cc9a0afb3a9ce739e873a22cbf2ac8489&scene=21#wechat_redirect)”，“[关于RoCE技术3种实现及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739283&idx=1&sn=87f60ccd3d7a34ab37e13967a04d6c93&chksm=83e8d432b49f5d244517fa862e546c6b51e66c121f153603ed81585d69e21db114a63dfaca83&scene=21#wechat_redirect)”，“[高性能计算：RoCE技术分析及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736522&idx=1&sn=27986044f31655a68b05d390fc74b720&chksm=83e8c1ebb49f48fd4e550e3f86b8e497d33964edc830ba47d05e3b6262a97bbb2170edbfdec8&scene=21#wechat_redirect)”，“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)”，“[RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735695&idx=1&sn=daa10e04b3798b61e973cea51cf8d56b&chksm=83e8c22eb49f4b3826ff0030a3c38c63a69c1af5a1d8432e42f11ecf0a3c61e0c240ff582f18&scene=21#wechat_redirect)”，“[面向数据中心无损网络技术（IP、RDMA、IB、RoCE、AI Fabric）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650732028&idx=1&sn=35a40449a7e5eadde2971c8ab0a51522&chksm=83e9339db49eba8bcb2b069b1253f617efa70be76d4d6ad9087fef46ef09cbd30e6bcc765c80&scene=21#wechat_redirect)”，“[超算网络演变：从TCP到RDMA，从IB到RoCE](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730281&idx=2&sn=36ed0d6aea2c65d1d4fc3bc3394ebb3e&chksm=83e92948b49ea05e22e37f843203213ce9a5a030e1fd7dd01168d33032e9e95007a36b753444&scene=21#wechat_redirect)”等等。
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzvAmibrfvn9V1OIwicIdeeJcXo7tLAsr1KicnmRPwqNEICMyN4fvBV93TA/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 近期，数家交换机/路由器芯片供应商宣布推出支持全调度Fabric或AI Fabric的芯片。这种全调度网络实际上已经应用于许多模块化机箱设计中十多年，其中包括Juniper的PTX系列路由器，它们采用了虚拟出口队列（VOQ）网络。  
- 在VOQ架构中，数据包仅在入口叶子交换机中进行一次缓冲，存放在与最终出口叶子交换机/WAN端口/输出队列相对应的队列中。这些队列在入口交换机中被称为虚拟输出队列（Virtual Output Queues, VOQs）。因此，每个入口叶子交换机为整个系统中的每个输出队列提供缓冲空间。该缓冲区的大小通常足以容纳每个VOQ在40-70微秒内遇到拥塞时的数据包。当VOQ的数据量较少时，它保留在片上缓冲区中；当队列开始增长时，数据会转移到外部存储器中的深度缓冲区。  
- 当入口叶子交换机上的某个VOQ累积了多个数据包后，它会向出口交换机发送请求，要求在网络中传输这些数据包。这些请求通过网络传送到出口叶子交换机。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt1M2SRyFhlcNxDf3SVSMRZXCGbA5e42iaz3MqZcySpgtzOqRHzBFUHeQjpJ4vCm8SXxlxcQpPJtgzQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)
- 来源：https://mp.weixin.qq.com/s/CJCm7nqACSjJWGHHd7cMFA
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)  
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZAW02S76OyTluIEWCfrlTsR08ZyWejXMaZGxTjLEV79QKVFmF2oqk8vddWdYaZEsyy4I1eHdoy2Mg/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZCtQmYX7YePRmyKCsDCMkgEwibYf4IFehXVjuHBFF4oVMdupyOQgJYOJsQyEl9lVSZpfF5hgY5hckQ/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)
- 提醒：已领读者请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzK6U0yibR7YeAKicFEBvicKiczRWmXJPQXJtnG8l46MSM7SXHIQJHbjibl0A/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzWkKSPnLeam4msfTdg5HLt8XicJhicRUUPBKCQc7dtSVr564E0STXrl7g/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 更多InfiniBand技术，请参考文章“[英伟达Quantum-2 Infiniband技术A&Q](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741365&idx=1&sn=424bafbc4f4f47be771f1a048a1061ef&chksm=83e8dc14b49f55020f9a3a47416f17262c6a2eabb09388fd2e92e5863a397a87e886c6c1e334&scene=21#wechat_redirect)”，“[InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738979&idx=1&sn=9b6487854b850d365c7d46b15877dd91&chksm=83e8d742b49f5e54160b8e12e3a23448c650b30e8b6b4f4f6c317a515a2c087fef4bcebd6316&scene=21#wechat_redirect)”，“[关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)”，“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)”，“[收藏：InfiniBand与Omni-Path架构浅析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731960&idx=1&sn=9a75b2328528bbecd7a9c3f459029c6c&chksm=83e933d9b49ebacf8861739c32368b2ee45c9b2aff6403c7063f409dbad5a25297f60549633e&scene=21#wechat_redirect)”，“[InfiniBand网络设计和研究（电子书更新）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728949&idx=1&sn=72bd3aa4533ae9b43da4b1af190fa16b&chksm=83e92f94b49ea6827d2f40067a60231d22274b842cbb1fc8f0bdd665fc3980c96d0234344cbf&scene=21#wechat_redirect)”，“[200G HDR InfiniBand有啥不同？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650727428&idx=1&sn=b8b250b920e85209b0e794c3ea62b59f&chksm=83e92265b49eab7300e26c2d1e7ad008be8d923ee6230db67f0d589babeb637c1e12bfaeff94&scene=21#wechat_redirect)”，“[Infiniband架构和技术实战(第二版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721504&idx=1&sn=0e59ad0365af067a5c9afda8a235cd52&chksm=83e90a81b49e83972b0f0a5d876086e64593c3cb5e036ed24d64482b8dc55c12743dc4bffea8&scene=21#wechat_redirect)”，“[关于InfiniBand架构和知识点漫谈](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650720137&idx=1&sn=01668c9f212811aa47fa0fa415f380df&chksm=83e901e8b49e88fee7bf16284ee24eba86c7692dc3bcef1c7b9b9782e710bcce75fefed0e407&scene=21#wechat_redirect)”等等。
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzv5pMmqAZ1zANadoC3jvjN4Dmrq6Ktmqw8ol448hc40Xp1YYskhpFrg/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzasG96oun32N0y3wOafGaReRPhbrzEJzf6As3HWIanHoKV2wmLCAib0w/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzm7iaVfGrCZphJ0TaZiaKCibZkJiaadQ0icSTGjfsJ2hyhiaiabVXYKsW2zG3g/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 更多ROCE技术细节，请参考文章“[RoCE、IB和TCP等网络知识及差异对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745233&idx=1&sn=1e697dc99fea5f9f77dd180582b870bb&chksm=83e8eff0b49f66e620f2a3c04b7ea98cc2d617ad8e5cc9a0afb3a9ce739e873a22cbf2ac8489&scene=21#wechat_redirect)”，“[关于RoCE技术3种实现及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739283&idx=1&sn=87f60ccd3d7a34ab37e13967a04d6c93&chksm=83e8d432b49f5d244517fa862e546c6b51e66c121f153603ed81585d69e21db114a63dfaca83&scene=21#wechat_redirect)”，“[高性能计算：RoCE技术分析及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736522&idx=1&sn=27986044f31655a68b05d390fc74b720&chksm=83e8c1ebb49f48fd4e550e3f86b8e497d33964edc830ba47d05e3b6262a97bbb2170edbfdec8&scene=21#wechat_redirect)”，“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)”，“[RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735695&idx=1&sn=daa10e04b3798b61e973cea51cf8d56b&chksm=83e8c22eb49f4b3826ff0030a3c38c63a69c1af5a1d8432e42f11ecf0a3c61e0c240ff582f18&scene=21#wechat_redirect)”，“[面向数据中心无损网络技术（IP、RDMA、IB、RoCE、AI Fabric）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650732028&idx=1&sn=35a40449a7e5eadde2971c8ab0a51522&chksm=83e9339db49eba8bcb2b069b1253f617efa70be76d4d6ad9087fef46ef09cbd30e6bcc765c80&scene=21#wechat_redirect)”，“[超算网络演变：从TCP到RDMA，从IB到RoCE](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730281&idx=2&sn=36ed0d6aea2c65d1d4fc3bc3394ebb3e&chksm=83e92948b49ea05e22e37f843203213ce9a5a030e1fd7dd01168d33032e9e95007a36b753444&scene=21#wechat_redirect)”等等。
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt3NVMZxAt4pIVHQiaqzmRMTzvAmibrfvn9V1OIwicIdeeJcXo7tLAsr1KicnmRPwqNEICMyN4fvBV93TA/640?wx_fmt=png&from=appmsg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- 近期，数家交换机/路由器芯片供应商宣布推出支持全调度Fabric或AI Fabric的芯片。这种全调度网络实际上已经应用于许多模块化机箱设计中十多年，其中包括Juniper的PTX系列路由器，它们采用了虚拟出口队列（VOQ）网络。  
- 在VOQ架构中，数据包仅在入口叶子交换机中进行一次缓冲，存放在与最终出口叶子交换机/WAN端口/输出队列相对应的队列中。这些队列在入口交换机中被称为虚拟输出队列（Virtual Output Queues, VOQs）。因此，每个入口叶子交换机为整个系统中的每个输出队列提供缓冲空间。该缓冲区的大小通常足以容纳每个VOQ在40-70微秒内遇到拥塞时的数据包。当VOQ的数据量较少时，它保留在片上缓冲区中；当队列开始增长时，数据会转移到外部存储器中的深度缓冲区。  
- 当入口叶子交换机上的某个VOQ累积了多个数据包后，它会向出口交换机发送请求，要求在网络中传输这些数据包。这些请求通过网络传送到出口叶子交换机。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/Bo7W9DCwIt1M2SRyFhlcNxDf3SVSMRZXCGbA5e42iaz3MqZcySpgtzOqRHzBFUHeQjpJ4vCm8SXxlxcQpPJtgzQ/640?wx_fmt=png&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=wxpic)
- 来源：https://mp.weixin.qq.com/s/CJCm7nqACSjJWGHHd7cMFA
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)  
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)
