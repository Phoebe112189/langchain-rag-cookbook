# 删除报告：_论文_优化元数据交换_通过DAOS提升ADIOS元数据I_O性能.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_优化元数据交换_通过DAOS提升ADIOS元数据I_O性能.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__DAOS_ADIOS_I_O__e283cca2.md

## 统计
- 原始行数: 373
- 正则后行数: 331
- 最终行数: 331
- 正则删除行数(估算): 26
- LLM二次删除行数: 0
- 最终删除行数(估算): 26
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts5KpbMFA9sjbK6omYn2iaaH4EEQJ2aCY4yP5P4y5C1KzuAp8a9xHU4oA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   **作者**：Ranjan Sarpangala Venkatesh，Greg Eisenhauer，Norbert Podhorszki，Dmitry Ganyushin，Scott Klasky，Ada Gavrilovska
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsm4UdWdVFhicyJGyfpVunwBBbPibfL1U5DlkLibIMACmzzbv91QLD6ZIEw/640?wx_fmt=png&from=appmsg)图1：ADIOS元数据时间相对于总体I/O时间的成本递增趋势
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts4yBZKvUI9KlM7e70aRBTw3BtDNz4piagVFS68fhwoW6bfAVkzzOJaibw/640?wx_fmt=png&from=appmsg)图2：ADIOS - POSIX引擎示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtseYL9mmlDOy1eCWGZTytXkJ45KUDMOsTjY2rx2EQdCDkLPnRav98THA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsYXCyH7f0Z0fzRn6D1aRhkeMIqpo80iaS34AOohr2Lx9dv4cLGj6R62A/640?wx_fmt=png&from=appmsg)图4：设计空间布局图
- 在ADIOS中，每个读取者都需要从每个写入者获取元数据。我们考虑了两种使用异步Get()的方法（因为同步Get()对于大量写入者来说太慢）。第一种方法是并发方法，每个读取者同时访问元数据。第二种方法是任务委托给读取者排名0，然后它将元数据广播给所有其他读取者。在并发方法中，如果有M个写入者和N个读取者，元数据获取需要M × N组完整的ADIOS元数据读取。而委托方法仅需要M组完整的ADIOS元数据读取，接着是N次MPI Bcast操作。图5显示了使用DAOS KV对象时，224个写入者和不断增加的读取者数量下的元数据获取时间。显然，并发方法并不具备可扩展性。使用委托方法时，MPI Bcast随着读取者数量的成本增加远小于并发访问引起的减速。因此，在设计和实现DAOS元数据引擎时，我们已纳入读取者侧的委托机制。DAOS数组也有类似的权衡，因此在设计和实现时也纳入了读取者侧的委托。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsgoicP0SYcwunia7QE1rYB0vaupdibPmQwtpONxTJNd6gI3oaFddYEgkrg/640?wx_fmt=png&from=appmsg)图5：比较使用DAOS KV实现的“每个Rank读取”与“Rank 0读取 + MPI\_Bcast”方法的性能（注意：总元数据量保持不变，尽管读取Rank数量增加）
- 在引擎初始化阶段，写入者排名0负责创建一个DAOS KV对象，并将其对象ID广播给所有其他排名，此过程仅需执行一次。在每个时间步结束时，每个写入者会利用daos\_kv\_put()函数将其元数据存储为一个独特的键值条目，其中键的格式为"StepN-RankID"，而对应的值则是元数据缓冲区。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsFGJM65DR12PQ6UEsE2Zw6oqNnCB5hpNmFPlPoibtZnJia38iaIY1mrSPA/640?wx_fmt=png&from=appmsg)图6：ADIOS DAOS-KV引擎：每个写入者的元数据以键值对形式存储在单个对象中
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtslRf8GTa0FgZoMPDHNElKK93Mdz14JzJKDWP65P5dY8aCNndT4YkhZw/640?wx_fmt=png&from=appmsg)图7：ADIOS DAOS-Array引擎：每个写入者的元数据作为区段存储在单个数组中
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsz2en4j0Xbhgm9Kf8cQucmiap6n9Mmiar49PPuKpD3zaLicJnhicqtBeQNw/640?wx_fmt=png&from=appmsg)图8：E3SM中不同DAOS引擎在56KB元数据下的稳定时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsSHzkSHQpaRtWQAvibGd8Aj3OBibqUx1asUDlGnzoD7NjFiaoDluKDdjIg/640?wx_fmt=png&from=appmsg)图9：E3SM中不同DAOS引擎在56KB元数据下的获取时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsRmwsQZbtORBYPmGDcfyob4TeL7OnMS3Xic0JpOyeETA8EAfjicXTkkYQ/640?wx_fmt=png&from=appmsg)图10：小型元数据（5KB）情况下不同DAOS引擎的稳定时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsrAORxUsTMNesftKdy2nfwozUTAd7LI7JxGyK8Uea5VBGiaJcP3vq8TA/640?wx_fmt=png&from=appmsg)图11：对齐的5KB和56KB元数据大小下daos\_array\_write()时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts6O8fJCgMiaYCgwKiaBmiclIzGbKsYR2RMDAjfOZUsLeqicsAB0pN49EEdA/640?wx_fmt=png&from=appmsg)图12：小型元数据（5KB）情况下不同DAOS引擎的获取时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsQ0hTbdqjic7iaRwX9qDxnd3t2k27du91WYoc7c1FVCOwKMwg7nv9ic6Ow/640?wx_fmt=png&from=appmsg)图13：不同元数据大小下不同DAOS引擎的端到端传输时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsS5fsRpoTORZxWrQfslKaXicicMict6LIdBK8e41WsplbNApSnAYCPiawdg/640?wx_fmt=png&from=appmsg)图14：使用64个写入Rank时，有无DAOS快照的稳定时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts33Wib8ibulyjSf4oqU0N48Zqibg0fFia38ROQaLrVN5bxYDbcg4ibEMX5ibg/640?wx_fmt=png&from=appmsg)图15：评估增加步数对E3SM每个时间步长稳定时间和获取时间的影响（56KB元数据）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtscMCEbFnNQickgmia4pSGDbIiahWGrrrRxBfbexaKAAAhBAiaeMm5CRyKIg/640?wx_fmt=png&from=appmsg)图16：使用每字节成本测量，随着Rank数量增加的DAOS引擎稳定性和获取效率（E3SM 56KB元数据）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsYytm8dIcxUXuLH3M6s10T5PIgBlrvDDKwcFjiaTascj7uK2jtOotFPA/640?wx_fmt=png&from=appmsg)图17：WarpX中稳定时间占执行时间的百分比
- 5.  [内存技术引领计算架构重大变革](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496350&idx=1&sn=4808a2a884ead67b72a4aa0fce589c76&chksm=ce882995f9ffa0839fa29864c95650f9ba7e53ef6113302ab3705f2ff5bd6443e9a8c03ff399&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts5KpbMFA9sjbK6omYn2iaaH4EEQJ2aCY4yP5P4y5C1KzuAp8a9xHU4oA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   **作者**：Ranjan Sarpangala Venkatesh，Greg Eisenhauer，Norbert Podhorszki，Dmitry Ganyushin，Scott Klasky，Ada Gavrilovska
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsm4UdWdVFhicyJGyfpVunwBBbPibfL1U5DlkLibIMACmzzbv91QLD6ZIEw/640?wx_fmt=png&from=appmsg)图1：ADIOS元数据时间相对于总体I/O时间的成本递增趋势
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts4yBZKvUI9KlM7e70aRBTw3BtDNz4piagVFS68fhwoW6bfAVkzzOJaibw/640?wx_fmt=png&from=appmsg)图2：ADIOS - POSIX引擎示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtseYL9mmlDOy1eCWGZTytXkJ45KUDMOsTjY2rx2EQdCDkLPnRav98THA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsYXCyH7f0Z0fzRn6D1aRhkeMIqpo80iaS34AOohr2Lx9dv4cLGj6R62A/640?wx_fmt=png&from=appmsg)图4：设计空间布局图
- 在ADIOS中，每个读取者都需要从每个写入者获取元数据。我们考虑了两种使用异步Get()的方法（因为同步Get()对于大量写入者来说太慢）。第一种方法是并发方法，每个读取者同时访问元数据。第二种方法是任务委托给读取者排名0，然后它将元数据广播给所有其他读取者。在并发方法中，如果有M个写入者和N个读取者，元数据获取需要M × N组完整的ADIOS元数据读取。而委托方法仅需要M组完整的ADIOS元数据读取，接着是N次MPI Bcast操作。图5显示了使用DAOS KV对象时，224个写入者和不断增加的读取者数量下的元数据获取时间。显然，并发方法并不具备可扩展性。使用委托方法时，MPI Bcast随着读取者数量的成本增加远小于并发访问引起的减速。因此，在设计和实现DAOS元数据引擎时，我们已纳入读取者侧的委托机制。DAOS数组也有类似的权衡，因此在设计和实现时也纳入了读取者侧的委托。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsgoicP0SYcwunia7QE1rYB0vaupdibPmQwtpONxTJNd6gI3oaFddYEgkrg/640?wx_fmt=png&from=appmsg)图5：比较使用DAOS KV实现的“每个Rank读取”与“Rank 0读取 + MPI\_Bcast”方法的性能（注意：总元数据量保持不变，尽管读取Rank数量增加）
- 在引擎初始化阶段，写入者排名0负责创建一个DAOS KV对象，并将其对象ID广播给所有其他排名，此过程仅需执行一次。在每个时间步结束时，每个写入者会利用daos\_kv\_put()函数将其元数据存储为一个独特的键值条目，其中键的格式为"StepN-RankID"，而对应的值则是元数据缓冲区。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsFGJM65DR12PQ6UEsE2Zw6oqNnCB5hpNmFPlPoibtZnJia38iaIY1mrSPA/640?wx_fmt=png&from=appmsg)图6：ADIOS DAOS-KV引擎：每个写入者的元数据以键值对形式存储在单个对象中
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtslRf8GTa0FgZoMPDHNElKK93Mdz14JzJKDWP65P5dY8aCNndT4YkhZw/640?wx_fmt=png&from=appmsg)图7：ADIOS DAOS-Array引擎：每个写入者的元数据作为区段存储在单个数组中
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsz2en4j0Xbhgm9Kf8cQucmiap6n9Mmiar49PPuKpD3zaLicJnhicqtBeQNw/640?wx_fmt=png&from=appmsg)图8：E3SM中不同DAOS引擎在56KB元数据下的稳定时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsSHzkSHQpaRtWQAvibGd8Aj3OBibqUx1asUDlGnzoD7NjFiaoDluKDdjIg/640?wx_fmt=png&from=appmsg)图9：E3SM中不同DAOS引擎在56KB元数据下的获取时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsRmwsQZbtORBYPmGDcfyob4TeL7OnMS3Xic0JpOyeETA8EAfjicXTkkYQ/640?wx_fmt=png&from=appmsg)图10：小型元数据（5KB）情况下不同DAOS引擎的稳定时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsrAORxUsTMNesftKdy2nfwozUTAd7LI7JxGyK8Uea5VBGiaJcP3vq8TA/640?wx_fmt=png&from=appmsg)图11：对齐的5KB和56KB元数据大小下daos\_array\_write()时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts6O8fJCgMiaYCgwKiaBmiclIzGbKsYR2RMDAjfOZUsLeqicsAB0pN49EEdA/640?wx_fmt=png&from=appmsg)图12：小型元数据（5KB）情况下不同DAOS引擎的获取时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsQ0hTbdqjic7iaRwX9qDxnd3t2k27du91WYoc7c1FVCOwKMwg7nv9ic6Ow/640?wx_fmt=png&from=appmsg)图13：不同元数据大小下不同DAOS引擎的端到端传输时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsS5fsRpoTORZxWrQfslKaXicicMict6LIdBK8e41WsplbNApSnAYCPiawdg/640?wx_fmt=png&from=appmsg)图14：使用64个写入Rank时，有无DAOS快照的稳定时间对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxts33Wib8ibulyjSf4oqU0N48Zqibg0fFia38ROQaLrVN5bxYDbcg4ibEMX5ibg/640?wx_fmt=png&from=appmsg)图15：评估增加步数对E3SM每个时间步长稳定时间和获取时间的影响（56KB元数据）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtscMCEbFnNQickgmia4pSGDbIiahWGrrrRxBfbexaKAAAhBAiaeMm5CRyKIg/640?wx_fmt=png&from=appmsg)图16：使用每字节成本测量，随着Rank数量增加的DAOS引擎稳定性和获取效率（E3SM 56KB元数据）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9aIfyuB6WDdmtqKWBBSxtsYytm8dIcxUXuLH3M6s10T5PIgBlrvDDKwcFjiaTascj7uK2jtOotFPA/640?wx_fmt=png&from=appmsg)图17：WarpX中稳定时间占执行时间的百分比
- 5.  [内存技术引领计算架构重大变革](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496350&idx=1&sn=4808a2a884ead67b72a4aa0fce589c76&chksm=ce882995f9ffa0839fa29864c95650f9ba7e53ef6113302ab3705f2ff5bd6443e9a8c03ff399&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
