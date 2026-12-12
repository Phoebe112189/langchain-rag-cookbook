---
eid: 1d2f51d3ac36d332c28d3a7eb177a72cd147dd37
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
MLPerf训练4.0发布：Nvidia依然称王，新增能耗和LLM微调基准


AI领域的领军者NVIDIA在最新发布的MLPerf Training 4.0测试中再次展现出强大实力，包揽所有九项“事件”（工作流）的冠军，其领先地位依然稳固。

值得一提的是，MLPerf测试平台本身也在不断发展和完善，逐渐成为评估以机器学习为核心的系统和操作环境的更加广泛且实用的工具。

尽管在评估GPU等产品方面，MLPerf或许未能完全达到最初的预期，因为缺乏竞争对手，但对于潜在买家评估系统和开发人员评估竞争系统而言，它仍然是非常有用的参考。MLPerf已经成为他们评估清单上的标准项目之一。

最新的MLPerf Training 4.0新增了两个基准测试：LLama 2 70B的LoRA微调和图神经网络（GNN），并在训练过程中新增了能耗指标（可选）。

在本次测试中，共有17个组织提供了超过205个性能结果。

1.  ASUSTeK

2.  Dell

3.  Fujitsu

4.  Giga

5.  Google

6.  HPE

7.  Intel（Habana Labs）

8.  Juniper Networks

9.  联想

10.  NVIDIA

11.  NVIDIA+CoreWeave

12.  Oracle

13.  Quanta Cloud Technology

14.  Red Hat + Supermicro

15.  Supermicro

16.  Sustainable Metal Cloud（SMC）

17.  Tiny Corp


尽管Nvidia的GPU再次占据主导地位，但Intel的Habana Gaudi2加速器、Google TPU v-5P以及首次参赛的AMD Radeon RX 7900 XTX GPU也展现出了强劲实力。

如上所述，MLCommons稳步扩大其基准测试组合。2018年引入的训练基准测试是首个，通常被认为是计算最密集的。David Kanter强调了训练提交性能的提升，并将其归功于MLPerf练习推动了性能提升。

Kanter在媒体/分析师预简报会上表示：“\[MLPerf\]通过汇聚整个社区，让我们专注于重要的事情。这是一张展示收益的幻灯片。\[它\]是摩尔定律的一个例证——即底部的黄线。x轴是时间，y轴是相对性能。这是MLPerf每个基准测试最佳结果的标准化性能及其随时间的改进。”

“大家可以看到（下面的幻灯片），在许多情况下，性能提升达到了摩尔定律的五到十倍。这意味着我们不仅在利用更好的芯片，还在获得更好的架构、更好的算法、更好的扩展性，所有这些因素结合在一起，使我们的性能随着时间的推移显著提升。回顾过去，自从我们开始以来，性能提升了约50倍，甚至更多。即使与上一个周期相比，我们的一些基准测试性能也提升了近2倍，特别是Stable Diffusion。因此，在六个月内取得这样的进步是相当令人印象深刻的。”


将图神经网络和微调添加到训练基准中是自然而然的步骤。MLPerf Training工作组联合主席Ritika Borkar和Hiwot Kassa详细介绍了新的工作流。

Borkar表示：“现实世界中存在着海量数据，可以用图的形式进行表示，即由节点和连接节点的边构成的集合。例如，社交网络、分子结构、数据库和日志页面等都可以用图来表示。图神经网络（GNN）是一种专门针对图结构数据设计的深度学习模型，能够有效地从图中提取信息和学习模式。因此，GNN在推荐系统、广告欺诈检测、药物发现、图查询、知识图谱等各类商业应用中发挥着重要作用。”

“一个例子是阿里巴巴淘宝的推荐系统，该系统基于GNN网络，使用用户行为图，图的规模达到数十亿个顶点和边。因此，当系统需要处理如此大规模的图时，对系统的性能特性有很高的要求。因此，我们希望在开发者基准测试套件中包括这类挑战。”


关于LLM（大语言模型）的微调，Kassa表示：“我们可以将LLM训练的状态大致分为两个阶段。一个是预训练阶段，LLM在大量未标注的数据上进行训练，以实现通用语言理解。这可能需要数天到数月的时间进行训练，并且计算量很大。GPT-3基准测试和MLPerf训练已经展示了这一阶段，所以这一部分已经涵盖。下一阶段是微调阶段，在这一阶段，我们使用预训练模型，并利用特定任务的标注数据集进行训练，以提高其在特定任务上的准确性，例如在特定主题上的文本摘要。在微调过程中，我们使用较少的计算或内存资源，训练成本较低。它变得越来越普及，并被广泛应用于各种AI用户，当前将其纳入MLPerf是非常重要和及时的。”

在选择微调技术时，我们综合考虑了多种方案，最终选择了参数高效微调（PEFT，Parameter-Efficient Fine-Tuning），这是一种仅针对整体模型参数子集进行训练或微调的技术。与传统的全参数微调相比，这一技术显著减少了训练时间和提高了计算效率。在PEFT方法中，我们特别选用了LoRA（低秩适应，Low-Rank Adaptation），它通过秩分解矩阵来训练密集层，同时保持预训练权重不变。与完全微调的模型相比，LoRA技术显著降低了硬件需求、内存使用和存储空间，同时仍保持了高性能。”她解释道。


在训练中加入能耗指标，这虽然是一项新的尝试，并且尚未被广泛应用，但考虑到目前AI技术和数据中心能耗受到的高度关注，这一举措的重要性预计会日益凸显。


一直以来，从MLPerf训练中挖掘出有意义的结果都是一项艰巨的任务，因为系统配置和工作流性能差异巨大。实际上，开发一种更简便的方法来实现这一目标，或许是对MLPerf展示工具的有益补充，尽管MLCommons可能不愿因突出表现更好的系统而得罪表现较差的系统。然而，这依然是一个值得追求的目标。以下是Training 4.0结果的链接，供参考（https://mlcommons.org/benchmarks/training/）。

按照惯例，MLCommons会邀请参与者提交简短声明，旨在突出提高MLPerf基准测试性能的特性。其中有些声明质量上乘，而有些则更像营销信息。这些声明附在本文后，值得一读。

在加速器性能方面，Nvidia再次成为领头羊，这已经是大家耳熟能详的了。而Intel（Habana Gaudi2）、AMD和Google也都参与了竞争。据Intel公司透露，他们的Gaudi3预计将在秋季上市，并计划在秋季的MLPerf推理基准测试中提交相关结果。

以下是三份提交声明的简要摘录：

**Intel**：“训练和微调结果显示，Intel Gaudi加速器在训练和微调领域的两端均展现出强大的竞争力。v4.0基准测试涵盖了GPT-3模型代表性1%切片的训练时间（TTT，time-to-train），这是评估超大规模175B参数模型训练性能的宝贵指标。Intel提交了基于1024个Intel Gaudi加速器的GPT-3训练结果，这是Intel迄今为止提交的最大集群结果，TTT仅为66.9分钟，充分展示了Gaudi 2在超大规模LLM上的卓越扩展性能。

该基准测试还引入了一项新的训练测量指标：对具有70B参数的Llama 2模型进行微调。微调LLM是许多客户和AI从业者常见的任务，因此它成为日常应用中的一个重要基准。Intel的提交结果显示，使用8个Intel Gaudi 2加速器进行微调的时间为78.1分钟。此次提交还利用了DeepSpeed的Zero-3来优化内存效率和大模型训练的扩展性，以及Flash-Attention-2来加速注意力机制。”

**Juniper Networks**：“在MLPerf Training v4.0中，Juniper Networks提交了BERT、DLRM和Llama2-70B的基准测试结果，其中在Juniper AI集群上使用Nvidia A100和H100 GPU，并采用Juniper的AI优化以太网结构作为加速器互连进行LoRA微调。对于BERT，我们使用维基百科数据集优化了预训练任务，通过MLM准确性来评估性能。DLRM提交则利用Criteo数据集和HugeCTR来有效处理稀疏和密集特征，以AUC作为评估指标，取得了优异的性能。在Llama2-70B模型的微调中，我们运用了LoRA技术，结合DeepSpeed和Hugging Face Accelerate进行了优化，并平衡了训练速度和准确性。

大部分提交都在多节点设置上完成，采用PyTorch、DeepSpeed和HugeCTR进行优化。关键是我们利用RoCE v2优化了节点间通信，确保低延迟、高带宽的数据传输，这对于高效的分布式训练工作负载至关重要。”

**Google**：“Cloud TPU v5p在GPT-3 175b模型预训练任务上展现出近乎线性的扩展性能（扩展效率高达约99.9%），从512到6144个芯片的扩展能力都得到了验证。在之前的MLPerf Training v3.1提交中，我们已经展示了TPU v5e在16个Pods（共计4096个芯片）上的水平扩展能力，这些Pods通过数据中心网络（跨多个ICI域）连接。而在此次提交中，我们进一步展示了6144个TPU v5p芯片Podslices（在一个ICI域内）的扩展性能。在相同计算规模下（1536个TPU v5p芯片对比4096个TPU v5e芯片），此次提交还显示出约31%的效率提升（以模型FLOPS利用率衡量）。

此次提交还推出了Google/MaxText，这是Google Cloud针对大语言模型设计的参考实现。在训练过程中，我们采用了Int8混合精度，并运用了准确量化训练技术。通过硬件、运行时和编译器（XLA）以及框架（JAX）的协同设计优化，我们在512、1024、1536和6144个TPU v5p切片上均实现了接近线性的扩展效率。我们期望这一工作能传达效率信息，从而转化为大规模训练工作负载的每美元性能提升。”

Nvidia加速计算产品总监David Salvator在单独的简报会上介绍了Nvidia最新的MLPerf表现，稍微展示一下他们的实力也是合理的。

Salvator表示：“MLPerf有九个工作负载，我们在其中五个工作负载上刷新了纪录，如你所见，这些新纪录都位于上图的顶端。其中有几个是全新的工作负载，包括图神经网络和LLM微调工作负载，这些都是MLPerf新版本中新增的。此外，我们不断优化和调整我们的软件，并每月向社区发布我们的容器化软件。”

“除了我们在两个新模型上创下的新纪录外，我们甚至在现有的三个模型上也提高了性能，你可以在右侧看到这些成绩。我们还在另外四个工作负载上保持着纪录，因此基本上我们在MLPerf训练的所有九个工作负载上都保持着领先地位。这完全归功于我们的工程团队，他们持续改进性能并从现有架构中挖掘出更多潜力。这些成就都是在Hopper架构上实现的。”


“大约一年前，我们提交了一个基于当时软件的基准测试，大约使用了3500个GPU。这可以作为一个历史对比。而今天，我们最近提交了一个包含11,616个GPU的测试，这是我们有史以来最大规模的提交。你会发现我们的结果几乎是之前的三倍多一点。这里有个有趣的数字，如果你实际计算1116除以3584，大约是3.2倍，这意味着我们现在实现了基本的线性扩展。在很多情况下，对于更大规模的工作负载，如果能获得65%-70%的扩展效率就已经很不错了，如果能达到80%的扩展效率那就更好了。通过增加硬件和大量的软件调优，我们在这个工作负载上实现了线性扩展。这种情况非常罕见。”Salvator说道。


Salvator还在博客中发布了最新的结果。深入了解具体结果将为特定需求提供有用的见解。

MLPerf Training 4.0 结果链接：https://mlcommons.org/benchmarks/training/

ASUS

作为全球高性能计算解决方案的领导者，ASUS自豪地宣布与MLPerf合作，这是机器学习性能的行业标准基准。ASUS的ESC-N8A和ESC8000A-E12服务器在MLPerf Training v4.0基准测试中展现了卓越的能力。

此次合作彰显了ASUS在推动AI和机器学习技术方面的坚定承诺。配备最先进硬件的ESC-N8A和ESC8000A-E12服务器在严格的MLPerf Training v4.0评估中展现出了出色的性能和效率。

这种与MLPerf的合作巩固了ASUS作为AI和机器学习创新先锋的地位。通过不断突破界限，ASUS致力于为研究人员、数据科学家和企业提供推动技术进步和实现突破性成果所需的工具。

与MLPerf的合作使我们能够在最严格的AI基准测试中验证我们服务器的能力。ESC-N8A和ESC8000A-E12服务器在MLPerf Training v4.0中取得的优异成绩，突显了我们致力于提供高性能、可扩展和高效解决方案以满足AI工作负载的承诺。

Dell Technologies

Dell Technologies与NVIDIA携手创建了业内首个AI工厂，加速了AI革命的步伐。这家工厂的核心是推动AI工作负载的不断发展。MLPerf提交体现了Dell帮助客户做出明智决策的坚定承诺。在MLPerf v4.0训练基准测试提交中，Dell PowerEdge服务器表现卓越。

Dell提交了两个新模型，包括Llama 2和图神经网络。配备8个NVIDIA H100 Tensor Core GPU的Dell PowerEdge XE9680服务器继续提供Dell的最佳性能结果。

配备四个NVIDIA H100 GPU的Dell PowerEdge XE8640服务器及其直接液冷（DLC）版本的PowerEdge XE9640服务器同样表现卓越。XE8640和XE9640服务器非常适合需要第四代Intel至强可扩展处理器与SXM或OAM GPU核心之间达到平衡比率的应用场景。PowerEdge XE9640专为高效DLC设计，将四GPU服务器的配置压缩至紧凑的2RU外形尺寸，实现了每机架最大的GPU核心密度。

Dell PowerEdge R760xa服务器也在测试中表现出色，它配备了四个L40S GPU，在训练这些模型时性能优越。L40S GPU基于PCIe，功耗效率高。R760xa是一款主流的2RU服务器，针对PCIe GPU密度进行了优化的电源和气流设计。

Dell Technologies提供强大的解决方案，能够生成更高质量、更快的价值预测和输出，同时加速决策过程。我们诚挚邀请您在我们的全球客户解决方案中心进行试驾测试，或与我们在创新实验室中合作，利用我们卓越中心的资源。

Fujitsu

Fujitsu凭借系统的完美组合、解决方案和专业知识，确保了最大的生产力、效率和灵活性，为您带来信心和可靠性。自2020年以来，我们积极参与并提交了数据中心和边缘部门的推理与训练轮次。

在本次提交中，我们展示了两套系统的基准测试结果。首先是配备16个L40S GPU的PRIMERGY CDI，采用了外部PCIe-BOXes设计；其次是配备四个H100 SXM GPU的PRIMERGY GX2560M7，GPU直接安装在服务器内部。PRIMERGY CDI最多可在三个外部PCIe-BOXes中容纳20个GPU，作为单节点服务器，支持多个节点之间的资源共享。此外，系统配置可根据训练和推理工作负载的大小进行灵活调整。测试结果显示，PRIMERGY CDI在图像相关的基准测试中表现出色，而PRIMERGY GX2560K7则在语言相关的基准测试中表现优异。

我们的目标是通过创新在社会中建立信任，使世界更加可持续。凭借丰富的创新和专业知识，我们致力于为社会和我们尊贵的客户的增长做出贡献。因此，我们将继续满足客户的需求，通过MLCommons的活动努力提供具有吸引力的服务器系统。

Giga Computing

作为Giga的子公司，Giga Computing是MLPerf训练基准测试的提交者，专注于设计、制造和销售Giga服务器产品。Giga品牌在HPC和AI服务器领域被公认为行业领导者，拥有丰富的经验来开发满足各种数据中心需求的硬件，并与NVIDIA、AMD、Ampere Computing、Intel和Qualcomm等技术合作伙伴紧密合作。

2020年，Giga加入MLCommons并提交了其首个系统。在最新一轮的MLPerf训练v4.0（封闭分区）基准测试中，提交的GigaG593系列平台展示了其支持AMD EPYC和Intel Xeon处理器的多功能性。基准测试（v3.1和v4.0）充分证明了G593系列的卓越性能。此外，G593设计在5U外形尺寸中实现了更高的计算密度和机架密度，并进行了热优化。

*   GigaG593-SD1：在5U服务器中实现密集加速计算


*   搭载2个Intel Xeon 8480+ CPU

*   配备8个NVIDIA SXM H100 GPU

*   针对基板GPU进行了优化


*   基准框架：Mxnet、PyTorch、dgl、hugectr


Google Cloud

在MLPerf训练版本4.0的提交中，我们很高兴地推出了我们生产中可扩展性最强的TPU v5p。

Cloud TPU v5p在GPT-3 175b模型预训练任务上展示了近线性扩展性能（约99.9%的扩展效率），从512个芯片扩展到6144个芯片。在之前的MLPerf训练v3.1提交中，我们展示了TPU v5e在多个ICI域之间通过数据中心网络连接的16个pods（4096个芯片）的水平扩展能力。而在此次提交中，我们展示了在单个ICI域内扩展到6144个TPU v5p芯片podslices的能力。与之前的1536个TPU v5p芯片和4096个TPU v5e芯片相比，此次提交还展示了约31%的效率提升（以模型FLOPs利用率衡量）。

此次提交还展示了Google/MaxText，这是Google Cloud针对大型语言模型提供的参考实现。训练过程中采用了Int8混合精度，并充分利用了准确量化训练。能够跨512、1024、1536和6144个TPU v5p切片实现近线性扩展效率，这得益于硬件、运行时和编译器（XLA）以及框架（JAX）的协同设计优化。我们期望这项工作能够强化效率理念，从而提升大规模训练工作负载的性能与成本比。

HPE

在MLPerf推理v4.0和训练v4.0中，HPE均展示了强大的性能。本轮配置采用了配备8个NVIDIA H100 SXM 80GB Tensor Core GPU的HPE Cray XD670服务器，并以HPE ClusterStor并行存储系统作为后端存储。HPE Cray系统结合HPE ClusterStor，是支持数据密集型工作负载（如AI模型训练和微调）的理想选择。

HPE本轮的结果涵盖了单节点和双节点配置，适用于本地部署。HPE参与了三个AI模型训练类别：大型语言模型（LLM）微调、自然语言处理（NLP）训练和计算机视觉训练。在所有提交的类别和AI模型中，HPE Cray XD670配备NVIDIA H100 GPU在单节点和双节点配置中均取得了公司迄今为止在MLPerf上的最快训练时间。与之前使用NVIDIA A100 Tensor Core GPU的训练提交相比，HPE也展现出了卓越的性能。

基于我们的基准测试结果，组织可以自信地选择部署HPE Cray XD670来支持AI训练和调优工作负载。

Intel（Habana Labs）

Intel很高兴参与MLCommons最新的基准测试Training v4.0，并提交了使用Intel Gaudi 2 AI加速器进行GPT-3训练和Llama-70B微调的训练时间（Time-to-Train，TTT）结果。

训练和微调结果显示，Intel Gaudi加速器在训练和微调的两个极端场景下均表现出色。v4.0基准测试特别展示了GPT-3模型的代表性1%切片的训练时间，这是评估拥有175B参数的超大型模型训练性能的宝贵指标。Intel提交了在1024个Intel Gaudi加速器上进行GPT-3训练的结果，这是Intel迄今为止提交的最大集群结果，训练时间仅为66.9分钟，充分展示了Gaudi 2在超大型LLM（大语言模型）上的强大扩展性能。

此外，基准测试还引入了一项新的训练测量：对拥有70B参数的Llama 2模型进行微调。微调LLM是许多客户和AI从业者的常见任务，因此它成为了一个重要的日常应用基准。Intel的提交使用8个Intel Gaudi 2加速器实现了78.1分钟的训练时间。该提交利用了DeepSpeed的Zero-3优化内存效率和大模型训练时的扩展性，同时借助Flash-Attention-2加速了注意力机制。

基准测试任务组由IntelHabana Labs和Hugging Face的工程团队领导，并担任基准测试的所有者，负责参考代码和基准测试规则的制定。

Intel团队期待在即将到来的推理基准测试中提交基于Intel Gaudi 3 AI加速器的MLPerf结果。该解决方案已于今年四月宣布，并计划于2024年秋季由OEM厂商提供。

Juniper Networks

Juniper Networks很高兴与MLCommons合作，共同推动AI创新，并简化、加速和降低数据中心基础设施的部署成本。训练AI模型是一个大规模并行处理问题，需要强大的网络解决方案。AI工作负载具有独特的特性，对网络提出了新的挑战，而Juniper Networks凭借其25年的行业经验，正擅长解决这些难题。

在MLPerf Training v4.0中，Juniper Networks提交了在Juniper AI集群上进行的BERT、DLRM和Llama2-70B LoRA微调的基准测试。该集群由Nvidia A100和H100 GPU组成，使用Juniper的AI优化以太网结构作为加速器互连。对于BERT，我们使用Wikipedia数据集优化了预训练任务，并通过MLM准确度评估了性能。我们的DLRM提交在Criteo数据集上展现了卓越的性能，通过HugeCTR高效处理稀疏和密集特征，以AUC为评估指标。在Llama2-70B模型微调方面，我们结合DeepSpeed和Hugging Face Accelerate，利用LoRA技术优化梯度累积，以平衡训练速度和准确性。

大多数提交都是在多节点设置上进行的，使用了PyTorch、DeepSpeed和HugeCTR进行优化。至关重要的是，我们通过RoCE v2优化了节点间通信，确保低延迟、高带宽的数据传输，这是高效分布式训练工作负载的关键所在。

Juniper Networks致力于以运营为先的方法，帮助客户管理整个数据中心生命周期，提供市场领先的意图驱动网络、AIOps和800Gb以太网能力。开放技术如以太网以及我们的Apstra数据中心结构自动化软件消除了供应商锁定，利用行业生态系统降低成本并推动创新，同时实现AI训练、推理、存储和管理网络中统一的网络运营。此外，严格预测试和验证的设计对于确保客户能够自主部署安全的数据中心基础设施至关重要。

联想

**联想利用MLPerf Training v4.0推动AI创新**

在联想，我们致力于为客户提供最前沿的AI解决方案，以变革行业并改善生活。为了实现这一愿景，我们投资于严格的研究和测试，利用最新的MLPerf Training v4.0基准测试工具。

**卓越基准测试：合作努力带来行业领先的成果**

通过与MLCommons的战略合作，我们能够每季度展示我们AI解决方案的性能和能力，彰显我们对创新和客户满意度的承诺。我们与NVIDIA和AMD等行业领导者在图像分类、医学图像分割、语音转文字和自然语言处理等关键AI应用上的合作，取得了卓越的成果。

**ThinkSystem SR685A v3配备8个NVIDIA H100（80Gb）GPU，而SR675 v3则配备8个NVIDIA L40s GPU：提供AI驱动的解决方案**

我们自豪地参与了这些挑战，使用了我们的ThinkSystem SR685A v3（配备8个NVIDIA H100（80Gb）GPU）和SR675 v3（配备8个NVIDIA L40s GPU）。这些强大的系统使我们能够开发和部署推动业务成果和改善客户体验的AI驱动解决方案。

**深化合作：与MLCommons的合作推动产品开发**

我们与MLCommons的合作为我们提供了宝贵的洞察，让我们了解我们的AI解决方案如何与竞争对手比较，设定客户期望，并使我们能够不断改进我们的产品。通过这种合作，我们可以与行业专家密切合作，推动增长，并最终为我们的客户提供更好的产品，因为客户始终是我们的首要任务。

NVIDIA

NVIDIA加速计算平台在MLPerf Training v4.0中表现卓越。NVIDIA Eos AI SuperPOD在基于GPT-3 175B的大语言模型预训练基准上，性能相比去年NVIDIA的提交提升了三倍多。Eos通过更大规模和全面的全栈工程实现了这一成就，其特点在于连接了11,616个NVIDIA H100 Tensor Core GPU和NVIDIA Quantum-2 InfiniBand网络。此外，由于对NVIDIA软件栈的多项优化，NVIDIA 512个H100 GPU的提交相比一年前快了27%。

随着企业寻求定制预训练的大语言模型，LLM微调正成为一个关键的行业工作负载。在这一轮基准测试中，MLPerf新增了基于Llama 2 70B的低秩适应（LoRA）技术的LLM微调基准。NVIDIA平台在这一任务中表现出色，能够从8个GPU扩展到1,024个GPU。在其MLPerf Training首秀中，NVIDIA H200 Tensor Core GPU的性能比H100提升了14%。

NVIDIA还将Stable Diffusion v2的训练性能提高了多达80%，并在与上轮相同的系统规模下提交了结果。这些进步反映了对NVIDIA软件栈的多项改进。在基于RGAT的新图神经网络（GNN）测试中，配备H100 GPU的NVIDIA平台在小规模和大规模上均表现出色。H200进一步加速了单节点GNN训练，性能比H100提升了47%。

NVIDIA AI生态系统的广泛覆盖体现在，共有10家NVIDIA合作伙伴提交了令人印象深刻的结果，包括ASUS、Dell、Fujitsu、Giga Computing、HPE、联想、Oracle、Quanta Cloud Technology、Supermicro和Sustainable Metal Cloud。

MLCommons在将最佳实践引入AI计算基准测试中发挥着至关重要的作用。通过提供同行评审的、苹果对苹果的AI和HPC平台比较，并紧跟AI计算快速变化的步伐，MLCommons为各地公司提供了指导重要采购决策的关键数据。

Oracle

Oracle云基础设施（OCI）提供AI基础设施、生成式AI、AI服务、机器学习服务以及我们Fusion应用中的AI功能。我们的AI基础设施组合包括由NVIDIA H100、NVIDIA A100和NVIDIA A10 GPU驱动的裸金属实例。OCI还提供由NVIDIA A10 GPU驱动的虚拟机。至2024年中期，我们计划引入NVIDIA L40S GPU和NVIDIA GH200 Grace Hopper超级芯片。

在高端BM.GPU.H100.8实例的MLPerf Training基准测试中，OCI的表现证明，无论是在本地还是云基础设施部署中，它都能提供至少与其他部署相匹配的高性能。这些实例每个节点配备八个NVIDIA GPU，得益于RoCEv2支持高效的NCCL通信，训练性能得到了大幅提升。基准测试在1个节点、8个节点和16个节点集群上进行，对应8个、64个、128个NVIDIA H100 GPU，并且在从1个节点扩展到16个节点时，我们观察到了线性扩展。这些GPU经过了RAIL优化。配备H100 GPU的GPU节点可以通过高性能RDMA网络集群，形成数万个GPU的集群。

Quanta Cloud Technology

Quanta Cloud Technology（QCT），作为全球领先的数据中心解决方案提供商，在支持HPC和AI工作负载方面表现卓越。在最新的MLPerf Training v4.0中，QCT通过封闭组中的两套系统提交，展现了其卓越的承诺。这些提交覆盖了图像分类、物体检测、自然语言处理、LLM、推荐系统、图像生成和图神经网络等任务。QuantaGrid D54U-3U和QuantaGrid D74H-7U系统均成功达到了严格的质量目标。

QuantaGrid D74H-7U是一款双Intel Xeon可扩展处理器服务器，配备八路GPU，采用NVIDIA HGX H100 SXM5模块，支持无阻塞的GPUDirect RDMA和GPUDirect Storage。其硬件设计和软件优化确保了顶级性能，使其成为计算密集型AI训练的理想选择。

QuantaGrid D54U-3U是一款灵活的3U系统，可容纳最多四个双宽或八个单宽加速器，配备双Intel Xeon可扩展处理器和32个DIMM插槽。这种灵活的架构旨在优化各种AI/HPC应用。在配置了四个带NVLink桥接适配器的NVIDIA H100-PCIe 80GB加速器后，该系统在本轮基准测试中表现出色。

QCT致力于为学术和工业用户提供全面的硬件系统、解决方案和服务。我们公开分享MLPerf结果，包括训练和推理基准，以保持透明度。

Red Hat + Supermicro

Supermicro，作为大规模AI数据中心基础设施的构建者，与全球领先的企业开源解决方案提供商Red Hat Inc合作，首次在MLPerf Training基准测试中进行了基于LoRA技术微调的LLM llama-2-70b测试。

GPU A+服务器AS-4125GS-TNRT具有灵活的GPU支持和配置选项：支持主动和被动GPU，以及双根或单根配置，最多可容纳10个双宽全长GPU。此外，双根配置直接连接八个GPU，无需PLX开关，以实现最低延迟并提高性能，这对于客户在AI和HPC工作负载中面临的高要求场景非常有利。

此次提交展示了在类似硬件上与其他提交在误差范围内的性能表现，同时提供了卓越的开发者、用户和DevOps体验。

在此，您可以获取Red Hat OpenShift AI的免费60天试用。

Sustainable Metal Cloud (SMC)

Sustainable Metal Cloud（SMC）作为ML Commons的新成员，由新加坡Firmus Technologies公司开发，是一家提供AI GPU云服务的公司，它采用了自主研发的“Sustainable AI Factories”单相浸没平台。SMC的运营主要立足亚洲，并正在全球范围内扩展其GPU集群和基础设施网络，其中包括NVIDIA H100 SXM加速器。

我们首次发布的MLPerf结果显示，客户在使用我们的GPU云服务训练模型时，不仅能够获得世界级的性能，还能显著减少能源消耗。特别地，我们的GPT-3 175B模型在搭载512个NVIDIA H100 GPU并连接NVIDIA Quantum-2 InfiniBand网络时，总能耗仅为468千瓦时，与传统风冷基础设施相比，节能效果显著。

我们一直致力于推动AI运行和训练过程中的能效议程。经过MLCommons验证的结果突显了我们对这一目标的坚定承诺。我们对GPT-3 175B的总功率结果深感自豪，这充分证明了我们的解决方案在扩展时能够显著减少整体功耗。而这一切都得益于我们独特设计的Sustainable AI Factories。

随着AI技术的快速发展，减少每个AI工厂在各方面的能源使用变得至关重要。据估计，新建立的具备AI能力的数据中心年能源需求在5-8GWh之间，这可能会超过美国预计的年新增发电能力3-5GWh。

作为ML Commons的一部分，我们致力于展示前沿技术，设定最佳实践的基准，并倡导长期的节能措施。

Tiny Corp

在最新一轮的MLPerf Training v4.0（封闭组）基准测试中，Tiny Corp提交了ResNet50的基准测试结果。我们自豪地成为首个在AMD加速器上提交MLPerf Training基准测试的公司。

我们的测试结果表明，AMD加速器和NVIDIA加速器在性能上具备竞争力，这为用户在选择最适合的加速器时提供了更多选择，降低了高性能机器学习技术的入门门槛。

这些成果均基于tinygrad实现，tinygrad是一个从零开始构建、后端无关的神经网络库。它将神经网络简化为几个基本操作，从而能够针对各种硬件加速器进行高度优化。

Tiny Corp将继续推动机器学习性能边界的拓展，重点在于实现高性能计算的普及化。

\-----

Source:John Russell; MLPerf Training 4.0 – Nvidia Still King; Power and LLM Fine Tuning Added; June 12, 2024


\--【本文完】\---

近期受欢迎的文章：

1.  [MLPerf推理4.0结果揭晓，GenAI亮相；NVIDIA继续稳居榜首，保持主导地位](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494911&idx=1&sn=07c29236ae31df5d61a422d5c3d71c07&chksm=ce8837f4f9ffbee20ec80fba21561a076b231c7a0a8b44d035bea62af16e5a29879a9767387e&scene=21#wechat_redirect)

2.  [MLPerf发布最新推理和全新存储基准测试结果](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490458&idx=1&sn=6388031bcb3fa46950ea34cf2eb6ac43&chksm=ce8bc091f9fc498728fe22f9e8f505195e711af04ad95b366110d81bebfe69ab2a81718188d4&scene=21#wechat_redirect)

3.  [GPU计算的工作原理](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495461&idx=1&sn=3ae0b64235237bf96050354d224718c2&chksm=ce88342ef9ffbd384785555cb2f26493676f32ea088ce084eaaef011f292c6e96c2116cfe68e&scene=21#wechat_redirect)

4.  [GPU云：成本优势剖析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493576&idx=1&sn=bedd570ae77c1897b0f5b01b975717be&chksm=ce883cc3f9ffb5d57dd88b57aa8f946d81a86e6062024621c00819d12483c523ebeb31a08339&scene=21#wechat_redirect)

5.  [AI数据中心：GPU供需压力与全球能源挑战](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493561&idx=1&sn=93774457768ceabe33deb114db96becf&chksm=ce883cb2f9ffb5a43bff8e499e2f5009f73fca077993830c6385013ccbdbba55e0663be5db34&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
