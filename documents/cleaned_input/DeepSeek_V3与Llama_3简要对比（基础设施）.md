---
eid: b64650246736827b06d382128c9a6dca2e8fa236
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
DeepSeek-V3与Llama 3简要对比（基础设施）


**模型概述**

DeepSeek-V3

Llama  3

DeepSeek-V3是671B参数的MoE模型，以37B激活参数高效运行。其MLA和DeepSeekMoE架构是关键创新，结合MTP和无辅助损失的MoE负载均衡优化训练。通过FP8、分块量化及深度优化的集群通信，显著降低了训练成本，仅耗费278.8万H800 GPU小时便实现了优异性能，并支持128K tokens上下文。核心优势在于创新的架构设计和极致的成本效益。

Llama  3是一系列稠密Transformer模型，提供8B、70B和405B等不同规模。通过增加训练数据和引入GQA提升性能，在多语言、代码、推理和工具使用方面表现出色，兼顾安全性和多模态输入。其最大模型（405B）使用4050亿参数训练，消耗了海量数据和算力（15T tokens和3.8 ×  10^25 FLOPs）。其显著特征是大规模数据和算力驱动的性能提升。


**模型架构**


DeepSeek-V3

Llama  3

架构类型

混合专家模型（MoE）与多头潜在注意力（MLA）和DeepSeekMoE

标准稠密Transformer架构与分组查询注意力（GQA）

注意力机制

\-  多头潜在注意力（MLA），128个头，低秩分解

\-  分组查询注意力（GQA），8个key-value头

专家设计

\-  DeepSeekMoE架构，包含1个共享专家和256个路由专家
 - 每个专家中间隐藏层维度为2048
 - 每个Token激活8个路由专家


负载均衡

\-  主要依赖辅助损失自由 (auxiliary-loss-free) 策略
 - 使用sigmoid函数计算token-expert亲和力
 - Bias更新速度：0.001（14.3T tokens之前）


训练目标

\-  多Token预测（MTP）
 - 每次深度预测2个Token
 - 损失权重：前10T Token为0.3，剩余4.8T Token为0.1

\-  单Token预测

参数规模

\-  总参数：671B
 - 每个Token激活参数：37B

\-  模型大小：8B,  70B, 405B
 - 最大参数量：405B

词汇表

\-  128K Token

\-  128K Token
 - 100K来自tiktoken3
 - 28K非英语Token

上下文窗口

\-  128K Token

\-  128K Token

**计算集群**


DeepSeek-V3

Llama  3

GPU  类型

NVIDIA  H800

NVIDIA  H100

GPU  数量

2048

16000

GPU  显存


80GB  HBM3

节点配置

每节点 8 个 GPU，使用 NVLink  和 NVSwitch 互连

每节点 8 个 GPU 和 2 个 CPU，GPU 使用 NVLink  互连

节点数量

256  个节点

每机架 2 节点，每 pod 192 机架，共 8 个 pod，覆盖 24000  GPU

机架规模


每机架 16 GPU；机架通过 Minipack2 交换机连接；pod 通过集群交换机连接；8 个  pod 构成 24,000 GPU 集群

**网络架构**


DeepSeek-V3

Llama  3

节点内连接

NVLink，160 GB/s 带宽

NVLink

节点间连接

InfiniBan，50 GB/s 的带宽

RoCE  ;  NVIDIA Quantum2 InfiniBand

网络拓扑


三层 Clos 网络，覆盖 24000 个 GPU

网络细节 (RoCE)


\-  每机架 16  GPU，机架顶 (ToR) 使用 Minipack2 交换机

\-  中间层 192  个机架通过集群交换机连接，形成 3072 GPU 的  pod

\-  顶层 8 个 pod 通过聚合交换机连接，形成 24,000 GPU 的集群，过订阅率为 1:7

**存储系统**


DeepSeek-V3

Llama  3

存储/文件系统


Tectonic  分布式文件系统

存储容量


240PB；7500 个配备 SSD 的服务器

吞吐量


持续吞吐量 2TB/s，峰值吞吐量 7TB/s

检查点支持


支持 GPU 模型状态检查点，范围从 1MB 到 4GB，用于恢复和调试

**预训练**


DeepSeek-V3

Llama  3

训练数据量

使用 14.8T tokens 的高质量、多样化数据集进行预训练。

使用大型多语言文本语料库，转换为离散的tokens。405B模型在15.6T  tokens上进行预训练。

数据处理策略

采用 Fill-in-Middle (FIM) 策略，在文档级别使用  Prefix-Suffix-Middle (PSM) 框架。

使用 Instag 和 Llama 模型 对数据难度进行评分，优先选择更复杂的样本。

**后训练**


DeepSeek-V3

Llama  3

后训练方法

采用 监督微调 (SFT) 和 强化学习 (RL)，从 DeepSeek-R1 模型中蒸馏推理能力。

使用人类反馈进行对齐，包括  拒绝采样、监督微调 (SFT) 和 直接偏好优化 (DPO)，进行多轮后训练。

后训练优化

使用验证和反思模式。

多轮后训练优化模型性能。

**训练效率与精度**


DeepSeek-V3

Llama  3

训练效率

每训练 1T token 需要约 180K H800 GPU 小时，总预训练成本为 2.664M H800 GPU 小时。

405B  模型使用  16K H100 GPU 进行训练，但没有明确说明训练效率。

精度与量化

支持 FP8 激活量化，训练过程中采用混合精度训练。

没有具体说明，但提到使用混合精度训练。

上下文窗口

通过 YaRN 将上下文窗口扩展至 128K tokens。

最大上下文窗口可达 128K tokens。


\----------

参考资料：

*   Laurens Van Der Maaten. (2024). The Llama 3 Herd of Models \[arXiv:2407.21783v3\]. Submitted on July 31, 2024, last revised on November 23, 2024.

*   Wenfeng Liang. (2024). DeepSeek-V3 Technical Report \[arXiv:2412.19437\]. Submitted on December 27, 2024.


\---【本文完】\---

近期受欢迎的文章：

1.  [AI时代浪潮：SC24大会揭示技术突破与行业变革（29个采访总结）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501172&idx=1&sn=471d1c08f5b5e59f6e4a74e7fe701ffe&scene=21#wechat_redirect)

2.  [大规模生成模型时代的计算：从云原生到AI原生](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501050&idx=1&sn=44a7f2e71e45de407e27abebf5d08f42&scene=21#wechat_redirect)

3.  [AI与全球格局重塑：中美竞合、技术突破与未来秩序](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501037&idx=1&sn=9674ed48a7ffc83a32570b072b033126&scene=21#wechat_redirect)

4.  [HPC-AI市场预测更新报告（2024年11月）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501137&idx=1&sn=266ff6bd394d27d18fef4f1f0101df95&scene=21#wechat_redirect)

5.  [迈向AI原生时代：2025年关键趋势展望（a16z）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247501664&idx=1&sn=4bbd13746376ae620ee5f59dd8dcb12b&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
