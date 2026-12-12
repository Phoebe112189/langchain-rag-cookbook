---
eid: 839b6020113f
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- core:DGX
- storage:HBM
- storage:HBM3
- fsd:FSD
- asic:TPU
- asic:TPUv4
- asic:TPUv5
- asic:TPUv6
- asic:Trillium
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCnyUzuFJFQlLH0MqvVOKn0ibVpu5jEiaWKeNpCUkwSDy91JZfXTOjqhsg/0?wx_fmt=jpeg)

TPU 深度解析
========

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我最近一直在研究 TPU，很高兴看到它们的设计理念与 GPU 有如此大的差异。

TPU 的主要优势在于其可扩展性。这是通过硬件（例如能效和模块化）和软件（例如 XLA 编译器）的协同设计实现的。

  

背景
--

简单介绍一下 TPU，Google 的 ASIC 专注于两个因素：极端的 matmul 吞吐量 + 能源效率。

它们的起源可以追溯到 2006 年的谷歌，当时他们首次评估应该采用 GPU、FPGA 还是定制 ASIC。当时只有少数应用需要专用硬件，他们认为可以通过从大型数据中心引入多余的 CPU 计算能力来满足这些需求。但这种情况在 2013 年发生了改变，当时谷歌的语音搜索功能基于神经网络运行，内部预测认为，如果该功能迅速发展，他们将需要更多的计算能力。

如今，TPU 已为 Google 的大多数 AI 服务提供支持。这当然包括 Gemini 或 Veo 的训练和推理，以及部署它们的推荐模型 (DLRM)。

让我们深入了解一下 TPU 的内部结构。

  

TPU单芯片级
=======

我将把图表重点放在 TPUv4 上，但这种布局或多或少适用于最新一代 TPU（例如 TPUv6p“Trillium”；TPUv7“Ironwood 的详细信息截至 2025 年 6 月尚未发布）。

以下是单个 TPUv4 芯片的布局：  

![芯片图](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCMgmicfE0AIaXwCRufX0efKxqrVGnS02Jzn3noB1ibYKyVs1rTwhX6feA/640?wx_fmt=png&from=appmsg)

TPU单芯片+TensorCore

  

每个芯片中都有两个 TPU TensorCore，负责我们的计算。（注意：推理专用 TPU 只有一个 TensorCore）。两个 TensorCore 共享内存单元：CMEM (128MiB) 和 HBM (32GiB)。

每个 TensorCore 内都有计算单元和较小的内存缓冲区：

###   

### 1.矩阵乘法单元（MXU）

     \- 这是 TensorCore 的关键组件，是一个 128x128 的脉动阵列。

*        - 我们将在下面介绍脉动阵列。

###   

### 2.矢量单元（VPU）

###          - 一般元素运算（例如 ReLU、逐点加/乘、缩减）

### 3.矢量内存（VMEM；32MiB）

###         \- 内存缓冲区。在 TensorCore 进行任何计算之前，HBM 中的数据会被复制到 VMEM 中。

### 4.标量单元+标量内存（SMEM；10MiB）

*        - 告诉 VPU 和 MXU 要做什么。
*        - 管理控制流、标量运算和内存地址生成。
    

如果您之前使用过 NVIDIA GPU，那么以下一些初步观察可能会让您感到困惑：

1.  TPU 上的片上内存单元（CMEM、VMEM、SMEM）比 GPU 上的 L1、L2 缓存大得多。
2.  TPU 上的 HBM 也比 GPU 上的 HBM 小得多。
3.  负责计算的“核心”似乎少了很多。

  

这与 GPU 完全相反，GPU 具有较小的 L1、L2 缓存（H100 分别为 256KB 和 50MB）、较大的 HBM（H100 为 80GB）和数万个核心。

在进一步讨论之前，我们先来回顾一下，TPU 和 GPU 一样，拥有极高的吞吐量。TPU v5p 每芯片可实现每秒 500 TFLOP，如果将 8960 颗芯片整合在一起，则可实现约每秒 4.45 ExaFLOP。据称，最新的“Ironwood”TPUv7 每颗芯片（9216 颗芯片）的吞吐量最高可达每秒 42.5 ExaFLOPS。

要了解 TPU 如何实现这一点，我们需要了解其设计理念。

  

TPU设计理念
=======

TPU 凭借两大支柱和一个关键假设实现了惊人的吞吐量和能效：脉动阵列 + 流水线、提前 (AoT) 编译，以及大多数运算能够以良好映射到脉动阵列的方式表达的假设。幸运的是，在现代深度学习时代，矩阵乘法 (matmul) 占据了计算的绝大部分，而这些运算非常适合脉动阵列。

  

TPU 设计选择 #1：脉动阵列 + 流水线
----------------------

### 问：什么是脉动阵列？

脉动阵列是一种硬件设计架构，由互连的处理单元（PE）网格组成。每个 PE 执行少量计算（例如乘法和累加），并将结果传递给相邻的 PE。

![脉动阵列图](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUC7GWrmKxF1E1T6aaeks0Zk9tJh8pNutpKhsAelYmoJzVsaGY7N4fIIA/640?wx_fmt=png&from=appmsg)

  

这种设计的好处是，一旦数据传入脉动阵列，就无需额外的控制逻辑来决定如何处理数据。此外，当脉动阵列足够大时，除了输入和输出之外，无需进行任何内存读写操作。

由于其严格的组织，脉动阵列只能处理具有固定数据流模式的操作，但幸运的是，矩阵乘法和卷积非常适合这种情况。

此外，流水线技术显然有机会将计算与数据传输重叠。下图展示了 TPU 上的流水线逐点操作。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCxicCaSvjwMTYicc10HDapU3k64ngfOticxgAlQic3sialpnX3yoZVDKRJkg/640?wx_fmt=png&from=appmsg)

流水线逐点操作（摘自“如何扩展你的模型”）

  
  

### 脉动阵列的缺点——稀疏性

可以看出脉动阵列特别适合密集矩阵（即几乎每个周期每个PE都处于活动状态）。然而，缺点是，对于相同大小的稀疏矩阵，性能没有任何提升：即使对于零值元素，PE仍然在工作，也必须执行相同数量的周期。

如果深度学习社区青睐更加不规则的稀疏性（例如 MoE），那么处理脉动阵列的这种系统性限制将变得更加重要。

  
  

TPU 设计选择 #2：提前 (AoT) 编译 + 减少对缓存的依赖
----------------------------------

本节解答了 TPU 如何通过避免缓存来实现高能效TPU + XLA 编译器的硬件-软件协同设计。

首先，回想一下，传统的缓存旨在处理不可预测的内存访问模式。一个应用程序的内存访问模式可能与其他应用程序的内存访问模式截然不同。本质上，缓存使硬件更加灵活，能够适应各种应用程序。这也是 GPU 非常灵活（注意：与 TPU 相比）的一个重要原因。

然而，缓存访问（以及一般的内存访问）会消耗大量的能量。以下是对芯片（45nm，0.9V；\[18\]）上操作能耗的粗略估算。这里的关键点在于，内存访问和控制消耗了大部分能量，而运算消耗的能量则要少得多。

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCv83mK5YKwIw0LDDFwmkaHCIb0m8CiaibDwU7ECjTApoQQadcsjASBT9Q/640?wx_fmt=png&from=appmsg)

  

但是，如果您的应用程序非常具体，并且其计算/内存访问模式高度可预测，该怎么办？

举一个极端的例子，如果我们的编译器可以提前找出所有需要的内存访问，那么我们的硬件就可以只使用暂存器作为缓冲区，而不需要缓存。

这正是 TPU 理念的目标，也是 TPU 与 XLA 编译器协同设计以实现这一目标的原因。XLA 编译器通过提前分析计算图来生成优化的程序。

  

### 问：但是 JAX 也能与 TPU 很好地配合使用，但是它们使用`@jit`？

TPU 上的 JAX+XLA 处于 JIT 和 AOT 的混合空间，因此容易造成混淆。当我们首次在 JAX 中调用一个已编译的函数时，JAX 会跟踪它并创建一个静态计算图。该计算图会被传递给 XLA 编译器，在那里被转换为适用于 TPU 的完全静态二进制文件。在最后的转换阶段，会进行针对 TPU 的优化（例如，最小化内存访问），以使流程适应 TPU。

但需要注意的是：如果使用不同的输入形状运行已编译的函数，则必须重新编译和缓存。这就是为什么 JAX 无法很好地处理动态填充或长度取决于输入的 for 循环层。

当然，这种方法听起来不错，但也存在一些不方便的缺点。它缺乏灵活性，而且严重依赖编译器，这是一把双刃剑。

但为什么谷歌仍然追求这种设计理念呢？

  

### TPU 和能源效率 (TPUv4)

之前的能耗图表并不准确，因此这里展示的是 TPUv4 的能耗明细。请注意，TPUv4 采用 7nm 工艺，45nm 工艺仅用于比较（\[3\]和\[16\]）。

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCEkzbU0jFOibHlIX1PqXnOgmpFuTaG0ianNnhPpYOSJrIQraWu63qdkHw/640?wx_fmt=png&from=appmsg)

每次操作能耗（TPUv4，7 纳米）

![第二幅图的描述](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCglXCXXz9uSFeW9Zewek35mVDpicwQEI4hZTxcrzIuo1VkHJ30QWlubQ/640?wx_fmt=png&from=appmsg)

  

条形图以可视化的方式展示了数值，但需要注意的是，现代芯片使用的是 HBM3，其功耗比此处显示的 DDR3/4 DRAM 低得多。尽管如此，这也表明内存操作的功耗要高出几个数量级。

这是与现代缩放定律：我们非常乐意增加 FLOPS 来换取减少的内存操作。因此，减少内存操作具有双倍的优化优势，因为它们不仅可以使程序运行速度更快，而且消耗的能量也更少。

  

TPU 多芯片级
========

让我们进一步了解一下 TPU 在多芯片设置下是如何工作的。

  

托盘级（又称“板”；4 个芯片）
----------------

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCRdhl895BeTxWlQ5KIXQ0Zkn6cicLyWq41YicZSAebHc7N7wRdW1bXZPg/640?wx_fmt=png&from=appmsg)

  

单个 TPU 托盘包含 4 个 TPU 芯片或 8 个 TensorCores（简称“核心”）。每个托盘都有自己的 CPU 主机（注：对于推理 TPU，由于每个芯片只有 1 个核心，因此一个主机可以访问 2 个托盘）。

Host⇔Chip连接是PCIe，而Chip⇔Chip连接是Inter-Core Interconnect（ICI），具有更高的带宽。

但 ICI 连接可以延伸到多个托盘。为此，我们需要将其提升到机架级别。

  

机架级（4x4x4 芯片）
-------------

TPU 特别令人兴奋的部分在于其可扩展性，我们从 Rack 级别开始看到这一点。

一个 TPU 机架由 64 个 TPU 组成，这些 TPU 连接在一个 4x4x4 的 3D 环面上。如果您看过 Google 的 TPU 宣传材料（如下所示），这是一张包含 8 个 TPU 机架的图片。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCk7yjGwl4j9ALbgpY5ca8RL2HfSzyX3RE1mqheRFdlXT6lZeXv6WO1A/640?wx_fmt=png&from=appmsg)

8 个 TPU 机架 (TPUv4)

  

但在深入研究机架之前，我们需要澄清一些令人困惑的术语：机架、Pod 和切片。

  

### 问：“TPU 机架”与“TPU 吊舱”和“TPU 切片”之间有什么区别？

不同的 Google 来源对它们的使用略有不同，有时会互换使用“TPU Pod”和“TPU Slice”。但在本文中，我们将遵循 Google TPU 论文和 GCP TPU 文档（\[3\]、\[7\]、\[9\]）中使用的定义。

1.  TPU 机架：
    
      
    包含 64 个芯片的物理单元。也称为“立方体”。
    
2.  TPU Pod：
    
      
    \- 可通过 ICI 和光纤连接的最大 TPU 单元。-  
    也称为“超级 Pod”或“完整 Pod”。例如，TPUv4 的 TPU Pod 由 4096 个芯片或 64 个 TPU 机架组成。
    
3.  TPU 切片：
    
      
    \- 介于 4 个芯片和 Superpod 尺寸之间的任何 TPU 配置。
    

主要区别在于 TPU Rack 和 TPU Pod 是物理计量单位，而 TPU Slice 是抽象计量单位。当然，设置 TPU 切片具有重要的物理属性，但现在让我们先将其抽象化。

目前，我们将使用物理测量单位：TPU 机架和 TPU Pod。这是因为了解 TPU 系统的物理连接方式，有助于我们更好地理解 TPU 的设计理念。

  

现在回到 TPU 机架（适用于 TPUv4）：

单个 TPU 机架由 64 个芯片组成，这些芯片通过 ICI 和光路交换 (OCS) 连接在一起。本质上，我们将多个托盘连接在一起，模拟一个由 64 个芯片组成的系统。将更小的部件组合在一起构成超级计算机这一主题在之后会继续出现。

下面是单个 TPUv4 机架的示意图。它是一个 4x4x4 的 3D 环面，其中每个节点都是一个芯片，蓝色箭头表示 ICI，面上的线表示 OCS（重绘自\[7\]）。

  

![简单的线程层次结构](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCEBC4iciaoJdaBMUSxVnIicbtOp12xlVZIj1fia5yWrrN1p7bctjkGMDibLw/640?wx_fmt=png&from=appmsg)

带 OCS 的单 TPU 机架

  

然而，这张图引出了几个问题。_为什么 OCS 只用于面部？_换句话说，_使用 OCS 有什么好处？_它有三大好处，后面我们会介绍另外两个。

  

### OCS 的优势 #1：环绕式

通过环绕方式加快节点间的通信速度

OCS 还可充当给定 TPU 配置的环绕。由于每个轴都变成了一个环（一维环面），因此可以将两个节点之间最坏情况下的跳数从每个轴的 N-1 跳减少到 (N-1)/2。

随着我们进一步扩大规模，这种效果变得更加重要，因为减少芯片间的通信延迟对于高并行化至关重要。

  

### 补充：并非所有 TPU 都具有 3D 环面拓扑结构

注意：老款 TPU（例如 TPUv2、v3）和推理 TPU（例如 TPUv5e、TPUv6e）采用的是二维环面拓扑，而不是像下图所示的三维环面。然而，TPUv7 “Ironwood” 似乎采用的是三维环面，尽管它被宣传为推理芯片（注：我只是根据他们的宣传材料推测）。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCT0iaZ9FppaAp5WJnpKmc9A9YcFUiaF1dRW34xvStEyVibKbEYznzwkgkA/640?wx_fmt=png&from=appmsg)

二维环面拓扑

  
  

全 Pod 级别（又名“Superpod”；TPUv4 有 4096 个芯片）
---------------------------------------

就像我们将多个芯片连接在一起制成 TPU 机架一样，我们可以连接多个机架来制成一个大型 Superpod。

Superpod 也指 TPU 能够达到的最大互连芯片配置（仅使用 ICI 和 OCS）。接下来是多 pod 级别，但这需要经过较慢的互连，我们将在之后介绍。

这取决于不同版本，但对于 TPUv4 来说，是 4096 个芯片（即 64 个 4x4x4 芯片机架）。对于最新的 TPUv7“Ironwood”，是 9216 个芯片。

下图显示了 TPUv4 的一个 Superpod。

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCiaQltrNhGcGUq4AVd7lmHz0ia6GGVX2o61icnGZISo2ibwxpIaicFA1ZAag/640?wx_fmt=png&from=appmsg)

适用于 TPUv4 的 Superpod（64 个机架）

  

请注意，每个立方体（即 TPU 机架）是如何通过 OCS 相互连接的。这也使我们能够在一个 Pod 中获取 TPU 切片。

  

### 带 OCS 的 TPU 切片

我们可以请求 Pod 中的 TPU 子集，这些子集就是 TPU 切片。即使您需要 N 个芯片，也有多种拓扑可供选择。

例如，假设你总共需要 512 个芯片。你可以选择立方体（8x8x8）、雪茄形（4x4x32）或矩形（4x8x16）。选择切片的拓扑结构本身就是一个超参数。

您选择的拓扑结构将影响节点之间的通信带宽。这直接影响不同并行方法的性能。

例如，立方体（例如 8x8x8）更适合用于全对全通信（例如数据并行或张量并行），因为它拥有最高的二分带宽。然而，雪茄形状（例如 4x4x32）更适合流水线并行，因为它可以更快地与连续层通信（假设一个层可以容纳在 4x4 芯片的子切片中）。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCQBnhYVju7oDb3kqtGmlug3auSWkqsVxa2n7GeFoTVMwDTZ7RjKKVkw/640?wx_fmt=png&from=appmsg)

TPU 拓扑示例

  

当然，最优拓扑取决于模型，而找到最优拓扑本身也是一项工作。TPUv4 论文\[9\]也对此进行了测量，以展示拓扑变化如何加速吞吐量（注：我不确定第一行指的是哪种 LLM 架构，因为没有具体说明）。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUC4An4AibRzuSvGNvUiceiaazPlibltK53dTZhicqdlMds2s3tKStwtgPpT7A/640?wx_fmt=png&from=appmsg)

不同拓扑结构带来的吞吐量提升

  

我们介绍了 TPU 切片，但有一项重要特性有助于 TPU 实现较高的运行稳定性。

正是由于 OCS，这些切片不必位于连续的机架中。这是使用 OCS 的第二个好处，也可能是最大的好处，我们之前没有提到。

  

### OCS 的优势 #2：（可重构）非连续多节点切片

请注意，这与将多个节点硬连线在一起以模拟不连续的切片不同。由于 OCS 是交换机而非硬连线，因此跨节点的物理线路要少得多，从而允许更高的可扩展性（即更大的 TPU Pod 尺寸）。

这允许按规模灵活地配置节点。例如，假设我们想在一个 Pod 上运行三个作业。虽然简单的调度机制无法实现这一点，但 OCS 连接允许我们抽象出节点的位置，并将整个 Pod 视为一个“节点袋”（重绘自\[6\]）。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCmuZOKzrCWtrIMvSHXjpuITfJy6CPYlfUX1oicib5giaWicnDwN6oVWubVw/640?wx_fmt=png&from=appmsg)

单个作业可以将 Pod 中的 TPU 机架视为“节点包”

  

这提高了 Pod 的利用率，并且在节点发生故障时可能更容易维护。谷歌将其描述为_“死节点的爆炸半径很小”。_然而，我不确定当只需要关闭某些节点时，其液体冷却会受到何种影响。

最后，这种灵活的 OCS 还有一个有趣的扩展：我们还可以改变 TPU 切片的拓扑结构，例如从常规环面变为扭曲环面。

  

### OCS 的优势 #3：Twisted TPU 拓扑

我们之前了解了如何通过改变固定数量芯片的 (x,y,z) 尺寸来实现不同的 TPU 切片拓扑。但这次，我们将使用固定的 (x,y,z) 尺寸，但改变它们的连接方式来实现不同的拓扑。

一个显著的例子是从雪茄形状的规则圆环变成扭曲的雪茄圆环，如下所示。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCFO7WObK6ibnZjPHyY9yaHEOu2qh6R8qEKAvkRn85VzMJkxLibp3saHSA/640?wx_fmt=png&from=appmsg)

常规环面 vs 扭曲环面（来源：TPUv4 论文\[9\]）

  

扭曲环面结构允许芯片之间在扭曲的二维平面上实现更快的通信。这对于加速多对多通信尤其有用。

让我们深入一点，想象一个这会有所帮助的具体场景。

  

### 使用 Twisted Torus 加速训练

理论上，扭转环面将为张量并行 (TP) 带来最大益处，因为每层有多个全聚集和归约散射操作。由于每个训练步骤也有一个全归约操作，它也可能为数据并行 (DP) 带来一定益处，但频率会较低。

假设我们正在训练一个标准的仅解码器的 Transformer，并且希望采用大量并行来加速训练。下面我们将讨论两种场景。

  

#### 场景＃1：4x4x16拓扑（TP + PP；总共256个芯片）

我们的 z 轴将是流水线平行 (PP) 维度，二维 TP 维度将是 4x4。本质上，假设每层 k 位于 z=k 处，且每层被分片到 16 个芯片上。如果没有明确绘制，则假设采用标准 OCS 连接（即最近邻）。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCkGkH8CSs8tq6zap6JxIic18lwB5LYsQMiaRXdpQUIOgiaVzFB5kYNWvyQ/640?wx_fmt=png&from=appmsg)

4x4x16 拓扑，采用 TP + PP

  

我们将在每个 z=k 处扭转二维环面，这将加快每个 TP 层芯片之间的通信速度。由于 PP 维度主要依赖于点对点通信，因此无需沿 PP 维度进行扭转。

**注意：**实际上，当芯片数量大于 4x4 时，扭转环面会带来好处。我们使用 4x4 只是为了方便可视化。

  

#### 场景＃2：16x4x16拓扑（DP + TP + PP；总共1024个芯片）

作为扩展，我们将在之前的场景中添加 4 个 DP 维度。这意味着沿 x 轴有 4 个场景 1 的模型。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCOcVyId10NoBOL3167D5gn4GEk5Qh9EB0ia4bYj6xhia2yjaxiaMzysOicg/640?wx_fmt=png&from=appmsg)

16x4x16 拓扑，DP + TP + PP

  

注意，每个DP模型的每个TP维度上，环面的扭转都被限制（即，对于每个z=k，给定k=1…16，形成一个4x4的二维平面）。DP维度只有一个环绕，因此每一行都变成了一个大小为16的水平环。

你可能已经注意到，还有一个 8x8x16 的替代拓扑结构（即 2x2 DP 维度），但由于我们混合了 DP 和 TP 维度，这会变得更加复杂。具体来说，我们不清楚如何在 y 轴上构建 OCS 环绕，同时在每个 TP 维度上容纳扭曲环面。

  

多 Pod 级别（又名“多切片”；TPUv4 有 4096+ 个芯片）
-----------------------------------

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCgwgR6LJOfhGeXTn1RVwpbxX2mtOhxpsdGPIt95lUxDDDgdHcmt3ocQ/640?wx_fmt=png&from=appmsg)

  

TPU 层次结构的最后一级是多 Pod 级别。在这一级别，您可以将多个 Pod 视为一台大型机器。但是，Pod 之间的通信是通过数据中心网络 (DCN) 进行的，其带宽低于 ICI。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCfrnaYWTkOHibI6Zc8ufKGa0DibRlg5ibGVFAibbxWOMVxutiaIXXvzRurMQ/640?wx_fmt=png&from=appmsg)

两个 Pod 通过 DCN 连接\[1\]

  

展示如何配置多 Pod 训练的图表

PaLM 的训练过程如下。训练了超过 6144 个 TPUv4（2 个 Pod），耗时 56 天。下方可以看到 6 个 Pod 上的 TPU 任务分配情况：绿色表示 PaLM，红色表示无任务分配，其余表示其他任务。请注意，每个方块都是一个 4x4x4 的 TPU 立方体。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCZydGx6FNvQOIuqIicmOjnyrIDiaZAmIKnkLX2CaMAicMbvxqqKGqdp2ibA/640?wx_fmt=png&from=appmsg)

用于训练 PaLM 的 TPU Pod 利用率  

  

实现这一点本身就很困难，但更令人印象深刻的是它对开发者体验的关注。具体来说，它关注的是“我们如何尽可能地抽象模型扩展中的系统/硬件部分？”这个问题。

谷歌的解决方案是让 XLA 编译器负责协调大规模芯片之间的通信。借助研究人员提供的正确标志（例如 DP、FSDP、TP 的并行维度、切片数量等），XLA 编译器会根据当前的 TPU 拓扑插入正确的层级集合 (Xu 等人，2021：GSPMD \[2\] )。目标是以尽可能少的代码更改来实现大规模训练。

例如，下面是 Google 博客\[1\]中跨多个切片的 all-reduce 操作的细分。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCncXia6OW6GSAcEGiauPE8tEMs8uBbFss0nAb7ibeiakrVvc3ko6gpehu6Q/640?wx_fmt=png&from=appmsg)

XLA 减少跨 Pod 的 All-Reduce

  

这表明 XLA 编译器负责切片之间和切片内部的通信集合。

举个具体的例子，可以有如下所示的 TPU 拓扑结构来训练模型。激活通信通过 ICI 在一个切片内进行，而梯度通信将通过 DCN 跨切片进行（即跨 DCN DP dim）\[1\]。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCDLibus19CvQibhYEuNOibgeJwaoeF7yFD6BPOVWxyEicPxycKvBUNOYXoA/640?wx_fmt=png&from=appmsg)

  
  

将图表与现实生活结合起来
------------

我发现，当你有实际的硬件照片时，把图表放在正确的角度来看会很有帮助。以下是总结。

如果您看过 Google 的 TPU 宣传材料的图片，您可能见过下面这张图片。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCk7yjGwl4j9ALbgpY5ca8RL2HfSzyX3RE1mqheRFdlXT6lZeXv6WO1A/640?wx_fmt=png&from=appmsg)

8 个 TPU 机架 (TPUv4)

  

这是 8xTPU Pod，每个单元都是我们上面看到的 4x4x4 3D 圆环。Pod 中每排有 2 个托盘，这意味着每排有 8 个 TPU 芯片。

这是一个 TPUv4 托盘：

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCmicwAwdmQj36TPnMN2K5RvPico8aEAlnwQ163UTNQDcPtEiayUBqVJkSw/640?wx_fmt=png&from=appmsg)

  

请注意，该图简化为仅一个 PCIe 端口，但实际托盘上有 4 个 PCIe 端口（左侧）——每个 TPU 一个。

下面是一个芯片：

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUCfV5lU4kh5cQ5icqRYvQu7xbuNXzzYPia7icj1owJy5NOXnVgMyIdKypvA/640?wx_fmt=png&from=appmsg)

TPUv4 芯片，中央配备 ASIC + 4 个 HBM 堆栈

  

中心部分是 ASIC，周围的 4 个块是 HBM 堆栈。我们看到的是 TPU v4，它内部有 2 个 TensorCores，因此总共有 4 个 HBM 堆栈。

我找不到 TPUv4 的芯片布局图，所以这里提供了 TPUv4i 的布局图，它与 TPUv4i 类似，只是它只有 1 个 TensorCore，因为它是一个推理芯片\[3\]。

  

![TPU 数据移动可视化](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJ0Mf6icyQUhlVoTCqoYHFUC1BqKT8pvOsib0UEJHLWdYDyAhClycjnWMsYOHtCGXhKgrF4YbfWlC1w/640?wx_fmt=png&from=appmsg)

  

请注意 CMEM 在 TPUv4i 布局中占用了相当大的空间。

henryhmko.github.io