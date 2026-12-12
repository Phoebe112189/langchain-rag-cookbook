---
eid: f9dc52584fde8914901f97b7c80709dbeaf64bc4
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
谷歌TPU典配：3D Torus+DCN多层组网+OCS 支撑超大规模低时延


数据中心4件套（存储、网络、SSD、服务器）全解系列PPT和PDF姊妹篇已全部发布，[更新预告：AI 超节点基础知识全解（精编版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650765144&idx=1&sn=9f2e5bf01d58d5cc02281c890d3a7d11&scene=21#wechat_redirect)即将发布。请通过“架构师技术全店资料打包汇总(全)”获取（之前购买过的读者，从打包链接或微店留言免费获取）。

——以下正文——

谷歌 TPU 通过**Scale Up（纵向扩展，机柜 / SuperPod 内）** 与**Scale Out（横向扩展，跨 SuperPod / 数据中心）** 双层策略，结合**3D Torus（含 Twisted 变体）** 高带宽互联与**DCN（数据中心网络）+OCS（光电路交换）** 弹性组网，构建了从单机柜 64 芯片到十万级全域集群的高效算力体系，支撑万亿参数大模型训练与超大规模推理。

*   **Scale Up：在单个计算域（机柜 / SuperPod）内，通过芯片间高速直连扩展算力，追求低延迟、高带宽、无阻塞的通信性能，是大模型分布式训练的核心底座**

*   **Scale Out：跨多个计算域（多 SuperPod / 楼宇 / 数据中心），通过 DCN 与 OCS 动态互联，实现算力的弹性扩展与全局调度，满足超大规模任务与容错需求**

*   **3D Torus：三维环面拓扑，每颗 TPU 芯片在 X/Y/Z 三个维度各连接 2 个邻居（共 6 个端口），并通过 “环绕链路（wrap-around）” 形成闭环，具有网络直径小、二分带宽高、路由简单的优势；Twisted 3D Torus 通过长距离跳线进一步提升对剖带宽**

*   **DCN（Data Center Network）：数据中心网络，采用 Tor/Leaf/Spine 分层架构，配合 OCS 实现跨 Pod 的非阻塞互联与动态重构。**


1. 基于 3D Torus 拓扑，谷歌 TPU 多链路 Scale up 扩展


基础构建单元：

*   POD 集群：集群由 144 个 64 卡机柜组成，总计 144 机柜\*64 卡\=9216 颗 TPU芯片，整体集群即为谷歌的 ICI POD。

*   64 卡机柜：单机柜包含 16 个 TPU 托盘，每个托盘包含 4 颗 TPU。

*   TPU 芯片（Ironwood V7）：


✓ Scale up I/O 端口：每颗 TPU 配置 6 个 I/O 端口。

✓ 单向带宽：每个 I/O 端口提供 800Gbps 带宽。

✓ 芯片双向互联速率：800Gbps\*2\*6/8=4.8TB/s。

POD 内部互联：3D Torus 拓扑与 I/O 端口分配：

*   在每个 64 卡机柜内部，TPU 芯片采用 3D Torus 拓扑结构实现超高带宽芯片间互联。


✓ 64 卡总 I/O 端口数\=64 卡\*6 端口\=384 端口。

✓ 96 个 I/O 端口通过光模块+OCS 连接 Rack 外 TPU。

✓ 128 个 I/O 端口通过 PCB 内部走线连接板上相邻 TPU。

✓ 160 个 I/O 端口通过铜缆/AOC 与柜内不同板 TPU 连接。


2\. TPU Scale out：DCN 多层组网\+ OCS 支撑超大规模低时延互联

接入层：64 卡机柜与计算托盘

*   计算托盘：每个计算托盘集成 4 颗 TPU。

*   CDFP 端口：每个计算托配置 4 个 CDFP PCIe 端口。

*   机柜网络接入：TPU 通过 CDFP PCIe 与 CPU 托盘连接，再通过 CPU 托盘中网卡上行与机柜内 Tor 交换机互联。


汇聚层：9216 ICI POD 构成网络基本模块，处理 POD 流量汇聚

*   POD 规模：144 个 64 卡机柜组成一个 9216 ICI POD。

*   TOR 交换机：该 POD 使用 288 台 12.8T TOR 交换机提供接入服务。288 台TOR 交换机采取水平分拆策略，50%端口下行连接到 144 个机柜，50%的端口上行连接到上层 Leaf 交换机。


核心层：4 个 ICI POD 组成一个聚合模块，是核心流量转发的主体

*   Leaf/Spine 组：每个聚合模块（AB）包含 4 组 Spine/Leaf 交换机，用于连接AB 内的 4 个 ICI POD：


✓ 每组含 4 台 25.6T Spine 交换机和 4 台 25.6T Leaf 交换机。

*   Leaf 交换机：576 台 25.6T Leaf 负责聚合模块内的流量汇聚：


✓ 50%端口下行连接到 4 个 POD 内 1152 台 TOR 交换机。

✓ 50%端口上行连接到 Spine 交换机将流量转发给核心层。

*   Spine 交换机：负责提供 Leaf 交换机所需的上行带宽：


✓ 50%端口用于聚合模块内的 Leaf 交换机连接。

✓ 50%端口预留给跨聚合模块的互联，即到顶层 OCS 系统。


集群互联层：4 个聚合模块（AB）共 147456 颗 TPU 构成了整个大规模集群，通过 OCS 实现全局，动态互联：

*   OCS 数量和端口：谷歌使用 64 台 300\*300 端口 OCS 将 2304 台 Spine交换机（4 个 AB 模块总 Spine 数量）连接起来。每台 OCS 使用 288 个输入端口和 288 个输出端口。
