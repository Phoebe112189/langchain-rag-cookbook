---
eid: 89e003abfe46faf83713041feef0399f4c82ff8a
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
NVM Express宣布发布计算型存储功能


NVM Express，Inc. 今天宣布发布了 NVM Express®（NVMe®）计算型存储功能。该功能提供了一个标准化、厂商中立的框架，用于在计算和存储服务之间连接应用程序和NVMe计算型存储设备。计算型存储包括两个新的命令集：计算程序和子系统本地内存命令集。

“NVM Express计算型存储是我们努力帮助企业和超大规模数据中心满足存储行业不断发展需求的一部分。” Bill Martin，NVMe计算型存储任务组联合主席和董事会成员表示：“计算型存储是一种标准化的方法，可以实现开放、互操作的生态系统。通过将计算卸载到设备上，我们预计这些行业将会降低总体拥有成本并获得整体性能提升。”

计算型存储通过在存储设备上提供计算来减少数据移动。在设备上执行计算可以提高对延迟关键应用程序的更快响应时间，包括数据库、AI建议模型和内容交付网络（CDN）。

NVM Express计算型存储的关键特性：

*   **计算程序命令集**提供了一种由主机驱动的、模块化的计算程序方法。

*   **子系统本地内存命令集**提供了通过计算程序和通过NVMe传输访问NVM子系统内存的能力，可通过NVMe I/O命令访问。


**NVM Express Computational Programs Command Set Specification**

https://nvmexpress.org/specification/computational-programs-command-set/


**Subsystem Local Memory Command Set Specification**

https://nvmexpress.org/specification/subsystem-local-memory-command-set/

_\-----_

_Source: https://nvmexpress.org/nvm-express-announces-the-release-of-the-computational-storage-feature/_


**NVMe规范：计算型存储（第1部分）**

NVMe计算型存储通过将计算卸载到边缘的方式，支持云端、物联网和边缘环境实现系统性能的最大化。

我是三星半导体的Bill Martin。我同时也是NVMe董事会成员和NVM Express计算型存储任务组的联合主席。今天我与Kim Malone一起在这里，为您介绍NVM Express计算型存储的特性。

我是Kim Malone，我是英特尔的软件和系统架构师。和Bill一样，我是NVMe计算型存储任务组的联合主席。我们今天在这里为您讲解计算型存储。这是一个两部分的系列，讨论最近通过的NVM Express计算型存储特性。这个视频是第一部分，我们将讨论其特性和优势。第二部分将讨论这个特性的应用案例。

首先，让我们来探讨计算型存储特性所带来的优势。随着云计算、人工智能和机器学习应用的飞速发展，客户和企业数据中心市场正在面临着前所未有的海量数据挑战。由于这些高要求的应用，企业需要处理更多的数据，导致数据量呈爆炸式增长。在主机上处理如此大量的数据，无疑增加了网络带宽的负担，从存储设备传输大量数据到主机，再利用主机的计算资源来处理这些数据，都会造成系统性能瓶颈和成本的增加。

NVM Express计算型存储特性包含计算程序命令集和子系统本地内存命令集，旨在将计算功能转移到设备上，从而释放主机的计算资源、提高主机内存利用率和降低网络带宽的负担。例如，目前在进行大数据集搜索时，需要将整个数据集传输到主机，并使用主机的CPU进行搜索。而有了计算型存储特性，搜索过程可以在设备上完成，只有搜索结果返回至主机。这不仅降低了网络带宽的利用率，还减少了主机的计算资源和内存的消耗。通过采用标准化的方法来发现、下载和执行程序，这一特性构建了一个开放、互操作的生态系统，并且支持第二来源实现，以满足客户的多元化需求。

那么，**计算程序命令集是什么呢？**这个命令集是计算型存储特性中的一部分，它提供了一种在设备上执行程序的机制。这包括发现预加载的程序、下载程序以及执行这些程序。该命令集采用由主机驱动的方法，使得程序能够在MBM子系统中进行数据处理。在计算型存储中，输入和输出数据都存储在子系统本地内存中。

那么，**子系统本地内存命令集是什么呢？**这个命令集同样是计算型存储特性中的一部分，它提供了在NVMe子系统中访问被称为SLM的内存的能力。SLM命令集中的命令提供了读取、写入和复制SLM数据的机制。子系统本地内存可以通过两种不同的机制进行访问，第一种是通过使用我刚刚描述的SLM命令，第二种则是通过执行程序，利用计算程序命令集中的执行命令。

_Source: https://www.youtube.com/watch?v=V8Gs4JUOCIs_

\---【本文完】\---

近期受欢迎的文章：

1.  [持久性内存：前景研究](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491642&idx=1&sn=429199b693beac3ddb3f6f266d1aacbb&chksm=ce883b31f9ffb227a5415a167e6fc6ecf7bc87b745441798862d89e4e100526e2c381e04c16f&scene=21#wechat_redirect)

2.  [突破“内存墙”：基于CXL技术的SSD](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247489539&idx=1&sn=b8b6c43ab80f905f3327f179f487e7c8&chksm=ce8bc308f9fc4a1ebd64400c45c77549937a068187fdbc9741c98f4713a87e000c187f27cb16&scene=21#wechat_redirect)

3.  [CXL内存在分离式HPC中作为持久性内存的研究](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491254&idx=1&sn=756ac9b98907e87e1080590d043c9b28&chksm=ce8bc5bdf9fc4cabdba39e06f202588571d596352683651f9800e2758c984ee2e4907cd73dc7&scene=21#wechat_redirect)

4.  [下一代非易失性内存：MRAM](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490367&idx=1&sn=8e1423974acc10b76965aa68006c80cd&chksm=ce8bc034f9fc4922453208f6fb252df30e86fe8dbae7794760b4294559c83a2114dc8aea2f59&scene=21#wechat_redirect)

5.  [2023年MRAM论坛：技术引领创新浪潮](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492344&idx=1&sn=1d5da6f225c86231331079180466d554&chksm=ce8839f3f9ffb0e592ac962ef23aba2e4055c8315208bae3e9bca523ad5091c7b71ea52ad50d&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
