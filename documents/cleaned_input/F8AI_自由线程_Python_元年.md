---
eid: 7404b2f4a249
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPMRiaichSdTt3yTJaricUoMYDuXhiaEV8cHgtDozdLklJZXLw26e3mfZD1T00grqncWOYFMYjX8nGNA/0?wx_fmt=jpeg)

自由线程 Python 元年
==============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![A cartoon of a Python wrapped around a thread, illustrating Python and threads getting along.](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIPMRiaichSdTt3yTJaricUoMYUO3AHib4TCoM24uz0E50IdUPzkhqFRHpElsd8picefrrH3ELcMmGZggA/640?wx_fmt=jpeg&from=appmsg)

上周，CPython 开发者发布了 CPython 3.14.0b1。本周，PyCon 2025 将在宾夕法尼亚州匹兹堡拉开帷幕。这两大盛事标志着自由线程 Python 的发布和稳定工作迈出了重要的里程碑。

本文将讲述这项努力的第一年，以及 Quansight 团队如何在依赖于一系列复杂依赖关系的实际生产工作流中，在实验性地使用自由线程构建方面发挥了关键作用。

简介：我们为什么要致力于社区对自由线程 Python 的支持？

对自由线程 Python 的支持可以释放现代硬件的全部计算能力，包括如今已司空见惯的多核 CPU 和 GPU。在启用 GIL 的构建中，要充分利用并行算法，充分利用 Python 中所有可用的计算资源，需要采取变通方法并进行仔细的调优。Python 线程模块通常不使用，因为 GIL 会阻碍有效的并行扩展。许多人转而使用多处理，但创建进程的成本很高，而且跨进程通信通常需要进行昂贵的数据复制，而这在多线程程序中是不必要的，因为数据在线程之间隐式共享。

话虽如此，对于在其发行版中附带编译代码的软件包来说，开箱即用地支持自由线程构建是不可能的。任何附带原生代码的软件包（许多 Python 软件包都这样做）都需要进行审核，以确保软件包能够构建，并且不会出现线程安全问题，而这些问题在启用 GIL 的构建中是不可能出现的。

禁用 GIL 需要对 CPython 解释器进行深入的结构性更改。同样，在现有软件包中完全支持自由线程构建也需要修复一些结构性问题，而这些问题此前并非大问题。例如，为了方便或提高性能，在 C 扩展的实现中使用全局状态已不再安全，因为 GIL 无法保护 Python 同时访问全局状态，从而允许通过数据竞争引发未定义的行为。虽然即使在 GIL 的情况下，使用线程模块也有可能触发类似的线程安全问题，但大多数情况下，GIL 可以防止这些问题的出现。自由线程构建使得修复这些问题变得更加紧迫。

主要成就

与 Meta 的 Python 运行时团队携手，我们为众多软件包和项目支持自由线程 Python 做出了重要贡献，包括：

*   打包和项目工作流工具，例如 meson、meson-python、setup-python GitHub Actions 工作流、打包、pip 和 setuptools。
    
*   绑定生成器，例如 Cython、pybind11、f2py 和 PyO3。
    
*   PyData 生态系统中的基础软件包，例如 NumPy、SciPy、PyArrow、Matplotlib、pandas、scikit-learn 和 scikit-image。
    
*   PyPI 下载的主要依赖项，例如 Pillow、PyYAML、yarl、multidict 和frozenlist。
    
      
    

我们目前还在研究尚未提供支持的热门软件包，包括 CFFI、cryptography、PyNaCl、aiohttp、SQLAlchemy 和 grpcio，以及一些用于机器学习工作流程的热门库，例如 safetensors 和 tokenizer。

我们团队的 CPython 核心开发人员还贡献了几项将在 CPython 3.14 中发布的重大改进：

*   Python warnings 模块现在在自由线程版本中默认是线程安全的。在启用 GIL 的版本中，可以通过配置选项或运行时命令行标志将其设置为线程安全的。
    
*   asyncio 中的重要线程安全问题已得到修复。我们的基准测试表明，使用 asyncio 和线程池运行器可以显著提高代码的并行扩展性能。
    
*   ctypes 模块中的线程安全进行了全面改进。
    
*   自由线程垃圾收集器的性能得到了显著提升。
    
*   帮助实现了 3.14 版自由线程解释器使用的延迟引用计数方案。
    
*   为自适应特化解释器实现了多项特化，并支持了传输优化，使自由线程 CPython 3.14 的单线程性能与启用 GIL 的版本相差无几。
    
*   修复了大量小错误并改进了线程安全。
    
      
    

我们还根据经验编写了一份全面的指南（https://py-free-threading.github.io/），用于在现有应用和软件包中支持自由线程 Python。我们希望我们编写的文档能够成为未来几年人们希望更新以支持自由线程 Python 的“长尾”软件包的宝贵资源。

您还可以在 Meta 工程博客上阅读 Meta 团队关于这项工作的更多信息。

自由线程 Python 生态系统的现状如何？

去年这个时候，Python 3.13.0b1 发布时，更广泛的 Python 软件包生态系统在自由线程构建中几乎完全崩溃。尝试使用 pip 安装除最简单的、没有依赖项或只有纯 Python 依赖项的软件包之外的任何软件包都可能导致构建错误。这些问题大多并非源于根本性问题，而是由于自由线程构建中不受支持的默认选项或一些细微的假设被破坏。

我们与社区中的软件包维护人员和其他贡献者携手，修复了许多此类问题，现在情况已经好转。随着 Cython 3.1.0 的发布，它正式支持自由线程构建，我们也帮助修复了构建问题最重要的根源之一。

我们目前正在开发一些包含编译代码但尚未提供自由线程轮子的软件包。您可以使用我们手动更新的状态跟踪表或 Hugo van Kemenade 的自动更新跟踪器来跟踪我们的进度。

挑战

截至今日，自由线程 Python 版本已准备好进行实验。我们需要更多来自实际工作流使用者的关于性能不佳和 bug 的报告。显著的性能提升是可能的，尤其是在使用多处理并为此付出代价的工作流中。然而，许多软件包仍然需要详细的审计来发现线程安全问题。许多 Python 库提供了可变数据结构，这些结构在共享可变操作下无法正常运行，并且没有或只有极少的关于线程安全或多线程性能的文档。

正如任何影响整个编程语言软件包生态系统的此类重大变更一样，我们遇到了一些情况，即热门软件包没有足够的资源来处理支持自由线程所需的变更。对于大型遗留软件包尤其如此，因为很少有人甚至没有人完全理解其代码。作为一个社区，我们需要了解依赖关系树中的这些问题，并努力为关键软件包提供可持续的维护。

您能提供什么帮助？

请查看我们添加到主自由线程指南中的贡献指南。我们正在跟踪整个生态系统的问题，并在 Quansight-Labs GitHub org 上托管的自由线程兼容性代码库中编写自由线程指南的内容。

我们还帮助启动了社区 Discord，用于讨论如何支持自由线程构建。如果您有兴趣提供帮助，欢迎加入我们！

来参加我们在 PyCon 的演讲吧！

我将和我的队友 Lysandros Nikolaou 一起在 PyCon 上发表演讲。如果您要参加会议，欢迎前来观看。我们将分享移植软件包以支持自由线程构建的经验。我们希望 YouTube 上的视频能够成为全球视觉学习者的宝贵资源，并持续传播。

我个人认为自由线程构建是 Python 的未来，我很高兴能够全身心投入到实现这一目标的工作中。我也希望我们现在所做的工作能够为数百万开发者每天使用的长尾软件包提供支持，并显著提升 Python 的性能。

Nathan Goldbaum