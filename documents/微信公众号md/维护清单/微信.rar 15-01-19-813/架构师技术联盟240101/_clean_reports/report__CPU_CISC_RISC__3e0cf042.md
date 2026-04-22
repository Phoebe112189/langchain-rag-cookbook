# 删除报告：CPU处理器CISC和RISC指令架构分析.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/CPU处理器CISC和RISC指令架构分析.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__CPU_CISC_RISC__3e0cf042.md

## 统计
- 原始行数: 163
- 正则后行数: 94
- 最终行数: 94
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZBc0ibAan5AlsPdO2hyf7Hicz2XslZGtBkhMEqoAKb4pgyyvJpjE2Wd3YPAqy3PUpY6MeD63UDS7XNQ/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRUWocGIhkqWyNVjKNtkb1Mg2ynggEuUoRiaFZA1HbDyNibicKl1QMD7KUOPh9Dol3XRReiaXenWChK9Q/640?wx_fmt=png&from=appmsg&wxfrom=13&tp=wxpic)
- **![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=13&wx_lazy=1&tp=wxpic)**
- **下载提醒：**《**人工智能芯片技术深度分析**》采用图文并茂，深入浅出，内容包括**人工智能芯片概述**、**人工智能芯片关键技术**、**GPU芯片技术分析**、**FPGA芯片技术分析**、**ASIC芯片技术分析**、**类脑芯片分析**、**人工智能芯片专利分析**、**人工智能芯片全球市场分析**、**人工智能芯片在国内发展情况**等7个章节。
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**，后续所有更新均免费发放（**目前44本资料**）。
- **知识全解系列**
- **存储系统基础知识全解（PDF）**
- **存储系统基础知识全解（PPT版）**
- **服务器基础知识全解(终极版)**
- **SSD闪存技术基础知识全解**
- （持续更新中...）
- 数据中心网络知识全解（PPT）
- 人工智能基础知识全解（含实践）
- CPU基础知识全解（PPT）
- GPU基础知识全解（PPT）
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前44本资料**）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**44本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**259**元(原总价**499**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZBc0ibAan5AlsPdO2hyf7Hicz2XslZGtBkhMEqoAKb4pgyyvJpjE2Wd3YPAqy3PUpY6MeD63UDS7XNQ/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRUWocGIhkqWyNVjKNtkb1Mg2ynggEuUoRiaFZA1HbDyNibicKl1QMD7KUOPh9Dol3XRReiaXenWChK9Q/640?wx_fmt=png&from=appmsg&wxfrom=13&tp=wxpic)
- **![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=13&wx_lazy=1&tp=wxpic)**
- **下载提醒：**《**人工智能芯片技术深度分析**》采用图文并茂，深入浅出，内容包括**人工智能芯片概述**、**人工智能芯片关键技术**、**GPU芯片技术分析**、**FPGA芯片技术分析**、**ASIC芯片技术分析**、**类脑芯片分析**、**人工智能芯片专利分析**、**人工智能芯片全球市场分析**、**人工智能芯片在国内发展情况**等7个章节。
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**，后续所有更新均免费发放（**目前44本资料**）。
- **知识全解系列**
- **存储系统基础知识全解（PDF）**
- **存储系统基础知识全解（PPT版）**
- **服务器基础知识全解(终极版)**
- **SSD闪存技术基础知识全解**
- （持续更新中...）
- 数据中心网络知识全解（PPT）
- 人工智能基础知识全解（含实践）
- CPU基础知识全解（PPT）
- GPU基础知识全解（PPT）
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前44本资料**）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**44本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**259**元(原总价**499**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=other&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- [阅读原文](javascript:;)
