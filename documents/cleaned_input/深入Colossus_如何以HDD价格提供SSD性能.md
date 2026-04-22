---
eid: 257ec86d65daeb40e31f36a831aaf7b7081ebdfe
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
深入Colossus：如何以HDD价格提供SSD性能


从YouTube和Gmail到BigQuery和Cloud Storage，几乎所有Google的产品都依赖于Colossus——我们基础性的分布式存储系统。作为Google通用的存储平台，Colossus具备与最强大的并行文件系统相媲美甚至超越的吞吐能力，拥有对象存储系统的管理能力与扩展性，同时提供简便易用的编程模型，适用于所有Google团队。此外，Colossus还能满足产品对规模、成本可承受性、吞吐量和延迟等多样化的极端需求。

**应用场景**

**I/O** **大小**

**预期性能**

BigQuery 扫描

数百KB至数十MB

TB/s

Cloud Storage - 标准

KB至数十MB

百毫秒级

Gmail 邮件

小于数百KB

数十毫秒

Gmail 附件

KB至MB

秒级

Hyperdisk 读取

KB至数百KB

小于1毫秒

YouTube 视频存储

MB

秒级

Colossus的灵活性体现在多个Google Cloud公开产品中。Hyperdisk ML使用基于Colossus的固态硬盘（SSD）支持2500个节点以1.2 TB/s的速度进行读取——展现出惊人的可扩展性。Spanner在同一文件系统中结合廉价的HDD和高速的SSD，构建其分层存储功能的基础。Cloud Storage借助Colossus的SSD缓存功能，以最低的成本支持对AI/ML应用极具挑战性的I/O需求。最终，BigQuery基于Colossus的存储能够为超大查询提供极速I/O性能。

我们此前曾撰文介绍过Colossus，如今我们想进一步分享它如何支持Google Cloud不断变化的业务需求，以及我们在SSD支持方面新增的能力。

Colossus背景

首先，简要介绍一下Colossus：

*   Colossus是Google File System（GFS）的演进版本。

*   传统的Colossus文件系统部署在单个数据中心。

*   Colossus简化了GFS的编程模型，实现了一个仅追加（append-only）的存储系统，结合了文件系统熟悉的编程接口与对象存储的可扩展性。

*   Colossus的元数据服务由“Curator（管理器）”和“Custodian（数据守护器）”组成，前者处理文件创建与删除等交互式控制操作，后者负责数据的持久性与可用性，并进行硬盘空间平衡。

*   Colossus客户端通过Curator获取元数据，然后直接将数据存储至“D服务器”，该服务器托管HDD或SSD。


值得注意的是，Colossus是一个区域性（zonal）产品。我们在每个集群构建一个Colossus文件系统，而集群是Google Cloud zone的内部构建单元。大多数数据中心拥有一个集群，因此拥有一个Colossus文件系统，无论集群内运行多少工作负载。许多Colossus文件系统存储规模达数个EB，其中两个文件系统的存储规模甚至超过10 EB。这种高扩展能力确保了即使是最苛刻的应用也不会在靠近计算资源的位置出现硬盘空间不足的问题。

这些高需求的应用同样需要大量的IOPS和吞吐量。事实上，一些Google规模最大的文件系统经常实现超过50 TB/s的读吞吐和25 TB/s的写吞吐。这一吞吐量足以每秒传输超过100部完整8K电影！

当然，我们并不仅依赖Colossus处理大规模流式I/O。许多应用执行小型日志追加或随机小读操作。我们最繁忙的单一集群，每秒钟可处理超过6亿次IOPS（读写合计）。

为了达到如此卓越的性能，必须将数据放置到合适的存储介质上。如果所有数据都位于慢速硬盘上，是无法实现50 TB/s读速的。这促使我们在Colossus中引入两个关键创新：SSD缓存与SSD数据放置（data placement），它们都由名为“L4”的系统提供支持。

Colossus SSD数据放置的新特性

我们在之前的Colossus博客中提到，Colossus会将最热点的数据放置在SSD上，并将其余数据在整个集群的设备间进行平衡分布。如今，这一策略变得更加重要，因为这些年来SSD变得更加可负担，在我们的数据中心中日益普及。如今，没有任何一位存储系统设计者会仅基于HDD来规划系统。

然而，仅使用SSD的存储方案仍然存在显著的成本溢价（cost premium），相比之下，SSD和HDD混合部署的方案成本更可控。挑战在于：如何将最频繁访问、或需要最低延迟的数据放到SSD上，同时将大多数数据保留在HDD中。

为此，Colossus提供了多种机制以识别热点数据：

1.  强制将数据放在SSD上：Colossus内部用户可指定路径将数据强制放入SSD，例如：/cns/ex/home/leg/partition=ssd/myfile。这是最直接、也最昂贵的方式，确保整个文件位于SSD上。

2.  使用混合放置：更高阶的用户可利用“混合放置（hybrid placement）”，指定仅将一个副本放入SSD，例如：/cns/ex/home/leg/partition=ssd.1/myfile。这种方式更经济，但若含SSD副本的D服务器不可用，访问性能将退化为HDD级延迟。

3.  使用L4：对于Google中大部分数据，开发者使用更新的L4分布式SSD缓存技术，它能动态选择最适合放置在SSD上的数据。


L4读缓存（L4 read caching）

L4分布式SSD缓存会分析应用的访问模式，并自动将最适合的数据放置在SSD上。

当作为读缓存使用时，L4索引服务器维护一个分布式读缓存：


这意味着，当某个应用尝试读取数据时，它会首先查询L4索引服务器。该索引会告知客户端：数据是否命中缓存，若命中，客户端则从一个或多个SSD中读取数据；若为缓存未命中（cache miss），客户端则从Colossus原先放置数据的硬盘中读取。

在缓存未命中时，L4可以决定是否将读取到的数据插入SSD缓存。具体做法是通知SSD存储服务器将数据从HDD服务器转移过来。随着缓存填满，L4会逐步淘汰旧数据，为新数据腾出空间。

L4的SSD缓存策略具备灵活性：我们使用基于机器学习（ML）的算法为每种工作负载选择不同策略，比如在数据写入时插入缓存、第一次被读取时插入，或是仅在短时间内第二次被读取后才插入。关于这一机制的更多细节，可参见CacheSack论文。

这一机制非常适用于频繁读取相同数据的应用，极大提升了IOPS与吞吐量。然而，它也存在明显的短板：我们仍然将新数据写入HDD。而某些关键数据类型（例如大批处理作业的中间结果、数据库事务日志等小型追加文件），其写入后很快被读取并删除，这类工作负载非常不适合HDD，最佳做法是直接写入SSD，完全绕过HDD。

Colossus中的L4写回机制（L4 writeback）

设想一个Colossus内部用户想将一部分数据写入SSD，他们需要精细考虑：哪些文件应写入SSD？工作负载需预留多少SSD配额？当某些旧文件不再被访问时，是否要将其迁移回HDD？从实际用户使用中我们得知，这些参数选择相当困难。为此，我们对L4服务进行了增强，使其能够自动完成上述工作。


当作为写回缓存使用时，L4服务会向Colossus的Curator提供建议：新文件是否应放置于SSD，及其存放时长。这一决策极具挑战性，因为在文件创建时，Colossus只能看到发起创建的应用和文件名，并不了解文件后续的使用情况。

为解决这一问题，我们采用与L4读缓存相同的方式。应用会向L4传递一些特征，例如文件类型、或该文件所承载的数据库列的元数据。L4基于这些特征将文件划分为不同“类别”，并长期观察每一类别的I/O模式。这些I/O模式将驱动在线模拟系统进行不同的SSD放置策略测试，例如“在SSD中保留1小时”、“保留2小时”或“不使用SSD”。根据模拟结果，L4会为每类文件选择最优策略。

这些在线模拟还有另一重要功能：预测在不同SSD容量条件下L4的放置策略变化。我们据此可预测，不同SSD配置下能从HDD卸载多少I/O。这些预测结果将推动SSD硬件采购，并为资源调度人员提供建议，使SSD资源在应用间的分配更高效。

一旦确定策略，Curator便可将新文件写入SSD。若文件在设定时间后仍然存在，Curator会将其迁移至HDD：


当L4模拟系统成功预测文件访问模式时，我们仅将极小比例的数据放置在SSD中，却能承载大部分读取请求（这些请求通常集中在新建文件），随后再将数据迁移至成本更低的HDD，从而最大程度降低总体存储成本。在最佳情况下，文件会在迁移之前即被删除，完全避免了HDD I/O。

Colossus SSD与Google Cloud

作为Google及Google Cloud的核心基石，Colossus在为数十亿用户提供可靠服务方面发挥了关键作用。而其先进的SSD放置能力，帮助我们在不影响性能的前提下有效控制成本，并能根据工作负载自动适配。

我们的最终目标是：最大化存储效率与性能，而无需最终用户精通HDD、SSD及Colossus的各种细节。我们为至今所构建的系统感到自豪，并将继续致力于提升其规模、复杂性与性能。

\----------

参考资料：Greenfield, L., & Pollen, S. (2025, March 27). Colossus under the hood: How we deliver SSD performance at HDD prices. Google Cloud Blog. https://cloud.google.com/blog/products/storage-data-transfer/how-colossus-optimizes-data-placement-for-performance


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
