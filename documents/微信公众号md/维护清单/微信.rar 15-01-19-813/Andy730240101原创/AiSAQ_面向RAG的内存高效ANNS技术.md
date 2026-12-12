
AiSAQ：面向RAG的内存高效ANNS技术
======================


近似最近邻搜索（Approximate Nearest Neighbor Search, ANNS）是检索增强生成（Retrieval-Augmented Generation, RAG）系统的核心，用于在向量数据库中高效检索高维数据上下文，以支持大型语言模型（LLM）。随着数据集规模扩展至亿级甚至百亿级向量，传统内存式ANNS方法（如层次可导航小世界图HNSW）因需大量DRAM（数十至数百GiB），面临扩展性瓶颈，高昂的硬件成本限制了单机处理能力。混合存储方案如DiskANN通过将图索引和全精度向量存储于固态硬盘（SSD），在DRAM中保留乘积量化（Product Quantization, PQ）向量，部分缓解了内存压力，但其DRAM占用仍随数据集规模增长，且索引切换耗时较长（秒级延迟）。

KIOXIA开发的AiSAQ（All-in-Storage ANNS with Product Quantization）技术通过将全部索引组件，包括PQ向量，存储于SSD，实现近乎恒定的DRAM使用量（约10MB），大幅降低成本，同时保持高性能。AiSAQ于2025年1月开源（GitHub：aisaq-diskann），并在7月新增可配置控件，优化搜索性能与存储需求的平衡。


背景：向量搜索的挑战

RAG与向量数据库

RAG通过为LLM提供外部知识源，增强其生成实时或敏感信息的能力，无需高成本的模型重新训练。向量数据库通过ANNS搜索与查询最相近的向量，生成上下文以优化LLM输出，适用于新闻、企业文档等动态数据场景。然而，亿级数据集带来以下挑战：

*   内存限制：HNSW需数十GiB DRAM（如SIFT1B需60.7GiB），成本高昂。

*   索引切换延迟：多数据源场景（如跨领域知识检索）需频繁切换索引，耗时秒级。

*   分布式扩展成本：分片式索引需多台服务器，百亿级数据需数千台机器。


现有方法的局限性

HNSW提供低延迟，但内存需求随数据集规模线性增长。DiskANN通过SSD存储图索引和全精度向量，DRAM仅存PQ向量（SIFT1B需32GB），但仍随规模增长，且高压缩率降低召回率。索引切换的秒级延迟限制了动态RAG应用的灵活性。

DiskANN：混合存储ANNS的行业标准

DiskANN是图基ANNS的基准，广泛应用于Weaviate、Zilliz等向量数据库及NeurIPS Big-ANN竞赛，结合DRAM和SSD实现亿级向量搜索。

架构与数据布局

DiskANN采用Vamana算法构建单层有向图索引：

*   SSD存储：图索引（节点边）和全精度向量，存于“节点块”（Node Chunk），包含全精度向量和出邻居ID列表。

*   DRAM存储：所有节点的PQ向量，用于快速近似距离计算。

*   节点块大小：B\_DiskANN = b\_full + b\_num × (R + 1)，其中b\_full为全精度向量大小，b\_num为ID大小（4字节），R为最大出度，节点块对齐4KB逻辑块地址（LBA）。


查询流程

DiskANN使用束搜索算法：

1.  从入口点加载节点块至DRAM。

2.  使用DRAM中的PQ向量计算近似距离，确定搜索路径。

3.  从SSD读取全精度向量进行重排，确保高召回率（1-recall@1>95%）。

4.  重复遍历，返回top-k候选节点。


性能与局限性

*   性能：SIFT1B上，平均延迟<3ms，QPS>5,000，1-recall@1>95%，DRAM占用32GB。

*   局限性：DRAM占用随数据集规模增长，索引切换耗时16.4秒（SIFT1B），不适合动态RAG场景。高压缩率降低召回率。


当前，DiskANN主要应用与企业级数据库中：

*   SQL Server 2025：支持T-SQL向量查询，优化索引创建速度（西雅图Airbnb数据集从30分钟降至10分钟），新增sys.vector\_indexes视图。

*   Azure Cosmos DB：支持NoSQL和MongoDB vCore（M30起）的生产级向量搜索，结合PQ优化高维向量性能。

*   Azure PostgreSQL：生产可用，支持快速索引创建。


开源进展：v0.7.0（2024年2月）新增实时更新和过滤功能（Fresh-DiskANN、Filtered-DiskANN），优化C++、Rust和Python实现。

AiSAQ：全存储式ANNS的创新

AiSAQ基于DiskANN，通过将PQ向量移至SSD，实现近乎零DRAM搜索，降低成本并提升索引切换效率。其C++开源实现（2025年1月发布）支持异步I/O（需liburing-dev）。

数据布局与存储优化

AiSAQ的节点块包含：

*   全精度向量，用于重排。

*   出邻居ID列表，基于Vamana算法。

*   出邻居PQ向量（32~128字节），用于近似距离计算。


节点块大小：B\_AiSAQ = b\_full + b\_num + R × (b\_num + b\_PQ)

对齐4KB LBA，单次I/O获取所有数据，结合KIOXIA CM7/CD8P系列SSD（PCIe/NVMe）的高吞吐量，减少随机I/O开销。


查询工作流

AiSAQ的束搜索算法适配SSD访问：

1.  从入口点（通常1个）加载节点块，仅需约10MB DRAM。

2.  单次I/O获取节点块，计算近似距离，选择下一跳（束宽通常为4）。

3.  丢弃计算后的PQ向量，减少DRAM占用。

4.  使用全精度向量重排，确保1-recall@1>95%。


2025年7月新增动态PQ缓存和多入口点支持，优化高维数据集（如KILT E522M）的I/O并行性。

索引切换与分布式扩展

AiSAQ实现0.3~2ms的索引切换（KILT E522M），仅需加载4KB PQ质心，相比DiskANN的16.4秒（SIFT1B）大幅提升。在分布式环境中，通过Lustre等共享SSD索引，每服务器仅需10MB DRAM，总成本约为DiskANN的30%。

可配置控件

2025年7月更新引入可配置控件，动态调整束宽、最大出度和PQ压缩率，优化搜索速度与存储需求的平衡，适配云端多用户或本地低延迟场景。

性能指标与权衡

DRAM使用量

AiSAQ的DRAM占用仅10MB（SIFT1B），比HNSW的60.7GiB和DiskANN的32GB低约396倍。KILT E522M（1024维）占用14MB，远低于DiskANN的2.8GB。

查询性能

SIFT1B上，AiSAQ实现<3ms延迟，QPS>12,000，1-recall@1>95%。高维数据集延迟略增，但通过I/O优化保持竞争力。

SSD存储需求

PQ向量增加存储需求（R=60时约为数据集60倍）。2024年SSD成本约为DRAM的1/30，KIOXIA的245.76TB SSD支持超大规模需求。

索引加载时间

AiSAQ加载时间约0.6ms（SIFT1B），相比DiskANN的16.4秒显著缩短。

分布式成本效益

AiSAQ每服务器DRAM占用10MB，共享SSD索引降低约30%总成本（SIFT1B）。

适用场景

*   超大规模数据集：支持亿级至百亿级向量搜索。

*   多租户云服务：单服务器承载多个实例。

*   动态RAG应用：毫秒级切换支持跨领域实时检索，如FMS 2025展示的新闻和金融场景。

*   本地推理：结合245.76TB SSD，适配本地LLM部署。


与现有技术的比较


*   HNSW：低延迟，但DRAM占用高（60.7GiB，SIFT1B），不适合多索引场景。

*   DiskANN：SSD存储降低DRAM至32GB，切换耗时秒级。2025年SQL Server和Azure集成优化了索引创建，但动态场景受限。

*   AiSAQ：DRAM占用10MB，切换时间毫秒级，最新更新提升灵活性，超越DiskANN在动态RAG中的适用性。


结论

AiSAQ采用全存储式ANNS架构，将图索引与PQ向量直接存储于SSD，突破DRAM容量瓶颈，实现亿级向量检索的低成本可扩展性。其设计特点包括：仅占用约10MB DRAM、支持毫秒级索引切换，并在高召回率（>95%）下保持稳定性能，因而成为RAG应用的可选方案。在2025年7月的更新中，AiSAQ与KIOXIA高性能SSD（如245.76TB）的集成进一步增强了系统的实用性与部署灵活性。


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）
