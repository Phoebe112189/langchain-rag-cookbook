# 删除报告：_Meta_Tectonic文件系统_超大规模下的效率优化（论文）.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_Meta_Tectonic文件系统_超大规模下的效率优化（论文）.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Meta_Tectonic__b04c5adb.md

## 统计
- 原始行数: 476
- 正则后行数: 444
- 最终行数: 444
- 正则删除行数(估算): 19
- LLM二次删除行数: 0
- 最终删除行数(估算): 19
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibNEe2wENTLr9evalf9xynFTrZwvxF7ovSm6k7FbzyLCUmE6ALh9sMWQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- **参考阅读**：[【Meta】Tectonic文件系统：超大规模下的效率优化（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502102&idx=1&sn=4101dd38e00a09b405647d0d7e210d55&scene=21#wechat_redirect)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeib8K6qCiaZLHf9uutCtkiaG3hphRmgghysWiaG1lxaplQ2W3CCWQx0fa7aQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeib8p4QJxibqKRYgHeoBzNlXibXRYKLC6EeIdc1stjOy9pLZPgxl55ficrAA/640?wx_fmt=png&from=appmsg)图1：Tectonic在数据中心内部提供持久化且具备容错能力的存储解决方案。每个租户均拥有一个或多个独立的命名空间，并可实现地理复制功能。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibgZFAqTtzvcjOLKrqg7GPWxg3NWxyBcUMH9gp5ZfFgHibfBZcaViamtBw/640?wx_fmt=png&from=appmsg)图2：Tectonic架构概览。图中箭头代表网络调用流程。Tectonic将文件系统的元数据保存于键值存储中。除Chunk和Metadata Store组件外，其余所有组件均设计为无状态。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibaKiaIRzcNicl49zIt5WRw5833vqP41zq9SOhpAImcaYwC58u2hiaTC9icw/640?wx_fmt=png&from=appmsg)表1：Tectonic的分层元数据架构设计。其中，dirname和filename为应用程序所暴露的字符串信息；而dir\_id、file\_id和block\_id则作为内部对象引用。为提升更新效率，大多数映射关系已进行展开处理。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibXLOwvszicVpDgW9pYfqR06oSa00Viblia2LY3aj23N1iavW7IibaPGR7JibA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibmH8suMe2mJXOEdTVc90e9FMc279TCmIuENeAiamjd1jTKokqcUxicwYA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibcT5sV9RialicibzDfty5Gwk2vncsJbl6ibKA7fVq3ZnpQDgEVrqWOO1kMQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibVNUJ76EkMiaRrp6wZsaPicoS0TNoCIEDic96kTSxYCCnXYunjDzpmo6SA/640?wx_fmt=png&from=appmsg)表2：多租户Tectonic生产集群的统计数据汇总。其中，文件和块的计数单位均为十亿。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibVnEKjiaUsDYanVyia5o3jC3Fc14qaTYuZj8iaS2AIVTc7NrsaCZJnWJibg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibhwicm6PYNw4VkZRVlHuZoG6pq2YibNGF6ROPK04vx90dKt10QicExlRzA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibicyw1yRMjJWvxUT3E7EsWO1brXw0U4JHclY9TkCEqdvne1n9N6hLPjQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibBSh2UReSZBUduUrkqzlksBaAbz5ZUYD5ox0iakyGXxibdRoZIOiaPuGAw/640?wx_fmt=png&from=appmsg)
- **管理重建负载。**RS编码数据可以采用连续存储方式，其中一个数据块被划分为多个小块，这些小块依次连续写入存储节点；也可以采用条带化存储（striped）方式，其中数据块被分割成更小的单元，并按轮询方式分布到多个存储节点上 \[51\]。由于Tectonic采用的是连续RS编码，且大多数读取操作的数据量小于一个块的大小，因此读取操作通常是直接的：无需进行RS重建，仅需一次硬盘IO操作即可完成。而重建读取操作则需要比直接读取多10倍的IO操作（例如，对于RS(10,4)编码）。虽然这种情况较为普遍，但很难准确预测需要重建的读取操作所占的比例，因为重建操作不仅可能由硬件故障触发，还可能因节点超载而触发。我们发现，如果这种资源需求的波动未得到有效控制，可能会引发级联故障，进而影响系统的可用性和性能。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibNEe2wENTLr9evalf9xynFTrZwvxF7ovSm6k7FbzyLCUmE6ALh9sMWQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- **参考阅读**：[【Meta】Tectonic文件系统：超大规模下的效率优化（演讲）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502102&idx=1&sn=4101dd38e00a09b405647d0d7e210d55&scene=21#wechat_redirect)  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeib8K6qCiaZLHf9uutCtkiaG3hphRmgghysWiaG1lxaplQ2W3CCWQx0fa7aQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeib8p4QJxibqKRYgHeoBzNlXibXRYKLC6EeIdc1stjOy9pLZPgxl55ficrAA/640?wx_fmt=png&from=appmsg)图1：Tectonic在数据中心内部提供持久化且具备容错能力的存储解决方案。每个租户均拥有一个或多个独立的命名空间，并可实现地理复制功能。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibgZFAqTtzvcjOLKrqg7GPWxg3NWxyBcUMH9gp5ZfFgHibfBZcaViamtBw/640?wx_fmt=png&from=appmsg)图2：Tectonic架构概览。图中箭头代表网络调用流程。Tectonic将文件系统的元数据保存于键值存储中。除Chunk和Metadata Store组件外，其余所有组件均设计为无状态。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibaKiaIRzcNicl49zIt5WRw5833vqP41zq9SOhpAImcaYwC58u2hiaTC9icw/640?wx_fmt=png&from=appmsg)表1：Tectonic的分层元数据架构设计。其中，dirname和filename为应用程序所暴露的字符串信息；而dir\_id、file\_id和block\_id则作为内部对象引用。为提升更新效率，大多数映射关系已进行展开处理。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibXLOwvszicVpDgW9pYfqR06oSa00Viblia2LY3aj23N1iavW7IibaPGR7JibA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibmH8suMe2mJXOEdTVc90e9FMc279TCmIuENeAiamjd1jTKokqcUxicwYA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibcT5sV9RialicibzDfty5Gwk2vncsJbl6ibKA7fVq3ZnpQDgEVrqWOO1kMQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibVNUJ76EkMiaRrp6wZsaPicoS0TNoCIEDic96kTSxYCCnXYunjDzpmo6SA/640?wx_fmt=png&from=appmsg)表2：多租户Tectonic生产集群的统计数据汇总。其中，文件和块的计数单位均为十亿。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibVnEKjiaUsDYanVyia5o3jC3Fc14qaTYuZj8iaS2AIVTc7NrsaCZJnWJibg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibhwicm6PYNw4VkZRVlHuZoG6pq2YibNGF6ROPK04vx90dKt10QicExlRzA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibicyw1yRMjJWvxUT3E7EsWO1brXw0U4JHclY9TkCEqdvne1n9N6hLPjQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picFzSXSeHHtkldpuxIqnkeibBSh2UReSZBUduUrkqzlksBaAbz5ZUYD5ox0iakyGXxibdRoZIOiaPuGAw/640?wx_fmt=png&from=appmsg)
- **管理重建负载。**RS编码数据可以采用连续存储方式，其中一个数据块被划分为多个小块，这些小块依次连续写入存储节点；也可以采用条带化存储（striped）方式，其中数据块被分割成更小的单元，并按轮询方式分布到多个存储节点上 \[51\]。由于Tectonic采用的是连续RS编码，且大多数读取操作的数据量小于一个块的大小，因此读取操作通常是直接的：无需进行RS重建，仅需一次硬盘IO操作即可完成。而重建读取操作则需要比直接读取多10倍的IO操作（例如，对于RS(10,4)编码）。虽然这种情况较为普遍，但很难准确预测需要重建的读取操作所占的比例，因为重建操作不仅可能由硬件故障触发，还可能因节点超载而触发。我们发现，如果这种资源需求的波动未得到有效控制，可能会引发级联故障，进而影响系统的可用性和性能。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
