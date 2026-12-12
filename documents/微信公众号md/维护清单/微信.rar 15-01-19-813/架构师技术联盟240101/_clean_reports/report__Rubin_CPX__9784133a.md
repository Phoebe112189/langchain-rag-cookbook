# 删除报告：英伟达_Rubin_CPX加速推理性能_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/英伟达_Rubin_CPX加速推理性能_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__Rubin_CPX__9784133a.md

## 统计
- 原始行数: 103
- 正则后行数: 46
- 最终行数: 46
- 正则删除行数(估算): 27
- LLM二次删除行数: 0
- 最终删除行数(估算): 27
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZAibfVgybAtl9lo22Peo7AvkcqmZTNibbbHflNL73MXd3zFta5MbcOVH9Hb0O1icOp7eLpamaib0oibgrg/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBusiaMk6sRIZVTvEzY8jFF2hKfp1EHoL2ibGnLmaeOVhDhdiamFvSYHAUw/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBBgL69123AvNOtibQcNfQdaowNpZvwqjKWYrpIWWtIo4otrfkQibMDhLg/640?wx_fmt=png&from=appmsg)
- 所以，在上下文处理阶段，“计算墙”的瓶颈限制高于“内存墙”，使用 GDDR  7 可以满足在此阶段访存需求。另外，HBM 相对于平面 DRAM 内存来说可谓“天价”，通过将上下文与生成阶段解耦，将无需密集内存访问的上下文阶段转移至 CPX，无需使用价格昂贵的 HBM 减小 TCO，从而最大化投资回报率。英伟达给出的商业模型是 每 1 亿美元硬件可创造约 50 亿美元 token 收入（长上下文高吞吐带来的 ROI）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBpIbAbQPiarolJETzkX5QmhADXPhPluq2GEkia1gzDcK5FLWgv7pGnic3g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBak9QJugtBB2usTnKicgR7XEkx7NnVMwjf79iaervzXCnN4zLvWQ4LLibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBD3aguPLDzL8tIWbTOicQNjLTBUdSXdA4pHG5Gyib1lXV8FopG6EMC1Ww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBMRtHNf58I60JkVOB2FocnPWxhBOuoy48WbfaYvyoyeWMoJicRj6j0pA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibB7zuLdw6XSVP8SmicBEyCweM7fbfSxPAmXsuUYpOicvDFGVLpX0rK8icoA/640?wx_fmt=png&from=appmsg)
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
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZAibfVgybAtl9lo22Peo7AvkcqmZTNibbbHflNL73MXd3zFta5MbcOVH9Hb0O1icOp7eLpamaib0oibgrg/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBusiaMk6sRIZVTvEzY8jFF2hKfp1EHoL2ibGnLmaeOVhDhdiamFvSYHAUw/640?wx_fmt=png&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBBgL69123AvNOtibQcNfQdaowNpZvwqjKWYrpIWWtIo4otrfkQibMDhLg/640?wx_fmt=png&from=appmsg)
- 所以，在上下文处理阶段，“计算墙”的瓶颈限制高于“内存墙”，使用 GDDR  7 可以满足在此阶段访存需求。另外，HBM 相对于平面 DRAM 内存来说可谓“天价”，通过将上下文与生成阶段解耦，将无需密集内存访问的上下文阶段转移至 CPX，无需使用价格昂贵的 HBM 减小 TCO，从而最大化投资回报率。英伟达给出的商业模型是 每 1 亿美元硬件可创造约 50 亿美元 token 收入（长上下文高吞吐带来的 ROI）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBpIbAbQPiarolJETzkX5QmhADXPhPluq2GEkia1gzDcK5FLWgv7pGnic3g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBak9QJugtBB2usTnKicgR7XEkx7NnVMwjf79iaervzXCnN4zLvWQ4LLibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBD3aguPLDzL8tIWbTOicQNjLTBUdSXdA4pHG5Gyib1lXV8FopG6EMC1Ww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibBMRtHNf58I60JkVOB2FocnPWxhBOuoy48WbfaYvyoyeWMoJicRj6j0pA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoRDic8ib0fUYLtwb7gkuDyeibB7zuLdw6XSVP8SmicBEyCweM7fbfSxPAmXsuUYpOicvDFGVLpX0rK8icoA/640?wx_fmt=png&from=appmsg)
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
