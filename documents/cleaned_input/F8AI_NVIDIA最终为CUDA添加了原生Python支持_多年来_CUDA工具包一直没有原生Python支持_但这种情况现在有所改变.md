---
eid: 116ce46973b5
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJWwFmEAFIBLyIlGfo43nabiaMNBqs4buhI9UDxsibicjX4fib2FibkrPY1EsqB2EhRXHtfRJqluVw4E9g/0?wx_fmt=jpeg)

NVIDIA最终为CUDA添加了原生Python支持：多年来，CUDA工具包一直没有原生Python支持，但这种情况现在有所改变
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

根据GitHub 的 2024 年开源调查，2024 年，Python 将成为世界上最受欢迎的编程语言，超越 JavaScript 。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJWwFmEAFIBLyIlGfo43nabIlDRaTDMibEUt3f1KtEwRxkqmj6UkNNI3XfeicIwHI88emFDDGFgKzhw/640?wx_fmt=jpeg&from=appmsg)

多年来，NVIDIA 的CUDA软件工具包一直没有原生 Python 支持。但这种情况现在有所改变。

在 GTC 上，NVIDIA 宣布其 CUDA 工具包将原生支持并全面集成 Python。开发人员将能够使用 Python 在 GPU 上直接执行算法式计算。

CUDA 架构师Stephen Jones在最近的 GTC 会议的一次演讲中表示：“我们一直在努力将一流的加速 Python 引入 CUDA 堆栈。”

对于程序员来说，影响是巨大的。CUDA 源于 C 和 C++，现在程序员无需了解这些编程语言即可使用该工具包。

“CUDA 的 Python 不应该看起来像 C。它应该看起来像 Python，”琼斯说。

> “Python CUDA 不仅仅是将 C 语言翻译成 Python 语法。”  
> **——Stephen Jones，CUDA 架构师**

程序员可以使用自然的 Python 接口和调用函数和库的脚本模型来创建在 NVIDIA GPU 上执行的 AI 程序。

“Python CUDA 不仅仅是将 C 语言翻译成 Python 语法。它必须对 Python 开发人员来说是自然而然的事情，”Jones 说。

原生 Python 打开新大门
---------------

NVIDIA 在 CUDA 上对 Python 的原生支持为数百万开发人员打开了开发工具包。CUDA 以前要求开发人员了解 C++ 或 Fortran。该编程工具包有一些 Python 工具，但并未提供原生支持。

Futurum Group 的数据显示，到 2023 年，CUDA 用户数量仅为 400 万，高于 2020 年的 200 万。但 Python 是世界上增长最快的语言。NVIDIA 将获得数百万 Python 程序员的青睐，尤其是在印度和巴西等发展中国家，这些国家的程序员为开源项目做出了巨大的贡献。

Python 支持还将使 NVIDIA 的基础设施在新兴市场中投入使用。大部分 NVIDIA GPU 都在美国和欧洲，但印度的电信和基础设施公司正在建设大型 GPU 设施，这些设施将在未来几年投入运营。

NVIDIA 正在大力招募程序员，并希望支持更多编程语言，包括 Rust 和 Julia。

如何构建 Pythonic CUDA
------------------

CUDA 包括库、SDK、编译器、主机运行时、工具以及预打包的软件和算法。NVIDIA 已将部分内容添加到整个Pythonic CUDA 堆栈中。

NVIDIA 的重点是提供 GPU 加速，而无需脱离 Python。CUDA Python 不能只是内核产品；它需要跨堆栈的所有内容和流畅的执行流程，Jones 说。

“你必须能够编写一个内核并将其放入 PyTorch，但你还必须能够调用 Pythonic 库和所有这些其他东西，”琼斯说。

实际上，编译器层什么都没有，因为它是围绕即时 (JIT) 编译构建的。这大大减少了堆栈中 GPU 树中的依赖项数量。

“保持所有层之间的互操作性将极大地提高生产力，并能够端到端使用 Python，”琼斯说。

最初，NVIDIA 构建了基本的 Python 绑定（其中包括运行时编译器）和 Python 库，例如 cuPyNumeric，它是 Python 中最广泛使用的计算库 NumPy 的替代品。cuPyNumeric 只需更改一个导入指令，NumPy 代码就可以从在 CPU 上运行转变为在 GPU 上运行。

> CUDA Core 是“对 CUDA 运行时的 Python 化重新构想，使其自然而然地成为 Python。”  
> **—— CUDA 架构师 Stephen Jones  
> **

去年，NVIDIA 制作了CUDA Core，Jones 称其为“对 CUDA 运行时的 Python 化重新构想，使其自然而然地成为 Python 原生版本”。

CUDA Core 具有 Python 的执行流程，该流程完全处于过程中并且严重依赖于 JIT 编译。

“你不应该放弃命令行编译器或类似的东西，你应该完全处于过程中，”琼斯说，并补充说，这大大减少了堆栈中 GPU 树中的依赖关系数量。

NVIDIA 创建了一个名为 NVMath Python 的库，它为主机端和设备端库调用提供了统一的接口。Jones 表示，融合库调用的能力可以带来巨大的性能提升。

该公司还构建了可以直接从 Python 代码访问加速 C++ 库的库。

“因为这是建立在我们多年来构建的底层基础设施之上的……我们没有用 Python 重新实现它们。我们确保它链接到底层经过微调的 C++ 代码中，这样你的性能差异就可以忽略不计，”琼斯说。

NVIDIA 还添加了分析器和代码分析器工具。

编程模型
----

Python 使编码变得简单，程序员不必太担心底层硬件。考虑到这一点，NVIDIA 正在添加一个与更高级别抽象一致的编码层，以便在 GPU 上执行。

这种新的编程模型称为 CuTile 接口，首先为 Pythonic CUDA 开发，稍后将推出针对 C++ CUDA 的扩展。

CuTile“从根本上来说更加柏拉图式”，因为如今的 Python 程序员更多地考虑数组而不是线程（这更像是 C++ 的特性）。

开发人员无法神奇地获取 Python 代码并将其导出用于 GPU 加速。CUDA 通常会将问题分解为数千个较小的块，然后在 GPU 上单独处理。

这些块被分成更小的块，每个块运行数千个线程来处理单个元素。这些线程组合成一个单一的操作。

在线程级别并行处理单个元素的能力赋予了 GPU 强大的计算能力。

但 NVIDIA 认为 GPU 执行并不需要深入到线程级别。处理也可以在中间的图块级别进行，而这正是 CuTile 编程模型的用武之地。

> 与 C++ 不同，Python 在设计上并不是细粒度的。

CuTile 能够高效地将阵列映射到 GPU，且粒度更小，这使得代码更易于理解和调试。“从根本上讲，它的性能是一样的，”Jones 说道。

图块中的数据可以构造为向量、张量或数组。编译器可以更好地将整个数组操作从一个线程块映射到 GPU。

“编译器通常会做得比我更好，因为编译器深刻理解我在做什么......\[和\] GPU 运行的细节，”琼斯说。

与 C++ 不同，Python 在设计上并不是细粒度的。

“目前有很多这样的东西。OpenAI 的 Triton 就是一个很好的例子。我认为它们非常适合 Python 程序，”琼斯说。