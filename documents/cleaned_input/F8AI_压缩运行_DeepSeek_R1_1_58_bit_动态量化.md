---
eid: e579c8f065c5
is_stale: false
matched_chains:
- core:H100
- breakthrough:architecture:DeepSeek.?V3
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMvAcTqynXMGJuLzrGx4ibUeQ6eicoHIHEqb1icj412iagB0wnRvarlVqOZA/0?wx_fmt=jpeg)

压缩运行 DeepSeek R1：1.58-bit 动态量化
==============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

DeepSeek-R1 最近引起了轰动，它与 OpenAI 的 O1 推理模型相媲美，同时又是完全开源的。我们探索了如何让更多本地用户运行它，并设法将 DeepSeek 的 R1 671B 参数模型量化为 131GB，比原来的 720GB 减少了 80%，同时功能非常强大。

通过研究 DeepSeek R1 的架构，我们设法选择性地将某些层量化为更高的位（如 4 位），并将大多数 MoE 层（如 GPT-4 中使用的层）保留为 1.5 位（参见 Unsloth Dynamic 4-bit）。天真地量化所有层会完全破坏模型，导致无限循环和乱码输出。我们的动态量化解决了这个问题。

1.58 位量化应该适合 160GB 的 VRAM 以实现快速推理（2x H100 80GB），每秒可达到约 140 个 token。您不需要 VRAM (GPU) 来运行 1.58bit R1，只需 20GB RAM (CPU) 即可运行，但速度可能会很慢。为了获得最佳性能，我们建议 VRAM + RAM 的总和至少为 80GB+。

我们将大小从 131GB 到 212GB 的动态量化版本上传到：huggingface.co/unsloth/DeepSeek-R1-GGUF

P.S. 如果您喜欢我们的作品，请随时 ⭐Star 我们：github.com/unslothai/unsloth 💖

  

动态量化版本

我们提供 4 个动态量化版本。前 3 个使用重要性矩阵来校准量化过程（通过 llama.cpp 的 imatrix）以允许较低位表示。最后一个 212GB 版本是没有校准的通用 2 位量化。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMEKGDcGq7mrKIRspaWElkYoicSXz4Cn4XuqkgIwOEd0fR6kt7fsXBic8A/640?wx_fmt=png&from=appmsg)

这些说明适用于 R1 精简版和非精简版模型，但请记住它们需要不同的硬件要求。请参阅下文了解 R1 要求。

  

基准和消融

为了测试所有量化模型，我们不再依赖一般基准，而是要求 DeepSeek r1 创建一个 Flappy Bird 游戏，尝试 3 次（pass@3），并根据 10 个标准（例如使用随机颜色、随机形状、是否可以在 Python 解释器中运行）对其进行评分。我们使用种子 3407、3408 和 3409，建议温度为 0.6。

左侧是 chat.deepseek.com 生成的示例。右侧是 1.58 位版本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOM0ic2lLNtL9XEzdmvCyj97EqM0L9PJu10mDsrfhEr6YH1VITHhuoIWwQ/640?wx_fmt=png&from=appmsg)

我们惊讶地发现，1.58 位版本似乎仍能产生有效的输出！不幸的是，如果你天真地将所有层量化为 1.58 位，你将在种子 3407 中获得无限重复：“颜色为深色 颜色为深色 颜色为深色 颜色为深色 颜色为深色 颜色为深色”或种子 3408：“使用 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的 Pygame 的”中得到无限重复。

如果你将所有层量化为 1.75 位 (149GB)，无限重复会停止，但结果完全不正确。所有输出都会产生全黑屏幕。如果你将所有层量化为 2.06 位 (175GB)，结果甚至比 1.58 位 (131GB) 动态量化更糟糕。您宁愿使用性能更优越的 2.22bit (183GB) 版本。

1.58bit 量化有时会产生 1 个错误标记，我们需要将其注释掉。使用 min\_p = 0.1 应该可以减轻 1.58bit 产生单个错误标记的负担。

对于满分 10 分且 Pass@3 的总结，我们得到：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMH2AyP7ficgsvYZEzJ923moLRWkYQBmQwqkl4ibdrUUFzia5laGxJvPAuw/640?wx_fmt=png&from=appmsg)

我们在博客文章末尾提供了更详细的结果。

  

利用 DeepSeek R1 的架构

在我们之前对 DeepSeek V3 模型的分析中，我们注意到 DeepSeek 的前 3 层是完全密集的，而不是 MoE。回顾一下，MoE（专家混合）层允许我们增加模型中的参数数量，而不会增加使用的 FLOP 数量，因为我们动态地将大多数条目屏蔽为 0，因此我们基本上跳过了对清零的条目进行矩阵乘法运算。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMYUFUlNvMwTKT2huB0mJKWetY9VFHQo5EESbbW24zjZkY0sYY7AY1aA/640?wx_fmt=png&from=appmsg)

MoE 的目标是“欺骗”缩放定律，因为我们在不改变计算成本的情况下增加了参数数量。有关 MoE 的更多说明以及旨在比 MoE 做得更好的新方法，请参阅此推文：x.com/danielhanchen/status/1868748998783517093

通过结合 4 个想法，包括：

1.  我们的 4 位动态量化方法
    
2.  1.58 位 LLM 论文
    
3.  Llama.cpp 的 1.5 位量化
    
4.  超级权重论文
    

  

我们设法运用了这些见解：

*   前 3 个密集层使用所有权重的 0.5%。我们将它们保留为 4 位或 6 位。
    
*   MoE 层使用共享专家，使用 1.5% 的权重。我们将使用 6 位。
    
*   我们可以将所有 MLA 注意力模块保留为 4 位或 6 位，使用 <5% 的权重。我们应该量化注意力输出 (3%)，但最好将其保留在更高的精度中。
    
*   down\_proj 对量化最为敏感，尤其是在前几层。我们用 Super Weights 论文、我们的动态量化方法和 llama.cpp 的 GGUF 量化方法证实了我们的发现。因此，我们应将前 3 到 6 个 MoE down\_proj 矩阵保留在更高的精度中。例如，在 Super Weights 论文中，我们看到几乎所有不应量化的权重都在 down\_proj 中：
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMOON04TLOFJx85fyVF8jVTC0jEIcfqHicG2zQotA9nakbqw1zKP2HOiaw/640?wx_fmt=png&from=appmsg)

关于为什么所有“超级权重”或最重要的权重都在 down\_proj 中的主要见解是由于 SwiGLU 的作用：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMQcMNO9ibUPWxRfu7PpnOOu4ib72GndCv9BMcxgZg0P5oQRSQALmEjTHQ/640?wx_fmt=png&from=appmsg)

这意味着向上和门投影本质上会相乘以形成高数字，而向下投影必须将它们缩小 - 这意味着量化向下投影可能不是一个好主意，特别是在变压器的早期层中。

*   我们应该将嵌入和 lm\_head 分别保留为 4 位和 6 位。MoE 路由器和所有层规范都保留为 32 位。
    
*   这样，约 88% 的权重将保留为 MoE 权重！通过将它们量化为 1.58 位，我们可以大幅缩小模型！
    
*   我们将动态量化代码作为 llama.cpp 的分支提供：github.com/unslothai/llama.cpp
    
*   我们利用 Bartowski 的重要性矩阵来处理较低的量化。
    

  

聊天模板问题

所有精简版本和主要的 671B R1 模型都使用相同的聊天模板：

> <｜begin▁of▁sentence｜><｜User｜>What is 1+1?<｜Assistant｜>It's 2.<｜end▁of▁sentence｜><｜User｜>Explain more!<｜Assistant｜>

强制添加 BOS，EOS 分隔每次交互。为了在推理过程中抵消双重 BOS 令牌，您应该只调用 tokenizer.encode(..., add\_special\_tokens = False)，因为聊天模板也会自动添加 BOS 令牌。

对于 llama.cpp / GGUF 推理，您应该跳过 BOS，因为它会自动添加它。

> <｜User｜>What is 1+1?<｜Assistant｜>

<think> 和 </think> 标记有其自己的指定标记。对于 Qwen 和 Llama 的精简版本，一些标记被重新映射，而 Qwen 例如没有 BOS 标记，因此必须使用 <|object\_ref\_start|>。

标记器 ID 映射：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMtTtPe8OLvpkK4pu2UwFvgjU2KUhicHPPQsbia2hjUVlNsibP2ndn7sDGQ/640?wx_fmt=png&from=appmsg)

模型中的原始标记：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMKGEXVr5KdWGowKkARRsTwribd4jjJ4eyd7ZibdaB70b7OibcYusyqeviaQ/640?wx_fmt=png&from=appmsg)

所有 Distilled 版本和原始 R1 版本似乎都意外地将填充标记分配给了 <｜句子结尾｜>，这通常不是一个好主意，特别是如果您想在这些推理模型的基础上进一步微调。这将导致无休止的无限生成，因为大多数框架会将 EOS 标记屏蔽为 -100。

我们用正确的填充标记修复了所有 Distilled 版本和原始 R1 版本（Qwen 使用 <|vision\_pad|>，Llama 使用 <|finetune\_right\_pad\_id|>，R1 使用 <｜ pad ｜> 或我们自己添加的 <｜PAD TOKEN｜>）。

  

运行动态量化

您不需要使用新的 llama.cpp 版本 - 任何可以运行 GGUF 的系统（如 Ollama、OpenWebUI、Transformers 甚至 vLLM）都应该能够运行动态量化。如果您没有足够的 VRAM 或 RAM，它可能会很慢，但它可以工作。

如果您想直接使用 llama.cpp，请按照此处的 llama.cpp 构建说明进行操作 - 不要忘记启用 GPU 支持！我通常使用以下内容：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOM5QnnODAWx5rUqHvViagn5iaYGoFyiaFBv7ica8Nc3GWWlCbSPTyN44WOVg/640?wx_fmt=png&from=appmsg)

然后通过 huggingface.co/unsloth/DeepSeek-R1-GGUF 下载模型。您可以使用 Hugging Face 进行此操作。要下载 1.58 位版本，请执行以下操作：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMu01vwyEmJZv8fG0oG0ROGibzIZ3iaHkaVVCmyP6lNBoc4lEGXCyCac0w/640?wx_fmt=png&from=appmsg)

这会将 3 个 GGUF 文件下载到 DeepSeek-R1-GGUF/DeepSeek-R1-UD-IQ1\_S。然后，使用此公式确定可以卸载到 GPU 的层数。如果您没有 GPU，请将卸载设置为 0：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMYzln9W68A209Aic9a0L7iaCo5C3rab54R9lCibnGKCPNRg0DPAIrCRTJw/640?wx_fmt=png&from=appmsg)

DeepSeek R1 有 61 层。例如，使用 24GB GPU 或 80GB GPU，您可以预期在向下舍入后卸载（如果内存不足则减少 1）：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMn8GqmWCkUUmmoyHOnSdyibzHIVpLS1RibrhpHY3ZXav0YgCG9S9D6Lww/640?wx_fmt=png&from=appmsg)

为了运行模型，我们将 K 缓存量化为 4 位。量化 V 缓存需要为 llama.cpp 编译闪存注意内核。我们使用机器上的所有线程，并使用 DeepSeek 推荐的温度 0.6。上下文大小是您希望模型生成多少个 token。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMwxjwUnlDovcgia9KAxOA2evXjkWMSPjlI7nQw5wGiciaBX3EDhoajA8LQ/640?wx_fmt=png&from=appmsg)

在 Ollama/vLLM 中运行

如果您想使用 Ollama 或 vLLM 对 GGUF 进行推理，您需要先将 3 个 GGUF 拆分文件合并为 1 个，如下面的代码所示。然后您需要在本地运行该模型。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJxglBPXCvTxlCgPianvUVOMycU3SdzrMwSkp2PezITShjKtcribR68qwLsVNhIMJSgOsTia98qbY6Ow/640?wx_fmt=png&from=appmsg)

  

提示和结果

使用的完整提示如下：

使用 Python 创建 Flappy Bird 游戏。您必须包含以下内容：

1.  您必须使用 pygame。
    
2.  背景颜色应随机选择，并且是浅色调。从浅蓝色开始。
    
3.  多次按下 SPACE 键将加速小鸟。
    
4.  小鸟的形状应随机选择为正方形、圆形或三角形。颜色应随机选择为深色。
    
5.  在底部放置一些随机选择的深棕色或黄色的土地。
    
6.  在右上方显示分数。如果您经过管道但没有击中它们，则增加分数。
    
7.  制作具有足够空间的随机间距管道。将它们随机着色为深绿色或浅棕色或深灰色。
    
8.  当您输掉比赛时，显示最佳得分。在屏幕内制作文本。按 q 或 Esc 将退出游戏。重新启动是再次按 SPACE。
    

  

最终游戏应位于 Python 中的 markdown 部分内。检查您的代码是否有错误并在最终 markdown 部分之前修复它们。

完整表格和结果位于：docs.unsloth.ai/basics/deepseek-r1-dynamic-1.58-bit

所有 18 个输出和 Python 生成的代码也已上传至此处！

Daniel & Michael Han