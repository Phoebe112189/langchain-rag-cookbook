# 删除报告：深度解读_华为Ascend_AI芯片_达芬奇__架构.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/深度解读_华为Ascend_AI芯片_达芬奇__架构.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__Ascend_AI__dcb10652.md

## 统计
- 原始行数: 235
- 正则后行数: 132
- 最终行数: 132
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZBNqN7pOBZ0wCxicLtYQ2OkVqEwWs8aOU652nrIcV3BW6DseakVkWUl9585XXHjsUkp4ichHavlpCXQ/0?wx_fmt=jpeg)
- 华为 华为 [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDHY4ZWbgtp0Hb4OMhlojAvy5bsfOhFPkQCZsVVCTTfJCedN4b8eVCQzjeglnQFGhAeKPl7vGHdKg/640?wx_fmt=jpeg)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif)
- 提醒：已领读者请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pF3pIsibI3Biame8CglXlHicfzQwAXFCciasQnicibwiaoy7NChe0pNicDibAonjNeKSW89ZWrMjIibPcHKz2qw/640?wx_fmt=png)
- 2019年8月20日数据  
- 基于这样的愿景，华为在2018全联接大会上提出全栈全场景AI战略。作为重要的技术基础，AI芯片在其中发挥着重要作用，而华为也基于AI芯片提供了完整的解决方案，加速使能AI产业化。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/kEGEtXoR4pF3pIsibI3Biame8CglXlHicfzUzz0YANGEF6qm4poaP1maibGXXmF5NQrML2XYLDzuj0Bb1AJbG7gvbA/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/kEGEtXoR4pGhMebYMQDGUeYF1l8ibTdSic2eTN8ohI3QNZ6GuVPEfSrk87lAvfT7g95yPODwNVfpX97glCMetWIw/640?wx_fmt=jpeg)
- 其中，Da Vinci Core只是NPU的一个部分，Da Vinci Core内部还细分成很多单元，包括核心的3D Cube、Vector向量计算单元、Scalar标量计算单元等，它们各自负责不同的运算任务实现并行化计算模型，共同保障AI计算的高效处理。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0kNugrLN9RSgjY0EPOQwXLEZYl4DKNe98kFm38VX85QfvbeKicQgib75Xg/640?wx_fmt=png)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0koxiaLCyC7WctbsHTwhGn5sneySX8wAEKnNG3ZdALxGsB8PGAj1KDWNg/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0kz5RJABfyNZUFE5ib57Rn4xIzdrD3GtrWNWLhQDcdAHSGxib1DL6YLlsQ/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0k86x8AYDaRg3O8SheWucLowCWktYxSfNo3SOuiboqlblaXyy9QpV29BQ/640?wx_fmt=png)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0kIWYzqwSrib2z5KNNvPFbeVME6HT9NBEfYd5xL0Tae8CG2jhRBUWmxNQ/640?wx_fmt=jpeg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=2)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=3)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=4)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=6)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZBNqN7pOBZ0wCxicLtYQ2OkVqEwWs8aOU652nrIcV3BW6DseakVkWUl9585XXHjsUkp4ichHavlpCXQ/0?wx_fmt=jpeg)
- 华为 华为 [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDHY4ZWbgtp0Hb4OMhlojAvy5bsfOhFPkQCZsVVCTTfJCedN4b8eVCQzjeglnQFGhAeKPl7vGHdKg/640?wx_fmt=jpeg)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif)
- 提醒：已领读者请忽略！
- 数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。
- 之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pF3pIsibI3Biame8CglXlHicfzQwAXFCciasQnicibwiaoy7NChe0pNicDibAonjNeKSW89ZWrMjIibPcHKz2qw/640?wx_fmt=png)
- 2019年8月20日数据  
- 基于这样的愿景，华为在2018全联接大会上提出全栈全场景AI战略。作为重要的技术基础，AI芯片在其中发挥着重要作用，而华为也基于AI芯片提供了完整的解决方案，加速使能AI产业化。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/kEGEtXoR4pF3pIsibI3Biame8CglXlHicfzUzz0YANGEF6qm4poaP1maibGXXmF5NQrML2XYLDzuj0Bb1AJbG7gvbA/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/kEGEtXoR4pGhMebYMQDGUeYF1l8ibTdSic2eTN8ohI3QNZ6GuVPEfSrk87lAvfT7g95yPODwNVfpX97glCMetWIw/640?wx_fmt=jpeg)
- 其中，Da Vinci Core只是NPU的一个部分，Da Vinci Core内部还细分成很多单元，包括核心的3D Cube、Vector向量计算单元、Scalar标量计算单元等，它们各自负责不同的运算任务实现并行化计算模型，共同保障AI计算的高效处理。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0kNugrLN9RSgjY0EPOQwXLEZYl4DKNe98kFm38VX85QfvbeKicQgib75Xg/640?wx_fmt=png)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0koxiaLCyC7WctbsHTwhGn5sneySX8wAEKnNG3ZdALxGsB8PGAj1KDWNg/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0kz5RJABfyNZUFE5ib57Rn4xIzdrD3GtrWNWLhQDcdAHSGxib1DL6YLlsQ/640?wx_fmt=jpeg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0k86x8AYDaRg3O8SheWucLowCWktYxSfNo3SOuiboqlblaXyy9QpV29BQ/640?wx_fmt=png)
- ![](https://mmbiz.qpic.cn/mmbiz_png/kEGEtXoR4pHkrLI2KqstLJT18qRe7o0kIWYzqwSrib2z5KNNvPFbeVME6HT9NBEfYd5xL0Tae8CG2jhRBUWmxNQ/640?wx_fmt=jpeg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=2)
- 请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZBDdZKiaDhyWXFoiaVDb51ZY94xDBVZ3cmNJXQSyNLxlLqOGLTLXjUWibGib9dWd8mIvs8KYXC8MI0InQ/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=3)
- ![图片](https://mmbiz.qpic.cn/mmbiz_png/6wxrMAnfIoSCF3TlrzvlE2t685IpyYicUAsQWswpHricd8E1QMd0xUVD0yEXrrlTDr7Ql1tQe2icxLyA573Oyp8tA/640?wx_fmt=png&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=4)  
- **免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**48本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**阅读原文**链接获取**“****架构师技术全店资料打包汇总(全)**”电子书资料详情。
- ![图片](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=6)
- [阅读原文](javascript:;)
