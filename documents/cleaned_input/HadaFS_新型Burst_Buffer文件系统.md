---
eid: 348129c5aefb5e71b5eb61126f235e6402cff325
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
HadaFS：新型Burst Buffer文件系统


提醒：请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取更新**（发送更新打包链接），后续所有更新均免费发放（**目前44本资料**）。


**获取清单：**

**高性能计算(HPC)技术、方案和行业全面解析(第二版)**

**数据备份和数据管理技术全面解析**

****人工智能芯片技术深度分析****

**InfiniBand架构和技术实战总结(第二版)**

**Infiniband技术规范和协议解析**

****人工智能芯片技术深度分析****

**存储系统基础知识全解（PDF）**

**存储系统基础知识全解（PPT版）**

**服务器基础知识全解(PPT版)**

**服务器基础知识全解(PDF版)**

**SSD闪存技术基础知识全解（PPT版）**

**SSD闪存技术基础知识全解（PDF版）**

（持续更新中...）

数据中心网络知识全解（PPT）

人工智能基础知识全解（含实践）

CPU基础知识全解（PPT）

GPU基础知识全解（PPT）

本篇文章发表于顶级会议 FAST 2023，由无锡国家超级计算中心、清华大学、山东大学、中国工程院的学者为我们分享了他们在尖端超级计算机和高性能计算领域的最新的成果，提出了一种名为 HadaFS 的新型 Burst Buffer 文件系统，实现了可扩展性和性能的优势与数据共享和部署成本的优势的良好结合。关于Brust Buffer技术，请参考“[**高性能计算BurstBuffer技术详解**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719964&idx=1&sn=c5de2ba487ef72ea8430cf8ab6f2a5a0&token=58562369&lang=zh_CN&scene=21#wechat_redirect)”。

**一、背景**
----------

高性能计算（HPC）正在经历计算规模和数据爆发式增长的时代。为了满足 HPC 应用**不断增长的 I/O 需求或突发流量 I/O 性能需求**，研究人员提出 Burst Buffer（BB）技术，通过 SSD 等新型存储介质构建数据加速层，作为前端计算和后端存储之间的缓冲区，为 HPC 应用提供高速 I/O 服务，提高了系统的性能。

取决于 SSD 阵列的部署位置 ，BB可以分为两种类型：
**1）本地BB**，即SSD作为本地磁盘部署在每个计算节点上，专门为单个计算节点服务；
**2）共享BB**，即SSD部署在计算节点可以访问的专用节点上 （例如 I/O 转发节点），以支持共享数据访问。

本地 BB 具有良好的**可扩展性和性能优势**，系统性能可以随着计算节点的数量线性增长。但本地 BB 数据共享不友好，要么以静态数据迁移方式运行，要么需要应用程序通过计算节点迁移数据，迁移效率低下，造成计算资源浪费。本地 BB 还会造成严重的资源浪费，因为 HPC 应用程序之间 I/O 负载的差异巨大，数据密集型应用程序相对较少。未来随着超级计算机规模的迅速扩大，本地BB的部署成本将急剧上升。

共享 BB 天然具有**数据共享和部署成本**的优势，但难以为数十万规模的客户端提供高效的数据访问处理性能。如何统一本地BB和共享BB的优势，满足多样化的应用需求，降低BB的建设成本，支持大规模的BB数据管理和迁移，是亟待解决的问题。BB 虽然具有高性能的优势，但具有容量小的缺点，所以 BB 必须与 GFS（如 Lustre 等全局文件系统）协同工作才能满足容量要求。

SNS基于神威新一代异构高性能众核处理器和互联网络芯片构建，采用与神威太湖之光相似的架构。超级计算机由计算系统、互联网络系统、软件系统、存储系统、维护诊断系统、供电系统和冷却系统组成。下图显示了总体架构。


图1 SNS的架构
---------

**二、动机问题**
------------

BB 技术已被广泛引入尖端超级计算机，但现有的主流 BB 技术仍然存在许多局限性。

**问题1：**
随着百亿亿级计算的壁垒被打破，超级计算机的 I/O 并发量可达数十万，同时 AI、工作流等数据共享应用占比提升导致 I/O 需求发生变化，**大规模数据的高速共享存储对 BB 架构的可扩展性提出了挑战**。
现有超级计算机计算机采用的方案各有优缺点，例如，Frontier 使用独立硬件分别构建本地 BB 和共享 BB，但这种方法需要很多加速设备（SSD），建设和维护成本高。
**问题2：**
传统的文件系统的文件管理在目录树结构中实现并且严格遵循 POSIX 协议，但在 HPC 中，计算节点通常负责读写数据，很少执行目录树访问，通过放宽 POSIX 协议也可以提高性能。不同应用程序对文件系统一致性的需求不同，一致性程度越高 ，它的适应性就越强，但代价是开销越大。**灵活地选择一致性语义**来平衡应用程序的需求并利用 BB 性能是一个很大的挑战。
**问题3：**
大多数应用程序都可以使用 BB 来加快 I/O 性能，但 BB 的利用率较低，需要为用户开发灵活的数据管理工具。BB 作为高速缓冲区，并不是应用程序持久化存储数据的地方，因此 BB 系统需要考虑高效便捷地在 BB 和 GFS 之间迁移数据。目前还不支持用户在应用运行过程中**动态管理 BB 的数据迁移**，非常不利于 BB 的高效利用。

从成本控制的角度出发，共享 BB 部署更适合未来的超大规模计算节点系统，因为共享 BB 可以部署在计算或数据转发节点上。为了解决上述问题，本文研究如何从共享 BB 模型开始，获得本地 BB 模型的优势，以更好地满足百亿亿级及以上 HPC 应用程序的需求。

**三、HadaFS的设计与实现**
--------------------

### **HadaFS概述**


图2 HadaFS的架构

HadaFS 相当于是堆叠在磁盘阵列或存储服务器的全局文件系统上的一个分布式文件系统，HadaFS 的整体架构如上图所示，包括 **HadaFS 客户端、HadaFS 服务器、数据管理工具 Hadash。**

•Hadash 运行在用户登录节点上，用于管理全局文件系统与 HadaFS 之间的数据迁移。

•HadaFS 客户端运行在计算节点上，作为一个静态/动态库，拦截应用程序的 POSIX I/O 请求并将其重定向到 HadaFS 服务器。

•HadaFS 服务器运行在部署 NVMe SSD 的专用突发缓冲节点上，提供全局数据和元数据分离的存储服务。

HadaFS 作为共享突发缓冲文件系统，可以为每个客户端提供全局视图。HadaFS 中的每个文件都与两种类型的服务器相关联。一种是数据存储服务器，通过 NVMe SSD 上的基础文件系统存储 HadaFS 文件的数据，另一种是元数据存储服务器，通过高性能数据库（RocksDB）存储 HadaFS 文件的元数据。

### **Localized Triage Architecture（LTA，本地化分流架构）**

### HadaFS 遵循**绕过内核**的思路，直接将客户端挂载到应用程序中使用，避免引入内核的I/O请求stage-in和stage-out开销。为了更好地给应用程序提高全局文件视图，HadaFS 提出了名为 LTA 的新方法，**每个 HadaFS 客户端只连接一台HadaFS 服务器（桥接服务器）**，桥接服务器负责处理客户端产生的所有I/O请求，并将数据写入底层文件。当客户端需要访问另一台服务器上的数据时，必须通过桥接服务器进行转发。因此，服务器是一个全连接结构。


LTA 为每个计算节点匹配了一个桥接服务器以提供**相当于本地 BB 的服务**，并通过所有桥接服务器之间的全互联支持所有客户端的共享，结合了本地 BB 和共享 BB 的优点。

LTA 还提供了新的挂载接口，应用程序可以**指定客户端到服务器的映射**，这有助于减少数据转发。HadaFS 挂载后，应用程序可以通过与 POSIX 文件操作完全一样的接口进行 I/O 操作。

### **文件命名空间和元数据处理**

在 HPC 中计算节点通常负责读写数据，很少执行目录树访问。为了提高可扩展性和性能，HadaFS 放弃了目录树的思想，采用了**全路径索引方法**。数据存储在生成该文件的 HadaFS 客户端对应的桥接服务器上，文件元数据以 key-value 方式存储，文件路径的哈希值是一个全局唯一ID（key）。

每个 HadaFS 服务器上都维护着两种元数据数据库，它们的数据结构如下图所示。


图3 HadaFS服务器上的两张K-V表

**本地元数据数据库（LMDB）**存储了文件在本地读写过程中会变化的一些元信息，**全局元数据数据库（GMDB）**存储文件在所有服务器读写访问过程中会变化的一些元信息。GMDB 负责维护文件数据段位置的全局列表，以支持 HadaFS 服务器之间数据的全局共享。注意：每个服务器都会维护本地文件的 GMDB。

元数据数据库的 key 由用户的 UID、GID 和 PATH 组成，GID 和 UID 用于控制字符串检索的范围，因为 HadaFS 使用字符串前缀匹配来检索文件。

### **数据管理工具 Hadash**

Hadash 支持用户在目录树视图中检索和管理文件，按功能分为两类：元数据信息查询和数据迁移。

元数据信息查询主要提供 ls、du、find、grep 等命令，Hadash 从元数据库中获取这些查询类型操作的信息。其中 ls、find 支持目录树视图的文件信息查询，Hadash 采用前缀匹配的方式来呈现一个虚拟的目录树，前缀匹配的方式可以通过 LMDB 在本地执行。其他涉及数据迁移的命令，Hadash 通过特定的 Redis 管道将命令发送到 HadaFS 服务器上的数据管理模块执行。下图显示了从 HadaFS 到 GFS 的数据迁移流程示例。


图4 Hadash的退出流程

### **HadaFS 其他的一些优化设计**

HadaFS 采用了宽松的一致性语义，依赖于基本文件系统（ext4）的缓存机制来提高性能，其一致性语义主要依赖于元数据同步，不支持在客户端和服务端缓存数据。为此，HadaFS针对不同的应用场景提出了三种元数据同步策略。

•mode1: 是异步更新所有元数据（对应最终一致性语义）。文件的所有操作都先在桥接服务器本地执行，之后元数据会从 LMDB 异步更新到 GMDB，适用于无数据依赖的场景。

•mode2: 是同步更新部分元数据，异步更新部分元数据（对应会话一致性语义和提交一致性语义）。文件创建时同步更新元数据，文件读写时异步更新元数据，或者通过 flush 操作同步更新。

•mode3: 是在文件访问过程中同步所有打开、读取和写入操作的元数据（比强一致性语义略弱）。

HadaFS 没有使用分布式锁机制，因此 **HadaFS 本身很难保证数据的一致性**，只有在第三种元数据同步策略下才支持原子写。为了保证数据的一致性，用户至少要了解应用程序的文件共享模式，可以通过 Darshan、Beacon 等获得，自行保证数据一致性。

众所周知，超级计算机上同时运行着很多作业。这些作业往往会争夺共享资源，从而导致 I/O 干扰。**将客户端动态映射到服务器**也有助于提高应用程序性能。得益于HadaFS灵活的设计，用户可以动态制定 HadaFS 客户端到 HadaFS 服务器的连接关系，可以有效帮助隔离不同应用的BB资源，解决作业间的 I/O 干扰，缺点是对运维人员的要求略高。

**四、性能评估**
------------

本文在神威新一代超级计算机（SNS）上进行评估，以测试 HadaFS 的性能。下图显示了 HadaFS 的部署。SNS 包含超过 10 万个计算节点，每个节点最多可以启动 6 个 MPI 进程和 6 个 HadaFS 客户端。也就是说整机可以支持超过 60 万个 MPI 进程和 60 万个 HadaFS 客户端。共有 600 个 I/O 转发节点，每个 I/O 转发节点配置两块 3.2TB 的 NVMe SSD（每块NVMe SSD对应一台 HadaFS 服务器，支持 HadaFS 文件的数据和元数据的存储）。所有节点使用 SWnet 网络互连，HadaFS 使用基于 SWne t的 RDMA 协议传输数据。


图5 HadaFS的部署

评估的对比对象为：BeeGFS（许多超级计算机用来管理 BB 的并行文件系统）和 GFS（SNS 中基于LWFS 和 Lustre 的传统并行文件系统)。

### **元数据访问性能评估**

首先使用 MDTest（元数据性能评估基准）来比较 HadaFS、GFS 和 BeeGFS 在 1024、4096、16384 和 65536 个进程的并行规模下的元数据性能差异。下图(a)、(b) 和 (c) 分别显示了 Create、Stat 和 Remove 的 OPS 比较。Mode1 具有最高的性能，Mode2 的性能与 Mode3 相当，因为在 MDTest 设置中没有读/写操作。但 BeeGFS 无法扩展到 65536 个进程，需要挂载 16384 个客户端节点，但超过 10000 个节点后批量挂载不容易成功。由于 LWFS 数据转发造成的性能开销和 Lustre 的元数据服务器有限，传统文件系统 GFS 的性能最差。


图6 元数据性能比较

### **数据访问性能评估**

接下来使用 IOR（数据性能评估基准）来比较并行规模为 1024、4096、16384 和 65536 进程的 HadaFS、GFS 和 BeeGFS 之间的 I/O 带宽差异。HadaFS 和 BeeGFS 分别使用 4、16、64、256 个 I/O 转发节点。下图显示了结果。对于 HadaFS，Mode1 性能最高，其次是 Mode2，最后是 Mode3。当规模达到 65536 个进程时，HadaFS 的性能比其他文件系统要好得多。对于读取操作，HadaFS 的表现十分接近 SSD 的理论性能极限。对于写操作，由于无法利用内核缓存机制，随机写不利于 HadaFS 的性能。BeeGFS 的性能表现略差于 HadaFS，但仍然无法扩展到 65536 个进程。由于转发开销和存储介质问题（数据存储由 HDD 构建），GFS 的性能依旧最低。


             图7 IO吞吐量比较

### **数据迁移性能评估**

接下来评估 Hadash 的 I/O 吞吐量和迁移超小文件的能力，对比对象是 Datawarp。HadaFS 配置了 256 台数据服务器和 256 台元数据服务器，Datawrap 配置了 4096 个数据迁移进程。
首先，使用 4096 个文件进行数据stage-in 和 stage-out实验，文件的总数据量在 256 MB 到 64 TB 之间。实验结果如下图所示，当需要迁移的文件总量较小时（stage-in 小于 64GB，stag-out 小于 16GB），Hadash 的性能略差于 Datawarp，因为单个文件较小会导致基于 Redis 管道的命令分发和结果获取机制占用了较大比例的时间。随着总体积和单个文件大小的变大，Hadash 的 I/O 吞吐量稳定在 100 GB/s（stage-in）和 140 GB/s（stage-out）左右，远高于 Datawarp。


图8 数据迁移吞吐量比较

下图显示了使用不同数量的 4 KB 小文件进行数据 stage-in 和 stage-out 的实验结果。对于 stage-in，当小文件的数量超过 10000 时，Hadash 的性能明显优于 Datawarp，而 Datawarp 的性能变化较小。对于 stage-out，当小文件数量超过 100000 时，Hadash 明显优于 Datawarp。


图9 每秒迁移的文件数比较

    可以看到 stage-out 性能明显优于 stage-in 性能。首先 GFS 的写性能和 BB 的读性能决定了 stage-out 的性能，而 GFS 的读性能和 BB 的写性能决定了 stage-in 的性能。因为 GFS（Lustre）客户端有写缓存，所以 GFS 的写性能高于读性能，BB 的读性能也高于写性能，这就导致了 stage-out 的性能更高。并且在 stage-in 流程中，Hadash 需要从GFS中读取单个目录下的所有文件，随着单个目录下文件数量的增加，这个过程需要的时间会更长。

    综合来看，HadaFS 已经可以稳定服务于数百个应用程序，支持最大 600000 个客户端扩展，I/O 聚合带宽达到 3.1 TB/s。

**五、总结**
----------

    本文提出了一种名为 HadaFS 的新型 Burst Buffer 文件系统，基于共享 BB 架构为计算节点提供了本地 BB 式的访问，结合了本地 BB 的可扩展性和性能的优势与共享 BB 的数据共享和部署成本的优势。

    HadaFS 提出的 LTA 架构通过桥接服务器处理计算节点的 I/O 请求，实现了与节点本地 BB 相当的可扩展性，并提供新的接口以减少单个服务器上大量连接带来的干扰。HadaFS 提出了三种元数据同步策略，以解决传统文件系统复杂的元数据管理与 HPC 应用程序的各种一致性语义需求之间的不匹配问题。此外，HadaFS内部集成了名为Hadash的数据管理工具，可以为用户提供全局的数据视图和高效的数据迁移。最后，HadaFS 已经部署在 SNS 上（超过 100000 个计算节点）并支持数百个应用程序，可以为多种超大规模应用提供稳定、高性能的I/O服务。

**相关阅读：**

[2024年中国信创产业现状调研（领域细分）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750943&idx=1&sn=437f9b8aac1352234835757b460a0ab3&token=58562369&lang=zh_CN&scene=21#wechat_redirect)**[](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750943&idx=1&sn=437f9b8aac1352234835757b460a0ab3&token=58562369&lang=zh_CN&scene=21#wechat_redirect)
**

[精华：信创框架报告（收藏）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650747264&idx=1&sn=029b105b9c39b0e00428e6a6b489785b&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[一文详解信创技术（硬件篇）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746025&idx=1&sn=2065ed780a8cf9dba1fbaf4a2de85c20&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[一文详解信创技术（软件篇）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746304&idx=1&sn=0c9182b5be68b49f32eb65270044f9d6&token=58562369&lang=zh_CN&scene=21#wechat_redirect)

[大模型场景下智算平台的设计与优化实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750456&idx=1&sn=39eaaf0ba5b46eb8548ee9ac3b2a5f2e&chksm=83e8fb99b49f728ff0581de7e72cc5531cc961e954dd7d068a239b3d9f52383cda8698b88ab8&scene=21#wechat_redirect)

[国产AI算力：万卡集群，多芯混合](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750325&idx=1&sn=b29fc51155290c24eb90d771fd56b918&chksm=83e8fb14b49f72022b4e3e600b484e90f904125282e6279781fef2f7801cbaebc07ec716bc2d&scene=21#wechat_redirect)

[新硬件驱动分布式事务处理系统](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650750326&idx=1&sn=671ee666559a858a2190db54b7eb0288&chksm=83e8fb17b49f7201091fc0e72fd71523d650e5375c86733fda50cf37852fe803caa80d7ec0cc&scene=21#wechat_redirect)

[从技术路径，纵观国产大模型逆袭之路](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247520900&idx=1&sn=96cb506866cb2e75c77352eeb6bf7c3a&chksm=faa26a8ecdd5e398b2750fe8e9b5f0ddc3d00dbfccc537288da6b76f7d852e7bcb7dc2b8a8c0&scene=21#wechat_redirect)

[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)**[](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515304&idx=1&sn=37d03d55efe2fc883a7013ee5a2cbfc1&chksm=faa244a2cdd5cdb415c275ab709193ec6e418ad1f4b1fd6f0615f1141e12b5c72c489e7791d9&scene=21#wechat_redirect)
**

[SiFive P870高性能CPU，探讨RISC-V的未来](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514773&idx=1&sn=8a1c64046b9b1887cef16bb23375a824&chksm=faa2429fcdd5cb89b097720f0858d211dc2e7526a0fd9c6a0b83a198e46eb6a1a727cc59f36b&scene=21#wechat_redirect)

[CPU超频和倍频技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514710&idx=1&sn=6b6996aaf48b1dde697b2e52edd9ecb2&chksm=faa2425ccdd5cb4aebc3d5f55edd01c5f28374cb156acca59e6b17e1e5a12538863cb4ecf702&scene=21#wechat_redirect)

[CPU技术路线、分类及全球市场竞争现状](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514529&idx=1&sn=c0a5dd78bac69aafadb2ff6bc369dd40&chksm=faa241abcdd5c8bde016870466a835f5d38357104a9ada4908803a8583d5b045db9b869e2d50&scene=21#wechat_redirect)

[CPU处理器散热技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514417&idx=1&sn=271d86a8a68456c06a46992e74209617&chksm=faa2413bcdd5c82d40d026a4b67fcdaadaebeeee27b388ecd16ff0c5a395ad7c7a3ab867e316&scene=21#wechat_redirect)

[CPU性能基准测试研究综述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514054&idx=1&sn=dc2347ede5a772fa590b3442c683655c&chksm=faa24fcccdd5c6dae2eb8e31d8ed2e65ede61896c697ede9455b8d75c62c22eb85fdc1530c8c&scene=21#wechat_redirect)

[CPU处理器主要技术指标](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514031&idx=1&sn=f28692def11251906cd93dcb4421f618&chksm=faa24fa5cdd5c6b33d27ac6a3b3f84f302fe27fb5dd0e03e2c9d758f8212e28c2001f33733f6&scene=21#wechat_redirect)

[CPU处理器的基本结构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514024&idx=1&sn=45c46ad82d8989fa57288b3b469d6b7d&chksm=faa24fa2cdd5c6b4fad77111de3e3574897fd678dd50872df924190175ab141abc802cede2d7&scene=21#wechat_redirect)

[鲲鹏CPU系列技术产业介绍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514023&idx=1&sn=602224fb8be2b821de810943338c7cf9&chksm=faa24fadcdd5c6bb167f230d3943bd57b0fbdd9cbaf285b5f0e7733ee6a353062ac3e0f7acd8&scene=21#wechat_redirect)

[英伟达CPU ，吊打Intel和AMD？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512122&idx=1&sn=c9746280ec4c7ec12bc9bccf451a4b2b&chksm=faa24830cdd5c126f985b4f557ba135a52f6831b0c6b28f0cd66cd94068ee520c689b034f70a&scene=21#wechat_redirect)

[Intel下一代数据中心CPU：Chiplet设计，性能240%提升](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512116&idx=1&sn=b635dca3648cafecd3379d44cf4de7b1&chksm=faa2483ecdd5c12809b33c8dffd6388a2ec7173d961f123bc13ed16b8207378969cafa52740f&scene=21#wechat_redirect)

[Intel揭示2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512115&idx=1&sn=068ca02aa6e384aa3f99f02a74843dd5&chksm=faa24839cdd5c12ff2ace4b2407675bb34ee3afb2c3d948c6c41b48a895b99ff0bbbb796b7bf&scene=21#wechat_redirect)

[NVIDIA最强CPU芯片架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512000&idx=2&sn=bc42b268fda8d49bce67818dd214b474&chksm=faa257cacdd5dedc3c0d49138eb1c9b2ecb78a3dccb04782b08fcded97d22b33f68eb6ad348d&scene=21#wechat_redirect)

[俄罗斯自研CPU大战华为&英特尔：一项测试领先鲲鹏](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510907&idx=1&sn=c5441ce99fb8303388b16a3c4af74deb&chksm=faa25371cdd5da6770f9e327f5b781b5964507ab06968c5bbea8b8e33b36d60ca973b52e5f74&scene=21#wechat_redirect)

[兆芯CPU+GPU技术路线](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509958&idx=1&sn=acf2a44fab4fd9d7bdab4cb6ec82daf7&chksm=faa25fcccdd5d6daa0c69444a70d15fcdd93516f52a2888bb42eb76b848aec71d641a47322bb&scene=21#wechat_redirect)

[数据中心CPU芯片，ARM可堪重负？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510739&idx=1&sn=143e86c0355b89cbf4121ba854bdfee1&chksm=faa252d9cdd5dbcf1bef0c6e19500c995b2405057e365eb979abdc5b5dad18fa757a5d351841&scene=21#wechat_redirect)

[CPU生态、价值与机遇研究](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509522&idx=2&sn=ba2256c594d6aa141f966c270b0fcb20&chksm=faa25e18cdd5d70e72f516c86415f216503a204ef431b0d4c7ba2abf8d8962a645a20fca9c7b&scene=21#wechat_redirect)

[ARM Neoverse系列服务器CPU介绍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509190&idx=1&sn=979fcebc1d099ed7eb7ec7ce96419544&chksm=faa25ccccdd5d5daa7ffe70ef4ca8ea86bf651ac33f7ce0a9ef5bf81b657962b01c1c59ba129&scene=21#wechat_redirect)

[全球CPU市场格局（2022）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508645&idx=1&sn=e4fc0755a88351bdc33edde8a145570c&chksm=faa25aafcdd5d3b9700ee1d7b16554e81bd06d2771edacf82c130a6f6de9fd6178c9c162edb0&scene=21#wechat_redirect)

[CPU处理器未来技术演进方向](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507779&idx=2&sn=baf06df9ac1303628380aebf62d44e73&chksm=faa22749cdd5ae5f7cd0ecceb3cb272c3d8843550daefd481ffef8315fdcbf7d3594be7dc5cb&scene=21#wechat_redirect)

[信创从芯开始，CPU实现国产有多难？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507775&idx=1&sn=5fbadf65a6822088f17e1d594c4fc48e&chksm=faa22735cdd5ae231bec819b3e9f770146131b86973ceb981befd308444deee191961dd83ff6&scene=21#wechat_redirect)

[CPU行业专题：国产替代空间及格局](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506997&idx=2&sn=546dfa0eae93a4e6fd217e325020f421&chksm=faa2243fcdd5ad29a98f5162a1927c66c5d41cfa3aaec1de10ed16bffd6f6f9fede178b816e6&scene=21#wechat_redirect)

[CPU技术路线、分类及全球市场竞争状态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506254&idx=1&sn=b940a5b6bc83664a9ea49e45fe719d34&chksm=faa22144cdd5a8527111db50b5a4282aba7d5e4eadfdb8506c38c72ef26d327159ea9aecf65a&scene=21#wechat_redirect)

[倪光南：RISC-V已成中国CPU领域最受欢迎的架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505891&idx=1&sn=f018e48dcf6605a2d11c94cbe643f85d&chksm=faa22fe9cdd5a6ff0468ea579d1a6c2dc9eeed5558ec0d2dc8e3fa85169c3be43518a1e781c2&scene=21#wechat_redirect)

[CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

[CPU研究框架：CPU国产替代空间广阔](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504939&idx=1&sn=6c80408d84e9cbda529573ad7a722f7e&chksm=faa22c21cdd5a5377065dcafa35d453383f9d9796663cf0e4f1462c4a84c9f344608c9bd169f&scene=21#wechat_redirect)

[中流击水：六大国产CPU厂商分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504392&idx=1&sn=8e4b16a219038fbf67e30d074ec8da18&chksm=faa22a02cdd5a31468c8095af22e7cbf372f7ff7dc8b0d90f4286677af4f1d669a426787237c&scene=21#wechat_redirect)


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前44本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
