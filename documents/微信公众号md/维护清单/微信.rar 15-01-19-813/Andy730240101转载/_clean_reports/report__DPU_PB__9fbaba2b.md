# 删除报告：打造基于DPU加速的PB级存储解决方案.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101转载/打造基于DPU加速的PB级存储解决方案.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101转载/_clean_reports/report__DPU_PB__9fbaba2b.md

## 统计
- 原始行数: 149
- 正则后行数: 117
- 最终行数: 117
- 正则删除行数(估算): 27
- LLM二次删除行数: 0
- 最终删除行数(估算): 27
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RQgtmRxabBI2SEQyZQEpporgsPicCnEynHP0YBMDyDiasSYHXicZZOvh1Q/0?wx_fmt=jpeg)
- 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- Jungsoo Kim (Samsung) 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3ROG7WmIu2pLJ5Z2VfXYtIibpVeibJACAuPhbYzVImepRnX5p5f64HNbQg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RsF34d1HbSic1zUypkZCsoKNNia1p2n2DibA71EMHiaFTZrBRq3ibicLmlpvQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3Rr3gcALwSrKv1JcEfFhjIBqlubJ6enpiakJuGVloRPbs1Cuspw0Uy7iag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RaWAicv7ZwhXJoRpQWXXfJX9hqTcsvUZIKzZFdYkrYlAibzh6lyiaRzibIw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RAxH8WpgLjqDTWibFsk5RRBYfYr2O2xRL0fjergHhc1pdNRhYZV8qGjw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RU0HoqtUJ1uPUGqs4sSzicZzictEMiaicqDTIxhibjrnia70vv37NKdb13xBw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RT3ZU0HsFUItaQvXmQJ2kg48kE91XKaew8hom88DXwNTX0v1zZMSBZA/640?wx_fmt=png&from=appmsg)
- 当与三星开始这个项目时，我深感惊讶，因为单个服务器和单个机箱能够容纳16个高端SSD，理论上性能可达到惊人的4000万IOPS。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RnaGGuInaLGibKVyEtxaw82qEnbHzMOX7LZBch2iaRr6A9o8ZAepIv54Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RkJxlDyrncPASZye5hicyUvbECmLdVTHlicmywQc61FK8H9wykVTLyYjA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RWYfloerooicFlDfwyYQAO5F8U77upIBJnuYuj8TXq6PgiafshL45LUHQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RSZIib2kH6OWlXKnibPIOzeMicgmDia2xgKRz6KhGHib5LNKPEC0AQcKW5xw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RWyItCKLJC6xC3NjtARkScH1YUKtzOh2Aib4TlqibAKqn3IEnJDbcmIfg/640?wx_fmt=png&from=appmsg)
- 首先，我们测量了随着SSD数量增加的读写性能。软件NVMe over TCP基线无法实现可扩展的吞吐量，性能被限制在200Gbps，即使完全利用了32个AMD CPU核心。然而，通过我们的技术，PBSS可以实现约400Gbps的性能。我们相信，通过增加更多的PCI通道、更高的PCI代数以及更多的DPU卡，我们能够将当前性能提升至理想的1.6Tbps。因此，我们得出的结论是，最终需要DPU以及一些硬件加速解决方案，因为当前的CPU核心无法有效处理超过100Gbps的现代存储栈。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RXVibiadJDj8ow6T2NZLmvrPX2uglkKFJRykP2vGWYAWmgIGTwGDADSZA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3R6JKAEqQlOu0gPu2No1ibI6ecB4lj8FkscTUgjmIFoKtv1qrx0HWKlTg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3Rict7ydj4ZZsRII8icc385aCuqFJQfqVMlBibpHQtouyjXibhjwvsWInCxQ/640?wx_fmt=png&from=appmsg)
- 在客户端，我们也在这些服务器上应用了NVMe initiator卸载功能。接下来，让我们深入探讨一下客户端方面的情况。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RQcWtT5fiazGOX1dicBTZaBMqf4icbLTeLZ5ZicTtPkgfUeAib4pMy13I5eQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RRiaNT2de75OIcvvpcWPy0kv9h2ib8MzNWTp7JZKJXicMKC7RpDJSGL4LQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RYdiaryEpLKoPlfkzOKhbicia0INkGAxsCqSCCOZrWJYxFFMrMHkQE1KYQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RQgtmRxabBI2SEQyZQEpporgsPicCnEynHP0YBMDyDiasSYHXicZZOvh1Q/0?wx_fmt=jpeg)
- 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- Jungsoo Kim (Samsung) 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3ROG7WmIu2pLJ5Z2VfXYtIibpVeibJACAuPhbYzVImepRnX5p5f64HNbQg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RsF34d1HbSic1zUypkZCsoKNNia1p2n2DibA71EMHiaFTZrBRq3ibicLmlpvQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3Rr3gcALwSrKv1JcEfFhjIBqlubJ6enpiakJuGVloRPbs1Cuspw0Uy7iag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RaWAicv7ZwhXJoRpQWXXfJX9hqTcsvUZIKzZFdYkrYlAibzh6lyiaRzibIw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RAxH8WpgLjqDTWibFsk5RRBYfYr2O2xRL0fjergHhc1pdNRhYZV8qGjw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RU0HoqtUJ1uPUGqs4sSzicZzictEMiaicqDTIxhibjrnia70vv37NKdb13xBw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RT3ZU0HsFUItaQvXmQJ2kg48kE91XKaew8hom88DXwNTX0v1zZMSBZA/640?wx_fmt=png&from=appmsg)
- 当与三星开始这个项目时，我深感惊讶，因为单个服务器和单个机箱能够容纳16个高端SSD，理论上性能可达到惊人的4000万IOPS。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RnaGGuInaLGibKVyEtxaw82qEnbHzMOX7LZBch2iaRr6A9o8ZAepIv54Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RkJxlDyrncPASZye5hicyUvbECmLdVTHlicmywQc61FK8H9wykVTLyYjA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RWYfloerooicFlDfwyYQAO5F8U77upIBJnuYuj8TXq6PgiafshL45LUHQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RSZIib2kH6OWlXKnibPIOzeMicgmDia2xgKRz6KhGHib5LNKPEC0AQcKW5xw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RWyItCKLJC6xC3NjtARkScH1YUKtzOh2Aib4TlqibAKqn3IEnJDbcmIfg/640?wx_fmt=png&from=appmsg)
- 首先，我们测量了随着SSD数量增加的读写性能。软件NVMe over TCP基线无法实现可扩展的吞吐量，性能被限制在200Gbps，即使完全利用了32个AMD CPU核心。然而，通过我们的技术，PBSS可以实现约400Gbps的性能。我们相信，通过增加更多的PCI通道、更高的PCI代数以及更多的DPU卡，我们能够将当前性能提升至理想的1.6Tbps。因此，我们得出的结论是，最终需要DPU以及一些硬件加速解决方案，因为当前的CPU核心无法有效处理超过100Gbps的现代存储栈。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RXVibiadJDj8ow6T2NZLmvrPX2uglkKFJRykP2vGWYAWmgIGTwGDADSZA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3R6JKAEqQlOu0gPu2No1ibI6ecB4lj8FkscTUgjmIFoKtv1qrx0HWKlTg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3Rict7ydj4ZZsRII8icc385aCuqFJQfqVMlBibpHQtouyjXibhjwvsWInCxQ/640?wx_fmt=png&from=appmsg)
- 在客户端，我们也在这些服务器上应用了NVMe initiator卸载功能。接下来，让我们深入探讨一下客户端方面的情况。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RQcWtT5fiazGOX1dicBTZaBMqf4icbLTeLZ5ZicTtPkgfUeAib4pMy13I5eQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RRiaNT2de75OIcvvpcWPy0kv9h2ib8MzNWTp7JZKJXicMKC7RpDJSGL4LQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8un0Tu2uVmwTaZzDPDaic3RYdiaryEpLKoPlfkzOKhbicia0INkGAxsCqSCCOZrWJYxFFMrMHkQE1KYQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
