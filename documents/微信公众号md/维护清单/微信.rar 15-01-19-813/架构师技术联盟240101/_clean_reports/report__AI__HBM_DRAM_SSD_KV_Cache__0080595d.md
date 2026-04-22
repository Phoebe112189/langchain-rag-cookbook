# 删除报告：AI存储革命_HBM_DRAM和SSD实现KV_Cache持久化与多级缓存.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/AI存储革命_HBM_DRAM和SSD实现KV_Cache持久化与多级缓存.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__AI__HBM_DRAM_SSD_KV_Cache__0080595d.md

## 统计
- 原始行数: 121
- 正则后行数: 69
- 最终行数: 69
- 正则删除行数(估算): 25
- LLM二次删除行数: 0
- 最终删除行数(估算): 25
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M2hia078oficSIclybCKhQiacEaOjPNWS342E89wBC2SiaowfI0FKibibVGXA/0?wx_fmt=jpeg)
- 原创 唐海清 唐海清 [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5MYOIHqBiaDnRru0khnYQWN1rxuwCedVsbqpibBZhapgWtGOSVpoPWEbNA/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M42UXGVzE1jSjNpNltdibgHxveEFWLH3Hd6fhN0x7d3mewicMWFprDTPA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M4ibgb9FVg7XfjpfPdm6lADyaaf53rCpiccavDCEFex2ia9IgZf8v03rAA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M6LJRdeibCt21Kbia7TLa2woukGNa0pBGWGoSYuS3E4BZ9XC9qhVulw7Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5MZqG1soN7ybKHl9TWA5TbiaQ83YMNpz0wYkktA001yBHm798ShTABK9w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5MklzicDpoVBmeZHUY8icMniaKuibWTLMBf9OGuJUFGSYHsEzTtUN4eko9lw/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=29)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=30)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=31)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=32)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M2hia078oficSIclybCKhQiacEaOjPNWS342E89wBC2SiaowfI0FKibibVGXA/0?wx_fmt=jpeg)
- 原创 唐海清 唐海清 [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5MYOIHqBiaDnRru0khnYQWN1rxuwCedVsbqpibBZhapgWtGOSVpoPWEbNA/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M42UXGVzE1jSjNpNltdibgHxveEFWLH3Hd6fhN0x7d3mewicMWFprDTPA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M4ibgb9FVg7XfjpfPdm6lADyaaf53rCpiccavDCEFex2ia9IgZf8v03rAA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5M6LJRdeibCt21Kbia7TLa2woukGNa0pBGWGoSYuS3E4BZ9XC9qhVulw7Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5MZqG1soN7ybKHl9TWA5TbiaQ83YMNpz0wYkktA001yBHm798ShTABK9w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZASu4RRvKeoSHndicvIkYp5MklzicDpoVBmeZHUY8icMniaKuibWTLMBf9OGuJUFGSYHsEzTtUN4eko9lw/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=29)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=30)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=31)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=32)
- [阅读原文](javascript:;)
