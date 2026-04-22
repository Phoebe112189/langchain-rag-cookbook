---
eid: 444ecb491d2d017bca75472849baf3b55f10d7a9
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
NVIDIA数据中心GPU规格：完整对比指南


数据中心4件套（存储、网络、SSD、服务器）全解系列PPT和PDF姊妹篇已全部发布。请通过“架构师技术全店资料打包汇总(全)”获取（之前购买过的读者，从打包链接或微店留言免费获取）。

——以下正文——

本文对英伟达数据中心GPU进行全面的技术概述和比较，包括CPU+GPU超级芯片（Grace+GPU）、传统加速卡以及先进的互连架构。我们涵盖所有主流产品——从Ampere（A100）和Hopper（H100/H200）加速器，到Ada Lovelace可视化GPU（L40、L40S）和专用变体（如RTX Pro卡和中国专用芯片如B40）。重点创新如多实例GPU（MIG）、NVLink/NVSwitch结构以及新的NVL72 72-GPU域。

例如，Microsoft 的 Azure GB300 NVL72 超级集群（4,608 块 Blackwell Ultra GPU）通过紧密耦合每机架 72 块 GPU 和每块 1.8 TB/s 链路，实现了 ~92.1 exaFLOPS 的推断。同样，NVIDIA报告称其L40S Ada GPU的FP32吞吐量是前一代A100的~5×)。分析包含了每块GPU的内存容量、带宽、FLOPS、TDP和网络数据，这些数据得到了NVIDIA文档和第三方测量的支持。市场与部署洞察（例如，2023年英伟达市场份额~98%和376万台出货量交织在一起。

1、NVIDIA 数据中心 GPU 架构演进

NVIDIA GPU经历了多次架构（Volta、Ampere、Hopper、Blackwell、Ada Lovelace）的演变，每一种架构都针对日益多样化的数据中心工作负载量身定制。我们简要概述主要里程碑：

*   **Volta（2018年）**推出了V100（特斯拉V100），配备第一代Tensor Cores（用于混合精度）和NVLink 2.0。它通过张量核（4× V100 对 V100）实现了 ~15 TFLOPS FP32（单精度）和 112 TFLOPS FP16。

*   Ampere（2020年）——英伟达第八代——推出了A100。A100 GPU 基于 Ampere GA100 芯片（~540 亿晶体管，7 nm 工艺），配备40 GB HBM2e 内存（带宽 1.555 TB/s )。关键新功能包括支持TF32、Tensor Core、BFLOAT16和稀疏性，以及MIG虚拟化。NVIDIA 自己的数据显示，A100 可以被划分为最多7 个 GPU 实例，以提升资源利用率。实际上，A100在SXM形式下约实现了312 TFLOPS（FP16矩阵）和19.5 TFLOPS（FP32 FMA）（大约3–4×V100）。它还提升了与NVLink 3.0的互连（每显卡600 GB/s）。Ampere 的变体包括 A800（中国为 80 GB GDDR6X，因出口规定）以及面向图形、虚拟化和推理工作负载的计算型显卡，如 A40、A10、A30、A16。


*   **Hopper（2022）**——NVIDIA第九代（代号“Blackwell”）——首次亮相于H100 Tensor Core显卡。H100基于Hopper架构（4纳米上800亿晶体管），使用_80 GB HBM3e_（3.35 TB/s）。它引入了适用于FP8/FP16混合精度的_变换器引擎_（进一步加速了大型语言模型的发展）以及新的DPX指令。官方规格显示，H100 SXM模块的_FP32输出功率为67 TFLOPS，FP16_为_1,979 TFLOPS。_

    _H100还将NVLink速度翻倍至__每GPU900 GB/s_（NVLink 4.0），并支持NVSwitch结构实现节点级互联。最近（2025年），NVIDIA 宣布了 _H200_ GPU（一项增量式 Hopper 升级），现配备 _141 GB HBM3e_ 和 ~4.89 TB/s 内存带宽，提供 ~241.3 TFLOPS FP16。H200的目标是超H100以实现极端AI/高性能计算，也可以链接多张H200卡。

*   **超级芯片（Grace）**——2022年至2025年，NVIDIA将其GPU与基于ARM的CPU结合，打造超级芯片。_GH200_（Grace + Hopper）和_GB300_（Grace + Blackwell）将96核Arm CPU与下一代GPU集成于单一封装（采用台积电5纳米制造）。例如，GB300“Grace Blackwell Ultra”在一块芯片上集成了72核Grace CPU和“Blackwell Ultra”GPU。其宣称峰值AI吞吐量为~20 PFLOPS，支持_784GB_统一LPDDR5X+HBM3E内存。这些超级芯片实现了CPU与GPU的一致性，主要针对大型AI模型和高性能计算工作负载。一个关键用例是NVIDIA的**OVX™**服务器和超级计算机，Grace+GPU节点通过NVLink和InfiniBand连接。

*   **Ada Lovelace（2023–）**——2023年，NVIDIA发布了_L40S_ GPU（代号NVL4“Ada Lovelace – 数据中心”），用于通用数据中心加速AI及实时图形。L40S使用Ada AD102 GPU（与消费级RTX 4090/Titan Ada同核），但配置为数据中心用途：拥有_18,176个CUDA核心、768个张量核心、142个RT核心和__48GB GDDR6带ECC_ (\[18\]) (\[3\]). 据英伟达称，L40S的吞吐量达到了A100的单精度（FP32）~5×（\[3\]），以及通过其RT核心实现的212 TFLOPs光线追踪性能（\[3\]). 它与类似显卡（L40 但不带 S）并列，为 3D 可视化、虚拟工作站和 AI 推理等工作负载提供 GPU 加速，补充了 Hopper GPU。


这一架构演进催生了针对数据中心细分市场量身定制的**广泛GPU“解决方案”**（加速卡和封装）。

2、NVIDIA 数据中心 GPU 规格详情

下表比较了所有当前NVIDIA数据中心GPU及Blackwell变体的关键规格，包括Ampere（A100/A800）、Blackwell（H100/H200）、Ada（L40S）及相关产品（如工作站GPU和中国专用芯片）。


3、NVIDIA 数据中心GPU的详细特性

内存与计算
-----

英伟达的数据中心GPU以拥有庞大的板载内存和高带宽而著称，支持大型模型和数据集。例如，**A100 80GB HBM2e** 版本提供 _1.555 TB/s_ 内存带宽，而**H100**（80GB HBM3e）则将其翻倍至~_3.355 TB/s。_最新的**H200**处理器运行141GB HBM3e，最高可达_~4.89 TB/s_ 。相比之下，像**L40S**这样以图形为主的显卡采用_GDDR6_，以牺牲部分吞吐量换取更低的成本;L40S拥有48GB核心，峰值带宽_为864 GB/s，_这些差异反映了权衡：GDDR6（在L40S/A40上）降低了功耗和成本，但与HBM阵列相比，推理吞吐量受限。

计算性能同样具有可扩展性。A100在SXM表单上提供约19.5 TFLOPS（64位）FP32（64位）原始计算（FP16时为312 TFLOPS）。相比之下，H100 SXM在_FP32达到67TFLOPS，FP16_达到_1979TFLOPS_——分别大3.4×和6×。H200 的张量吞吐量提升（241.3 TFLOPS FP16）进一步增强了其能力。NVIDIA还报告称，L40S ADA显卡的_FP32吞吐量是A100的近5×_，得益于大幅扩展的着色器和张量核心数（18,176个CUDA核心，而A100的6,912个）。表1总结了这些规格层面的对比。在实际作中，基准会确认这些差距;例如，ORI Labs指出，L40S在许多图形/AI推理测试中可以匹配甚至超过H100（鉴于其高着色器数量），尽管它缺少NVLink。

多GPU互连：NVLink、NVSwitch和NVL72
----------------------------

数据中心平台的一个关键组成部分是**GPU互连**。传统服务器架构支持 PCIe，但 NVIDIA 补充了 NVLink（GPU 到 GPU 连接）和 NVSwitch 以实现全网状结构。Ampere A100/Hopper H100时代采用NVLink 3/4：_每块H100 GPU在NVLink上双向传输可达900 GB/s_，允许在HGX基板上设置8个GPU组成一个大型GPU。

NVSwitch芯片随后将多个 NVLink 域拼接在一起；例如，在NVIDIA DGX或SuperPOD中，最多可有16个或更多H100通过NVSwitch机箱_像同一条总线一样_通信（实现全对全流量，约900 GB/s）。这对于紧密结合的训练任务至关重要。NVIDIA 指出，通过 NVSwitch，最多可将 **256** 块 H100 GPU 串联到一个“SuperPOD”中（这些构成了百亿次 AI 系统的骨干）。

超越NVSwitch，NVIDIA最新的NVL72架构打破了这一限制。在NVL72设计（Blackwell GPU版本）中，_72个GPU_占据一个NVLink域。每块GPU依然拥有_1.8 TB/s_的链路速度（H100的两倍）。

这些规模的飞跃产生了深远的影响。NVIDIA 的分析显示，NVLink 架构中从8 GPU提升到72块，可以将巨型 AI 模型加速 _4–30×。_例如，一个类似GPT的1.8万亿参数模型（“GPT-MoE-1.8T”）在NVL72机架上训练速度更快~4×，推理速度比8-GPU系统快~30×。其现实世界的重要性在案例研究中显而易见，即数千个GPU集群依赖NVL72/NVSwitch结构实现规模化。

多实例GPU（MIG）与虚拟化
---------------

NVIDIA 还设计了其 GPU 以实现虚拟化下的灵活性。从 Ampere 开始，像 A100/H100 这样的 GPU 可以按硬件划分成多个 **MIG 实例** (\[9\]).例如，最多可有_7个独立的CUDA实例_在一个A100上并行运行，每个实例拥有独立的内存/片。这会提升云环境的利用率。表1标注了每个GPU的最大MIG分配（例如“7个实例”）。L40/L40S Ada GPU **不**支持 MIG（它们纯粹是图形加速器），小型 RTX InfiniTerra 显卡也不支持。

内存架构与效率
-------

NVIDIA平台GPU的另一个标志是先进的内存设计。在NVLink连接的板上使用_堆叠式DRAM_（HBM2、HBM2e、HBM3e）实际上将所有GPU内存合并到一个系统中。例如，一个8GPU的SXM节点在A100系统中拥有8×40 GB = 320 GB统一内存，而在H100系统上则为8×80 GB=640 GB。这种一致性对于非常大型模型至关重要。在Grace超级芯片（GB300）中，CPU和GPU共享统一地址空间（384位LPDDR5X加上HBM，可获得数百GB地址空间）。

能源和冷却也受内存和计算的限制。NVIDIA 为 NVL72 设计的参考设计必须满足_每个机架 120 kW 的热_量。为此，他们部署了直接液冷歧管和专用的盲接连接器，这种热设计水平（7兆瓦集群，每组72块GPU）说明了推动数据中心GPU密度需要新基础设施。OCP发布的GB200参考架构（与Vertiv合作）甚至详细说明了机架加固和高电流母线，以承受6000磅的对接力和1400安培母线。总之，每一代GPU及NVL72都要求相应的功率/散热设计升级，使GPU成为系统工程的核心。
