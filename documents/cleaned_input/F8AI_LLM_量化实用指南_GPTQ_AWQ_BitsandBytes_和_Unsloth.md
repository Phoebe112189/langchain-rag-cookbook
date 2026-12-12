---
eid: 75f4b1ea384d
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:H100
- core:A100
- packaging:ASE
- fsd:Tesla
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qDWSvbiaTHzmUQcOk8Qib4v0EXNqft2fonIuG5Hsibic8WV7QUKA4f41ckA/0?wx_fmt=jpeg)

LLM 量化实用指南：GPTQ、AWQ、BitsandBytes 和 Unsloth
==========================================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qOQrVcKb1U8wJlA7oMhyOdE39Qf4VOCVV6jTWtTfMYTHOyzZa7Qj2Jg/640?wx_fmt=jpeg&from=appmsg)

Llama+Imagen3生成的量化图像

  

  

在大型语言模型 (LLM) 时代，我们需要了解量化技术才能在本地 PC 上运行它们，因为它们的大小非常大。然而，存在许多实现量化的技术，因此像我这样的初学者很容易感到困惑。因此，在这篇博客中，我将介绍我们必须知道的主要量化技术，并解释如何在 Google Colab 环境中实现它们。

1\. 量化概述
========

量化是一种将浮点数映射到低位整数的技术。它在减少 LLM 模型大小和推理成本方面非常有效。例如，当我们将 float32 中大约 4 x 7B = 28GB 大小的 7B 模型量化为 float16 时，我们可以减少 2 x 7B = 14GB 的大小。如果我们可以将 float32 模型量化为 int8，则大小将为 1 x 7B = 7GB！下图显示了每种数据类型的位表示。它们是用于 LLM 的常见数据类型。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qSs7M2xFvLKPfC9SIOI683GrnozFN733qu592TEYfg7dzDafniajRRWw/640?wx_fmt=png&from=appmsg)

LLM 使用的常见数据类型

  

现在，我们怎样才能真正减少位大小？答案是将值从一种数据类型“舍入”为另一种数据类型。为了具体理解量化概念，我们将学习两种舍入值的基本方法：零点量化和绝对最大量化。

*   **零点量化**

零点量化将给定数据中的最小值和最大值映射到目标数据类型范围的最小值和最大值。让我们考虑将 FP16 值转换为 Int8。此量化图示如下所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qMNyBrhhuK2UvpUkfOh6ojp0u5H3sWsD32bnBWdqcYMjvE9rtVhIicdQ/640?wx_fmt=png&from=appmsg)

文献采用的零点量化图像

  

我们希望将数据缩放到 Int8 比例（本例中为 0 ~ 255）。因此，我们计算原始比例中的相对值，并通过乘以 Int8 比例（即 255）来重新缩放它们。公式可以描述如下。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qfjt2TXbp16BtvOKFdY7vPA7hic00P2O1zeTl7X9D7jD1dhTcpaDAgVw/640?wx_fmt=png&from=appmsg)

零点量化的舍入公式

  

_n_是用于量化的位数（本例中为 8）。请注意，如果我们想将值重新缩放为 -127 ~ 127，我们会从上述结果中减去 127，然后对其进行舍入。

该方法可以比其他量化方法更精确地表示原始数据。另一方面，该方法需要更复杂的计算，因此必须在准确性和复杂度之间取得平衡。

*   **绝对最大量化**

绝对最大量化将给定数据中的最大绝对值映射到目标数据类型的有符号范围。再次，让我们考虑将 FP16 值转换为 Int8。为简单起见，我们考虑受限量化范围，即 -127 ~ 127。供您参考，完整量化范围为 -128 ~ 127。此量化图示如下所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qvVN86iclsfRyYRSet1Yibsrpiad6UEbK4B0fuz0nZBApia5YXgia8YpBW2g/640?wx_fmt=png&from=appmsg)

文档改编的绝对最大量化图像

  

我们首先计算数据中的绝对最大值，并用它来重新调整原始数据。公式可以描述如下。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5q0icCCWnPGTniap95P9VibFHL1OiaFZfYw23kiaiapsDKgWyQ8lNpvBKsicyQg/640?wx_fmt=png&from=appmsg)

绝对矩阵量化的舍入公式

  

该方法在计算上比零点量化简单，但受数据中异常值的影响较大，因此需要仔细检查数据是否符合该方法。

这些方法属于四舍五入 (RTN) 量化家族。如果您对其他量化技术感兴趣，可以阅读此博客。

另一方面，由于我们用更少的位数来削减信息，因此简单的量化存在精度下降的问题。因此，最近的量化技术试图在减少位数的同时尽可能地减少这种下降。目前有两种主流的量化技术。

*   **量化感知训练（QAT）**

QAT 允许量化模型并应用微调来恢复量化导致的精度下降。虽然它可以比后面解释的 PTQ 方法保持更高的模型精度，但它通常需要额外的训练和昂贵的计算资源，例如 A100 或 H100 机器。

*   **训练后量化（PTQ）**

PTQ 允许对预训练模型进行量化，而无需额外训练。因此，它可以节省量化所需的 GPU VRAM 大小，并且对一般用户来说是一种更实用的解决方案。最近，许多研究人员都研究了此方向的量化，并开发了许多复杂的方法。

在本博客中，我们将学习流行的量化技术，如 GPTQ、AWQ 和 Bitsandbytes (QLoRA)。GPTQ 和 AWQ 被归类为 PTQ，QLoRA 被归类为 QAT。这些算法已经集成到 transformers 库中，因此用户可以有效地使用它们。在以下部分中，我们将简要介绍这些算法的理论。

2.什么是分组精度调整量化（GPTQ）？
====================

分组精度调整量化（GPTQ）\[1\] 是 2022 年开发的早期成功量化算法之一。当时，该技术首次将具有 175B 的大型模型（例如 BLOOM 或 OPT-175B）量化为 4 位。

从技术上讲，GPTQ 独立量化权重矩阵的每一行，以找到最佳权重，从而最小化量化误差。对于精确量化，它利用 Hessian 矩阵计算剩余权重的最佳更新，从而减轻压缩过程造成的损失。请注意，GPTQ 将嵌入层和输出层保持在完整的 FP16 精度，以确保模型准确度。以下伪代码描述了 GPTQ 算法。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qfdvNBgP8iclx0awNa6bqt6u3Zk4xFWukbc2ia2p8Ot3nZ8dE6UlkINyA/640?wx_fmt=png&from=appmsg)

论文 \[1\] 改编的伪代码

  

根据论文，使用单个 A100 GPU（80GB VRAM）大约需要四个小时就可以量化 175B 参数模型。OPT-175B 的量化结果如下表所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qFTy9GMKNBDc6JtZhRAaaibHlSC5Nxlgv7WMR6VMRIFTmvpmqo3m3BFg/640?wx_fmt=png&from=appmsg)

根据论文 \[1\] 改编的结果表

  

供您参考，困惑度衡量模型预测句子中下一个单词的能力。因此，困惑度值降低，意味着模型对其预测更有信心。在上表中，与 16 位精度相比，通过 GPTQ 量化的模型将困惑度值的增加保持在尽可能小的水平。

3.什么是激活感知权重量化（AWQ）？
===================

激活感知权重量化 (AWQ) \[2\] 最近成为最流行的量化算法之一。该算法侧重于对 LLM 性能非常重要的显著权重。作者的研究表明，LLM 的权重比例很小（0.1~1%），对量化误差有显著影响。他们利用激活幅度来找到这一小部分权重，并应用每通道缩放来减轻显著权重带来的量化误差。此过程的说明如下图 (c) 所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qohlnFg5xw3iby0aibjfgFDW0YPziaiamS8wk7aW9UlcepDcBD2HlpaoFDg/640?wx_fmt=png&from=appmsg)

论文改编的AWQ算法图解\[2\]

  

下表展示了 Llama-2 和 LLaMA 模型的 AWQ 结果。从中可以看出，AWQ 可以获得比舍入到最近 (RTN) 量化和 GPTQ 更好的困惑度。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qKGbkgZicznpY4lYsiaPnV5wHJicDJXiaIuicWPISRWfppiakKicvxib8g1qwDw/640?wx_fmt=png&from=appmsg)

论文 \[2\] 对Llama量化结果对比

  

请注意，根据论文，对于某些模型（例如 Mistral 模型和指令调整模型），AWQ 有时不如 GPTQ。当我们量化 LLM 时，我们应该比较这些算法的结果并选择最佳算法。

4.什么是BitsandBytes？
==================

BitsandBytes 是一个将模型量化为 8 位或 4 位的量化库，由于其便捷性和有效性，是最常见的量化库。

BitsandBytes 的 8 位量化基于 LLM.int8() 论文 \[3\]。为了减轻量化误差，它将模型权重的敏感异常值保留在 FP16 中，将其他异常值保留在 INT8 中，然后分别进行矩阵乘法。最后，将它们加在一起以返回 FP16 格式。下图显示了此过程。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5q84etibbQyCzmLymrMBOBUtxqPS9xnR9FADc9y2Hqpp7llQmzzgXlVDg/640?wx_fmt=png&from=appmsg)

论文 \[3\] 改编的 LLM.int8() 架构

  

该技术可应用于高达 170B 规模的模型，但运行 170B 模型仍需要 8 x 24GB VRAM，运行 66B 模型则需要 4 x 24GB VRAM。在消费级 GPU 上运行大型模型仍然不够。

因此，开发了 4 位量化来解决这个问题。Bitsandbytes 的 4 位量化通常与 QLoRA \[4\] 一起使用，以微调量化的 LLM。直观地说，QLoRA 以 4 位量化目标模型，使其冻结，然后使用 LoRA 对冻结的 4 位模型进行微调。以下是完全微调、LoRA 和 QLoRA 之间的比较。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qSX6WhqMTLwFWw0ZEaHpIe0DYvPK4ibibk8fxnC56rpe7IvAtTg7RNlug/640?wx_fmt=png&from=appmsg)

论文中采用的全微调、LoRA 和 QLoRA 架构比较 \[4\]

  

从技术上讲，QLoRA 主要利用了以下特点。

*   **4 位 NormalFloat 量化**

该技术利用了预先训练的神经网络权重具有正态分布的事实，并引入了称为 4 位 NormalFloat 类型的新数据类型，从而确保每个量化箱中的预期值数量相等。

*   **分页优化器**

QLoRA 应用分页优化器来避免 GPU 内存突然激增。分页优化器使用 NVIDIA 统一内存功能自动在 CPU 和 GPU 之间切换页面到页面的传输（在这种情况下，您可以想象 GPU 页面类似于内存中的 CPU 页面）。

*   **双重量化**

当您将量化应用于模型权重时，您需要将量化常数设置为与模型权重相同的数据类型。由于 LLM 中有许多参数，因此量化常数也会增加内存空间负担。为了最大限度地减少每个参数的内存占用，作者对量化常数进行了量化。

您可以查看这篇文章以更详细地了解这些功能。下表显示了参数大小与 GPU VRAM 消耗的关系。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qyB8SnXmDibBMzEssGCNTydXxRgGbF5PYmMVcW68jBWtp47wHj2TEt7A/640?wx_fmt=png&from=appmsg)

论文中调整的参数大小与内存消耗 \[4\]

  

请注意，内存列显示模型的内存要求，因此不包含微调部分。虽然这取决于数据集或超参数设置，但我们可以使用消费级 24GB VRAM 机器微调多达 13B 个参数的模型。

当零样本 LLM 准确率不足以完成目标任务时，我们应该使用 QLoRA。对于现实世界的 AI 项目，我们经常使用这种技术，因为基础模型通常不适用于特定领域数据。

5.Unsloth 是什么？
==============

尽管Unsloth不是量化方法，但我想介绍这个用于 LLM 的开源超高效微调库。Unsloth是一个完全集成参数高效微调方法（如 LoRA 和 QLoRA）的库。它针对开源著名 LLM 优化了每个内核，并实现了高达约 70% 的内存使用量减少！例如，它支持开源 LLMS，例如 Llama、Mistral、Phi、Qwen 和 Gemma。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qxagz5m6PKCs4giaU8Eh411XwIaZwQUJZy7ZaWL5iakpf4w0Kgu5Pxd6w/640?wx_fmt=png&from=appmsg)

官方仓库改编的 Unsloth 支持表

  

Unsloth 兼容 HuggingFace 和 vllm，可以在两者之间自由切换格式。在模型支持的情况下，使用 Unsloth 可以节省内存，提升性能。

就在最近（2024 年 12 月 4 日），Unsloth 发布了一种新的量化方法，称为 Unsloth — 动态 4 位量化。该技术建立在 BitsandBytes 4 位量化之上，并确定是否动态量化某些参数。目前，仅首先发布多模态模型的量化版本。随后将支持语言模型。

到目前为止，我们已经看到了流行的量化技术和库。总而言之，我们可以在以下情况下使用这些量化技术。  
\- 您想在零样本设置中使用 LLM → GPTQ 或 AWQ  
\- 您想使用经过微调的 LLM 和自己的数据 → QLoRA（BitsandBytes 或 Unsloth）

在下一节中，我们将学习如何在 Google Colab Notebook 上实现它们。

6\. 使用 GPTQ、AWQ、BitsandBytes 和 Unsloth 进行实际量化实现
===============================================

在本节中，我们将学习如何加载已量化的模型并量化我们自己的模型。GPTQ、AWQ 和 BitsandBytes 已集成到 HuggingFace Transformers 库中，因此我们将使用 Transformers 进行量化。我们将使用 Unsloth 库进行 Unsloth 量化。现在，让我们设置一个环境。

环境设置
----

我们将使用 Google Colab Notebook 环境。我们试验了可在高达 24GB VRAM 上运行的模型。首先，我们安装以下库。

pip installauto\-gptq autoawq trl bitsandbytes>=0.39.0  
pip install accelerate transformers optimum  
pip install git+https://github.com/unslothai/unsloth.git

如果遇到与 fsspec 库版本不兼容的错误，可以忽略它。所有必要的库都已安装。我会在 Colab 笔记本中附上库版本，以便您检查。

GPTQ 实施
-------

*   **如何通过 GPTQ 加载预量化模型**

要通过 GPTQ 加载预量化模型，只需将要使用的模型名称传递给 AutoModelForCausalLM 类。当您将 device\_map 设置为“auto”时，系统会自动利用可用的 GPU。让我们使用以下代码加载 Mistral 7B 模型。

from transformers import AutoModelForCausalLM  
  
model\_name\_or\_path\="TheBloke/Mistral-7B-Instruct-v0.1-GPTQ"  
model = AutoModelForCausalLM.from\_pretrained(model\_name\_or\_path, device\_map="auto")

您可以看到，我们仅使用~5GB VRAM 即可加载量化的 7B 模型。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qjBNuqk6pMaluUb2ibJ45hV6tibvzWialOdspDom5zJhiaKTib1b27WOucJw/640?wx_fmt=png&from=appmsg)

作者对 Mistral-GPTQ VRAM 的使用

  

加载模型部分已完成。

*   **如何通过 GPTQ 对预量化模型进行推理**

我们可以按照与非量化模型相同的程序进行推理。在这种情况下，我们可以使用名为apply\_chat\_template的标记器函数来制作LLM输入。我问量化模型如何烹制蛋黄酱。我们可以使用transformers API编写下面的代码。

messages = \[  
   {"role":"user","content":"What is your favourite condiment?"},  
   {"role":"assistant","content":"Well, I'm quite partial to a good squeeze of fresh lemon juice. It adds just the right amount of zesty flavour to whatever I'm cooking up in the kitchen!"},  
   {"role":"user","content":"Do you have mayonnaise recipes?"}  
\]  
  
encodeds = tokenizer.apply\_chat\_template(messages, return\_tensors="pt")  
  
model\_inputs = encodeds.to(device)  
model.to(device)  
  
generated\_ids = model.generate(model\_inputs, max\_new\_tokens=1000, do\_sample=False)  
decoded = tokenizer.batch\_decode(generated\_ids)  
print(decoded\[0\])

\# 示范答案：  
\# 哦，当然了！这里有一个简单快捷的经典蛋黄酱食谱，我相信你一定会喜欢：  
#  
\# 配料：  
\# - 2 个大蛋黄  
\# - 1 汤匙第戎芥末  
\# - 1/4 茶匙盐  
\# - 2 汤匙白葡萄酒醋或柠檬汁  
\# - 1 杯植物油或菜籽油  
\# - 1/4 杯橄榄油  
#  
\# 说明：  
\# 1. 在搅拌机或食品加工机中，混合蛋黄、芥末和盐。  
\# 2. 在机器运转时，慢慢倒入白葡萄酒醋或柠檬汁，直到混合物变稠。  
\# 3. 缓慢而稳定地加入植物油，然后加入橄榄油，直到混合物呈光滑、奶油状。  
\# 4. 品尝蛋黄酱，根据需要调整盐和酸的含量。  
\# 5. 将蛋黄酱转移到密封容器中，放入冰箱冷藏，直到准备食用。

如你所见，该模型可以详细回答蛋黄酱配方。即使我们将模型量化为 4 位，模型仍然可以保持其准确性。

*   **如何用GPTQ量化并保存我们自己的模型？**

现在，让我们量化 Llama3.2 3B。我们需要定义用于 GPTQ 量化的 GPTQConfig 类。我们可以传递用于校准的数据集，并在 \[“c4”, “wikitext2”, 'c4-new” 中选择。我们应该使用相同的数据集以避免过度拟合。由于 Llama 尚未透露使用哪个数据集进行训练，因此我选择 wikitext2 作为安全选项。以下代码显示了 GPTQ 量化。

from transformers import GPTQConfig, AutoModelForCausalLM, AutoTokenizer  
  
\# setting  
model\_id ="meta-llama/Llama-3.2-3B"  
tokenizer = AutoTokenizer.from\_pretrained(model\_id)  
gptq\_config = GPTQConfig(bits=4, dataset="wikitext2", tokenizer=tokenizer)  
  
\# run quantization  
quantized\_model = AutoModelForCausalLM.from\_pretrained(model\_id, device\_map="auto", quantization\_config=gptq\_config)  
  
\# save quantized model  
quantized\_model.save\_pretrained(result\_dir)  
tokenizer.save\_pretrained(result\_dir)

3B 模型的量化大约需要 30 分钟。当我们保存量化模型时，输出目录将是下图。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qDI0NserXrtDpwNXiaxydledHOdjRvExYvialRca8QUJibzjYBf8gibbCDw/640?wx_fmt=png&from=appmsg)

作者的输出目录图像

  

*   **如何加载我们自己的量化模型？**

我们可以加载自己的量化模型来传递保存的目录名。

model\= AutoModelForCausalLM.from\_pretrained(result\_dir, device\_map="auto")

是不是很简单呢？现在，我们已经学会了如何加载预量化模型、量化我们自己的模型，以及为 GPTQ 加载我们自己的量化模型。当量化其他模型时，只需更改模型名称即可传递给 AutoModelForCausalLM 类。

AWQ 实现
------

*   **如何通过AWQ加载预量化模型？**

要加载由 AWQ 预量化的模型，只需将要使用的模型名称传递给 AutoModelForCausalLM 类。当您将 device\_map 设置为“auto”时，系统会自动利用可用的 GPU。让我们使用以下代码加载 Mistral 7B 模型。

model\_name\_or\_path\="TheBloke/Mistral-7B-Instruct-v0.1-AWQ"  
model\= AutoModelForCausalLM.from\_pretrained(model\_name\_or\_path, device\_map="auto")

您可以看到，我们仅使用~5GB VRAM 即可加载量化的 7B 模型。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qOqZvXR3I751OpeJOSUDtj4K0icKzOYfUaltic6Gdf9ofyekicOTbBwYDg/640?wx_fmt=png&from=appmsg)

作者对 Mistral AWQ VRAM 的使用

  

*   **如何通过AWQ对预量化模型进行推理？**

我们可以使用预量化模型进行推理，就像普通的 CausalLM 推理一样。在这种情况下，标记器没有 chat\_template，所以我们必须传递模板。推理代码如下所示。

prompt ="Tell me about blackhole."  
prompt\_template=f'''{prompt}'''  
  
  
tokens = tokenizer(prompt\_template, return\_tensors="pt").input\_ids.cuda()  
  
generated\_ids = model.generate(  
                               tokens,  
                               do\_sample=True,  
                               temperature=0.7,  
                               top\_p=0.95,  
                               top\_k=40,  
                               max\_new\_tokens=512  
                             )  
decoded = tokenizer.decode(generated\_ids\[0\])  
print(decoded)

\# 模范答案：  
\# 黑洞是时空中引力极强的区域，任何物质，甚至光都无法逃脱。  
\# 黑洞是由大质量恒星坍缩形成的，其特点是事件视界，  
\# 任何物质穿过该边界都无法返回。  
\# 黑洞大小不一，最小的只有太阳质量的几倍，  
\# 最大的是太阳质量的数十亿倍。它们是不可见的，  
\# 但可以根据它们对附近物体（如恒星和星系）的引力作用推断出它们的存在。  
\# 对黑洞的研究为了解引力、空间和时间的本质提供了重要的见解。</s>

可以看出，该模型可以详细回答黑洞问题。它似乎保持了模型的准确性。

*   **如何用AWQ量化并保存我们自己的模型？**

现在，让我们量化 Llama3.2 3B。首先，我们需要将 AWQ 量化的配置定义为字典格式。我选择了 4 位量化和零点量化。此外，AWQ 模型有一个特定的类，因此我们需要使用模型名称加载它。以下代码显示了 AWQ 量化。

model\_path ="meta-llama/Llama-3.2-3B"  
quant\_config = {"zero\_point": True,"q\_group\_size": 128,"w\_bit": 4,"version":"GEMM"}  
  
\# Load model  
model = AutoAWQForCausalLM.from\_pretrained(model\_path)  
tokenizer = AutoTokenizer.from\_pretrained(model\_path, trust\_remote\_code=True)  
  
\# Quantize  
model.quantize(tokenizer, quant\_config=quant\_config)

3B 模型量化需要 15 分钟。要保存 AWQ 量化后的模型，我们需要修改模型的部分内容和配置，以兼容 transformers。

\# modify the config file so that it is compatible with transformers integration  
quantization\_config = AwqConfig(  
   bits=quant\_config\["w\_bit"\],  
   group\_size=quant\_config\["q\_group\_size"\],  
   zero\_point=quant\_config\["zero\_point"\],  
   version=quant\_config\["version"\].lower(),  
).to\_dict()  
  
\# the pretrained transformers model is stored in the model attribute + we need to pass a dict  
model.model.config.quantization\_config = quantization\_config  
  
\# save model weights  
model.save\_quantized(result\_dir)  
tokenizer.save\_pretrained(result\_dir)

当我们保存量化模型时，输出目录将是下图。它看起来像是 GPTQ 保存的量化模型的目录。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5q76mjbWAygh9mgXENJpj0CBzNQWm5TT6ibicebVskbGadWQKhbnfQzzrQ/640?wx_fmt=png&from=appmsg)

AWQ 输出目录图片由作者提供

  

*   **如何加载我们自己的量化模型？**

我们可以加载自己的量化模型来传递保存的目录名。

model\= AutoModelForCausalLM.from\_pretrained(result\_dir, device\_map="auto")

到此，我们已经学会了如何加载预量化模型、量化自己的模型以及为 AWQ 加载自己的量化模型。注意，在使用 AWQ 量化模型时，需要使用特定的类。

BitsandBytes 实现
---------------

*   **如何使用 BitsandBytes 实现 QLoRA？**

在本节中，我们将使用 BitsandBytes 4 位量化实现 QLoRA。现在，我们在指令调整中微调 llama3.2 3B 以使其成为聊天机器人。首先，我们需要配置 BitsandBytes 4 位配置。我们使用与 QLoRA 论文相同的设置，它具有 NormalFloat4 数据类型和双量化。

\# configure BitsandBytes configuration for 4-bit quantization  
bnb\_config\=BitsAndBytesConfig(  
  load\_in\_4bit\=True,  
  bnb\_4bit\_quant\_type\="nf4",  
  bnb\_4bit\_use\_double\_quant\=True,  
  bnb\_4bit\_compute\_dtype\=torch.bfloat16  
)  
  
model\_id\="meta-llama/Llama-3.2-3B"  
model\_nf4\=AutoModelForCausalLM.from\_pretrained(model\_id, quantization\_config\=bnb\_config, device\_map\={"":0})  
model\_nf4.gradient\_checkpointing\_enable()

我们需要应用以下准备函数进行4位量化训练。

model\_nf4\= prepare\_model\_for\_kbit\_training(model\_nf4)

接下来，我们需要定义 LoRA 以进行模型微调。LoraConfig 中的以下参数是超参数，因此我们必须对其进行调整。我们可以通过应用 get\_peft\_model 函数来获取 LoRA 模型。

config\= LoraConfig(  
   r=16,  
   lora\_alpha=32,  
   target\_modules=\["q\_proj","k\_proj","v\_proj","o\_proj",  
                   "gate\_proj","up\_proj","down\_proj"\],  
   lora\_dropout=0.05,  
   bias="none",  
   task\_type="CAUSAL\_LM"  
)  
  
model\_nf4 = get\_peft\_model(model\_nf4,config)

您可以看到，我们仅使用约 4 GB 的 VRAM 即可加载量化的 3B 模型。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qm1Sv35qFtrn1GCfv5Z6devicowWtO0MFQtHoSj0bCicJbuca7Rsdiby6Q/640?wx_fmt=png&from=appmsg)

Llama3.2 带 BitsandBytes 量化 VRAM 使用情况图像（作者提供）

  

对于指令调整数据集，我们使用了小学数学指令 \[5\]。我们可以通过数据集 API 加载它。

dataset\= load\_dataset("qwedsacf/grade-school-math-instructions", split='train')  
  
\# 样本数据  
\# 说明：  
#'这道数学题把我难住了：Natalia 在四月份向她的 48 位朋友卖出了剪辑，然后在五月份卖出了一半的剪辑。Natalia 在四月和五月一共卖出了多少个剪辑？\\n你能告诉我答案吗？',  
\# 答案：  
#'Natalia 在五月卖出了 48/2 = 24 个剪辑。\\nNatalia 在四月和五月一共卖出了 48+24 = 72 个剪辑。')

名为 trl 的库用于实现指令调整。为了方便起见，我们想使用 trl 库中的 Supervised FineTuning (SFT) Trainer，因此我们需要修改数据格式以适应 SFTTrainer。我们通过定义如下所示的格式函数来格式化数据。

def formatting\_prompts\_func(example):  
   output\_texts = \[\]  
   for i in range(len(example\['INSTRUCTION'\])):  
       text =f"### Question:{example\['INSTRUCTION'\]\[i\]}\\n ### Answer:{example\['RESPONSE'\]\[i\]}"  
       output\_texts.append(text)  
   returnoutput\_texts

接下来，我们定义排序器，使模型仅针对给定的数据集答案进行训练。有一个名为“DataCollatorForCompleionOnlyLM”的类可以为其工作，因此我们只需使用答案模板实例化该类即可区分给定输入中的答案部分。

response\_template\=" ### Answer:"  
collator\= DataCollatorForCompletionOnlyLM(response\_template=response\_template, tokenizer=tokenizer, mlm=False)

最后，定义训练参数后，我们就可以进行训练了！训练整个数据集大约需要 2 个小时。在本博客中，数据量受到训练速度的限制。

output\_dir = os.path.join(base\_dir,"llama3.2-3B-qlora")  
per\_device\_train\_batch\_size = 8  
gradient\_accumulation\_steps = 4  
optim ="paged\_adamw\_32bit"  
save\_steps = 500  
logging\_steps = 100  
learning\_rate = 2e-4  
max\_grad\_norm = 0.3  
max\_steps = 500  \# int(len(dataset\['train'\]) // per\_device\_train\_batch\_size)  
warmup\_ratio = 0.03  
lr\_scheduler\_type ="constant"  
  
training\_arguments = TrainingArguments(  
   output\_dir=output\_dir,  
   per\_device\_train\_batch\_size=per\_device\_train\_batch\_size,  
   gradient\_accumulation\_steps=gradient\_accumulation\_steps,  
   optim=optim,  
   save\_steps=save\_steps,  
   logging\_steps=logging\_steps,  
   learning\_rate=learning\_rate,  
   fp16=True,  
   max\_grad\_norm=max\_grad\_norm,  
   max\_steps=max\_steps,  
   warmup\_ratio=warmup\_ratio,  
   group\_by\_length=True,  
   lr\_scheduler\_type=lr\_scheduler\_type,  
   report\_to=None  
)  
  
trainer = SFTTrainer(  
   model\_nf4,  
   args=training\_arguments,  
   train\_dataset=dataset\['train'\],  
   eval\_dataset=dataset\['test'\],  
   formatting\_func=formatting\_prompts\_func,  
   data\_collator=collator,  
)  
  
trainer.train()

训练完之后我们需要保存模型，可以使用下面的方法。

\# 保存模型  
trainer.save\_model(output\_dir)

我们可以保存 tokenizer 和 LoRA 模型权重。保存的目录如下图所示。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5q45jrrUSQ3vJWsjFkahCIQTGsMt6PTYbj1mRW62G5tdsJqcMIO5Sj5A/640?wx_fmt=png&from=appmsg)

作者保存的目录图像

  

*   **如何使用训练过的 QLoRA 模型进行推断？**

当我们加载 QLoRA 模型时，我们只需传递 trainer.save\_model() 的保存目录。

tokenizer\= AutoTokenizer.from\_pretrained(output\_dir)  
tokenizer.pad\_token\= tokenizer.eos\_token  
model\= AutoModelForCausalLM.from\_pretrained(output\_dir, load\_in\_4bit=True, device\_map="auto")

现在，使用测试数据集检查微调后的结果。我们使用以下问题比较结果。

There are180school days in the academic year.  
Aliyah packsalunch half thetime.  
Becky packs her lunch half as much as Aliyah.  
How many daysayear does Becky pack her lunch?  
Find the solution.  

基础模型推理如下所示。它无法捕捉整个问题的背景。

90days

QLoRA模型推理如下所示。

Aliyahpacks her lunch180/2\=90days.  
Beckypacks her lunch90/2\=45days.

如您所见，即使使用小型数据集，我们也可以微调模型！当我们的计算资源和数据有限时，QLoRA 非常有用。

Unsloth 实现
----------

*   **如何使用 Unsloth 实现 QLoRA？**

当我们使用 Unsloth 应用 QLoRA 时，流程与使用 BitsandBytes 应用 QLoRA 的过程非常相似。不同之处在于如何加载模型和 tokenizer。当我们使用 Unsloth 加载模型时，我们需要使用 Unsloth 包装器和 Unsloth 定义的模型，如下所示。您可以看到模型类和模型名称与上一节不同。

max\_seq\_length = 2048\# Choose any! We auto support RoPE Scaling internally!  
dtype = None\# None for auto detection. Float16 for Tesla T4, V100, Bfloat16 for Ampere+  
load\_in\_4bit = True\# Use 4bit quantization to reduce memory usage. Can be False.  
  
  
model, tokenizer = FastLanguageModel.from\_pretrained(  
   model\_name ="unsloth/Llama-3.2-3B-Instruct",\# or choose "unsloth/Llama-3.2-1B-Instruct"  
   max\_seq\_length = max\_seq\_length,  
   dtype = dtype,  
   load\_in\_4bit = load\_in\_4bit,  
  )

要加载 LoRA 适配器，我们还需要使用如下所示的 Unsloth 包装器。

model = FastLanguageModel.get\_peft\_model(  
   model,  
   r =16,\# Choose any number > 0 ! Suggested 8, 16, 32, 64, 128  
   target\_modules = \["q\_proj","k\_proj","v\_proj","o\_proj",  
                     "gate\_proj","up\_proj","down\_proj",\],  
   lora\_alpha =16,  
   lora\_dropout =0.05,\# Supports any, but = 0 is optimized  
   bias ="none",    \# Supports any, but = "none" is optimized  
   \# \[NEW\] "unsloth" uses 30% less VRAM, fits 2x larger batch sizes!  
   use\_gradient\_checkpointing ="unsloth",\# True or "unsloth" for very long context  
   random\_state =3407,  
   use\_rslora =False,  \# We support rank stabilized LoRA  
   loftq\_config =None,\# And LoftQ  
)

您可以看到，我们仅使用~3GB VRAM 即可加载量化的 3B 模型。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qEPqfUqZcHpTIFG5b68KQJp91eR6x5ibMycPSOEeaKfEHhddNoumnrnA/640?wx_fmt=png&from=appmsg)

作者提供的 Unsloth VRAM 使用情况图像

  

除了上述设置外，其余几乎相同。我们使用 SFTTrainer 进行微调。完成整个数据集大约需要 2 小时。在本博客中，数据量受到训练速度的限制。

trainer = SFTTrainer(  
   model,  
   args=training\_arguments,  
   train\_dataset=dataset\['train'\],  
   formatting\_func=formatting\_prompts\_func,  
   data\_collator=collator,  
)  
  
trainer.train()

训练完成后，我们需要保存模型，可以使用下面的方法，保存的目录如下图所示。

\# Save only LoRA weight  
model.save\_pretrained(os.path.join(output\_dir,"lora\_model"))  
tokenizer.save\_pretrained(os.path.join(output\_dir,"lora\_model"))

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKFBkicOMvb9kib3jbt4qCw5qibfDWdGlYot2Zc3TPjzjlgSmxyvxBDPaYgshul7DHHzUk9dT5rvQDhg/640?wx_fmt=png&from=appmsg)

作者保存的目录图像

  

此方法保存了一个名为 adapter\_config.json 的配置文件，用于加载模型。推理时，Unsloth 会自动读取设置，我们只需传递保存 LoRA 权重和配置的目录名即可。

model, tokenizer\=FastLanguageModel.from\_pretrained(  
       model\_name\=os.path.join(output\_dir,"lora\_model"),\# YOUR MODEL YOU USED FOR TRAINING  
       max\_seq\_length\=512,  
       dtype\=None,  
       load\_in\_4bit\=True,  
   )  
FastLanguageModel.for\_inference(model)\# Enable native 2x faster inference

我们可以按照与标准 HuggingFace CausalLM 相同的方式推断给定的句子。

prompt =f"###Question:{dataset\['test'\]\['INSTRUCTION'\]\[idx\]}\\n ### Answer:"  
prompt\_template=f'''{prompt}'''  
  
tokens = tokenizer(prompt\_template, return\_tensors="pt").input\_ids.cuda()  
outputs = model.generate(  
   input\_ids=tokens,  
   temperature=0.2,  
   top\_p=0.95,  
   max\_new\_tokens=512  
)  
print(tokenizer.batch\_decode(outputs, skip\_special\_tokens=True)\[0\])

这是 BitsandBytes QLoRA 部分中同一示例问题的结果。它可以正确回答问题！

Aliyahpacks her lunch180/2\=90days.  
Beckypacks her lunch90/2\=45days.

在这篇博客中，我们从基础开始学习最近流行的量化技术的概念。随着最近 LLM 规模的增长，量化的重要性变得越来越高。这项技术对现实世界的 AI 应用很有帮助，我希望这篇博客能帮助你进入量化领域。