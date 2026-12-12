# 删除报告：_论文_利用RDMA技术提升Azure存储能力.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_利用RDMA技术提升Azure存储能力.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__RDMA_Azure__1961dd4c.md

## 统计
- 原始行数: 620
- 正则后行数: 594
- 最终行数: 594
- 正则删除行数(估算): 16
- LLM二次删除行数: 0
- 最终删除行数(估算): 16
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picRoh90LblUwILBwDOUNTWtsSsZicYicI5IbRVNdN35oyBAOtUEXfMqibcmZN4bWtVibssL16KDFv2Tug/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtuOfl87GxmvmrNnHR4yLLQhEkfDq58ic9nznEC3f1aZdnyibSpl0GFzWA/640?wx_fmt=png&from=appmsg)图1：2023年1月18日至2月16日期间，Azure所有公共区域的流量统计数据。该数据通过收集所有顶部机架交换机（ToR）服务器端口上的交换机计数器来测量。结果显示，大约70%的流量采用了RDMA技术。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtWKxNKic6JAp7zyboqZEMxHQ1e2Kz4WhePDqVmJ2ZOYz4qkeGMsydBpA/640?wx_fmt=png&from=appmsg)图2：Azure区域的网络架构设计概览
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtZgzJncZibdliaR3wicMI8lFTFHZyHfFLic0hfKQnpGZRNqtXQib6TAoflYg/640?wx_fmt=png&from=appmsg)图3：Azure存储系统的高层架构示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtxcCZ2nFdEkDkbsTOLzUy1V5uaogbQ0vooZ47swl8Z9K4CHHoY5Iicwg/640?wx_fmt=png&from=appmsg)图4：Azure存储后端网络栈的详细结构
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtNKD9k13WRpzzJOgPEpQ1ibyMtgc3nOkqOb3EgiazZkJa7liaPfJV1clKQ/640?wx_fmt=png&from=appmsg)图5：sK-RDMA的数据流示意图。图中蓝色箭头代表控制消息，红色箭头代表数据消息。箭头的宽度则直观地表示了数据的大小。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWt3bEJRNUtqWttvuY9Se5oicodOLtJB1xcmfzrPB1otfJGUzUibpxTLawQ/640?wx_fmt=png&from=appmsg)图6：RDMA Estats的测量点展示。包括四个NIC时间戳和两个主机时间戳。蓝色箭头表示PCIe事务，红色箭头表示网络传输，箭头宽度同样反映了数据的大小。
- RDMA Estats不仅收集常规的计数器数据（如发送/接收字节数和NACK数量），还提供了每个RDMA操作的细粒度延迟分解。具体而言，请求方NIC会在工作队列元素（WQE，Work Queue Element）穿越传输管道的过程中，在多个测量点记录时间戳。当接收到响应（ACK或读取响应）时，NIC则会在接收管道中的相应测量点再次记录时间戳（如图6所示）。在Azure环境中实施RDMA Estats时，我们定义了以下关键测量点：
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtGX9d4egicfAqhm2hVUGFibllD9ceiaeU3nMdXupwBTcBbI5EBxVxlsicFQ/640?wx_fmt=png&from=appmsg)图7：存储租户存储服务器的平均CPU使用率对比图。结果已标准化为最大CPU使用率，图中展示了在RDMA与TCP之间切换流量时的情况。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtqDicCM2Xibtic958icTebicuibInf8ZN8uJ1SaNKiagdMcuFv538vtV4JAwCg/640?wx_fmt=png&from=appmsg)图8：测试集群中存储后端流量的消息完成时间测量结果。为便于比较，结果已标准化为最大消息完成时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWthNgib5Q6erPWiaRbqxM7hBPI3iaDPPPP6YkGnNEmBIwUf7wsQaAR7XRqw/640?wx_fmt=png&from=appmsg)图9：主机域的平均CPU使用率图表。同样，结果已根据最大值进行标准化处理。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtE14E5CF9ib77TqoU4go0JlvbftL6fAAIn9IMAoTXHpYB8ibN5YiauFOUA/640?wx_fmt=png&from=appmsg)图10：展示了在2022年2月22日至2023年2月22日期间，一种类型的SSD在所有Azure公共区域的平均访问延迟。图中将RDMA的结果标准化为相应的TCP结果，以便进行直观对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtZsxSmphAqC9cybAIuTI2egiaMkBIEJNerOk99Ob3v6oNKibbqINZfC4g/640?wx_fmt=png&from=appmsg)图11：测量并对比了测试集群中不同方案下的第99百分位消息完成时间。
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picRoh90LblUwILBwDOUNTWtsSsZicYicI5IbRVNdN35oyBAOtUEXfMqibcmZN4bWtVibssL16KDFv2Tug/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtuOfl87GxmvmrNnHR4yLLQhEkfDq58ic9nznEC3f1aZdnyibSpl0GFzWA/640?wx_fmt=png&from=appmsg)图1：2023年1月18日至2月16日期间，Azure所有公共区域的流量统计数据。该数据通过收集所有顶部机架交换机（ToR）服务器端口上的交换机计数器来测量。结果显示，大约70%的流量采用了RDMA技术。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtWKxNKic6JAp7zyboqZEMxHQ1e2Kz4WhePDqVmJ2ZOYz4qkeGMsydBpA/640?wx_fmt=png&from=appmsg)图2：Azure区域的网络架构设计概览
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtZgzJncZibdliaR3wicMI8lFTFHZyHfFLic0hfKQnpGZRNqtXQib6TAoflYg/640?wx_fmt=png&from=appmsg)图3：Azure存储系统的高层架构示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtxcCZ2nFdEkDkbsTOLzUy1V5uaogbQ0vooZ47swl8Z9K4CHHoY5Iicwg/640?wx_fmt=png&from=appmsg)图4：Azure存储后端网络栈的详细结构
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtNKD9k13WRpzzJOgPEpQ1ibyMtgc3nOkqOb3EgiazZkJa7liaPfJV1clKQ/640?wx_fmt=png&from=appmsg)图5：sK-RDMA的数据流示意图。图中蓝色箭头代表控制消息，红色箭头代表数据消息。箭头的宽度则直观地表示了数据的大小。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWt3bEJRNUtqWttvuY9Se5oicodOLtJB1xcmfzrPB1otfJGUzUibpxTLawQ/640?wx_fmt=png&from=appmsg)图6：RDMA Estats的测量点展示。包括四个NIC时间戳和两个主机时间戳。蓝色箭头表示PCIe事务，红色箭头表示网络传输，箭头宽度同样反映了数据的大小。
- RDMA Estats不仅收集常规的计数器数据（如发送/接收字节数和NACK数量），还提供了每个RDMA操作的细粒度延迟分解。具体而言，请求方NIC会在工作队列元素（WQE，Work Queue Element）穿越传输管道的过程中，在多个测量点记录时间戳。当接收到响应（ACK或读取响应）时，NIC则会在接收管道中的相应测量点再次记录时间戳（如图6所示）。在Azure环境中实施RDMA Estats时，我们定义了以下关键测量点：
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtGX9d4egicfAqhm2hVUGFibllD9ceiaeU3nMdXupwBTcBbI5EBxVxlsicFQ/640?wx_fmt=png&from=appmsg)图7：存储租户存储服务器的平均CPU使用率对比图。结果已标准化为最大CPU使用率，图中展示了在RDMA与TCP之间切换流量时的情况。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtqDicCM2Xibtic958icTebicuibInf8ZN8uJ1SaNKiagdMcuFv538vtV4JAwCg/640?wx_fmt=png&from=appmsg)图8：测试集群中存储后端流量的消息完成时间测量结果。为便于比较，结果已标准化为最大消息完成时间。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWthNgib5Q6erPWiaRbqxM7hBPI3iaDPPPP6YkGnNEmBIwUf7wsQaAR7XRqw/640?wx_fmt=png&from=appmsg)图9：主机域的平均CPU使用率图表。同样，结果已根据最大值进行标准化处理。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtE14E5CF9ib77TqoU4go0JlvbftL6fAAIn9IMAoTXHpYB8ibN5YiauFOUA/640?wx_fmt=png&from=appmsg)图10：展示了在2022年2月22日至2023年2月22日期间，一种类型的SSD在所有Azure公共区域的平均访问延迟。图中将RDMA的结果标准化为相应的TCP结果，以便进行直观对比
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picRoh90LblUwILBwDOUNTWtZsxSmphAqC9cybAIuTI2egiaMkBIEJNerOk99Ob3v6oNKibbqINZfC4g/640?wx_fmt=png&from=appmsg)图11：测量并对比了测试集群中不同方案下的第99百分位消息完成时间。
- [阅读原文](javascript:;)
