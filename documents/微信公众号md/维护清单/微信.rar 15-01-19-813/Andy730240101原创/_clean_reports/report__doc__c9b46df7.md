# 删除报告：突破_延迟墙__大规模模型训练中的数据移动瓶颈.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/突破_延迟墙__大规模模型训练中的数据移动瓶颈.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__doc__c9b46df7.md

## 统计
- 原始行数: 251
- 正则后行数: 227
- 最终行数: 227
- 正则删除行数(估算): 12
- LLM二次删除行数: 0
- 最终删除行数(估算): 12
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DsaRvb3b3dR5uyEjczbJpeHNaI9BZIWO6zJO0oGeaqBScjHaG4plX8Q/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DADqv7zDicvWORqVRE1ibInRsUGntHxiaFDgaz9QOibkiaL8fn8S0Q9QmLBA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DTSA9Bjfs451XibIic85MCv0CciahkEfliaLDiaKXxVvSx4Snich19VEXXATQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7Dww2q6eN3icP36hicpiazNzukwmayPFokpicfMiaSaRTibGMEZw7L5Gawibxkg/640?wx_fmt=png&from=appmsg)图1：顶级机器学习（ML）模型的训练计算量正在逼近当前GPU架构的理论极限，数据传输瓶颈日益凸显。目前的训练规模与这一极限值仍有约100倍的差距，一旦超过这个阈值，扩展效率将显著下降。值得注意的是，尽管NVIDIA H100在算术吞吐量（arithmetic throughput）上有所提升，但由于其互连（interconnect）和内存带宽（memory bandwidth）的增长速度未能匹配算术吞吐量的提升，导致数据传输瓶颈更为突出，其最大有效训练规模实际低于A100。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DLswSAQ9Ygt4rIbLoQic11aTxv5icjDZicwZKurD5QYLhkofqU8FPU4Kibw/640?wx_fmt=png&from=appmsg)图2：模型预测结果展示了在特定训练计算量下，密集训练过程能够达到的最优模型FLOP利用率（Model FLOP Utilization, MFU）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DbqiaopVeHeRA0r6w32oQ48oibia4bFlLZibtTJdK4LkCicOxhyBevyuCUFA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DCnhzpfEwFGc6LKaHqqibh2XO50Qbo6f1k8XfvWp4Bj6RwTKkqqTHmaQ/640?wx_fmt=png&from=appmsg)图3：展示了延长高效（或线性）扩展阶段并克服“延迟墙”的潜在路径。蓝线代表了一种理想情况：假设带宽无限（包括内存带宽和网络带宽），同时所有延迟降至原有水平的十分之一。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DjsVt5cRLhmWibxdvD4XAvgI2E4IX03SSSxK5jNic9FzNibYo3jFFYxaQw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DsaRvb3b3dR5uyEjczbJpeHNaI9BZIWO6zJO0oGeaqBScjHaG4plX8Q/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DADqv7zDicvWORqVRE1ibInRsUGntHxiaFDgaz9QOibkiaL8fn8S0Q9QmLBA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DTSA9Bjfs451XibIic85MCv0CciahkEfliaLDiaKXxVvSx4Snich19VEXXATQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7Dww2q6eN3icP36hicpiazNzukwmayPFokpicfMiaSaRTibGMEZw7L5Gawibxkg/640?wx_fmt=png&from=appmsg)图1：顶级机器学习（ML）模型的训练计算量正在逼近当前GPU架构的理论极限，数据传输瓶颈日益凸显。目前的训练规模与这一极限值仍有约100倍的差距，一旦超过这个阈值，扩展效率将显著下降。值得注意的是，尽管NVIDIA H100在算术吞吐量（arithmetic throughput）上有所提升，但由于其互连（interconnect）和内存带宽（memory bandwidth）的增长速度未能匹配算术吞吐量的提升，导致数据传输瓶颈更为突出，其最大有效训练规模实际低于A100。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DLswSAQ9Ygt4rIbLoQic11aTxv5icjDZicwZKurD5QYLhkofqU8FPU4Kibw/640?wx_fmt=png&from=appmsg)图2：模型预测结果展示了在特定训练计算量下，密集训练过程能够达到的最优模型FLOP利用率（Model FLOP Utilization, MFU）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DbqiaopVeHeRA0r6w32oQ48oibia4bFlLZibtTJdK4LkCicOxhyBevyuCUFA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DCnhzpfEwFGc6LKaHqqibh2XO50Qbo6f1k8XfvWp4Bj6RwTKkqqTHmaQ/640?wx_fmt=png&from=appmsg)图3：展示了延长高效（或线性）扩展阶段并克服“延迟墙”的潜在路径。蓝线代表了一种理想情况：假设带宽无限（包括内存带宽和网络带宽），同时所有延迟降至原有水平的十分之一。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibwHBhib7qQtBMIh2O6a7u7DjsVt5cRLhmWibxdvD4XAvgI2E4IX03SSSxK5jNic9FzNibYo3jFFYxaQw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
