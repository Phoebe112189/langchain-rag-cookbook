---
eid: e555c3ba3cb0
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9ED99YMWMK1HpEUkDpZTpKGicAL6hOaAL4r97DBJMtbx9tGtZtD5vjicshA/0?wx_fmt=jpeg)

树莓派的新款AI HAT为本地LLM增加了8GB内存
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Jeff Geerling

![Raspberry Pi AI HAT+ 2](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDXl30AjPAX8lyzV5lnKCs1ibMOibGVGGqhylYhgcVaHW4cdSPiahcB2bkw/640?wx_fmt=jpeg&from=appmsg)

树莓派推出了售价130 美元的全新 AI HAT+ 2，其中包括 Hailo 10H 和 8 GB LPDDR4X RAM。

因此，Hailo 10H 能够完全独立运行 LLM，从而释放树莓派的 CPU 和系统内存用于其他任务。该芯片最大功耗为 3W，除了具备与早期搭载 Hailo 8 的 AI HAT 相同的 26 TOPS INT4 机器视觉性能外，还拥有 40 TOPS 的 INT8 NPU 推理性能。

实际上，它并没有听起来那么神奇。

你仍然无法升级树莓派的内存，但至少这样一来，如果你_确实_需要人工智能协处理器，就不必占用树莓派的内存来运行程序了。

而且它比在树莓派上运行外置显卡要便宜得多，体积也小得多。从这个意义上讲，它比微软强行塞进其“人工智能电脑”里的那些愚蠢的NPU更有用。

但除了极少数特殊情况外，它仍然是一种为了解决并不存在的问题而提出的解决方案。

除了每次测试人工智能硬件时都感觉自己生活在“涡轮加速器”的世界里之外，我还发现这些产品的市场宣传非常模糊，应用范围也不够广泛。

例如，Hailo 10H 的广告宣传称，富士通正在演示自助结账的自动损耗检测功能。

这当然不是一个毫无价值的用例，但我从未需要这样做。我感觉这块板子更适合开发用途，供那些想把 10H 部署到其他设备中的用户使用，而不是作为解决单个树莓派用户所面临问题的完整方案。

尤其是当涉及到主要功能时：运行推理，就像使用 LLM 一样。

LLM 在 AI HAT+ 2 上的性能
--------------------

我在 8 GB 的 Pi 5 上运行了所有程序，这样就可以进行公平的比较，在 Pi 的 CPU 上运行与在 AI HAT 的 NPU 上运行相同的模型。

它们都配备了相同的 8GB LPDDR4X 内存配置，因此_理想情况下_，它们的性能应该相似。

我测试了Hailo迄今为止推出的所有型号，并进行了比较，Pi 5 与 Hailo 10H：

![树莓派 AI HAT+ 2 - NPU 与 CPU 的推理性能对比](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDibukXAIB2giaR1ymmgZC5LLB9oJBkfpHuDuyM8sjBI1yoFRwBoEnOpog/640?wx_fmt=jpeg&from=appmsg)

树莓派的内置CPU性能远超Hailo 10H。

Hailo 真正接近 Qwen2.5 Coder 1.5B 的版本才算得上是真正的接近。

大多数情况下，它的_效率略高一些：_

![树莓派 AI HAT+ 2 - NPU 与 CPU 的推理效率对比](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9ED2wAu2jic64qgllzwjMicqOs4eVaOf0dd3Dhr8jjQvIZA8NN5AkeIeUyA/640?wx_fmt=jpeg&from=appmsg)

但仔细观察功耗，我们就能明白为什么Hailo跟不上潮流了：

![树莓派 AI HAT+ 2 - NPU 与 CPU 的功耗比较](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDm4KFG0EObicbd9JSZ4cM5C1G11g1106jic9YzN4ib08NfU0FmiaYTHmf2g/640?wx_fmt=jpeg&from=appmsg)

Pi 的 CPU 可以达到其最大功率限制（SoC 为 10W），这比 Hailo 的功率限制（3W）高得多。

在树莓派上 Qwen 30B
--------------

所以，性能是它的瓶颈，但8GB的内存才是限制LLM应用（而非仅仅依靠树莓派的CPU运行）的最大因素。树莓派5最高可选配_16GB_内存，这相当于目前市面上不错的消费级显卡的内存容量¹。

因此，许多量化的中等规模模型的目标是使用 10-12 GB 的 RAM（为上下文留出空间，上下文又会占用 2 GB 以上的 RAM）。

几周前，ByteShape 将 Qwen3 30B A3B 指令集装到了 16GB 的树莓派 5 上。虽然这篇文章与 LLM 无关，但简而言之，他们找到了一种新颖的方法，可以将模型压缩到 10GB 的内存中。

虽然损失了一些质量，但就像 JPEG 一样，它仍然足以轻松通过所有人为设计的测试（例如构建待办事项列表应用程序或对复杂列表进行排序），而我在 Hailo 10H 上运行的小型模型未能很好地完成这些测试（有关详细信息，请参阅本文前面的视频）。

![树莓派 16GB，运行 Qwen3 30B 型号](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDkyic23QOyjMDkQCRxjVrfmUGibZNruQpDS6bOgsyPmEwRtfmF8fFmUeA/640?wx_fmt=jpeg&from=appmsg)

为了测试 30B 模型，我按照我博客上的这篇指南安装了 llama.cpp，并下载了压缩模型。

我让它生成一个单页待办事项列表应用，它的速度仍然不算快（毕竟我们说的是树莓派 CPU 和 LPDDR4x 内存），但过了一会儿，它给了我这个结果：

![树莓派 16GB Qwen3 生成的待办事项列表应用程序](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDOgNkHYHpIA0IicnwibKvM17sqZzTp0XThQVeicrmFUOEkbxNVp3xiaMHcw/640?wx_fmt=jpeg&from=appmsg)

它完全符合我的所有要求：

*   我可以输入任意数量的项目
*   我可以拖动它们来重新排列它们
*   我可以勾选已完成的项目，它们就会移到列表底部……

说实话，即使使用免费的本地模型，也能完成很多小任务，这真是太不可思议了……即使是在树莓派上也能做到。自然语言编程在我刚入行的时候还只是个梦想。

除了对谷歌、OpenAI、Anthropic 等公司消耗全世界的资金和资源来做这些事情感到愤怒之外——更不用说毁掉了成千上万初级开发人员的职业生涯——看到 NLP 在非常严格定义的例子上发挥作用，还是挺酷的。

计算机视觉基准测试
---------

但我认为这个 HAT 不是运行本地私人 LLM 的最佳选择（至少不是作为主要目标）。

它的_优势_在于视觉处理。但最初的AI HAT在这方面也很出色！

在我的测试中，Hailo 的hailo-rpi5-examples还没有针对这款新的 HAT 进行更新，即使我手动指定了 Hailo 10H，模型文件也无法加载，或者在检测到板子后会遇到错误。

但是树莓派的模型可以运行，所以我用摄像头模块 3 测试了它们：

![树莓派 AI HAT+ 2 以 30fps 的帧率运行 YOLO 视觉模型。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9ED3Z9bE7lgpJsibsKJaibzy0BQoqoq8LCOeCWuH6Qd8DoTebODYDMt3Upw/640?wx_fmt=jpeg&from=appmsg)

我把它指向我的桌子，它能够识别出我的键盘、我的显示器（它认为那是一台电视）、我的手机，甚至连藏在桌子后面的鼠标都识别出来了。

一切运行得都很快——比在树莓派 CPU 上快 10 倍——但问题是，我可以用_原版_AI HAT（110 美元）或AI 摄像头（70 美元）做同样的事情。

如果你_只_需要视觉处理功能，我建议你选择其中一款。

AI HAT+ 2 的主要特点是能够以“混合”模式运行，在这种模式下，它可以处理机器视觉（来自摄像头或视频流的帧），同时还可以运行推理（如 LLM 或文本转语音）。

![树莓派 AI HAT+ 2 混合推理和视觉功能无法正常工作](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKKJ8xK3SJ7x70nlqibAib9EDfuVsYmEKkBt9ibtiboLPMmMrXLAtMLv1HwMfZGKBbUz2obrc5rm0MmsQ/640?wx_fmt=jpeg&from=appmsg)

不幸的是，当我尝试同时运行两个模型时，遇到了段错误或“设备未就绪”的错误，而且由于 Hailo 没有任何可用的示例，我不得不放弃在本文发布前解决这个问题。

就像最初的 AI HAT 一样，它也经历了一些成长的阵痛。

似乎大多数名称中带有“AI”的硬件都是先开发硬件，软件随后才推出——甚至可能根本没有软件。至少从树莓派的过往记录来看，软件_最终还是会_推出的，只是……这些解决方案通常只适用于一些非常小众的应用场景。

结论
--

8 GB 内存虽然有用，但还不足以让这款 HAT 比直接购买内存更大的 16GB Pi 更有优势，后者会更灵活，模型运行速度也更快。

这款扩展板的主要应用场景可能是对功耗要求较高的应用，这类应用需要同时进行视觉处理_和_推理。但即便如此……也很难说“买它就对了”，因为只需多花几瓦的功耗，树莓派就能配合售价 70 美元的AI 摄像头或售价 110 美元的AI HAT+进行视觉处理，从而获得更好的推理性能。

除了以低于 10 瓦的功耗运行微型 LLM 之外，或许你的想法是将 AI HAT+ 2 用作开发套件，用于设计使用 10H 芯片的设备，例如自助结账扫描仪（这些设备甚至可能无法在树莓派上运行）？我不确定。

jeffgeerling.com