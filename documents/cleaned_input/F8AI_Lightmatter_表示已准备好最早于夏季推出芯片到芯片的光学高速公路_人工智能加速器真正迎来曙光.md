---
eid: c647629f2e40
is_stale: false
matched_chains:
- core:NVIDIA
- optical:CPO
- optical:共封装光学
- optical:硅光子
- asic:博通
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKB3sJM0YksNEwyNLkYxgPQARLUwFDicE4UbLXsLHasdkTDm0ZjZmMGKeo62qaEVhX4Iib5U6LlvhIw/0?wx_fmt=jpeg)

Lightmatter 表示已准备好最早于夏季推出芯片到芯片的光学高速公路：人工智能加速器真正迎来曙光
===================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Lightmatter 本周推出了一对硅光子互连，旨在满足日益密集的 AI 部署对芯片间带宽日益增长的需求。

其中第一款是名为 Passage M1000 的光学中介层，这家加州公司预计今年夏末开始出货，目标是 XPU（类似 GPU 或 AI 加速器）或容量达到每秒拍比特级的超高带宽多芯片开关。Lightmatter 在本周于旧金山举行的光纤会议上介绍了这项利用光直接将数据传入和传出芯片的技术。

![Passage M1000 芯片的外观如下](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKB3sJM0YksNEwyNLkYxgPQJ1Tbd5qno6ZUQBP5Q38juBSibjE5ory7A5jS6oWZLgDqXqgEtaogsNA/640?wx_fmt=jpeg&from=appmsg "Passage M1000 芯片的外观如下")

根据 Lightmatter 的说法，这是 Passage M1000 芯片的渲染图

如果您觉得这些听起来很熟悉，Lightmatter 是众多希望利用光子学克服功率和带宽限制的公司之一。上个月，在 Nvidia 的 GPU 技术大会（又名GTC）上，Nv展示了一对光子开关，旨在减少构建大型 AI 集群所需的收发器数量。英特尔、博通和 Ayar Labs 还展示了与各种 CPU 和 XPU 共同封装的光学 I/O 功能。

![这是 Lightmatter 的 Passage 中介层如何集成到 XPU 设计的分解图。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKB3sJM0YksNEwyNLkYxgPQ4tRlnNkW9KmqiceNtJIRM2xLRLBtwRJ1o2gaicu8QiceNibh4iarRMtwT3g/640?wx_fmt=jpeg&from=appmsg "这是 Lightmatter 的 Passage 中介层如何集成到 XPU 设计的分解图。")

这是 Lightmatter 的 Passage 中介层如何集成到 XPU 设计的分解图。Lightmatter 的 Passage 是中间层；顶层是计算逻辑；下层是基板和插座。蓝色脉冲表示层之间的电信号。芯片到芯片的光从中介层传入和传出封装。来源：Lightmatter

Lightmatter 的M1000与其他产品的不同之处在于，它被设计为位于计算逻辑和基板之间的中介层。多个 ASIC 或 GPU 芯片可以堆叠在 Passage 模块的顶部。所有这些层都以电方式通信，从中介层开始，注定要在连接的芯片封装之间交换的流量通过密集的波导网络在每个封装之间以光学方式传输。从封装发出的流量通过其边缘排列的 256 个光纤连接点中的任意数量进行路由。

Lightmatter 表示，这种方法的最大优势之一是芯片之间的通信不仅限于处理器封装内的所谓滩头阵地。相反，通过中介层设计，数据可以在芯片的整个表面区域垂直移动，从而实现更大的总带宽。

对于其第一个中介层，Lightmatter 坚持采用 56 Gb/s NRZ 调制和波分复用的组合，每根光纤支持八个波长，这方便地实现了 56 GB/s 的带宽。

总体而言，Lightmatter 声称每个 M1000 块可以支持高达 14.25 TB/s 的总带宽。

继今年晚些时候推出 M1000 中介层之后，Lightmatter 计划在 2026 年将一对较小的共封装光学设计推向市场。

Passage L200 和 L200X旨在充当更传统的同封装光学器件的角色，并分别承诺提供 32 Tb/s 或 64 Tb/s 的双向带宽。相比之下，我们去年研究过的Ayar Labs 的下一代光子芯片最高可达到 8 Tb/s。

![Lightmatter 较小的 L200 和 L200X 共封装光学芯片有望在 2026 年上市时实现 32Tbps 和 64 Tbps 的光学 I/O。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKB3sJM0YksNEwyNLkYxgPQoPtA8kurLwG8uRX48eeXATsbfCib0Bok6Ab8sF7qibATgurBVxXzEOUQ/640?wx_fmt=jpeg&from=appmsg "Lightmatter 较小的 L200 和 L200X 共封装光学芯片有望在 2026 年上市时实现 32Tbps 和 64 Tbps 的光学 I/O。")

Lightmatter 较小的 L200 和 L200X 共封装光学芯片有望在 2026 年上市时实现 32 Tb/s 和 64 Tb/s 的光学 I/O

据我们了解，L200 和 L200X 之间的主要区别在于前者使用 56 Gb/s NRZ，而后者使用 112 Gb/s PAM4 SerDes。

与 M1000 一样，Lightmatter 的 L200 系列采用相同的带宽提升 3D 封装方法，并且可以使用多个芯片堆栈来支持速度超过 200 Tb/s 的封装外通信。

据 Lightmatter 称，这些芯片采用了 Alphawave Semi 的多种技术，包括“低功耗、低延迟 UCIe 和光学就绪 SerDes”。

如果您不熟悉，UCIe 是一种新兴的互连标准，与 PCIe 或 CXL 类似，旨在使来自多个供应商的芯片能够使用通用语言相互通信。®

注释

说到光子互连：美国国防高级研究计划局（DARPA）周二授予人工智能芯片初创公司 Cerebras Systems 和加拿大联合封装光学供应商 Ranovus 一份价值 4500 万美元的合同。

Cerebras 首席执行官安德鲁·费尔德曼在一份声明中表示，根据合同，Cerebras 将把 Ranovus 的 CPO 技术整合到其晶圆级计算平台中，以支持“实时、高保真模拟”和“大规模 AI 工作负载”。