---
eid: 7acf18995a49
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- storage:HBM
- packaging:ASE
- fsd:Tesla
priority: 8
publish_date: '2025-06-23'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGjWk3Venhh33789r2ZvDTuNKwnNn3Nnbegdd526SBsEqrUwQchAsfIA/0?wx_fmt=jpeg)

NVIDIA Tensor Core 从 Volta 到 Blackwell 的演进
==========================================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

好久没写SemiAnalysis的文章了，今天这篇大家应该会比较感兴趣，讲了英伟达GPU架构的技术演进。原始报告的内容比较多，有33页，这篇文章也只是把核心内容做了整理，想深入研究的读者可以看原始报告。
=====================================================================================================

![image-20250623230423603](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGsl4TktlP4SxZZcn6GVHYabjca3JQO3jLqMdfOBWl2YcFjkzjmS8quQ/640?wx_fmt=png&from=appmsg)

  

性能基本原理
------

在 AI 和深度学习领域，计算性能的提升至关重要，而性能基本原理为理解这一过程提供了基础框架。阿姆达尔定律指出，对于固定问题规模，通过增加计算资源实现的最大加速比受限于串行部分。其公式为

![image-20250623230032615](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGjdMQFmLpeAe0iata3kKmWrx5vxFTtia9TgFD8s61CsNmbnc6o6cgD4aQ/640?wx_fmt=png&from=appmsg)

其中_S_是并行工作执行时间，_p_是并行可工作的加速比。这意味着即使并行资源无限增加，加速比也只能趋近于1−_S_，因为串行部分的执行时间无法通过并行化减少。

![image-20250623225942554](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGgGibsXNnib8V2t9Bicz0CtiaQRYbyKzZ3KstUuFHvoykE71pib2zb0Xf1LA/640?wx_fmt=png&from=appmsg)

  

强缩放和弱缩放则从不同角度描述了计算资源缩放对性能的影响。强缩放指的是在固定问题规模下，通过增加计算资源来缩短执行时间，其加速比由阿姆达尔定律量化。例如，使用更多的处理单元来解决同一个问题，理论上可以加快速度，但受限于串行部分。弱缩放则是在保持执行时间不变的情况下，通过增加计算资源来处理更大的问题。比如，用 4 倍的计算资源在相同时间内处理 4 倍大小的图像，这种情况下，问题规模和资源同时按比例增加，以维持时间不变。

![image-20250623230109032](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGsSZCoG2kEkQVjcUwtDKRGZmrxU7V9VRNg8Ye6ywELvxttodDJ5HoAA/640?wx_fmt=png&from=appmsg)

  

数据移动在性能优化中是一个关键瓶颈，被称为 “cardinal sin”。这是因为从运行时间和缩放角度看，计算成本相对较低，而数据移动成本高昂。现代 DRAM 单元的操作时间为数十纳秒，而晶体管开关速度在亚纳秒级别，这种速度差异导致数据移动本质上更慢。此外，尽管 2000 年后计算速度提升放缓，但内存速度提升更慢，进一步形成了 “内存墙”，严重影响了系统整体性能。

张量核心架构演进
--------

在 NVIDIA 张量核心的架构演进中，Volta 架构作为首个引入张量核心的里程碑，其设计源于深度学习对矩阵乘法硬件加速的需求。2017 年推出的 Volta 架构在 Tesla V100 GPU 中集成张量核心，旨在解决传统 GPU 执行矩阵乘法时指令功耗与计算功耗的失衡问题 —— 简单浮点操作（如 HFMA）仅消耗 1.5pJ 能量，而指令发射需 30pJ，形成 20 倍的功耗开销。为此，NVIDIA 设计了半精度矩阵乘加（HMMA）指令，对应硬件即张量核心，每个 SM 包含 8 个张量核心，以 8 线程 quadpair 为单位协作执行 8x8x4 矩阵乘法，支持 FP16 输入与 FP32 累加，首次实现了专用 AI 计算单元的突破。

![image-20250623230218791](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGj6213kZRqdJp0VDzQiaGwjCuXqN4NibUjYLdQJk6yQeZFX2zoMfGrL8Q/640?wx_fmt=png&from=appmsg)

  

Turing 架构于 Volta 之后推出，其第二代张量核心在 Volta 基础上增加了 INT8 和 INT4 精度支持，进一步拓展了低精度计算能力，同时通过引入深度学习超采样（DLSS）技术，将深度学习应用于游戏图形领域，标志着 NVIDIA 在 AI 与图形融合方面的探索。该架构的张量核心支持新的 warp 级同步 MMA 操作，为后续架构的并行计算模式奠定了基础。

Ampere 架构带来了异步数据复制技术，这一创新允许数据直接从全局内存异步加载到共享内存，绕开寄存器中转，解决了 Volta 时代数据加载与 MMA 指令竞争寄存器资源的问题，显著降低寄存器压力并提升内存带宽利用率。第三代张量核心在 Ampere 中每个 SM 包含 4 个，单 SM 计算能力提升至 2048 FLOPs/cycle，支持 16x8x16 矩阵乘法，且 MMA 操作从 Volta 的 8 线程协作扩展到 32 线程 warp 级同步，同时引入 BF16（脑浮点格式），成为半精度计算的行业标准，兼顾动态范围与存储效率。

Hopper 架构进一步深化了并行计算的层次设计，新增线程块集群（Thread Block Cluster），将多个 SM 分组为图形处理集群（GPC），允许跨 SM 的数据共享与低延迟通信，形成分布式共享内存（DSMEM）。同时，张量内存加速器（TMA）的加入实现了全局与共享内存间的批量异步数据传输，支持多播模式以减少 L2 缓存和 HBM 流量。第四代张量核心支持 warpgroup 级异步 MMA（wgmma），4 个 warp 组成的 warpgroup 可执行更大规模的矩阵运算（如 m64n256k16），并引入 FP8（E4M3、E5M2）等低精度格式，尽管其累加路径采用 22 位固定点格式，在效率与精度间取得平衡。

Blackwell 架构作为最新一代，针对寄存器压力问题引入张量内存（TMEM），每个 SM 配备 256KB 的 TMEM，以 warpgroup 为单位访问，每个 warp 仅能操作特定存储 lanes，通过限制访问模式减少硬件端口数量，节省芯片面积。CTA 对（CTA Pair）机制允许两个 CTA 共享操作数，降低内存带宽需求。第五代张量核心彻底摒弃寄存器存储矩阵，操作数直接位于共享内存和 TMEM 中，单线程即可发起 MMA 操作（tcgen05.mma），支持 SM 间协作的 MMA.2SM 模式，将 M 矩阵维度翻倍，同时引入 MXFP8、MXFP6、MXFP4 及 NVFP4 等微缩放浮点格式，其中 NVFP4 因块尺寸更小和两级量化方法，精度优于 MXFP4。此外，Blackwell 的张量核心还支持卷积运算与权重固定模式，通过收集缓冲区缓存矩阵 B 以实现数据重用。

从 Volta 到 Blackwell，张量核心的演进始终围绕提升计算密度、优化数据移动、支持更低精度计算展开，每代架构通过硬件创新与编程模型迭代，持续突破 AI 计算的性能边界。

结构化稀疏性
------

在 NVIDIA 张量核心的发展中，结构化稀疏性作为提升计算效率的技术，在不同架构中呈现出不同的应用特点与挑战。Ampere 架构推出了 2:4 结构化稀疏性，其核心在于对权重矩阵进行修剪，使每 4 个元素中 2 个为零，通过压缩非零元素并利用元数据索引记录位置，理论上可将张量核心吞吐量翻倍，同时将内存使用和带宽需求减半。然而实际应用中，Ampere 的 2:4 结构化稀疏性在 Hopper 架构上未能达到预期效果 —— 受模型精度保持难度、cuSPARSELt 内核优化不足及 TDP 限制等因素影响，其 GEMM 内核速度提升远低于理论值。除中国部分 AI 实验室及 Meta 在 Llama 中的实验性尝试外，多数 AI 研究机构更倾向于聚焦量化与模型蒸馏，结构化稀疏性在实际生产推理中的应用较为有限，且缺乏能证明其性能优势的公开模型，即便在营销材料中频繁提及，也因缺乏资源投入导致结构化修剪技术发展滞后。

Blackwell 架构则针对 NVFP4 数据类型引入了 4:8 结构化稀疏性，该模式将 8 个元素划分为 4 对连续元素，要求其中 2 对为非零值、2 对为零。这一设计与 NVFP4 的子字节特性相关 —— 作为半字节数据类型，NVFP4 的存储结构促使 NVIDIA 采用这种成对约束的稀疏模式。尽管 4:8 稀疏性从形式上看比 2:4 更灵活，但在实际操作中，ML 工程师仍需在修剪过程中平衡模型精度，约束并未真正放宽。这种结构化稀疏性与 NVFP4 的结合，虽在理论上可优化计算效率，但在实际部署中仍面临与前代相似的精度保持和工程实现挑战。

张量核心规模与内存演进
-----------

在 NVIDIA 张量核心的演进历程中，其规模与内存系统的迭代始终围绕提升计算效率与缓解数据移动瓶颈展开。从 Volta 到 Blackwell，张量核心的计算规模呈指数级增长，而内存层次结构则通过容量扩展与架构优化持续适配计算需求。

Volta 架构作为张量核心的起点，单个 SM 配备 8 个张量核心，可实现 1024 FLOP / 周期的 F16 计算能力，支持 m8n8k4 的 MMA 形状。随着架构迭代，Ampere 将单 SM 的张量核心计算能力翻倍至 2048 FLOP / 周期，MMA 形状扩展为 m16n8k16；Hopper 进一步提升至 4096 FLOP / 周期（F16），并引入 F8 格式使计算能力达到 8192 FLOP / 周期，MMA 形状支持 m64n256k16 的更大规模；Blackwell 则实现了 F16 计算能力 8192 FLOP / 周期、F8 达 16384 FLOP / 周期、F4 达 32768 FLOP / 周期，其 2 SM 协作的 MMA.2SM 模式更将 MMA 形状扩展至 m256n256k16（F16），单次 PTX 指令的 FLOPs 从 Volta 的 512 暴增至 Blackwell 的 12,582,912（F4）。这种规模扩张的核心逻辑在于算术强度的线性增长 —— 矩阵乘法计算量随问题规模呈立方增长，而数据移动量仅呈平方增长，扩大张量核心尺寸可有效提升计算密度，减少数据移动开销。

内存系统的演进则紧密配合张量核心的计算需求。Volta 时期，共享内存每 SM 为 96KB，L2 缓存 6MB，设备内存带宽 900GB/s，矩阵 A、B、D 均存储于寄存器；Ampere 将共享内存提升至 164KB，L2 缓存扩大到 40MB，带宽增至 1555GB/s，寄存器文件维持 256KB 不变；Hopper 进一步将共享内存增至 228KB，L2 缓存达 50MB，带宽突破 3350GB/s，矩阵 A/B 开始部分存储于共享内存；Blackwell 虽共享内存容量与 Hopper 持平，但通过 CTA 对机制实现等效内存翻倍，并新增 256KB 张量内存（TMEM）专门服务于张量核心，L2 缓存飙升至 130MB，设备内存带宽达 8000GB/s，矩阵 D 固定存储于 TMEM 以提升访问效率。内存层次结构的优化还体现在数据存储位置的转变：Volta 与 Ampere 的矩阵运算完全依赖寄存器，Hopper 开始引入共享内存存储操作数，而 Blackwell 则通过 TMEM 和共享内存彻底取代寄存器，减少寄存器压力的同时，利用更贴近计算单元的内存降低功耗。

此外，NVIDIA 通过调整内存架构应对张量核心的异步执行需求。Ampere 引入的异步数据复制技术允许数据直接从全局内存加载至共享内存，Hopper 的 TMA 进一步加速批量数据传输，Blackwell 的 TMEM 则通过专用内存提升数据访问带宽。这些演进共同构成了张量核心与内存系统的协同优化，使 NVIDIA GPU 在 AI 计算中持续突破性能边界。

MMA 指令异步性
---------

在 NVIDIA 张量核心架构的演进中，MMA（矩阵乘加）指令的异步性发展是提升计算效率的关键突破。Volta 架构作为初代张量核心，其 MMA 指令（如 HMMA）采用 warp-scoped 同步执行模式，需 8 线程 quadpair 协作完成 8x8x4 矩阵运算，执行过程中数据加载与计算严格串行，寄存器资源被紧密锁定。Ampere 架构首次引入异步数据复制技术（如 cp.async 指令），允许数据从全局内存直接加载至共享内存，绕过寄存器中转，虽 MMA 指令本身仍为 warp-level 同步（HMMA），但异步数据加载可与计算重叠，缓解了 Volta 时代寄存器压力与内存带宽浪费问题。

![image-20250623230309056](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGm5l5RibSoDubTBEW4EEsb7Ee92Oib11TOhGhASfBUf5nJve2PttMmtHA/640?wx_fmt=png&from=appmsg)

  

Hopper 架构实现了 MMA 指令的根本性突破，推出 warpgroup-level 异步 MMA（wgmma），支持 4 个 warp 组成的 warpgroup 协作执行更大规模矩阵运算（如 m64n256k16）。其 SASS 指令 HGMMA/QGMMA 支持异步完成机制，通过 transaction barrier 和 fence 指令实现数据同步，允许后续指令在 MMA 执行过程中并行发起数据加载，彻底打破 “数据加载 - 计算” 的串行瓶颈。例如，Hopper 的 TMA（张量内存加速器）可批量异步传输数据，配合 wgmma 实现 “计算 - 数据加载” 流水线，使寄存器资源不再因硬件互锁而阻塞。

Blackwell 架构将 MMA 异步性推向极致，第五代张量核心的 tcgen05.mma 指令具备单线程语义，无需 warpgroup 协作即可发起 MMA 操作，其 SASS 指令（如 UTCHMMA、UTCQMMA）支持显式异步数据传输（tcgen05.ld/tcgen05.st）和 mbarrier-based 完成机制。特别地，Blackwell 通过张量内存（TMEM）与共享内存的协同，使 MMA 操作数直接驻留于离计算单元更近的存储层级，配合 CTA 对机制实现跨 SM 数据共享，进一步降低数据移动延迟。这种全异步执行模式彻底解决了 Ampere 时代 “LDSM 指令 - MMA 执行” 的流水线气泡问题，通过软件流水线实现计算与数据操作的完全重叠，最大化张量核心利用率。

从 Volta 到 Blackwell，MMA 指令异步性的演进本质是对阿姆达尔定律的突破 —— 通过重叠非计算操作（如数据加载）与 MMA 计算，将串行瓶颈转化为并行处理。Ampere 的异步数据复制是起点，Hopper 的 warpgroup 级异步 MMA 是关键转折，而 Blackwell 的单线程异步 MMA 与专用内存架构则实现了计算资源的极致释放，使张量核心在处理大规模矩阵运算时不再受数据移动的性能制约。

数据类型精度演进
--------

在 NVIDIA 张量核心的演进过程中，数据类型精度的降低是贯穿各代架构的重要趋势，这一变化紧密贴合深度学习工作负载对低精度计算的适应性，同时兼顾功耗、芯片面积与计算吞吐量的优化。

Volta 架构作为张量核心的起点，仅支持 FP16 半精度输入与 FP32 单精度累加，不涉及 FP64 双精度或整数类型。这一设计源于早期深度学习训练对混合精度计算的需求，通过 FP16 减少计算量，FP32 累加保证精度。Turing 架构在此基础上新增 INT8 和 INT4 整数精度支持，首次将低精度整数计算引入张量核心，为推理场景的量化优化提供硬件基础，同时延续 FP16/FP32 混合精度模式。

Ampere 架构进一步拓展数据类型范围，引入 BF16（脑浮点格式），其 8 位指数与 7 位尾数的设计，在保持与 FP32 相同动态范围的同时，将存储成本减半，成为 AI 训练的新基准。此外，Ampere 持续支持 INT8/INT4 及 FP16，并首次加入 FP64 支持（尽管优先级较低），以兼容部分科学计算需求。

Hopper 架构标志着低精度浮点类型的重大突破，首次引入 FP8 格式（E4M3 和 E5M2），通过 4 位指数与 3 位或 2 位尾数实现更低精度计算，搭配 22 位固定点累加路径，在效率与精度间取得平衡。但值得注意的是，Hopper 弃用了 INT4 类型 —— 尽管 Turing 已支持 INT4，但因低精度整数在 LLM 推理中的普及滞后，NVIDIA 选择在 Hopper 的 wgmma 指令中不再支持。

Blackwell 架构将精度降低推向极致，新增 MXFP 系列微缩放浮点格式（MXFP8、MXFP6、MXFP4），并推出自研的 NVFP4 格式。NVFP4 通过更小的块尺寸与两级量化方法，精度优于 MXFP4，成为 Blackwell 在超低位精度计算中的核心技术。此外，Blackwell 虽保留 FP8/BF16/FP16 支持，但大幅削减 FP64 吞吐量，甚至在 Blackwell Ultra 版本中进一步降低 INT8 计算能力，凸显其对低精度浮点类型的绝对优先级。

从 Volta 到 Blackwell，数据类型精度的演进本质是 NVIDIA 在硅面积与功耗预算下的战略选择：低精度类型不仅能提升计算吞吐量（如 Blackwell 的 FP4 计算能力达 32768 FLOP / 周期 / SM），还能减少内存占用与带宽需求，完美适配 AI 模型参数量爆炸式增长的趋势。尽管低精度可能牺牲部分精度，但深度学习工作负载（尤其是推理）对精度的容忍度，使得这一演进成为推动 AI 算力进步的关键路径。

编程模型演进
------

在 NVIDIA 张量核心的发展历程中，编程模型的演进始终围绕强缩放优化与异步执行机制展开，从传统高占用率模式逐步转向单 CTA 精调，并通过硬件创新推动编程接口的显式异步化。

早期 CUDA 编程模型遵循高线程占用率原则，通过将多个 CTA（协作线程数组）分配至单个 SM（流式多处理器），利用线程上下文切换隐藏内存访问延迟，类似 CPU 的超线程技术。这种模式下，PTX 指令集通过 warp 调度器并发执行多个线程束，以维持高活跃线程数来保证性能。然而，当张量核心聚焦矩阵乘法优化时，NVIDIA 转向单 CTA 占用模式 —— 即每个 SM 仅分配一个 CTA，专门负责一个输出矩阵块的计算。这种转变源于强缩放策略：高占用率模式下性能提升依赖问题规模扩大（弱缩放），而单 CTA 模式通过精调单个 CTA 的计算效率，实现全问题规模的性能优化（强缩放），例如 Ampere 架构中 32 线程 warp 级 MMA 操作即需单 CTA 独占 SM 资源以发挥最大效能。

异步执行机制的引入是编程模型的另一重大突破。Ampere 架构首次推出异步数据复制指令（如 cp.async），允许线程直接将数据从全局内存加载至共享内存，无需经过寄存器中转，编程模型中需通过 async-group 和 mbarrier () 实现同步。这一特性使数据加载与 MMA 计算重叠，打破了 Volta 时代 “加载 - 计算” 的串行瓶颈。Hopper 架构进一步深化异步能力，新增线程块集群（Thread Block Cluster），将多个 SM 分组为 GPC（图形处理集群），通过协作组 API（Cooperative Group API）暴露硬件执行单元，允许 CTA 间通过分布式共享内存（DSMEM）低延迟通信。同时，张量内存加速器（TMA）支持批量异步数据传输，单线程可发起跨 SM 的数据多播，编程时需利用 transaction barrier 管理异步操作完成顺序，例如 wgmma 异步 MMA 指令通过 commit/fence 机制确保计算与加载的一致性。

![image-20250623230345491](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e984bzZPhLl9QZsrEaLHYQGTzbzl0nIR6uWRUwGO4dfuB1tGiaw3A8hgMF47gPicjQPlDn12RIsTJYQ/640?wx_fmt=png&from=appmsg)

image-20250623230345491

Blackwell 架构将异步执行推向全栈支持，第五代张量核心的 tcgen05.mma 指令具备单线程语义，无需 warp 协作即可发起 MMA 操作，配套的 tcgen05.ld/tcgen05.st 指令显式控制张量内存（TMEM）的异步读写，并通过 mbarrier-based 完成机制实现细粒度同步。编程模型中，CTA 对（CTA Pair）机制允许两个 CTA 共享操作数，程序员需显式管理 TMEM 的分配与数据搬运，例如 MMA.2SM 模式下需协调两个 SM 的 CTA 加载不同矩阵块。此外，Blackwell 的异步执行与软件流水线深度结合，如 CUTLASS 库中通过多阶段流水线重叠全局内存加载、共享内存搬运和 MMA 计算，利用 tcgen05.commit 指令标记异步操作完成，最大化硬件利用率。

从 Volta 到 Blackwell，编程模型的演进本质是硬件架构与算法需求的协同适配：强缩放驱动单 CTA 精调，异步执行破解数据移动瓶颈，而线程层次结构的细化（如 Hopper 的 Cluster、Blackwell 的 CTA Pair）则让程序员能更精准地控制数据 locality。这一系列变化要求开发者从 “线程并行” 思维转向 “计算 - 存储协同优化”，通过显式异步接口和层次化内存管理，释放张量核心的极致性能。