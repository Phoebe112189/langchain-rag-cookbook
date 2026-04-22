# 删除报告：两篇论文_面向AI_ML集群的高性能网络传输协议优化研究.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/两篇论文_面向AI_ML集群的高性能网络传输协议优化研究.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__AI_ML__3c558772.md

## 统计
- 原始行数: 226
- 正则后行数: 209
- 最终行数: 209
- 正则删除行数(估算): 27
- LLM二次删除行数: 0
- 最终删除行数(估算): 27
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibrvNXaVOSt9WbAnm4BB8IdIH5AIhVfr9GgmUAGgRB0dXQLVGYsMqwDrCm0ibAR7rSqBBFrTL7DSMA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- FASTFLOW: Flexible Adaptive Congestion Control for High-Performance Datacenters   
- 发表时间：2024年9月20日         
- FASTFLOW是一种基于发送端的拥塞控制算法，旨在解决上述问题，实现高性能和公平性。关键特性：   
- *   低内存占用：内存占用很小，每个流只需存储19字节，便于在网卡上实现。   
- *   实际部署和评估：在实际数据中心环境中部署和评估FASTFLOW，验证其在真实场景下的性能和可扩展性。          
- 关于FASTFLOW的常见问题          
- FASTFLOW是一种专为高性能数据中心设计的拥塞控制算法。它是一种基于发送端的算法，运行在有损以太网上，旨在解决机器学习工作负载带来的网络拥塞挑战。          
- *   快速响应：快速检测和响应网络拥塞，最大程度地减少延迟和数据包丢失。   
- *   易于部署：依赖于广泛可用的网络功能，无需复杂的硬件支持或配置。          
- FASTFLOW结合使用ECN标记和往返时间（RTT）测量来检测拥塞。ECN标记提供快速拥塞信号，而RTT测量提供更详细的队列信息。这种双重机制使FASTFLOW能够快速准确地响应网络拥塞。          
- *   快速适应：当发生数据包丢失时，快速调整拥塞窗口大小，以匹配可用带宽。          
- STrack: A Reliable Multipath Transport for AI/ML Clusters 
- **一、问题背景**现今，AI/ML集群广泛采用InfiniBand作为网络技术。然而，为降低成本并实现更大规模，基于以太网的技术如RoCEv2开始被采用。尽管RoCEv2在传统云环境中表现出低延迟和高吞吐的优势，但在AI/ML集群中，标准RoCEv2存在限制：   
- **三、性能评估**          通过大量仿真实验，STrack在合成工作负载和集体工作负载方面均优于RoCEv2。   
- *   无需高级交换机功能：STrack不依赖于数据包修剪、回传或网络内遥测等高级交换机功能，易于部署。          
- 关于STrack的常见问题解答          
- STrack是一种新型的硬件卸载可靠传输协议，旨在通过重新思考传输层的关键方面来提高AI/ML工作负载的性能。它通过结合自适应负载均衡算法和基于RTT的多位拥塞指示器，协同优化拥塞控制和负载均衡，以精确调整拥塞窗口。此外，STrack还支持在多路径环境中进行硬件加速的乱序交付、选择性重传和快速丢包恢复。          
- STrack使用出口标记的ECN作为拥塞信号，用于自适应数据包喷洒算法，而不是将数据包均匀分布在多个路径上的盲目数据包喷洒。STrack保留一个简单的位图来记录经历过ECN标记的熵值，作为拥塞状态。当ACK返回时没有ECN标记，则使用该熵值来计时下一个新数据包。如果ACK返回时带有ECN标记，则在位图的相应位置进行标记。下一个未标记的熵值以循环方式用于计时新数据包。             
- STrack采用发送方拥塞控制来处理结构拥塞和最后一跳incast问题。STrack使用基于窗口的算法来处理跨路径的拥塞，并与自适应负载均衡方案协同工作。当出现拥塞时，ECN会在数据包位于出口处、离开拥塞队列时对其进行标记。这为我们提供了即将发生拥塞的早期指示。发送方会避开带有ECN标记的熵值。与DCQCN不同，带有ECN标记的数据包不一定会导致STrack缩小其窗口。STrack的拥塞控制使用来自不同路径的瞬时RTT样本的平均RTT来决定是否应该缩小拥塞窗口。只有当平均RTT超过阈值（即目标排队延迟）时，STrack才会缩小拥塞窗口。          
- *   更好的可扩展性：STrack可以更好地适应大规模AI/ML集群的需求。          
- **STrack适用于哪些场景？**   
- *   大数据分析          
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibrvNXaVOSt9WbAnm4BB8IdIH5AIhVfr9GgmUAGgRB0dXQLVGYsMqwDrCm0ibAR7rSqBBFrTL7DSMA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- FASTFLOW: Flexible Adaptive Congestion Control for High-Performance Datacenters   
- 发表时间：2024年9月20日         
- FASTFLOW是一种基于发送端的拥塞控制算法，旨在解决上述问题，实现高性能和公平性。关键特性：   
- *   低内存占用：内存占用很小，每个流只需存储19字节，便于在网卡上实现。   
- *   实际部署和评估：在实际数据中心环境中部署和评估FASTFLOW，验证其在真实场景下的性能和可扩展性。          
- 关于FASTFLOW的常见问题          
- FASTFLOW是一种专为高性能数据中心设计的拥塞控制算法。它是一种基于发送端的算法，运行在有损以太网上，旨在解决机器学习工作负载带来的网络拥塞挑战。          
- *   快速响应：快速检测和响应网络拥塞，最大程度地减少延迟和数据包丢失。   
- *   易于部署：依赖于广泛可用的网络功能，无需复杂的硬件支持或配置。          
- FASTFLOW结合使用ECN标记和往返时间（RTT）测量来检测拥塞。ECN标记提供快速拥塞信号，而RTT测量提供更详细的队列信息。这种双重机制使FASTFLOW能够快速准确地响应网络拥塞。          
- *   快速适应：当发生数据包丢失时，快速调整拥塞窗口大小，以匹配可用带宽。          
- STrack: A Reliable Multipath Transport for AI/ML Clusters 
- **一、问题背景**现今，AI/ML集群广泛采用InfiniBand作为网络技术。然而，为降低成本并实现更大规模，基于以太网的技术如RoCEv2开始被采用。尽管RoCEv2在传统云环境中表现出低延迟和高吞吐的优势，但在AI/ML集群中，标准RoCEv2存在限制：   
- **三、性能评估**          通过大量仿真实验，STrack在合成工作负载和集体工作负载方面均优于RoCEv2。   
- *   无需高级交换机功能：STrack不依赖于数据包修剪、回传或网络内遥测等高级交换机功能，易于部署。          
- 关于STrack的常见问题解答          
- STrack是一种新型的硬件卸载可靠传输协议，旨在通过重新思考传输层的关键方面来提高AI/ML工作负载的性能。它通过结合自适应负载均衡算法和基于RTT的多位拥塞指示器，协同优化拥塞控制和负载均衡，以精确调整拥塞窗口。此外，STrack还支持在多路径环境中进行硬件加速的乱序交付、选择性重传和快速丢包恢复。          
- STrack使用出口标记的ECN作为拥塞信号，用于自适应数据包喷洒算法，而不是将数据包均匀分布在多个路径上的盲目数据包喷洒。STrack保留一个简单的位图来记录经历过ECN标记的熵值，作为拥塞状态。当ACK返回时没有ECN标记，则使用该熵值来计时下一个新数据包。如果ACK返回时带有ECN标记，则在位图的相应位置进行标记。下一个未标记的熵值以循环方式用于计时新数据包。             
- STrack采用发送方拥塞控制来处理结构拥塞和最后一跳incast问题。STrack使用基于窗口的算法来处理跨路径的拥塞，并与自适应负载均衡方案协同工作。当出现拥塞时，ECN会在数据包位于出口处、离开拥塞队列时对其进行标记。这为我们提供了即将发生拥塞的早期指示。发送方会避开带有ECN标记的熵值。与DCQCN不同，带有ECN标记的数据包不一定会导致STrack缩小其窗口。STrack的拥塞控制使用来自不同路径的瞬时RTT样本的平均RTT来决定是否应该缩小拥塞窗口。只有当平均RTT超过阈值（即目标排队延迟）时，STrack才会缩小拥塞窗口。          
- *   更好的可扩展性：STrack可以更好地适应大规模AI/ML集群的需求。          
- **STrack适用于哪些场景？**   
- *   大数据分析          
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
