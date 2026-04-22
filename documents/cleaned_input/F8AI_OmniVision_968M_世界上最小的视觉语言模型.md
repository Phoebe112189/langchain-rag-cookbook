---
eid: d857fb011699
is_stale: false
matched_chains:
- sensor:Omnivision
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzAsUnial81Yibia0kYcU59n7IweXE6lJ1rmv50XD0cLG2EsXYwPiaTvzqHQ/0?wx_fmt=jpeg)

OmniVision-968M：世界上最小的视觉语言模型
============================

Kai、Alan Kai、Alan [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Omnivision 是一个紧凑的、不到十亿 (968M) 多模式模型，用于处理视觉和文本输入，针对边缘设备进行了优化。它在 LLaVA 架构的基础上进行了改进，具有以下特点：

*   9 倍令牌减少：将图像令牌从 729 个减少到 81 个，从而降低延迟和计算成本。
    
*   提高准确性：使用来自可靠数据的 DPO 训练减少幻觉。
    

  

#### **演示**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzgeWoOAVv3NHUK6XkMHTTAXEeZRu8RA7SXlWjRWUiaCR9HCiaAqicqYgFg/640?wx_fmt=png&from=appmsg)

（OmniVision 为包含多个对象的图像生成描述）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZz8Avy9rWbjYia4zP3pib5hu1Byo5XuJFMSnsYLVRCkeo1OHojv0Nyr0Qw/640?wx_fmt=png&from=appmsg)

（OmniVision 为草间弥生的抽象艺术作品生成了描述）

#### **获得 OmniVision**

###### HuggingFace 空间🤗

NexaAIDev/omnivlm-dpo-demo

###### 在您的设备上运行 OmniVision

💻 OmniVision FP16 版本需要 988 MB RAM 和 948 MB 存储空间。

  

#### **模型架构**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzPojVxztnibBvO8zAnOE7nkaSxWf8hsePCXQyJq6ibdMicsAKGJpecERqQ/640?wx_fmt=png&from=appmsg)

  

OmniVision 的架构由三个关键组件组成：

*   基础语言模型：Qwen2.5-0.5B-Instruct作为处理文本输入的基础模型。
    
*   视觉编码器：SigLIP-400M以 384 分辨率和 14×14 块大小运行，以生成图像嵌入。
    
*   投影层：多层感知器 (MLP) 将视觉编码器的嵌入与语言模型的标记空间对齐。与 vanilla Llava 架构相比，我们设计了一个投影仪，可将图像标记减少 9 倍。
    

视觉编码器首先将输入图像转换为嵌入，然后由投影层处理以匹配 Qwen2.5-0.5B-Instruct 的标记空间，从而实现端到端的视觉语言理解。

  

#### **训练方法**

  

我们通过三阶段训练流程开发了 OmniVision：

*   ###### 预训练
    

初始阶段专注于使用图像-标题对建立基本的视觉语言对齐，在此期间仅解冻投影层参数以学习这些基本关系。

*   ###### 监督微调（SFT）
    

我们使用基于图像的问答数据集来增强模型的上下文理解。此阶段涉及对包含图像的结构化聊天记录进行训练，以便模型生成更符合上下文的响应。

*   ###### 直接偏好优化（DPO）
    

最后阶段通过首先使用基础模型生成对图像的响应来实现 DPO。然后，教师模型生成经过最少编辑的更正，同时保持与原始响应的高度语义相似性，特别关注准确度关键元素。这些原始和更正的输出形成选择-拒绝对。微调针对的是必要的模型输出改进，而不会改变模型的核心响应特征。

  

#### **边缘部署的技术创新**

*   ###### 通过令牌压缩减少 9 倍令牌
    

在多模态模型的边缘部署中，处理图像标记会产生大量的计算开销。在标准 LLaVA 架构中，每个图像会生成 729 个标记 (27x27)，从而导致高延迟和计算成本。我们在投影阶段开发了一种重塑机制，可将图像嵌入从 转换为\[batch\_size, 729, hidden\_size\]。\[batch\_size, 81, hidden\_size\*9\]这可将标记数量减少 9 倍，而不会影响模型性能。我们的实验表明，这种压缩方法极大地提高了模型性能。分析表明，这种改进源于基本 Qwen 模型对较短序列的处理，其中压缩格式提供了更集中的信息表示。

*   ###### 最少编辑 DPO 可提高响应质量
    

传统的 DPO 方法会导致模型行为发生重大变化。我们的 DPO 实现使用最小编辑对进行训练。教师模型对基础模型的输出进行小幅、有针对性的改进，同时保留其原始结构。这种方法可确保精确的质量改进，而不会破坏模型的核心功能。

  

#### **基准**

下面我们用一个图表来展示 OmniVision 与nanoLLAVA的表现：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzfY0gVldKSgbqHk53qwXfsBXkqZbpHhww1OrL00mS0BgqkaNnapPicXg/640?wx_fmt=png&from=appmsg)

我们还在基准数据集上进行了一系列实验，包括 MM-VET、ChartQA、MMMU、ScienceQA、POPE，以评估 Omnivision 的性能。

  

Nexa AI 全视野

纳米LLAVA

Qwen2-VL-2B

职业教育与培训

27.5

23.9

49.5

ChartQA（测试）

59.2

不适用

73.5

MMMU（测试）

41.8

28.6

41.1

MMMU（评估）

39.9

30.4

41.1

ScienceQA（评估）

62.2

59.0

不适用

ScienceQA（测试）

64.5

59.0

不适用

教皇

89.4

84.1

不适用

在所有任务中，OmniVision 的表现均优于之前世界上最小的视觉语言模型 nanoLLAVA。

#### **下一步**

Omnivision 处于早期开发阶段，我们正在努力解决当前的限制：

*   扩展 DPO 训练：以迭代的方式增加 DPO（直接偏好优化）训练的范围，不断提高模型性能和响应质量。
    
*   提高文档和文本理解。
    

从长远来看，我们的目标是将 OmniVision 开发为针对边缘 AI 多模式应用的完全优化、可投入生产的解决方案。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL6FVbEYy1nUQTc9E3noBZzic5nxWZLNhYJPCQCQAKqT1fla33wP58iaYxTY70K4d3MNFRKcEfL8uWw/640?wx_fmt=jpeg&from=appmsg)

  

向<Alex>、<Zack>和 Nexa AI 团队致敬。

博客由<Kai>、<Alan>撰写。