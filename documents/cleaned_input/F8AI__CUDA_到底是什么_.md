---
eid: 51a64622e29a
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:cuDNN
- pcb:EMC
- M7:NVIDIA
- M7:谷歌
- M7:META
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPk7o3JZDEvYtNuxtWypbhmG7IicRqS8zGz9UuD3H37XLAC1bd8N5hOlw/0?wx_fmt=jpeg)

“CUDA”到底是什么？
============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPI3AcuFibelic5oiboiaLLQLnn6ytu4ql5HSOSu9iambnniaQTreGjC0dIgjw/640?wx_fmt=jpeg&from=appmsg)

似乎去年每个人都开始谈论CUDA ：它是深度学习的支柱，是新硬件难以竞争的原因，也是NVIDIA 护城河和飙升市值的核心。通过 DeepSeek，我们得到了一个惊人的启示：它的突破是通过“绕过” CUDA 实现的，直接进入 PTX 层……但这实际上意味着什么？感觉每个人都想打破锁定，但在制定计划之前，我们必须了解我们面临的是什么。

CUDA 在 AI 领域的主导地位毋庸置疑，但大多数人并不完全了解 CUDA 到底是什么。有些人认为它是一种编程语言。其他人称它为框架。许多人认为它只是“NVIDIA 用来加快 GPU 速度的东西”。这些都不是完全错误的，许多聪明人都在试图解释这一点，但没有人能完全理解“CUDA 平台”的全部范围。

CUDA 不只是一个东西。它是一个庞大的分层平台— 技术、软件库和低级优化的集合，它们共同构成了一个庞大的并行计算生态系统。它包括：

*   一种低级并行编程模型，允许开发人员使用类似 C++ 的语法来利用 GPU 的原始功能。
    
*   一组复杂的库和框架——为 AI 等关键垂直用例提供支持的中间件（例如 PyTorch 和 TensorFlow 的 cuDNN）。
    
*   TensorRT-LLM 和 Triton 等一套高级解决方案，无需深厚的 CUDA 专业知识即可实现 AI 工作负载（例如 LLM 服务）。
    
      
    

…这只是冰山一角。

在本文中，我们将分解CUDA 平台的关键层，探索其历史演变，并解释为什么它对当今的 AI 计算如此重要。这为我们系列的下一篇奠定了基础，我们将深入探讨CUDA 为何如此成功。提示：这与市场激励的关系比与技术本身的关系更大。

让我们开始吧。🚀

CUDA 之路：从图形到通用计算

在 GPU 成为 AI 和科学计算的强大引擎之前，它们是图形处理器——用于渲染图像的专用处理器。早期的 GPU将图像渲染硬连线到硅片中，这意味着渲染的每个步骤（转换、照明、光栅化）都是固定的。虽然这些芯片对于图形来说很高效，但它们缺乏灵活性——它们不能用于其他类型的计算。

2001 年， NVIDIA 推出了GeForce3 ，这是第一款带有可编程着色器的GPU ，一切都发生了变化。这是计算领域的一次重大转变：

*   🎨之前：固定功能 GPU 只能应用预定义的效果。
    
*   🖥️之后：开发人员可以编写自己的着色器程序，解锁可编程图形管道。
    
      
    

Shader Model 1.0带来了这一进步，它允许开发人员编写小型的 GPU 执行程序来进行顶点和像素处理。NVIDIA 看到了未来的发展方向： GPU 不仅可以提高图形性能，还可以成为可编程的并行计算引擎。

与此同时，研究人员不久后就提出疑问：

> “🤔如果 GPU 可以运行图形小程序，我们可以将它们用于非图形任务吗？”

  

斯坦福大学的BrookGPU 项目是这方面的首批认真尝试之一。Brook 引入了一种编程模型，让CPU 将计算任务转移给 GPU — 这一关键思想为 CUDA 奠定了基础。

此举具有战略意义和变革意义。NVIDIA 不再将计算视为次要实验，而是将其作为首要任务，将 CUDA 深深嵌入其硬件、软件和开发者生态系统中。

CUDA 并行编程模型

2006 年，NVIDIA 推出了第一个通用 GPU 编程平台CUDA（“统一计算设备架构”）。CUDA 编程模型由两个不同的东西组成：“CUDA 编程语言”和“NVIDIA 驱动程序”。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPf5Y4ouQ0R9PM4jyXNBRjQUvAJwWXJRwZnQiay9wYVUWt2fkgBOFibMXQ/640?wx_fmt=png&from=appmsg)

CUDA 是一个分层堆栈，需要从驱动程序到内核进行深度集成

CUDA 语言源自 C++，经过增强，可直接公开 GPU 的低级功能，例如其“GPU 线程”和内存的概念。程序员可以使用这种语言定义“CUDA 内核”，即在 GPU 上运行的独立计算。一个非常简单的例子是：

通用数据架构

             \_\_global\_\_ void addVectors(float \*a, float \*b, float \*c, int n) { int idx = threadIdx.x + blockIdx.x \* blockDim.x; if (idx < n) { c\[idx\] = a\[idx\] + b\[idx\]; } }

  

CUDA 内核允许程序员定义自定义计算，访问本地资源（如内存）并使用 GPU 作为非常快速的并行计算单元。此语言被翻译（“编译”）为“PTX”，这是一种汇编语言，是 NVIDIA GPU 支持的最低级别接口。

但是程序如何在 GPU 上实际执行代码呢？这就是NVIDIA 驱动程序的作用所在。它充当CPU 和 GPU 之间的桥梁，处理内存分配、数据传输和内核执行。一个简单的例子是：

通用数据架构

             cudaMalloc(&d\_A, size); cudaMalloc(&d\_B, size); cudaMalloc(&d\_C, size); cudaMemcpy(d\_A, A, size, cudaMemcpyHostToDevice); cudaMemcpy(d\_B, B, size, cudaMemcpyHostToDevice); int threadsPerBlock = 256; // Compute the ceiling of N / threadsPerBlock int blocksPerGrid = (N + threadsPerBlock - 1) / threadsPerBlock; addVectors<<<blocksPerGrid, threadsPerBlock>>>(d\_A, d\_B, d\_C, N); cudaMemcpy(C, d\_C, size, cudaMemcpyDeviceToHost); cudaFree(d\_A); cudaFree(d\_B); cudaFree(d\_C);

请注意，所有这些都是非常底层的——充满了繁琐的细节（例如指针和“魔法数字”）。如果你出错了，你通常会通过难以理解的崩溃来通知你。此外，CUDA 公开了许多特定于 NVIDIA 硬件的细节——例如“warp 中的线程数”（我们不会在这里探讨）。

尽管面临诸多挑战，但这些组件让整整一代硬核程序员能够利用 GPU 解决数字问题的强大功能。例如，AlexNET在 2012 年点燃了现代深度学习。这得益于自定义 CUDA 内核，用于卷积、激活、池化和规范化等 AI 操作，以及 GPU 可以提供的强大功能。

虽然大多数人在听到“CUDA”时通常会想到CUDA 语言和驱动程序，但这远非全部，它只是里面的馅料。随着时间的推移，CUDA 平台变得越来越庞大，而原始首字母缩略词的含义也不再是描述 CUDA 的有用方式。

高级 CUDA 库：让 GPU 编程更简单

CUDA编程模型打开了通用GPU计算的大门，功能强大，但也带来了两大挑战：

1.  CUDA很难使用，甚至更糟糕……
    
2.  CUDA 对性能可移植性没有帮助
    
      
    

为 N 代编写的大多数内核在 N+1 代上“仍能正常工作”，但性能通常相当糟糕——远低于 N+1 代所能提供的峰值，尽管 GPU 最看重的是性能。这使得 CUDA 成为专业工程师的强大工具，但对于大多数开发人员来说，学习难度很高。但这也意味着每次推出新一代 GPU（例如 Blackwell 正在兴起）时都需要进行大量重写。

随着 NVIDIA 的成长，它希望 GPU 能够帮助那些在各自问题领域是领域专家但本身不是 GPU 专家的人。NVIDIA 针对此问题的解决方案是开始构建丰富而复杂的闭源高级库，以抽象出低级 CUDA 细节。这些库包括：

*   cuDNN（2014）——加速深度学习（例如卷积、激活函数）。
    
*   cuBLAS — 优化的线性代数例程。
    
*   cuFFT —GPU 上的快速傅里叶变换 (FFT)。
    
*   …还有许多其他。
    
      
    

借助这些库，开发人员无需编写自定义 GPU 代码即可利用 CUDA 的强大功能，NVIDIA 则负责为每一代硬件重写这些代码。这对 NVIDIA 来说是一笔巨大的投资，但它确实奏效了。

cuDNN 库在这个故事中尤为重要——它为谷歌的TensorFlow（2015 年）和 Meta 的PyTorch（2016 年）铺平了道路，使深度学习框架得以腾飞。虽然早期的人工智能框架也存在，但这些是第一个真正可扩展的框架——现代人工智能框架现在有数千个这样的 CUDA 内核，每个内核都很难编写。随着人工智能研究的蓬勃发展，NVIDIA 积极推动扩展这些库，以涵盖重要的新用例。

![图片描绘了一个分层堆栈，顶部是 AI 模型开发人员，用一个带闪光的笔记本电脑图标表示。下面是一朵标有 PyTorch 生态系统的云，位于标有 PyTorch 的红色块上方。下面还有三层：一个绿色块表示 CUDA 库，另一个绿色块表示 CUDA 语言，底部有一个蓝色块表示 NVIDIA 驱动程序。该结构突出显示了在 CUDA 框架内支持 PyTorch 所需的深度依赖链。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPclZw08Dh5I0PsQ0frafT2RKOicAFDKAmSmXjkVYicMAhHsTjju0P3VeA/640?wx_fmt=png&from=appmsg)

CUDA 上的 PyTorch 建立在多层依赖关系之上

NVIDIA 对这些强大的 GPU 库的投资使全世界能够专注于构建 PyTorch 等高级 AI 框架和 HuggingFace 等开发者生态系统。他们的下一步是制作可以开箱即用的完整解决方案——完全不需要了解 CUDA 编程模型。

完全垂直的解决方案，以缓解人工智能和 GenAI 的快速增长

人工智能的繁荣远远超出了研究实验室的范围——人工智能现在无处不在。从图像生成到聊天机器人，从科学发现到代码助手，生成式人工智能 (GenAI) 已在各个行业中蓬勃发展，为该领域带来了大量新应用和开发人员。

与此同时，新一波人工智能开发者涌现，他们的需求截然不同。在早期，深度学习需要高度专业的工程师，他们了解 CUDA、HPC 和低级 GPU 编程。现在，一种新的开发者（通常称为人工智能工程师）正在构建和部署人工智能模型，而无需接触低级 GPU 代码。

为了满足这一需求，NVIDIA 不仅提供库，还提供交钥匙解决方案，将所有底层功能抽象化。这些框架不需要深厚的 CUDA 专业知识，而是允许 AI 开发人员以最小的努力优化和部署模型。

*   Triton Serving——一种用于 AI 模型的高性能服务系统，允许团队在多个 GPU 和 CPU 上高效地运行推理。
    
*   TensorRT——一种深度学习推理优化器，可自动调整模型以在 NVIDIA 硬件上高效运行。
    
*   TensorRT-LLM – 一种更加专业的解决方案，专为大规模语言模型 (LLM) 推理而构建。
    
*   …还有许多（许多）其他的东西。
    

![图片显示了一个垂直堆栈，顶部是 AI 工程师，用一个带闪光的笔记本电脑图标表示。下面有四层：一个标有 TensorRT-LLM 的绿色块，其次是 CUDA 库，然后是 CUDA 语言，最后是底部标有 NVIDIA 驱动程序的蓝色块。分层结构突出显示了 CUDA 生态系统中 AI 开发所需的多个依赖项。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPKNR6aHUsKj3vozYz90icnmibpnGYlx8N81zeOdsic9OHUuy645cicYq0qg/640?wx_fmt=png&from=appmsg)

NVIDIA 驱动程序和 TensorRT-LLM 之间存在多个层

这些工具完全使 AI 工程师免受 CUDA 的低级复杂性的影响，使他们能够专注于 AI 模型和应用程序，而不是硬件细节。这些系统提供了显着的杠杆作用，从而实现了 AI 应用程序的水平扩展。

整个“CUDA 平台”

CUDA 通常被认为是一种编程模型、一组库，甚至只是“NVIDIA GPU 用来运行 AI 的东西”。但实际上，CUDA 远不止于此— 它是一个统一的品牌、一个真正庞大的软件集合和一个高度优化的生态系统，所有这些都与 NVIDIA 的硬件深度集成。因此，“CUDA”一词含糊不清 — 我们更喜欢使用“CUDA 平台”一词来澄清我们谈论的是更接近 Java 生态系统的东西，甚至是操作系统，而不仅仅是一种编程语言和运行时库。

![该图显示了 CUDA 生态系统的分层堆栈。顶部是 AI GPU 内核开发人员、AI 模型开发人员和 AI 工程师的图标，其中云代表 CUDA 内核和 PyTorch 生态系统。下面是 PyTorch、TensorRT-LLM、CUDA 库、CUDA 语言和基础 NVIDIA 驱动程序，突出显示了 CUDA 的复杂依赖关系。](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbvORFXpWToia706V8ic0ZuPyqdm3pmNMNOj73lVmKiaRia53aTpn4FcX4W9eWqySswicArzZWaUkLhHQ/640?wx_fmt=png&from=appmsg)

CUDA 的复杂性不断扩大：涵盖驱动程序、语言、库和框架的多层生态系统

CUDA 平台的核心包括：

*   庞大的代码库——数十年优化的 GPU 软件，涵盖从矩阵运算到 AI 推理的所有内容。
    
*   庞大的工具和库生态系统– 从用于深度学习的 cuDNN到用于推理的 TensorRT，CUDA 涵盖了大量的工作负载。
    
*   硬件调整性能——每个 CUDA 版本都针对NVIDIA 最新的 GPU 架构进行深度优化，确保顶级效率。
    
*   专有且不透明——当开发人员与 CUDA 的库 API交互时，幕后发生的许多事情都是闭源的，并且与 NVIDIA 的生态系统紧密相关。
    
      
    

CUDA 是一套功能强大但范围广泛的技术——一个完整的软件平台，是现代 GPU 计算的基础，甚至超越了 AI。

现在我们知道了“CUDA”是什么，我们需要了解它是如何取得如此成功的。这里有一个提示：CUDA 的成功并不在于性能，而在于战略、生态系统和动力。在下一篇文章中，我们将探讨是什么让 NVIDIA 的 CUDA 软件能够塑造和巩固现代 AI 时代。

Chris Lattner