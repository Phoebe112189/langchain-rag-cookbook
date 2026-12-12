---
eid: d8e37226bcd401fa4d547ed5507bd2b31023dd30
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
AI芯片架构发展的黄金十年
=============


以下文章来源于智能计算芯世界 ，作者浩仔

[

![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM4ONlceHMYss7hGyk8VbObFSZv6HkSrboyxiaL4ygDCtfg/0)

**智能计算芯世界** .

聚焦人工智能、芯片设计、异构计算、高性能计算等领域专业知识分享。

](#)


提醒：已领读者请忽略！

数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。

之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。

——以下正文——

本文来自“ZOMI”，内容参考自“[AI芯片基础：计算架构的黄金十年](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247529243&idx=1&sn=9f644ac57ece7ab911dfbf2dca4950a5&scene=21#wechat_redirect)”，从更远的视角来看看计算机架构发展的黄金 10 年，主要将围绕异构计算和超异构来展开。AI 的发展与芯片算力的提升密不可分，可以大致分为三个阶段：

第一阶段：芯片算力不足，神经网络没有被受到重视

在早期，受限于芯片算力，复杂的神经网络模型难以实现。这一时期的 AI 主要依赖于专家系统、决策树等传统方法。神经网络虽然在理论上已经被提出，但由于计算资源的匮乏，难以训练出有效的模型，因此没有受到广泛重视。

第二阶段：CPU 算力大幅提升，但仍然无法满足神经网络增长需求

随着摩尔定律的推进，CPU 性能不断提升。这为神经网络的发展提供了一定的计算基础。研究者们开始尝试更大规模的神经网络，并在一些领域取得了突破。但是，神经网络对算力的需求呈指数级增长，单纯依靠 CPU 的性能提升已经难以满足日益复杂的模型训练需求。

第三阶段：GPU 和 AI 芯片新架构推动 AI 快速落地

为了解决算力瓶颈，研究者们开始将目光转向了其他计算架构。与 CPU 相比，GPU 在矩阵运算等方面有着显著的优势，能够大幅加速神经网络训练。与此同时，一些专门针对 AI 加速的芯片架构也开始涌现，如 TPU、NPU 等。这些芯片在算力、功耗等方面进一步优化，为 AI 的落地应用扫清了障碍。

除了芯片算力外，算法的进步、数据的积累也是 AI 发展的重要推动力。在算力瓶颈得到缓解后，一些重要的神经网络结构如 CNN、RNN、Transformer 等被相继提出，并在图像、语音、自然语言处理等领域取得了突破性进展。海量的数据为模型训练提供了丰富的素材，使得神经网络能够学习到更加鲁棒和泛化的特征表示。


更多内容请参考报告“[AI芯片基础关键参数（详解版）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247536270&idx=1&sn=f8154c2ff4b89e3cab1b45416d81ecb0&scene=21#wechat_redirect)、[AI芯片基础：计算架构的黄金十年](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247529243&idx=1&sn=9f644ac57ece7ab911dfbf2dca4950a5&scene=21#wechat_redirect)、[AI芯片基础：计算时延（Latency）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247529097&idx=1&sn=0b9681b00d15e5cf29469f173c542e63&scene=21#wechat_redirect)、[AI芯片基础：AI专用处理器（NPU/TPU）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247528854&idx=1&sn=ce714195224085391cab4d986bab7e9f&scene=21#wechat_redirect)、[AI芯片基础：通用处理器（CPU）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247528853&idx=1&sn=976d323e68f4a212bc30575be9bf800f&scene=21#wechat_redirect)、[AI芯片基础知识（2025）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247525814&idx=1&sn=68495c89d40b4c153b2bc8ee813617c6&scene=21#wechat_redirect)”，获取更多内容......

**相关文章：**

*   [SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650752851&idx=1&sn=2c74c4fe210f17d6e43b93e727da7221&scene=21#wechat_redirect)

*   [存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751595&idx=1&sn=74af7f297c71ebca43244f1d9121fa40&scene=21#wechat_redirect)

*   [服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751588&idx=1&sn=e1339235d6340498f2de6ee1110232f3&scene=21#wechat_redirect)

*   [深入浅出磁盘RAID关键技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754788&idx=1&sn=781ae8da864d2d5207f491b4f5ee201e&scene=21#wechat_redirect)

*   [网络技术基础知识全解（精编版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650760491&idx=1&sn=e9624ad8c6ee2411953729c72553deee&scene=21#wechat_redirect)


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
