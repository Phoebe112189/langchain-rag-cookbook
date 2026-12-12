---
eid: eb4c2d0fc248
is_stale: false
matched_chains:
- core:NVIDIA
- core:A100
- storage:HBM
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZhlGYnYYl3xOrNC8AbicQLl9JJpZHhD4hwp0yFoAJ0aLPhsCQSqfaU9A/0?wx_fmt=jpeg)

关于 GPU 的基本事实
============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![What is a GPU? A Beginners Guide | OnLogic](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Zazk9A8qzUBdzunuxRbGFrrAIOtmzehpx7iajWTgfEo8s2MA0wcLwx7g/640?wx_fmt=other&from=appmsg)
----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

计算和内存层次结构
---------

GPU 的设计造成了一种不平衡，因为它的计算速度远快于访问主内存的速度。例如，NVIDIA A100 GPU 每秒可执行 19.5 万亿次 32 位浮点运算 (TFLOPS)，但其内存带宽仅为每秒约 1.5 TB (TB/s)。在读取单个 4 字节数字的时间内，GPU 可能已经执行了 50 多次计算。

下面是 NVIDIA A100 GPU 的计算和内存层次结构图。文中引用的每秒 flops 和每秒 TB 数仅适用于 A100。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZPfibX56DibSwLFcHJmGr5WRibRlNkwclZHReqC6mFib274ibkjtuDk7anFw/640?wx_fmt=png&from=appmsg)

该图显示了性能层次结构。1 **全局内存 (VRAM)是**一个大型、缓慢的片外内存池，所有数据最初都存储于此。**流多处理器 (SM)**是 GPU 的计算单元。为了工作，它必须通过慢速总线获取数据。为了缓解这个问题，每个 SM 都配备了快速的片上**共享内存**(SRAM)，带宽为 19.5 TB/s。2 程序员将其用作手动管理的缓存。

线程是执行的最小单位。每个线程都有一组私有**寄存器****来**保存立即计算的值，访问速度超过?? TB/s。3 硬件将线程分组为32 个**Warp 。这篇文章使用简化的****锁步执行**模型分析性能，其中一个 Warp 中的所有 32 个线程同时执行相同的指令。4在 A100 上，SM 的上限为 64 个 Warp。程序员将线程分组为一个**Block ，这是一个保证在** 单个SM 上运行的线程网格。块可以是一维、二维或三维的。为简单起见，本文将重点介绍方形二维线程块，其中线程总数不能超过 1024 的硬件限制。块中的所有线程共享对同一片上共享内存的访问权限。`BLOCK_DIM x BLOCK_DIM`

两种绩效机制
------

**我们分析内核**的性能，内核是由主机（CPU）启动并由多个 GPU 线程并行执行的函数。内核的性能受限于其内存带宽或计算吞吐量。这两个限制定义了性能机制。

如果某个操作的运行时间取决于从全局内存到 SM 的数据传输速度，则该操作属于**内存受限操作**`y = x + 1`。对于像逐元素加法这样的操作，SM 读取每个元素时只会执行少量的 FLOP。SM 大部分时间处于空闲状态，等待数据。

如果某个操作的运行时间取决于 SM 的运算速度，则该操作属于**计算密集型操作。大型矩阵乘法就是一个典型的例子。一旦数据加载到 SM 中，就会执行大量的计算。当 SM 繁忙时，内存总线处于空闲状态。**

**算术强度（AI）**是决定机制的正式指标。它是工作量与内存流量的比率。

`Arithmetic Intensity = Total FLOPs / Total Bytes Accessed`

对于 Roofline 模型，`Total Bytes Accessed`专门计算全局内存 (HBM) 和片上 SM 之间的数据传输量。这是因为该模型评估内核性能时会考虑主要瓶颈：缓慢的片外内存总线。片上流量（例如从共享内存到寄存器的流量）不包含在计算中。

屋顶线模型 (Roofline Model) 绘制了内核可实现的性能（以每秒 FLOP 为单位）与其 AI 性能的关系图。这两个“屋顶”代表了 GPU 的硬性物理极限。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZCpHicYFe1zNK7jYrLJApF4gKPn90R3gBDiauiboe25VCg5CsTQQ2keD0g/640?wx_fmt=png&from=appmsg)

内核的性能由以下方式决定：

*   当内存受限时，SM 会停滞在等待数据的位置。运行时间是指移动该数据所需的时间：`Runtime = Bytes_Accessed / Memory_Bandwidth`。因此，内核的性能为`Performance = Total_FLOPs / Runtime = AI * Memory_Bandwidth`。在对数-对数图上，这是对角线。
*   当计算受限时，SM 会被充分利用。性能受限于其峰值算术吞吐量：`Performance = Peak_Compute_FLOPs`。这是水平线。

内核的实际性能是这两个值中的最小值。**脊点**是两个性能上限相交的 AI。对于 A100 来说，这个值是`19.5 TFLOPS / 1.5 TB/s ≈ 13 FLOPs/Byte`。内核必须超过这个 AI 才能成为计算密集型的。AI 低于 13 的内核在内存密集型区域运行；AI 高于 13 的内核在计算密集型区域运行。优化的目标是提高 AI，使内核的操作点向右移动，从而提高其性能，直到达到计算密集型的上限。

19.5 TFLOPS 的“峰值计算”上限是理想值，只有高度优化的指令（例如 Tensor Core 矩阵乘法）和足够高的功率限制才能实现。运算可能受计算限制，但性能仍远低于此峰值。例如，一个以标量算术或复杂超越函数（`sin`，`exp`）为主的高 AI 内核将受到这些特定较慢指令吞吐量的限制。如图所示，这会降低该内核的有效“上限”。提升 AI 是必要条件，但并非充分条件；FLOP 也必须高效。

提升 AI 的主要策略是，在数据加载到 SM 的快速片上内存后，最大限度地提高数据的复用率。以下是一个简化模型，其中线程将数据从全局内存直接读取到其私有寄存器中。此分析计算了_所需的最小_数据传输量；实际的内存流量取决于访问模式，我们将在稍后讨论。

考虑计算`C = A@B`，其中所有矩阵都是`N x N`并使用 4 字节浮点数。

**策略1：一个线程计算一个元素`C[i,j]`**

*   **FLOPs：**为了计算`C[i,j]`，线程执行 N 次乘加运算。这为`2*N`FLOPs。
*   **访问的字节数：**线程必须读取`i`A 行（N 个浮点数）和`j`B 列（N 个浮点数）。总计`2*N`浮点数（或`8*N`字节数）。
*   **算术强度：**
    
     `(2*N FLOPs) / (8*N Bytes) = 0.25 FLOPs/Byte`。
    

此 AI 较低。内核将受到内存限制。

**策略 2：一个线程计算`2x2`C 的一个图块**要计算`2x2`图块 ( `C[i,j]`, `C[i,j+1]`, `C[i+1,j]`, `C[i+1,j+1]`)，该线程必须对所有四个元素执行计算。

*   **FLOP：**
    
     `4 elements * 2*N FLOPs/element = 8*N`失败。
    
*   **访问的字节数：**线程必须从 A 读取两行（`A[i,:]`，`A[i+1,:]`），并从 B 读取两列（`B[:,j]`，`B[:,j+1]`）。这些是`2*N + 2*N = 4*N`浮点数，或者`16*N`说是字节。
*   **算术强度：**
    
     `(8*N FLOPs) / (16*N Bytes) = 0.5 FLOPs/Byte`。
    

这些 AI 值远低于 A100 的峰值约 13 FLOP/Byte。这种简单的纯寄存器模型不足以使矩阵乘法成为计算密集型任务。5实现高 AI 的关键在于，同一块内的线程能够协作，将更大的 A 和 B 块加载到共享的片上 SRAM 中。通过协同处理这些共享数据，一个包含 1024 个线程的块可以实现高于 13 的 AI。我们将在“共享内存”部分详细介绍其机制。

第三种制度：间接费用
----------

性能也可能受到主机端开销的限制。这是 CPU（主机）为 GPU 准备工作（例如在 Python 解释器或框架的调度系统中）所花费的时间。

如果应用程序的 GPU 内核太小或太多，其开销就会受到限制。GPU 快速执行每个小任务，然后空闲地等待 CPU 发出下一个命令。CPU 无法足够快地向 GPU 提供处理能力，这直接影响了应用程序的运行时间。

现代框架使用异步执行来缓解这种情况。主机可以将命令流排队发送给 GPU，而无需等待每个命令完成。如果单个 GPU 操作足够大，主机可以“提前运行”，启动一个内核的开销会被前一个内核的执行所掩盖。

在本文的其余部分，我们假设我们的内核足够大，以至于开销不是主要的限制因素，而是关注内存和计算。6

提高性能的两种基本策略：融合和平铺
-----------------

当内核足够大到可以忽略启动开销时，性能将受 GPU 的两个物理限制所决定：内存带宽和计算吞吐量。因此，提升内核性能意味着将其在 Roofline 模型上的运行点向上和向右移动。实现此目标有两种基本策略。

*   对于一系列单独受内存限制的操作，策略是将它们**融合**到单个内核中，以消除中间内存流量。
*   对于具有高潜在算术强度的单个复杂操作（如矩阵乘法），策略是使用**平铺**来最大化 SM 快速内存中的数据重用。

我们将依次讨论每个策略。

### 操作员融合

类似这样的简单操作链`y = relu(x + 1)`很常见。每个操作（`add`，`relu`）的算术强度都很低，并且受内存限制。将它们作为单独的、顺序的 GPU 内核执行效率低下。优化这些序列的主要策略是**运算符融合**。

问题在于中间内存传输。考虑未融合的执行`y = relu(x + 1)`：

1.  **核 1（`add`）：**`x`从全局内存读取整个张量。计算`tmp = x + 1`。将整个中间张量写`tmp`回全局内存。
2.  **核 2（`relu`）：**`tmp`从全局内存读取整个张量。计算`y = relu(tmp)`。将最终张量写`y`回全局内存。

这种方法很浪费。它涉及两个单独的内核启动开销，并强制进行往返操作以减慢中间`tmp`张量的全局内存速度。

Fusion 将这些步骤合并到一个更高效的 GPU 内核中。像 Triton 或`torch.compile`Inductor 后端这样的 JIT 编译器可以自动执行此转换。

在融合内核中：

1.  单个线程将`x`全局内存中的一个元素读入其私有寄存器中。
2.  它执行所有计算，即`tmp = x + 1`，然后`y = relu(tmp)`，完全在这些快速寄存器内。
3.  它仅将最终结果写`y`回到全局内存。
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z87MvtW9apUyAxM6lqfHic6cYNl9xDpXtcP8RoQatIOZjlZ1tpt3CYTg/640?wx_fmt=png&from=appmsg)
    

中间张量`tmp`变得短暂存在，永远不会在全局内存中实现。这将内存流量减少了一半（一次读取`x`，一次写入`y`），并消除了第二个内核的启动开销。

### 平铺：计算受限内核的策略

我们的仅寄存器模型的`C=A@B`算术强度为 0.25 FLOP/字节，远低于 A100 的约 13 FLOP/字节峰值。这是因为单个线程读取`2*N`值来执行`2*N`FLOP；数据仅使用一次，然后丢弃。为了提高数据重用率并降低计算强度，块内的线程必须协作，将输入矩阵的大块加载到 SM 的快速片上共享内存中。

这种合作的逻辑基于矩阵乘积的分解。单个元素的计算`C[i,j]`是在`k`维度上求和：`C[i,j] = sum_k A[i,k] B[k,j]`。这个和可以分解为在瓦片上的部分和。对于方形瓦片，内`k`维被分解为大小为 的瓦片`BLOCK_DIM`，与外维匹配。公式变为：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z5GyicffO4JjN1wm7I38HY3LCnWv4WVicHUTH2cdpyFnx8V71S8JM2WJQ/640?wx_fmt=png&from=appmsg)

平铺算法每次迭代都会根据外部和（一个部分积）计算一项。一组线程`C_tile`通过迭代`k`维度、加载 A 和 B 的平铺块、在芯片上计算它们的乘积并累加结果来计算一个输出。这通过一个三阶段模式实现：**加载、同步和计算**。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZcQ6uID34s8MiaicSX7tAD1wKMyMShIQtcTyvX0a7BAzEJoQsMoiaT5C3w/640?wx_fmt=png&from=appmsg)

我们现在研究三相**加载、同步、计算**模式的机制。

### 合并负载：HBM 到 SRAM

第一阶段将 A 和 B 的区块从慢速全局内存 (HBM) 加载到快速片上共享内存 (SRAM) 中。目标是以尽可能大的内存带宽执行此传输。这需要**合并内存访问**。当一个 Warp 中的所有 32 个线程在一次事务中访问单个连续的 128 字节 HBM 块时，内存访问即被合并。

为了实现这一点，内核将线程索引映射到内存地址。对于`BLOCK_DIM x BLOCK_DIM`加载相同大小数据块的线程块，常见的映射方式是线程`(tx, ty)`负责将数据加载`A[global_row + ty, global_k + tx]`到`A_tile[ty, tx]`共享内存中。在本例中，`BLOCK_DIM`是 32。

考虑单个线程的 warp，其中`ty`是固定的，`tx`范围从 0 到 31。

*   线程`(0, ty)`读取`A[global_row + ty, global_k + 0]`。
*   线程`(1, ty)`读取`A[global_row + ty, global_k + 1]`。
*   …
*   线程`(31, ty)`读取`A[global_row + ty, global_k + 31]`。

假设采用行主存储，这些线程访问 32 个连续的 4 字节浮点数，即一个连续的 128 字节数据段。这是一个完美的合并读取。整个`32x32`区块通过 32 次这样的合并读取加载，每个区块对应一个 Warp。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZZmRGhmvGjePcZqDzJEQLAmvtKC5KEPF4hcibxmYHlQwXr58QxcicCShQ/640?wx_fmt=png&from=appmsg)

**使用矢量化访问**可以提高此加载的效率。无论如何，合并读取的物理内存事务都会从 HBM 获取完整的 128 个字节。区别在于 SM 请求这些数据的方式。

对于标量加载，warp 必须发出 32 条独立的 32 位加载指令。对于矢量化加载，它只需发出 8 条更宽的 128 位加载指令。由于 SM 每个时钟周期的指令发出槽数量有限，因此这种做法更加高效。使用 8 条宽指令请求数据比使用 32 条窄指令请求数据消耗更少的硬件资源。这确保了内存控制器能够持续处理全宽请求流，从而通过减少 SM 端瓶颈来提高内存带宽_利用率。_

`float*`通过在设备代码中强制转换指针（例如，从到）来实现矢量化访问`float4*`，从而向编译器保证内存与矢量大小对齐。

这些矢量化加载的效率取决于**内存对齐**。一条`float4`指令可加载一个 16 字节向量。对于一个 4 字节浮点数矩阵，该向量包含 4 个元素。只有当内存地址是 16 的倍数时，硬件才能高效执行此指令。这意味着矩阵的内部维度`K`（列数）必须是 4 的倍数。如果`K`不是 4 的倍数，则行将与 16 字节内存段不对齐。

考虑一个 4 字节浮点数矩阵和一个具有 16 字节段的内存系统。

*   **对齐（K=8，4的倍数）：**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z6ORWuL2vvJuzNEdDicQPNSv4r0OMG8GibtibeicE7mI698rJF3QRiajtlQQ/640?wx_fmt=png&from=appmsg)

*   **未对齐（K=7）：**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z0zSVg5RQf9Au2UlCnEX3ica0mDicR18B4wxHeerpEgU1k9BEKicZogicvw/640?wx_fmt=png&from=appmsg)

*   这种错位迫使硬件发出更复杂、更慢的加载操作，从而减少内存带宽。7
    

**重要提示：**此逐行策略为矩阵 A 提供了合并访问。对于矩阵 B，所需的访问模式是相反的。

1.  **HBM 要求：**为了保持合并，必须从 HBM 逐行读取 B 块。
2.  **计算要求：**矩阵乘法本身需要访问 B 块的列。

直接从行主矩阵加载列是一种非合并的、跨步访问，会序列化 HBM 事务。因此，解决方案是使用合并的行读取加载 B 块，然后在将数据写入共享内存时重新排列数据。这种重新排列的结构由共享内存的物理存储架构决定。

### 同步

该`__syncthreads()`调用充当屏障。块中的所有线程都必须到达此点才能继续执行。这确保了在计算阶段开始之前，`A_tile`和已完全加载到共享内存中。8：`B_tile`

### 片上硬件：Banks 和 Warps

共享内存是位于流多处理器 (SM) 上的物理资源。当一个线程块被调度到某个 SM 上运行时，它会被分配该 SM 共享内存的一部分，供其专用。

共享内存在物理上被划分为 32 个大小相等的独立内存模块，称为**库 (bank)**。这些库可以并行处理内存请求。库的数量并非随意设定，而是与**Warp 的大小**相匹配。回想一下，一个 Warp 由 32 个线程组成，这些线程以锁步执行指令，它是内存访问的基本单位。这 32 个库旨在并行处理来自单个 Warp 的 32 个内存请求，前提是这些请求指向不同的库。

地址代表 4 字节字，在各个存储体之间交错。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZZzgWck7sicDVZpLS0gdsc0TLHoQibE5RakMhdbxEeIGQ0SrQGc8ibSeMA/640?wx_fmt=png&from=appmsg)

给定字地址的银行由 决定`bank_id = address % 32`。

### 银行冲突问题

为了充分利用共享内存的带宽，一个 Warp 中的 32 个线程必须访问 32 个不同存储体中的字。当多个线程访问映射到同一存储体的不同地址时，就会发生**存储体冲突**。硬件会通过序列化请求来解决这个问题，从而减少带宽。**广播**（所有线程读取_同一_地址）是一种快速且无冲突的操作。

这给矩阵乘法带来了一个问题。考虑一个`BLOCK_DIM x BLOCK_DIM`以行主布局存储在共享内存中的图块，其中`BLOCK_DIM=32`。 的地址`tile[row, col]`是`row * 32 + col`。

*   **行访问 (A\_tile)：**一个 warp 访问。地址为`A_tile[fixed_row, t]`。每个线程的 bank为。由于每个线程的 都是唯一的，因此线程可以访问 32 个不同的 bank。这是一种无冲突的全带宽访问。`t = 0..31``fixed_row * 32 + t``t``(fixed_row * 32 + t) % 32 = t % 32``t`
*   **列访问 (B\_tile)：**一个 Warp 访问。地址为`B_tile[t, fixed_col]`。每个线程的 Bank为。所有 32 个线程都以同一个 Bank 为目标。这会导致 32 路 Bank 冲突，从而串行化内存访问。`t = 0..31``t * 32 + fixed_col``t``(t * 32 + fixed_col) % 32 = fixed_col % 32`

解决方案是将其存储`B_tile`在共享内存中的转置布局中。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZWZx0ibsttAEMzBfjiaLvFIvOy7m5VCKEFk7mGBFajKT4GEEXQPKArolg/640?wx_fmt=png&from=appmsg)

这种“加载转置”操作改变了片上计算。部分积元素的计算不再是行`A_tile`和 列的点积`B_tile`。相反，使用转置的片上`B_tile`，公式变为：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z5hKFw08P8AEQBM9mibEoEoh4pyc2w0LnxK1yFRoAUQjMXAzP2reicmBg/640?wx_fmt=png&from=appmsg)

`j`在这个公式中，计算不同固定值的线程束`i`将访问来自片上存储器的一行`A_tile`和来自片上存储器的一行`B_tile`。这两种访问模式都是无冲突的。这种单一策略既解决了 HBM 合并要求，也解决了 SRAM 存储体冲突问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z51lyORic0Vrdpscw0jV1fS2OnNN1HyOqJPPR9Hm7fCNd2NC6aQY9sGg/640?wx_fmt=png&from=appmsg)

  

### E.片上计算阶段：提高算术强度

数据暂存在共享内存中，由该模块执行计算。目标是最大限度地重复利用这块快速片上内存中的数据。我们将分析构建这种片上计算的两种策略。

**策略1：一个线程计算一个输出**

最简单的方法是将一个输出元素映射到一个线程。一个`BLOCK_DIM x BLOCK_DIM`线程块计算一个`TILE_DIM x TILE_DIM`数据块，其中`BLOCK_DIM`和相等。`TILE_DIM`此策略在概念上类似于Boehm 的文章中的**内核 3**，该文章引入了共享内存缓存。9每个块 1024 个线程的硬件限制限制为最多 32 个线程。线程负责单个输出元素。`BLOCK_DIM``(tx, ty)``C_partial[ty, tx]`

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZychicgiaB6xiabcWbvlfp8LCXdgJ7BjWu0pepScEAtWpHqZiaheibN85S3A/640?wx_fmt=png&from=appmsg)

该策略的算术强度为`TILE_DIM / 4`。

*   **总 FLOP：**该块执行的`2 * TILE_DIM^3`FLOP。
*   **总访问字节数 (HBM)：**该块加载两个数据块，总计`8 * TILE_DIM^2`字节。
*   **算术强度（AI）：**
    
     `(2 * TILE_DIM^3) / (8 * TILE_DIM^2) = TILE_DIM / 4` FLOPs/Byte。
    

由于`TILE_DIM`限制为 32，AI 最大值为`32 / 4 = 8`。这不足以突破 A100 的约 13 的极限点。内核仍然受内存限制。

**策略2：一个线程计算多个输出**

为了提升 AI，我们必须`TILE_DIM`在不增加线程数量的情况下提升 AI。这需要将数据块大小与线程块大小分离。我们为每个线程分配更多工作。此策略与Boehm 文章中**Kernel 5的目标相符。**

一个`16x16`线程块（`BLOCK_DIM = 16`，256 个线程）可以计算一个`64x64`数据块（`TILE_DIM = 64`）。现在每个线程计算`4x4`输出的一个子块。这要求`TILE_DIM=64`不超过共享内存的容量。10

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZJJsexTULshbtbGstk4Tm1jdVOqtH4oLsp7X4iaQlZuDpqsm5xpyrtUQ/640?wx_fmt=png&from=appmsg)

AI 计算保持`TILE_DIM / 4`。 时`TILE_DIM = 64`，AI 为`64 / 4 = 16`FLOPs/Byte。这超过了 A100 的极限点。内核现在受**计算限制**。

计算密集型内核的运行时间受限于 SM 的算术吞吐量。这并不能保证较高的绝对性能。如果内核的 FLOP 效率低下（例如，使用标量 FP32 数学运算而不是像 Tensor Cores 11这样的专用硬件），或者 GPU 由于功率限制而低于其峰值时钟速度，则内核可能受计算密集型影响，但速度仍然很慢。

上述代码中的内循环可以进一步优化。一个线程将四个独立的`float`值从`A_tile`加载到 中`a_regs`。它可以改为发出一条指令来加载一个 16 字节的`float4`向量。这种从共享内存进行的矢量化加载减少了片上数据移动的指令数量，从而提高了计算阶段的效率。这与Boehm 文章中**内核 6中使用的片上矢量化改进相对应。**

**最后考虑：图块量化**

如果矩阵维度不是图块大小的倍数，则内核会启动执行浪费计算的额外块。

为了`M x N`用`TILE_M x TILE_N`图块覆盖矩阵，GPU 会启动一个`ceil(M/TILE_M) x ceil(N/TILE_N)`线程块网格。用 32x32 的图块覆盖 65x65 的矩阵需要`ceil(65/32) x ceil(65/32)`3x3 个线程块网格。内核的逻辑是固定的；每个线程块都经过编程，以执行针对完整 32x32 图块的运算。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZMvkADIthfe9jERJC83K5B9TzgRuHrwPaa6A4JAKCnYBtqJzHa8gK6g/640?wx_fmt=png&from=appmsg)

据 NVIDIA 称，“虽然库确保任何块都不会执行无效的内存访问，但所有块都会执行相同数量的数学运算。”我对为什么会发生这种情况的理解（我很高兴得到纠正）：边界块执行了无用的工作，因为内核明确填充了数据。保护条件阻止分配从矩阵边界外加载元素的线程这样做。相反，它们将零写入片上共享内存块中的位置。算术循环不会缩短。内核的逻辑在整个块中是统一的。warp 中的所有线程都执行相同的乘加指令。数据对应于填充零的线程仍然执行该指令；它只是执行无用的计算，例如`C += A * 0`。硬件资源被使用，但工作被丢弃。

其他性能考虑因素
--------

我们已经将内核设计为计算密集型。它的性能现在受限于片上算法的速度。但是，仍然可以通过管理硬件的其他方面来提高内核的速度。以下是三种考虑因素。还有其他一些考虑因素，但我的水平还不够高，无法撰写相关文章。请参阅Boehm 的文章，了解更多。

### 占用和延迟隐藏

当Warp 执行长延迟指令（例如从全局内存读取）时，它**会停滞**。它无法执行下一条指令，直到数据到达，这可能需要数百个时钟周期。在此期间，如果停滞的 Warp 是唯一可用的工作，SM 的计算单元将处于空闲状态。

SM 通过执行其他工作来隐藏这种延迟。它可以并发地容纳多个线程块，从而创建一个驻留 Warp 池。当一个 Warp 停滞时，SM 的硬件调度器会立即从该池中切换到另一个已准备好运行的 Warp。这种机制称为**延迟隐藏**。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZIkI2BicnNx4ZYucWicsRXlvX3eF1icrUNWhsxJRKia3SIB8UibSoFicibCWaw/640?wx_fmt=png&from=appmsg)

**占用率**是指 SM 上活跃 Warp 数量与其最大支持 Warp 数量的比率。高占用率使调度器拥有更大的 Warp 池可供选择。这增加了调度器在任何给定周期找到就绪 Warp 执行的可能性，从而保持计算单元的活跃状态。

这导致每个块使用的资源和可驻留在 SM 上的块数量之间需要权衡。两种极端情况可以直观地表示如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZkmH674crzAAq5uphDhljO0Klb5xW8cT4K1xgMWJP8oVy03kWONwQSA/640?wx_fmt=png&from=appmsg)

我们调整内核的资源使用情况，以平衡高 AI 的优势与足够占用空间的必要性。此调整的主要杠杆是线程块大小（`BLOCK_DIM`）、每个块分配的共享内存量（由 决定`TILE_DIM`）以及每个线程使用的寄存器数量。12

### 避免线程分歧

`if-else`如果 Warp 中的线程对结果存在分歧，则会导致条件分支 ( )**出现线程分歧**。13发生这种情况时，硬件会通过串行执行不同的代码路径来解决分歧。首先，采用该路径的线程执行`if`该路径，而其他线程处于非活动状态。然后，该路径的角色互换`else`。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34ZnWy6DtQ3ibLIcen33TbMohaQiaCbIDXzS5z6CWgOIuTCGgh85Hd0y5bw/640?wx_fmt=png&from=appmsg)

这种序列化会使发散代码的执行时间加倍，从而使 Warp 的有效吞吐量减半。为了避免这种开销，我们在性能关键部分编写了无分支代码，并使用`min`和`max`等原语代替`if-else`。

### 量化

量化会降低张量元素的精度，例如从 FP32 降低到 FP16 或 BFP16。这会带来两个效果。首先，它会减少存储每个元素所需的内存，例如减少 2 倍。这样，我们每秒可以从全局内存向共享内存传输两倍的元素。这会使 AI 性能提升 2 倍。

其次，像 A100 这样的 GPU 可以在较低精度元素上运行得更快。例如，在 A100 上，某些 FP16 运算可以实现 312 TFLOPS，而 FP32 运算则限制为 19.5 TFLOPS。因此，理论上我们可以将计算速度提高 16 倍。

因此，量化可以使我们在屋顶线图上向上和向右移动。

* * *

1.  我从这篇文章中了解到，人们应该对这些“峰值”数字持保留态度，因为功率限制会影响时钟速度 。↩
    
2.  共享内存的（峰值）19.5 TB/s 数据得出如下：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKbgYWHGP2PX8rOiby7bl34Z4Z76g5nWhrCTAqbrZlFziah4cySGwgNCCgPOvK9V6F3JqB5BnyzJ0OA/640?wx_fmt=png&from=appmsg)
    
    请注意，读取和写入是在独立端口上进行的，因此从某种意义上说，带宽增加了一倍 。↩
    
3.  显然，NVIDIA 没有公布这些数据。我没有费心去追踪，因为重点是这是读写速度最快的内存 。↩
    
4.  现代 GPU（例如 A100）实际上具有**独立线程调度**(ITS)。请参阅本文档第 14 页及后续部分，了解有关 ITS 的详细介绍。作者特别指出，在 ITS 中，“每个线程都被赋予了独立的程序计数器，这意味着理论上每个线程都可以存储其接下来要执行的唯一指令。线程的执行仍然以 Warp 为单位，这一点没有改变。Warp 中的线程不可能在同一周期内执行不同的指令。但是，现在可以将 Warp 调度到其内部线程当前持有的任意不同程序计数器上执行。此外，ITS 提供了“进度保证”：最终，在多个周期内，Warp 中线程维护的所有独立程序计数器都将被访问。这意味着，例如，如果执行出现分歧并出现两个分支，则这两个分支迟早都会被执行。”虽然 ITS 允许人们比在旧架构中更容易地编写正确的分支代码，但人们仍然应该努力编写尽可能同步运行的代码，这样我们就可以充分利用最大数量的并行通道 。↩
    
5.  这也假设我们可以将矩阵的整列加载到属于单个线程的寄存器集中。由于每个 SM 都有一个大小为 256 KB 的寄存器文件，因此对于大型矩阵来说这是不可能的 。↩
    
6.  有关开销的更多信息， 请参阅《从第一原理开始让深度学习变得更好》。↩
    
7.  顺便说一句，正如Horace He 指出的那样，这种效果解释了为什么填充模型的词汇量可以提高性能。↩ 
    
8.  使用独立线程调度，我们不能依赖 Warp 中线程之间的隐式同步。正确性需要一个显式的屏障`__syncthreads()`，例如，确保所有数据在任何线程读取之前都写入共享内存 。↩
    
9.  本文通过在片上转置 B 块，同时解决了 HBM 合并（类似**内核 2**）和 SRAM 存储体冲突（Boehm 在**内核 6中针对矩阵 A 解决了该问题）。因此，该策略比**Boehm**内核 3**中的策略略微先进一些，后者虽然引入了共享内存，但仍然存在存储体冲突的问题 。↩
    
10.  两块`64x64`4 字节浮点数需要`2 * 64 * 64 * 4 = 32768`32 KB 的共享内存。在默认配置下，这正好适合 A100 上一个块可用的 48 KB 内存。内核可以请求更多内存（最多 100KB），但这会减少 SM 上可并发运行的线程块数量，从而影响内存占用 。↩
     
11.  **Tensor Core**是 NVIDIA GPU 上执行矩阵乘法累加（`D = A@B + C`）运算的专用硬件单元。在 Ampere GPU 上，它们`FP32`通过首先将输入四舍五入为**TensorFloat-32（TF32）**格式来加速输入。TF32 使用与 相同的 8 位指数，`FP32`但仅使用 10 位尾数，与 的精度匹配`FP16`。内部累积以 执行`FP32`。此过程是深度学习框架中某些操作的默认过程，以降低精度为代价来提高速度。为了实现最大吞吐量，Tensor Core 还可以操作`FP16`、`BF16`和 等格式`INT8`。顺便问一下，当它是有损的时，他们怎么能称之为 TF32、TF32 呢！  ↩
     
12.  SM 具有有限的物理寄存器文件（例如，A100 上有 65,536 个 32 位寄存器）。一个块所需的寄存器总数为`(threads per block) * (registers per thread)`。SM 只能托管与其寄存器文件和共享内存容量相等的并发块数量。因此，每个线程使用更多寄存器会减少可驻留的块数量，从而降低占用率。编译器以固定大小的块为 Warp 分配寄存器，因此，例如，一个内核每个线程请求 33 个寄存器，但实际上可能分配到 40 个，这进一步影响了资源计算 。↩
     
13.  独立线程调度并不能消除发散成本。虽然每个线程都有自己的程序计数器 (PC)，即指向下一条指令的寄存器，但 Warp 仍然由一个调度程序管理，该调度程序每个周期只能从单个地址发出一条指令。当 Warp 中的 PC 发散时，调度程序必须串行执行每条唯一路径，而所有其他线程则处于空闲状态。`if-else`因此，正文中的简化模型仍然是对线程发散的准确描述，因为串行化会降低 Warp 的并行性 。↩
     

Damek Davis