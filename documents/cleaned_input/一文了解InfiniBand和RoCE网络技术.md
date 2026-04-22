---
eid: b6b464a90b6625b65fc81c582c71e035bb9e5c37
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
一文了解InfiniBand和RoCE网络技术


​


设计InfiniBand的目的主要是用于企业数据中心，大型的或超大型的数据中心，为了实现高的可靠性、可用性、可扩展性和高的性能。并且InfiniBand可以在相对短的距离内提供高带宽、低延迟的传输，而且在单个或多个互联网络中支持冗余的I/O通道，因此能保持数据中心在局部故障时仍能运转。

越来越多的超算中心开始大量采用InfiniBand技术，尤其是在对传输性能要求非常高的数据中心中，应用非常广泛。

更多关于InfiniBand和RoCE技术，请参考“[英伟达Quantum-2 Infiniband技术A&Q](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741365&idx=1&sn=424bafbc4f4f47be771f1a048a1061ef&chksm=83e8dc14b49f55020f9a3a47416f17262c6a2eabb09388fd2e92e5863a397a87e886c6c1e334&scene=21#wechat_redirect)”、“[GPU集群组网：NVLink、InfiniBand、ROCE、DDC技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745618&idx=1&sn=0a15a18f88e490df26c6c3b2a02335dc&chksm=83e8ed73b49f64656e6cf08fd4ee16ef6c86209f3fd63fcbf5ccc27869d96ffb77507f2cfd18&scene=21#wechat_redirect)”、“[InfiniBand高性能网络设计概述](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738979&idx=1&sn=9b6487854b850d365c7d46b15877dd91&chksm=83e8d742b49f5e54160b8e12e3a23448c650b30e8b6b4f4f6c317a515a2c087fef4bcebd6316&scene=21#wechat_redirect)”、“[关于InfiniBand和RDMA网络配置实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736160&idx=1&sn=855d05ac0d0040534284052cf2de9bcc&chksm=83e8c041b49f49577a00ebea361c03560a169a7d88c9586f2dcc0c597a165f0287ba23d3291a&scene=21#wechat_redirect)”、“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)”、“[收藏：InfiniBand与Omni-Path架构浅析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731960&idx=1&sn=9a75b2328528bbecd7a9c3f459029c6c&chksm=83e933d9b49ebacf8861739c32368b2ee45c9b2aff6403c7063f409dbad5a25297f60549633e&scene=21#wechat_redirect)”、“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731947&idx=1&sn=4e0c4922af0db5cfe63bf8105bfd5af9&chksm=83e933cab49ebadc0f7ba208ec11860d52c5f439c2f32b9d218cf835bbf7076c3793342d38c0&scene=21#wechat_redirect)”、“[如何配置InfiniBand和RDMA网络？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731432&idx=1&sn=05fdd08eaa163a2ea4fa6c28ad701db4&chksm=83e935c9b49ebcdfbc99290dfc6b641919dd3c94e2f168e1ea30e296d89c6a49f094b5fff0e6&scene=21#wechat_redirect)”、“[InfiniBand网络设计和研究（电子书更新）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728949&idx=1&sn=72bd3aa4533ae9b43da4b1af190fa16b&chksm=83e92f94b49ea6827d2f40067a60231d22274b842cbb1fc8f0bdd665fc3980c96d0234344cbf&scene=21#wechat_redirect)”、“[干货：InfiniBand技术究竟是何方神圣？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721437&idx=1&sn=0c85381e6961622880edcff43d585dfb&chksm=83e90afcb49e83ea2ebdabd4e1593fc3ba3a4f58772b4acccc33d559199711e486d79b3eb15b&scene=21#wechat_redirect)”等等。

“[RoCE、IB和TCP等网络知识及差异对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745233&idx=1&sn=1e697dc99fea5f9f77dd180582b870bb&chksm=83e8eff0b49f66e620f2a3c04b7ea98cc2d617ad8e5cc9a0afb3a9ce739e873a22cbf2ac8489&scene=21#wechat_redirect)”、“[关于RoCE技术3种实现及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739283&idx=1&sn=87f60ccd3d7a34ab37e13967a04d6c93&chksm=83e8d432b49f5d244517fa862e546c6b51e66c121f153603ed81585d69e21db114a63dfaca83&scene=21#wechat_redirect)”、“[高性能计算：RoCE技术分析及应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736522&idx=1&sn=27986044f31655a68b05d390fc74b720&chksm=83e8c1ebb49f48fd4e550e3f86b8e497d33964edc830ba47d05e3b6262a97bbb2170edbfdec8&scene=21#wechat_redirect)”、“[高性能计算：RoCE v2 vs. InfiniBand网络该怎么选？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735777&idx=1&sn=8e9b3cc436b2a684fdeb3bfde72aed37&chksm=83e8c2c0b49f4bd65e00543b10c0481b4b7aca432c25609c90ab470d6713800dc625c427ed36&scene=21#wechat_redirect)”、“[RoCE技术在HPC中的应用分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735695&idx=1&sn=daa10e04b3798b61e973cea51cf8d56b&chksm=83e8c22eb49f4b3826ff0030a3c38c63a69c1af5a1d8432e42f11ecf0a3c61e0c240ff582f18&scene=21#wechat_redirect)”、“[面向数据中心无损网络技术（IP、RDMA、IB、RoCE、AI Fabric）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731480&idx=1&sn=46729db7e616c784dc38c4e56313f77e&chksm=83e935b9b49ebcafefb303c275328b33a03d734f70d19f6074b9bd688e18c606f88f93f49889&scene=21#wechat_redirect)”等等。


来源：鲜枣课堂

**算力篇：**

*   [算力竞赛，开启AI芯片、光模块和光芯片需求](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515342&idx=1&sn=3574e8d9413cddd10b734c7dceaae241&chksm=faa244c4cdd5cdd2e5087ff7414554c3e13f5081bacf095ec9708950eddab0f4eb4b93058526&scene=21#wechat_redirect)

*   [AI算力租赁行业深度研究（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515103&idx=2&sn=80b0ec94ee0ef23b2b88c2b001c97fbb&chksm=faa243d5cdd5cac3667c4cc5cfa0d66dd44ce8c3915360691620f4cf3ef447bfaa9ba87ef4e2&scene=21#wechat_redirect)

*   [大模型算力：AI服务器行业（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514433&idx=1&sn=59c8e986d1d365ca8a35523fd5d861f9&chksm=faa2414bcdd5c85d5617d0a95ccf043ff41e5693fc87374092adff807f4299049f12fcb51706&scene=21#wechat_redirect)

*   [计算设备算力报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514099&idx=1&sn=183e51944ecae12bd5d817faf62b963b&chksm=faa24ff9cdd5c6ef533f416a9ccc59fada36b3cbdf98d23f234d5c3a87eae0f1ef7812b9a204&scene=21#wechat_redirect)

*   [UCIe封装与异构算力集成](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514055&idx=1&sn=62e6db55259bad9d1589e87cee3de47e&chksm=faa24fcdcdd5c6db1a2df496fa1f70a6a45de51ebb6ba909974d07c21c0e372a848e212aca2e&scene=21#wechat_redirect)

*   [算力技术未来发展路径概述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513900&idx=1&sn=587cad1b0cdc562720ff27aee302c7f8&chksm=faa24f26cdd5c630a1a01cf9e39efcf3e77e3cc9e35ffb8b6bc44a9032561d0099dc5135fd5c&scene=21#wechat_redirect)

*   [AI算力研究框架：时势造英雄，谋定而后动（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513616&idx=1&sn=d461a47d0c89267e60019facaad7f6b6&chksm=faa24e1acdd5c70c427aa93bf587707b84d08c05357157a93d11f18d9d43bfb82356afeb787e&scene=21#wechat_redirect)

*   [算力网络：在网计算（NACA）技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513467&idx=1&sn=592240970ec981bf59bfe3be985bace3&chksm=faa24d71cdd5c467a16e580aac0af20da98eaca6a3459f8b4c2b02d67bcd4bfdf892d9245793&scene=21#wechat_redirect)

*   [一文理解“高广深”先进算力网络](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512441&idx=1&sn=0ddebd208b46cf1250768e4f52541efc&chksm=faa24973cdd5c065aff5051e89d6768284a86c5d729be65ae6ac15e1422a4aa23de5e3b6a280&scene=21#wechat_redirect)

*   [联邦学习算力加速方案（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512385&idx=1&sn=8263f19cb0f4e328a115ba63a8bae0cc&chksm=faa2494bcdd5c05db42597e719bf06735ae22313ef27b07585ecaeaf2e46440621c9a5674d68&scene=21#wechat_redirect)

*   [中国AI服务器算力市场规模及空间测算（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512125&idx=1&sn=1482ec536081d2eda99ca7eae16407a7&chksm=faa24837cdd5c121059e6a4391d95a2f75f29ce9c37887f26a0b3f68d88d1b62412a09bede79&scene=21#wechat_redirect)

*   [多样性算力：新一代超异构计算架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511731&idx=1&sn=40fee5f1c9db10a9011ada8e66601ac0&chksm=faa256b9cdd5dfaf6dc39114bcd77722b55f5edd9f42ae01514e9cb5f6b633d6b59c6dc5a182&scene=21#wechat_redirect)

*   [大模型AI算力剧增，谁来扛国产GPU大旗？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511141&idx=1&sn=e5351c4da119b22bfae4f71684fe6006&chksm=faa2546fcdd5dd7964b2c7b29651561e98eed90c457690087c61cfdfebade5c5ff3d1bafb526&scene=21#wechat_redirect)

*   [超级芯片GH200发布，AI算力是H100两倍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510974&idx=1&sn=f222d48341ff892c7f5bafc87891e81c&chksm=faa253b4cdd5daa23d8f4dc915e5e7624f89cb9b260bf5d8fb7e837b8c1bd054de2a4a638df6&scene=21#wechat_redirect)

*   [中国绿色算力发展研究报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510688&idx=1&sn=f056b5e9c75d27aa7964dad2d69eef21&chksm=faa252aacdd5dbbca8728af434633c6660f16e19f59e776d48df5f4e98273bab0f4e8181a3b1&scene=21#wechat_redirect)

*   [详解：算力网络基础知识（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510656&idx=1&sn=05402646b35951c7dff469bdde8037f4&chksm=faa2528acdd5db9c5c74624fd10fd677ffa5f361958cf7bfac71cc45597e1de9ecb51913e1ac&scene=21#wechat_redirect)

*   [AIGC算力全景与趋势报告（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510478&idx=1&sn=ae7557980eef690d4fb361f5ca6e3621&chksm=faa251c4cdd5d8d2aab04329842968689164a07ff4cad851b5413db50b09bef50489043a4c99&scene=21#wechat_redirect)

*   [AI科普报告（2023）：算法、算力、数据和应用](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509528&idx=1&sn=ae3b97916008886e923dcf2d18dbd114&chksm=faa25e12cdd5d704839b2e6c6f23d5bcc35e062b603da04568e6525fe4457b2f52031d3fd359&scene=21#wechat_redirect)

*   [国内外AI芯片、算力综合对比](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509458&idx=1&sn=48a7c63eda411253f0f0682a8d6a0b6f&chksm=faa25dd8cdd5d4ceaa1a068e2cc74549f6fbb9c44ab99e40c58d5292ff63545719af497e3914&scene=21#wechat_redirect)

*   [华为算力编年史（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509448&idx=1&sn=fda4e35dea46150f4a8257718e390c1a&chksm=faa25dc2cdd5d4d430a557b5f46fe2b95dd175354ab640998959d8dea37922403f59fdbdf828&scene=21#wechat_redirect)

*   [AI算力研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509385&idx=1&sn=22ed54b57074757a11538bbe112dc29e&chksm=faa25d83cdd5d495464596116ab37230a5aa1c8d387577037b4254d38e3cce31eb305d2bbc8b&scene=21#wechat_redirect)

*   [大模型训练，英伟达Turing、Ampere和Hopper算力分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508159&idx=1&sn=22d1f54197c3f7239a75a514d5f2d6a7&chksm=faa258b5cdd5d1a342ec69a1f7a651241b7bd0ccd7e177bc2e30ef988ec38d2cdc479edb93be&scene=21#wechat_redirect)

*   [AI大语言模型原理、演进及算力测算](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508158&idx=1&sn=560b50436efd9a197b0ff7ce78c64b8f&chksm=faa258b4cdd5d1a2b48bdd5044446f5b599ad1ac0fed6240d3d213b4ca0555db676210a4515d&scene=21#wechat_redirect)

*   [大算力模型，HBM、Chiplet和CPO等技术打破技术瓶颈](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507557&idx=1&sn=b4b69bea6ab5b1379484e0416b682f21&chksm=faa2266fcdd5af79d60e95fc699ad1728fd975d2c39f1318bc78e6a823e972fc76d9522d8c62&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)


更新提醒：“[**存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”和“[**服务器基础知识全解(终极版)**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&chksm=83e8d3d1b49f5ac70927726b4c2e0f63a16204ec74ba056669b2425e02fea83793ffd10ca6d8&scene=21#wechat_redirect)”已经更新发布，还没有获取的读者，请在点击“原文链接”在微店留言获取（PDF阅读版本）。


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
