---
eid: 76e86274fee1d138992b958463d45911ba9f7c63
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy"]
---
CXL： 推动一致性连接（PPT）
=================


作者：Kurt Lender（英特尔公司，CXL联盟）

摘要：Compute Express Link（CXL）是一项开放式的行业标准互连技术，能够通过高带宽、低延迟的连接，在主机处理器、加速器、内存缓冲区以及智能I/O设备等设备之间，提供一致性和内存语义。CXL致力于提升内存扩展和网络管理能力，从而提高系统的可扩展性和灵活性，实现在多个计算领域内的资源共享，以达到更高的性能水平，简化软件堆栈复杂性，以及降低整体系统成本。在CXL 3.0版本中，新增的网络增强和内存扩展功能，为高性能计算（HPC）和现代数据中心环境提供了所需的新型可组合性水平。

今年初，CXL联盟成功地进行了CXL 1.1产品的首次官方测试，进行了CXL 2.0的Pre-FYI测试，并发布了CXL集成商列表的首个版本。

本次会议将首先介绍联盟的最新动态，并深入探讨CXL规范最新版本中的增强功能。将重点关注HPC行业面临的挑战，并深入探讨CXL如何解耦资源以实现可组合系统。此外，还将展示CXL技术的成员公司所提供的CXL解决方案、多供应商演示和概念验证，突显在HPC和现代数据中心环境中的有益应用案例。


**CXL 3.1：特性升级**

*   **CXL规范不断演进，以满足新的应用模型。**

*   **CXL 3.1规范引入了以下新特性：**


*   CXL网络改进/扩展


*   利用基于端口的路由（PBR）扩展CXL网络。


*   信任执行环境安全协议（TSP）


*   允许基于虚拟化的受信任执行环境（TEEs）托管机密计算工作负载。


*   内存扩展器改进


*   提供最多34位元的元数据和RAS（可靠性、可用性、可维护性）能力增强。


**CXL 3.1：网络优化特性**

*   **端口导向路由（PBR）与层次结构导向路由（HBR）的对比**


*   支持除HBR交换机提供的树状网络之外的其它网络拓扑


*   为大型内存网络设计的基于地址的非规定路由

*   支持树状、网状、环状、星状、蝴蝶状和多维拓扑


CXL 3.1 信任安全协议（TSP）

*   **允许基于虚拟化的受信任执行环境（TEEs）托管机密计算工作负载（CC WL）**

    核心能力：


*   实现TVM\*和CSP基础设施（VMM）的有效分离

*   对CXL设备进行动态配置

*   在主机/设备内存中对敏感数据实施加密保护

*   通过加密验证确保受信任计算环境的正确配置


**优势：**

*   实现将敏感工作负载自由迁移到启用TSP的云端

*   与多方进行协作以共享数据

*   符合合规性和数据主权计划的要求

*   提升应用程序安全性，保护软件知识产权


\---【本文完】\---

近期受欢迎的文章：

1.  [NVMe-oC：CXL SSD的全新理念（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492213&idx=1&sn=280c08562c671e12fd53a14b48debd00&chksm=ce88397ef9ffb0682063101a4b605f1350ea67cd73189f36394826a9c0e9d34e1649f2fec80a&scene=21#wechat_redirect)

2.  [最新的CXL规范旨在支持DDR6](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491977&idx=1&sn=02bbc7d455443cfb150492f9be11dfb1&chksm=ce883a82f9ffb3942240d1a65801d74c4418dc51ff5453417d3a5b376e8269b7bd085784921d&scene=21#wechat_redirect)

3.  [CXL内存在分离式HPC中作为持久性内存的研究](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491254&idx=1&sn=756ac9b98907e87e1080590d043c9b28&chksm=ce8bc5bdf9fc4cabdba39e06f202588571d596352683651f9800e2758c984ee2e4907cd73dc7&scene=21#wechat_redirect)

4.  [【一句】CXL SSD 箭在铉上（几篇文章）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491400&idx=3&sn=d62a6890d651ef9a369c995261bdf26f&chksm=ce8bc443f9fc4d55cb00badde7041ae9a29717a8bc9f689b4786214b7f3514922f281d865dcc&scene=21#wechat_redirect)

5.  [16家公司CXL产品展示（SC'23）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491506&idx=1&sn=375afd19d9b4794df86bdc99c1f57cef&chksm=ce8bc4b9f9fc4daf5adb94bae65c68ae99daf0a020e685b297f26cba9d4e8b39dd52a313e27e&scene=21#wechat_redirect)


更多交流，欢迎添加我的微信


\---【下面是广告】---

闲着也是闲着，分享一些我觉得不错的东西

还没看过，准备看。

[阅读原文](javascript:;)
