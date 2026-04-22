---
eid: b33324f6fa45
is_stale: false
matched_chains:
- core:NVIDIA
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOm1AbNyvYq8jgS1g5lUic1ubcdTzlZpianbibbMxXefj4F2Xu9VMcCbXxA/0?wx_fmt=jpeg)

AMD RDNA 4 GPU 架构上的动态寄存器分配
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

现代 GPU 通常会在占用率（活动线程数）和每个线程可用的寄存器数之间做出艰难的权衡。更高的占用率提供了更多的线程级并行性来隐藏延迟，就像更多的 SMT 线程有助于隐藏 CPU 上的延迟一样。但是，尽管 CPU 可以使用其所有 SMT 线程，而不管它运行什么代码，但 GPU 却并非如此。GPU ISA 提供了大量非常宽的矢量寄存器。存储所有线程槽的所有寄存器是不切实际的，因为寄存器文件必须在容量与速度和芯片面积使用之间取得平衡。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOBXIOqxL9py0yND5AGfuPlNpwwajtpubQFMm69WUdgvTB3WXujyQicQw/640?wx_fmt=png&from=appmsg)

例如，RDNA 4 的 ISA 允许指令寻址最多 256 个矢量通用寄存器 (VGPR)。在 wave32 模式下，每个寄存器的宽度为 1024 位，每个 RDNA 4 SIMD 都有 16 个线程槽。SIMD 需要一个 512 KB 的寄存器文件来保存所有 16 个线程的 256 个寄存器。实际上，不同的 GPU 工作负载对寄存器的要求有所不同。与许多其他 GPU 一样，RDNA 4 使用较小的寄存器文件，并根据线程需要进行分配。需要大量寄存器的代码可以以较少的线程级并行性为代价来实现这一点，而使用较少寄存器的代码可以运行更多活动线程并且对延迟不太敏感。RDNA 4 桌面 GPU 每个 SIMD 有一个 192 KB 的寄存器文件，因此如果 GPU 内核使用 96 个或更少的矢量寄存器，它可以使用所有线程槽（实现最大占用率）。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYO6VEvqSy1rU9iaibOBUFa6bGADMSYCTN8esxJ0nbKBibB8OZZejVG51IXA/640?wx_fmt=png&from=appmsg)

更大的寄存器文件显然改善了占用率和寄存器使用率的权衡情况。RDNA 将 SIMD 寄存器文件容量从 GCN 上的 64 KB 增加到 128 KB。RDNA 3 为高端 GPU 引入了 192 KB 寄存器文件配置，其中芯片面积可能不是那么重要。但这种策略对于光线追踪来说效率不高。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOC9o6epYJMR6mziaM2a4VSMY0V96fMbGSplDBzDuVCkbBv8l1ySI7cHQ/640?wx_fmt=jpeg&from=appmsg)

  

AMD 指出，光线遍历和命中/未命中处理具有不同的 VGPR 要求。AMD 使用内联光线追踪模型，其中所有光线追踪阶段都在同一线程中运行。光线追踪着色器的 VGPR 分配必须设置为任何阶段所需的最大值，因为线程的寄存器分配在其整个生命周期内保持不变。即使需要大量寄存器的代码仅占执行时间的一小部分，高 VGPR 分配也会限制工作负载期间的活动线程数。光线追踪对延迟特别敏感，AMD 希望并行运行尽可能多的线程（光线）以帮助吸收延迟。

  

---

动态寄存器分配
-------

  

---

因此，RDNA 4 引入了一种新的动态 VGPR 分配模式。在此模式下，线程以最小 VGPR 分配开始，并在其整个生命周期内不断更改。驱动程序不会指定着色器将使用多少个 VGPR，而是告诉 GPU 以动态 VGPR 模式启动它。芯片范围的`SQ_DYN_VGPR`寄存器直接设置每个 SIMD 的活动线程数或占用率，而不是从着色器 VGPR 使用情况推断出来。`SQ_DYN_VGPR`还控制其他动态 VGPR 模式参数，如 VGPR 分配块大小和死锁避免模式。
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOxWBeLfdKMPBzjnGAibqic8lz8dzT7kv6TXRxIF3y6VDEAAcMH0ojupjQ/640?wx_fmt=png&from=appmsg)按照 Linux 内核代码中的定义。我在 Linux 或 LLVM 中都找不到引用/用法，所以我猜测每个字段的作用

  

每个启用的线程槽都会获得一个保留的 VGPR 块，新启动的线程只会以该 VGPR 块为活动块。当线程需要更多寄存器时，它会使用指令请求新的 VGPR 计数`s_alloc_vgpr`。`s_alloc_vgpr`如果调用时使用的值高于当前分配，则尝试分配更多寄存器，如果调用时使用较低的值，则释放寄存器。更改 VGPR 分配会影响可用 VGPR 范围的上限，就像非动态 VGPR 分配一样。硬件以 16 或 32 个块的形式发放 VGPR，具体取决于驱动程序如何设置`SQ_DYN_VGPR`。一个线程最多可以分配八个块，因此如果线程需要使用超过 128 个 VGPR，则驱动程序必须选择更大的块大小并放弃一些分配粒度。

  

分配请求并不总是成功。`s_alloc_vgpr`设置标量条件代码 (SCC) 以指示成功，或在失败时清除它。SCC 类似于 CPU 上的标志寄存器，用于分支和带进位加法。着色器代码必须检查 SCC 以确定分配请求是否成功。如果分配请求失败，着色器理论上可以尝试寻找其他有用的工作来做，同时定期重试分配。但这样做会非常复杂，因此实际上着色器将忙于等待，直到分配成功。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOtORMvJ9ZwQuuBb2HhhsPQZ9ADIibkzpibeUOv2ZIcjw5OlwfA3WY5ibcA/640?wx_fmt=png&from=appmsg)DirectX 程序几何示例中使用的动态寄存器分配示例

  

因此，动态 VGPR 模式彻底改变了占用率问题。无论寄存器分配如何，SIMD 都可以拥有驱动程序想要的任意数量的活动线程。但理论上的占用率并不能说明全部情况。线程仍然可能因等待 VGPR 分配而被阻塞。SIMD 可以填满所有线程槽，但其中一些线程可能忙于等待 VGPR 分配，而不是取得有用的进展。

###   

### 避免死锁

###   

### 忙等待可能不仅仅是性能上的不便。动态 VGPR 分配可能会导致死锁。AMD 知道这一点，并在 RDNA 4 的 ISA 手册中描述了这种情况是如何发生的。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOuIFSZ4BZWZexV0QAicXBuP04jFvibor4bHRheP4TYzNw5VRx2pD4W1Mw/640?wx_fmt=jpeg&from=appmsg)

  

我认为死锁情况可能比 AMD 描述的更普遍。如果 SIMD 中的每个线程都需要分配更多寄存器，但硬件没有足够的可用寄存器来满足任何请求，则每个线程都会永远卡住。这就是死锁，即使技术上存在可用的寄存器。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOaMNNqOT078lukCDnicsAvUEIL92tgU6gnhj5FeVZC65EibicMqibaKPYnA/640?wx_fmt=png&from=appmsg)

  

AMD 使用死锁避免模式缓解了一些死锁情况。ISA 手册没有详细说明，只是说它只为一个线程保留了足够的 VGPR，以始终达到最大 VGPR 分配。每个线程最多可以分配八个 VGPR 块，并且一个块随线程槽一起保留，因此死锁避免模式将保留 7 个 VGPR 块。我相信死锁避免模式的工作原理是一次只允许一个线程从保留池中分配寄存器。简而言之：

  

1.  基本情况：未分配保留寄存器。任何请求都可以继续
    
2.  从 (1) 来看，所有线程的分配请求的任意组合都将允许至少一个线程（比如线程 A）成功
    
3.  从 (2) 可以看出，没有其他线程可以从保留池中分配，从而允许线程 A 根据需要将其寄存器分配增加到最大值。
    
4.  最终，A 将离开其高寄存器使用率代码部分，或完全终止，从而释放寄存器以供其他线程执行相同操作。
    

  

不用说，这种情况对性能不利，因为它可以跨线程序列化有用的工作。但慢慢到达终点总比根本到不了要好。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOLicwIh69XoagpguiadaHZ1jJg2eqZzqMvZaHvQA9RTDPCVB3jHHtbUGw/640?wx_fmt=png&from=appmsg)

  

死锁避免模式并非万无一失。如果程序员设法满足三个条件：

  

1.  两个线程需要分配寄存器
    
2.  两个线程的高寄存器使用部分相互依赖，例如在生产者消费者模型中
    
3.  在上述两个线程取得进展之前，其他线程都不能放弃自己的寄存器
    

  

然后，即使启用了死锁避免模式，它们也可能陷入死锁。程序员应该避免在动态 VGPR 模式下出现跨线程依赖关系，除非他们确信线程仅在 VGPR 使用率较低的部分相互等待。

###   

### 动态 VGPR 模式限制

###   

### 与许多新功能一样，动态 VGPR 模式并不是一刀切的解决方案。它仅适用于窄带启动，并且只能与 wave32 计算着色器一起使用。像素和顶点着色器等图形着色器只能使用常规非动态启动模式。任何类型的 wave64 着色器也是如此。

在动态 VGPR 模式下启动的线程工作组将“接管”相当于 GPU 核心的线程。在 WGP 模式下，该线程将是工作组处理器 (WGP)，在 CU 模式下，该线程将是计算单元 (CU)。因此，动态线程和非动态线程不能共存于同一个 GPU 核心上。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOpJ8oXOutOKBKoNy2kmboERfYOaQI9XPU3ESbMPlz1YykibSmzAEQhsQ/640?wx_fmt=png&from=appmsg)用于指定各种计算程序启动参数的寄存器

  

动态 VGPR 模式在使用寄存器文件容量方面可能效率较低。每个启用的线程槽都会获得一个保留的 VGPR 块，无论线程是否实际在该槽中运行。如果工作负载没有足够的并行性来填满所有启用的线程槽，那么就会浪费这些保留的寄存器。死锁避免模式将留出更多可以在非动态模式下轻松分配的寄存器。驱动程序可以通过禁用死锁避免模式或减少线程槽数来减少保留寄存器数。这两个选项都有明显的缺点。在 wave32 模式下，非动态寄存器模式可以在当前的 RDNA 4 GPU 上的 24 个条目块中分配最多 256 个寄存器。这比在动态 VGPR 模式下为线程提供 256 个寄存器所需的 32 个条目块提供了更细的粒度。

  

Nvidia 的动态寄存器分配
---------------

  

---

AMD 并不是唯一一家允许线程在执行过程中调整寄存器分配的 GPU 制造商。Nvidia`setmaxnreg`在 Hopper 中引入了 PTX 指令，并将其延续到 Blackwell 消费级 GPU。`setmaxnreg`表面上看，它的作用类似于 AMD 的`s_alloc_vgpr`，允许调用线程请求不同的寄存器分配。然而，Nvidia 的动态寄存器分配与 AMD 的非常不同，可能最好称之为寄存器重新分配。Nvidia 从未给这种机制命名。
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

  

---

Nvidia 不使用单独的启动模式。内核始终以常规方式启动，并指定寄存器分配，这还决定了它们可以同时运行多少个线程。例如，在 Blackwell 上使用 96 个寄存器的计算着色器将只能在每个 SM 子分区中运行 5 个并发线程。线程启动后，它们可以调用来`setmaxnreg`在同一工作组中的线程之间移位寄存器。与 不同`s_alloc_vgpr`，`setmaxnreg`的寄存器池是工作组开始时的。如果每个线程调用`setmaxnreg`和请求的跨线程寄存器计数大于工作组开始时的寄存器计数，则无论寄存器文件有多少可用空间，它们都会死锁。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOmI6juUybfqRqV4xz93KrfztSOMUCQIvwx4N3grt7nblFIYCCYQibOwA/640?wx_fmt=png&from=appmsg)

  

顺便说一句，`setmaxnreg`PTX 是一条指令。PTX 是 Nvidia GPU 的中级编程语言，具有类似汇编的语法。它不是汇编，Nvidia 将其称为 SASS。然而，与类似 C 的高级语言相比，PTX 旨在对发出的指令提供更多的控制。因此，PTX 指令通常与 SASS 指令有相似之处，并且可以提供有关底层 ISA 的提示。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYO731eKstosUxLT8Q1bMjWM1BORRFQGYDd2PqvSg5gwZFDh03c6Nee8g/640?wx_fmt=jpeg&from=appmsg)

  

语义`setmaxnreg`表明 Nvidia 的机制面向线程之间紧密协调的寄存器交换。它不像 AMD 的自由流动动态分配行为，其中不同线程可以彼此异相。Nvidia 的“warpgroup”可能指的是共享相同 SM 子分区的线程，因此共享相同的寄存器文件。

> 同一setmaxnreg指令必须由同一 Warpgroup 中的所有 Warp 执行。执行完一条setmaxnreg指令后，该 Warpgroup 中的所有 Warp 必须显式同步，然后才能执行后续的 setmaxnreg 指令。如果setmaxnregWarpgroup 中的所有 Warp 未执行某条指令，则行为未定义
> 
> 杂项指令，并行线程执行 ISA 版本 8.7

有决心的开发人员可以通过使用工作组在 SM 中分配所有寄存器文件容量，然后立即让每个线程将其分配削减到最小值，从而在 Nvidia 上模拟 AMD 的初始动态 VGPR 状态。但此后，Nvidia 上的同步要求将使模拟 AMD 的独立分配行为变得困难。`setmaxnreg`的标量输入使从内存中查找所需的分配值变得更加困难。当然，困难并不意味着不可能。可以通过充分应用条件分支来模拟寄存器输入，但我们不要想太多。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOjKcWDiaXibaZ4DGmywejkp9PuCyBZff00alTEKEy2A4aaROpIfeS8aCA/640?wx_fmt=jpeg&from=appmsg)不是 Hopper 或 Blackwell，但有一张与 Nvidia 相关的图片来增添趣味。我厌倦了到处看到 AI 生成的图像，所以我打算开始用我的 DSLR 拍摄更多照片并发布它们

  

作为灵活性的代价，Nvidia 应该可以毫无问题地在同一个 SM 上混合“动态”和常规线程。Nvidia 还可以比 AMD 更精细地调整寄存器分配。后者可能尤其重要，因为 Nvidia 的 64 KB 寄存器文件较小，而“松弛”寄存器文件使用带来的浪费可能更加痛苦。

  

Nvidia 的寄存器重新分配机制不太适合 AMD 的光线追踪用例。然而，Nvidia 的光线追踪设计可能不需要它。Nvidia 硬件使用 DXR 1.0 光线追踪模型。如果它像英特尔一样工作，光线追踪阶段将作为 SM 上的单独线程启动执行。每次线程启动时发生的常规矢量寄存器分配已经解决了 AMD 使用一体式光线追踪着色器所面临的问题。

  

还有英特尔？
------

  

---

英特尔的文档明确指出，光线追踪阶段作为单独的线程启动执行。但即使没有，英特尔从动态寄存器分配中获得的好处也不会比 AMD 少。直到最近，英特尔 GPU 才使用固定寄存器分配。每个线程都会获得 128 个寄存器，无论是否需要。Battlemage 等较新的 GPU 添加了“大型 GRF”模式，将占用率减半，为每个线程提供 256 个寄存器。没有中间选择。
---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOXtxBQgl9bXtuhoE0viaIGtIghlVdc2ibt54fpaZVIDFH1aQuKUHIvg6Q/640?wx_fmt=jpeg&from=appmsg)英特尔 Arc B580

  

因此，英特尔能够以比 AMD 或 Nvidia 更高的每线程寄存器数量保持完全占用。动态 VGPR 分配只有在有助于提高占用率时才有用 - 也就是说，GPU 无法通过非动态 VGPR 分配实现完全占用。如果英特尔要动态分配寄存器，非常粗略的寄存器分配粒度可能会导致比 AMD 更多的线程被阻止。

  

---

最后的话
----

  

---

AMD 的动态 VGPR 分配模式是一项令人兴奋的新功能。它解决了 AMD 内联光线追踪技术的一个缺点，让 AMD 能够在不增加寄存器文件容量的情况下保持更多线程运行。这反过来又使 RDNA 4 在光线追踪工作负载中对延迟的敏感度降低，并且功耗和面积成本可能最低。使用超过 96 个 VGPR 的光线追踪着色器是动态 VGPR 功能的理想目标。
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYODmzOEk7zlz7oOqLlIFcL2Ckpkg6A1XmSxdbLOEgZGPaKkyFpr0LMDA/640?wx_fmt=png&from=appmsg)在 Radeon Graphics Profiler 下对 Quake 2 RTX 进行分析。尽管由于 VGPR 的使用，着色器被限制为 9 个线程（共 16 个插槽），但 AMD 仍选择使用完全内联的光线追踪着色器，并且不使用动态 VGPR 分配。

  

AMD 上的光线追踪着色器可以内联所有光线追踪阶段，也可以使用“间接”模式，即在单独的函数调用中执行不同阶段。到目前为止，我只看到 AMD 在间接模式下使用动态 VGPR 分配。在两种模式下，光线追踪阶段都发生在同一个线程中，但也许函数调用位置提供了一个方便的地方来调整 VGPR 分配。毕竟，函数有明确定义的入口和出口点。AMD 通常更喜欢内联光线追踪阶段以避免函数调用开销。我还没有看到在内联光线追踪阶段时使用动态 VGPR 模式，即使光线追踪着色器占用率受到 VGPR 限制。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOs5jWtrDWnWHPeEhGWmgukd6jzZb7NnJicoL1AYibHXiaoFHamKpm4CCJQ/640?wx_fmt=jpeg&from=appmsg)AMD 提供的 RX 9070

  

当然`s_alloc_vgpr`不限于函数调用站点，所以我想知道未来的 AMD 驱动程序是否会对动态 VGPR 模式更加热衷。相反，即使非动态分配可以实现完全占用，AMD 也会在间接模式下使用动态 VGPR 分配。这样做不会损害性能，但它确实表明驱动程序决策目前还不是那么精细。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOQyUAJnQmL8leM0UbNYolLlkXp4LVVU93Lmz2o0HsxTqtlwOz5BGTEA/640?wx_fmt=png&from=appmsg)使用 AMD 的工具设置“禁用光线追踪着色器内联”可使驱动程序使用带有函数调用的光线追踪着色器，这些函数调用也使用动态寄存器分配。此处完成此操作是为了说明对占用率的影响

  

通用计算工作负载也可以从动态 VGPR 模式中受益，前提是 AMD 确实致力于通过各种工具链来展示该功能。Nvidia的一些GPGPU 库利用了`setmaxnreg`，因此 AMD 的动态 VGPR 功能可能也有计算应用程序。

  

从更高层次来看，动态 VGPR 分配等功能描绘出 AMD 的 GPU 工作正在快速进展的图景。但似乎这并不是一个容易实现的功能。线程寄存器分配在物理寄存器文件中可能不连续，从而使底层寄存器寻址变得复杂。避免死锁等功能需要额外的工作。关于光线追踪，动态 VGPR 分配表明 AMD 的单着色器光线追踪模型还有很大的进步空间。除了打破虚假的交叉波内存依赖性之外，AMD 似乎决心在每一代产品中消除性能限制因素。

  

如果您喜欢这些内容，那么可以考虑前往Patreon或PayPal，如果您想给 Chips and Cheese 捐点钱的话。也可以考虑加入Discord 。

  

---

参考
--

  

---

1.  《RDNA 4》指令集架构参考指南
    -----------------
    
2.  Nvidia 的 setmaxreg
    

  

脚注
--

  

---

a. RDNA 4 的 ISA 手册指出，24 个寄存器分配粒度仅适用于每 SIMD 有 1536 个 VGPR 或 192 KB 寄存器文件的设备。其他 RDNA 4 设备以 16 个寄存器的块分配 VGPR，并且可能具有 128 KB 寄存器文件。RDNA 3 在低端设备中使用较小的 128 KB 寄存器文件，为最高端 SKU 保留 192 KB 寄存器文件。由于在撰写本文时不存在具有非 192 KB 寄存器文件的 RDNA 4 SKU，因此无需在本文正文中讨论它们。但是，此类设备可能会在未来推出，这是需要注意的事情。
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------