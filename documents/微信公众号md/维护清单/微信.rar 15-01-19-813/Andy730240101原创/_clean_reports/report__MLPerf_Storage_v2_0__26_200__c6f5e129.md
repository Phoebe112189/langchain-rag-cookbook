# 删除报告：MLPerf_Storage_v2_0结果发布_26家厂商超过200个结果.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/MLPerf_Storage_v2_0结果发布_26家厂商超过200个结果.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__MLPerf_Storage_v2_0__26_200__c6f5e129.md

## 统计
- 原始行数: 600
- 正则后行数: 587
- 最终行数: 587
- 正则删除行数(估算): 39
- LLM二次删除行数: 0
- 最终删除行数(估算): 39
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9U2jZpDcOgjGhRVLgvaTzv7fiaAicnH55PQM64prSEDl8GrDic19j3x4CoCOTjq3bfVsViblYiaDXa0yQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9U2jZpDcOgjGhRVLgvaTzvjGDebrRsTZXHgqnn6wsicU2icd9JstTBFsuHIDCTN9qUGUDplUibEpWgw/640?wx_fmt=png&from=appmsg)
- 美国时间2025年8月4日，MLCommons®公布了其行业标准MLPerf® Storage v2.0基准测试套件的成果，该套件旨在以架构中立、代表性和可重现的方式测量存储系统在机器学习（ML）工作负载下的性能。本轮基准测试见证了参与组织的显著增加、提交组织的地理代表性更广，以及测试系统多样性的提升。 
- 基准测试结果显示，存储系统性能持续快速改进，所测试系统支持的加速器数量约为v1.0基准测试轮次的两倍。 
- 此外，v2.0基准测试新增了模拟真实世界AI训练系统检查点保存的测试。这些基准测试结果为利益相关者提供了必要信息，用于配置检查点频率以实现高性能优化——特别是在大规模情况下。 
- 随着AI训练系统规模扩展至数十亿乃至万亿参数，以及最大处理器集群达到十万加速器或更多，系统故障已成为突出的技术挑战。由于数据中心通常在加速器的整个生命周期内以接近最大利用率运行，因此加速器本身及其支持硬件（电源供应、内存、冷却系统等）承受重负载，从而缩短其预期寿命。这是一个慢性问题，尤其在大规模集群中：如果单个加速器的平均故障间隔时间为50,000小时，那么一个10万加速器集群在长时间全利用率运行下，可能每半小时发生一次故障。一个百万加速器集群则预期每三分钟发生一次故障。更糟糕的是，由于AI训练通常涉及大规模并行计算，其中所有加速器在同一训练迭代上同步推进，一个处理器的故障可能导致整个集群停滞。 
- 如今，广泛认可在定期间隔保存中间训练结果的检查点（checkpointing）对于维持AI训练系统的高性能至关重要。AI训练社区已开发出数学模型，通过权衡定期检查点的开销与预期故障恢复频率和成本（回滚计算、恢复最近检查点、从该点重启训练并重复丢失的工作），来优化集群性能和利用率。然而，这些模型需要关于用于实现检查点系统的存储系统规模和性能的准确数据。 
- “在训练大型AI模型的计算规模下，组件定期故障已成为不可避免的事实，”MLPerf Storage工作组联合主席Curtis Anderson表示。“检查点保存现已成为这些系统中缓解故障的标准实践，我们自豪地提供存储系统的关键基准测试数据，以允许利益相关者优化其训练性能。本轮初始检查点基准测试结果显示，当前存储系统提供广泛的性能规格，并非所有系统都适合每种检查点场景。它还突显了PyTorch和TensorFlow等软件框架在协调训练、检查点保存和故障恢复中的关键作用，以及进一步改进这些框架以提升整体系统性能的机会。” 
-  v2.0结果显示，提交的存储系统已大幅增加其可同时支持的加速器数量，与v1.0基准测试中的系统相比，大约增加了一倍。 
- “必要性仍是发明之母：面对提供既高性能又前所未有规模存储解决方案的需求，技术社区再次挺身而出，并以迅猛速度创新，”Balmau表示。 
-  来源：https://mlcommons.org/2025/08/mlperf-storage-v2-0-results/
- MLPerf Storage 2.0 结果分析 
- *   3D U-Net：模拟医学影像分割任务，涉及对大型三维数据集的随机、突发性读取，考验存储的非顺序访问能力。  
- *   CosmoFlow：模拟宇宙学数据处理，强调从HDF5等结构化文件的顺序读取，测试持续高吞吐量（High capacity）数据传输能力。  
- 1.2 关键指标  
- *   读取带宽（Read Bandwidth, GiB/s）：主要指标，衡量存储向加速器交付数据的有效速率。  
- *   模拟加速器数量（Number of Simulated Accelerators）：代表GPU类单元，测试存储随加速器数量增加的扩展性。  
- 1.3 系统分类  
- *   共享文件系统（Shared File System）：基于网络的文件系统（如NFS、Lustre），支持多节点访问。  
- *   云存储（Cloud Storage）：基于云服务商（如AWS S3、OCI）的存储。  
- *   直接连接块存储（Direct-Attached Block Storage）：本地NVMe/SSD直接连接主机。  
- *   网络连接块存储（Fabric-Attached Block Storage）：通过网络（如NVMe-oF）共享块存储。  
- 1.4 测试要求  
- *   系统需在完整训练周期内维持带宽，无故障运行。  
- *   所有系统需为“可用（Available）”状态，即商业在售。  
- *   测试仅限读取操作，聚焦AI训练的数据输入阶段。  
- *   使用真实数据集（如ResNet-50的OpenImages），确保结果反映实际应用。  
- *   3D U-Net：2.92255 GiB/s（v2.0-0014）至698.396 GiB/s（JNIST，v2.0-0062）。  
- *   CosmoFlow：2.69536 GiB/s（v2.0-0012）至273.213 GiB/s（UBIX，v2.0-0208）。  
- 分析  
- *   性能亮点：JNIST的OceanStor A800（v2.0-0062）以698.396 GiB/s领先，基于17个客户端节点和255个模拟加速器，显示共享文件系统在多节点并行处理中的优势。测试结果平均带宽超400 GiB/s，均采用NVMe驱动器和高带宽互连（如NDR400）。  
- 分析  
- *   整体趋势：平均带宽68.3 GiB/s，直接连接块存储仅9.8 GiB/s。共享文件与本地混合系统（如Hammerspace，v2.0-0050，391.85 GiB/s，3D U-Net）显示本地缓存对低延迟访问的提升潜力。  
- *   直接连接块存储：适用于单节点（如Kingston的v2.0-0115，11.661 GiB/s），但带宽受限于约12 GiB/s，适合成本敏感的边缘AI。  
- *     
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&randomid=07r52mg5&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9U2jZpDcOgjGhRVLgvaTzv7fiaAicnH55PQM64prSEDl8GrDic19j3x4CoCOTjq3bfVsViblYiaDXa0yQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9U2jZpDcOgjGhRVLgvaTzvjGDebrRsTZXHgqnn6wsicU2icd9JstTBFsuHIDCTN9qUGUDplUibEpWgw/640?wx_fmt=png&from=appmsg)
- 美国时间2025年8月4日，MLCommons®公布了其行业标准MLPerf® Storage v2.0基准测试套件的成果，该套件旨在以架构中立、代表性和可重现的方式测量存储系统在机器学习（ML）工作负载下的性能。本轮基准测试见证了参与组织的显著增加、提交组织的地理代表性更广，以及测试系统多样性的提升。 
- 基准测试结果显示，存储系统性能持续快速改进，所测试系统支持的加速器数量约为v1.0基准测试轮次的两倍。 
- 此外，v2.0基准测试新增了模拟真实世界AI训练系统检查点保存的测试。这些基准测试结果为利益相关者提供了必要信息，用于配置检查点频率以实现高性能优化——特别是在大规模情况下。 
- 随着AI训练系统规模扩展至数十亿乃至万亿参数，以及最大处理器集群达到十万加速器或更多，系统故障已成为突出的技术挑战。由于数据中心通常在加速器的整个生命周期内以接近最大利用率运行，因此加速器本身及其支持硬件（电源供应、内存、冷却系统等）承受重负载，从而缩短其预期寿命。这是一个慢性问题，尤其在大规模集群中：如果单个加速器的平均故障间隔时间为50,000小时，那么一个10万加速器集群在长时间全利用率运行下，可能每半小时发生一次故障。一个百万加速器集群则预期每三分钟发生一次故障。更糟糕的是，由于AI训练通常涉及大规模并行计算，其中所有加速器在同一训练迭代上同步推进，一个处理器的故障可能导致整个集群停滞。 
- 如今，广泛认可在定期间隔保存中间训练结果的检查点（checkpointing）对于维持AI训练系统的高性能至关重要。AI训练社区已开发出数学模型，通过权衡定期检查点的开销与预期故障恢复频率和成本（回滚计算、恢复最近检查点、从该点重启训练并重复丢失的工作），来优化集群性能和利用率。然而，这些模型需要关于用于实现检查点系统的存储系统规模和性能的准确数据。 
- “在训练大型AI模型的计算规模下，组件定期故障已成为不可避免的事实，”MLPerf Storage工作组联合主席Curtis Anderson表示。“检查点保存现已成为这些系统中缓解故障的标准实践，我们自豪地提供存储系统的关键基准测试数据，以允许利益相关者优化其训练性能。本轮初始检查点基准测试结果显示，当前存储系统提供广泛的性能规格，并非所有系统都适合每种检查点场景。它还突显了PyTorch和TensorFlow等软件框架在协调训练、检查点保存和故障恢复中的关键作用，以及进一步改进这些框架以提升整体系统性能的机会。” 
-  v2.0结果显示，提交的存储系统已大幅增加其可同时支持的加速器数量，与v1.0基准测试中的系统相比，大约增加了一倍。 
- “必要性仍是发明之母：面对提供既高性能又前所未有规模存储解决方案的需求，技术社区再次挺身而出，并以迅猛速度创新，”Balmau表示。 
-  来源：https://mlcommons.org/2025/08/mlperf-storage-v2-0-results/
- MLPerf Storage 2.0 结果分析 
- *   3D U-Net：模拟医学影像分割任务，涉及对大型三维数据集的随机、突发性读取，考验存储的非顺序访问能力。  
- *   CosmoFlow：模拟宇宙学数据处理，强调从HDF5等结构化文件的顺序读取，测试持续高吞吐量（High capacity）数据传输能力。  
- 1.2 关键指标  
- *   读取带宽（Read Bandwidth, GiB/s）：主要指标，衡量存储向加速器交付数据的有效速率。  
- *   模拟加速器数量（Number of Simulated Accelerators）：代表GPU类单元，测试存储随加速器数量增加的扩展性。  
- 1.3 系统分类  
- *   共享文件系统（Shared File System）：基于网络的文件系统（如NFS、Lustre），支持多节点访问。  
- *   云存储（Cloud Storage）：基于云服务商（如AWS S3、OCI）的存储。  
- *   直接连接块存储（Direct-Attached Block Storage）：本地NVMe/SSD直接连接主机。  
- *   网络连接块存储（Fabric-Attached Block Storage）：通过网络（如NVMe-oF）共享块存储。  
- 1.4 测试要求  
- *   系统需在完整训练周期内维持带宽，无故障运行。  
- *   所有系统需为“可用（Available）”状态，即商业在售。  
- *   测试仅限读取操作，聚焦AI训练的数据输入阶段。  
- *   使用真实数据集（如ResNet-50的OpenImages），确保结果反映实际应用。  
- *   3D U-Net：2.92255 GiB/s（v2.0-0014）至698.396 GiB/s（JNIST，v2.0-0062）。  
- *   CosmoFlow：2.69536 GiB/s（v2.0-0012）至273.213 GiB/s（UBIX，v2.0-0208）。  
- 分析  
- *   性能亮点：JNIST的OceanStor A800（v2.0-0062）以698.396 GiB/s领先，基于17个客户端节点和255个模拟加速器，显示共享文件系统在多节点并行处理中的优势。测试结果平均带宽超400 GiB/s，均采用NVMe驱动器和高带宽互连（如NDR400）。  
- 分析  
- *   整体趋势：平均带宽68.3 GiB/s，直接连接块存储仅9.8 GiB/s。共享文件与本地混合系统（如Hammerspace，v2.0-0050，391.85 GiB/s，3D U-Net）显示本地缓存对低延迟访问的提升潜力。  
- *   直接连接块存储：适用于单节点（如Kingston的v2.0-0115，11.661 GiB/s），但带宽受限于约12 GiB/s，适合成本敏感的边缘AI。  
- *     
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&randomid=07r52mg5&tp=webp)
- [阅读原文](javascript:;)
