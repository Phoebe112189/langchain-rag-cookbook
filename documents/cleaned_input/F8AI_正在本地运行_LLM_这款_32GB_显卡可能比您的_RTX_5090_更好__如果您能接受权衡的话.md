---
eid: 227f6c2f072e
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:NVLink
- storage:GDDR6
- storage:GDDR7
- optical:800G
- fsd:Tesla
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIgqjqiavvibwBWbhOoUTzK8Wlxwyn4tf6xwLyPA3P5gZpOXXs6WJN3WXERzZtHjS6dCINm6UibWrrnw/0?wx_fmt=jpeg)

正在本地运行 LLM？这款 32GB 显卡可能比您的 RTX 5090 更好——如果您能接受权衡的话
==================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIgqjqiavvibwBWbhOoUTzK8WzxO9wQTwlxjbbOShsyMv6AFhDyyPDZ74IpwlvTzEOGG3juc8q1w3gA/640?wx_fmt=jpeg&from=appmsg)

Tenstorrent 是一家 AI 和 RISC-V 计算公司，由行业资深人士 Jim Keller 掌舵，该公司已正式开放其新系列**Blackhole** 和**Wormhole** PCIe**附加卡的**预订。这些卡直接面向开发人员以及潜在的蓬勃发展的本地大型语言模型 (LLM) 爱好者市场，在主要由 Nvidia 主导的领域提供了新的选择。

随着 VRAM 容量突破消费级 GPU 上常见的 24GB 上限，Tenstorrent 正在竞标在本地运行越来越大的模型的用户。但 DIY AI 社区面临的关键问题仍然是：与现有的 Nvidia 解决方案相比，这些卡从 VRAM、带宽和价格角度来看是否合理？

强大的开放式 LLM（如 Llama、Qwen、Mixtral 和 QwQ）的兴起推动了对昂贵的云实例或企业数据中心之外的高性能硬件的需求。构建自定义设备的爱好者优先考虑 VRAM 容量以适应更大的模型和内存带宽以获得可接受的推理速度（每秒令牌数），通常会转向使用二手 Nvidia 卡（如著名的 RTX 3090）的多 GPU 设置。Tenstorrent 的新产品，尤其是主动冷却的桌面版本，进入了这个竞争激烈、价格敏感的领域。

Blackhole 和 Wormhole
--------------------

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIgqjqiavvibwBWbhOoUTzK8WnMxTmdyES7TvteDjt3ZYiaChTiampg7iaYiaTNMhIc5jUU5rhYHbyNZ15A/640?wx_fmt=jpeg&from=appmsg)

Tenstorrent 已发布了多个 SKU，但对于需要主动冷却的桌面工作站用户来说，重点是四种可预订的特定型号：

*   **Blackhole™ p100a：**具有 120 个 Tensix 内核、16 个“Big RISC-V”内核、180MB SRAM、**28GB GDDR6**内存，运行速度为 16 GT/秒，带宽为**448 GB/秒**。TBP 为 300W。售价**999 美元**。
    
*   **Blackhole™ p150a：**升级至 140 个 Tensix 内核、16 个“Big RISC-V”内核、210MB SRAM、**32GB GDDR6**内存，速度为 16 GT/秒，提供**512 GB/秒**带宽。包括**4 个 QSFP-DD 800G 端口**，用于高速互连。TBP 为 300W。售价**1399 美元**。
    
*   **Wormhole™ n150d：**基于上一代 Wormhole ASIC 构建，提供 72 个 Tensix 内核、108MB SRAM、**12GB GDDR6**（12 GT/秒），带宽为**288 GB/**秒。TBP 为 160W。售价**1099 美元**。（注：VRAM/BW 低于更便宜的 p100a）。包括 2 个 QSFP-DD 200G 端口。
    
*   **Wormhole™ n300d：**利用两个 Wormhole ASIC，总共 128 个 Tensix 核心、192MB SRAM、**24GB GDDR6，12** GT/秒，提供**576 GB/秒**带宽。TBP 为 300W。售价**1449 美元**。包括 2 个 QSFP-DD 200G 端口。
    

Tenstorrent 强调其开源方法，提供对底层的访问，并提供流行的 vLLM 推理服务器的自定义分支，支持 Llama、Qwen、Mistral、Mixtral 和 Falcon 等模型。其开发者网站上提供了文档和指南。

VRAM 与带宽的权衡
-----------

对于本地 LLM 推理，尤其是 token 生成，内存带宽至关重要。VRAM 决定模型是否合适，但带宽决定其运行速度。让我们看看 Tenstorrent 的显卡与 Nvidia 的相关产品相比如何，同时考虑制造商建议零售价和估计的当前市场价格（截至 2025 年 4 月）：

**比较表：Tenstorrent Blackhole 与 Nvidia RTX**

特征

Tenstorrent p100a

Tenstorrent p150a

Nvidia RTX 3090（二手）

Nvidia RTX 4090

Nvidia RTX 5090

**显存**

28 GB GDDR6

32 GB GDDR6

24 GB GDDR6X

24 GB GDDR6X

32 GB GDDR7

**带宽**

448 GB/秒

512 GB/秒

936 GB/秒

1008 GB/秒

1790 GB/秒

**功率（TBP）**

300 瓦

300 瓦

350 瓦

450 瓦

575 瓦

**价格（当前）**

$999

1399美元

1000美元

约3000美元

约3300美元

**价格（建议零售价）**

$999

1399美元

1499美元

$1599

1999美元

**$/GB VRAM（当前）**

约 35.68 美元

约 43.72 美元

约 41.67 美元

约 125.00 美元

约$103.13

**$/(GB/s) BW（当前）**

约2.23美元

约 2.73 美元

约 1.07 美元

约 2.98 美元

约1.84美元

**连接**

PCIe

PCIe

PCIe

PCIe

PCIe

**比较表：Tenstorrent Wormhole 与 Nvidia RTX**

特征

Tenstorrent n150d

Tenstorrent n300d

Nvidia RTX 3090（二手）

Nvidia RTX 4090

**显存**

12 GB GDDR6

24 GB GDDR6

24 GB GDDR6X

24 GB GDDR6X

**带宽**

288 GB/秒

576 GB/秒

936 GB/秒

1008 GB/秒

**功率（TBP）**

160 瓦

300 瓦

~350瓦

~450瓦

**价格（当前）**

$1099

$1449

约1000美元

约3000美元

**价格（建议零售价）**

$1099

$1449

1499美元

$1599

**$/GB VRAM（当前）**

约$91.58

约60.38美元

约 41.67 美元

约 125.00 美元

**$/(GB/s) BW（当前）**

约3.82美元

约2.52美元

约 1.07 美元

约 2.98 美元

**连接**

PCIe

PCIe

PCIe

PCIe

分析：爱好者的褒贬不一
-----------

这些表格揭示了在线爱好者论坛中呼应的一个清晰叙述：

**VRAM 优势 (Blackhole)**

Blackhole p150a 的 32GB 和 p100a 的 28GB VRAM 非常引人注目，超过了 RTX 3090 和 4090 的 24GB 限制。这样就可以适应更大的模型或使用更高的精度，而无需立即采用多 GPU 设置。p150a 与价格高得多的 RTX 5090 的预期 VRAM 相匹配。从纯粹的 $/GB 角度来看，Blackhole 卡，尤其是 p100a，与当前的 Nvidia 定价相比很有吸引力（尽管二手 3090 仍然具有竞争力）。

**带宽不足**

这是 LLM 推理的致命弱点。两款 Blackhole 卡提供的内存带宽大约是二手 RTX 3090（约 1000 美元）的一半。Wormhole n300d 提供的带宽略高于 p150a，但仍远远落后于 3090。虽然有些人认为高计算能力（Tenstorrent 声称高 TFLOPS，可能有利于快速处理）很重要，但令牌生成速度与带宽密切相关。对于同时适用于两者的型号，与 3090/4090 相比，每秒令牌数会更低。

**价格点**

p100a 和 p150a 的售价分别为 999 美元和 1399 美元，与二手 RTX 3090 市场价格相当，并跌至 3090/4090 的原始建议零售价区间。n300d 的售价为 1449 美元，与 3090 的原始建议零售价直接竞争。虽然提供了更多的 VRAM（就 Blackhole 而言），但在这个价格下带宽的权衡是相当大的。许多发烧友认为，对于 2025 年的产品来说，在这个价格下提供的带宽太低了，并将其与 Tesla P100 等更老的硬件进行比较（2016 年的速度超过 700 GB/s，尽管发布价格高得多）。

**连接性和扩展性**

这里有一个潜在的独特优势。p150a (800G) 和 n300d/n150d (200G) 上的 QSFP-DD 端口提供专为多卡扩展而设计的高速互连，可能超越大型集群中的标准 PCIe 带宽限制。Tenstorrent 对张量并行性的关注旨在利用这一点。虽然 NVLink 适用于 Nvidia，但它在消费卡上通常价格昂贵或功能有限。对于计划大型多卡设置的用户来说，这可能是一个差异化因素，假设软件堆栈有效地利用它来实现高聚合带宽。

**软件生态系统**

这仍然是一个重大的未知数和潜在障碍。虽然 Tenstorrent 提供了 vLLM 分支和开放驱动程序，但它缺乏 Nvidia CUDA 的成熟度、广泛的工具和广泛的社区支持。采用这些卡的爱好者将是早期采用者，与使用 Oobabooga 或 LM Studio 等流行前端的 Nvidia 路径相比，他们可能会面临学习曲线和潜在的故障排除。

这些卡适合谁使用？
---------

根据规格和社区反馈，对于主要注重最大化单卡设置令牌/秒性能的普通本地 LLM 用户来说，这些卡并不是直接的“3090 杀手”。带宽限制太明显了。

然而，他们提出了一个有趣的建议：

*   **优先考虑 VRAM >24GB 的用户：**如果拟合特定模型（例如，更高精度的 30B 参数模型，或未来更大的模型）需要单个插槽中超过 24GB 的 VRAM，并且 Nvidia 的专业级卡（如 A6000 或 RTX 6000 Ada）太贵，那么 Blackhole p150a（32GB 售价 1399 美元）将成为独特的选择。
    
*   **开发人员和研究人员：**开源性质和直接硬件访问吸引了那些想要尝试新颖的 AI 架构或避免供应商锁定的人。
    
*   **可扩展性规划者：**打算构建多卡系统的用户可能会发现 p150a 上的高速互连对于高效的张量并行性特别有吸引力，与通过 PCIe 通信的多张 Nvidia 卡相比，它可能在规模上实现有竞争力的性能。
    
*   **早期采用者和修补者：**对 Jim Keller 的血统感到兴奋并愿意花时间在新兴的软件生态系统中的爱好者可能会加入其中。
    

展望未来：P300 的前景
-------------

最令人兴奋的前景或许是即将推出的**Blackhole p300** ，知情的社区成员经常引用 Tenstorrent 的开发日来提及这一点。据传，这款备受期待的显卡将**在单个 PCB 上配备两个 Blackhole 芯片，提供 64GB VRAM 和 ~1TB/s 总带宽**（2x 512 GB/s 通道，具有快速互连）。如果价格具有竞争力，这款显卡可能会真正改变游戏规则，直接解决带宽问题，同时提供大量 VRAM，有可能使其在本地 LLM 方面与高端 Nvidia 产品竞争。

结论
--

Tenstorrent 凭借 Blackhole 和 Wormhole 卡进入发烧友级 PCIe 市场，这是一个令人欣喜的竞争信号。Blackhole 卡（尤其是 p150a）以低于 1500 美元的价格打破了 24GB 消费级 VRAM 壁垒，这是一项重大成就。然而，对于对令牌生成速度敏感的典型本地 LLM 推理工作负载，与价格具有竞争力的 Nvidia 选项（尤其是无处不在的二手 RTX 3090）相比，内存带宽明显较低是一个主要缺点。仅从 VRAM 和每美元带宽来看，Wormhole 卡在这种特定用例中的竞争力似乎较弱。

集成的高速网络和即将推出的 64GB/1TBps p300 卡的承诺表明 Tenstorrent 正在打一场更长远的比赛，专注于可扩展性和更大的内存池。目前，这些可预订的卡代表了一种有趣的选择，尽管它很小众，但它适合那些需要更高的单卡 VRAM 或多卡扩展潜力，并且愿意探索不太成熟的软件生态系统的发烧友。更广泛的本地 LLM 社区可能会密切关注，也许会等待现实世界的基准测试和可能更平衡的 p300 的到来。