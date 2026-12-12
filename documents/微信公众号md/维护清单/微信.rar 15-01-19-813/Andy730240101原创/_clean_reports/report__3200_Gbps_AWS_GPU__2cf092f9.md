# 删除报告：突破3200_Gbps_AWS高性能GPU内存传输的优化与实现.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/突破3200_Gbps_AWS高性能GPU内存传输的优化与实现.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__3200_Gbps_AWS_GPU__2cf092f9.md

## 统计
- 原始行数: 249
- 正则后行数: 230
- 最终行数: 230
- 正则删除行数(估算): 14
- LLM二次删除行数: 0
- 最终删除行数(估算): 14
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LGlpjnZtr7pP2DM5bw83CtXoMiaw1feDw3LTEEsxMoIOXVMef6faradw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1L8Z8IUOMjZttLHibicjkTkDe3g0b9Krv68UQibHiabJYswSP5GTypcic43DA/640?wx_fmt=png&from=appmsg)
- AWS提供了Elastic Fabric Adapter（EFA，弹性网络适配器），这是一种实现Amazon自定义协议Scalable Reliable Datagram（SRD，可扩展可靠数据报）的网络接口。与传统的TCP/IP网络不同，后者需要在用户空间、内核空间和网络缓冲区之间多次复制数据，而EFA通过RDMA支持GPU内存和网卡之间直接进行数据传输，完全绕过了CPU。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1Lhich7GJbhia2aOpxO6yXbKibib185EkmSTXOriaX58r1sZ1vAOQam7EibmtA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LwDj9YrbeVAzISgsbeX2uFZIF4iabCctK5NFznuiaCrN4RZB3MRZmGomg/640?wx_fmt=png&from=appmsg)
- 4.  应用程序只需要在用户空间检查一个完成队列（CQ，Completion Queue），就能知道传输何时完成 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LPaWhgH7ZLVOmQBLlM6M31zF9icpKtnqcVqntPbS2H95QAVrtWFIyqiaw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LNiahVpCgBE8khlFMBrFP3sLL95HYI9PZdq7JPUDZtfxaePfL33kzfVQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LiaZXBV3UpUeDNsEJP2vELrUUA89qrF1519V4BHKnokAJ1RU88rsMibaQ/640?wx_fmt=png&from=appmsg)
- 本次历程的完整技术深度剖析，包括实现细节和代码示例，已发布在我们的开源代码库中：https://github.com/ppl-ai/libfabric-efa-demo。 
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LGlpjnZtr7pP2DM5bw83CtXoMiaw1feDw3LTEEsxMoIOXVMef6faradw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1L8Z8IUOMjZttLHibicjkTkDe3g0b9Krv68UQibHiabJYswSP5GTypcic43DA/640?wx_fmt=png&from=appmsg)
- AWS提供了Elastic Fabric Adapter（EFA，弹性网络适配器），这是一种实现Amazon自定义协议Scalable Reliable Datagram（SRD，可扩展可靠数据报）的网络接口。与传统的TCP/IP网络不同，后者需要在用户空间、内核空间和网络缓冲区之间多次复制数据，而EFA通过RDMA支持GPU内存和网卡之间直接进行数据传输，完全绕过了CPU。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1Lhich7GJbhia2aOpxO6yXbKibib185EkmSTXOriaX58r1sZ1vAOQam7EibmtA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LwDj9YrbeVAzISgsbeX2uFZIF4iabCctK5NFznuiaCrN4RZB3MRZmGomg/640?wx_fmt=png&from=appmsg)
- 4.  应用程序只需要在用户空间检查一个完成队列（CQ，Completion Queue），就能知道传输何时完成 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LPaWhgH7ZLVOmQBLlM6M31zF9icpKtnqcVqntPbS2H95QAVrtWFIyqiaw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LNiahVpCgBE8khlFMBrFP3sLL95HYI9PZdq7JPUDZtfxaePfL33kzfVQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8C5ln2FA15N0ZEyJSfSf1LiaZXBV3UpUeDNsEJP2vELrUUA89qrF1519V4BHKnokAJ1RU88rsMibaQ/640?wx_fmt=png&from=appmsg)
- 本次历程的完整技术深度剖析，包括实现细节和代码示例，已发布在我们的开源代码库中：https://github.com/ppl-ai/libfabric-efa-demo。 
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
