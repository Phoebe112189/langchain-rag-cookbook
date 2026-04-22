---
eid: b6204616cd5eb3215a624a2f6f1eb1afca763f41
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
Intel IPU E2100 DPU 正式发布


期待已久的时刻终于到来。

经过多年的等待，Intel IPU E2100 DPU终于问世。

请注意，不要将其与Intel Xeon E-2100系列混淆，这款新的DPU采用了Arm核心，并提供了存储、网络和安全的硬件卸载功能。

其代号为“Mt Evans”的这款产品，我们已经关注了一段时间。

其官方零件编号为Intel E2100-CCQDA2。

具备两个端口，可以配置为1x 200GbE、2x 100GbE，并支持分解为4x 25GbE。


此外，该卡还配备了一个1GbE带外管理端口。

其板载规格相当引人注目。这款卡搭载了16个Arm Neoverse N1核心，配备了32MB缓存和3通道16GB LPDDR4x内存，总计达到48GB。

**官方规格表**

https://cdrdv2-public.intel.com/816692/Intel%20Infrastructure%20Processing%20Unit%20Adapter%20E2100-CCQDA2.pdf

*   **以太网**


*   2个QSFP56端口

*   可支持2x100GbE，或使用分线缆线支持4x25GbE，或1x200GbE接口

*   板载网络控制器旁带接口（NC-SI）接头


*   **PCIe**


*   PCIe 4.0 x16，SMBus

*   支持PCIe CEM 4.0（电气）和PCIe CEM 5.1（机械）规范

*   最大150W 12V辅助电源输入


*   **管理接口**


*   1000BASE-T面板RJ45端口，用于E2100可管理性

*   通过板载接头和线缆支持NC-SI

*   在3.3V辅助电源和+12V CEM存在的任何状态下支持NC-SI

*   前面板USB调试端口

*   1个RJ45连接器，用于数据中心管理网络规范


*   **数据包处理引擎**


*   P4可编程管道，支持在线IPSec、硬件连接跟踪和有状态ACL

*   最多100万条LPM路由，最多1600万条精确匹配条目，100万个度量/策略/整形器，TCAM和范围表

*   可编程解析、多级匹配操作、镜像、组播、修改和重循环


*   **计算单元**


*   最多16个Arm Neoverse N1内核，时钟频率高达2.5GHz，每个内核具有64 KB L1缓存和512 KB L2缓存

*   具有32MB系统级缓存（SLC）的一致网状网络互连

*   3个通道的16GB LPDDR4x内存，总计48GB


*   **存储功能**


*   NVMe：NVMe Initiator卸载

*   具有AES-XTS和CRC卸载的定制存储协议

*   NVMe存储设备，总计64GB


*   **NVMe性能**


*   双向吞吐量高达200Gbps

*   硬件路径同时支持高达600万4KB读/写IOPS


*   **安全和加密**


*   在线IPSec引擎支持PSP AES-GCM 128/256

*   旁路加密和压缩引擎（LCE）

*   支持链式操作

*   每方向200Gb批量加密，包括TLS卸载

*   通过管理复合体实现内部/外部信任根（RoT）、安全启动、安全调试、TRNG

*   符合安全标准SP800-193


Mt Evans IPU的设计理念是打造一个类似于AWS Nitro解决方案的DPU，专为Google Cloud服务。

这意味着它能够卸载如NVMe over Fabrics等任务，并通过基于Intel QuickAssist的IP来确保网络安全。

Intel IPU E2100是该系列首个面向Google以外客户的公开版本。

在HotChips 33活动期间，我们介绍了Intel Mount Evans DPU IPU Arm加速器，并在Intel Vision 2022上首次亲眼见到了这款卡。

最初，Intel将支持重心放在了Google上，但现在正在将这种支持拓展至更广泛的用户群体。

凭借其可编程数据包管道、硬件卸载等功能，这确实是一个极具吸引力的平台。


*   **支持丰富的数据包处理编程模型**


*   基于P4的工具链

*   通过再循环和链式操作实现逻辑管道组合，无需牺牲性能


*   **支持大规模数据包处理**


*   为大规模设计的分类功能

*   超过1000万条目，依靠DDR提供支持

*   大型L1缓存，可选用计算缓存中的系统级缓存（SLC）


*   **支持灵活的、与协议无关的数据包处理**


*   每次传递支持多次查找，具有多种分类类型（精确匹配、通配符匹配、范围匹配）

*   通用编辑器能够进行任意报头操作，利用数据包和元数据字段，在数据包转换时保持恒定性能


Intel展示了深度数据包检测、OpenVINO与NGINX Plus AI以及Red Hat OpenShift在IPU上的实际应用案例。

我们期待着能够尽快拿到测试设备，因为我们目前正在对BlueField-3 DPU进行测试。

请持续关注，我们将在几周后带来详细的评测报告。

\-----

Source:Patrick Kennedy; Intel IPU E2100 DPU Finally Launched for the Mass Market; May 20, 2024


\--【本文完】\---

近期受欢迎的文章：

1.  [VAST Data创新：将BlueField3 DPU转型为GPU服务器存储控制器（另2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=2&sn=2e7121f09d6f17d6f8672c152e42e9ff&chksm=ce8831c1f9ffb8d708ecfad901e99f69d1198f377760148c554200353281ce009accb8a5d4c4&scene=21#wechat_redirect)

2.  [DPU的应用场景](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491454&idx=3&sn=11a1b4d0604b1e18343d0c96188267f2&chksm=ce8bc475f9fc4d63f430d36801aedc2577d1e80d0636d1c1c63e8c284497f9faae8a21d0fe3c&scene=21#wechat_redirect)

3.  [云原生和DPU：释放芯片设计的云原生潜能](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490986&idx=1&sn=a24ff85dc0ff73755fbcfc2324c5f771&chksm=ce8bc6a1f9fc4fb754ca0050d44f261bec94556cf52862703fc34a0d123a5cc004eef759ff5c&scene=21#wechat_redirect)

4.  [解析DPU：提升数据中心效率、降低TCO](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490221&idx=1&sn=8ea788ca693054a75ae7d688a12fa21a&chksm=ce8bc1a6f9fc48b072f9bee74529778f58a5d55ba8346f3eae3917326748d53c9a222be5aa10&scene=21#wechat_redirect)

5.  [DPFS: 基于DPU的文件系统虚拟化（论文+PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247489965&idx=1&sn=c4915479448f7969b418d3f0a72f2bfd&chksm=ce8bc2a6f9fc4bb0d5ff6b7a998f699e988438e9156eb201c1d2674bc740cc862806c6258e44&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
