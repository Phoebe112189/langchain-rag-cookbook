# 删除报告：_论文_优化元数据交换_通过DAOS提升ADIOS元数据I_O性能.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_论文_优化元数据交换_通过DAOS提升ADIOS元数据I_O性能.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_clean_reports/report__DAOS_ADIOS_I_O__d3924f97.md

## 统计
- 原始行数: 341
- 正则后行数: 330
- 最终行数: 330
- 正则删除行数(估算): 5
- LLM二次删除行数: 0
- 最终删除行数(估算): 5
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- *   **作者**：Ranjan Sarpangala Venkatesh，Greg Eisenhauer，Norbert Podhorszki，Dmitry Ganyushin，Scott Klasky，Ada Gavrilovska
- 在ADIOS中，每个读取者都需要从每个写入者获取元数据。我们考虑了两种使用异步Get()的方法（因为同步Get()对于大量写入者来说太慢）。第一种方法是并发方法，每个读取者同时访问元数据。第二种方法是任务委托给读取者排名0，然后它将元数据广播给所有其他读取者。在并发方法中，如果有M个写入者和N个读取者，元数据获取需要M × N组完整的ADIOS元数据读取。而委托方法仅需要M组完整的ADIOS元数据读取，接着是N次MPI Bcast操作。图5显示了使用DAOS KV对象时，224个写入者和不断增加的读取者数量下的元数据获取时间。显然，并发方法并不具备可扩展性。使用委托方法时，MPI Bcast随着读取者数量的成本增加远小于并发访问引起的减速。因此，在设计和实现DAOS元数据引擎时，我们已纳入读取者侧的委托机制。DAOS数组也有类似的权衡，因此在设计和实现时也纳入了读取者侧的委托。
- 在引擎初始化阶段，写入者排名0负责创建一个DAOS KV对象，并将其对象ID广播给所有其他排名，此过程仅需执行一次。在每个时间步结束时，每个写入者会利用daos\_kv\_put()函数将其元数据存储为一个独特的键值条目，其中键的格式为"StepN-RankID"，而对应的值则是元数据缓冲区。
- 5.  [内存技术引领计算架构重大变革](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496350&idx=1&sn=4808a2a884ead67b72a4aa0fce589c76&chksm=ce882995f9ffa0839fa29864c95650f9ba7e53ef6113302ab3705f2ff5bd6443e9a8c03ff399&scene=21#wechat_redirect)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- *   **作者**：Ranjan Sarpangala Venkatesh，Greg Eisenhauer，Norbert Podhorszki，Dmitry Ganyushin，Scott Klasky，Ada Gavrilovska
- 在ADIOS中，每个读取者都需要从每个写入者获取元数据。我们考虑了两种使用异步Get()的方法（因为同步Get()对于大量写入者来说太慢）。第一种方法是并发方法，每个读取者同时访问元数据。第二种方法是任务委托给读取者排名0，然后它将元数据广播给所有其他读取者。在并发方法中，如果有M个写入者和N个读取者，元数据获取需要M × N组完整的ADIOS元数据读取。而委托方法仅需要M组完整的ADIOS元数据读取，接着是N次MPI Bcast操作。图5显示了使用DAOS KV对象时，224个写入者和不断增加的读取者数量下的元数据获取时间。显然，并发方法并不具备可扩展性。使用委托方法时，MPI Bcast随着读取者数量的成本增加远小于并发访问引起的减速。因此，在设计和实现DAOS元数据引擎时，我们已纳入读取者侧的委托机制。DAOS数组也有类似的权衡，因此在设计和实现时也纳入了读取者侧的委托。
- 在引擎初始化阶段，写入者排名0负责创建一个DAOS KV对象，并将其对象ID广播给所有其他排名，此过程仅需执行一次。在每个时间步结束时，每个写入者会利用daos\_kv\_put()函数将其元数据存储为一个独特的键值条目，其中键的格式为"StepN-RankID"，而对应的值则是元数据缓冲区。
- 5.  [内存技术引领计算架构重大变革](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496350&idx=1&sn=4808a2a884ead67b72a4aa0fce589c76&chksm=ce882995f9ffa0839fa29864c95650f9ba7e53ef6113302ab3705f2ff5bd6443e9a8c03ff399&scene=21#wechat_redirect)
- [阅读原文](javascript:;)
