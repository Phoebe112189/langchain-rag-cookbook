---
eid: a60415578bb6
is_stale: false
matched_chains:
- optical:800G
- optical:光模块
priority: 8
publish_date: '2025-08-21'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eicFHAicbITuEsTVGC5fQVRzvVpM43MH1hr8OiaCboWIFgtBZqgrpBibYa708VbaSpuGNfjBqLibgo611g/0?wx_fmt=jpeg)

华为Cloud Matrix 384中需要多少光模块？
===========================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

这篇文章的内容是从今晚直播内容的PPT中截取出来的，PPT已经放到星球，有兴趣的朋友可以到星球查看。

PPT的内容，一是参考是华为Cloud Matrix 384的那篇论文，二是参考了申万宏源上的一个分析内容。

![image-20250821225658421](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicFHAicbITuEsTVGC5fQVRzvfLiaLGUPD1WnLbibaiccVRsgHBa0OmLribrWD0mHt26vNNMRGar3cibXtGA/640?wx_fmt=png&from=appmsg)

  

首先来看Cloud Matrix 384中的数据流，在信号和数据传输层面，CM384 包含三大通路：

![image-20250821224238464](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicFHAicbITuEsTVGC5fQVRzvPmlnLT0aR3SD2l2LuRzWoIBicdvrM35C0iaKRXRsFTicaPu85WvdzB8Yw/640?wx_fmt=png&from=appmsg)

  

1、UB 平面：作为超节点内部的核心扩展（Scale-Up）网络，它以非阻塞的全对全拓扑连接所有 NPU 和 CPU，每个昇腾 910C 提供 392GB/s 的单向带宽。UB 平面是实现大规模 TP/EP 和高效访问分布式内存池（用于缓存模型权重和 KVCache）的关键。

2、RDMA 平面：用于超节点间的横向扩展（Scale-Out）通信，采用 RoCE 协议以兼容标准的 RDMA 生态。该平面主要连接 NPU，用于在 Prefill 和 Decode 集群间高速传输 KV Cache，或支持跨超级节点的分布式训练。

3、VPC 平面：通过华为擎天 DPU 将超级节点接入更广泛的数据中心网络，处理管理、控制、持久化存储访问以及外部服务通信等任务。对于一个 AI 推理任务，其在 CM384 网络中的流转大致可抽象为：CPU 通过 VPC 平面读取内存/硬盘数据，通过 UB 平面将任务分发到各 NPU，NPU 进行计算，并通过 UB平面同步模型权重及 KV Cache，再通过 RDMA 平面与另一机柜间进行 KV Cache 交换。

![image-20250821223936187](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicFHAicbITuEsTVGC5fQVRzvAIU2Xnv6NhzTZYtkXEIDPUPwphGQhAqUECC2DJTRfBhXClp6WSWn2Q/640?wx_fmt=png&from=appmsg)

  

**PPT的内容比较详细，这篇文章我们就不展开讲了，只讲结论好了。**

首先，虽然CM384大家都说是纯光的互联，但其实也是有电互联的，这里的光互联是指Level 1和Level 2的UB Switch之间，用的是光互联，但一个节点内容的互联，还是用的电。这样很好理解，短距离没必要用光，成本高、功耗高。

对于Scale Up，我们计算两层UB Switch之间的光模块用量。

![image-20250821224601876](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicFHAicbITuEsTVGC5fQVRzvGKSUswIq8vO0KbrOTSYm8d4mKBfuA4zDGibqzNc1ZWaicvyTCvsZZKfA/640?wx_fmt=png&from=appmsg)

  

每台服务器内的每个 UB Switch 芯片，对外对应的带宽为 16×28GBps，总计 448GBps，换算成 Gb 则为 8×448Gbps。这意味着，每台服务器中的每个 UB Switch 芯片对应 8 个 400G 连接（光模块）；

而整台服务器共需使用 56 （7个UB Switch，每个UB Switch是8个400G连接）个 400G 光模块，或 28 个 800G 双通道光模块。由于无阻塞网络的第二层交换机侧也需要同等数量的模块，因此在 UB 网络系统中，每台服务器的 8 个 NPU 对应着 112 个 400G 光模块，或 56 个 800G 双通道光模块。

**也就是说，对于Scale Up来讲，NPU 与 400G 光模块的用量比例为 1:14，与 800G（2x400G） 光模块的用量比例为 1:7。**

再看Scale Out，12 个 Compute 机柜为一个 Cloud Matrix 节点，在此基础上复制扩容；假设 8 个节点，共 8 x 384 = 3072 GPU，按照胖树架构扩容，两层拓扑结构，Leaf网络 8 个交换节点。若继续扩容，总节点为 8 的倍数，需要增加 Spine 层网络。按照 2 层胖树架构推演，光模块需求比约在 1:4。

**也就是说，对于Scale Out来讲，NPU和400G光模块的用量比例是1:4。**

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84CTzMOdF96XA7Cw0EiaFGUt2V7spnIacg95Kp1QRlV7t2ia4R773ribxZCw/640?wx_fmt=png&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=webp)