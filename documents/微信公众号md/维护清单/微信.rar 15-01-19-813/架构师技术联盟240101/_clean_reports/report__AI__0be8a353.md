# 删除报告：AI芯片研究现状及体系结构.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/AI芯片研究现状及体系结构.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__AI__0be8a353.md

## 统计
- 原始行数: 119
- 正则后行数: 65
- 最终行数: 65
- 正则删除行数(估算): 27
- LLM二次删除行数: 0
- 最终删除行数(估算): 27
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZBo5SAtNdSJVw7mL5iccy039CSeO5ZKZyRKq9DRnSdDQ0s5XudqUt6znFdrMicVRtapju7um0qwib3JQ/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjFFyW7T6TChmjoYHHSRawgJvMnqlryp4qkUE9ibcfwP1gxX9qICCibXMg/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 本文来自“《机器人核心技术实践合集》”和“《100+份AI芯片修炼合集》”，原文请参考“[AI芯片研究现状及体系结构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247536556&idx=1&sn=8d4781a53c955d2d9bb88e8f4d45b4e8&scene=21#wechat_redirect)”。
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- 为了应对不同场景的智能计算任务,AI芯片诞生了不同的分支,包括适用于各种大规模网络训练的大算力、高功耗通用 AI芯片和适用于特定应用、在边缘设备(如机器人)上进行智能计算的专用 AI芯片。基于人工智能的感知、定位与导航技术与众多机器人应用相关，这些技术通常具有高算力需求。因此,专用 AI芯片对机器人的智能化应用具有重要意义,学术界和工业界一直致力于高性能 AI芯片架构的设计。  
- 随着网络模型的不断增大，研究人员发现单纯依赖高性能硬件架构的设计已然无法满足最先进网络在专用 AI芯片上的高效部署,而新兴的软硬件结合加速技术为问题的解决带来了突破口，并得到广泛重视和大量研究。  
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjKRqwt7XowhgMViacwq47GU0s4VqicAyQp8BVyZKZKFwjETCiciaAbLTaxw/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=2)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjsR7PaCctRt0QzRHDz0tbrLgBDM7cOpWak2ORZ2IHHPdnDz6Qo37ibqA/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=3)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjMOUib5U4NFH6iaBy1AYVicsXzOTQwbgoVRe6vuCKHHfQyxPOhlfW6EbqA/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=4)
- Nakahara等人在 XilinxZCU102FPGA 平台上实现了轻量级 YOLOv2的基于流水线的体系结构,并采用了二值化CNN。该 设 计 实 现 了 40.81fps 的 目 标 检 测 速 度,比ARM Cortex A57快177.4倍,比 NVIDIA Pascal嵌入式 GPU 快27.5倍。上述研究建立于智能计算以乘累加(MAC)、多层嵌套循环为主导的运算模式,产生了大量具有高片上吞吐与峰值算力的先进加速器架构。  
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
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZBo5SAtNdSJVw7mL5iccy039CSeO5ZKZyRKq9DRnSdDQ0s5XudqUt6znFdrMicVRtapju7um0qwib3JQ/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjFFyW7T6TChmjoYHHSRawgJvMnqlryp4qkUE9ibcfwP1gxX9qICCibXMg/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=0)
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&randomid=u73x6ary&tp=webp#imgIndex=1)
- 本文来自“《机器人核心技术实践合集》”和“《100+份AI芯片修炼合集》”，原文请参考“[AI芯片研究现状及体系结构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247536556&idx=1&sn=8d4781a53c955d2d9bb88e8f4d45b4e8&scene=21#wechat_redirect)”。
- 提醒：更新下载，已领请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ——以下正文——
- 为了应对不同场景的智能计算任务,AI芯片诞生了不同的分支,包括适用于各种大规模网络训练的大算力、高功耗通用 AI芯片和适用于特定应用、在边缘设备(如机器人)上进行智能计算的专用 AI芯片。基于人工智能的感知、定位与导航技术与众多机器人应用相关，这些技术通常具有高算力需求。因此,专用 AI芯片对机器人的智能化应用具有重要意义,学术界和工业界一直致力于高性能 AI芯片架构的设计。  
- 随着网络模型的不断增大，研究人员发现单纯依赖高性能硬件架构的设计已然无法满足最先进网络在专用 AI芯片上的高效部署,而新兴的软硬件结合加速技术为问题的解决带来了突破口，并得到广泛重视和大量研究。  
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjKRqwt7XowhgMViacwq47GU0s4VqicAyQp8BVyZKZKFwjETCiciaAbLTaxw/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=2)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjsR7PaCctRt0QzRHDz0tbrLgBDM7cOpWak2ORZ2IHHPdnDz6Qo37ibqA/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=3)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoTH9QceuiaRNj5tKibIXPFqOjMOUib5U4NFH6iaBy1AYVicsXzOTQwbgoVRe6vuCKHHfQyxPOhlfW6EbqA/640?wx_fmt=png&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=4)
- Nakahara等人在 XilinxZCU102FPGA 平台上实现了轻量级 YOLOv2的基于流水线的体系结构,并采用了二值化CNN。该 设 计 实 现 了 40.81fps 的 目 标 检 测 速 度,比ARM Cortex A57快177.4倍,比 NVIDIA Pascal嵌入式 GPU 快27.5倍。上述研究建立于智能计算以乘累加(MAC)、多层嵌套循环为主导的运算模式,产生了大量具有高片上吞吐与峰值算力的先进加速器架构。  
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
