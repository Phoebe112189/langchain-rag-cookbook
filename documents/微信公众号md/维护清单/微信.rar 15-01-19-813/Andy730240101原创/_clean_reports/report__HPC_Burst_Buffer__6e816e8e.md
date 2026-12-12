# 删除报告：_论文_HPC数据存储系统中Burst_Buffer超额分配方案的设计与实施.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_HPC数据存储系统中Burst_Buffer超额分配方案的设计与实施.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__HPC_Burst_Buffer__6e816e8e.md

## 统计
- 原始行数: 509
- 正则后行数: 479
- 最终行数: 479
- 正则删除行数(估算): 21
- LLM二次删除行数: 0
- 最终删除行数(估算): 21
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQx2BwIibj8kKW9L5XcriaW4kFd3nK0AdPqSEWziaUeuswAYVr2bu8lCToA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQTiaXXEejH9ic1FTx530LB3EaIPPwicrjrw9XE9YGTIqKDG9IreN01FHTw/640?wx_fmt=png&from=appmsg)图1. 不同DWPP下的检查点性能对比。在DWPP分别为1.3S、1.6S和1.9S时，检查点文件总大小分别是Burst Buffer大小的1.3倍、1.6倍和1.9倍。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQ3fwNTjuWo2MD3RtBbXAuJSX0OuwVawx2B3y7Ot1De5IAYownP2gVFw/640?wx_fmt=png&from=appmsg)图2. 不同I/O作业拥塞率下的检查点性能表现。在低拥塞率下，每个I/O作业的时间间隔相等且均匀分布。随着拥塞率上升，时间间隔逐渐缩短，中等拥塞率下为低拥塞率的一半，高拥塞率下仅为低拥塞率的十分之一。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQyByhlaZpRk1QtjOFlqJSTfxaiapGfhSBDS6kvaKdGEKMrNRWNd8CtuQ/640?wx_fmt=png&from=appmsg)图3. 不同DWPP下Burst Buffer上的最佳聚合检查点带宽对比。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQiahw5y7RfchXn8w8n97W26ypxA6hZzxP2IKlYruPR0FD6a1H0FQLQ5w/640?wx_fmt=png&from=appmsg)图4. BBOS方案的整体架构示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQyTplFWF7VIBCqJD3ialO90YWs5f72cicficfd5E4hYMPRZqpq4SsULChA/640?wx_fmt=png&from=appmsg)图5. 使用持久性内存的BBOS中内存键值存储的结构。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQ3TW6bClw7rRRgh82Blq0JUcurgu930PpkgZUgJdQiabFibBFlE1lxBbA/640?wx_fmt=png&from=appmsg)算法1. 检查点的实现伪代码。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQtMwicQTcJHCYQ7FMSr5hLjibJcDsMr3rmfsZXCWBBI05nTbX8K87RHTg/640?wx_fmt=png&from=appmsg)算法2. 重启操作的实现伪代码。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQzz5ktx1WnLXOtzHkYeVwCFJvhRbgwVe7MoEeAFjUmOAQxeyWJkNQSA/640?wx_fmt=png&from=appmsg)算法3. 数据降级的实现伪代码。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQbgYsMianSpta5ckOsKXHPK2U5icSyu0AlpugawJbdlzYFlibxHh6RibAYg/640?wx_fmt=png&from=appmsg)图6. Burst Buffer的利用率统计图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQNqzPmPfGjiaxBk1H1RYogqh6cAWicIFIPWDGurv5CicURy6my4ov8oZHg/640?wx_fmt=png&from=appmsg)图7. 检查点吞吐量和延迟对比图。其中，Low、Med、High分别代表不同的I/O作业拥塞率，S代表DWPP。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQRb6CfvMjqnCJIJJy6gYjdYJKjd7MF7XQ2WqRzib8fhDt9nAss7ScZog/640?wx_fmt=png&from=appmsg)图8. 使用MaxBW策略的I/O作业等待时间分布图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQiapO8ffvvcHNQmaE74v97ibWibqIymZgRtIfbyibuN38yLEftMfnnxy9eQ/640?wx_fmt=png&from=appmsg)图9. 绕过Burst Buffer直接在PFS上进行的直接检查点示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQGvVQdPzksg1ryuZ8UtQf7jaTp28Q6LicSgyiaaLtB6QicB8EvqWLdniciaQ/640?wx_fmt=png&from=appmsg)图10. Burst Buffer上重启请求的命中率统计图。Low、Med、High分别代表应用程序MTBF的不同方差水平。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQAugeL7A7QM01rtqK4AYqicqVKYDsOINUqianpxXQYmRZmoveZvJYD5rw/640?wx_fmt=png&from=appmsg)图11. 版本感知数据放置策略示意图。其中，1:1:1和5:2:1分别代表不同检查点周期下应用程序数量的比例分配。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQdV4XD0QSgVrz6jwVKuVTMXO3AWBYOq1p5pxh6Rgiaar7PoDNU3Dfkvg/640?wx_fmt=png&from=appmsg)图12. 使用NVDIMM的BBOS性能开销对比图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQ35aD5lsLPSiaic9qmLdaedpd5tPWwRKDwl7gkMaEk0GF1Kh9nTjBeB5w/640?wx_fmt=png&from=appmsg)图13. Burst Buffer中使用NVDIMM的聚合磁盘使用率随时间变化图。红色虚线表示未使用NVDIMM时的平均I/O性能参考线。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQx2BwIibj8kKW9L5XcriaW4kFd3nK0AdPqSEWziaUeuswAYVr2bu8lCToA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQTiaXXEejH9ic1FTx530LB3EaIPPwicrjrw9XE9YGTIqKDG9IreN01FHTw/640?wx_fmt=png&from=appmsg)图1. 不同DWPP下的检查点性能对比。在DWPP分别为1.3S、1.6S和1.9S时，检查点文件总大小分别是Burst Buffer大小的1.3倍、1.6倍和1.9倍。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQ3fwNTjuWo2MD3RtBbXAuJSX0OuwVawx2B3y7Ot1De5IAYownP2gVFw/640?wx_fmt=png&from=appmsg)图2. 不同I/O作业拥塞率下的检查点性能表现。在低拥塞率下，每个I/O作业的时间间隔相等且均匀分布。随着拥塞率上升，时间间隔逐渐缩短，中等拥塞率下为低拥塞率的一半，高拥塞率下仅为低拥塞率的十分之一。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQyByhlaZpRk1QtjOFlqJSTfxaiapGfhSBDS6kvaKdGEKMrNRWNd8CtuQ/640?wx_fmt=png&from=appmsg)图3. 不同DWPP下Burst Buffer上的最佳聚合检查点带宽对比。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQiahw5y7RfchXn8w8n97W26ypxA6hZzxP2IKlYruPR0FD6a1H0FQLQ5w/640?wx_fmt=png&from=appmsg)图4. BBOS方案的整体架构示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQyTplFWF7VIBCqJD3ialO90YWs5f72cicficfd5E4hYMPRZqpq4SsULChA/640?wx_fmt=png&from=appmsg)图5. 使用持久性内存的BBOS中内存键值存储的结构。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQ3TW6bClw7rRRgh82Blq0JUcurgu930PpkgZUgJdQiabFibBFlE1lxBbA/640?wx_fmt=png&from=appmsg)算法1. 检查点的实现伪代码。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQtMwicQTcJHCYQ7FMSr5hLjibJcDsMr3rmfsZXCWBBI05nTbX8K87RHTg/640?wx_fmt=png&from=appmsg)算法2. 重启操作的实现伪代码。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQzz5ktx1WnLXOtzHkYeVwCFJvhRbgwVe7MoEeAFjUmOAQxeyWJkNQSA/640?wx_fmt=png&from=appmsg)算法3. 数据降级的实现伪代码。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQbgYsMianSpta5ckOsKXHPK2U5icSyu0AlpugawJbdlzYFlibxHh6RibAYg/640?wx_fmt=png&from=appmsg)图6. Burst Buffer的利用率统计图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQNqzPmPfGjiaxBk1H1RYogqh6cAWicIFIPWDGurv5CicURy6my4ov8oZHg/640?wx_fmt=png&from=appmsg)图7. 检查点吞吐量和延迟对比图。其中，Low、Med、High分别代表不同的I/O作业拥塞率，S代表DWPP。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQRb6CfvMjqnCJIJJy6gYjdYJKjd7MF7XQ2WqRzib8fhDt9nAss7ScZog/640?wx_fmt=png&from=appmsg)图8. 使用MaxBW策略的I/O作业等待时间分布图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQiapO8ffvvcHNQmaE74v97ibWibqIymZgRtIfbyibuN38yLEftMfnnxy9eQ/640?wx_fmt=png&from=appmsg)图9. 绕过Burst Buffer直接在PFS上进行的直接检查点示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQGvVQdPzksg1ryuZ8UtQf7jaTp28Q6LicSgyiaaLtB6QicB8EvqWLdniciaQ/640?wx_fmt=png&from=appmsg)图10. Burst Buffer上重启请求的命中率统计图。Low、Med、High分别代表应用程序MTBF的不同方差水平。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQAugeL7A7QM01rtqK4AYqicqVKYDsOINUqianpxXQYmRZmoveZvJYD5rw/640?wx_fmt=png&from=appmsg)图11. 版本感知数据放置策略示意图。其中，1:1:1和5:2:1分别代表不同检查点周期下应用程序数量的比例分配。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQdV4XD0QSgVrz6jwVKuVTMXO3AWBYOq1p5pxh6Rgiaar7PoDNU3Dfkvg/640?wx_fmt=png&from=appmsg)图12. 使用NVDIMM的BBOS性能开销对比图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibWZBosaTHZlQdBJsvwODaQ35aD5lsLPSiaic9qmLdaedpd5tPWwRKDwl7gkMaEk0GF1Kh9nTjBeB5w/640?wx_fmt=png&from=appmsg)图13. Burst Buffer中使用NVDIMM的聚合磁盘使用率随时间变化图。红色虚线表示未使用NVDIMM时的平均I/O性能参考线。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1)
- [阅读原文](javascript:;)
