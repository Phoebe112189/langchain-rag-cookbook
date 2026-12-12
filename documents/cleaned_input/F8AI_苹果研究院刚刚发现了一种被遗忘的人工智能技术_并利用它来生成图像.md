---
eid: 1388a56c1250
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnQxKeuVMNMjaIjv0wGuIzktOnhiaWyeyINfAw6EV3hxdrrFzibAq98oiaw/0?wx_fmt=jpeg)

苹果研究院刚刚发现了一种被遗忘的人工智能技术，并利用它来生成图像
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnsHmsfjZGQHbvL7leKzicbkOno0r0vibGPe7R42rGU3G8AnXnHp51WvsA/640?wx_fmt=jpeg&from=appmsg)

如今，大多数生成图像模型基本上分为两大类：扩散模型（例如稳定扩散模型）和自回归模型（例如 OpenAI 的 GPT-4o）。但苹果公司刚刚发布的两篇论文表明，第三种被遗忘的技术或许还有发展空间：标准化流（Normalizing Flows）。如果再加上一点 Transformer 的帮助，它们的能力或许会比之前想象的更强大。

首先要说的是：什么是标准化流程？

规范化流 (NF) 是一种 AI 模型，其工作原理是学习如何将现实世界数据（如图像）以数学方式转换为结构化噪声，然后逆转该过程以生成新样本。

最大的优势在于，它们能够计算出生成的每幅图像的精确似然值，而这是扩散模型无法做到的。这使得流模型在理解结果概率至关重要的任务中尤其具有吸引力。

但最近大多数人没有听说过它们是有原因的：早期基于流的模型产生的图像看起来很模糊，或者缺乏扩散和基于变压器的系统所提供的细节和多样性。

研究#1：TarFlow

在论文《Normalizing Flows are Capable Generative Models》中(https://machinelearning.apple.com/research/normalizing-flows)，苹果介绍了一种名为 TarFlow 的新模型，即 Transformer AutoRegressive Flow 的缩写。

TarFlow 的核心是用 Transformer 模块取代了之前流模型中使用的老式手工层。本质上，它将图像分割成小块，并以块的形式生成，每个块都基于之前的所有块进行预测。这就是所谓的自回归，这与 OpenAI 目前用于图像生成的底层方法相同。

![图片：苹果](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnKmdpC2X1evoXQibUdC94B0LGkrLakbiaEToqssSOfnEzlicNOwVV92htw/640?wx_fmt=jpeg&from=appmsg)

TarFlow 模型生成的各种分辨率图像。从左到右、从上到下：AFHQ 数据集上的 256×256 图像，ImageNet 数据集上的 128×128 和 64×64 图像。来源：Normalizing Flows are Capable Generative Models

关键区别在于，OpenAI 生成离散的 token，将图像视为一长串类似文本的符号，而 Apple 的 TarFlow 则直接生成像素值，而无需先对图像进行 token 化。这是一个细微但重要的区别，因为它让 Apple 避免了将图像压缩成固定 token 词汇表时经常出现的质量损失和僵化。

然而，它仍然有一些局限性，尤其是在放大到更大、更高分辨率的图像时。这就是第二项研究的意义所在。

研究 #2：STARFlow

在论文《STARFlow：用于高分辨率图像合成的扩展潜在归一化流》中(https://machinelearning.apple.com/research/starflow)，苹果直接在 TarFlow 的基础上提出了 STARFlow（可扩展 Transformer 自回归流），并进行了关键升级。

最大的变化是：STARFlow 不再直接在像素空间中生成图像。相反，它基本上是先处理图像的压缩版本，然后将其交给解码器，在最后一步将所有内容上采样回全分辨率。

![图片：苹果](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNn4biatyYo5qFOIHl5xX43g3YI6B9AwLzIxFiaeicBT3YJYoPon5IILPaFA/640?wx_fmt=jpeg&from=appmsg)

STARFlow 在 ImageNet 256 × 256 和 512 × 512 上的随机样本。来源：STARFlow：用于高分辨率图像合成的缩放潜在正则化流

这种向潜在空间的转变意味着 STARFlow 无需直接预测数百万像素。它可以首先关注更广泛的图像结构，而将精细的纹理细节留给解码器。

苹果还重新设计了该模型处理文本提示的方式。STARFlow 无需构建单独的文本编码器，而是可以插入现有的语言模型（例如谷歌的小型语言模型 Gemma，理论上可以在设备上运行），以便在用户提示模型创建图像时处理语言理解。这使得模型的图像生成部分能够专注于优化视觉细节。

STARFlow 与 OpenAI 的 4o 图像生成器的比较

就在苹果重新思考“流”的同时，OpenAI 最近也凭借其 GPT-4o 模型超越了“扩散”的范畴。但他们的方法却有着根本的不同。

GPT-4o 将图像视为离散标记序列，就像句子中的单词一样。当您要求 ChatGPT 生成图像时，该模型每次预测一个图像标记，逐个构建图像。这为 OpenAI 带来了极大的灵活性：同一个模型可以在一个统一的标记流中生成文本、图像和音频。

代价是什么？逐个令牌生成可能很慢，尤其是对于大型或高分辨率图像。而且计算成本极其高昂。但由于 GPT-4o 完全在云端运行，OpenAI 不会受到延迟或功耗的限制。

简而言之：苹果和 OpenAI 都在超越扩散，但 OpenAI 是为其数据中心而建设，而苹果显然是为我们的钱包而建设。

Marcus Mendes