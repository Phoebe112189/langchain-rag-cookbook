---
eid: b1685917be0251d0e151c31802e26d58ccc61f97
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: []
---
DeepSeek完全实用手册（120页）


本文来自“**DeepSeek完全实用手册（120页）**”，DeepSeek共研发开源十余款模型，目前最受关注的有V3对话模型和R1推理模型，分别于2024年12月26日和2025年1月20日先后发布。从反映关注度的微信指数上可以看出，两次模型发布都造成了后续DeepSeek关注度的飙升，12月28日DeepSeek指数达到约6000万，1月31日达9.8亿。

V3：是采用混合专家架构（MoE）的高性能对话模型，支持多任务处理并在代码生成、数学推理等场景表现优异。

R1：是基于强化学习训练的推理模型，专注于代码生成和复杂数学问题解决，推理能力通过蒸馏技术可迁移至小型模型。

从模型训练看，DeepSeek-V3 在2048 块H800 GPU 训练3.7天，换算成单块GPU共278.8万小时，以H800每小时2美元成本计算，最后一轮训练硬件成本仅约558 万美元；Meta同规格的Llama 3.1模型约花费9240万美元，相比高出16倍。

从模型推理看，以官方API接入价格为例，对话模型DeepSeek V3价格约为OpenAI GPT-4o价格的十分之一；推理模型DeepSeek R1价格约为OpenAI o1价格的二十分之一。

**相关阅读**（附下载）**：**

*   [DeepSeek模型优势：算力、成本角度解读](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527722&idx=1&sn=b2af32accf60963c4a1ec17e57cef2b5&scene=21#wechat_redirect)

*   [浙江大学：DeepSeek智能时代的全面到来和人机协作的新常态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527721&idx=1&sn=6566a441c0426babd42180a0d42b5440&scene=21#wechat_redirect)

*   [周鸿祎：DeepSeek给我们带来的创业机会](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527719&idx=1&sn=8b7bf7397e1f13d6eccedb2083887f8b&scene=21#wechat_redirect)

*   [清华大学：AIGC理论与实践（2025）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527522&idx=1&sn=a0e832d958ce9b6b8580495ca839135e&scene=21#wechat_redirect)

*   [湖南大学：我们该如何看待DeepSeek？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527513&idx=1&sn=16eb37f8f6bc8a49b004ecacc2ed2740&scene=21#wechat_redirect)

*   [北京大学：DeepSeek提示词工程和落地场景（研讨版）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527397&idx=1&sn=a9dda4b2ac3200d3fb6602f9fefcfd10&scene=21#wechat_redirect)

*   [北京大学：DeepSeek与AIGC应用（研讨版）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527352&idx=1&sn=395135d55ee1e9d87946b7208d14164c&scene=21#wechat_redirect)

*   [DeepSeek：全球AI影响（应用）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527283&idx=1&sn=353c311b2af725b622174b5e8ede4cbc&scene=21#wechat_redirect)

*   [清华大学：DeepSeek与AI幻觉](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527231&idx=1&sn=ffd5170158fd7a1172a04eabd8592c03&scene=21#wechat_redirect)

*   [腾讯技术：DeepSeek核心技术大解密](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527194&idx=1&sn=50e55717a09fdaf7d3f39eb4d475358d&scene=21#wechat_redirect)

*   [清华大学：DeepSeek五部曲（研报合集）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526875&idx=1&sn=bebb52b2178dfe25cd2c8c17ff6d2f7e&scene=21#wechat_redirect)

*   [清华大学：DeepSeek与DeepResearch齐发力，让科研像聊天一样简单](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526876&idx=1&sn=ace5b062e1b74d9d2dfee97e9ef9ea0f&scene=21#wechat_redirect)

*   [DeepSeek人工智能：大模型概念、技术与应用实践（2025）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526653&idx=1&sn=c0d2a65986e2846923e3667211605ac8&scene=21#wechat_redirect)

*   [DeepSeek蓝皮书：从入门到进阶完整指南](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526647&idx=1&sn=521d3d4940e881c3c4a366c069766d11&scene=21#wechat_redirect)

*   [清华大学：普通人如何抓住DeepSeek红利](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526434&idx=1&sn=98c542a59a3b872c4ae01f7f1848b2f5&scene=21#wechat_redirect)

*   [天津大学：深度解读DeepSeek原理与效应](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526322&idx=1&sn=3054f67b065991d21ff54edc045bf426&scene=21#wechat_redirect)

*   [清华大学：DeepSeek如何赋能职场应用](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526258&idx=1&sn=95544968a0ce7dc46b5b4e81588572f8&scene=21#wechat_redirect)

*   [DeepSeek爆火详细报告（157份打包）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526152&idx=1&sn=5eddce6ce3b50f8881c6e3b678851af0&scene=21#wechat_redirect)


未完待续，请参考完整版报告“**DeepSeek完全实用手册（120页）**”，“北京大学：DeepSeek与AIGC应用（研讨版）**”，“北京大学：DeepSeek提示词工程和落地场景（研讨版）”，获取更多内容......**

**相关文章：**

*   [SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650752851&idx=1&sn=2c74c4fe210f17d6e43b93e727da7221&scene=21#wechat_redirect)

*   [存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751595&idx=1&sn=74af7f297c71ebca43244f1d9121fa40&scene=21#wechat_redirect)

*   [服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751588&idx=1&sn=e1339235d6340498f2de6ee1110232f3&scene=21#wechat_redirect)

*   [深入浅出磁盘RAID关键技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754788&idx=1&sn=781ae8da864d2d5207f491b4f5ee201e&scene=21#wechat_redirect)


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续微店原创资料所有更新均免费发放（**目前44本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
