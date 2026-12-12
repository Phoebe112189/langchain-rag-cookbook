---
eid: a0ecceccf485
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZRHTyfclx8VY1FGPich3icjmCdFWwibPglS1GU2xxB8DUWGtwN4ZkSR26My5Zggf9I71yKBHEs2D2Q/0?wx_fmt=jpeg)

为什么翻译“CUDA”无法释放AMD的真正潜力
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![Red titan labeled “Paiton” tears out a “CUDA Compatibility Layer” box, clearing cables toward bright AMD GPU racks in a rainy data-center.](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZRHTyfclx8VY1FGPich3icjF7EIVBdia3EicrccYK4HdsWiavD5yImhXAFdWgxb8eaWib7Z6AiaiaNHibhiaQ/640?wx_fmt=other&from=appmsg)

每隔几年，就会出现一种新的解决方案，承诺实现同样的目标：

*   保留您的**CUDA**代码库
*   目标平台为**AMD**（以及其他加速器）
*   无需重写源代码
*   无髋关节置换术
*   “原生性能”
    
      
    

理论上，这听起来很完美。只需将现有的 CUDA 应用程序替换掉工具链，就实现了“可移植性”。

公平地说：如果你正在运行研究代码或试图让内部工具在非 NVIDIA 机器上编译，这绝对会很有用。

但如果你关心的是**AMD平台的实际性能**，比如：

*   降低延迟
*   赢得基准测试，
*   榨干 MI\*\*\* 级加速器的每一 TFLOPS 性能，
*   而且不会因为一次糟糕的尝试就让人们“回到英伟达”， 

那么，采用通用的 CUDA 兼容层就是一种错误的长期策略。

并非因为这些工具链背后的工程师不够聪明（他们很聪明），而是因为**CUDA 优先编译总是无法跟上**AMD 通过 ROCm、HIP 和厂商优化的库原生公开的功能。

  

### **为什么这种方法如此吸引人**

这些推介极具吸引力：

“使用 CUDA 开发一次应用程序，即可将其部署到各种 GPU 平台上。”

具体来说，这些工具链通常会执行以下操作：

*   提供一个**与 nvcc****兼容的编译器**，该编译器可以接受现有的 CUDA 代码，有时还包括内联 PTX。
*   通过 LLVM 后端而非 NVIDIA 驱动程序来驱动 AMD GPU。
*   在 AMD 的 ROCm 堆栈之上实现 CUDA 运行时、驱动程序和数学 API。
*   将 CUDA-X API（例如 cuBLAS/cuSOLVER）映射到 rocBLAS/rocSOLVER 及其相关库的包装库。
*   维护验证集，展示知名的 CUDA 项目在 AMD 硬件上编译和运行的情况。
    
      
    

从开发者的角度来看，这感觉很神奇：

\# 在 NVIDIA 上

    nvcc my_app.cu -o my_app_nvidia

\# 在“其他任何”上

    nvcc my_app.cu -o my_app_other_gpu

对于使用**大量 CUDA 的传统 HPC 系统**来说，重写 HIP/SYCL/ROCm 将会非常痛苦，因此这确实是一个不错的选择。

但这种使用场景与以下情况截然不同：  

> “我们希望在 AMD 平台上实现最先进的 LLM 推理和训练性能，达到或超过 NVIDIA 的水平。“

**这根本**不是同一个问题。

### 

### **CUDA语义≠AMD语义**

CUDA 的设计基于 NVIDIA 的硬件模型（线程束、内存层次结构、内部函数、PTX、CUDA-X 库）。NVIDIA**的线程束大小为 32 个线程**。

AMD 的情况有所不同：**在 CDNA/GCN（Instinct 系列）架构中，wavefront 为 64 个工作项**。AMD ROCm 文档指出， RDNA（消费级）引入了原生**wave32**模式，但 CDNA（数据中心级）仍然采用 wave64 模式。（维基百科）

如果AMD从一开始就决定采用**“** CUDA原生硬件**”策略，**情况将会截然不同。但事实并非如此，AMD选择了自己的架构、软件栈和优化路径。

现代 AMD 指南明确提到了**MI\*\*\* 特有的优化**：内核形状、内存分块、GEMM 调优以及与 CDNA 优势相一致的精度选择。

如果将 CUDA 作为“真理之源”，那么你实际上是在要求转换层执行以下操作：

1.  解析 CUDA（通常包括内联 PTX）。
2.  将其转换为类似 LLVM 的 IR。
3.  将其映射到 AMD 的 ISA 和 ROCm 堆栈。
4.  以某种方式生成能够与专为 ROCm 设计的**AMD**内核和库竞争的代码。
    
      
    

这标准非常高。

  

### **具体示例 1，32 VS 64 warps/wavefronts**

*   **NVIDIA：** warp = 32 个线程。
*   **AMD CDNA/GCN：**波前 = 64 个工作项。
    
      
    

如果内核的控制流、同步或内存合并机制是针对**warp32 架构**隐式优化的，那么在**wave64 架构**上直接运行它可能会导致通道阻塞，或者迫使编译器/运行时添加掩码/混洗操作，从而降低有效吞吐量。换句话说，即使不考虑缓存行为或矩阵运算的使用，**仅仅由于执行宽度不匹配，同一个内核的性能也可能比 warp32 低约 2 倍**。AMD 的开发者资料强调了 wave64 与 wave32 在资源/占用特性上的差异。gpuopen.com

#### **表现并非“编译完成”**

从理论上讲，这些工具链通常会这样描述：

*   “预先编译，而非模拟。”
*   “与原生路径相比，没有固有的额外开销。”
    
      
    

对于某些类型的应用（没有成熟的 ROCm 端口的经典 CUDA 调优 HPC），这可能是相当正确的。

但对于 AMD 平台上的现代人工智能而言，性能不仅仅取决于_“_ CUDA 语法编译”：

*   专为 AMD 的 Wavefront、缓存和内存系统设计的**融合内核。**
*   使用 AMD 的库路径和 MFMA 形状，在 BF16/FP16/FP8 上**进行 GEMM 调优。**
*   **FP8 启用**：将权重/激活量化为 AMD 的 FP8 (E4M3/E5M2)、FP8 KV 缓存、缩放策略和打包，并在 vLLM 等框架中连接起来。
*   针对 MI\*\*\* 类拓扑和 ROCm 集合调整**的张量并行和通信。**
    
      
    

这些都是AMD优先的工程设计选择。笼统的“CUDA前端→AMD后端”并不能凭空捏造出来。

  

### **具体例子二：FP8 并非即插即用。**

在 AMD **CDNA3**（MI300 系列）上，FP8 使用**E4M3/E5M2**格式以及相关的缩放/打包。AMD ROCm 文档指出，要在 FP8 下高效运行 LLM，不能仅仅“编译”CUDA。通常需要**预处理或量化权重**，并通过 AMD 兼容流程启用 FP8 KV 缓存/激活。例如，**Quark**量化教程和**vLLM** FP8 指南会提供明确的步骤和配置，以实现快速路径。VLLM文档和 AMD ROCm 文档（rocm.blogs.amd.com）也提供了相关信息。

如果转换堆栈必须**模拟**缺失的 FP8 行为或回退到非最优的打包/缩放，“可移植”路径很快就会变得比 AMD 原生 FP8 启用**慢得多。**

### **我们的方法（Paiton）**

正因如此，Eliovp 对**Paiton**采取了截然相反的做法。

Paiton 最初是为 AMD 平台开发的，现在仍然是，它并非 CUDA 转换器的副产品。我们：

*   直接参与 ROCm/HIP 的工作，
*   与 vLLM/SGLang 集成而不是替换它们，
*   为MI\*\*\*级硬件编写和调**优自定义内核，**
*   熔断操作、调整GEMM、优化**FP8**数据路径
*   针对 AMD 互连和拓扑结构优化**张量并行性**和通信。
    
      
    

在我们的公开测试中，MI300X + Paiton 在实际 LLM 推理中胜过新一代 NVIDIA 配置，同时还能保留您现有的引擎栈。关键在于：兼容层试图让 AMD 表现得像“CUDA 兼容硬件”；而**Paiton 则充分发挥了 AMD 的实际性能**，并挖掘出更多潜力。

能否让转换堆栈在 FP8、MoE、TP 和真实流量上都达到同样的性能？只有通过在转换器_内部持续不断地重新实现相同的 AMD 特定功能才能做到。_

### **生态系统风险：糟糕的第一印象**

典型模式：

1.  拥有 CUDA 代码库的团队尝试使用一款适用于 AMD 的“即插即用”工具。
2.  运行 LLM/视觉工作负载；与 NVIDIA 基准相比，性能指标**欠佳**。
3.  内部结论：“我们试用了AMD处理器，它的速度更慢。”
    
      
    

他们很少检查：

*   该层使用了AMD FP8快速路径或适当的量化，
*   ROCm优先的内核会表现更好。
*   框架指南建议使用不同的 AMD 特定标志。
    
      
    

他们看到的只是仪表盘。结果就是：**“证明”AMD 更慢**，即使基于 AMD 的处理器配置显示的结果恰恰相反。

  

### **维护跑步机**

为了跟上 AMD 原生工具的步伐，“CUDA 无处不在”层必须不断地：

*   跟踪 ROCm 版本发布（新的 FP8 路径、GEMM 提升、库升级），AMD ROCm 文档+1
*   关注新款 Instinct GPU 及其调校旋钮，AMD ROCm 文档+1
*   镜像技术已应用于 AMD 的 vLLM（FP8 键值缓存、注意力后端等），VLLM 文档+1
*   并保持与不断发展的 CUDA 语义的兼容性。
    
      
    

这是一个高强度、被动的策略，与 AMD 及其合作伙伴率先推出优化方案的策略相去甚远。

  

### **这些工具的****_适用_****场景（以及对消费级GPU的简要说明）**

*   大型遗留 CUDA/HPC 代码库，需要快速“运行！”。
*   在规划合适的 ROCm/HIP 路径时进行功能验证。
*   **消费级/游戏级GPU：** RDNA架构引入了**原生wave32**，与CUDA的warp宽度保持一致。对于桌面用户而言，由于ROCm设置可能较为复杂或受到官方限制，这些层可以作为实用的实验桥梁。
    
      
    

这是一个合理的入门途径。但这并**不能**充分展现AMD Instinct硬件在LLM平台上的真正实力。

  

### **结论**

我们并不是说“永远不要使用 CUDA on AMD 编译器或 CUDA 到 HIP 的转换器”。  

我们只是说**不要**以此来评判 AMD。

如果你想了解 AMD GPU 在人工智能领域究竟能发挥怎样的作用：

*   使用AMD优先的内核和库，
*   运行 ROCm 原生调优，
*   为 AMD FP8 和注意力后端配置框架，
*   选择适合 MI\*\*\* 类拓扑结构的并行策略，
*   与那些从设计上就针对 AMD 进行优化，而不是通过移植来优化的团队合作。
*   或者直接使用 Paiton，它已经包含了所有必要的优化。
    
      
    

否则，你就等于增加了兼容性成本，却把责任推卸给硬件。AMD并没有选择成为CUDA的克隆者，这无可厚非。  

把它当作一个拥有自身优势的**独立平台**来对待，它会给你带来惊喜。这就是**Paiton**背后的理念，也是我们不断超越预期，以AMD为先导的工程设计理念的原因。

eliovp.com