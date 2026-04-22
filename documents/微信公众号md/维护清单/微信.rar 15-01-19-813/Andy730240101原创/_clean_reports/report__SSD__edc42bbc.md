# 删除报告：_论文_我们不怕文件碎片化_对现代SSD性能影响的原因及预防.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_我们不怕文件碎片化_对现代SSD性能影响的原因及预防.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__SSD__edc42bbc.md

## 统计
- 原始行数: 379
- 正则后行数: 349
- 最终行数: 349
- 正则删除行数(估算): 20
- LLM二次删除行数: 0
- 最终删除行数(估算): 20
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNY9caSTC23PxcSa3OTQTAl4GUQqMGjibFInic9eBV2oibX5qQHULaGzjxw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNWdq1YjKJc7aiaVtFDU8u4VGm1LTHoHdaDHbnENJMbH60bnLuGicRMsOw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNibOOxibibxpWEGa3pQaR1FWF2yk5iatWTLdFh0WxaXzcyhhZzyyiaK6OmBg/640?wx_fmt=png&from=appmsg)图1：对连续文件的顺序访问被转换为单个设备命令，而对碎片化文件的访问则会产生多个请求。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNTvh6SyrAWrb5eQd0hf6nX8mO77Iuwe6NbdffiaEibLQfg4LibTdkIoibmg/640?wx_fmt=png&from=appmsg)图2：在闪存SSD中，三个文件的数据放置情况，其中一个是连续的，另外两个是碎片化的。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNkicFwibrwdL7sy6hFC1rHpDuyYaaoH9uQdWuGJtmlBaiaonTtILhTeVNA/640?wx_fmt=png&from=appmsg)图3：在不同DoF（数据块深度）下，读取存储在NVMe SSD上的8 MB文件所需的时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTN59UOoCszEuZCmKHjyXMsichhIcpibQul1cbLcOS0C7Ex4PriaVLcmjrgw/640?wx_fmt=png&from=appmsg)图4：根据DoF，顺序读取存储在ramdisk上的8 MB文件所需的时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNKBTqN6adEr4wicABXLlhU0je35At03dCTwA18Zpz8nBK2ajXIFpDtXQ/640?wx_fmt=png&from=appmsg)图5：在内核I/O路径中，根据文件的DoF创建请求数据结构所需的时间组成。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNtB6OoMrHvrWDJIcqiaZsHebAtpsbCaXOhWB2niaNVyZxYAoS34owKpMg/640?wx_fmt=png&from=appmsg)图6：当文件的DoF为128时，由于存储操作与请求创建的重叠，读取时间的减少。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNcWloLvAMaWsTaZbyg8uzhHNpTB58Ec0iaCMxuKhkmQ1aCKopYicPTXTA/640?wx_fmt=png&from=appmsg)图7：通过原始设备I/O操作读取8 MB数据时，单位大小变化所需的时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTN9G0aENh3WRibelZCx9F3n54A3iccdJvbQdlHdTtXmbkDhzeicZpoXWFww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNVezpMbic08icYSibZejf55r7snAAKMlpWbduBPuF4vgwHNiaDK6kVyNOIQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNjicegLq0SJYtMyM4GIBR8KEj40iau31y367BiaA9JgKw12ibicRc6zdn64A/640?wx_fmt=png&from=appmsg)图8：在连续读取操作的起始点之间变化的间隔下的吞吐量。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNmQYicZIZ68wIkmLJLSqI6JstmKFoqPe5ziaa4FuoOmhCHkQYgW7YvX2g/640?wx_fmt=png&from=appmsg)图9：写操作前后，文件系统级块放置和存储级页面分配的三种文件情况。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNncjyA3enTRthqCBiccLE0YBFG6qvbhyUCOWtR9tqhj5y7O5lD8U43xg/640?wx_fmt=png&from=appmsg)图10：在我们的方法下，覆盖A1和附加B3块后的页面到闪存Die映射。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNXGT3JzGia4odTJbhJ2YLKLeLbbpNAzfEPGCfO6LFmPV2MwUNDwKphrQ/640?wx_fmt=png&from=appmsg)图11：四种SSD对连续文件、碎片化文件以及我们提出的方法下的碎片化文件的读取性能。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNS3dcIjBvSD0qNA2PicqSL86jnv9QibDpjpia1ic8LApI785cTf5wwjX5oA/640?wx_fmt=png&from=appmsg)图12：在实现我们的方法的应用程序执行过程中，相对于理想的文件块和闪存页面放置的归一化读取吞吐量。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNY9caSTC23PxcSa3OTQTAl4GUQqMGjibFInic9eBV2oibX5qQHULaGzjxw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNWdq1YjKJc7aiaVtFDU8u4VGm1LTHoHdaDHbnENJMbH60bnLuGicRMsOw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNibOOxibibxpWEGa3pQaR1FWF2yk5iatWTLdFh0WxaXzcyhhZzyyiaK6OmBg/640?wx_fmt=png&from=appmsg)图1：对连续文件的顺序访问被转换为单个设备命令，而对碎片化文件的访问则会产生多个请求。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNTvh6SyrAWrb5eQd0hf6nX8mO77Iuwe6NbdffiaEibLQfg4LibTdkIoibmg/640?wx_fmt=png&from=appmsg)图2：在闪存SSD中，三个文件的数据放置情况，其中一个是连续的，另外两个是碎片化的。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNkicFwibrwdL7sy6hFC1rHpDuyYaaoH9uQdWuGJtmlBaiaonTtILhTeVNA/640?wx_fmt=png&from=appmsg)图3：在不同DoF（数据块深度）下，读取存储在NVMe SSD上的8 MB文件所需的时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTN59UOoCszEuZCmKHjyXMsichhIcpibQul1cbLcOS0C7Ex4PriaVLcmjrgw/640?wx_fmt=png&from=appmsg)图4：根据DoF，顺序读取存储在ramdisk上的8 MB文件所需的时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNKBTqN6adEr4wicABXLlhU0je35At03dCTwA18Zpz8nBK2ajXIFpDtXQ/640?wx_fmt=png&from=appmsg)图5：在内核I/O路径中，根据文件的DoF创建请求数据结构所需的时间组成。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNtB6OoMrHvrWDJIcqiaZsHebAtpsbCaXOhWB2niaNVyZxYAoS34owKpMg/640?wx_fmt=png&from=appmsg)图6：当文件的DoF为128时，由于存储操作与请求创建的重叠，读取时间的减少。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNcWloLvAMaWsTaZbyg8uzhHNpTB58Ec0iaCMxuKhkmQ1aCKopYicPTXTA/640?wx_fmt=png&from=appmsg)图7：通过原始设备I/O操作读取8 MB数据时，单位大小变化所需的时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTN9G0aENh3WRibelZCx9F3n54A3iccdJvbQdlHdTtXmbkDhzeicZpoXWFww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNVezpMbic08icYSibZejf55r7snAAKMlpWbduBPuF4vgwHNiaDK6kVyNOIQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNjicegLq0SJYtMyM4GIBR8KEj40iau31y367BiaA9JgKw12ibicRc6zdn64A/640?wx_fmt=png&from=appmsg)图8：在连续读取操作的起始点之间变化的间隔下的吞吐量。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNmQYicZIZ68wIkmLJLSqI6JstmKFoqPe5ziaa4FuoOmhCHkQYgW7YvX2g/640?wx_fmt=png&from=appmsg)图9：写操作前后，文件系统级块放置和存储级页面分配的三种文件情况。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNncjyA3enTRthqCBiccLE0YBFG6qvbhyUCOWtR9tqhj5y7O5lD8U43xg/640?wx_fmt=png&from=appmsg)图10：在我们的方法下，覆盖A1和附加B3块后的页面到闪存Die映射。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNXGT3JzGia4odTJbhJ2YLKLeLbbpNAzfEPGCfO6LFmPV2MwUNDwKphrQ/640?wx_fmt=png&from=appmsg)图11：四种SSD对连续文件、碎片化文件以及我们提出的方法下的碎片化文件的读取性能。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibMwZdvBniaibSMRo99T5SxTNS3dcIjBvSD0qNA2PicqSL86jnv9QibDpjpia1ic8LApI785cTf5wwjX5oA/640?wx_fmt=png&from=appmsg)图12：在实现我们的方法的应用程序执行过程中，相对于理想的文件块和闪存页面放置的归一化读取吞吐量。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
