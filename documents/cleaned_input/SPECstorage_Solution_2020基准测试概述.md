---
eid: 967a9a0b3f116c61782172652cadde21dd57cf09
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
SPECstorage Solution 2020基准测试概述


SPECstorage Solution 2020是由标准性能评估公司（SPEC）开发的一款标准化基准测试工具，用于衡量文件服务器的吞吐量和响应时间，并为不同厂商的存储解决方案提供统一的性能比较方式。

该基准测试于2020年12月发布，是SPEC SFS 2014的继任者，引入了多项关键改进，包括：

*   新增五种工作负载，涵盖AI图像处理、基因组学、视频数据采集（VDA）、电子设计自动化（EDA）和软件构建（Swbuild）。

*   可扩展性增强，可支持最多400万个负载生成进程（相比前代的6万个大幅提升）。

*   云计算友好，优化了TCP端口使用，适用于测试云存储系统。

*   自定义能力，允许用户修改现有工作负载或创建新工作负载，以分析特定的存储性能问题。

*   数据可视化，提供运行时数据提取工具，支持深度系统行为分析。


价格：新用户需支付$2,000，符合条件的非营利组织和学术机构可享受$500的折扣价。

注意：SPECstorage Solution 2020的测试结果不可与SPEC SFS 2014或更早版本的基准测试直接对比，因为测试方法和工作负载发生了变化。

工作负载及性能指标

SPECstorage Solution 2020基准测试包含五种应用场景，每种场景都有其特定的性能测量指标。不同于传统的IOPS（每秒输入/输出操作数）或吞吐量（MB/s）测量方式，该基准测试采用更贴近实际应用的指标，例如作业数（jobs"或数据流（streams），并配以整体响应时间（ORT）。

*   AI图像处理（AI Image Processing）


*   指标：作业数（jobs）


*   代表的场景：AI/ML环境（如TensorFlow）中的图像处理任务，如COCO或ResNet50数据集的训练和推理。


*   性能要求：高I/O负载，混合读写模式。


*   基因组学（Genomics）


*   指标：作业数（jobs）


*   代表的场景：基因测序及分析工作，涉及商业或研究环境中的遗传分析。


*   性能要求：大文件的顺序读写，模拟生物信息学数据处理流程。


*   视频数据采集（VDA）


*   指标：数据流（streams）


*   代表的场景：实时视频数据摄取，如监控摄像头或传感器的持续数据流写入。


*   性能要求：高带宽、低延迟，保证数据连续性。


*   电子设计自动化（DA）


*   指标：作业数（jobs）


*   代表的场景：芯片设计、仿真及验证流程，涉及大量小型、随机I/O操作。


*   性能要求：低延迟、高效的随机访问能力。


*   软件构建（Swbuild）


*   指标：作业数（jobs）


*   代表的场景：编译大型软件项目，涉及大量小文件和大文件的混合读写操作。


*   性能要求：高吞吐量、稳定的I/O性能。


性能测量方式

*   系统负载逐步增加（增加作业数或数据流数），直到存储系统达到饱和点（响应时间超过阈值或性能达到平台极限）。

*   记录最大可持续吞吐量（jobs/streams）和相应的整体响应时间（ORT），例如：


*   "SPECstorage Solution 2020\_ai\_image = 500 jobs, ORT = 2.5 ms"，表示存储系统可以支持500个AI作业，平均响应时间为2.5毫秒。


*   由于不同工作负载的I/O模式不同，测试结果不能跨工作负载直接对比。


WEKA+ HPE Alletra测试

硬件配置：

*   架构： 12 x HPE Alletra Storage Server 4110节点

*   每个节点规格：


*   1U超密集型设计


*   16 x 3.84TB PCIe Gen5 NVMe E3.S SSDs


*   2 x 第5代英特尔®至强® Gold 6548N处理器


*   512GB DDR5内存，频率5,600 MT/s


*   2 x NVIDIA® CX-7 400Gb 1端口NDR适配器


SPECstorage Solution 2020基准测试结果：


SPECstorage Solution 2020 vs MLPerf Storage

SPECstorage Solution 2020与MLPerf Storage都是存储性能评估的权威基准测试，但二者在测试范围、方法和目标上存在明显区别。


SPECstorage Solution 2020

MLPerf Storage

开发组织

SPEC

MLCommons（AI行业联盟）

发布时间

2020年12月

2024年9月（v1.0）

测试目标

文件服务器性能，评估存储系统在不同应用场景（AI、EDA、VDA等）中的吞吐量和响应时间

AI/ML训练存储性能，衡量存储系统能否高效向GPU等计算加速器提供数据

工作负载

AI图像处理、基因组学、VDA、EDA、软件构建

3D-UNet（医学影像）、ResNet50（图像分类）、CosmoFlow（科学模拟）

吞吐量指标

作业数（jobs）或数据流（streams）

带宽（MiB/s），支持的GPU数量

延迟指标

整体响应时间（ORT, ms）

GPU利用率（AU），但无明确的延迟报告

测试方式

逐步增加负载直至存储系统达到饱和点

模拟AI计算需求，测试存储能否持续高效供数


\----------

参考资料：WEKA. (2025, January 28). Raising the Bar: WEKA and HPE Achieve Unmatched SPECstorage Performance. Retrieved from https://www.weka.io/blog/distributed-file-systems/raising-the-bar-weka-and-hpe-achieve-unmatched-specstorage-performance/


\---【本文完】\---

近期受欢迎的文章：

1.  [专访AMD GPU副总裁：解读AMD在HPC和AI领域的战略](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502542&idx=1&sn=30839fab3229ecbcfa73a79d87343c74&scene=21#wechat_redirect)

2.  [CXL终将走向成熟：展望2025年](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502289&idx=1&sn=ec01ae683890132cfaff0b964304412b&scene=21#wechat_redirect)

3.  [Test-Time Scaling简介](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502688&idx=1&sn=7f75815b0033bf188baa5cf7e73f6525&scene=21#wechat_redirect)

4.  [Marc Andreessen访谈：美国的技术、权力与国家复兴](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502444&idx=1&sn=1b671e0cfae4ac0b0c5ecd03dbd7afb0&scene=21#wechat_redirect)

5.  [摩根士丹利：ASIC加速发展，NVIDIA主导地位难以撼动](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247502594&idx=1&sn=12557fd1fcd5cd1ab424dc9928698c64&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
