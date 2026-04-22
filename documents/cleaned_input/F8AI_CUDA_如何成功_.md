---
eid: cd8cae272ae0
is_stale: false
matched_chains:
- core:NVIDIA
- core:Jensen Huang
- core:CUDA
- core:cuDNN
- storage:HBM
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPJ7tjX7RadaX2B8yQmkXWY2DiacktibWkwGys1hqhR4VrVdQltP7ldu8A/0?wx_fmt=jpeg)

CUDA 如何成功？
==========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPIF4pQEw9TFZ6ib9GIL4Lhbl5aop4MSDBwgxoW87MLFib86PZR7aiaY0BQ/640?wx_fmt=jpeg&from=appmsg)

如果我们作为一个生态系统希望取得进展，我们需要了解CUDA 软件帝国是如何变得如此占主导地位的。理论上，存在替代方案——AMD 的 ROCm、英特尔的 oneAPI、基于 SYCL 的框架——但实际上，CUDA 仍然是GPU 计算领域无可争议的王者。

这是怎么发生的？

答案不仅仅在于技术卓越性— 尽管技术卓越性也发挥着一定作用。CUDA 是一个通过出色的执行力、深度战略投资、连续性、生态系统锁定以及当然还有一点点运气而构建的开发者平台。

这篇文章详细分析了CUDA 为何如此成功，探索了 NVIDIA 战略的层面——从早期押注推广并行计算到紧密耦合PyTorch和TensorFlow等 AI 框架。最终，CUDA 的主导地位不仅是软件的胜利，也是长期平台思维的大师级成果。

让我们开始吧。🚀

  

CUDA 的早期发展

构建计算平台的一个关键挑战是吸引开发人员学习和投资它，如果你只能瞄准小众硬件，就很难获得发展势头。在精彩的“Acquired”播客中，Jensen Huang 分享了 NVIDIA 早期的一个关键策略，即保持其 GPU 跨代兼容。这使 NVIDIA 能够利用其已经广泛使用的游戏 GPU的安装基础，这些 GPU 用于运行基于 DirectX 的 PC 游戏。此外，它使开发人员能够在低价台式电脑上学习 CUDA，并扩展到价格高昂的更强大的硬件。

![图表显示了 NVIDIA 的收益，按汽车、数据中心、游戏、OEM 和 IP 以及专业可视化进行划分](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPhzicicv1HZiaMGwwRY5h7YvcNCgh2dV7KQUhyqvYibNicKhuRKTpbmneHGQ/640?wx_fmt=png&from=appmsg)

现在看来，这似乎很明显，但在当时，这是一个大胆的赌注：NVIDIA 并没有创建针对不同用例（笔记本电脑、台式机、物联网、数据中心等）优化的单独产品线，而是构建了一条连续的 GPU 产品线。这意味着要接受权衡——例如功率或成本效率低下——但作为回报，它创建了一个统一的生态系统，每个开发人员对 CUDA 的投资都可以无缝地从游戏 GPU 扩展到高性能数据中心加速器。这一策略与苹果维护和推动其 iPhone 产品线向前发展的方式非常相似。

这种方法有双重好处：

1.  降低进入门槛——开发人员可以使用他们已有的 GPU 学习 CUDA，从而轻松进行实验和采用。
    
2.  创造网络效应——随着越来越多的开发人员开始使用 CUDA，更多的软件和库被创建，使得该平台变得更有价值。
    
      
    

早期的安装基础使 CUDA 从游戏扩展到科学计算、金融、人工智能和高性能计算 (HPC)。一旦 CUDA 在这些领域获得关注，它相对于其他产品的优势就变得显而易见：NVIDIA 的持续投资确保 CUDA 始终处于 GPU 性能的前沿，而竞争对手则难以建立可比的生态系统。

抓住并驾驭人工智能软件的浪潮

随着深度学习的爆发式发展， CUDA 的主导地位得到了巩固。2012 年，开启现代人工智能革命的神经网络AlexNet使用了两块 NVIDIA GeForce GTX 580 GPU 进行训练。这一突破不仅证明了GPU 在深度学习方面速度更快，还证明了它们对于人工智能的发展至关重要，并促使CUDA 迅速成为深度学习的默认计算后端。

随着深度学习框架的出现（最引人注目的是TensorFlow（谷歌，2015 年）和PyTorch（Meta，2016 年），NVIDIA抓住了机遇，投入巨资优化其高级 CUDA 库，以确保这些框架在其硬件上尽可能高效地运行。NVIDIA 并没有让AI 框架团队自己处理低级 CUDA 性能调整，而是通过积极改进cuDNN和TensorRT来承担这一负担，正如我们在第 2 部分中讨论的那样。

此举不仅使PyTorch 和 TensorFlow在 NVIDIA GPU 上的运行速度显著加快，还使 NVIDIA 能够紧密集成其硬件和软件（这一过程称为“硬件/软件协同设计”），因为它减少了与 Google 和 Meta 的协调。每一代主要硬件都会推出新版本的 CUDA，以利用硬件的新功能。人工智能社区渴望速度和效率，非常愿意将这一责任委托给 NVIDIA，这直接导致这些框架与 NVIDIA 硬件绑定在一起。

![圆形图描绘了新的 AI 研究技术、扩展的 CUDA 库和新的硬件功能之间的相互关系](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPn4LsyGvWHjXwAjBM9Q5ibDkxHpDjUHtwuvthWYLR3iarD12tgibD5fjHA/640?wx_fmt=png&from=appmsg)

但为什么谷歌和 Meta 会让这种情况发生呢？事实是，谷歌和 Meta并没有专注于构建广泛的 AI 硬件生态系统——他们专注于利用 AI 来增加收入、改进产品和解锁新研究。他们的顶级工程师优先考虑影响深远的内部项目，以推动公司内部指标。例如，这些公司决定 构建自己的专有 TPU 芯片——倾注精力优化自己的第一方硬件。将GPU的控制权交给 NVIDIA是合情合理的。

替代硬件制造商面临着一场艰苦的战斗——试图复制庞大且不断扩展的 NVIDIA CUDA 库生态系统，而没有同等程度的整合硬件重点。竞争对手的硬件供应商不仅在苦苦挣扎，而且还陷入了无休止的循环中，总是在 NVIDIA 硬件上追逐下一个 AI 进步。这也影响了 Google 和 Meta 的内部芯片项目，从而催生了众多项目，包括 XLA 和 PyTorch 2。我们可以在后续文章中深入探讨这些内容，但尽管抱有一些希望，但我们今天可以看到，没有什么能让硬件创新者匹敌 CUDA 平台的功能。

随着每一代硬件的推出，NVIDIA 的差距都在不断扩大。然后突然之间，在 2022 年末，ChatGPT 突然出现，随之而来的是，GenAI 和 GPU 计算也成为主流。

利用生成式人工智能的浪潮

几乎一夜之间，对人工智能计算的需求猛增——它成为价值数十亿美元的行业、消费者应用和竞争性企业战略的基础。大型科技公司和风险投资公司向人工智能研究初创公司和资本支出建设投入了数十亿美元——这些资金最终直接流向了 NVIDIA，这是唯一能够满足爆炸式增长的计算需求的公司。

随着对 AI 计算的需求激增，企业面临着一个严峻的现实：训练和部署 GenAI 模型的成本极高。每提高一点效率，无论多小，都会转化为大规模的节省。由于NVIDIA 的硬件已经在数据中心扎根，AI 公司面临着一个严峻的选择：针对 CUDA 进行优化，否则就会落后。几乎在一夜之间，该行业转向编写CUDA 专用代码。结果如何？AI 突破不再单纯由模型和算法驱动，它们现在取决于从CUDA 优化代码中提取每一滴效率的能力。

![图表描述了 FlashAttention-3 的架构，以存储在 HBM 中与在 SRAM 中计算来区分](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPMAqf6M1GyicEicvItP5VQz0s0NMYm0ujZ0k2zwMIZHGyAHr6fRrX1FdQ/640?wx_fmt=png&from=appmsg)

以FlashAttention-3为例：这种尖端优化大幅降低了运行 Transformer 模型的成本— 但它是专为Hopper GPU构建的，通过确保只有在其最新硬件上才能获得最佳性能，强化了NVIDIA 的锁定。持续的研究创新也遵循了同样的轨迹，例如当DeepSeek 直接进入 PTX 汇编时，在尽可能低的水平上获得了对硬件的完全控制。随着新的NVIDIA Blackwell架构即将问世，我们可以期待行业再次从头开始重写一切。

强化循环助力 CUDA 的掌控

该系统正在加速和自我强化。生成式人工智能已成为一股不可阻挡的力量，推动着对计算的无止境的需求，而NVIDIA 则掌握着所有主动权。最大的安装基础确保了大多数人工智能研究都在CUDA中进行，这反过来又推动了对优化 NVIDIA 平台的投资。

![早期圆形图的扩展，这次覆盖了新硬件功能、数据中心资本支出竞赛、CUDA 特定算法和新 AI 研究技术的相互关系](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPB2TdwRXFohtrIh04icu0DzepaKlf8C4Lqv0WHWicU8bku9IbaelkbkCw/640?wx_fmt=png&from=appmsg)

每一代 NVIDIA 硬件都会带来新功能和新效率，但它也需要新的软件重写、新的优化以及对 NVIDIA 堆栈的更深层次依赖。未来似乎是不可避免的：CUDA 对 AI 计算的控制只会越来越紧。

但 CUDA 并不完美。

巩固CUDA 主导地位的因素也正在成为瓶颈——技术挑战、效率低下以及更广泛的创新障碍。这种主导地位是否真的对AI 研究界有利？CUDA对开发人员有利，还是仅对NVIDIA 有利？

让我们回顾一下：我们研究了CUDA 是什么以及它为什么如此成功，但它真的好吗？我们将在第 4 部分中探讨这个问题——请继续关注，如果您觉得本系列有用，或者有建议/要求，请告诉我们！🚀

Chris Lattner