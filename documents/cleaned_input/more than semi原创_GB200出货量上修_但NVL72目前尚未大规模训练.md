---
eid: cf2cab9ea33a
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- core:H100
- core:H200
- core:B200
- core:GB200
- core:HGX
- core:NVLink
- core:NVSwitch
- optical:光模块
- pcb:CCL
- thermal:鸿海
- thermal:液冷
- fsd:FSD
- asic:TPU
- odm:广达
- odm:鸿海
- M7:NVIDIA
- M7:英伟达
- M7:GOOGL
priority: 8
publish_date: '2025-08-20'
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84Cgn1tPnENtDOXE0tSYTIPtfialsxVKugJV98kIsEoxZtQDIDzuy9885g/0?wx_fmt=jpeg)

GB200出货量上修，但NVL72目前尚未大规模训练
==========================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![image-20250820174827833](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84CBRC2MwUmLn5fjInCy5bnDf3JxibIQCicfGZbqHB1EBx9jEC2Y0ygj8TA/640?wx_fmt=png&from=appmsg)

  



=========================================================================================================================================================================================

ODM 业绩公布后，相关机构上调了 GB200/300 机架的预测。将 2025 年GB200/300 机架出货量从 3 万上调至 3.4 万，其中第三季度预计出货 1.16 万，第四季度预计出货 1.57 万，且预估 2025 年 GB200 与 GB300 机架占比分别为 87% 和 13%。

上调主要受鸿海强劲指引推动，鸿海预计第三季度 AI 机架出货量环比增长 300%，全年鸿海出货量预估达 1.95 万，占市场约 57%。对于 2026 年，虽难以准确预测，但假设约 200 万颗 Blackwell 芯片库存结转至明年，即使英伟达芯片产量同比持平，下游组装商也可能组装超 6 万机架。在主要的 GB200/300 代工厂中，机构偏好顺序为鸿海＞纬创＞广达。

再来分析一下SemiAnalysis今天最新的一个分析，对比H100和GB200 NVL72功耗、TCO可靠性等。

这两篇报告都放到了星球，有兴趣的朋友可以到星球一起讨论。

![image-20250820174307674](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84CgIwJsPJmL9HRWEPJ2kSmXJU8RbcfybYNNQibLuG2L0r8yNSu0IzkpqA/640?wx_fmt=png&from=appmsg)

  

![image-20250820174319846](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84CmGxZKBnviahBTp2tUbXUhyPsfpICxqvs3XM7Oy8znnZ1uOzoQ5Q6ZxQ/640?wx_fmt=png&from=appmsg)

  

在介绍SemiAnalysis的这篇文章前，我们先讲几个缩写词，方便大家理解内容的内容。

TCO：Total Cost of Ownership，表示总拥有成本，比较好理解。

MFU：Model Flops Utilization，表示模型算力利用率，MFU值越高，表示GPU浮点运算能力被高效利用，模型训练的速度也就越快；MFU值越低，表示存在资源浪费，GPU的实际计算能力并未得到充分施展。

MTBI：Mean Time Between Incidents，表示平均事件间隔时间。

GB200还未大规模训练
------------

根据SemiAnalysis的分析，截至 2025 年 8 月，GB200 NVL72 尚未用于大规模前沿训练（软件成熟度和可靠性问题），H100/H200 和 Google TPU 仍是主流。预测到年底，GB200 NVL72 将通过软件优化和模型协同设计实现显著效率提升，但可靠性挑战需生态系统合作解决。

H100 与 GB200 NVL72 的 Capex、Opex 和 TCO 分析
----------------------------------------

在过去18个月中，H100服务器的价格有所下降，目前约为每台服务器19万美元。考虑到存储、网络和其他组件，对于典型的超大规模数据中心运营商来说，每台服务器的总前期资本成本（Capex）约为25万美元。这反映了市场成熟和供应链优化的结果，使得H100在部署大规模AI训练时更具经济性。

转向GB200 NVL72，这是一个机架级系统，其服务器本身成本约为310万美元。对于典型的超大规模运营商，包括网络、存储和其他组件在内的总成本约为390万美元每机架。该系统设计用于更高密度的计算，但其规模化部署也带来了更高的初始投资需求。

GB200 NVL72的每GPU全包资本成本约为H100的1.6倍至1.7倍。具体而言，对于超大规模运营商，H100的每GPU Capex约为3.1358万美元，而GB200 NVL72则为5.4166万美元；Neocloud巨头的对应数字为2.8163万美元 vs 4.5139万美元；新兴Neocloud为3.1388万美元 vs 5.4178万美元。这表明GB200 NVL72在资本支出上更昂贵，但可能通过性能提升来弥补。

下表中有些数据是黑的，是因为这些数据是SemiAnalysis的Model中的数据，SemiAnalysis不仅卖报告，还针对机构客户卖他们的Model，因此这些数据就给打码了。

![image-20250820181208850](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84CzKZZVibHFZ0BslZym2aM3ULCtAF1fONdohDUojtj4jZVhSb46JcicZjQ/640?wx_fmt=png&from=appmsg)

  

在运营成本（Opex）方面，GB200 NVL72的每GPU Opex并不比H100高出太多，主要差异源于GB200芯片的功耗更高（每芯片1200W vs H100的700W）。在超大规模场景下，H100的电力成本占比约为80.07%，总Opex每GPU每小时约为3.04美元；而GB200 NVL72的电力成本占比类似，但总Opex略升至4.09美元每GPU每小时。这部分得益于GB200 NVL72采用直接芯片液冷（DLC），有助于降低数据中心的功率使用效率（PUE）。

综合Capex和Opex计算总拥有成本（TCO）后，**我们发现GB200 NVL72的TCO约为H100的1.6倍**。以超大规模运营商为例，H100的每GPU每小时TCO约为5.1美元，而GB200 NVL72为8.17美元。这意味着GB200 NVL72需要至少比H100快1.6倍，才能在性能/TCO方面占据优势。总体而言，虽然GB200 NVL72在功率和规模上更先进，但其TCO要求更高的性能回报，以证明其在AI训练中的价值。

对 NVIDIA 的三点建议
--------------

SemiAnalysis还专门花了一个章节的内容给英伟达提意见，这些内容不是我们关心的，简单总结一下。

1.  **扩展基准并增加透明度**：公开 hyperscaler 和 NCP 基准数据，帮助 ML 社区谈判合同，避免昂贵 POC 测试。例如，GCP a3-mega H100 MFU 低 10-20%，应相应降价。
    
2.  **扩展基准框架**：超出 NeMo-MegatronLM，支持 native PyTorch FSDP2/DTensor。将 NeMo 特性快速上游到 PyTorch，优化 TorchTitan 而非 NeMo。添加 NeMo AutoModel 支持 DTensor 和预训练特性。
    
3.  **加速 GB200 NVL72 诊断工具开发**：铜背板可靠性差，诊断工具落后。加强 ODM/OEM 验收测试。
    

H100 基准结果与软件改进
--------------

这一部分SA引入了两个概念：弱缩放与强缩放。

强缩放是指在保持模型大小和全局批次大小不变的情况下扩展计算资源，根据Amdahl定律量化加速效果。相反，弱缩放是指扩展计算资源来解决更大问题，在AI训练中常见，因为可以根据收敛情况增加模型大小和全局批次大小，同时增加GPU数量。该报告以弱缩放为例，展示了H100在不同集群规模下的表现。

下面是测试的一些详细数据，**对这个过程没兴趣的可以略过，直接看后面的结果。**

针对GPT-3 175B模型，我们在128个H100 GPU集群上进行了基准测试，使用4个数据副本，每个副本由32个GPU并行处理（TP=4，管道并行）。隐藏维度为12,288，使用TP=4可获得更高的算术强度（隐藏减少维度3,072 vs TP=8的1,536）。序列长度为2,048，全局批次大小为256，即每个优化步骤前模型看到500k Token。从2024年1月到12月，软件优化（如CUDA栈中的融合wgmma内核和NCCL集体操作）使BF16 MFU从34%提升至54%（57%吞吐提升），FP8从29.5%提升至39.5%（34%提升）。假设每GPU小时成本1.42美元（不含租赁利润），FP8训练成本从每百万Token 0.72美元降至0.542美元，300B Token总成本从218k美元降至162k美元。功率方面，考虑PUE后，FP8为2.46焦耳/Token，BF16为3.63焦耳/Token。以美国家庭年均能耗（2022年10,791 kWh ≈ 38.8亿焦耳）计算，可训练15.8B FP8 Token；300B Token需19个家庭年能耗（FP8）或28个（BF16）。这不包括实验和失败运行的额外成本，这些是美国AI训练能耗增长的主要原因。

对于Llama3 405B模型，我们考察了弱缩放性能，从576到2,304个H100 GPU。FP8 MFU稳定在约43%，BF16在54%。Meta在Llama 3 Herd of Models论文中使用16k H100训练，预训练序列长度8,192，BF16 MFU为41%；中间训练上下文扩展至131,072需上下文并行，导致MFU降至38%。使用2,304 H100的BF16预训练15T Token成本为每百万Token 1.95美元，总计29.1M美元（远高于DeepSeek的5M美元）。能耗为8.8焦耳/Token（BF16），相当于4.4B Token/家庭年能耗；15T Token需3,400个家庭年能耗。Llama3 405B参数约是GPT-3 175B的2.3倍，能耗相应增加2.3倍。

Llama3 70B模型的弱缩放测试从64到2,048个H100 GPU显示，FP8 MFU从38.1%降至35.5%（10%下降），尽管每数据副本批次大小不变，仅增加数据副本；BF16仅降1-2%（从54.5%至53.7%）。Llama3 405B是70B的5.7倍，FLOPs线性增加，因此BF16成本应为5.7倍；实际在~2k H100规模下为5.4倍（每百万Token 0.357美元）。FP8能耗在2,048 H100时比64 H100高10%；15T Token需440（64 H100）至472（2,048 H100）个家庭年能耗。

最后，Llama3 8B模型仅需上下文并行（序列长度8,192，每对GPU在NVLink域内），使用数据并行扩展。性能从2024年11月到2025年4月小幅提升（BF16 MFU从58.5%至62.2%），这是Hopper大规模部署23个月后的结果。该部分强调软件栈优化对H100训练效率的关键作用，并为后续GB200 NVL72比较铺路。

**再看结果**，从两个维度来看。首先是时间维度，在128个H100集群上的表现，在去年一整年，结果一直在优化，FP8 MFU从年初的29.5%涨到了年末的39.5%，BF16从年初的34%涨到了年末的53.5%，仅通过CUDA堆栈中的软件改进，训练吞吐量就提高了57%。在训练成本方面，FP8和BF16的成本都降到了年初的70%左右。

![image-20250820182725367](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84C25MpOt00icyX7GpBmtUX3YGibHfSRiaPpCdH4A9RnrnicXPgliaEG16Y9hA/640?wx_fmt=png&from=appmsg)

  

下面再看另外一个维度，就是GPU数量的维度，下面的表格测试了576、1152和2304个GPU下的表现。可以看到，GPU数量越大，MFU越低，意味着GPU利用率就越低，每百万token的花费也越高。这其实也是正常的，集群越大，数据传输的开销也就越高，只看训练效率的话，肯定是变低了。看到这里，耳边又想起来了老黄的那句“The more you buy, the one you save"...

![image-20250820184149526](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84C6jNAwnVhUVkAZbEAmFqia9YdR6FqnqZ9GOaAiauB72KA0QEicgicYSTUHg/640?wx_fmt=png&from=appmsg)

  

SA在这个报告中，还提到一个有意思的数据：以美国普通家庭一年的能源消耗量作为基准，Meta 可以在 Llama3 405B 上使用 BF16 训练 44 亿个 token。若要使用 150 万亿个 token 达到收敛，Meta 所需的能源量将相当于 3400 个美国家庭一年的总消耗量。

所以除了我们关心的PCB、光模块、液冷，跟耗电相关的产业链也会受到影响。

上面那个数据是Llama3 405B的结果，再来看Llama3 70B的情况，看下不同集群规模下的训练性能。

随着集群规模从 64 个 H100 增加到 2048 个 H100，FP8 的性能下降了 10%，从 64 个 GPU 的 38.1%下降到 2048 个 GPU 的 35.5%。有趣的是，对于 BF16，MFU 的下降幅度要小得多，仅为 1-2%，从 64 个 H100 的 54.5% MFU 下降到 2408 个 GPU 的 53.7%。

![image-20250820185425519](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84COiaI1kKe4OjF2fbL0WGjFTicSNYbowsLr10gqx1Zb6KnFHv0BcRo9w4Q/640?wx_fmt=png&from=appmsg)

  

Llama3 405B 比 Llama3 70B 大 5.7 倍，并且和任何密集模型一样，所需的 FLOPs 数量与参数数量呈线性关系。因此，训练 Llama 3 405B 的成本应该比 Llama 3 70B 高 5.7 倍。实际上，在 ~2k H100 规模下，使用 BF16 时，Llama3 405B 在每百万 token 的成本上比 Llama3 70B 贵 5.4 倍。

在能耗方面，我们观察到在 2048 台 H100 上训练 FP8 时，每 token 的能耗比在 64 台 H100 上训练高出 10%。使用 64 台 H100 在 FP8 精度下训练 Llama 3 70B 模型直至收敛，其能耗相当于 440 个美国家庭的年能耗；而在 2048 台 H100 的规模下，所需的能耗则相当于 472 个美国家庭的年能耗。

GB200 NVL72 vs H100 性能比较和可靠性
----------------------------

GB200 NVL72的总拥有成本（TCO）是H100的1.6倍至1.7倍，这意味着GB200 NVL72必须在性能上至少领先H100的1.6倍至1.7倍，才能使训练负载转向其系统变得有吸引力。截至2025年5月，即GB200 NVL72机架大规模部署进入数据中心两个月后，其性能/TCO尚未超过H100。然而，到2025年7月，性能/TCO达到了H100的1.5倍，已经开始倾向于GB200。SA预测，以当前改进速度，在未来3-6个月内，GB200 NVL72的性能/TCO可能达到H100的2.7倍，使其成为更明显的首选，但GB200 NVL72和H100的可靠性差异将侵蚀部分优势。

![image-20250820190100322](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9ML6HJxQ4UL9jtA8jTH84CicJS94Mrv17vqP9yQFFHEsaibTJRhVxaYkNiaGChgdQdoOJGog8Kk2Mibw/640?wx_fmt=png&from=appmsg)

  

到2025年7月，GB200 NVL72的吞吐量在Token/s/GPU方面达到了H100的2.5倍。根据NVIDIA对软件改进的预测，到2025年12月，GB200 NVL72在BF16上的性能将比H100好4.7倍，MFU达到42.0%。虽然前沿训练趋势倾向于FP8，但许多前沿模型训练回归BF16以优先训练稳定性，同时专注于将智能塞入极度稀疏的MoE模型中，这些模型的活跃参数较少，以降低服务数百万用户时的推理成本。

在2025年5月，使用GB200 NVL72的训练成本比H100高7%（每百万Token 0.684美元 vs 0.626美元）；到2025年7月，成本降至0.307美元每百万Token，实现了1.5倍的性能/TCO优势。DeepSeek 670B预训练14.8T Token的成本在2025年7月为4.5M美元（BF16），预测到12月降至2.5M美元，相当于H100的2.76倍训练性能/TCO优势。

GB200的72 GPU scale up的大小是关键因素，使64 GPU All-to-All集体操作在MoE专家并行中比H100快18倍，这也使GB200在MoE推理中表现突出。MoE模型的BF16 MFU较低（H100上为16.6% vs 密集模型如Llama3 405B的54.5%），因分派Token到专家并组合所需的额外通信，且通信量随top\_k线性增加。在功率效率上，到2025年7月，GB200 NVL72比H100高效2.2倍，主要归功于更高的FLOPS/瓦特和直接芯片液冷（DLC）降低的PUE；预测到12月，可达4倍，这意味着100MW数据中心使用GB200 NVL72可训练4倍于H100的Token。

SA对CUDA栈软件改进充满信心，预计未来几个月将带来显著性能提升。这使得GB200 NVL72背板可靠性成为剩余焦点。目前，早期的GB200 NVL72运营商普遍面临众多XID 149错误。回顾GB200 NVL72架构：每个机架包括18个计算托盘、9个NVSwitch托盘和4个铜背板卡匣。72 GPU中的64个用于大型训练，其余8个（2个计算托盘）作为热备，用于预emptible工作负载或维修。

然而，交换开关托盘或背板卡匣会要求清空整个机架，需要额外热备机架。背板卡匣通过Paladin HD连接器连接计算托盘，如果螺丝张力不精确，会导致信号完整性问题。诊断错误根源耗时数小时：是计算托盘的Paladin连接器的问题，开关托盘的问题，还是电缆卡匣的？运营商有时从最容易的部分开始更换：计算托盘需1-4小时；开关托盘需1-4小时（清空机架）；背板需8-24小时，涉及移除10个机架加强件并小心螺丝力道。Paladin HD连接器的金镀层耐用性仅200次插拔。工具如Nvloom、multimode dcgmi diag和ubergemm用于烧入和诊断，但运营商希望更精确的功能。目前，GB200 NVL72仅用于推理、小实验和开发工作，而非大规模训练；一些前沿实验室甚至未安装扩展网络，仅运行生产推理，这是GB200最强的领域。较小的Neoclouds难以管理GB200 NVL72，需要自动化系统管理；它们倾向于部署HGX B200s和B300s。对于hyperscaler客户，缺乏对NVSwitch托盘的SSH访问进一步复杂化诊断，需要三方协调。

在H100上，最不先进的集群MTBI为2000 GPU-天（经验不足运营商）至5000 GPU-天（先进运营商）；GB200 NVL72较低，为1000-3000 GPU-天。此外，GB200 NVL72的故障影响范围半径更大（开关/背板更换影响72 GPU vs H100的8 GPU），需要更多备用机架。加上每机架8个热备GPU（运行预emptible工作负载或维修），在2025年5月训练Llama4 Maverick 400B的基准中，如果将这些热备视为大型训练成本，GB200的优势从50%更便宜降至20%；即使不计热备，备用机架需求也将优势降至30%。对于正常大小模型的预训练，普通B200的性能/TCO优于GB200 NVL72；随着模型规模扩大或强化学习介入，GB200 NVL72将重新领先。

总结
--

软件优化（如 CUDA 栈）是性能提升的关键，GB200 NVL72 有潜力，但可靠性是瓶颈，预测年底 GB200 将主导，但目前 H100 更可靠。

  

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e91z7tTVplDrOvPQaSSzoocRr8rj8nicZIoKDZjw7g9v1za5Iniccib0s3iauT9Uk7k2KOLSFOABHLNibA/640?wx_fmt=png&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=webp)