---
eid: cbdf17a2690e
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMbvk3KTU5EibfFicibxXt1z8ZicMttZj24cQn4ia5prtjIgPSXz1yS7GWwRg/0?wx_fmt=jpeg)

OCR 比较：Tesseract、EasyOCR、PaddleOCR 和 MMOCR
==========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMlRiaRgYLibGXgZ3IXKfncbn2dSZOib9ibSSf29epcapiaet688D3KnFF4Tg/640?wx_fmt=jpeg&from=appmsg)

您可能知道有很多开放且可免费使用的光学字符识别引擎。但要知道它们之间的性能对比并不容易跟踪或测试。我见过以下说法：

*   在 CPU 上使用 Tesseract，但如果有 GPU 可用，请使用 EasyOCR
*   Tesseract 擅长处理单个字符，而 EasyOCR 则最擅长处理完整的单词。

这是真的吗？我会给你展示一个工具来帮你找出答案。

我偶然发现了这个由Laurence Dewaele制作的🤗（huggingface）空间。

https://huggingface.co/spaces/Loren/Streamlit\_OCR\_comparator

它允许您比较这四种 OCR 方法之间的文本识别结果：

**Tesseract OCR**
-----------------

Tesseract OCR 是一款免费的开源光学字符识别引擎，由惠普开发，后来由谷歌维护，于 2014 年发布了一次重大更新（Tesseract 3.0），并于 2018 年发布了另一次更新（Tesseract 4.0）。

EasyOCR
-------

EasyOCR 由 Jaided AI 开发，该团队由专门开发计算机视觉和机器学习应用程序的软件工程师组成。EasyOCR 的第一个版本于 2019 年 8 月发布，从那时起，它就受到了使用 OCR 技术的开发人员、研究人员和学生的欢迎。

MMOCR
-----

MMOCR（多模态光学字符识别）是由 OpenMMLab 开发的开源 OCR（光学字符识别）项目。它于 2020 年首次发布，由于其在从图像和视频中识别文本方面的高准确率而广受欢迎。

PaddleOCR（PPOCR）
----------------

基于PaddlePaddle的多语言OCR工具包（实用的超轻量级OCR系统，支持80+语言识别，提供数据标注和合成工具，支持服务器、移动、嵌入式和物联网设备之间的训练和部署）

我从FUNSD数据集上传了一张测试图像。该过程分为两个阶段。首先，每个 OCR 解决方案都会对页面进行文本检测。这将返回带有其发现的单词/片段位置的边界框。虽然它们都支持多种语言，但我在这里只测试英语。我将超参数保留为默认值，（徒劳地）希望开发人员已经找到了最常见场景的最佳设置。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMzCLB1jIlN3y6zxk0tQlLdE9qDFGESwR2Lluibaibemz81UibiadbjGQmXg/640?wx_fmt=png&from=appmsg)

我从 FUNSD 数据集中获取了一个示例文档

然后您将看到文本检测的结果。您能发现差异吗？

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGM7oGpb8x0n21fQYhn1qNUMtsiab5nXJIubucXYYiaCKGWKYc7lne0z6HQ/640?wx_fmt=png&from=appmsg)

让我们详细地看一下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMk129ibW4HiaIhfopRnxOwrdNEc0CMU0YYuicXiafwNSdwI2Q83licEiaPQiaw/640?wx_fmt=png&from=appmsg)

**Tesseract OCR 文本框检测**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMicOCfxgv1X0iacafA9ibu8QKhdONdAuClvX0vI5ZjB112Xwkdz0qCgT0A/640?wx_fmt=png&from=appmsg)

**MMOCR 文本检测**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMrURTII3njp849rmeO3BammAHDwcbULZr9TmlEEtpaIwYpERxIucic2w/640?wx_fmt=png&from=appmsg)

**EasyOCR 找到的文本区域**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMibMk9rDoG6ic9yF3LcEIFicjhLnrgMd7sanCxh12poN8abFh9wzJIuQvQ/640?wx_fmt=png&from=appmsg)

**Paddle OCR 文本边界框**

**观察结果：**

Tesseract 似乎遗漏了文本，并破坏了一些原本应该放在不同框中的单词。MMOCR 也存在同样的问题，但程度较轻。我认为 EasyOCR 和 PPOCR 在这方面的表现不相上下，但我喜欢 PPOCR 是唯一一个有倾斜（而非直）框的软件。

为什么文本检测很重要？因为 OCR 解决方案不是对整个页面进行识别，而是对在其中发现文本的这些框进行识别。布局感知对获得更准确的 OCR 结果有很大帮助。下一步是选择我们将使用四个文本检测中的哪一个将这些结果提供给实际识别步骤。我选择了 Paddle OCR，同样对每个 OCR 实现使用默认参数。

以下是一些结果：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMnJaK7aruM7ArRC2twjPibBybX4cGoibcOYAevVvzSGMDJ18f9csLHSVg/640?wx_fmt=png&from=appmsg)

在这种情况下，PPOCR 似乎胜出。单词下面的行对于 OCR 来说可能非常困难。在最后一个例子中，MMOCR 似乎会编造单词，例如“Reply”而不是“R&D”。也许它默认使用字典。

Tesseract OCR 需要使用自己的检测，因此遗憾的是结果不能完全一对一进行比较。下面的结果出奇地糟糕。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL3vGNvZnpnDZibSGDW68nGMZhp22lvSQY6Q8Jt9QAknTOwBZ6o8A0Zc9hzqNBjutbScg0o0S1bicYw/640?wx_fmt=png&from=appmsg)

**结论**

很难比较 OCR 解决方案，因为它们在不断发展，而且远不止我在这里谈论的四种。我尝试的上述文档只是一个示例，并且使用默认参数。所以对这些结果持保留态度。（或持保留态度）我必须提到，这也取决于 OCR 应用程序。一种解决方案可能更适合文档，而另一种解决方案更适合读取车牌等内容。Laurence Dewaele的 🤗 空间在这方面确实有所帮助。试试看！