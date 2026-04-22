# 删除报告：揭秘DeepSeek内幕_清华教授剖析AI模型技术原理.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/揭秘DeepSeek内幕_清华教授剖析AI模型技术原理.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__DeepSeek___AI__a0d6cf67.md

## 统计
- 原始行数: 214
- 正则后行数: 150
- 最终行数: 150
- 正则删除行数(估算): 32
- LLM二次删除行数: 0
- 最终删除行数(估算): 32
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZA9DyibmcYSjRYTicw552y0wVTxQykgep3mLZAFUMicAgTQ2qPo7oHG66NtKJRD7vv34XLHO1rM64SiaA/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZA9DyibmcYSjRYTicw552y0wVgtibR0vuIdYxSaRiaPTU8s2VfwDvGS3BASrHgttL92pevdPbN22lbvRg/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- **提醒：**请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取更新**（发送更新打包链接），后续所有更新均免费发放（**目前44本资料**）。  
- （持续更新中...）
- 更多DeepSeek技术内容，参考“[**DeepSeek爆火详细报告（48份打包下载）**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526152&idx=1&sn=5eddce6ce3b50f8881c6e3b678851af0&scene=21#wechat_redirect)”。从 ChatGPT 到各种新兴的 AI 模型，每一次技术突破都能引发广泛的关注和讨论——而最近 AI 界的“新宠”，无疑是 DeepSeek。在本文中，清华大学长聘副教授将深入剖析 DeepSeek R1 背后的大规模强化学习技术及其基本原理，并进一步展望大模型技术未来的发展方向。
- ![28af077c14a4b5c02ddbd15bfef3b231.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYW7JIfupGfr866bUscVicLwJE1EDU4vVfJDjcBDJVoFnYWOzrx8s4dpyw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![b3f602a28834b00bb8f41d99f70f6bcf.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYW1Snf5u6HreucIshAWMIGL8DMEoUJicdlrl6A5qn638LaXZVHyfU4tVw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![53d76687cc8f247545069bbe196a0582.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYWMh24VBXjskjlBGtBBsk7gcGE6W2nKia7yH0EIw90XJoGwH3iaBQpiaJiaA/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![4e9a3ecd24f6fd0ae833d50e9cf313ac.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYW1iaia9k7c7yib8XyETBrQqERVhugPVmgiaTurLN7PbMVExsqwqwE6rFp6Q/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![15eecd8cc5ab02247a3f74837511b1dd.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYWoIFsIPibdGj89CfwHtZherO1LCheFo0WWIdAbKJxIHCciaggHqibmGctA/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![ebe9d6ab8a1fe60657e1cc89103ea7bb.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYWic8Zia9LH8zIXL2DPHR0bCbJMwRv9cgH87aL9kxuR4OQ7BNr3w4xWKNg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- 作者：刘知远，清华大学长聘副教授，面壁智能首席科学家
- **相关文章：**
- *   [SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650752851&idx=1&sn=2c74c4fe210f17d6e43b93e727da7221&scene=21#wechat_redirect)  
- *   [存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751595&idx=1&sn=74af7f297c71ebca43244f1d9121fa40&scene=21#wechat_redirect)  
- *   [服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751588&idx=1&sn=e1339235d6340498f2de6ee1110232f3&scene=21#wechat_redirect)
- *   [深入浅出磁盘RAID关键技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754788&idx=1&sn=781ae8da864d2d5207f491b4f5ee201e&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前44本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**44本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZA9DyibmcYSjRYTicw552y0wVTxQykgep3mLZAFUMicAgTQ2qPo7oHG66NtKJRD7vv34XLHO1rM64SiaA/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZA9DyibmcYSjRYTicw552y0wVgtibR0vuIdYxSaRiaPTU8s2VfwDvGS3BASrHgttL92pevdPbN22lbvRg/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- **提醒：**请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取更新**（发送更新打包链接），后续所有更新均免费发放（**目前44本资料**）。  
- （持续更新中...）
- 更多DeepSeek技术内容，参考“[**DeepSeek爆火详细报告（48份打包下载）**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247526152&idx=1&sn=5eddce6ce3b50f8881c6e3b678851af0&scene=21#wechat_redirect)”。从 ChatGPT 到各种新兴的 AI 模型，每一次技术突破都能引发广泛的关注和讨论——而最近 AI 界的“新宠”，无疑是 DeepSeek。在本文中，清华大学长聘副教授将深入剖析 DeepSeek R1 背后的大规模强化学习技术及其基本原理，并进一步展望大模型技术未来的发展方向。
- ![28af077c14a4b5c02ddbd15bfef3b231.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYW7JIfupGfr866bUscVicLwJE1EDU4vVfJDjcBDJVoFnYWOzrx8s4dpyw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![b3f602a28834b00bb8f41d99f70f6bcf.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYW1Snf5u6HreucIshAWMIGL8DMEoUJicdlrl6A5qn638LaXZVHyfU4tVw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![53d76687cc8f247545069bbe196a0582.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYWMh24VBXjskjlBGtBBsk7gcGE6W2nKia7yH0EIw90XJoGwH3iaBQpiaJiaA/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![4e9a3ecd24f6fd0ae833d50e9cf313ac.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYW1iaia9k7c7yib8XyETBrQqERVhugPVmgiaTurLN7PbMVExsqwqwE6rFp6Q/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![15eecd8cc5ab02247a3f74837511b1dd.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYWoIFsIPibdGj89CfwHtZherO1LCheFo0WWIdAbKJxIHCciaggHqibmGctA/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![ebe9d6ab8a1fe60657e1cc89103ea7bb.png](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoR6BAhrnVy3vL8aTvdcylYWic8Zia9LH8zIXL2DPHR0bCbJMwRv9cgH87aL9kxuR4OQ7BNr3w4xWKNg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- 作者：刘知远，清华大学长聘副教授，面壁智能首席科学家
- **相关文章：**
- *   [SSD闪存技术基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650752851&idx=1&sn=2c74c4fe210f17d6e43b93e727da7221&scene=21#wechat_redirect)  
- *   [存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751595&idx=1&sn=74af7f297c71ebca43244f1d9121fa40&scene=21#wechat_redirect)  
- *   [服务器基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650751588&idx=1&sn=e1339235d6340498f2de6ee1110232f3&scene=21#wechat_redirect)
- *   [深入浅出磁盘RAID关键技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650754788&idx=1&sn=781ae8da864d2d5207f491b4f5ee201e&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前44本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**44本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)
