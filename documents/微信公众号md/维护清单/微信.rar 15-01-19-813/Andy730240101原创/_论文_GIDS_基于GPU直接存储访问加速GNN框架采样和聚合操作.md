
【论文】GIDS：基于GPU直接存储访问加速GNN框架采样和聚合操作
==================================


摘要

图神经网络（GNN）正逐步成为处理图结构化数据的强大工具，在各种应用领域执行复杂的推理任务。尽管GNN在中等规模图上的表现已得到验证，但大规模图的训练仍面临重大挑战，主要是缺乏高效的图数据存储访问和缓存机制。现有的GNN训练框架通常使用CPU进行图采样（graph sampling）和特征聚合（feature aggregation），而模型权重的训练和更新则交由GPU处理。然而，我们的深入分析表明，CPU在图采样和特征聚合方面的性能远不及GPU。此外，当图数据及其嵌入超过CPU内存限制时，操作系统将产生额外的开销，如处理页面错误，导致硬件利用率低下，延长整体执行时间。

为解决上述问题，我们提出了基于GPU发起的直接存储访问（GIDS，GPU Initiated Direct Storage Access）数据加载器（dataloader），旨在实现面向GPU的大规模图GNN训练，并充分利用所有硬件资源，包括CPU内存、存储设备以及GPU内存。GIDS数据加载器通过使GPU线程直接从存储设备中获取特征向量，从而突破内存容量限制。此外，我们还引入了一系列创新解决方案，包括动态存储访问累加器、固定大小的CPU缓冲区以及带“窗口缓冲”（window buffering）的GPU软件缓存，以在系统中实现资源平衡，提升端到端的训练吞吐量。我们在TB级别的GNN数据集上进行了单GPU评估，结果显示，与当前最先进的DGL数据加载器相比，GIDS数据加载器可将整体DGL GNN训练流程加速高达582倍。

*   **论文题目**：GIDS: Accelerating Sampling and Aggregation Operations in GNN Frameworks with GPU Initiated Direct Storage Accesses


*   **源码链接**：https://github.com/jeongminpark417/GIDS


图神经网络（GNN）凭借其出色的表达能力，有效地捕捉了输入节点和边之间嵌入的丰富关系信息，从而在传统机器学习技术上显著提升了泛化性能。因此，GNN近年来备受瞩目，并在节点分类、推荐、欺诈检测和链接预测等基于图的机器学习应用中展示了其强大的有效性。
为了满足这一日益增长的需求，新的开源框架如PyTorch Geometric（PyG）、Spektral和Deep Graph Library（DGL）相继涌现，为GNN提供了所需的优化运算符。这些运算符包括用于在相关图节点之间聚合特征信息的消息传递机制，以及特定于图的神经网络计算层。尽管GNN框架充分利用了GPU的高吞吐张量运算能力，但GNN训练仍面临着计算需求超出其能力的挑战。一个主要挑战在于，随着图数据集规模的迅速增长，它们无法适应有限的GPU内存容量。为了解决这一挑战，像DGL这样的框架采用了统一虚拟寻址（UVA）技术，将图结构数据和特征数据存储在CPU内存中，使GPU核心能够高效地执行子图提取和特征聚合操作，并从CPU内存中直接访问图数据，无需进行复制。
然而，对于那些规模庞大到无法适应CPU内存的图数据，UVA方法便显得力不从心。为了支持大规模GNN训练，传统上采用了以下几类解决方案：（a）多节点/多GPU方法，通过将图数据在节点或GPU上进行分区来实现；（b）平铺方法，利用图分区将图数据的块移入和移出GPU内存；（c）内存映射文件技术，将存储在磁盘上的图数据映射到GPU的虚拟地址空间，使GPU能够直接访问数据而无需将整个数据集加载到内存中。先前的研究对内存映射文件方法进行了扩展，并引入了内存中的缓存机制来减少存储访问开销。
尽管概念上相对简单，但在GNN训练中使用内存映射文件技术仍然面临着性能上的挑战。这主要是由于处理页面错误所产生的沉重软件开销，以及从存储中检索数据所产生的长延迟，这种延迟往往是无法容忍的。存储延迟比DRAM访问延迟长两到三个数量级，成为GNN训练过程中的瓶颈。这主要是由于图数据的稀疏和不规则访问模式，以及内存映射文件方法无法有效重叠这些访问的延迟，从而导致整体性能不佳。在第2.3节中，我们将展示在使用内存映射文件时，GNN训练流程中的采样和特征聚合阶段占据了主导地位，严重限制了整体GNN训练性能。
在本文中，我们提出了一种名为GPU发起的直接存储访问（GIDS）数据加载器的新方法。该方法充分利用了GNN的特定特性，高效地整合了所有涉及的硬件资源（包括CPU内存、存储和GPU内存），旨在解决大规模图上的GNN训练挑战。
图1展示了使用GIDS数据加载器的GNN训练工作流程。首先，GIDS将图的特征数据保留在存储中，因为对于大规模图而言，特征数据通常占据了总图数据集大小的绝大部分（详见表4）。GIDS通过利用BaM技术，允许GPU线程直接访问特征数据。通过利用GPU线程级的大量并行性，GIDS能够重叠多个存储访问的延迟，从而克服了长时间存储访问延迟的问题。然而，为了实现SSD的峰值带宽，确保足够数量的并发存储访问请求至关重要。存储访问请求的数量可能因采样参数或硬件配置的不同而有所变化。为了在任何环境下都能保持足够的重叠存储访问，GIDS创新性地采用了动态存储访问累加器技术，该技术利用图采样过程的独立性，基于系统硬件规格自动合并迭代。
其次，GIDS将图结构数据固定在CPU内存中，尽管其大小与特征数据相比通常较小，但这样做可以通过UVA零数据复制传输实现GPU图采样，从而避免I/O放大和缓存污染。第三，GIDS允许用户为恒定CPU缓冲区保留CPU内存，通过将访问从存储重定向到该缓冲区，为热节点实现更高的特征聚合有效带宽，特别是在PCIe带宽未充分利用时。
最后，GIDS为BaM应用定义的软件缓存分配了GPU内存，用于存储最近访问节点的特征数据，以最小化存储访问。作为对缓存设计的新贡献，我们引入了一种新颖的窗口缓冲技术，该技术利用图采样过程的时间灵活性，通过跨小批次利用局部性来进一步提高GPU缓存的利用率。
*   我们详细分析了现有GNN框架在训练大型图数据集时所面临的局限性，并明确指出，现有的CPU发起方法并不能满足GPU加速的GNN训练需求。
*   我们引入了一种全新的动态存储访问累加器，它能够准确估算出所需的重叠存储访问请求数量，从而确保BaM系统能够达到其SSD带宽的峰值。这一累加器通过解耦图采样阶段和训练阶段，并允许前者先行执行，从而自动保持足够数量的存储请求。
*   我们对GNN训练流程中各个阶段之间的逻辑依赖关系进行了深入分析，并提出了一种名为窗口缓冲的创新优化策略。该策略使得GIDS数据加载器能够预见未来的节点访问模式，进而优化其缓存淘汰策略。
*   我们利用反向页面排名分数对热节点进行分类，并将其存储在恒定的CPU缓冲区中。当PCIe带宽因SSD带宽限制而未能充分利用时，我们将部分存储访问重定向至CPU内存，从而有效提高了GIDS数据加载器的有效带宽，使其超出了有限的SSD带宽限制。
*   我们通过使用无法适应CPU内存的十亿级数据集来评估性能，并展示了GIDS数据加载器的出色效果和灵活性。基于NVIDIA A100 GPU和512GB CPU内存容量的实验结果显示，GIDS数据加载器在整体训练速度上实现了高达582倍的加速，远超当前最先进的GNN数据加载器。
在本节中，我们首先对GNN模型进行了概述，接着介绍了基于小批量和采样的GNN训练方法。随后，我们详细解释了用于大规模GNN训练的最新框架及其所面临的挑战。
**2.1 图神经网络（GNN）**

图神经网络（GNN）近年来因其在解决机器学习问题时能够融合图结构信息而备受瞩目 \[3, 6, 20, 35\]。这些网络由多个层级构成，通过逐层传递消息来运作。

给定图 G(V, E)，其中V为顶点集，E为边集，对于每个顶点 v ∈ V，其节点特征向量表示为 xv。顶点 v 在第 l 层的节点嵌入表示为 hv，其中 hv 初始化为 v 的特征向量 xv。GNN 使用特定方程更新节点嵌入：


其中，N(v) 定义了节点 v 的邻域集合，hw 表示邻居节点 w 在第 l 层的节点嵌入，f 是一个参数化的更新函数。

图数据主要由两部分组成：图结构数据和节点特征数据。图结构数据描述了图的边和节点关系，而节点特征数据则反映了每个节点的特性。稀疏矩阵格式，如坐标（COO）格式和压缩稀疏列（CSC）格式，常用于存储图结构数据；而节点特征则常存储在一个 N × D 的矩阵中，其中 N 是图中节点的总数，D 是每个节点特征的维度。节点特征的大小虽有所差异，但通常介于512B到4KB之间。对于拥有数十亿节点的大规模图，节点特征数据可能达到数十TB之巨。因此，在内存容量有限的情况下，如何有效管理大规模GNN训练的节点特征数据成为一项极具挑战性的任务。

**2.2 GNN训练流程**

在大型图数据集上训练GNN主要涉及四个阶段：图采样、特征聚合、数据传输和模型训练。为实现高效计算和可扩展性，这些模型通常采用小批量训练策略 \[18, 29, 41\]。本节将简要介绍小批量技术及其在GNN训练流程中的关键阶段。

2.2.1 小批量训练

GNN模型的小批量训练涉及将图划分为较小的子图，并对每个子图进行网络训练。每次训练迭代中，一批子图会被加载到GPU内存中进行计算。选择合适的批量大小对于防止GPU内存溢出至关重要。此外，小批量训练还能提高并行性，因为不同的GPU可以同时处理不同的小批量，从而显著提高训练速度和效率，使其成为众多GNN模型的优选方法。先前研究表明，相较于全数据集训练，小批量训练神经网络具有更快的收敛速度和更好的优化效果 \[18, 29, 41\]。

2.2.2 节点采样


仅依赖小批量训练并不能完全解决处理大型图时的可扩展性问题。即使在采用较小的批量大小时，由于收集k-跳邻居时内存占用呈指数增长，训练成本仍可能居高不下。GraphSAGE \[11\] 引入了邻居采样的概念来应对这一挑战。GraphSAGE通过随机采样固定数量的邻居节点来减少计算和内存开销，而非包含图中的所有节点。为确保训练过程中的随机性，GraphSAGE采用均匀随机选择方法进行邻居采样。图2展示了具有2跳计算图的邻居采样示例。在此例中，采样大小设为3，意味着每个目标节点最多选择三个邻居节点。通过两个层级，采样的子图包含10个（1 + 3 + 6）顶点和9条边。

2.2.3 节点特征聚合

在小批量训练前，必须聚合或收集小批量的采样子图的节点特征。对于节点特征数据能够容纳在CPU内存中的较小图，可先将整个特征数据加载到CPU内存中。随后，从CPU内存中收集每个小批量的采样子图的节点特征，并传输至GPU内存。然而，当原始图的节点特征数据超出CPU内存容量时，最先进的方法 \[19, 49\] 采用从存储器中先将采样子图的节点特征收集到CPU内存中的缓冲区，再将缓冲的特征数据从CPU内存传输到GPU内存的策略。

**2.3 现有GNN框架的限制**

当前最先进的GNN框架，例如DGL \[49\] 和PyG \[8\]，通常采用了混合CPU-GPU训练系统，其中CPU负责数据准备，而GPU则承担模型训练的任务。然而，我们的分析结果显示，这种混合训练模式可能导致GPU的利用率显著低下，并且训练时间并不理想。图3详细对比了在CPU和GPU上执行GNN训练流程中数据准备阶段（即节点采样和节点特征聚合）的节点特征向量请求生成速率。作为参照，图3也展示了GPU上运行的训练内核能以每秒2900万请求的速率消耗聚合的节点特征。为了最大化GPU的利用率并最小化大图GNN的训练时间，请求生成速率必须至少与消耗速率相匹配，甚至需要超过它。


然而，如图3所示，即便在CPU上使用多个线程（在此次实验中，当线程数超过某个阈值后，速率趋于平稳，最终约为16个线程），数据准备阶段仍然无法生成超过410万特征向量请求/秒。这是因为采样计算涉及对图的重复遍历，以及对其边和节点的访问，这使得CPU难以跟上GPU加速训练内核的消耗速率，主要是因为CPU受限于其内存带宽和线程级并行性的能力。相较之下，GPU可以生成高达7700万特征请求/秒，这远超过了与训练内核消耗速率相匹配所需的速率。基于这些观察结果，本文将重点关注将数据准备阶段迁移至GPU上的GNN训练流程。


现有的GNN框架在处理无法完全加载到CPU内存中的图数据集时，通常会回退到使用CPU进行图采样和特征聚合。其核心思想是通过将节点特征向量文件内存映射到CPU的虚拟地址空间，从而提供一种看似拥有无限虚拟内存的机制。这样，当CPU上的节点特征聚合计算所需的特征向量不在CPU内存中时，就会发生页错误。图4展示了使用DGL框架中内存映射文件方法的GNN训练过程。在节点特征聚合阶段，CPU会访问映射到其虚拟内存空间中的节点特征。当发生OS页缓存缺失时，OS的页错误处理程序会从存储器中将包含所请求特征的页面调入CPU内存。这种内存映射文件的方法，以及CPU执行的节点特征聚合，消除了预先将整个数据集加载或固定到CPU内存中的需求，并且只在需要时按需从存储器中调入正在使用的数据。


然而，不幸的是，内存映射文件方法使得节点特征聚合成为了整个训练流程中的瓶颈。我们对GNN训练过程中每个阶段的分析显示，迭代时间明显受到采样和节点聚合阶段的制约，如图5所示。例如，在我们评估中使用的最大的两个图IGB-Full和IGBH-Full中，训练阶段几乎可以忽略不计。这是因为对于大型图，页错误的额外开销加剧了数据准备吞吐量和模型训练吞吐量之间的差距。因此，提高在大型图上训练GNN的性能的关键在于大幅加速采样和特征聚合阶段（即数据准备阶段）。

先前的研究尝试通过特定的内存缓存机制来减少冗余的存储访问，或者利用流水线技术来隐藏图采样的时间，从而优化在CPU上运行的节点聚合和采样阶段的效率。然而，如图3所示，运行在CPU上的数据准备阶段甚至无法以足够高的速率生成节点特征请求，以匹配训练内核的消耗速率。要成功解决从存储器按需高效访问节点特征向量的问题，必须允许在GPU上运行的数据准备阶段直接向存储设备发出请求。

为此，我们基于最近发布的BaM \[31\]软件栈开发了GIDS数据加载器。这个软件栈使GPU能够直接访问存储设备，从而消除了在访问特征向量数据时由OS页错误产生的开销。

**2.4 BaM系统**

BaM系统\[31\]旨在解决大数据GPU应用中的存储延迟问题。BaM的核心思想是让GPU线程能够直接访问存储。由于GPU可以启动大量的线程来直接访问存储，而无需产生CPU-GPU同步或引入CPU软件开销，因此GPU能够充分利用其并行性来隐藏较长的存储访问延迟，并在存在足够数量的并发存储访问请求时实现峰值存储带宽。

然而，将BaM直接应用于GNN训练流程的数据准备阶段会导致系统中关键资源的使用不均衡，从而严重影响端到端的性能。因此，我们提出了一套创新的技术方案，旨在改变数据准备阶段中硬件资源的使用方式，从而显著提高端到端的GNN训练时间。

3 系统设计

为了解决现代大规模GNN训练所面临的挑战，我们设计并实现了GIDS数据加载器。该加载器能够实现大图的完全面向GPU的GNN训练，并有效利用硬件资源。本节将详细描述GIDS数据加载器的设计和优化。

**3.1 GIDS数据加载器系统概述**

GIDS数据加载器通过充分利用所有可用的硬件资源，显著提升GNN的性能和可扩展性，特别是在处理无法全部载入CPU内存的节点特征时。本节将详细阐述如何利用各种资源来加速GNN数据准备过程。图1展示了利用GIDS数据加载器进行GNN训练的工作流程。

**GPU**：如第2.3节所述，GIDS数据加载器将数据准备阶段从CPU转移至GPU。如图3所示，运行在GPU上的采样和节点特征聚合阶段的请求生成速率已超越GPU训练内核的处理能力。

**存储**：为了克服内存容量限制，GIDS数据加载器将特征数据存储在外部存储器中。为了应对存储访问瓶颈的挑战，GIDS数据加载器采纳了BaM系统\[31\]，使得GPU线程可以直接访问存储器，从而绕过了CPU页错误处理的软件开销。

GIDS数据加载器还配备了一种新颖的**动态存储访问累加器**，它能够将图采样和特征聚合过程的迭代合并，确保产生足够数量的并发存储访问（详见第3.2节）。

**CPU内存**：GIDS数据加载器将图结构数据常驻在CPU内存中，因为采样过程所访问的图结构数据（4-8字节）相比聚合过程访问的节点特征数据（512-4096字节）呈现出更细粒度的访问模式。尽管图结构数据被锁定在内存中，但这并不会引发内存容量问题，因为它仅占整个数据集的一小部分，通常约为5%。即使面对千兆字节级别的图表，结构数据也能轻松容纳在CPU内存中（参见表4）。

GIDS数据加载器还将CPU内存的一部分作为可配置缓冲区，用以固定节点特征数据的一个子集。这个缓冲区能将热点节点的存储访问重定向到CPU的**常量缓冲区（constant buffer）**，从而扩展有效特征聚合带宽，使之超越可用的SSD带宽（详见第3.3节）。

**GPU内存**：GIDS数据加载器利用BaM的应用定义软件缓存，将最近访问的节点特征数据临时缓存在GPU内存中。这减少了存储访问次数，并提升了特征聚合的性能。此外，GIDS数据加载器通过提前几次迭代运行数据准备阶段，并在**窗口缓冲区（window buffer）**中维护一个节点访问列表，利用GNN特有的数据访问模式来提高GPU软件缓存的命中率（详见第3.4节）。

**3.2 动态存储访问累加器**

GIDS数据加载器利用BaM系统以及GPU提供的大规模线程级并行性，有效地处理了特征聚合过程中的存储延迟。为了实现这一点，关键在于在特征聚合阶段维持足够数量的并发存储访问请求，以最大化峰值存储吞吐量的利用率。

借助BaM系统，特征聚合内核可以分为三个不同阶段。首先是初始阶段，从特征聚合开始直到第一次从SSD获取数据；其次是稳态阶段，此时从SSD接收的数据达到了最大IOPS；最后是终止阶段，即从处理最后一个SSD访问请求到特征聚合过程结束的时间段。在初始和终止阶段，SSD带宽利用率几乎为零，而在稳态阶段则达到峰值。根据这些信息，我们可以通过以下数学方程计算出维持峰值SSD读取吞吐量所需的并发存储访问请求数：


其中𝑁𝑎𝑐𝑐𝑒𝑠𝑠定义了必须随时间维持的并发存储访问数量。𝑇𝑖、𝑇𝑠和𝑇𝑡分别代表初始、稳态和终止阶段的时间。𝐼𝑂𝑃𝑝𝑒𝑎𝑘表示每个SSD的峰值IOPS，而𝐼𝑂𝑃𝑎𝑐ℎ𝑖𝑒𝑣𝑒𝑑则是特征聚合阶段每个SSD实际达到的平均IOPS。最后，𝑁𝑠𝑠𝑑是连接到单个GPU的SSD数量。

通常，通过使𝑇𝑠远大于𝑇𝑖 + 𝑇𝑡来确定𝑁𝑎𝑐𝑐𝑒𝑠𝑠的值，这可以根据所用系统的经验来设定。简单地说，可以通过增加小批量的大小来延长𝑇𝑠。尽管小批量的大小可以根据可用的计算资源和特定任务需求进行调整，但由于训练质量的考虑，可能无法将其增加到某个阈值以上。因此，需要通过合并连续迭代的数据准备来消除小批量之间的停顿和启动边界，从而有效地增加𝑇𝑠。静态设置要合并的迭代次数以有效隐藏存储延迟的BaM系统并不简单。将数字设置得太小会导致𝐼𝑂𝑃𝑎𝑐ℎ𝑖𝑒𝑣𝑒𝑑较低，而将数字设置得太高则会导致过多的缓冲区内存使用。

所需的并发存储访问次数取决于SSD的特性，具有更高延迟𝑇𝑖的SSD需要更多并发访问。此外，如果连接了多个SSD以增加总体SSD带宽，则所需的并发存储访问数量与SSD数量呈线性关系。此外，GIDS数据加载器利用CPU和GPU内存，通过将一些存储访问重定向到CPU/GPU内存来放大特征

基于这一观察，动态存储访问累加器将图采样和特征聚合过程的迭代进行了合并，以便能够维持随时间变化的足够数量的并发存储访问。首先，它根据提出的数学模型计算出所需节点访问的阈值。累加器会预先执行未来迭代的图采样过程，直到节点访问次数超过这一阈值。此时，GIDS数据加载器会进入稳态，将节点特征向量检索到GPU内存中的小批量缓冲区中，并在完成旧迭代的访问后立刻开始新的迭代。训练阶段则通过从批处理缓冲区中取出下一个小批量，并对其进行模型训练来取得进展。

值得注意的是，所需节点访问次数会受到重定向到CPU/GPU内存的存储访问数量的影响。因此，动态存储访问累加器会实时跟踪重定向的存储访问次数，并根据实际情况动态调整阈值。

**3.3 常量CPU缓冲区**

通过利用GPU的大规模并行性和足够数量的并发存储请求，GIDS数据加载器能够在特征聚合期间实现峰值SSD读取带宽。但需要注意的是，单个SSD的峰值读取带宽往往远低于PCIe带宽，通常仅为32GB/s左右。例如，英特尔Optane SSD的峰值读取IOPs约为每秒150万个请求，以4KB缓存线粒度计算相当于6GB/s的带宽\[15, 31\]，而NAND Flash SSD则只能达到每秒最大80万个请求，约3.2GB/s的带宽。

为了克服这一挑战，BaM系统\[31\]通过将多个SSD连接到单个GPU来线性扩展集体SSD带宽，以尽可能接近PCIe带宽的饱和状态。然而，对于GNN开发人员来说，实现这样的系统可能并不实际，因为通常需要将至少4到5个英特尔Optane SSD连接到单个GPU。如果使用三星980pro SSD，可能需要更多的SSD，甚至超过10个或更多，才能充分饱和PCIe带宽。

为了在PCIe带宽利用不足时放大特征聚合过程的有效带宽，GIDS数据加载器利用CPU内存作为常量CPU缓冲区。当CPU内存可用时，GIDS允许用户将CPU内存的可配置部分作为常量CPU缓冲区，以固定部分特征数据在CPU内存中。

当请求的特征数据位于常量CPU缓冲区中时，特征表的访问将被重定向至常量CPU缓冲区。在GIDS数据加载器的存储访问累加器的协助下，我们依然能够保持足够数量的存储访问来隐藏存储延迟，从而维持峰值SSD读取带宽。由于这些重定向的访问由CPU内存管理，特征聚合过程的有效带宽会随着重定向访问数量的增加而相应增加，直至GPU入口PCIe带宽得到充分利用。

为了最大化常量CPU缓冲区的利用率，必须优化重定向访问的数量。这可以通过利用图采样过程的访问模式来实现。先前的研究\[25\]表明，使用加权逆页面排名作为区分热节点和冷节点的指标可以有效解决这一问题。因此，GIDS数据加载器会选择性地在常量CPU缓冲区中保留具有最高加权逆页面排名的节点。此外，当使用其他指标更适合于识别热节点时，GIDS数据加载器还为用户提供了在静态GPU缓冲区中固定哪些节点的灵活性。

**3.4 窗口缓冲**

尽管GIDS数据加载器可以有效处理存储延迟，并在特征聚合期间实现接近PCIe的带宽，但存储的读取带宽与GPU内存的带宽相比仍低几个数量级。最新的NVIDIA GPU搭载的高带宽内存2（HBM2）可以提供高达2TB/s的带宽\[1\]，而存储读取带宽则受到A100的32GB/s PCIe吸入带宽的限制。因此，高效利用GPU内存对于放大有效带宽并进一步加速特征聚合过程至关重要。

为了解决带宽不足的问题，GIDS采用了BaM的GPU应用定义软件缓存机制。与专注于节省DRAM带宽的GPU硬件缓存不同，GIDS的软件缓存主要致力于节省存储带宽。BaM的软件缓存策略基于随机驱逐原则，它会临时存储先前访问过的缓存行。

然而，当图数据集的大小远超GPU缓存容量时，由于邻域采样过程的随机性，实现节点特征数据的高重用率变得颇具挑战。在这种情况下，准确预测哪些缓存行在近期内会被重用就变得至关重要。

为了应对这一挑战，GIDS数据加载器创新性地引入了窗口缓冲技术，并将其与软件缓存相结合。与传统的框架不同，GIDS充分利用了BaM的软件定义缓存功能，该功能允许我们定制化缓存行的驱逐策略。窗口缓冲技术通过避免通过小批量预先查找可重用节点特征向量的逐出操作，来减少缓存抖动。这是通过配置一定数量的迭代来执行图采样操作，从而填满窗口缓冲区，并确保重用节点的特征向量不会在窗口缓冲区中被逐出。因此，数据加载器能够预先检索未来迭代所需的采样节点列表。


具体来说，如图6所示，在GIDS数据加载器的工作流程中，窗口缓冲区首先被填充了接下来几次迭代中将要采样的节点ID（步骤1）。一旦窗口缓冲区填充完毕，当前小批量中的采样节点ID会与窗口缓冲区中的节点ID进行比较（步骤2）。随后，系统会生成一个列表，列出下一次迭代中将被重用的节点以及它们的重用次数（步骤3）。然后，这些信息会用来更新软件缓存的元数据，这些元数据跟踪每个节点在下一次迭代中的重用次数（步骤4）。

在更新过程中，当未来重用计数器的值从0变为任何正数时，相应节点在GPU缓存中的状态会从“可驱逐”状态转变为“使用中”状态，以确保该缓存行不会被逐出。如果计数器值已经为正数，则状态会保持为“使用中”（步骤5）。在特征聚合阶段，每次重用节点时，计数器值都会相应减少。当计数器值归零时，该缓存行的状态会重新设置为“可驱逐”，以便其他线程可以安全地将其逐出。这种方法显著减少了缓存抖动，从而提高了GPU上GNN特征聚合的性能。

**3.5 CPU内存中的图结构数据**


如图5所示，尽管图采样是一个顺序过程，但GPU上的图采样吞吐量往往高于CPU。这是因为对于大规模图形，图采样过程尤为关键。提升这一过程性能的基本方法是利用并行性来隐藏延迟，而GPU自然提供了这种并行性。如图7所示，GPU在所有三个数据集上的性能均超越了CPU，其中在中等数据集上的性能提升甚至超过了3倍。然而，将图结构数据存储在存储器中会引发一系列问题。

首先，与特征聚合过程相比，图采样过程的数据访问粒度较小，这导致了显著的I/O放大效应。这是因为存储设备的数据访问通常以页面粒度进行，例如4KB，这意味着即使只请求了一小段数据，整个缓存行也会从存储设备传输到GPU内存。其次，采样过程的随机数据访问模式使得GPU缓存难以有效利用数据局部性，这可能会降低特征聚合过程的性能。这是因为GPU内存是有限资源，而随机数据访问模式可能会污染GPU的软件定义缓存。

为了解决这些挑战，GIDS数据加载器采用了通过统一虚拟寻址（UVA）进行零拷贝数据传输的方法来处理图结构数据。我们的数据加载器允许用户将节点特征数据存储在存储设备上，同时将图结构数据固定在CPU内存中。这使得在CPU或GPU上执行图采样过程成为可能。这种方法之所以实用，是因为与节点特征数据相比，图结构数据相对较小，即使对于预计在未来将要处理的TB级图形数据，也是如此，如表4所示。

4 评估

**4.1 实验设置**

**环境**：表1详细列出了用于评估的所有系统配置。我们在配备NVIDIA A100-40GB GPU和1TB DDR4 CPU DRAM的AMD EPYC高端服务器级系统上，将GIDS与最先进的基准数据加载器进行了性能对比。此外，为了评估在不同CPU内存容量下的性能表现，我们分别锁定了768GB和512GB的CPU内存进行测试。实验中，我们使用了Intel Optane PCIe Gen4 NVMe SSD作为默认的存储设备。为了全面评估整体性能，我们还对Samsung 980 Pro SSD进行了性能测试。


**数据集**：为了全面评估GIDS数据加载器在超大规模图数据集上的性能，我们选用了四个真实世界的数据集进行深度测试，包括IGB-Full \[19\]、IGBH-Full \[19\]、ogbn-papers100M \[13\]以及MAG240M \[39\]。表2详细列出了这些数据集的关键特性，如节点和边的数量、节点特征数据的维度以及图的类型。值得一提的是，ogbn-papers100M和MAG240M数据集规模适中，能够轻松加载至我们评估系统的CPU内存中。

**GIDS 实现**：为了将GIDS数据加载器付诸实践，我们对DGL \[49\]进行了扩展。在实现过程中，我们利用BaM \[31\]创建了新的扩展功能，支持用户级GPU直接存储访问，从而实现了基于存储的特征收集。此外，我们还对DGL数据加载器类进行了升级，整合了GIDS的核心功能。用户只需在初始化DGL数据加载器时启用GIDS标志，即可轻松使用GIDS数据加载器。

**模型选择**：在本次评估中，我们选用了两种主流的采样技术——邻域采样 \[11\] 和层次采样LADIES \[51\]——来检验GIDS数据加载器的性能。所有模型均配置了128的隐藏维度，并采用了包含三个采样层的结构，小批量大小设为4,096。

**GIDS 数据加载器配置**：在默认配置下，我们为GPU软件定义缓存分配了8GB的GPU设备内存，并为数据集预留了CPU内存的10%。在测试过程中，我们使用了单个NVMe SSD，既为GIDS数据加载器服务，也为DGL基准数据加载器提供支持。

**基准线比较**：为了全面评估GIDS的性能优势，我们将GIDS与扩展为使用内存映射文件的DGL数据加载器进行了对比。我们利用NumPy的memmap函数为图数据创建了一个内存映射数组张量。此外，我们还实现了一个BaM数据加载器，将BaM系统集成到DGL数据加载器中，并将其与GIDS进行了对比，以突显GIDS的创新之处。同时，我们也与Ginex \[28\]进行了性能比较。但需要注意的是，Ginex仅支持同质图和邻域采样技术。

**执行时间测量**：在处理巨量图数据集时，训练过程通常耗时较长，特别是对于基准线方法。因此，我们选择测量预热阶段（即经过1,000次迭代后）的100次迭代执行时间作为评估指标。我们采用了前文所述的模型配置，小批量大小通常在1GB到3GB之间。这样的设置对mmap和Ginex基准线是有利的，因为我们不测量存储延迟开销，从而避免了基准线在首次1,000次迭代时因CPU内存中页面缓存预热而对性能评估产生干扰。然而，对于GIDS数据加载器而言，仅需10次迭代即可完成GPU软件定义缓存的预热，而基准线方法由于缓存未命中较多，更易受到存储延迟的影响。

**4.2 估计所需的重叠存储访问次数**

在第3.2节中，我们构建了一个数学模型，用以估算实现目标SSD带宽所需的重叠存储访问次数。为了验证模型的准确性，我们选用了两种不同类型的SSD——Intel Optane SSD和Samsung 980 Pro SSD，并测量了不同重叠存储访问次数下的SSD带宽。随后，我们将实测的SSD带宽与模型预测的期望SSD带宽进行了对比分析。在本次评估中，我们将IO大小固定为4KB。在4KB IO大小下，Intel Optane SSD的峰值IOPs达到了1.5M，而Samsung 980 Pro SSD的IOPs则达到了70万。同时，两种SSD的延迟分别为Intel Optane SSD的11μs和Samsung 980 Pro SSD的324μs。此外，我们还额外添加了25μs的初始延迟，以考虑内核启动相关的开销，并捕捉初始软件成本。终止延迟则设为5μs。


图8展示了通过不同重叠SSD访问次数获得的SSD带宽与模型预测值之间的对比。尽管存在延迟波动，但我们的模型在接近峰值带宽时仍能够准确估算SSD带宽。例如，若我们的目标是实现SSD IOPs的95%，模型预测Intel Optane SSD需要约812次访问，而我们通过1024次重叠访问实际达到了这一目标。这些结果表明，我们的模型能够精确预测GIDS技术（如动态存储访问累加器）所需的重叠存储访问次数。

**4.3 动态存储访问累加器的影响**

在本次评估中，我们利用了两个与单个GPU相连的Intel Optane SSD，旨在验证动态存储访问累加器在提升性能方面的实际效果。在保持邻域采样扇出值（5,5）不变的前提下，我们将批量大小从32逐步调整至128。本次测试采用了IGBFull数据集，并重点监测了GPU PCIe入口带宽的情况。


图9详细展示了在不同配置下，GIDS数据加载器在特征聚合阶段所实现的GPU PCIe入口带宽。其中，BaM数据加载器通过将BaM系统集成至DGL数据加载器中实现其功能，而GIDS数据加载器则启用了窗口缓冲和常量CPU缓冲技术。

基准BaM数据加载器在批量大小为32、64和128时，分别实现了7.6 GB/s、9.4 GB/s和10.1 GB/s的PCIe入口带宽。鉴于Intel Optane SSD的峰值带宽约为5.8 GB/s，我们推算出峰值集合SSD带宽为11.6 GB/s。这表明在现有条件下，重叠存储访问次数不足以有效隐藏延迟，尤其是在批量大小为32时，这一现象尤为明显。然而，通过引入累加器，BaM数据加载器的性能得到了显著提升，分别达到了9.8 GB/s、10.4 GB/s和10.6 GB/s，这一表现更接近峰值带宽。

随着常量CPU缓冲和窗口缓冲技术的引入，性能差距进一步扩大。与未使用累加器的GIDS相比，采用累加器的GIDS分别实现了1.95倍、1.46倍和1.31倍的性能提升。在GIDS中，由于部分存储请求被重定向至GPU软件缓存或常量CPU缓冲区，因此并发存储访问次数有所减少，进而导致SSD带宽利用率降低。然而，在GIDS中，累加器的性能提升效果更为显著，因为它确保了即便是被重定向的存储访问也能充分利用峰值SSD带宽。尽管实际达到的SSD带宽略低于峰值，但这主要是由于GPU线程数量减少，无法同时将数据从CPU缓冲区复制到GPU内存。总体而言，动态存储访问累加器有助于用户提高其GNN模型的SSD带宽利用率，无论其硬件规格如何。

**4.4 常量CPU缓冲的影响**

本节将重点关注常量CPU缓冲对特征聚合性能的影响，特别是在PCIe带宽未得到充分利用的情况下。在本次评估中，GIDS数据加载器从包含单个SSD的存储中获取特征数据，该SSD用于IGB-full数据集。

对于所有数据加载器，我们始终将GPU软件缓存配置为8GB，同时不采用窗口缓冲技术。为了评估CPU缓冲的影响，我们系统地调整了其大小，范围从数据集大小的10%至20%。此外，我们还探讨了当采用反向页面排序算法确定哪些节点应固定在常量CPU缓冲区时，特征聚合性能的变化情况。


图10展示了当将特征数据的10%或20%固定在常量CPU缓冲区时，有效带宽的情况。基准GIDS数据加载器实现了6.6 GB/s的特征聚合带宽，略高于峰值SSD带宽（5.8 GB/s），因为它完全饱和了SSD带宽，并且部分访问被重定向至GPU软件缓存。然而，需要强调的是，基准数据加载器未能充分利用可用的GPU入口PCIe带宽。

相比之下，当使用20%的常量CPU缓冲区大小，特别是结合反向页面排序选择策略时，GIDS数据加载器的特征聚合吞吐量从10.4 GB/s增加至23.4 GB/s。这是因为有相当一部分存储访问被重定向至常量CPU缓冲区，从而将PCIe带宽利用率提升至SSD带宽之上。这些结果表明，GIDS数据加载器通过利用CPU资源的潜力，有效缓解了SSD上的资源约束，使其成为适用于广泛系统范围的实用解决方案。

**4.5 窗口缓冲区缓存优化的影响**

在本部分中，我们评估了GPU软件定义缓存优化对特征聚合过程的影响。为此，我们比较了使用基本GPU软件定义缓存的GIDS与使用窗口缓冲优化的GIDS的性能。为确保公平比较，我们采用了IGB-full数据集以及相同的邻域采样参数和迷你批处理大小，并评估了具有8 GB GPU软件缓存的性能。


为了准确衡量窗口缓冲技术的影响，我们将窗口缓冲区的深度从0逐步调整至4，再至8，同时监测特征聚合时间和GPU软件定义缓存命中率。当窗口缓冲区深度为0时，GPU软件定义缓存采用随机逐出策略，作为本次评估的基线。图11展示了相关结果，表明窗口缓冲技术有助于提高缓存命中率。当窗口大小为4时，缓存命中率提升了1.2倍，特征聚合时间缩短了约4%。

如果将窗口缓冲区的深度设置得过浅，相较于GPU缓存的大小，可能会呈现出与随机逐出策略相似的性能表现。举例来说，当迷你批处理大小为2GB，而GPU缓存大小为10GB时，前四个迷你批处理中的大部分节点特征仍会停留在缓存中，并遵循随机逐出的原则。因此，当窗口大小设置为四时，最佳命中率与随机逐出策略相差无几，难以实现明显的性能提升。

当我们将窗口缓冲区的大小增加至8时，缓存命中率提升了2.19倍，特征聚合时间缩短了1.13倍。这是因为窗口缓冲区的深度为将来迷你批次中将被重复使用的缓存节点特征提供了充足的信息，从而避免了跨迷你批次逐出可重复使用的缓存行，这与随机逐出策略有着显著的区别。当窗口缓冲区大小设置为8时，GPU缓存中的缓存节点特征数量已经超过了GPU缓存的容量。若要进一步增加窗口缓冲区深度，应相应增加GPU缓存的大小。

接下来，我们将比较不同大小的GPU软件缓存（4GB、8GB和16GB）下，窗口缓冲技术的性能表现。当启用窗口缓冲时，我们将窗口缓冲区的深度统一设置为16，适用于所有4GB、8GB和16GB的GPU软件缓存。


如图12所示，窗口缓冲技术展现了显著的性能改进效果。对于IGB-Full数据集，与不使用窗口缓冲的GIDS相比，其性能分别提升了1.20倍、1.18倍和1.12倍，其中GPU缓存大小分别为4GB、8GB和16GB。基准GPU软件缓存的命中率随着缓存大小的增加而提升，因为它能够利用更多的时间局部性。然而，即使是16GB的GPU缓存性能也不及带有窗口缓冲的4GB GPU缓存，因为GIDS的GPU缓存命中率受GPU缓存大小的影响相对较小，除非调整窗口缓冲区的深度。

然而，在增加窗口缓冲区深度时，我们需要权衡多个因素。首先，窗口缓冲区需要占用一定的内存空间。由于每个迷你批次的节点样本数量约为100万，因此每个迷你批次的样本节点列表会占用数兆字节的空间。尽管这个量级不算非常大，但较大的窗口大小会增加GPU内存的需求，因为窗口缓冲区中的采样节点列表必须在GPU内存中保留以供后续迭代使用。此外，较大的窗口大小意味着将来会有更大比例的GPU缓存被固定以供将来重用，这可能会增加GPU软件缓存中可用缓存行的争用。因此，我们需要仔细选择窗口缓冲区的大小，以确保更高的缓存命中率所带来的优势能够超过较大窗口缓冲区大小所带来的开销。默认情况下，GIDS数据加载器将窗口缓冲区的深度设置为8，但用户可以根据系统环境进行调整。值得注意的是，窗口缓冲区深度是一个可调参数，用户可以根据其硬件环境，如GPU内存大小，进行灵活调整。

**4.6 总体性能**

图13和图14分别展示了在同质和异构图上，基线和GIDS数据加载器的端到端（E2E）GNN训练时间，其中使用了Samsung 980pro和Intel Optane SSD。值得注意的是，Ginex不支持异构图的处理，因此，对于IGBH-Full和MAG240M数据集，Ginex的性能并未进行测量。在IGBH-Full数据集上，由于存储容量限制，我们使用了两个SSD进行评估。


如图13和图14所示，与DGL基线数据加载器相比，GIDS数据加载器实现了显著的加速效果，分别达到了Intel Optane SSD和Samsung 980pro SSD的8.3倍和582倍。其中，在Samsung 980pro SSD上的性能增益更为显著，这主要是因为基线数据加载器中的特征聚合过程受到了SSD延迟的限制，而Samsung 980pro SSD的SSD读取延迟约为Intel Optane SSD的30倍。此外，对于IGBFull和IGBH-Full数据集，性能增益明显大于ogbn-papers100M和MAG240M数据集的性能增益，这是因为后两者的图大小较小，能够完全加载到CPU内存中，因此在训练过程中，基线数据加载器不会产生大量的页面错误。

与Ginex相比，GIDS在使用Intel Optane SSD和Samsung 980pro SSD时分别实现了高达10.6倍和37.2倍的加速。Ginex旨在通过减少对存储的冗余访问来降低存储开销，但存储延迟仍然是其面临的一大挑战，导致了显著的性能开销。最后，GIDS还以1.3倍至3.1倍的优势超越了BaM数据加载器。这主要归功于GIDS对CPU和GPU内存的高效利用，以及其对存储访问的最小化处理，从而实现了更高的有效带宽。

**4.7 GIDS在分层抽样中的性能表现**

我们进一步比较了GIDS与分层抽样技术（如LADIES \[51\]）结合使用时的性能，并与基线数据加载器进行了对比。由于Ginex \[28\]不支持除邻域抽样之外的抽样技术，因此我们的对比对象主要聚焦在DGL数据加载器和BaM上。在此次评估中，我们固定了CPU内存为512GB，并为BaM和GIDS分配了8GB的GPU缓存。如图15所示，相较于DGL数据加载器，GIDS实现了高达412倍的加速效果，并与BaM相比，性能提升了1.92倍。这些结果充分展示了GIDS在分层抽样技术中的卓越性能。


对于基于子图的抽样技术，例如ClusterGCN \[5\]，同样可以结合GIDS数据加载器使用。然而，基于子图的抽样技术涉及使用Metis \[17\]算法将图和特征向量进行分割，以适应CPU内存的大小。对于像IGB这样的大规模图数据集，使用Metis进行图数据集的分区是一个极其耗时的过程，可能需要超过两天的时间。相比之下，GIDS利用SSD存储图数据集，使得我们能够在单个节点中映射极为庞大的图数据集（具体取决于系统中SSD的大小和数量），而无需进行繁琐的图分区步骤。鉴于此，我们决定不对基于子图分区的GIDS进行评估，因为在这种情况下使用Metis算法可能并不实际。

5 相关工作

文献中提出了多种专门针对GNN的应用和优化方法\[12,24,30,36,44,46\]。其中，ROC \[16\]、NeuGraph \[23\]和DSP \[4\]提出了用于大规模GNN训练的多GPU训练系统。然而，这些系统通常需要大量的额外硬件资源，且并非易于扩展的解决方案。

FeatGraph \[14\]和ZIPPER \[47\]采用了瓦片化技术来减少GNN训练期间的内存占用。FeatGraph通过结合图分区和特征维度瓦片化来降低内存使用。同时，ZIPPER则通过引入图本地中间表示来优化GNN，如稀疏图瓦片化和冗余操作消除。然而，这些方法受到GNN随机访问特性的影响，导致性能并不理想。此外，这些解决方案并未充分利用GPU进行数据准备过程。

AliGraph \[50\]、PaGraph \[21\]和Ginex \[28\]则利用内存缓存来减少数据传输的开销。AliGraph和PaGraph通过将高出度顶点缓存在GPU内存中，以最小化CPU和GPU之间的数据传输量。而Ginex则采用Belady算法，配合超级批次样本和流水线技术，以隐藏专用缓存策略的延迟。然而，这些方法仍依赖于CPU进行数据准备，无法完全隐藏存储延迟。

数据分层技术\[25\]通过利用加权逆PageRank来估计节点抽样期间的访问频率，从而提高了GPU内存的利用率。然而，该技术要求所有图数据都存储在CPU或GPU中，以便执行GNN训练，因此并不适用于大规模GNN训练场景。

6 结论

在大规模图数据集上训练图神经网络（GNN）是一项极具挑战性的任务，尤其当数据集的大小远超过CPU内存容量时。尽管分布式训练是一种可能的解决方案，但对于许多用户来说，这种方式既不具备成本效益，也可能不切实际。在本文中，我们提出了GIDS数据加载器，这是一个面向GPU的GNN训练系统，它能够在单台机器上高效地训练大规模图数据集。GIDS数据加载器允许GPU线程直接访问存储，并通过利用GPU提供的大规模数据级并行性和我们独创的存储访问累加器，完全容忍长时间的存储延迟。此外，GIDS数据加载器还通过利用GPU内存作为软件定义的缓存，并结合CPU内存作为常量缓冲区，进一步提升了性能。通过减少I/O开销并最大化硬件资源的利用，GIDS数据加载器能够将GNN训练扩展到比单台机器CPU内存容量大一个数量级以上的数据集，同时实现了比最先进的数据加载器高达582倍的速度提升，在整个端到端的GNN训练流程中展现出卓越的性能。


REFERENCES

*   \[1\] 2023. Nvidia ampere architecture in-depth. https://developer.nvidia.com/blog/ nvidia-ampere-architecture-in-depth/

*   \[2\] Muhammed Fatih Balin, Kaan Sancak, and Umit V. Catalyurek. 2023. MG-GCN: A Scalable Multi-GPU GCN Training Framework. In Proceedings of the 51st International Conference on Parallel Processing (Bordeaux, France) (ICPP '22). Association for Computing Machinery, New York, NY, USA, Article 79, 11 pages. https://doi.org/10.1145/3545008.3545082

*   \[3\] Joan Bruna, Wojciech Zaremba, Arthur Szlam, and Yann LeCun. 2014. Spectral Networks and Locally Connected Networks on Graphs. arXiv:1312.6203 \[cs.LG\]

*   \[4\] Zhenkun Cai, Qihui Zhou, Xiao Yan, Da Zheng, Xiang Song, Chenguang Zheng, James Cheng, and George Karypis. 2023. DSP: Efficient GNN Training with Multiple GPUs. In Proceedings of the 28th ACM SIGPLAN Annual Symposium on Principles and Practice of Parallel Programming (Montreal, QC, Canada) (PPoPP '23). 392–404.

*   \[5\] Wei-Lin Chiang, Xuanqing Liu, Si Si, Yang Li, Samy Bengio, and Cho-Jui Hsieh. 2019. Cluster-GCN: An Efficient Algorithm for Training Deep and Large Graph Convolutional Networks. In Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining (Anchorage, AK, USA) (KDD '19). Association for Computing Machinery, New York, NY, USA, 257–266. https://doi.org/10.1145/3292500.3330925

*   \[6\] Michaël Defferrard, Xavier Bresson, and Pierre Vandergheynst. 2016. Convolutional Neural Networks on Graphs with Fast Localized Spectral Filtering (NIPS'16). Curran Associates Inc., Red Hook, NY, USA, 3844–3852.

*   \[7\] Wenqi Fan, Yao Ma, Qing Li, Yuan He, Eric Zhao, Jiliang Tang, and Dawei Yin. 2019. Graph Neural Networks for Social Recommendation. In The World Wide Web Conference (San Francisco, CA, USA) (WWW '19). Association for Computing Machinery, New York, NY, USA, 417–426. https://doi.org/10.1145/3308558.3313488

*   \[8\] Matthias Fey and Jan Eric Lenssen. 2019. Fast Graph Representation Learning with PyTorch Geometric. arXiv:1903.02428 \[cs.LG\]

*   \[9\] Victor Garcia and Joan Bruna. 2018. Few-Shot Learning with Graph Neural Networks. arXiv:1711.04043 \[stat.ML\]

*   \[10\] Daniele Grattarola and Cesare Alippi. 2021. Graph Neural Networks in TensorFlow and Keras with Spektral \[Application Notes\]. Comp. Intell. Mag. 16, 1 (feb 2021), 99–106. https://doi.org/10.1109/MCI.2020.3039072

*   \[11\] William L. Hamilton, Rex Ying, and Jure Leskovec. 2017. Inductive Representation Learning on Large Graphs. In Proceedings of the 31st International Conference on Neural Information Processing Systems (Long Beach, California, USA) (NIPS'17). Curran Associates Inc., Red Hook, NY, USA, 1025–1035.

*   \[12\] Pei-Yu Hou, Daniel R. Korn, Cleber C. Melo-Filho, David R. Wright, Alexander Tropsha, and Rada Chirkova. 2022. Compact Walks: Taming KnowledgeGraph Embeddings with Domain- and Task-Specific Pathways. In Proceedings of the 2022 International Conference on Management of Data (Philadelphia, PA, USA) (SIGMOD '22). Association for Computing Machinery, New York, NY, USA, 458–469. https://doi.org/10.1145/3514221.3517903

*   \[13\] Weihua Hu, Matthias Fey, Marinka Zitnik, Yuxiao Dong, Hongyu Ren, Bowen Liu, Michele Catasta, and Jure Leskovec. 2021. Open Graph Benchmark: Datasets for Machine Learning on Graphs. arXiv:2005.00687 \[cs.LG\]

*   \[14\] Yuwei Hu, Zihao Ye, Minjie Wang, Jiali Yu, Da Zheng, Mu Li, Zheng Zhang, Zhiru Zhang, and Yida Wang. 2020. FeatGraph: A Flexible and Efficient Backend for Graph Neural Network Systems. In Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (Atlanta, Georgia) (SC '20). IEEE Press, Article 71, 13 pages.

*   \[15\] Intel. 2021. Intel® Optane™ Technology. https://www.intel.com/content/www/ us/en/architecture-and-technology/intel-optane-technology.html.

*   \[16\] Zhihao Jia, Sina Lin, Mingyu Gao, Matei Zaharia, and Alex Aiken. 2020. Improving the accuracy, scalability, and performance of graph neural networks with roc. Proceedings of Machine Learning and Systems 2 (2020), 187–198.

*   \[17\] George Karypis and Vipin Kumar. 1997. METIS: A software package for partitioning unstructured graphs, partitioning meshes, and computing fill-reducing orderings of sparse matrices.

*   \[18\] Nitish Shirish Keskar, Dheevatsa Mudigere, Jorge Nocedal, Mikhail Smelyanskiy, and Ping Tak Peter Tang. 2017. On Large-Batch Training for Deep Learning: Generalization Gap and Sharp Minima. arXiv:1609.04836 \[cs.LG\]

*   \[19\] Arpandeep Khatua, Vikram Sharma Mailthody, Bhagyashree Taleka, Tengfei Ma, Xiang Song, and Wen mei Hwu. 2023. IGB: Addressing The Gaps In Labeling, Features, Heterogeneity, and Size of Public Graph Datasets for Deep Learning Research. arXiv:2302.13522 \[cs.LG\]

*   \[20\] Thomas N. Kipf and Max Welling. 2017. Semi-Supervised Classification with Graph Convolutional Networks. In Proceedings of the 5th International Conference on Learning Representations (Palais des Congrès Neptune, Toulon, France) (ICLR '17).

*   \[21\] Zhiqi Lin, Cheng Li, Youshan Miao, Yunxin Liu, and Yinlong Xu. 2020. PaGraph: Scaling GNN Training on Large Graphs via Computation-Aware Caching. In Proceedings of the 11th ACM Symposium on Cloud Computing (Virtual Event, USA) (SoCC '20). Association for Computing Machinery, New York, NY, USA, 401–415. https://doi.org/10.1145/3419111.3421281

*   \[22\] Zhiwei Liu, Yingtong Dou, Philip S. Yu, Yutong Deng, and Hao Peng. 2020. Alleviating the Inconsistency Problem of Applying Graph Neural Network to Fraud Detection. In Proceedings of the 43rd International ACM SIGIR Conference on Research and Development in Information Retrieval (Virtual Event, China) (SIGIR '20). Association for Computing Machinery, New York, NY, USA, 1569–1572. https://doi.org/10.1145/3397271.3401253

*   \[23\] Lingxiao Ma, Zhi Yang, Youshan Miao, Jilong Xue, Ming Wu, Lidong Zhou, and Yafei Dai. 2019. Neugraph: Parallel Deep Neural Network Computation on Large Graphs. In Proceedings of the 2019 USENIX Conference on Usenix Annual Technical Conference (Renton, WA, USA) (USENIX ATC '19). USENIX Association, USA, 443–457.

*   \[24\] Xupeng Miao, Yining Shi, Hailin Zhang, Xin Zhang, Xiaonan Nie, Zhi Yang, and Bin Cui. 2022. HET-GMP: A Graph-Based System Approach to Scaling Large Embedding Model Training. In Proceedings of the 2022 International Conference on Management of Data (Philadelphia, PA, USA) (SIGMOD '22). Association for Computing Machinery, New York, NY, USA, 470–480. https://doi.org/10.1145/3514221.3517902

*   \[25\] Seung Won Min, Kun Wu, Mert Hidayetoglu, Jinjun Xiong, Xiang Song, and Wen-mei Hwu. 2022. Graph Neural Network Training and Data Tiering. In Proceedings of the 28th ACM SIGKDD Conference on Knowledge Discovery and Data Mining (Washington DC, USA) (KDD '22). Association for Computing Machinery, New York, NY, USA, 3555–3565. https://doi.org/10.1145/3534678.3539038

*   \[26\] Seung Won Min, Kun Wu, Sitao Huang, Mert Hidayetoğlu, Jinjun Xiong, Eiman Ebrahimi, Deming Chen, and Wen mei Hwu. 2021. PyTorch-Direct: Enabling GPU Centric Data Access for Very Large Graph Neural Network Training with Irregular Accesses. arXiv:2101.07956 \[cs.LG\]

*   \[27\] Aditya Pal, Chantat Eksombatchai, Yitong Zhou, Bo Zhao, Charles Rosenberg, and Jure Leskovec. 2020. PinnerSage: Multi-Modal User Embedding Framework for Recommendations at Pinterest. In Proceedings of the 26th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining (Virtual Event, CA, USA) (KDD '20). Association for Computing Machinery, New York, NY, USA, 2311–2320. https://doi.org/10.1145/3394486.3403280

*   \[28\] Yeonhong Park, Sunhong Min, and Jae W. Lee. 2022. Ginex: SSD-Enabled BillionScale Graph Neural Network Training on a Single Machine via Provably Optimal in-Memory Caching. Proc. VLDB Endow. 15, 11 (jul 2022), 2626–2639. https: //doi.org/10.14778/3551793.3551819

*   \[29\] A Preprint, Yunsheng Shi, Zhengjie Huang, and Weibin Li. 2021. R-UNIMP: SOLUTION FOR KDDCUP 2021 MAG240M-LSC.

*   \[30\] Jiezhong Qiu, Laxman Dhulipala, Jie Tang, Richard Peng, and Chi Wang. 2021. LightNE: A Lightweight Graph Processing System for Network Embedding. In Proceedings of the 2021 International Conference on Management of Data (Virtual Event, China) (SIGMOD '21). Association for Computing Machinery, New York, NY, USA, 2281–2289. https://doi.org/10.1145/3448016.3457329

*   \[31\] Zaid Qureshi, Vikram Sharma Mailthody, Isaac Gelado, Seungwon Min, Amna Masood, Jeongmin Park, Jinjun Xiong, C. J. Newburn, Dmitri Vainbrand, I-Hsin Chung, Michael Garland, William Dally, and Wen-mei Hwu. 2023. GPU-Initiated On-Demand High-Throughput Storage Access in the BaM System Architecture. In Proceedings of the 28th ACM International Conference on Architectural Support for Programming Languages and Operating Systems, Volume 2 (Vancouver, BC, Canada) (ASPLOS 2023). Association for Computing Machinery, New York, NY, USA, 325–339. https://doi.org/10.1145/3575693.3575748

*   \[32\] Samyam Rajbhandari, Olatunji Ruwase, Jeff Rasley, Shaden Smith, and Yuxiong He. 2021. ZeRO-Infinity: Breaking the GPU Memory Wall for Extreme Scale Deep Learning. In Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (St. Louis, Missouri) (SC '21). Association for Computing Machinery, New York, NY, USA, Article 59, 14 pages. https://doi.org/10.1145/3458817.3476205

*   \[33\] Morteza Ramezani, Weilin Cong, Mehrdad Mahdavi, Anand Sivasubramaniam, and Mahmut T. Kandemir. 2020. GCN Meets GPU: Decoupling "When to Sample" from "How to Sample". In Proceedings of the 34th International Conference on Neural Information Processing Systems (Vancouver, BC, Canada) (NIPS'20). Curran Associates Inc., Red Hook, NY, USA, Article 1552, 11 pages.

*   \[34\] Andrea Rossi, Donatella Firmani, Paolo Merialdo, and Tommaso Teofili. 2022. Explaining Link Prediction Systems Based on Knowledge Graph Embeddings. In Proceedings of the 2022 International Conference on Management of Data (Philadelphia, PA, USA) (SIGMOD '22). Association for Computing Machinery, New York, NY, USA, 2062–2075. https://doi.org/10.1145/3514221.3517887

*   \[35\] Petar Veličković, Guillem Cucurull, Arantxa Casanova, Adriana Romero, Pietro Liò, and Yoshua Bengio. 2018. Graph Attention Networks. arXiv:1710.10903 \[stat.ML\]

*   \[36\] Alina Vretinaris, Chuan Lei, Vasilis Efthymiou, Xiao Qin, and Fatma Özcan. 2021. Medical Entity Disambiguation Using Graph Neural Networks. In Proceedings of the 2021 International Conference on Management of Data (Virtual Event, China) (SIGMOD '21). Association for Computing Machinery, New York, NY, USA, 2310–2318. https://doi.org/10.1145/3448016.3457328

*   \[37\] Chunyang Wang, Desen Sun, and Yuebin Bai. 2023. PiPAD. In Proceedings of the 28th ACM SIGPLAN Annual Symposium on Principles and Practice of Parallel Programming. ACM. https://doi.org/10.1145/3572848.3577487

*   \[38\] Jianyu Wang, Rui Wen, Chunming Wu, Yu Huang, and Jian Xiong. 2019. FdGars: Fraudster Detection via Graph Convolutional Networks in Online App Review System. In Companion Proceedings of The 2019 World Wide Web Conference (San Francisco, USA) (WWW '19). Association for Computing Machinery, New York, NY, USA, 310–316. https://doi.org/10.1145/3308560.3316586

*   \[39\] Kuansan Wang, Zhihong Shen, Chiyuan Huang, Chieh-Han Wu, Yuxiao Dong, and Anshul Kanakia. 2020. Microsoft Academic Graph: When experts are not enough. Quantitative Science Studies 1, 1 (02 2020), 396–413. https://doi.org/10.1162/qss\_a\_00021 arXiv:https://direct.mit.edu/qss/articlepdf/1/1/396/1760880/qss\_a\_00021.pdf

*   \[40\] Qiange Wang, Yanfeng Zhang, Hao Wang, Chaoyi Chen, Xiaodong Zhang, and Ge Yu. 2022. NeutronStar: Distributed GNN Training with Hybrid Dependency Management. In Proceedings of the 2022 International Conference on Management of Data (Philadelphia, PA, USA) (SIGMOD '22). Association for Computing Machinery, New York, NY, USA, 1301–1315. https://doi.org/10.1145/3514221.3526134

*   \[41\] D. Randall Wilson and Tony R. Martinez. 2003. The General Inefficiency of Batch Training for Gradient Descent Learning. Neural Netw. 16, 10 (dec 2003), 1429–1451. https://doi.org/10.1016/S0893-6080(03)00138-2

*   \[42\] Qitian Wu, Yiting Chen, Chenxiao Yang, and Junchi Yan. 2023. Energy-based Outof-Distribution Detection for Graph Neural Networks. arXiv:2302.02914 \[cs.LG\]

*   \[43\] Chang Ye, Yuchen Li, Bingsheng He, Zhao Li, and Jianling Sun. 2021. GPU-Accelerated Graph Label Propagation for Real-Time Fraud Detection. In Proceedings of the 2021 International Conference on Management of Data (Virtual Event, China) (SIGMOD '21). Association for Computing Machinery, New York, NY, USA, 2348–2356. https://doi.org/10.1145/3448016.3452774

*   \[44\] Hanqing Zeng, Hongkuan Zhou, Ajitesh Srivastava, Rajgopal Kannan, and Viktor Prasanna. 2021. Accurate, efficient and scalable training of Graph Neural Networks. J. Parallel and Distrib. Comput. 147 (jan 2021), 166–183. https://doi.org/10.1016/j.jpdc.2020.08.011

*   \[45\] Muhan Zhang and Yixin Chen. 2018. Link Prediction Based on Graph Neural Networks. In Proceedings of the 32nd International Conference on Neural Information Processing Systems (Montréal, Canada) (NIPS'18). Curran Associates Inc., Red Hook, NY, USA, 5171–5181.

*   \[46\] Wentao Zhang, Yu Shen, Yang Li, Lei Chen, Zhi Yang, and Bin Cui. 2021. ALG: Fast and Accurate Active Learning Framework for Graph Convolutional Networks. In Proceedings of the 2021 International Conference on Management of Data (Virtual Event, China) (SIGMOD '21). Association for Computing Machinery, New York, NY, USA, 2366–2374. https://doi.org/10.1145/3448016.3457325

*   \[47\] Zhihui Zhang, Jingwen Leng, Shuwen Lu, Youshan Miao, Yijia Diao, Minyi Guo, Chao Li, and Yuhao Zhu. 2021. ZIPPER: Exploiting Tile- and Operatorlevel Parallelism for General and Scalable Graph Neural Network Acceleration. arXiv:2107.08709 \[cs.AR\]

*   \[48\] Jishen Zhao, Sheng Li, Jichuan Chang, John L. Byrne, Laura L. Ramirez, Kevin Lim, Yuan Xie, and Paolo Faraboschi. 2015. Buri: Scaling Big-Memory Computing with Hardware-Based Memory Expansion. ACM Trans. Archit. Code Optim. 12, 3, Article 31 (oct 2015), 24 pages. https://doi.org/10.1145/2808233

*   \[49\] Da Zheng, Chao Ma, Minjie Wang, Jinjing Zhou, Qidong Su, Xiang Song, Quan Gan, Zheng Zhang, and George Karypis. 2021. DistDGL: Distributed Graph Neural Network Training for Billion-Scale Graphs. arXiv:2010.05337.

*   \[50\] Rong Zhu, Kun Zhao, Hongxia Yang, Wei Lin, Chang Zhou, Baole Ai, Yong Li, and Jingren Zhou. 2019. AliGraph: A Comprehensive Graph Neural Network Platform. Proc. VLDB Endow. 12, 12 (aug 2019), 2094–2105. https://doi.org/10.14778/3352063.3352127

*   \[51\] Difan Zou, Ziniu Hu, Yewen Wang, Song Jiang, Yizhou Sun, and Quanquan Gu. 2019. Layer-Dependent Importance Sampling for Training Deep and Large Graph Convolutional Networks. Curran Associates Inc., Red Hook, NY, USA.
