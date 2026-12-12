---
eid: ccb22d3dc3b9aaa91972c484658a7faee2891f9d
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
MLPerf Training v5.0：AI训练性能的巨大飞跃


2025年6月4日，MLPerf Training v5.0发布，标志着人工智能发展历程中的一个关键时刻。这一最新版本的行业标准基准测试套件由MLCommons联盟开发，展现了AI训练性能的显著进步。通过衡量真实世界AI工作负载在不同硬件和软件平台上的速度与效率，MLPerf Training v5.0提升了透明度并推动了创新。本轮测试凭借创纪录的参与度、全新的基准测试以及对可扩展性和能效的关注，反映了AI社区为加速发展和普及大规模训练所做出的不懈努力。


空前的参与度和行业趋势

MLPerf Training v5.0收到了来自20家组织的201份亮眼的性能提交结果，其中包括AMD、NVIDIA、Dell Technologies、IBM、Oracle和Supermicro等行业领导者，以及MangoBoost、Nebius和SCITIX等新参与者。与前几轮相比，参与度的激增凸显了标准化基准测试在AI领域日益增长的重要性。值得注意的是，针对生成式AI（Generative AI）工作负载的提交结果在一年内几乎翻了一番，达到96份，这表明行业正将焦点投向这些变革性技术。

本轮测试还突显了向大规模分布式训练的转变，多节点系统的提交结果相较于v4.1版本增长了1.8倍。这一趋势反映了“大规模模型训练的普及化”，云服务商和企业越来越多地提供可扩展的基础设施。此外，提交结果中包含了12款独特的处理器，其中5款是自上一轮以来公开发布的，包括AMD Instinct MI300X/MI325X、NVIDIA Blackwell GPU（GB200和B200-SXM-180GB）、TPU-trillium，以及新的CPU系列，如AMD的第五代Epyc ("Turin")和Intel Xeon 6 ("Granite Rapids")。

能效已成为一个关键焦点，Lenovo提交了基于NVIDIA GB200系统的功耗结果，这是MLPerf历史上第三次有功耗相关的提交。随着能源消耗成为AI训练中的一个主要问题，MLPerf对功耗指标的重视旨在引导行业走向更具可持续性的解决方案。


新基准测试：Llama 3.1 405B预训练

MLPerf Training v5.0中一个引人注目的新增项目是Llama 3.1 405B预训练基准测试，它取代了旧的基于GPT-3的测试。该基准测试拥有405B参数，上下文长度增加了4倍，训练所需的Token数量是原来的三倍，代表了当前最先进的大型语言模型（LLM），极大地提高了对内存和计算能力的要求。尽管其复杂性很高，但在首次亮相时就吸引了14份提交结果，凸显了其对于大规模AI训练的重要性。

NVIDIA的Blackwell GB200加速器是唯一为该基准测试提交结果的平台，在512个GPU的规模下，以20.8分钟的训练耗时（TTT）设定了参考点。与NVIDIA上一代Hopper架构相比，Blackwell的性能提升了2.2倍，展示了其处理最严苛工作负载的能力。


Llama 2 70B LoRA微调：一项关键工作负载

Llama 2 70B的低秩适配（LoRA, Low-Rank Adaptation）微调基准测试仍然是MLPerf的基石之一，反映出微调作为一种定制化大型语言模型的经济高效方法正被日益广泛采用。该工作负载的提交结果数量增长了近2倍，凸显了其对于寻求更快模型适配的企业的重要性。

AMD的突破性性能

AMD在MLPerf Training v5.0中首次亮相，其Instinct MI300X和MI325X GPU取得了具有竞争力的结果。MI325X拥有256GB的HBM3e内存和6 TB/s的带宽，在Llama 2 70B LoRA项目上，其性能比NVIDIA的H200平台高出8%，在单台8-GPU的QuantaGrid D74A-7U节点上实现了22.04分钟的训练耗时。MI300X拥有192GB的HBM3内存和5.3 TB/s的带宽，在单台8-GPU的Supermicro系统上取得了29.25分钟的训练耗时，与NVIDIA的H100不相上下。

AMD的成果得到了六家生态系统合作伙伴的验证，包括Supermicro、Dell、Oracle、Gigabyte、MangoBoost和QCT，这些合作伙伴均提交了使用Instinct MI300系列GPU的结果。Supermicro利用液冷MI325X平台实现了21.75分钟的训练耗时，而MangoBoost则以首个基于AMD GPU的多节点提交结果创造了一个里程碑。其2节点（16-GPU MI300X）配置在16.32分钟内完成了训练，而4节点（32-GPU MI300X）配置仅用10.92分钟即完成，展现了卓越的可扩展性。

AMD的性能得益于ROCm V6.5软件栈及多项优化，例如：

*   大显存利用：MI325X的256GB显存支持将完整的Llama 2 70B模型加载到单个GPU上，避免了层的重新计算，并将吞吐量提升了10%。对于MI300X，FULL Activation Checkpointing技术降低了显存需求，使吞吐量提高了22%。

*   Flash Attention：通过ROCm Transformer Engine和Composable Kernel使用BF16 Flash Attention，将训练耗时缩短了23%。

*   GEMM调优：利用hipBLASLt进行离线调优，将FP8 GEMM性能提升了10%。

*   系统调优：一个运行时脚本优化了系统设置，包括清理缓存、禁用低功耗状态以及启用透明大页（Transparent Huge Pages）。


NVIDIA凭借Blackwell保持领先地位

NVIDIA的Blackwell GB200 GPU作为DGX GB200 NVL72系统的一部分，在Llama 2 70B LoRA测试中，使用8个GPU实现了11.14分钟的训练耗时，相比之前的H100提交结果提升了2.5倍。提交后的优化（未经官方验证）表明，Blackwell的时间可能进一步缩短至10.34分钟，H200则为21.84分钟。NVIDIA的性能优势也延伸到了其他基准测试中，与H100相比，Blackwell在Stable Diffusion v2上的单GPU性能提升了2.6倍，在R-GAT上提升了2.2倍。

NVIDIA的优化措施包括：

*   第二代Transformer Engine：增强了计算和内存效率。

*   CUDA Graphs：降低了LLM的内存占用和CPU开销。

*   重叠执行：利用CUDA流优先级优化了GEMM和通信。

*   灵活的并行映射：Megatron-Core库为基于NVLink的系统优化了映射方式。

*   增强型Flash Attention：改进的反向传播（backward pass）内核将Attention计算速度提升了1.3倍。

*   内存优化：以FP8格式存储SwiGLU的输入，减少了内存使用，从而支持单GPU训练。


NVIDIA的扩展效率非常出色，从512个GB200 GPU扩展到2496个时，实现了90%的强规模（strong-scaling）效率，这得益于NVLink、NCCL库和InfiniBand网络技术。CoreWeave、IBM、ASUS、Dell、Google Cloud、HPE、Lenovo和Supermicro等合作伙伴也提交了极具竞争力的GB200结果。

更广泛的基准测试套件与性能增益

除了基于Llama的基准测试外，MLPerf Training v5.0还包括用于文本到图像生成的Stable Diffusion v2和用于图神经网络的R-GAT等工作负载。性能提升非常显著，常常超过摩尔定律的预测。对于8处理器系统，与v4.1相比，Stable Diffusion的速度提升了2.28倍，Llama 2 70B LoRA的速度提升了2.10倍。对于64处理器系统，与v3.1相比，Stable Diffusion的速度提升了3.68倍，RetinaNet则提升了1.43倍。

这些性能增益意味着更短的研发周期、更低的计算成本和更快的模型部署，使企业能够快速创新。

硬件与软件创新的作用

AMD和NVIDIA都利用了尖端的硬件和软件来实现其成果。AMD的Instinct MI300系列GPU与开放的ROCm软件栈相结合，提供了通用的计算能力和高内存带宽，支持FP16、BF16、FP8和INT8等多种精度。NVIDIA的Blackwell架构及其NVLink fabric和CUDA-X库专为“AI工厂”设计，实现了大规模的可扩展性和效率。

协作生态系统的作用显而易见，OEM和云服务商提交了涵盖从风冷单节点到液冷多节点集群等多种配置的结果。这种多样性确保了MLPerf基准测试能够持续代表真实世界的AI基础设施。

展望未来

MLPerf Training v5.0凸显了AI行业的快速进步和协作精神。通过引入如Llama 3.1 405B这样具有挑战性的基准测试、强调能效并展示可扩展的解决方案，MLCommons确保其套件能够与该领域的需求同步发展。AMD、NVIDIA及其合作伙伴的贡献，彰显了开放软件栈和创新硬件在推动AI前进中的强大力量。

随着模型规模越来越大，应用场景不断扩展，MLPerf对透明度和可复现性的承诺将继续指引行业发展。v5.0所展示的进步预示着更快、更高效、更易于获取的AI训练，为下一代智能系统铺平了道路。

\----------

参考资料：

*   https://blogs.nvidia.com/blog/blackwell-performance-mlperf-training/?ncid=so-twit-980128

*   https://developer.nvidia.com/blog/nvidia-blackwell-delivers-up-to-2-6x-higher-performance-in-mlperf-training-v5-0/

*   https://mlcommons.org/2025/06/mlperf-training-v5-0-results/

*   https://rocm.blogs.amd.com/artificial-intelligence/mlperf-training-v5.0/README.html

*   https://www.amd.com/en/blogs/2025/amd-drives-ai-gains-with-mlperf-training-results.html

*   https://www.hpcwire.com/2025/06/04/blackwell-gpus-lift-nvidia-to-the-top-of-mlperf-training-rankings/

*   https://www.youtube.com/watch?v=WO9Gp0LVaN4


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
