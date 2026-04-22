# 删除报告：昇腾NPU处理器硬件架构与关键技术.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/昇腾NPU处理器硬件架构与关键技术.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__NPU__6af55259.md

## 统计
- 原始行数: 153
- 正则后行数: 99
- 最终行数: 99
- 正则删除行数(估算): 33
- LLM二次删除行数: 0
- 最终删除行数(估算): 33
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDib5KAzS4ab7uvibUVbicEJf2vrsKWC1av1DftuDVjzAia3ibs0MevgoaH3h2MNtSicvPq4dgjJj7cXJkg/0?wx_fmt=jpeg)
- 凌泽宇 艾新 凌泽宇 艾新 [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxRhu4NlVhfZqzGcD0ubBIpyqhAcCL21B0ffSLRewxZtRHlibADcx9gMQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- 提醒：已领读者请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxIkCmrwjZV4ecy0vUPLVSibMnLiaje4letWcicqxIsJEibSSK0DDBhXuJoQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图1. Ascend架构图.
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxWtiajrgO357TxAF6qPjd95jPpfV5ib5EaH43sTjJ4JVe5dMXibnkPfibGg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图2. 标量计算单元.
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxA2e49I4Aof1CslKPMr4bCIyZYAEHUoT0fhFBvnLsXEjQpuK1iaViaZCw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图3. 向量计算.
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxRhu4NlVhfZqzGcD0ubBIpyqhAcCL21B0ffSLRewxZtRHlibADcx9gMQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图4. 立方体计算单元.
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxfkn3mIknpGBqNDbEE1ymBhK8ROqibkw1goABuRFa5I8sicqN9LK3yH2w/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图5. 昇腾内存架构.
- ### 
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxGlEiciblTVyGkwmlJQ6Cs7aOxjaE9licYrxa8FOgfg0yMTt9dhCz0yNFw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图6.通信队列控制数据同步.
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxQ6DTqSTicicXgEmfnMY8OMR0LRxCibBlUF6P9kzahhzYHCkCC42TE5MtA/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图7. Ascend C的SPMD范式.
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxojMt4kmfnjdM4NWicF4DrhjWgyiaxwNaGkq8DM5owY5fpiaibLZlR8ZjIw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图8. AI Core并行处理不同数据.
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&tp=webp&wxfrom=5&wx_lazy=1)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDib5KAzS4ab7uvibUVbicEJf2vrsKWC1av1DftuDVjzAia3ibs0MevgoaH3h2MNtSicvPq4dgjJj7cXJkg/0?wx_fmt=jpeg)
- 凌泽宇 艾新 凌泽宇 艾新 [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxRhu4NlVhfZqzGcD0ubBIpyqhAcCL21B0ffSLRewxZtRHlibADcx9gMQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp)
- 提醒：已领读者请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxIkCmrwjZV4ecy0vUPLVSibMnLiaje4letWcicqxIsJEibSSK0DDBhXuJoQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图1. Ascend架构图.
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxWtiajrgO357TxAF6qPjd95jPpfV5ib5EaH43sTjJ4JVe5dMXibnkPfibGg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图2. 标量计算单元.
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxA2e49I4Aof1CslKPMr4bCIyZYAEHUoT0fhFBvnLsXEjQpuK1iaViaZCw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图3. 向量计算.
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxRhu4NlVhfZqzGcD0ubBIpyqhAcCL21B0ffSLRewxZtRHlibADcx9gMQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图4. 立方体计算单元.
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxfkn3mIknpGBqNDbEE1ymBhK8ROqibkw1goABuRFa5I8sicqN9LK3yH2w/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图5. 昇腾内存架构.
- ### 
- ### 
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxGlEiciblTVyGkwmlJQ6Cs7aOxjaE9licYrxa8FOgfg0yMTt9dhCz0yNFw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图6.通信队列控制数据同步.
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxQ6DTqSTicicXgEmfnMY8OMR0LRxCibBlUF6P9kzahhzYHCkCC42TE5MtA/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图7. Ascend C的SPMD范式.
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/EnkrWJ8Or7YsCz7dEHibHIxsrqYCgwTWxojMt4kmfnjdM4NWicF4DrhjWgyiaxwNaGkq8DM5owY5fpiaibLZlR8ZjIw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)图8. AI Core并行处理不同数据.
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=other&tp=webp&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&tp=webp&wxfrom=5&wx_lazy=1)
- [阅读原文](javascript:;)
