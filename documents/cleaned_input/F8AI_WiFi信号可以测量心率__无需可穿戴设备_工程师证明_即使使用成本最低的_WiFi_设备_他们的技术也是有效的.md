---
eid: 542e315e82f5
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgoWwBAGpBwukqhsbemHeXbEfpGibk632ibJD27ibpatVgM0xQgAZuH5ibbw/0?wx_fmt=jpeg)

WiFi信号可以测量心率——无需可穿戴设备：工程师证明，即使使用成本最低的 WiFi 设备，他们的技术也是有效的
========================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![研究人员将 WiFi 设备放在显示心率信息的笔记本电脑前](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQghxwQfQibDwq3iaBwSnIYV7zxYXibcKCxInpIlB4tseuSvhBo04JEu6icOg/640?wx_fmt=jpeg&from=appmsg)

计算机科学与工程博士生 Nayan Bhatia 演示了 Pulse-Fi，这是一种使用 WiFi 信号测量人体心率的技术。照片由 Erika Cardema/加州大学圣克鲁斯分校提供

心率是最基本、最重要的健康指标之一，可以反映一个人的身体活动、压力和焦虑、水分含量等。

传统上，测量心率需要某种可穿戴设备，无论是智能手表还是医院级设备。但加州大学圣克鲁兹分校的工程师们进行的一项新研究表明，家用 WiFi 设备的信号可以用于这种至关重要的健康监测，并且无需可穿戴设备，即可实现一流的精度。

他们的概念验证工作表明，未来有一天，任何人都可以在家中使用这项基于WiFi的非侵入式健康监测技术。该团队证明了他们的技术适用于低成本WiFi设备，证明了其在资源匮乏环境下的实用性。

研究人员将这项技术称为“Pulse-Fi”，该技术展示研究成果已发表在 2025 年 IEEE 智能系统和物联网分布式计算国际会议（DCOSS-IoT）的论文集上。（https://ieeexplore.ieee.org/abstract/document/11096342）

#### **使用 WiFi 进行测量**

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgemsS35ho7tonLD0v41S490Mk1aXTGKyFKibujf1ZLhPx0QGFaIibJ6Tw/640?wx_fmt=jpeg&from=appmsg)

计算机科学与工程系教授 Katia Obraczka 和博士生 Nayan Bhatia 在实验室。

加州大学圣克鲁斯分校巴斯金工程学院的研究团队，包括计算机科学与工程教授卡蒂亚·奥布拉茨卡 (Katia Obraczka)、博士生纳扬·巴蒂亚 (Nayan Bhatia) 以及高中生兼客座研究员普拉奈·科切塔 (Pranay Kocheta)，设计了一种精确测量心率的系统，该系统将低成本 WiFi 设备与机器学习算法相结合。

WiFi设备将射频波发射到周围的物理空间，并朝向接收设备（通常是电脑或手机）发射。当波穿过空间中的物体时，部分波会被这些物体吸收，从而导致波在数学上可检测到的变化。

Pulse-Fi 使用 WiFi 发射器和接收器，运行 Pulse-Fi 的信号处理和机器学习算法。他们训练算法，通过滤除环境中或由运动等活动引起的所有其他信号变化，从而识别由人类心跳引起的哪怕是最微弱的信号变化。

“信号对环境非常敏感，所以我们必须选择合适的滤波器来消除所有不必要的噪音，”巴蒂亚说。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgW37VUibmicAKyJyAE2AQocIicRKAQ9UQKLVQwa5PW6hUWp7gmpHongheg/640?wx_fmt=jpeg&from=appmsg)

高中生 Pranay Kocheta 通过加州大学圣克鲁斯分校的科学实习计划以研究员的身份加入了 Pulse-Fi 项目。

  

#### 动态结果

该团队对118名参与者进行了实验，发现仅经过五秒钟的信号处理，就能测量出临床级别的心率精度。在五秒钟的监测中，他们发现的误差仅为每分钟半次，而更长的监测时间可以提高精度。

研究团队发现，Pulse-Fi 系统无论设备在房间内的位置如何，也无论被测者是坐着、站着、躺着还是走路，都能正常工作。他们对 118 位参与者进行了 17 种不同的体位测试，并获得了准确的结果。

这些结果是使用超低成本的 ESP32 芯片（零售价在 5 至 10 美元之间）和 Raspberry Pi 芯片（售价接近 30 美元）得出的。Raspberry Pi 实验的结果显示出更佳的性能。更昂贵的 WiFi 设备（例如商用路由器中的设备）可能会进一步提高其系统的准确性。

他们还发现，该系统在人与硬件距离三米（约10英尺）时也能保持准确运行。除了当前研究成果之外，进一步的测试也表明，该系统在更远距离下也能取得良好的效果。

“我们发现，由于机器学习模型的缘故，距离基本上对性能没有影响，而这对过去的模型来说是一个非常大的挑战，”科切塔说。“另一个问题是位置——在日常生活中遇到的各种不同情况，我们希望确保我们的模型能够适应人们的生活方式。”

#### 创建数据集

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgcSINr5cZ9LgK5iaOhNFIk6b6QMEX1DDK40MEQkdnhqP4XTPdSb8DzUQ/640?wx_fmt=jpeg&from=appmsg)

研究人员证明，他们的心率监测技术可与超低成本、WiFi 发射 ESP32 芯片配合使用，该芯片的零售价在 5 至 10 美元之间。

  

为了使他们的心率检测系统正常工作，研究人员需要训练他们的机器学习算法，以区分 WiFi 信号中由人类心跳引起的微弱检测。他们发现，目前还没有使用 ESP32 设备来获取这些模式的数据，因此他们着手创建自己的数据集。

在加州大学圣克鲁兹分校的科学与工程图书馆中，他们将 ESP32 系统与标准血氧仪一起设置，以收集“地面实况”数据。通过将 Pulse-Fi 设置中的数据与地面实况数据相结合，他们可以训练神经网络，让信号变化与心率相对应。

除了他们收集的 ESP32 数据集之外，他们还使用巴西研究团队使用 Raspberry Pi 设备制作的数据集对 Pulse-Fi 进行了测试，据研究人员所知，这创建了 WiFi 上用于心脏监测的最广泛的现有数据集。

#### 超越心率

目前，研究人员正在进一步研究，扩展其技术，使其除了检测心率外，还能检测呼吸频率，这有助于检测睡眠呼吸暂停等疾病。尚未发表的研究结果显示，该技术在精准检测呼吸频率和呼吸暂停方面前景广阔。

  

Emily Cerf