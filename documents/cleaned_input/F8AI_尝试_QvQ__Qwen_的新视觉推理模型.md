---
eid: b750e5898bbc
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGia2wBPRtRIrPA6BxPfrfy8BDQiccEw0HM2ZiaDO34AwIzJeibhwe4NZdiaQ/0?wx_fmt=jpeg)

尝试 QvQ——Qwen 的新视觉推理模型
=====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我以为我们已经在 2024 年完成了主要模型的发布，但显然并非如此：阿里巴巴的 Qwen 团队刚刚放弃了 Apache 2.0 许可的 QvQ-72B-Preview，“这是一个专注于增强视觉推理能力的实验研究模型”。

他们的博客文章标题为“QvQ：用智慧看世界”——与他们11 月份几周前发布的QwQ 公告“QwQ：深刻思考未知的边界”类似。

它是 QwQ 的视觉后续产品，我之前写过关于它的文章。QwQ 是一个令人印象深刻的开放许可推理扩展模型：给它一个提示，它会在尝试得出一个好的答案的同时大声思考许多标记，类似于 OpenAI 的 o1 和 o3 模型。

新的 QvQ 为该组合添加了视觉效果。您可以在 Hugging Face Spaces 上试用它— 它接受一张图片和一个提示，然后输出一个_非常_长的响应，它会仔细思考您提出的问题。没有发送后续提示的选项。

我用它尝试了很多东西，结果好坏参半——但看到它如何解决问题真的很有趣。

我最成功的提示是“数一数鹈鹕”，并附上以下图片：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGMJ5I6ibc7vXuT575ZQ17WTynvN0ua7nKgLIBV7x1rnyVfwEJTnSR8RA/640?wx_fmt=jpeg&from=appmsg)

以下是完整回复。其中一些重点：

> 我拍了一些鹈鹕的照片，我需要数一数它们的数量。让我看看……首先，我知道鹈鹕是那些长着巨大喙的大型鸟类，对吧？\[...\]
> 
> 让我再数一遍，这次要更仔细一些。从左边开始：
> 
> 1.  第一只鹈鹕完全清晰可见，站在最前面。
> 2.  在它后方稍微靠右的位置，是第二只鹈鹕。
> 3.  再往后看，有第三只鹈鹕。
> 4.  在这只鹈鹕旁边，还有第四只鹈鹕。
> 
> 所以，总共有四只鹈鹕。但是，我注意到在图片的最右边，有另一只鸟的一部分，可能是鹈鹕的背部或尾羽，但它没有完全进入画面，所以我认为我不应该把它算作一只完整的鹈鹕。

它使用的语气让我感到很有趣，“首先，我知道鹈鹕是那些有巨大喙的大鸟，对吧？”

我也在一张更难的图像上尝试了这个方法— — 它数到了 17，对我来说看起来差不多正确，但老实说，我自己在处理那张图像时也遇到了麻烦。

我输入了o3 未能解决的一个 ARC-AGI 难题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnGJIicfDMuzlx9tgFibV60H2cTHARhHMqC7yhm7KCkvibMlEQFgRa9DqTdQ/640?wx_fmt=png&from=appmsg)

它产生了一个非常冗长的思路，几乎完全是错误的，但其中有一些有趣的“想法”：

> \[...\] 让我尝试用细胞自动机规则来思考，就像康威的生命游戏一样。
> 
> 在生命游戏中，下一代每个细胞的状态由其当前状态和其八个邻居的状态决定。
> 
> 或许类似的规则也适用于此。

最后，我让它根据这张图片“估计一下恐龙的高度”（它正确地指出，这实际上是一条充气龙）：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLS6LRXNib9Piazdg9Nb95FnG6icDsQdMB3x0gicdjIM2FKren0Jw7w9FUq3JKgN5Wa2tPIb1ibRvmWp1A/640?wx_fmt=jpeg&from=appmsg)

由于缺乏已知高度相当的物品，我不确定这项任务是否可行。不过它做得很好！我特别喜欢它的开头：

> 所以我买了这个充气圣诞装饰，它是一条龙！但不是普通的龙——它是一条戴着圣诞帽和红白围巾的绿龙。还有，背上还有一只驯鹿，也戴着圣诞帽，抓着龙的翅膀。它非常喜庆和多彩，有很多鲜艳的绿色、红色和黄色。
> 
> 龙有一双大大的、友善的眼睛和一张笑脸，看起来非常开心。它的翅膀张开，脚上有白色的爪子。驯鹿是棕色的，长着鹿角，似乎很享受骑在龙背上的感觉。
> 
> 现在的问题是，这个充气龙有多高？我需要估计一下它的高度。让我想想。我站在它旁边，我大约有 5 英尺 10 英寸高。龙肯定比我高。大概有 8 或 9 英尺高？但我应该尽量更精确一些。

我不知道它是如何确定自己的身高是 5 英尺 10 英寸的！

#### 本地运行QvQ

到目前为止，我的所有实验都使用了托管的 Hugging Face 演示。我希望很快能在自己的笔记本电脑上试用它——我认为它应该刚好适合 64GB 的 M2，也许量化程度会更低。

现在的选择是：

*   Hugging Face 上的Qwen/QVQ-72B-Preview具有 GPU 模型权重，可与 Hugging Face Transformers 和qwen-vl-utils Python 包一起使用。
*   Prince Canuma将 Apple MLX 框架的模型转换为mlx-community/qvq-72b-preview，并使其与他出色的mlx-vlm包一起工作。

作为 Ollama qwq 端口的满意用户，我希望他们也能很快添加 QvQ 版本。

  

Simon Willison