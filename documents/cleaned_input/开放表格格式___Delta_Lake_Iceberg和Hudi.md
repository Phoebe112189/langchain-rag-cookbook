---
eid: 1beb0146e53e1f0d9de409b1a0f27bb7603a2738
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
开放表格格式 — Delta Lake、Iceberg和Hudi


什么是表格（Table）格式？

表格格式是一种用于组织数据文件的方式，旨在将数据湖中的数据结构化为类似于数据库的形式。


Apache Hive表格格式是最早且最常用的表格格式之一。


然而，Hive表格格式存在一些固有的问题：

*   过时的表统计信息（分区生命周期）

*   用户必须了解数据物理布局

*   缺乏数据的谱系/历史记录

*   缺乏模式演变（schema evolution）


Hive是在云计算时代之前编写的，其设计初衷并非针对对象存储进行优化。随着云计算的崛起和新的使用模式的出现，Hive开始面临性能上的挑战。Hive中的元数据表增长迅速，严重影响了其性能表现。

随着数据领域的发展，新的应用场景对数据湖提出了更高的要求。特别是，新系统需要以下数据湖功能作为核心特性：

*   事务支持（具备ACID属性）

*   统一的批处理和流处理

*   数据变更（支持合并或更正延迟的数据）

*   模式强制执行、演变和版本控制

*   元数据扩展性


此外，新应用场景还需要支持以下特性：

*   时间旅行（Time Travel）

*   并发读写

*   独立于存储的消费模式

*   数据质量

*   可插拔存储


为了解决这些问题，业界开始创建新的开放表格格式（Open Table Formats）。在本文中，我们将重点讨论以下三种表格格式：

*   Delta Table - **Databricks**

*   Iceberg - **Netflix**

*   Hudi - **Uber**


Delta Table

Delta Table是一种带有事务日志的Parquet表格。


**Delta日志**：这是Delta Table上所有操作的记录日志，包括添加文件、删除文件、更新元数据、设置事务、更改协议以及提交信息等。Delta日志以JSON文件格式存储，用于记录Delta Table在任何给定时间点的状态。

**数据文件**：这些是包含实际数据的Parquet文件，具有不可变性质。当数据行的内容需要更改时，Delta Lake会将当前文件中的所有行加载到内存中，应用必要的更新，然后将结果写出为新的Parquet文件。随后，这些操作会被记录在Delta日志中，旧的Parquet文件会从当前状态中移除，而新的Parquet文件会被添加到状态中。

如果您正在考虑使用Databricks的产品，Delta Table格式是一个明智的选择。

    from pyspark.sql import SparkSession


Iceberg

在Iceberg中，元数据的管理涉及到**三个关键文件**：1. 元数据文件 2. Manifest列表 3. Manifest文件。


**Metadata.json** - 此文件存储了与表相关的元数据信息。具体包括以下子部分：

*   快照（Snapshot）：它记录了表中所有文件的当前状态的快照列表。其中包含了表模式、分区规范以及清单列表的位置信息。

*   模式（Schemas）：用于跟踪表的结构变化。所有对表模式的修改都会在schemas数组中记录下来。

*   分区规范（partition-specs）：存储了关于如何对数据进行分区的信息。

*   排序顺序（sort-orders）


**清单列表**：这是一个文件，其中包含了所有的清单文件及其相关指标（如清单文件所覆盖的分区列的值范围）。它充当了清单与快照之间的桥梁。

**清单**：这是一个包含了数据文件列表的文件，其中还记录了这些文件的格式、位置以及指标信息（如每列数据的边界，如行数等）。

**数据文件**：这些是实际存储数据的物理文件。

Iceberg旨在解决与S3对象列表或Hive元数据存储的分区枚举相关的性能瓶颈问题。

Apache Iceberg致力于创建一个可移植的格式层，并提供了一套规范和目录服务的替代方案，以便与Hive等系统更好地集成。

**注意**：还有一个名为Hiveberg的插件，它允许我们从Hive的元数据存储中读取Iceberg表格，从而实现了两者的互操作性。

    from pyspark.sql import SparkSession

与Nessie协作的配置：

    org.projectnessie:nessie-spark-extensions-3.3_2.12:0.44.0 # Library for working with Nessie-based catalogs like Dremio Arctic

**Iceberg中的文件格式**

*   数据：Parquet

*   元数据：JSON

*   清单列表：Avro

*   清单：Avro


**Iceberg支持ACID特性：**

在Iceberg中，当写入操作启动更新时，会创建元数据文件，并尝试通过将元数据文件指针从当前版本交换到新版本来提交更新。但是，如果写入者发现基于其进行更新的快照不再是当前的，则必须根据新版本重试更新。

通过将一个表的元数据文件的原子交换为另一个表提供了可串行化隔离的基础。

读取操作与并发写入操作隔离，并始终使用表数据的已提交快照。


Hudi


**索引**：记录键和文件组/文件ID之间的映射。

**时间轴**：记录表上所有操作的事件序列，这些操作发生在不同的时刻。

**数据文件**：实际的Parquet格式数据文件。


如果数据湖文件需要被多种消费工具访问，并且需要管理可变数据集，Hudi是一个不错的选择。

    from pyspark.sql import SparkSession


总结

Delta Lake在数据湖和数据管道场景中表现卓越，而Iceberg在数据仓库和分析领域具有显著优势。至于Hudi，它在实时数据处理和流式分析场景中展现出了强大的能力。


注意：目前有一些项目，如Delta UniForm或Onetable，正致力于实现Delta Lake、Apache Hudi和Apache Iceberg之间的互操作性。Onetable的方法允许同一份数据在不同系统中进行查询，从而实现了数据的无缝集成。

例如，可以将使用Hudi摄取的表公开为Iceberg和/或Delta Lake表，而无需用户复制或移动底层数据文件。这种方法不仅保留了相似的提交历史，还支持正确的时间点查询，从而提高了数据的一致性和可用性。


开放表格格式（Open Table Formats）实际上是我们数据存储的包装器。它通常通过一系列文件来实现以下功能：

1.  跟踪表的模式/分区（DDL）更改。

2.  跟踪表的数据文件及其列统计信息。

3.  跟踪表上所有的插入/更新/删除（DML）操作。


\-----

Source:Amit Singh Rathore; Open Table Formats — Delta, Iceberg & Hudi; Jun 2, 2022


\--【本文完】\---

近期受欢迎的文章：

1.  [2024年数据平台的十大关注热点](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493583&idx=1&sn=331990b68d86022c326b0017db64f6a7&chksm=ce883cc4f9ffb5d24c59b62a7d8c3e1911c4789056be9c9e999e66bb310a98bf7caafed06813&scene=21#wechat_redirect)

2.  [2024年非结构化数据管理的4大变革方式](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492545&idx=1&sn=ff2317a8eaf46a924292a82e44f8492f&chksm=ce8838caf9ffb1dc638209a80d40285e6984eb762acbb5496c21e8dc0c5b81549c99575cca2b&scene=21#wechat_redirect)

3.  [2024年四大数据存储趋势](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492530&idx=1&sn=150770fb0b2cac3cd7044d2edb4d3d7e&chksm=ce8838b9f9ffb1af46f72014c8d1ccf50a4c382496340016d01ed3ea11ff6b64375076476711&scene=21#wechat_redirect)

4.  [2024年数据管理和存储的四大预测](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492066&idx=1&sn=7f054ef7982836d4af9cc2ed1dc7a0bf&chksm=ce883ae9f9ffb3ffb422f018a5b77bf64b1d38dda55d21decd9d1b82d9482cc015022d3cda0f&scene=21#wechat_redirect)

5.  [AI数据湖：大数据浪潮与企业技术重塑](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492044&idx=1&sn=15e72b9b6ee15a8a7bcf31e7a6d2ca68&chksm=ce883ac7f9ffb3d19ec519a424c54dd25295265abbf2043a53def314d03132be39a873b86844&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
