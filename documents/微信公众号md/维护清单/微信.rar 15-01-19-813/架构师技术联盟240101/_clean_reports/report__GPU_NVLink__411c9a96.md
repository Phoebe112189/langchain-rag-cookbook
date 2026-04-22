# 删除报告：GPU详解之NVLink基础与结构.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/GPU详解之NVLink基础与结构.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__GPU_NVLink__411c9a96.md

## 统计
- 原始行数: 138
- 正则后行数: 69
- 最终行数: 69
- 正则删除行数(估算): 34
- LLM二次删除行数: 0
- 最终删除行数(估算): 34
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3Ron8BGhIf3XhDBkqrdjQ7iaeDLnbxQQdibzEyZ1HE2v432GwAwvKozMjg/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RBicXXCrCJLvUfnY1AUTeicocfjNrjszsX701pUn4P4RXSAz4kq9LReXQ/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- 更多GPU技术请参考“《100+份AI芯片技术修炼合集》”，本文来自"GPU原理详解：NVLink基础与结构"，“GPU原理详解：Tensor Core原理”，“GPU原理详解：Tensor Core架构演进”，“GPU原理详解：Tensor Core深度剖析”，“GPU原理详解：分布式训练与NVLink发展”和“GPU原理详解：NVSwitch基础和原理”。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RtxiaLCoXRySnpJ3zLGLuz2ffSCf63RkanIU4xBvO3K9e4ogC2ER9w5w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RNUVJAcafsrZwrSNYkiaAnG5z2SFQrAfibMxCsQ7BhZvwFVpHSmc7mxSw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3R7xJbwibdKwibGtmrKkMUMibicZNM78qZONLj1rmjYOibUV03S80osicBgsNQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RaNnNkevXnaeLq2lfN2Ll3Bgwp1fLFnIBwUhdmicQ79CdJiakV9qVXNjA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3Ro0fWl7QzlIEjSd4ElRwo7jkasniaKyrts9tpV5S06OuuJCe8NdpFS5Q/640?wx_fmt=png&from=appmsg)
- 相关链接：
- [GPU详解：分布式训练与NVLink发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758797&idx=1&sn=d62cc4ba871947d471ffdf8ede382975&scene=21#wechat_redirect)
- [GPU详解：Tensor Core深度剖析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758781&idx=1&sn=8522388981342d65a6a3d31b0d1b1496&scene=21#wechat_redirect)
- [从Volta到Hopper：详解英伟达GPU芯片架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758680&idx=1&sn=95e324aa1d1a1974ae384ebae7b65333&scene=21#wechat_redirect)
- [AI芯片黄金十年：AI芯片的思考](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758758&idx=1&sn=1fc14dc543e8b018c642bdb8145cc15b&scene=21#wechat_redirect)
- [AI芯片基础：详谈AI异构专用处理器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758659&idx=1&sn=0c942078f75ed0794df6057a55b42ef1&scene=21#wechat_redirect)
- [AI芯片基础：计算时延（Latency）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758080&idx=1&sn=6c82b234e13f93408295751c235f007c&scene=21#wechat_redirect)
- [AI芯片基础：计算架构的黄金十年](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758166&idx=1&sn=1c60563bd201e2d5b38fd667c0a78068&scene=21#wechat_redirect)
- [AI计算体系：AI芯片指标](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758078&idx=1&sn=061dafc87e8876047d9a46555eb158b7&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前46本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**46本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**259**元(原总价**499**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)
- 修改于

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3Ron8BGhIf3XhDBkqrdjQ7iaeDLnbxQQdibzEyZ1HE2v432GwAwvKozMjg/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RBicXXCrCJLvUfnY1AUTeicocfjNrjszsX701pUn4P4RXSAz4kq9LReXQ/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- 更多GPU技术请参考“《100+份AI芯片技术修炼合集》”，本文来自"GPU原理详解：NVLink基础与结构"，“GPU原理详解：Tensor Core原理”，“GPU原理详解：Tensor Core架构演进”，“GPU原理详解：Tensor Core深度剖析”，“GPU原理详解：分布式训练与NVLink发展”和“GPU原理详解：NVSwitch基础和原理”。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RtxiaLCoXRySnpJ3zLGLuz2ffSCf63RkanIU4xBvO3K9e4ogC2ER9w5w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RNUVJAcafsrZwrSNYkiaAnG5z2SFQrAfibMxCsQ7BhZvwFVpHSmc7mxSw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3R7xJbwibdKwibGtmrKkMUMibicZNM78qZONLj1rmjYOibUV03S80osicBgsNQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3RaNnNkevXnaeLq2lfN2Ll3Bgwp1fLFnIBwUhdmicQ79CdJiakV9qVXNjA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZDB3P0OpE8qibYQKaLQ2Yq3Ro0fWl7QzlIEjSd4ElRwo7jkasniaKyrts9tpV5S06OuuJCe8NdpFS5Q/640?wx_fmt=png&from=appmsg)
- 相关链接：
- [GPU详解：分布式训练与NVLink发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758797&idx=1&sn=d62cc4ba871947d471ffdf8ede382975&scene=21#wechat_redirect)
- [GPU详解：Tensor Core深度剖析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758781&idx=1&sn=8522388981342d65a6a3d31b0d1b1496&scene=21#wechat_redirect)
- [从Volta到Hopper：详解英伟达GPU芯片架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758680&idx=1&sn=95e324aa1d1a1974ae384ebae7b65333&scene=21#wechat_redirect)
- [AI芯片黄金十年：AI芯片的思考](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758758&idx=1&sn=1fc14dc543e8b018c642bdb8145cc15b&scene=21#wechat_redirect)
- [AI芯片基础：详谈AI异构专用处理器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758659&idx=1&sn=0c942078f75ed0794df6057a55b42ef1&scene=21#wechat_redirect)
- [AI芯片基础：计算时延（Latency）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758080&idx=1&sn=6c82b234e13f93408295751c235f007c&scene=21#wechat_redirect)
- [AI芯片基础：计算架构的黄金十年](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758166&idx=1&sn=1c60563bd201e2d5b38fd667c0a78068&scene=21#wechat_redirect)
- [AI计算体系：AI芯片指标](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650758078&idx=1&sn=061dafc87e8876047d9a46555eb158b7&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前46本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**46本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**259**元(原总价**499**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)
- 修改于
