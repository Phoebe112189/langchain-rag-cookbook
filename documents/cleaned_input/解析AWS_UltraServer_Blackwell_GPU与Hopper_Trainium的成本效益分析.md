---
eid: 3b0aec31a48ec3dbdd5b748a1a6e2f9ad1c87c04
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
解析AWS UltraServer：Blackwell GPU与Hopper、Trainium的成本效益分析
======================================================


核心内容

1\. AWS推出基于NVIDIA Blackwell的UltraServer

*   产品名称: U-P6e实例，是首批基于NVIDIA Blackwell B200 GPU和Grace CG100 CPU的预配置超级计算机。

*   核心配置: 采用GB200 NVL72共享GPU内存配置，形成一个庞大的共享内存计算集群。

*   提供形式: 提供整机架（72个B200 GPU）和半机架（36个B200 GPU）配置。


2\. 技术架构与实例对比

*   P6e实例 (基于GB200 NVL72)


*   GPU/CPU: 每两个Blackwell B200 GPU搭配一个Grace CPU。


*   内存域: 一个机架的内存域覆盖72个GPU插槽（实际包含144个GPU芯片），形成大规模共享内存。


*   散热: 采用液冷技术，使得B200 GPU能够超频11%，为AI工作负载提供更高的原始计算性能。


*   P6实例 (基于HGX-B200)


*   GPU/CPU: 每8个Blackwell B200 GPU配备两个Intel Xeon 6处理器。


*   内存域: GPU内存域覆盖8个插槽，规模小于P6e。


*   散热: 采用空气冷却，因为计算集群密度较低。


3\. 成本效益分析 (基于EC2容量块，90天租期)

定价模型:

*   EC2容量块 (EC2 Capacity Blocks): 一种预留和购买预配置UltraCluster的方式，租期最长6个月，可提前8周预订。适用于大规模训练。

*   按需定价: 适用于更灵活、短期的需求


NVIDIA GPU系列性价比对比:

*   Blackwell B200 vs. Hopper H100/H200:


*   P6e (液冷, 大内存域): 在FP16精度下，每teraflops成本为 $9.14。尽管扩展能力和密度更高，但成本溢价合理。


*   P6 (风冷, 小内存域): 在FP16精度下，每teraflops成本为 $7.81，性价比更高。


*   Hopper H200 vs. H100:


*   H200提供更大的内存（141GB vs 80GB）和更高的带宽，AWS为此收取约10%的溢价，但对于特定工作负载，实际性能提升可能接近翻倍，因此溢价是值得的。


*   Hopper H100 vs. Ampere A100:


*   H100在FP16性能上是A100的3.17倍，而价格仅为3.07倍。H100的每teraflops成本（$9.88）低于A100（$10.21），显示出明显的代际优势。


精度对成本的影响 (摩尔定律的新体现):

*   Blackwell支持FP4计算格式，与FP8相比，性能翻倍，成本减半。

*   如果AI模型能利用FP4，用户可以用四分之一的成本完成相同工作，或以相同成本训练四倍大的模型。

*   结论：摩尔定律的进步现在更多体现在精度缩减上，而非单纯的晶体管尺寸缩小。


AWS Trainium vs. NVIDIA GPU:

*   Trainium2: 在FP8精度下，其每teraflops成本（$3.72）低于NVIDIA的HGX-B200（$3.91）和GB200 NVL72（$4.57）。

*   NVIDIA的优势: Trainium2不支持FP4。对于能以FP4精度运行的应用，NVIDIA Blackwell具有决定性的成本优势。


4\. 关键结论

*   新旧设备选择: 基于旧款GPU（如V100, A100）的实例，尽管初始租用成本看似较低，但从单位性能成本（每teraflops成本）来看，其经济性远低于新一代的Blackwell或Hopper GPU。除非在紧急情况下，否则使用旧设备在经济上是不划算的。

*   最佳实践: 对于需要按需租用的用户，应优先选择Blackwell B200实例，并尽可能利用其FP4模式运行，以实现性价比最大化。

*   地理位置溢价: AWS在美国西部北加州地区对Hopper实例收取25%的溢价，反映了该地区电力和数据中心空间的成本。


本周，AWS宣布推出首批基于NVIDIA Grace CG100 CPU和Blackwell B200 GPU的UltraServer预配置超级计算机，采用GB200 NVL72共享GPU内存配置。这些机器被称为U-P6e实例，提供整机架和半机架配置，实际上是对去年12月re:Invent 2024大会上发布并于5月15日正式上线的P6-B200实例的补充。

对于P6和P6e实例，GPU上的NVLink 5端口以及NVLink Switch 4 GPU内存共享交换机用于将多个GPU组成大型共享内存计算集群，类似于过去二十五年中用于CPU服务器的NUMA集群。其他非NUMA共享内存架构，如对称多处理（SMP），比非均匀内存访问（NUMA）技术更古老，但没有一种能像NUMA在CPU上的扩展那样达到128或256个CPU的共享内存集群规模（在单核处理器时代）。

基于NVIDIA NVL72设计的P6e实例，其GPU内存域覆盖72个GPU插槽，而Blackwell芯片每个插槽包含两个GPU芯片，因此一个机架的内存域实际上包含144个设备。AWS提供配备72个或36个Blackwell B200插槽的UltraServer作为内存域，推测这是通过虚拟方式而非物理方式实现的，以便实例规模可动态配置。这些机器每两个Blackwell B200 GPU搭配一个Grace CPU，整套系统采用液冷技术，这也是B200 GPU能够超频11%的原因之一，从而为AI工作负载提供更高的原始计算性能。

P6实例使用更标准的HGX-B200服务器节点，未经超频，GPU内存域覆盖8个插槽。P6实例采用英特尔Xeon 6处理器作为主机计算引擎，每8个Blackwell B200 GPU配备两个CPU，计算集群的密度是GB200 NVL72系统的一半，因此仍可使用空气冷却。

随着这两种Blackwell系统现已在AWS云上提供，并公布了定价信息，现在是分析Blackwell实例与前几代Hopper H100和H200 GPU，甚至更早的基于Ampere A100和Volta V100 GPU的实例在价格/性能方面的表现的绝佳时机，这些旧款GPU实例在AWS云上仍可租用。

我们分析的实例和UltraServer机架级配置以AWS所谓的EC2容量块（EC2 Capacity Blocks）形式出售，顾名思义，这是一种预订和购买预配置UltraCluster的方式，规模从一个实例或UltraServer到最多64个实例或机架，租期最长6个月，可提前8周预订所需容量。这是一种以较大单位出售的特殊版本的预留实例。

为了进一步探究，我们提取了EC2容量块配置，并找到具有按需定价的设置，以比较其成本，追溯至基于NVIDIA Volta GPU的P2实例和基于Ampere GPU的P3实例。

以下是EC2容量块的综合数据表，展示了全球可用地区的定价，包括NVIDIA GPU实例以及AWS Trainium1和Trainium2实例：


数据表内容丰富。为了评估价格/性能表现，我们加入了FP16、FP8或INT8以及FP4精度的峰值理论性能。我们忽略了FP64和FP32精度，因为尽管有时AI模型和HPC模拟会使用更高精度计算，但本次比较以此为限。这些性能数据针对密集数学运算，而非稀疏矩阵，后者可将有效数值吞吐量翻倍。

我们选择90天的租期作为训练一个较大模型的代表性时长（不过不算极端）。这种实例成本规模便于将性能（以teraflops计）作为除数进行分析。

数据表中亮点颇多，但我们首先注意到并以粗体标示的是，AWS对位于美国西部北加州地区的基于Hopper H100和H200 GPU的实例收取25%的溢价。硅谷的电力和数据中心空间获取难度较大，因此美国西部地区的俄勒冈地区成为许多新设备的安装地点。美国东部地区以弗吉尼亚州阿什本为中心，仍然是首批获得新设备（包括基于GB200 NVL72设计的UltraServer P6e机架级系统）的地区。美国东部俄亥俄地区也分得不少新设备，包括Trainium1和Trainium2集群，如表所示。

我们将FP16性能视为AI加速器的基准性能，而FP8和FP4精度则是对可使用较低分辨率数据训练且不牺牲模型精度的模型的重要加速手段。

比较机架级GB200 NVL72系统与HGX-B200系统的FP16性能，前者的扩展能力远超后者，但其单位性能的成本仅增加17%。考虑到GB200 NVL72系统的高密度及其带来的电力和冷却问题，这一溢价并不算高，符合预期。

另一个值得注意的点是，H100和H200设备具有相同的峰值理论性能，但AWS安装的H100是早期版本，仅配备80 GB的HBM3内存，而H200配备141 GB的HBM3内存。AWS对此内存容量和更高带宽收取10%的溢价。H100的80 GB HBM3提供3.35 TB/秒的带宽，而H200的141 GB HBM3E提供4.8 TB/秒的带宽。对于许多工作负载，这额外的内存容量和带宽几乎可以将AI训练的实际性能翻倍。你可能预期AWS会对H200实例收取更高的溢价，但实际并非如此。

通过EC2容量块仍可租用基于Ampere A100 GPU加速器的实例。值得注意的是，按单个GPU计算，H200比A100贵3.07倍，但其FP16性能提升3.17倍。计算后，通过容量块租用90天的A100（40 GB HBM2内存）的成本为每teraflops 10.21美元，而H100为每teraflops 9.88美元。只有在无法获取H100、H200或B200时才会选择A100。配备80 GB HBM2内存的A100成本为每teraflops 12.78美元。（上述价格均为北加州以外地区的价格。）

在FP16精度下，P6e实例中配备72个Blackwell B200 GPU的整机架系统以及配备36个Blackwell B200 GPU的半机架系统，租用90天的成本为每teraflops 9.14美元，总成本分别为165万美元和82.2856万美元。P6-B200实例的内存域较小，90天的FP16精度成本为每teraflops 7.81美元，考虑到这些是空气冷却且内存域较小，这合情合理。令人惊讶的是，液冷的GB200 NVL72机器成本并未更高。

在FP8性能下，所有成本每teraflops减半，而Blackwell支持FP4计算格式，使teraflops成本再次减半。结果是，如果模型能够利用FP4性能，你可以租用四分之一的机器以四分之一的成本完成相同的工作，或者以相同成本训练四倍大的模型。

再看数据表底部的Trainium部分。AWS设计的Trainium1 AI加速器需要两倍数量才能在FP16吞吐量上超过NVIDIA A100约22%。而Trainium2的FP16性能提升3.5倍，FP8性能提升6.8倍，HBM容量增加3倍，但FP16精度的每teraflops成本仅增加7.4%。FP8精度的每teraflops价格低至3.72美元，低于AWS以P6实例租用的HGX-B200节点的3.91美元，甚至低于GB200 NVL72实例的4.57美元。Trainium2不支持FP4，这意味着对于能以FP4精度运行且不损失准确性的AI应用，NVIDIA具有成本优势。

现在来看AWS的按需定价，Trainium1芯片仍可租用，但其成本远高于按需租用的Blackwell B200实例。请看：


数据表中显而易见的是，基于K40、V100和A100 GPU的旧款加速器实例成本低，初始资本投入看似吸引人，但从FP16性能的每teraflops成本来看，这些实例的经济性极差，与EC2容量块计划下的新设备差距巨大。如果将这些旧款GPU在FP16模式下与Blackwell在FP4模式下比较，除非在绝对紧急情况下，否则使用这些旧设备毫无意义。

显然，若需按需租用实例，应选择Blackwell并以FP4模式运行。这样，FP16性能的成本降低9%，通过降低两级精度，性能提升4倍，性价比提高4.4倍。

摩尔定律如今主要体现在精度缩减，而非晶体管尺寸缩小。FP2会是下一个目标吗？正如一些人所说，FP1已无意义……


\----------

参考资料：The Next Platform. (2025, July 10). Sizing up AWS “Blackwell” GPU systems against prior GPUs and Trainiums. https://www.nextplatform.com/2025/07/10/sizing-up-aws-blackwell-gpu-systems-against-prior-gpus-and-trainiums/
