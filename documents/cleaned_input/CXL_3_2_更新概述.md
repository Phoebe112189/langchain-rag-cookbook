---
eid: 678480ec73b2828ee8900c23c92ecdd671ae9a19
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
CXL 3.2 更新概述
============


**下载CXL® 3.2 Specification (October 2, 2024)**：https://computeexpresslink.org/cxl-specification/

CXL 3.2引入了一系列新的功能和优化，提升了内存管理、安全性、性能监控、固件更新等方面的能力。

**1\. 内存设备监控和管理优化**

**\- CXL热页监控单元（CHMU，Hot-Page Monitoring Unit）**：新引入的CHMU支持监控内存页面的访问频率，并将高频访问的“热页”迁移到更高效的内存层次，优化系统性能。CHMU的寄存器布局在规范的8.2.4.35节中有详细说明。

**\- 性能监控事件**：为CXL内存设备新增更多性能监控事件，帮助管理员识别系统瓶颈，提升整体性能。这些事件可以帮助分析内存访问模式和设备负载，进而优化系统配置和资源分配。

**\- 通用事件记录格式**：采用通用事件记录格式，简化了从不同CXL组件收集、分析事件信息的过程，增强了系统监控和管理能力。通用格式的事件记录可以更方便地进行集中管理和分析，提高系统可维护性。

**2\. 增强安全性**

**\- 可信安全协议（TSP，Trusted Security Protocol）**：扩展支持TSP，保护CXL内存设备中的数据免受未经授权的访问，特别适用于机密计算场景。TSP协议可以通过密钥管理和加密机制，确保只有授权的实体才能访问敏感数据，增强数据安全性。

**\- 扩展IDE保护**：增强了IDE（Integrity and Data Encryption）保护，确保CXL链路上的数据在传输过程中的机密性和完整性，防止恶意篡改。CXL 3.2规范中详细描述了IDE的架构和工作机制，包括密钥管理、加密算法和数据校验等方面。

**\- HDM-DB安全性提升**：提高使用回写失效（HDM-DB，Host-managed Device Memory with Back-Invalidation）内存设备的安全性，防止恶意软件或攻击者窃取或篡改内存数据。HDM-DB是一种内存一致性模型，CXL 3.2通过增强其安全性，可以更好地保护这种模式下的内存数据。

**\- 后期Poison消息保护**：利用IDE和新的设备功能，增加了后期Poison消息保护，防止恶意数据在传输过程中注入，从而提高数据传输的安全性。Poison消息是一种用于标记错误或无效数据的机制，CXL 3.2通过防止后期注入，进一步增强了数据完整性保护。

**3\. 系统功能增强**

**\- 与PCIe MMPT兼容**：CXL 3.2与PCIe管理消息传递（MMPT，Management Message Pass Through）兼容，简化了设备管理流程，提升了与现有PCIe系统的兼容性。MMPT是一种PCIe规范中定义的管理机制，CXL 3.2通过兼容MMPT，可以更方便地集成到现有的PCIe系统中。

**\- CXL在线固件激活**：支持CXL在线固件激活功能，可以在不中断系统运行的情况下进行固件更新，提高系统可用性和降低维护成本。在线固件激活可以避免系统停机更新固件带来的不便，提高了系统可用性。

**\- 增强操作系统和应用程序支持**：为操作系统和应用程序提供更强的支持，特别是在内存池和内存共享等新应用场景下。CXL 3.2规范中针对操作系统和应用程序的支持进行了更新，例如对ACPI HMAT和Generic Affinity Structure的支持，可以更好地管理和利用CXL设备提供的内存资源。

**\- 芯片级修复（PPR，Post Package Repair）增强**：对PPR功能进行了增强，更有效地定位和修复CXL芯片中的故障。PPR是一种芯片级修复技术，CXL 3.2对其进行了增强，可以更精准地修复芯片故障，提高芯片良率和可靠性。

**4\. 元位存储功能**

**\- HDM-H（Host-managed Device Memory - Host-only Coherent）地址区域的元位存储**：新增元位存储功能，支持主机在设备内存中存储额外的元数据，例如内存页面状态信息。此功能有助于实现更高效的内存管理，支持内存分层、压缩等高级功能。元数据可以用于描述和管理内存数据，CXL 3.2新增的元位存储功能可以为更精细的内存管理提供支持。

**5\. 互操作性和合规性增强**

**\- 合规性测试**：CXL 3.2增强了互操作性测试，确保不同厂商的CXL设备之间能够顺利协同工作。

**\- 全向后兼容**：与所有以前版本的CXL规范完全向后兼容，确保系统的持续兼容性和稳定性。


\---【本文完】\---

近期受欢迎的文章：

1.  [不使用GPU的AI：VMware + Intel](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495588&idx=1&sn=8ba5b664a25ad51f92a2e563ecf4383d&scene=21#wechat_redirect)

2.  [GPU计算的工作原理](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495461&idx=1&sn=3ae0b64235237bf96050354d224718c2&scene=21#wechat_redirect)

3.  [xAI的10万GPU集群：幕后建设者揭秘](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247498289&idx=2&sn=e0e32743ea0d22f3feed9f90644f44f1&scene=21#wechat_redirect)

4.  [加速和保护对大型数据集的GPU访问（SCADA）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494969&idx=1&sn=80c7135547c87eaccb28d67f7e89ab2e&scene=21#wechat_redirect)

5.  [构建10万GPU集群的挑战与解决方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247497975&idx=1&sn=84ac8cdee81fd0d86d205755cbee239e&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
