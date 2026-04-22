---
eid: 49689bb50aa0
is_stale: false
matched_chains:
- core:NVIDIA
- core:DGX
- packaging:ASE
- packaging:小芯片
- optical:1.6T
- M7:NVIDIA
- M7:TSM
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHok166SZnNSzs6j1MpiaQicibo9quQicWdFh6rGekicwH683EMle2WsZkdfpw/0?wx_fmt=jpeg)

Arm 的 Bifrost 架构和 Mali-G52
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Arm公司以其Cortex CPU产品线而闻名。但如今，Arm已扩展到提供各种可授权的IP模块，从互连到IOMMU，再到GPU。GPU是一个有趣的讨论话题，因为它们已经发展成为高度可编程且复杂的组件，就像CPU一样。与CPU性能一样，GPU性能对用户而言非常直观，并且是设备规格的重要组成部分。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoHD2AJR5HAUtCKqTxnrnwYxz1KeqQ4D3mb6UeKswMa3LTLn3LTXc6eQ/640?wx_fmt=jpeg&from=appmsg)

Arm Mali GPU 面向低功耗嵌入式设备，这与 Arm 的 Cortex CPU 具有共同特点。作为一款 GPU，Mali 解决了与游戏玩家和 PC 爱好者所熟悉的高性能独立 GPU 相同的基本问题。图形处理具有丰富的固有并行性；它可以很好地映射到能够跟踪大量并行工作的硬件，并将其映射到各种执行单元。然而，功率和面积限制迫使我们必须采取一种微妙的方法来利用并行性。低端笔记本电脑的 GPU 最多可能需要十几瓦的功率来工作；任何超过 6W 的功率在手机或平板电脑上都可能无法持续。芯片面积限制同样严格，因为 iGPU 必须与 CPU 和众多加速器模块共享一个小芯片。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHojw0LRy2gHnadjoq1sp4jH2S7urgts4tPf6lUHbTVu7R40vz2SJfy4Q/640?wx_fmt=png&from=appmsg)

与 AMD、Intel 和 Nvidia GPU 的另一个不同之处在于，Mali 是作为独立的 IP 模块授权的；Arm 并不控制芯片设计流程。相反，开发者购买 Arm 的 IP，并将各种其他 IP 模块组合在一起，以实现其芯片级目标。这种商业模式使 Mali 在 GPU 领域显得格格不入。Mali 仅处理 3D 渲染和并行计算，不提供视频编解码器的硬件加速，甚至无法独立驱动显示器。PC 爱好者希望任何 GPU 都具备此功能。然而，将其从 Mali 软件包中排除，开发者可以根据自身需求选择视频和显示引擎。假设开发者甚至可以不使用视频和显示引擎，而将 Mali 纯粹用作计算加速器。缺乏对芯片设计流程的控制带来了进一步的挑战：Mali 必须在尽可能广泛的用例中表现出色才能扩大 Arm 的客户群，但 Arm 必须在无法控制至关重要的芯片级内存子系统的情况下做到这一点。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoBuxHY22jqfWXAYboTyqUPrZ2JSRwD3raxouoZia2zT8E9kxcE12z2Ag/640?wx_fmt=png&from=appmsg)

Bifrost 是 Arm 于 2016 年左右推出的第二代统一着色器架构。它是在 Midgard 之后推出的，后者在 AMD、英特尔和 Nvidia 为其 GPU 产品线引入统一着色器之后，才将统一着色器引入 Mali。在本文中，我将使用 Amlogic S922X 中实现的 Mali-G52 的数据。Mali-G52 是一款非常小巧的 GPU，因此我还将使用高通骁龙 670 中实现的 Adreno 615 的对比数据。

软件 API
------

GPU 编程接口在 2000 年代末和 2010 年代初发生了巨大的变化。图形 API 转向统一的着色器模型，其中不同的着色器阶段在相同的执行管道上运行。随着这些执行管道变得越来越灵活，GPU 计算能力迅速提升。Arm 的 Midgard 凭借对 OpenGL ES 3.0、Vulkan 和 OpenCL 1.1 的支持加入了可编程性的行列。虽然 Midgard 可以处理现代 API，但其 VLIW4 设置的性能特性较差。Arm 的编译器很难提取足够的指令级并行性来填充 VLIW4 捆绑包，尤其是在计算代码方面。Arm 指出，即使在图形代码中，3 宽度向量也非常常见，可能会导致一个 VLIW4 组件闲置。
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoJQtYdOIfmicSqs2FbvyaeH7hEVicV5tibkj9Q9u5Hv8ISgVTXIXLzA0kg/640?wx_fmt=png&from=appmsg)

Bifrost 改用标量双发射执行模型来解决 Midgard 的不足。从单线程的角度来看，寄存器现在是 32 位宽，而不是 4×32 位向量。Bifrost 不再依靠单线程发射操作来填充四个 FP32 通道，而是依靠多个 API 线程来填充执行引擎的四个或八个通道。Bifrost 中的一个通道同时支持 FMA 和 FADD 执行流水线，因此 Bifrost 仍然受益于指令级并行性。然而，将两个操作打包成一条指令应该比四条指令更容易。因此，Arm 希望通过更简单的编译器实现更稳定的性能。

Arm 通过 Bifrost 将每个 API 线程内的 SIMD 执行转换为标量执行，这与 AMD 的 Terascale 到 GCN 的转变相似，旨在实现计算工作负载之间更一致的性能。

GPU组织
-----

Midgard 和 Bifrost 在执行流水线层面可能存在巨大差异，但两者拥有相似的高层组织结构。Bifrost 执行引擎 (EE) 包含执行流水线和寄存器文件，可替代 Midgard 的算术流水线。从 Arm 之外的角度来看，EE 大致相当于英特尔执行单元 (EU) 或 AMD SIMD。
---------------------------------------------------------------------------------------------------------------------------------------------------

多个 EE 位于一个着色器核心 (SC) 中。着色器核心内部的消息传递结构将 EE 连接到内存流水线和其他共享固定功能硬件。SC 的纹理和加载/存储单元包含一级缓存，使其与英特尔的子切片、AMD 的 CU 或 WGP 或 Nvidia 的 SM 非常相似。区别在于，Bifrost 将像素后端 (ROP) 置于着色器核心级别，而桌面 GPU 架构则将其置于更高级别的细分中。Bifrost 在着色器核心之外没有其他细分级别。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoCwuZwCnnicmHM1R3DqT9On6dcvWGAibPfa3CSlbEXMkRfGZRRymIsBpA/640?wx_fmt=png&from=appmsg)

Mali 的一大特色是拥有大量用于调整 GPU 大小的选项。除了调整 Shader Core 数量外，Arm 还可以调整 Shader Core 的 EE 数量、缓存大小以及 ROP/TMU 吞吐量。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo5d17PYkqoNYiaB0ickUIVylpMJqQOWlHw6Aib8qt0Yty3Erprxr8tPWkg/640?wx_fmt=png&from=appmsg)Arm 的 Mali-G51 可以配备一个带有 1 个 TMU/ROP 的单 EE SC，或者最多配备三个带有三重 EE 设置的 2 个 TMU/ROP SC

灵活性延伸到了EE，它们可以在4或8宽度的warp上运行，并具有相应宽度的执行流水线。因此，Arm可以在多个维度上精细调整GPU尺寸，以精确实现性能、功耗和面积目标。相比之下，AMD和Nvidia通常使用相同的WGP/SM结构，从集成GPU一直到300W以上的超强GPU。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoDCsVKO43bM6m9MJl5j1RSKyfaHFlYOV5ibC2icwwMDqbXryDibacEUFng/640?wx_fmt=png&from=appmsg)在 Amlogic S922X 中可视化 Mali-G52

Bifrost 理论上可以扩展到 32 个着色器核心。使用 32 个 EE 着色器核心，可以在 800 MHz 频率下提供 1.23 TFLOPS 的 FP32 FMA 性能，这与英特尔最大的 Skylake GT4e 配置相当。以独立 GPU 的标准来看，它并不算高功耗或高性能，但远高于普通手机或平板电脑的配置。Amlogic S922X 中的 Mali-G52 是一款小型 Bifrost 配置，包含两个 32 个 EE 着色器核心，频率为 800 MHz，每个 EE 宽度为 8。高通的 Adreno 可以通过改变着色器处理器数量和 uSPTP 大小进行扩展。Adreno 6xx 的执行单元分区要大得多，宽度为 64 或 128。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHodq4HGfwickV257zmE9sLtcxAn0D7ia1SkvDvSHmRaEoA2U0WmTL9Sib6Q/640?wx_fmt=png&from=appmsg)可视化 S670 中的 Adreno 615。由于不确定 ROP 吞吐量如何，所以我画了一条红色的条。

Bifrost GPU 上的着色器核心共享一个 L2 缓存。标准 ACE 内存总线将 Bifrost 与系统的其他部分连接起来，Arm 的影响就此终结。

着色器前端
-----

Bifrost 的指令缓存容量尚未公布，但在包含 512 个或更少浮点加法的循环中，指令吞吐量最高；当循环体超过 1280 个浮点加法时，指令吞吐量会再次下降。Bifrost 使用 78 位指令，指定了与 FMA 和 FADD 管道对应的两个操作。Arm 的编译器可以通过这两个管道发出浮点加法指令。每个浮点加法语句的编译二进制大小都会增加 6-7 个字节，其中 FMA+FADD 打包会减小大小，而子句/四字头会增加开销。基于二进制大小相对于基准的增加，指令缓存容量可能在 8 KB 左右，这将使其与高通的 Adreno 6xx 保持一致。
-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoiby77WpD5eNlqeJcRkOrUvB2ZqkF99QLDABiajLFXJLcr9HRnaEKBf8A/640?wx_fmt=png&from=appmsg)

每个执行引擎最多可跟踪 16 个 Warp 的状态，每个 Warp 对应一个由八个 API 线程组成的向量，这些线程以同步执行。硬件会在 Warp 之间切换以隐藏延迟，类似于 CPU 上的同步多线程 (SMT)。Bifrost 使用基于子句的指令集 (ISA) 来简化调度。子句中的指令以原子方式执行，并且架构状态仅在子句之间明确定义。子句中只有一条指令可以访问 EU 之外的长延迟和可变延迟单元，例如内存流水线。

内存依赖关系在子句之间进行管理，因此需要从内存访问获取数据的指令必须进入单独的子句。6 项软件管理的记分板指定了跨子句的依赖关系。子句减轻了调度硬件的压力，因为硬件只需在子句边界查询记分板，而无需在每条指令时都查询。Bifrost 与 AMD 的 Terascale 类似，后者也使用子句，尽管它们的实现细节有所不同。Terascale 根据类型将指令分组到子句中；例如，数学指令进入 ALU 子句，而内存访问进入单独的纹理或顶点提取子句。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHojr5sk2FBib5icjtXY92ibdjj1Qn7PiajFLMrCM7rAMFZ0E5FibBOdLTPnfw/640?wx_fmt=jpeg&from=appmsg)

从程序员的角度来看，Mali-G52 理论上可以在 GPU 上处理 768 个活跃工作项；也就是说，每个 Warp 8 个通道 \* 每个 EE 16 个 Warp \* 整个 GPU 6 个 EE。实际上，实际活跃线程数（或占用率）可能会因可用的并行度和寄存器使用情况而异；Bifrost 的 ISA 最多提供 64 个寄存器，但使用超过 32 个寄存器将使理论占用率减半（意味着寄存器文件容量为 16 KB）。没有中间分配步骤。相比之下，高通的 Adreno 6xx 在每个线程使用 12 个寄存器时才能达到最大占用率。

寄存器访问和执行管道
----------

指令执行分为寄存器访问、FMA 和 FADD 三个阶段。在寄存器访问阶段，Bifrost 指令直接控制操作数收集器，读取指令输入并写入前一条指令的结果。每个 EE 的寄存器文件有四个端口；两个端口用于读取，一个端口用于写入，还有一个端口可以同时处理读取和写入操作。为 EE 的 FMA 和 FADD 管道提供数据通常需要五个输入，因此寄存器读取带宽非常有限。如果前一条指令需要同时写入 FMA 和 FADD 管道的结果，寄存器带宽限制只会变得更加严重。
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoQnybFIl5zhVZQxb9vT2iaia40bPoSIjyHSdcYAKHpkWIqOzlPtUVLTJQ/640?wx_fmt=png&from=appmsg)

为了减轻寄存器文件带宽需求，Bifrost 可以从统一/常量端口获取输入，该端口提供嵌入到子句中的立即数的 1×64 位或 2×32 位数据。此外，Bifrost 还提供“临时寄存器”，这些寄存器实际上是由软件控制的转发路径，用于保存前一条指令的结果。最后，由于 FADD 单元位于比 FMA 单元更靠后的流水线阶段，因此 FADD 单元可以使用 FMA 单元的结果作为输入。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoDPSE91z8WejxMdqbaw65A6r4dZoE7gWX5dqPjePDHybWdPibyegVCQg/640?wx_fmt=png&from=appmsg)

Bifrost 的临时寄存器、软件管理的操作数收集器以及寄存器带宽限制对于 AMD Terascale 2 架构的使用者来说，应该非常熟悉。Terascale 2 使用 12 个寄存器文件输入来为 5 个 VLIW 通道提供数据，而这可能需要多达 15 个输入。与 Bifrost 一样，AMD 的编译器也结合使用寄存器重用、临时寄存器 (PV/PS) 和常量读取来为执行单元提供数据。与 Bifrost 类似，PV/PS 仅在同一子句中的连续指令之间有效，并降低了寄存器带宽和分配要求。区别在于，Terascale 2 上的结果写回操作不与读取操作共享寄存器文件带宽，因此使用临时寄存器并不那么重要。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoczONJ60mLujGeN53kZvLtaSQmHPsLMGBgXqVwhoLSiahBDZKDJNCPbg/640?wx_fmt=png&from=appmsg)

Bifrost 的执行流水线在处理不同数据类型时拥有出色的灵活性，并且基本上能够保持 32/16/8 位数据类型的 256 位矢量执行（在 4 宽 EE 变体上为 128 位）。在 Bifrost 诞生之前的几年里，机器学习研究已经取得了长足的进步，Arm 并没有像 Nvidia 那样全力投入 Volta 的专用矩阵乘法单元，而是确保矢量执行单元能够通过低精度类型扩展吞吐量。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoNCuF176KgTYVggj5RyCVa26yOYUYRiayIibQoRtsMzTRsEGAv1j6tlHQ/640?wx_fmt=png&from=appmsg)当 8 个 API 线程块采用相同的分支方向时，Bifrost 会停止采取发散惩罚，而 Adreno 6xx 则希望 64 个 API 线程采用相同的方向

高通的 Adreno 615 采用了不同的执行策略，其 Warp 宽度为 64，执行单元宽度也相应较大。这使得 Adreno 615 更容易受到发散惩罚的影响，但也让高通能够用一条指令控制更多并行执行单元。Adreno 615 的 GPU 拥有 128 条 FP32 通道，所有通道均支持乘加运算，并且运行频率仅为 430 MHz。Mali-G52 每时钟周期只能执行 48 次 FP32 FMA 运算，但通过 FMA+FADD 双指令执行，每时钟周期可以完成 96 次 FP32 运算。结合更高的 800 MHz 时钟频率，Mali-G52 可以提供与 Adreno 615 类似的 FP 加法吞吐量。然而，Adreno 615 在乘加运算方面表现更佳，可以达到略高于 100 GFLOPS 的水平。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo83q2Ww28qkzAOJUXNDrBDbW5EocltYKeicaDjOSjhlSs0qFgujqhTMw/640?wx_fmt=png&from=appmsg)

我特意说的是乘加运算，而不是融合乘加运算；后者在乘加运算之后只舍入一次（两者都以更高的中间精度计算），从而提高了准确率。Adreno 显然没有快速路径 FMA 硬件，而要求的 FMA 准确率（通过 OpenCL`fma`函数）需要每个 FMA 每个 Warp 超过 600 个周期。Bifrost 处理 FMA 毫无问题。这两款移动 GPU 都以 FP16 为基准，执行速率是 FP32 的两倍。

诸如平方根倒数之类的特殊函数在 Bifrost 的 FADD 流水线中执行，其速率仅为基本运算的一半（如果考虑 FMA+FADD 双发射，则为四分之一）。与 Midgard 相比，Arm 在 Bifrost 上针对此类复杂运算进行了优化。只有 OpenCL 等 API 中公开的最常见内置函数才使用单条指令处理。更复杂的特殊运算则需要多条指令。Adreno 执行特殊函数的速率较低，仅为 1/8。

Bifrost 上的整数运算与浮点运算的划分类似。整数加法可以在 FADD 管道中执行，而乘法则使用 FMA 管道。Adreno 更统一的设置使其在加法运算方面更具优势；Bifrost 的两个管道都能全速处理整数运算，这使得 Bifrost 在整数乘法运算方面更具优势。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo3XM2Hbe1hVma3ibvSBoacXZrase07eyN4vPIN0wB53dtCbowJicOZqwg/640?wx_fmt=png&from=appmsg)

较低精度的 INT8 运算在 Bifrost 上拥有出色的吞吐量，但在 Adreno 上却会遭遇“玻璃下巴”现象。显然，高通并未实现快速路径 INT8 硬件，但 INT8 运算可以在 INT32 单元上执行，并将结果屏蔽为 8 位。Terascale 2 也缺乏 INT8 硬件，但可以以略低于一半的速率进行模拟。这两款移动 GPU 均不支持 FP64。

Bifrost 的执行引擎旨在实现最大的灵活性，并且比高通的 Adreno 能够处理更广泛的运算，且性能出色。相比之下，Adreno 似乎针对图形进行了严格的优化。图形光栅化不需要融合乘加运算的更高精度，也不需要低精度的 INT8 运算。高通在骁龙芯片上集成了各种其他加速器，这或许可以解释为什么他们并不认为有必要在如此广泛的用例中始终保持 GPU 的高性能。Arm 的授权业务模式意味着他们不能依赖包含其他加速器的芯片，而 Bifrost 的设计也反映了这一点。

内存流水线
-----

Bifrost 的内存子系统包含独立的纹理和加载/存储路径，每个路径都有各自的缓存。EE 通过 Shader Core 的消息传递网络访问这些内存管线。英特尔使用类似的术语，EU 通过跨子切片的内部消息传递结构发送消息来访问内存。AMD 的 CU/WGP 和 Nvidia 的 SM 具有某种互连，可将执行单元分区链接到共享内存管线；Arm 和英特尔的核心内网络可能更加灵活，因为它们允许可变数量的执行单元分区：
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoadC7cvkmmZQQF0CLeqgHG4I6Yibv4L7uecrroZe5p2eBQZrxRUMupCQ/640?wx_fmt=png&from=appmsg)

Arm 的文档指出，Mali-G52 的加载/存储缓存和纹理缓存均为 16 KB。然而，延迟测试表明纹理缓存为 8 KB。这些参数可能根据实现者的要求进行配置，并且确实会因不同的 Bifrost SKU 而异。例如，第一代 Bifrost 变体 Mali-G71 在规格表上分别具有 16 KB 和 8 KB 的加载/存储缓存和纹理缓存。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoQ2WWSUfJaxwFXuibBh6y7TU7vf4lzlKUXozWrlOHkpYiaKAh5EibJDY9A/640?wx_fmt=png&from=appmsg)Bifrost 仅支持最大 64 KB 的 1D 纹理大小

纹理缓存中的指针追逐延迟比加载/存储缓存中的指针追逐延迟略高，这并不奇怪。然而值得注意的是，某些 GPU（例如 AMD 的 Terascale）拥有 TMU，其执行索引寻址的速度比在可编程着色器执行单元中执行相同计算的速度更快。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHovGFiathyJSK2UEJtDz6QQKedgqhF6ibwyaxNFtoibU9DNicic9Kh8kn96Yw/640?wx_fmt=png&from=appmsg)

与 Adreno 和英特尔第九代相比，Bifrost 的纹理缓存带宽较低。OpenCL 的`read_imageui`函数返回一个包含四个 32 位整数的向量，可以算作某种样本。Mali-G52 可以通过 在每个 Shader Core 周期提供 26.05 个字节，这`read_imageui`与 Arm 的文档一致，文档指出大型 Shader Core 变体每个时钟可以进行两次采样。Adreno 615 每个 uSPTP 周期可实现 61.3 字节，即四个样本。尽管时钟速度较低，但这足以让 Adreno 615 保持领先。我猜高通决定优化 Adreno 的纹理流水线以提高吞吐量而不是缓存容量，因为无论以什么标准来看，它的 1 KB 纹理缓存都太小了。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoFicjDgM5d16445ePvnhyAbBx9PyXvFr5jW7eg95xr0pJFTrMNvTY6LQ/640?wx_fmt=png&from=appmsg)

这些移动 GPU 的缓存带宽如此之小，令人惊叹。即使在同一芯片上，Amlogic S922X 的四个 A73 核心也能达到 120 GB/s 的 L1D 读取带宽。计算应用程序的全局内存带宽同样有限。Adreno 615 和 Mali-G52 的性能旗鼓相当。Bifrost SC 在全局内存带宽测试中每周期传输 16 个字节，而 Adreno 615 uSPTP 每周期可以从 L2 加载 32 个字节。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoyyh8lsJ3mJsgG4ricjiaNEAUaaSyYVTHhBjWHeUJhHI35Rib3CzwTmPAA/640?wx_fmt=png&from=appmsg)

Bifrost 的 L1 大概可以每周期传输 32 个字节，与纹理缓存匹配，因为我可以使用 float4 加载从本地内存中获取这些字节。我还没有编写 float4 版本的全局内存带宽测试，但本地内存的测试结果应该足够了：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoaeMM7NFgWaM4uP5Kx7AZRXqZ87q4Y99QBY5H7IovVKCvwK9t6501fg/640?wx_fmt=png&from=appmsg)

Bifrost 比喻将本地内存置于地面。GPU 编程 API 提供了一个工作组本地内存空间，在 OpenCL 中称为本地内存，在 Vulkan 中称为共享内存。GPU 硬件通常通过专用的片上存储来支持它。例如 AMD 的本地数据共享 (Local Data Share)，以及 Nvidia/Intel 预留一部分缓存用作本地内存。

> Mali GPU 没有为计算着色器实现专用的片上共享内存；共享内存只是由加载存储缓存支持的系统 RAM，就像任何其他内存类型一样
> 
> Arm Mali GPU 最佳实践开发者指南 
> 
> (https://developer.arm.com/documentation/101897/0304/Compute-shading/Shared-memory)

Bifrost 不会对本地内存进行任何特殊处理。OpenCL 内核最多可以分配 32 KB 的本地内存，但对本地内存的访问并不能保证始终在芯片上进行。更糟糕的是，每个 Shader Core 只能有一个工作组分配了本地内存，即使该工作组并不需要全部 32 KB 的内存。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo8ib6IC7K6hEtiaibqX0qdlWAM0xicnWPWlTFvprAv9HaUCVvQHt1iaib7cqw/640?wx_fmt=png&from=appmsg)

使用片上存储支持本地内存的 GPU 可以实现比 Bifrost 更低的延迟，其中包括 Adreno。高通透露，Adreno X1 从 GMEM 中分配本地内存，其之前的 Adreno 架构很可能也采用了同样的方法。然而，高通并不一定享有带宽优势，因为 GMEM 的访问速度似乎同样被限制为每周期 32 字节。

L2 缓存和系统级
---------

Bifrost 的 L2 功能类似于现代 AMD 和 Nvidia GPU 中的 L2 缓存。它是一种由多个切片构建的写回缓存，以实现可扩展性。Arm 预计 Bifrost 实现的每个着色器核心将拥有 64-128 KB 的 L2，高于 Midgard 对应的 32-64 KB。Amlogic 选择了较低的选项，因此 Mali-G52 拥有 128 KB 的 L2。假设一个拥有 32 个着色器核心的 Bifrost GPU 可能有 2-4 MB 的 L2。
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

在 Amlogic S922X 上，纹理侧的 L2 延迟略优于高通的 Adreno 615。然而，Adreno 615 在全局内存访问方面拥有更优的 L2 延迟，因为它无需在访问过程中检查 L1。L2 带宽似乎略低于 Adreno 615，尽管 Mali-G52 的 L2 容量是 Adreno 615 的两倍，达到 128 KB。不过，骁龙 670 拥有 1 MB 的系统级缓存，这或许可以弥补 GPU 侧 L2 容量较小的缺点。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo87At9mHTa9RZkmiaStrmI1KrOfbQXZ7zp0otPPAPnARxXaeQNFXcibJw/640?wx_fmt=png&from=appmsg)

Bifrost 在使用原子比较和交换操作在线程间传递数据时表现出相当不错的延迟。使用全局内存时，它比 Adreno 615 更快，但如果在本地内存上使用原子操作，高通的延迟更低。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoAMpSib2LEDEDVylS2lHIKjN79z9XkEcsfzKMyseKh56NHbE91OESOEQ/640?wx_fmt=png&from=appmsg)

GPU 通常使用靠近 L2 的专用 ALU 或本地内存的后备存储来处理原子操作。INT32 原子加法的吞吐量与英特尔相比并不高，与 AMD 和 Nvidia 的当代独立 GPU 相比也非常低。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo9F3EiaBdIpia7DABYl1TibU3jjQiccibeOr4Ac6RqFaQib0a1mribibHoyuK4g/640?wx_fmt=png&from=appmsg)

L2 未命中数据会进入片上网络，然后到达 DRAM 控制器。Amlogic 为 S922X 选择了 32 位 DDR4-2640 接口，该接口可提供 10.56 GB/s 的理论带宽。芯片的系统级架构最终取决于实现者，而不是 Arm，这可能会影响 Bifrost 的系统级功能支持。

为了契合 Bifrost 的计算愿景，Arm 设计了一个可以接收传入监听的 L2。凭借兼容的片上互连和 CPU 复合体，Bifrost 可以支持 OpenCL 共享虚拟内存，并实现细粒度的缓冲区共享。这使得 CPU 和 GPU 无需显式复制或映射/取消映射操作即可共享数据。显然，Amlogic 的设置并不兼容，而 Mali-G52 仅支持粗粒度的缓冲区共享。更糟糕的是，它似乎会通过映射/取消映射操作在后台复制整个缓冲区。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHonCj87nsxDaqX5jU2lbwxNKbINp4gCbycAzSmwSmyx1k4J5AicbChneA/640?wx_fmt=png&from=appmsg)

另一方面，高通从头到尾控制芯片设计；Adreno 615 支持零拷贝行为，而高通的片上网络具有实现这一目标所需的功能。

虽然许多现代 GPU 可以支持与 CPU 进行零拷贝数据共享，但复制性能仍然至关重要。除了作为将数据传送到 GPU 并检索结果的基本方式外，缓冲区在复制到 GPU 后可以被释放或重用。在 Amlogic S922X 上，主机和 GPU 之间的复制带宽较低，略高于 2 GB/s。复制需要读取和写入，因此带宽为 4 GB/s。这与上面测量的全局内存带宽一致，这表明在访问 DRAM 带宽方面，DMA 单元并不比着色器阵列更好。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHotF9ZCUVJrL9e0IWUOV3zMiahvzu1VlpibxIRPicM3iaaDnBia9HlkX8mkgQ/640?wx_fmt=png&from=appmsg)

Adreno 615 的复制性能更佳，这可能得益于其更快的 LPDDR4X DRAM 接口。然而，从 GPU 复制数据的速度却慢得令人难以忍受。游戏主要将数据传输到 GPU，而不是 GPU 传输数据，因此这再次表明 Adreno 针对游戏进行了严格的优化。

光栅化和平铺渲染
--------

Adreno 和 Mali 还有一个共同的问题：与桌面 CPU 相比，移动设备无法承受高带宽 DRAM 接口，更不用说配备宽 GDDR 内存的 GPU 了。然而，图形光栅化可能会耗费大量带宽，而 ROP 可能会成为带宽压力的显著来源。当像素/片段着色器将像素颜色输出到 ROP 时，ROP 必须确保这些结果以正确的顺序写入。这可能涉及深度测试或 Alpha 混合，具体顺序由应用程序指定。
--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoYWcPC9VzkF03FAAbSTLEJfzTcrjZ78QNYdea12on2s9XmoVTnwn3mA/640?wx_fmt=png&from=appmsg)

Adreno 6xx 和 Bifrost 均采用分块渲染技术来减少 ROP 端的 DRAM 流量。分块渲染将屏幕分割成多个矩形块，并逐个渲染。每个块的大小都经过调整，以适应片上缓冲区，这些缓冲区包含来自 Alpha 混合和深度测试的中间访问。只有在渲染完成后，块才会写入 DRAM。分块渲染需要在顶点着色器完成顶点坐标计算后构建每个块的可见三角形列表。然后，在 GPU 逐个光栅化块时，这些三角形列表会被读回。处理三角形列表会产生 DRAM 流量，如果处理不当，可能会抵消分块渲染的优势。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHofpUTibPhQRBJgShnm5kgVZmuibGq5JGDib0VaGiaSQVibG982IWMagdGXGA/640?wx_fmt=png&from=appmsg)

Bifrost 采用类似 Midgard 的分层平铺策略。平铺块的名义尺寸为 16×16 像素，但 Arm 可以使用更大的 2 的幂次方大小来尝试包含三角形。这样做可以减少三角形与不同平铺块重叠的频率，从而减少在多个三角形列表中引用的频率。与 Midgard 相比，Arm 还重新设计了平铺器内存结构，具有更细粒度的分配，并且没有最小缓冲区分配。最后，Bifrost 可以消除太小而无法在平铺器阶段影响像素输出的三角形，这也减少了像素/片段着色器工作的浪费。这些优化可以减少顶点和像素着色器阶段之间的带宽使用量和内存占用。Arm 还在平铺器写回阶段优化了带宽使用量，其中“事务消除”会将平铺块的 CRC 与前一帧中的相应平铺块进行比较，如果它们匹配，则跳过平铺器写回，这通常是逻辑与内存总线使用量的有效权衡。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo5gibvvo6Ym6YUoOn1QIJ2YulUWbzKAOjekW128Y9odics5lNJjf6xbsw/640?wx_fmt=jpeg&from=appmsg)

由于 Bifrost 每像素使用 256 位图块存储，因此图块内存可能至少有 8 KB 的容量。Arm 进一步暗示，图块内存连接到每个着色器核心，因此 Mali-G52 的两个着色器核心之间可能拥有 16 KB 的图块内存。Adreno 615 也使用图块渲染，并使用 512 KB 的图块内存（称为 GMEM）来保存中间图块状态。

计算性能：FluidX3D
-------------

FluidX3D 是一款模拟流体行为的 GPGPU 计算应用程序。FP16S/FP16C 模式通过使用 16 位 FP 格式进行存储，有助于降低 DRAM 带宽需求。为了保持准确性，计算仍基于 FP32 值进行，并使用额外的指令在 16 位和 32 位 FP 格式之间进行转换。
-------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoHrs2SPibsG9WYWDOjCSQWAibn2oEria1lqOaoVskiaibTICnTH4uN9PAKbA/640?wx_fmt=png&from=appmsg)

Adreno 615 和 Mali-G52 似乎都更受计算限制而非带宽限制，因此 FP16 格式于事无补。FluidX3D 默认使用 FMA 运算，这会破坏 Adreno 615 的性能，因为它没有快速路径 FMA 硬件。如果用乘加运算代替 FMA 运算，高通的表现会更好。然而，Adreno 615 的结果仍然不尽如人意。尽管理论上拥有更高的 FP32 吞吐量和更大的内存带宽，但它仍然落后于 Mali-G52。

电源管理
----

Mali-G52 分为四个电源域。“GL”域始终开启，可能允许 GPU 监听开机命令。接下来，当 GPU 需要处理 3D 工作或并行计算时，会开启“CG”（通用图形？）域。接下来，着色器核心（SC0、SC1）会根据需要开启。每个着色器核心都位于一个独立的电源域，允许驱动程序在执行非常轻量的任务时部分地启动 Mali 的着色器阵列。
----------------------------------------------------------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHo9HLyynuBgg3BThjEHhxyA4eCia2joe7yhVdTUOSUHFsrPL7QhfLK3EQ/640?wx_fmt=png&from=appmsg)

调整时钟速度也可以节省功耗。Amlogic S922X 似乎可以通过不同的分频器设置，从 2 GHz “FCLK” 生成 Mali-G52 的时钟。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoRYQ9Jmmiak4LgWDc7hu7vHKYEUN1v2QBBgpobluENKNdp3aib7hMKo8A/640?wx_fmt=png&from=appmsg)

  

---

最后的话
----

Arm 的商业模式依赖于使其 IP 模块对尽可能广泛的实现者具有吸引力。Bifrost 凭借其高度参数化的设计和极小的构建模块，完美契合了 Arm 的商业模式，这使得它非常适合在低功耗 iGPU 领域中达到特定的功率、面积和性能水平。
---------------------------------------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoHUpdiaJN82fHuveTBreVAuAHqKuX699t8ToicwbegmtewcyhY0hfgEFg/640?wx_fmt=png&from=appmsg)可视化假设的 32 Shader Core Bifrost GPU

高通的 Adreno 目标设备类似，但使用的构建模块要大得多。Adreno 的策略更适合扩大架构规模，这与高通进军笔记本电脑市场的雄心不谋而合。然而，更大的构建模块使得制造微型 GPU 变得更加困难。我感觉高通缩减了 Adreno 6xx 的所有功能，然后不得不将时钟速度降低到令人难以置信的 430 MHz，以达到骁龙 670 的设计目标。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKkicZ1byNtqIRQVdicFn3MHoQuxTcZPNeN2WpyoattRSBxeWkJKj5EhgaaLmIOfeVGicxCibftSRLUzA/640?wx_fmt=png&from=appmsg)可视化 Adreno 690，这是 Adreno 6xx 架构的大型实现。同样不确定每个 SP 有多少个 ROP，所以那里只有一个红色条作为占位符。

除了扩展灵活性之外，Bifrost 还致力于在各种工作负载下实现一致的性能，从而拓宽了 Arm 的市场。这一点与高通的 Adreno 以及 Arm 之前的 Midgard 架构相比都适用。Bifrost 的执行单元令人欣喜地摆脱了“玻璃下巴”的性能特征，并且 GPU 到 CPU 的复制带宽比 Adreno 更好。Adreno 并非作为独立模块销售，而是更专注于图形光栅化。高通或许希望将常见的移动计算任务转移到其他模块，例如他们的 Hexagon DSP。

总体而言，Bifrost 是一个有趣的研究方向，旨在优化低功耗 GPU 设计，使其能够覆盖广泛的应用。它拥有强大的 Terascale 到 GCN 能耗比，尽管 Bifrost 的真正优势在于两者之间的平衡点。令人欣喜的是，Terascale 的特性，例如基于子句的执行、软件控制的操作数收集器和临时寄存器，竟然出现在 2016 年的 GPU 架构上。显然，Terascale 过去用于将每秒万亿次浮点运算 (FP32) 计算能力打包到 40nm 级节点的功能，在新节点上仍然有助于实现非常严格的功耗目标。自 Bifrost 以来，Arm 持续对其 GPU 架构进行现代化升级，重点关注图形光栅化和通用计算。Arm 是一家引人入胜且独具匠心的 GPU 设计公司，我期待着看到他们未来的发展。

Chips and Cheese