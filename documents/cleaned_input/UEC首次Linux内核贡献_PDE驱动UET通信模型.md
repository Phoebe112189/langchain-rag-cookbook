---
eid: 22be5da09dd0b432ae2aed88ce7a14661c292989
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
UEC首次Linux内核贡献：PDE驱动UET通信模型


Ultra Ethernet Transport（UET）是为人工智能（AI）和高性能计算（HPC）优化以太网性能的传输协议，其核心组件Packet Delivery Engine（PDE）通过Linux内核实现高效通信。2025年3月6日，Enfabrica工程师Nikolay Aleksandrov向net-next分支提交了PDE的内核驱动和软件模型。

Ultra Ethernet Consortium（UEC）成立于2023年7月，由AMD、Intel、Broadcom等90余家成员组成，旨在开发高性能以太网协议栈，应对AI和HPC的网络需求。传统以太网（如RoCE）受限于按序传递和ECMP静态分配，难以满足大规模集群的低延迟和高吞吐量要求。UET通过多路径包喷射、高级拥塞控制和灵活排序优化RDMA操作，支持100Gbps至1.6Tbps速率，保持IEEE 802.3兼容性。PDE是UET传输层的执行引擎，Nikolay的代码将其集成到Linux内核。

PDE协议栈定位

PDE在UET协议栈中位于传输层，与其他层协同工作。物理层采用FEC提供遥测数据（如UCR和MTBPE），链路层通过LLR实现无损传输和多路径调度，传输层负责路径选择和流量管理，软件层基于libfabric v2.0 API对接应用。PDE的实现分为内核驱动（drivers/net/ethernet/enfabrica/uet\_pde.c）和软件模型（net/uet/pde\_model.c），分别处理硬件交互和传输逻辑模拟。

PDE代码实现细节

Nikolay的补丁v2版本提交于2025年3月6日，邮件主题为“\[PATCH net-next v2\] net: ultra ethernet: introduce UET/PDE driver”，目前仍在审查中。内核驱动通过struct net\_device注册，与Enfabrica网卡协作，处理数据包收发，支持多路径传输。驱动利用硬件队列分发数据包，基于实时遥测数据优化路径选择。软件模型使用struct sk\_buff\_head管理队列，模拟排序和拥塞控制逻辑，确保兼容性。这一实现将UET的高性能特性嵌入内核。

PDE核心功能

*   多路径包喷射：PDE通过多路径包喷射将数据包动态分配到多个路径，突破ECMP限制。内核驱动利用网卡多队列实现分发，结合FEC和LLR数据选择最优路径，提升带宽利用率，适合AI集群的AllReduce操作。软件模型模拟这一过程，验证负载均衡效果。

*   灵活排序：UET支持乱序传递，PDE优化接收端处理，可能通过直接数据放置跳过重排序缓冲区，降低延迟和CPU开销。这一特性在AI批量传输中尤为高效，仅需关注最后数据包到达。

*   高级拥塞控制：PDE结合发送端信用分配和接收端反馈，利用遥测数据调整流量。可能的优化包括packet trimming，在拥塞时仅发送包头加速响应，优于传统DCQCN。

*   传输服务支持：PDE实现多种模式：ROD满足MPI保序需求，RUD优化集体通信，RUDI适配参数同步。这些模式通过硬件和软件协同实现。

*   网络内计算（INC）：PDE支持交换机卸载集体操作，提升带宽效率，与网卡协作实现INC功能。


PDE通过内核集成绕过TCP/IP栈，减少上下文切换开销。连接无关模型避免握手延迟，硬件队列和卸载特性（如RSS）提升吞吐量。兼容性设计通过选择性卸载实现，支持大规模集群扩展。

PDE的实现支持UET 1.0规范开发，预计2025年初发布。补丁合并后将在git://git.kernel.org/pub/scm/linux/kernel/git/netdev/net-next.git可用，推动800Gbps网络应用，成为AI和HPC的主流选择。

Nikolay Aleksandrov的PDE实现通过drivers/net/ethernet/enfabrica/uet\_pde.c将UET的多路径传输、灵活排序和拥塞控制嵌入Linux内核。这一设计优化了以太网性能，满足AI和HPC需求，推动高性能网络发展。

\----------

参考资料：

\[1\] Nikolay Aleksandrov, "\[PATCH net-next v2\] net: ultra ethernet: introduce UET/PDE driver," Linux Kernel Mailing List, March 6, 2025, https://lore.kernel.org/all/[\[email protected\]](/cdn-cgi/l/email-protection)/T/

\[2\] "Exploration of Ultra Ethernet Consortium (UEC)," CloudSwitch Blog, October 24, 2024, https://cloudswit.ch/blogs/exploration-of-ultra-ethernet-consortium-uec/

\[3\] J Michel Metz, "Ethernet Evolved: Powering AI’s Future with the Ultra Ethernet Consortium," SNIA Compute, Memory and Storage Summit, 2024, https://www.snia.org/sites/default/files/SSSI/CMSS24/CMSS24-Metz-Ethernet-Evolved-Powering-AIs-Future-with-the-Ultra-Ethernet-Consortium.pdf

\[4\] "Ultra Ethernet Consortium Ultra Ethernet Specification 1.0 Overview," UEC Whitepaper, October 12, 2023, https://ultraethernet.org/wp-content/uploads/sites/20/2023/10/23.07.12-UEC-1.0-Overview-FINAL-WITH-LOGO.pdf

\[5\] "Ultra Ethernet Specification Update," UEC Official Site, August 30, 2024, https://ultraethernet.org/ultra-ethernet-specification-update/


\---【本文完】\---

近期受欢迎的文章：

1.  [专访AMD GPU副总裁：解读AMD在HPC和AI领域的战略](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502542&idx=1&sn=30839fab3229ecbcfa73a79d87343c74&scene=21#wechat_redirect)

2.  [HPC/AI存储：VDURA V5000 存储平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502843&idx=1&sn=2a21db3fb6531689e86be109e801ee82&scene=21#wechat_redirect)

3.  [摩根士丹利：ASIC加速发展，NVIDIA主导地位难以撼动](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502594&idx=1&sn=12557fd1fcd5cd1ab424dc9928698c64&scene=21#wechat_redirect)

4.  [深入探讨新型存储器及问答](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502936&idx=1&sn=f5f85e2f66371970f5b2b0b6e3bcea92&scene=21#wechat_redirect)

5.  [UCIe与下一代AI芯片互连技术](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502909&idx=1&sn=efc158429a0eab2881f944ac5409714c&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
