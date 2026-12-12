---
eid: 103b273fd60f
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- storage:三星
- storage:HBM
- packaging:台积电
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlmow5BkEoLibkOHwJzFich10RF4aNCDFIcvCD0JE6zqjFK5ibN0kLD6s8s68JfwiaR2Bkcy2vibFeC8Q/0?wx_fmt=jpeg)

摩尔线程完善自主研发的 CUDA 替代方案——MUSA 支持使用 Musify 工具包移植 CUDA 代码
=====================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlmow5BkEoLibkOHwJzFich11RNabQVVDVI7MSdnAlukISssD8T3hXmKZovJJPrOSicr5rq43f4icQYQ/640?wx_fmt=png&from=appmsg)

Moore Threads 的 GPU 编程软件栈 MUSA 的首批消息已在网上曝光，进一步推动了中国对技术自给自足的追求。MUSA 是英伟达 CUDA 环境的替代方案，与中国国内的 MUSA MTT GPU 系列兼容。该 SDK 的开源背景尚未被提及，因此它很可能是专有的，对中国以外的开发者不会有太大益处。

美国对中国实施了一系列出口限制，包括：先进的人工智能芯片、高带宽存储器 (HBM)、制造设备以及来自英特尔、台积电和三星等领先企业的硅晶圆。为了减少对西方硬件的依赖，中国正努力发展其半导体生态系统，包括自主研发的硅片、晶圆厂设备、存储器、CPU，甚至GPU。GPU至关重要，因为现代机器学习（有时被称为人工智能）在很大程度上是由并行计算加速的，而并行计算正是 GPU 所擅长的。

强大的 GPU 编程生态系统提供高级抽象、即用型库、文档和分析工具。由于高性能 Nvidia GPU 导出仍未确定，Moore Threads 正在提供 CUDA 的替代方案。

MUSA 提供内置编译器 (MCC)、运行时库 (MUSA Runtime)、全面的专用库列表 (MUSA-X)、调试器和分析器。为了确保与已编写的 CUDA 代码兼容，MUSA SDK 还包含 Musify，这是一个将 CUDA 代码转换为 MUSA 环境的工具，类似于 zLUDA，其实现方式可能是在运行时转换 PTX 代码。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlmow5BkEoLibkOHwJzFich1Siamiae3gJo3Uzx5pichETXM3JRxTPzcJ53mygmpj5pxToPR8ljUM8lvw/640?wx_fmt=png&from=appmsg)

（图片来源：Moore Threads）

  

MUSA SDK 4.0.1 版本兼容英特尔（Ubuntu 系统）和海光（Kylin 系统）的 x86 处理器。Moore Threads 在其网站上通过多个演示展示了其堆栈的强大功能，包括语音合成、AI 图像生成、图像处理、AI 驱动的 3D 人脸建模等等。您现在就可以试用其中的一些演示（不过您可能需要一个帐户），据报道，其中一些演示运行在 Moore Threads 的 MTT S3000 数据中心 GPU 上。

尽管 CUDA 在先进性、成熟度和支持方面拥有明显优势，但 MUSA 仍能在小规模环境中找到许多本土客户，并随着时间的推移不断发展。AI 开发者和研究人员展望了异构的未来，并倡导采用与硬件无关的开源平台。要摆脱CUDA 的统治，需要更优秀的替代方案，而 ROCm 是一个关键的竞争者。然而，AMD 的硬件支持仍然落后于Nvidia。