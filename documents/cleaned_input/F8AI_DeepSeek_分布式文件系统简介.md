---
eid: 705dd8a964bd
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:19'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEI0icVBNSSfbz1kk80jt8Y2IWtve0GIfpY4iboPUtsRgZibGtDUeGFMhSA/0?wx_fmt=jpeg)

DeepSeek 分布式文件系统简介
==================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

什么是 3FS？
========

3FS（Fire-Flyer 文件系统) 是DeepSeek在其开源发布周期间发布的分布式文件系统。这篇博文将从一些背景知识入手，深入探讨分布式文件系统是什么以及 3FS 的运作方式。

什么是分布式文件系统？
-----------

分布式文件系统会欺骗应用程序，使其误以为它们正在与常规本地文件系统通信。这种抽象非常强大：一个实际上分散在 10 台不同机器上的文件，在显示时会显示为一个简单的文件路径，例如`/3fs/stage/notes.txt`

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDE5ynw8aIPWVVias8R3bymJ4rKMHqsmhWrSx0lxVsiaruPsGOfRkia42vxA/640?wx_fmt=png&from=appmsg)

_使用分布式文件系统与本地文件系统没有什么不同_

在上图中，我分别在本地和分布式文件系统上运行`mkdir`和 ，创建了相同的文件夹和文件`cat`。命令完全相同。在分布式文件系统中，所有这些细节都被抽象出来，用户只需操作文件即可，无需担心后台涉及多少台机器、多少网络调用或多少磁盘。

为什么要使用分布式文件系统？
--------------

分布式文件系统相较于本地存储有两大优势：它们能够处理海量数据（高达 PB 级），并提供超越单台机器处理能力的高吞吐量。此外，它们还具备容错能力（即使一台机器宕机，系统仍能继续运行）和冗余能力（即使一个节点上的数据损坏，其他节点仍能获得原始副本）。

分布式文件系统用于许多实际应用：

*   并行处理框架（HDFS支持Spark）
*   带有数据加载器和检查点的机器学习训练流水线
*   Google Colossus支持的内部大型代码/数据存储库
*   旅游等行业应用
*   照片存储由Meta 的 Haystack提供

深入了解 3FS
========

那么，3FS 是如何工作的？

3FS 的核心由四种主要节点类型组成：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDE4Nh6GuTglxxOwOPLbmkQ7QWVz9Biclx2ro9SAsCnjXu6l1BF8NjJgGA/640?wx_fmt=png&from=appmsg)

_3FS 涉及的组件_

这些组件有不同的用途：

1.  **Meta** – 管理元数据：文件位置、属性、路径等。
2.  **Mgmtd** - 管理服务器控制集群配置：其他节点在哪里、哪些节点处于活动状态以及复制因子

*   可以将其视为一个知道每个节点地址并可以帮助节点相互找到的路由器。

4.  **存储**——在物理磁盘上保存实际文件数据的节点。
5.  **客户端**——与所有其他节点通信以查看和修改文件系统：

*   要求 Mgmtd 发现其他节点
*   要求元服务器执行文件操作（打开、统计、关闭、符号链接）
*   与存储节点传输数据

现在让我们更详细地了解每个组件。

管理
--

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEsMjW5yeLjicicLCGiciaicZBTa8oFZwnR3BDhfWJYajaLBmbM3kPR7641DQ/640?wx_fmt=png&from=appmsg)

_管理注册_

Mgmtd 会跟踪集群中正在运行的节点。存储节点和元节点在启动时会注册，并定期发送心跳信号以确认它们仍然处于活动状态。这提供了系统的集中视图，可以立即识别哪些节点已关闭。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEuzx4tJkYgYOnXJdVdjZ1XNNiaDt2ibHn5L5NDJ1zFXJiaucEBA5ZFWsog/640?wx_fmt=png&from=appmsg)

_管理请求_

节点无需与网络中其他所有节点保持连接。相反，它们可以通过查询 mgmtd 节点来发现节点。虽然这会增加定位节点的额外往返次数，但由于节点发现并非静态的，因此可以降低复杂性。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEUAr3GC1Il319caBAYHT6lVrImwIpRgXrfBv9Tthz81r7PHfqCrU1uQ/640?wx_fmt=png&from=appmsg)

_管理链_

此外，Mgmtd 还维护分布式算法中不同节点的配置。特别是，复制链（CRAQ) 建立并将其节点作为配置存储在 mgmtd 中。

元
-

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEEjvzJEicEUcQfxpicN4GP6lHrTm0JTcVHzWZ49TT14qosDGyyTnrVZ6g/640?wx_fmt=png&from=appmsg)

_元概述_

元节点比 mgmtd 稍微复杂一些。客户端通过 RPC 调用与其通信。元服务器在元存储上执行典型的文件系统操作（打开、创建、统计、取消链接）。文件元数据驻留在 inode 中，存储大小、权限、所有者和时间戳等属性。DirEntry 对象将路径映射到 inode，单个文件可以有多个 DirEntry（类似于符号链接）。inode 和 DirEntry 都存储在 FoundationDB 中。  
使用事务进行幂等操作。会话管理器跟踪打开的文件，并将文件会话存储在 FoundationDB 中。如果客户端断开连接且未关闭文件，会话管理器将启动文件同步。文件删除请求排队到垃圾收集器，垃圾收集器会在删除目录条目和 Inode 之前先从存储节点中删除数据。

贮存
--

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEwC5yDE6PictgtKTAFhg3r8icfscnicMTOmGAIBloRiamXjPhvmh32ibF1Fw/640?wx_fmt=png&from=appmsg)

_存储概述_

存储节点的主要功能是通过将数据分成块来管理物理存储上的数据：

*   Rust ChunkEngine跟踪磁盘存储块。

*   块代表一块物理磁盘，并跟踪其元数据（ID、大小、磁盘偏移量、物理磁盘、校验和、版本等）。这是所有其他结构用来跟踪数据块的最原始数据结构。
*   块引擎不允许用户直接与块交互，因为这会增加引擎使用的复杂性。引擎接口提供了一些操作，为用户提供了一种严格而清晰的与引擎交互的方式（查找、分配、提交、元数据……）。
*   默认情况下，所有这些都存储在LevelDB中，其中前缀字节表示操作类型（查询元数据）并以块 ID 作为键。

*   有不同的工作者使用块引擎来维护物理存储

*   AllocateWorker 在块引擎中分配新的块
*   PunchHoleWorker 会回收不再使用的块
*   AioReadWorker 处理对块的读取请求，并将读取队列放入io\_uring队列，提交并等待完成  
    。

*   存储节点需要知道如何将写入转发到 CRAQ 链中的下一个目标  
    

*   一个链由多个目标组成（通常跨越多个节点）
*   存储节点向 mgmtd 服务器查询其他节点的链以及写入需要转发到的该链中的相应目标（节点）。

CRAQ

CRAQ（Chain Replication with Apportioned Queries）是一种实现强一致性和线性一致性的协议。它是保持数据块容错的核心机制。我将解释 CRAQ 的工作原理，然后展示它在 3FS 中的实现。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDECiaedL1HLic1YaKtglGgYrXuRbn9u3eibwvNmqsFM5cMZBUaNmpCIqBWA/640?wx_fmt=png&from=appmsg)

_Craq 写入传播_

写入操作从头部开始。在我们的示例中，我们写入`name=henry`系统。随着写入操作沿链向下移动，每个条目都会被标记为“脏”，并附带一个版本号。脏条目不可安全读取。一旦写入操作到达尾部，它就会被提交并标记为“干净”。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEtIBCzbYEgicgBVgTI3d7iaQf2AALcnkLScmcELGQhCPanwdM0BXhMxjg/640?wx_fmt=png&from=appmsg)

_Craq 写入提交_

随着提交消息从尾部向头反向传播，写入操作变得干净。每个节点都提交该条目并将其标记为干净。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEHWDib8kIeD16zsia6xmzqCEJKNic03ibhjUxKvhbhT6fHl9SfRTEuWCSTQ/640?wx_fmt=png&from=appmsg)

_Craq 干净阅读_

对于读取，该过程很简单：如果对象是干净的，则立即将其返回给客户端。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDET5zakrwPdtlkvdPdT3ciaNeDQ9OSuzrX3ST3HabYdsicwJwDiabxnnyqg/640?wx_fmt=png&from=appmsg)

_Craq 脏读_

挑战在于脏对象。每条链都会跟踪脏版本和干净版本。由于尾部始终包含最新提交的数据，因此副本会向尾部查询最近提交的对象，从而确保强一致性。

### CRAQ 性能

CRAQ 的读写性能因工作负载而异。写入吞吐量和延迟受限于链中最慢的节点，因为写入操作必须按顺序处理每个节点。例如，在Zipfian工作负载（其中频繁访问的数据占主导地位）中，读取性能会受到影响，因为对象可能很脏，从而迫使查询转向尾节点。这会造成瓶颈，因为尾节点必须处理大部分读取请求。

### CRAQ 如何在 3FS 中使用

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDE4NicnB3icG22iaegrd33js0sfGtAzTcfJcYmr0icaBUVt52tcTHLXRaxgg/640?wx_fmt=png&from=appmsg)

_存储是条带化的，CRAQ 在其上运行_

在此示例中，集群由 5 个节点组成，每个节点配备 5 个 SSD。存储目标复制到 3 个节点，旨在避免重叠，以便节点故障不会显著影响整体吞吐量. CRAQ 在顶层运行，管理头、中、尾节点。

3FS 默认为强一致性读取。写入操作从头到尾，再从头到尾进行，吞吐量受最慢节点限制，延迟由所有链节点的总延迟决定。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhINXEmgb79LtibDPyuJlyvDEMYMYBM4ypHClsNU4AC5LvRVkEVt2CJWro9KLEEt4XW87fyWA0253Vg/640?wx_fmt=png&from=appmsg)

_不同复制协议比较表（图片来源：Ionia 论文表 1）_

如比较表所示，在常见情况下，与其他协议和系统相比，CRAQ 以高写入延迟为代价提供可扩展、低延迟读取。

其他分布式文件系统
=========

有人可能会问——这种架构与其他分布式文件系统有什么不同吗？从高层次来看，这些组件都很熟悉——几乎每个分布式系统中都会出现客户端、元数据、存储和管理节点的概念。

区别在于其现实世界的适用性和实际实现：

*   它擅长处理哪些工作负载
*   其调整灵活性
*   部署简单
*   吞吐量扩展能力
*   维持 SLO 内的延迟
*   可靠性

以及决定其可用性的更精细的技术细节：

*   存在哪些瓶颈
*   如何管理瓶颈
*   锁定方法（或不锁定）
*   采用的具体数据结构
*   该软件针对的硬件
*   使用什么容错算法或擦除编码

博客系列的其余部分
=========

考虑到这一点，我想深入分析这个相对较新的开源分布式文件系统的性能目前的基准测试相当有限。没有与单节点系统和其他分布式文件系统的比较，因此很难衡量 3FS 的性能。

我想探讨的一些问题：

*   DeepSeek 的一些说法是否成立，特别是关于FUSE 瓶颈的说法？
*   我可以通过某种方式重现他们的性能图表吗？
*   在什么情况下性能会下降？
*   系统的瓶颈是什么（CPU/内存/磁盘/网络）？
*   文件系统在哪些类型的工作负载方面表现出色？
*   它与其他分布式文件系统相比如何？
*   它如何解决现有系统面临的问题？
*   我可以对系统做出任何改进吗？

在本系列的其余部分中，我将经历做出初步假设、测试它们以及从差异中学习的过程，以更深入地了解 3FS 的实际表现。

https://maknee.github.io/blog/