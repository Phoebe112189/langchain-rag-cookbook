# 删除报告：AI光通信_Scale_up_Scale_out_Scale_across技术实践分析.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/AI光通信_Scale_up_Scale_out_Scale_across技术实践分析.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__AI__Scale_up_Scale_out_Scale_across__59990c7b.md

## 统计
- 原始行数: 97
- 正则后行数: 45
- 最终行数: 45
- 正则删除行数(估算): 25
- LLM二次删除行数: 0
- 最终删除行数(估算): 25
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZAibfVgybAtl9lo22Peo7AvkBfruz6iaVH9DdtOHE2s6bmzVflkZDutByfFiaqyicXztUf2HaT9JHbuyw/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBYT8gCb1Lto9gDrCnlfibJK0grY4kknWs6TBdkKibcEQicj4VUOZYExClQ/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- Scale-up 面临的问题在于两个方面：  
- 2、带宽、速率与传输距离的矛盾。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBBs7yAUFiaXgbNHzt47t38My7SsN9Ij7Tnl1yUAlJthPJTKbMqIhUc3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibB8cl3MUbqgiaJbfEOdIicbRMeSkaPYj8T03TMvPGBGkLysN6ibKBQtfTZA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBia9ZW2W7WGPT9sFIsktoD5AzdlRaicgZy6wjxhSEO9fxCv74VNY0HHVA/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=29)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=30)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=31)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=32)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZAibfVgybAtl9lo22Peo7AvkBfruz6iaVH9DdtOHE2s6bmzVflkZDutByfFiaqyicXztUf2HaT9JHbuyw/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBYT8gCb1Lto9gDrCnlfibJK0grY4kknWs6TBdkKibcEQicj4VUOZYExClQ/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- Scale-up 面临的问题在于两个方面：  
- 2、带宽、速率与传输距离的矛盾。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBBs7yAUFiaXgbNHzt47t38My7SsN9Ij7Tnl1yUAlJthPJTKbMqIhUc3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibB8cl3MUbqgiaJbfEOdIicbRMeSkaPYj8T03TMvPGBGkLysN6ibKBQtfTZA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBia9ZW2W7WGPT9sFIsktoD5AzdlRaicgZy6wjxhSEO9fxCv74VNY0HHVA/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=29)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=30)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=31)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=32)
- [阅读原文](javascript:;)
