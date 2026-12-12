---
eid: 626ab99a45a3ffc817c7eb6eababfe3f0f85b645
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "strategy"]
---
![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKiaJPUHmKSsFkrQoaloCokaT5EjswPoGnYLhYex1UqwawricD7JsnYYYTDKknYHE86zCf71IiagTxRQ/0?wx_fmt=jpeg)

有人制作了 QwQ-32B-Preview 的未删节版本，非常棒
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

人工智能社区最近通过废除语言，见证了 QwQ 未经审查版本的出现。让我们来探讨一下这对用户和开发者意味着什么。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKiaJPUHmKSsFkrQoaloCokaLq8EY65O3WJLTzWQTDlIY9feBU20lP8iczK0a5h4dibBoibv6dIib69fkQ/640?wx_fmt=png&from=appmsg)

QwQ-32B 在各种基准测试中都表现出色，尤其是在推理任务中。该模型的表现明显优于 GPT-4o mini、GPT-4o preview 和 Claude 3.5 Sonnet 等几款主要竞争对手。

让我们比较一下 QwQ-32B-Preview 与 GPT-4o-mini 的性能

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKiaJPUHmKSsFkrQoaloCokajHv3af0nrjxB7XYxIjicianxxOybpuNjEEYAlVegR6iaYQ2zPNd13pA3g/640?wx_fmt=jpeg&from=appmsg)

QwQ-32B 在关键基准测试中表现出色，特别是在推理和数学任务方面：

**数学推理**

*   1\. 在 MATH-500 上实现了 90.6% 的 pass@1 准确率，超越了 OpenAI o1-preview (85.5%)
*   2\. AIME 得分为 50.0%，明显高于 o1-preview（44.6%）和 GPT-4o（9.3%）
*   3\. 在复杂的数学计算中表现出非凡的能力

**一般问答**

*   1\. GPQA 得分为 65.2%，几乎与 Claude 3.5 Sonnet (65%) 相当
*   2\. 略低于 o1-preview（72.3%）但仍保持竞争力
*   3\. 表现出强大的分析能力

**技术性能**

*   1\. LiveCodeBench 得分为 50.0%，具有竞争力，但低于 o1-mini（58.0%）
*   2\. 在上下文窗口中处理最多 32,768 个标记
*   3\. 使用 RoPE 和 SwiGLU 等高级架构功能

QwQ-32B-预览-已删除：QwQ，但未经审查
========================

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKiaJPUHmKSsFkrQoaloCokaSHx9SIQuBTt3IB4lOhJdLhR3aicbbRlpsaZQm84AhhCQKOCiciaBzh20Q/640?wx_fmt=png&from=appmsg)

QwQ 未经审查版本有两种主要版本。基本版本位于 HuggingFace 的 huihui-ai 存储库下。由 mradermacher 创建的量化版本提供了多种压缩选项：

格式大小 (GB)性能Q2\_K12.4最快，质量最低Q4\_K\_M20.0速度和质量均衡Q6\_K27.0质量较高，速度较慢Q8\_034.9质量最好，要求最高

> 该模型保留了其核心功能，但表现出独特的怪癖。它在对话过程中频繁在英语和中文之间切换。这种语言切换行为源于 QwQ 的双语训练基础。

用户发现了几种解决该模型局限性的方法：

**改名技巧**

当模型的标识符从“助手”更改为其他名称时，模型的响应会有所不同。这种简单的修改通常会绕过内置限制。

**JSON 模式方法**

对特定 JSON 输出格式进行微调可以有效消除对齐约束。该模型学会优先考虑架构合规性而不是内容限制。

本地运行 QwQ 的硬件要求
==============

运行 QwQ 未经审查版本需要特定的硬件配置：

*   1\. 基本版本最低 8GB VRAM
*   2\. 为获得最佳性能，建议使用 12–16GB VRAM
*   3\. 存储要求因量化级别而异
*   4\. CPU 要求取决于所选格式

确保您的设备能够在本地运行 QwQ 后，您可以从以下来源下载它：

  

https://huggingface.co/huihui-ai/QwQ-32B-Preview-abliterated

https://huggingface.co/mradermacher/QwQ-32B-Preview-abliterated-GGUF

  

或者，如果您更喜欢使用 Ollama，您可以通过以下命令安装它：

ollama run huihui\_ai/qwq-abliterated:32b-preview-Q5\_K\_M

  

https://ollama.com/huihui\_ai/qwq-abliterated:32b-preview-Q5\_K\_M

您可以从这里阅读有关使用变压器消除拒绝的方法的更多信息。

与 Anakin AI 一起使用 QwQ Online
===========================

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKiaJPUHmKSsFkrQoaloCokaoKvj2d3Jw0oFicyQdIQKuVbuM0sj25ed9zTeaLDA5wn7DRGWicfKa2TA/640?wx_fmt=png&from=appmsg)

  

https://anakin.ai

如果你正在寻找一个一体化人工智能平台，可以在一个地方管理你所有的人工智能订阅，包括

*   1\. 几乎任何 LLM，例如：Claude 3.5 Sonnet、Google Gemini、GPT-40 和 GPT-o1、Qwen 模型和其他开源模型。
*   _2\. 您甚至可以使用未经审查的 Dolphin Mistral 和 Llama 模型！_
*   3\. 最佳 AI 图像生成模型，例如：FLUX、Stable Diffusion 3.5、Recraft

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKiaJPUHmKSsFkrQoaloCokaQotfKQeYgLic72pSsmbUeqoPpyQFgahdC3CxES8hzxPLzSZJ0YnfrGQ/640?wx_fmt=png&from=appmsg)

*     
    
*   4\. 您甚至可以将 AI 视频生成模型（例如 Minimax、Runway Gen-3 和 Luma AI）与 Anakin AI 结合使用

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKiaJPUHmKSsFkrQoaloCoka7FibXib7yiaE5DOrjdOIlWmMdcuHFFcqPibVDfW24K51IANVjq0KEmGXZw/640?wx_fmt=png&from=appmsg)

  

https://anakin.ai

  

结论
==

QwQ uncensored 代表了模型修改方面的一项有趣实验。虽然它成功地消除了许多人为的限制，但也带来了新的挑战。正在进行的改进这些模型的工作表明了社区致力于在保持有用功能的同时提高人工智能能力。这一实施的成功凸显了当前消除技术的可能性和局限性。用户必须仔细权衡他们的特定需求与使用消除模型的利弊，以及通过快速工程或其他微调方法寻找替代解决方案。
