---
eid: 9f32e1cf68ee
is_stale: false
matched_chains:
- packaging:台积电
- packaging:CoWoS
- packaging:Chiplet
- pcb:CCL
- asic:定制芯片
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4leF9iaONnFBD1dKpvg8WP4ALftJVdpDJdFibfXUficQKbWb22oiaHb0x35A/0?wx_fmt=jpeg)

华为鲲鹏920和TaiShan v110 CPU架构：探究华为独特的 L3 设计及其首个内部核心
================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

华为是中国最大的科技公司之一，其企业产品涵盖从服务器到网络设备的方方面面。所有这些产品都需要先进的芯片才能保持竞争力。华为已投资其子公司海思半导体开发自主芯片，这使得华为既能根据自身需求定制芯片设计，又能保障业务免受供应链中断的影响。鲲鹏 920 是一款基于 Chiplet 的 CPU 设计，面向各种企业应用，包括云服务器、AI 加速器和无线基站。

这里，我们正在研究华为网卡中的 24 核鲲鹏 920 CPU 子系统。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4ld9zj9XVnrvclg2b8dIehLR9pia61VQZLAGCntCERQ3sEIZVPVXyXic3w/640?wx_fmt=jpeg&from=appmsg)图片来自华为研究出版物3

  

特别感谢 Brutus 的设置！

系统架构


========

鲲鹏 920 采用多颗芯片和台积电 CoWoS 封装，实现海思所谓的“乐高式生产”。海思的 chiplet 策略使用等高芯片并排放置，计算芯片位于中心，IO 芯片位于侧面。计算芯片被称为超级 CPU 集群 (SCCL)，在芯片的顶部和底部边缘包含 DDR4 控制器，从而将芯片的所有边缘区域用于片外接口。SCCL 采用台积电 7nm 工艺制造，包含多达 32 个带有 L3 缓存的 TaiShan v110 CPU 内核。单独的 IO 芯片采用台积电 16nm 节点，连接到 PCIe、SATA 和其他低速 IO。所有芯片都位于 65nm 中介层之上。

> 芯片间带宽能够达到 400 GB/s，并具有一致性
> 
> *   鲲鹏920：首款基于7nm Chiplet的64核ARM云服务SoC
>     

海思基于乐高积木的生产方式与英特尔的chiplet策略相似，后者同样强调高跨芯片带宽，但代价是封装技术成本更高，芯片间距离限制也更严格。与英特尔的Sapphire Rapids类似，将内存控制器置于CPU芯片上，可让较小的SKU访问DRAM，而无需通过另一个chiplet路由内存请求。Sapphire Rapids利用其高跨芯片带宽，使其多芯片设置对软件而言看起来像是单片的。L3和DRAM资源可以跨芯片无缝共享，而NUMA设置中软件必须使用不同的内存池。奇怪的是，我找不到任何证据表明鲲鹏920可以跨多个SCCL整合L3和DRAM资源。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lvEEgYn7Kb5ZOicf73V45ay3FJM79ACjczYfXF6HJUOM0UCpGbniaH7WQ/640?wx_fmt=png&from=appmsg)论文4中的图片展示了裸片作为不同的 NUMA 节点暴露的情况。其他来源的 numactl 示例输出也显示每个裸片都充当着一个独立的节点。

  

鲲鹏 920 使用华为的“Hydra”链路支持双插槽和四插槽配置，这有助于进一步扩展核心数量。当代每插槽核心数量相似的服务器处理器（例如 Ampere Altra 和 AMD 的 Zen 2）只能扩展到双插槽配置。

计算芯片拓扑和 L3 缓存


-----------------

SCCL 计算芯片内的 TaiShan v110 核心被分组为四核 CPU 集群 (CCL)。双向环形总线连接计算芯片上的模块，包括 CPU 集群、L3 数据库、内存控制器以及与其他芯片的链路。L3 数据库与 CPU 集群配对，但似乎位于不同的环路停止器上，而不是像英特尔和 AMD 设计那样与 CPU 集群共享一个环路停止器。完全启用的 SCCL 具有八个 CPU 集群，有 21 个环路停止器。我们的 24 核 SKU 可能有两个 CPU 集群和 L3 数据库被禁用，但尚不清楚环路停止器是否仍然有效。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lKa0icJ1wibsIuXyr7nGJmtM55R7FslFBrSQUgGgxYibxB1DKD6nMFB3og/640?wx_fmt=png&from=appmsg)

  

不同寻常的是，华为将 L3 标签放置在 CPU 集群而不是 L3 数据库中。L3 还可以以不同的模式运行。“共享”模式的行为类似于 AMD、Arm 和 Intel 芯片上的 L3，使用所有 L3 组一起形成一个大型共享缓存。据推测，物理地址空间在 L3 组中进行哈希处理，在数据库中均匀分布访问以扩展带宽，同时防止数据重复。“私有”模式将 L3 组私有于最近的 CPU 集群，通过消除大部分互连来提高 L3 性能。第三种“分区”模式可以动态调整每个核心集群的私有 L3 容量。华为的论文暗示分区模式还可以在共享和私有模式之间动态调整 L3 策略，以处理不同任务甚至同一任务的不同阶段更喜欢私有或共享 L3 行为的情况。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lUYeq3BO44Fic9l5YdNSSiaQIPlsLazDXicu2z0icesuiaicTPAx8ot7KdKtQ/640?wx_fmt=png&from=appmsg)摘自华为论文3

  

分区模式是默认模式，也是测试系统上的唯一模式。部分鲲鹏 920 系统允许在 BIOS 中设置 L3 缓存策略，但测试系统没有 BIOS 界面，缓存控制设置也无法通过 UEFI 变量公开。在分区模式下，核心在接近 4 MB 的范围内可观察到合理的 36 周期 L3 延迟。随着私有 L3 部分扩展到包含附近的 L3 切片，延迟会随着测试规模的增大而逐渐增加。最终，随着测试规模接近 L3 容量，延迟会超过 90 周期。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l6UdcvGSlrUYSqFgguU29uqyic5ibtYRicj8Pw3f1X83ICa4RumibCme5XA/640?wx_fmt=png&from=appmsg)为简单起见，使用索引寻址，减去~1.5 个周期（~.58 ns）即可获得简单寻址的延迟

  

如果另一个核心遍历同一个测试阵列，L3 延迟在其整个容量范围内都会变得一致高。即使测试阵列仅略微超出 L2 范围，延迟也会达到 >90 周期的范围，这表明 L3 处于共享模式。令人惊讶的是，同一集群中两个核心之间的数据共享会触发类似的行为。也许 L3 在缓存行处于共享状态时进入共享模式，或者无法在集群的私有 L3 分区内缓存处于共享状态的缓存行。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4loIibzVpySwrWMTiaU6OWdcibjQFDHMicsq4xXUw9yia4aibw9UQLC64fRUDQ/640?wx_fmt=png&from=appmsg)

  

这并非总是最佳策略。例如，两个核心共享一个 2 MB 的阵列，最好将该阵列保存在私有的 L3 分区中。如果 L3 本身没有容量压力，数据重复就不是问题。集群内缺乏数据共享的特殊情况也令人费解。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lEVs9DyZonx8suUEafsACZJbG5fI9Sw25MKIeuCHmGEBdq4lozCib0Pg/640?wx_fmt=png&from=appmsg)

  

从一个角度来看，鲲鹏 920 的分区模式是一个优势，因为它利用了 L3 组如何更靠近某些核心放置。AMD、英特尔和大多数 Arm 芯片在底层具有相同的非均匀 L3 延迟特性，但不要试图用它将 L3 数据放置得更靠近核心。但从另一个角度来看，分区模式试图弥补较差的互连性能。当 L3 以共享模式运行或单个核心使用整个 L3 时，鲲鹏 920 的 L3 延迟比英特尔的 Sapphire Rapids 更差。每个核心只有 512 KB 的 L2，这很残酷。我倾向于后一种观点，因为即使对最近的 L3 切片的核心私有访问也具有与 Zen 2 的 L3 相同的周期计数延迟，后者将访问分布在 L3 组中。Zen 2 通过共享或私有读取模式在整个 L3 容量范围内保持一致的低延迟。因此，鲲鹏 920 的分区模式最好被看作是一种有时可以覆盖高延迟互连的机制。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lcmwa382Pjv5sh9eF0Lh67lxujtTtUm89kHpm9PU30q65mQS1lpKGhA/640?wx_fmt=png&from=appmsg)

  

四核 TaiShan v110 集群可实现 21.7 GB/s 的 L3 读取带宽，因此鲲鹏 920 的集群级带宽瓶颈与英特尔的 E-Core 集群类似。然而，鲲鹏 920 的带宽瓶颈更为严重。集群内兄弟核心之间的带宽争用可能导致 L3 延迟超过 80 纳秒。英特尔的设计也会导致延迟增加（如在 Skymont 上测试的那样），但总体延迟更低，带宽更高。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lBpicaR9OFZdX3ytFTMUAQDhcib4ZSXbOGXy0elXzBz0Zf8OzTq69iajsg/640?wx_fmt=png&from=appmsg)

  

DRAM 访问由位于计算芯片顶部和底部边缘的一对双通道 DDR4 控制器提供，在测试设置中连接到 32 GB 的 DDR4-2400 内存。使用只读模式测得的读取带宽为 63 GB/s。对于服务器芯片而言，96 纳秒的空载延迟尚可，但在中等带宽负载下，延迟会迅速上升至 100 纳秒以上。超出带宽限制可能会导致延迟超过 300 纳秒。虽然延迟不算太好，但比高通 Centriq 接近 600 纳秒的延迟控制得更好。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lhZeFqVcqwzpsumLu1D30UIGqibNgKRK6KFQKtnuGDzgXR7uTM2gBbdw/640?wx_fmt=png&from=appmsg)

  

核心到核心延迟测试


-------------

鲲鹏 920 在四核集群内执行缓存行反弹时，延迟尚可。跨集群访问的延迟会显著增加，并且可能因共享缓存行的所在位置而异。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l3U8EYOnTx3wFnvdKYQWvFjJCP6rlib4Eq8LbMNjjGHeBVdHCGBtOyxQ/640?wx_fmt=jpeg&from=appmsg)

  

与 AMD 的 Zen 2 相比，集群内和跨集群情况下的延迟都更高，至少在桌面平台上是这样。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lLveCqg6KjMicvlMJsDRe8ywo7sdVsWg9TsEicibxgpdCKACWzp0sQEw5A/640?wx_fmt=jpeg&from=appmsg)

  

缓存到缓存的传输在实践中很少见，我运行此测试只是为了展示系统拓扑结构，并提供一些关于如何处理缓存一致性的线索。核心到核心的延迟不太可能对应用程序性能产生重大影响。

TaiShan v110核心概述


====================

海思的 TaiShan v110 是一款 64 位 ARM (aarch64) 内核，支持 4 宽乱序执行。这是华为首款定制内核设计。虽然华为之前在服务器 SoC 中使用过 Arm 的 Cortex A57 和 A72，但 TaiShan v110 似乎与这些较旧的 Arm 设计没有太多共同之处。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l1qMaymdLpIoOr7RKbBUZkNJDrsrLB0FIatXvz771cNFsef3Ukshxiag/640?wx_fmt=png&from=appmsg)

  

该核心具有适度的重新排序能力、三个整数ALU和一个双管道FPU，并且每个周期可处理两次内存操作。它与几年前英特尔的Goldmont Plus大致相当，但比Goldmont Plus略大，并且拥有更强大的服务器级内存子系统。Arm的Neoverse N1是另一个比较对象，因为它是另一个在台积电7nm节点上实现的密度优化的aarch64核心。Neoverse N1也是4位宽，但其乱序引擎略大。

分支预测


--------

华为的公告称，TaiShan v110 使用“两级动态分支预测器”。两级预测使用分支地址和先前的分支结果来索引到预测分支结果表中。这是一种相对简单的预测算法，但随着 2010 年代的到来，它在高性能设计中逐渐失宠。华为也可能指的是“两级”BTB 设置，或者是一个创建两个覆盖级别的子预测器。通过对条件分支进行简单测试，这些分支以不同长度的随机模式被执行或不执行，TaiShan v110 的行为有点像 Arm 的 Cortex A73。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4libv6rJYrw9tRlCMlzRY9p8qfnUBE9MpVzNwnzCI13WT5pic0jqoawcNg/640?wx_fmt=png&from=appmsg)

  

64 条目 BTB 为已执行分支目标提供单周期延迟，从而实现零气泡分支执行。除此之外，只要代码不超过 32 KB 且分支间距不太近，分支预测器处理分支的延迟为 3 周期。间距为 16B 或更小的分支会产生额外的惩罚周期，任何密度更大的分支性能都会下降。溢出 L1i 会显著增加分支执行延迟。如果每 64B 缓存行只有一个分支，则从 L2 提取的延迟将达到 11-12 个周期，而当必须从 L2 提取代码时，延迟将超过 38 个周期。这与数据端 L2 和私有 L3 的延迟大致一致，这表明分支预测器无法领先于其余指令提取来驱动预取。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lQUkK1z6bHDrz2TCPG5UWYqDadEWU61UuzUYDky6dtw88iaicIiaf1UJRA/640?wx_fmt=png&from=appmsg)

  

包含 31 个条目的返回堆栈用于处理返回。对于更常见的间接分支情况，间接预测器最多可以跟踪每个分支 16 个周期，或者在受到重大惩罚之前，总共可以跟踪大约 256 个间接目标。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lntQyTzQufatKTzzichs34IibFnhkjzRkf3Uryo1a2UdWouX4SHIEdeFg/640?wx_fmt=png&from=appmsg)

  

SPEC CPU2017 的分支预测准确率与英特尔的 Goldmont Plus 大致相当，但 Goldmont Plus 略胜一筹。AMD 同期推出的 Zen 2 性能更强劲，展现了台积电 7nm 节点高性能核心的潜力。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lrMmqic8GmTDlSqSicmOHe2LLYbBMDicDVxzsklgx2EWBTLzsNIRcQ8uYg/640?wx_fmt=png&from=appmsg)

  

指令获取


--------

TaiShan v110 拥有 64 KB 指令缓存，每周期可为核心提供四条指令。指令端地址转换使用 32 条目 iTLB，它由 1024 条目 L2 TLB 支持。L2 TLB 可能与数据访问共享，但我目前还没有编写测试来验证这一点。随着代码溢出 L1i，指令获取带宽急剧下降，平均每周期 6-7 个字节。这使得 L2 代码读取带宽略低于英特尔的 Goldmont Plus 或 Arm 的 Neoverse N1。L3 的代码带宽非常差，与在 Goldmont Plus 或 Neoverse N1 上从 DRAM 获取指令差不多。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4ltA2kRPOqHx1rlqDIqNpGZZQuwtFibmvHoQPmdWkbXljraiaUSgpYjUuw/640?wx_fmt=png&from=appmsg)

  

指令由 4 位宽解码器解码，转换为微操作。然后，内核执行寄存器重命名，并分配其他后端资源来跟踪这些指令，从而实现乱序执行。重命名器可以执行移动消除。

执行引擎


--------

TaiShan v110 采用基于 PRF 的执行方案，其中寄存器值存储在物理寄存器文件中，而其他结构则存储指向这些寄存器文件条目的指针。重排序缓冲区容量与英特尔的 Goldmont Plus 相似，但 TaiShan v110 拥有更大的整数寄存器文件和内存排序队列，使其更胜一筹。调度器布局将微操作分为 ALU、内存访问和 FP/向量类别，并为每个类别使用单独的统一调度器。每个调度器大约有 33 个条目。Goldmont Plus 在整数方面采用分布式调度器布局，而 Arm 的 Neoverse N1 采用纯分布式调度器布局。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lfTMzICHicHUbFy7BPCiaJqMWEMPdTurLwJl9WFpOBdZ5BPhvWJbiaPABg/640?wx_fmt=jpeg&from=appmsg)

  

SPEC CPU2017 的工作负载给 TaiShan v110 的调度器带来了巨大的压力。调度器条目在任何核心上通常都是“热”资源，因此这种情况很常见。整数寄存器文件容量很少成为问题，因为核心拥有几乎足够的整数寄存器来覆盖 ROB 容量。TaiShan v110 在单独的寄存器文件中重命名标志（条件代码），大约有 31 个重命名选项可用。标志重命名也很少成为问题，除非在文件压缩和 505.mcf 等分支繁重的工作负载下。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l7driaMBjS5ibfInqwpk2rkRRvY45VgkgPZ5XbvMP2BbV8EXJctuHoaUQ/640?wx_fmt=png&from=appmsg)

  

浮点工作负载除了给浮点处理器 (FPU) 的调度器带来压力外，还会给浮点/矢量寄存器文件带来压力。TaiShan v110 的浮点/矢量寄存器文件容量可能与 Goldmont Plus 相似，但可用于重命名的寄存器文件较少，因为 aarch64 定义了 32 个浮点/矢量寄存器，而 x86-64 上只有 16 个。更大的寄存器文件将有助于更好地平衡核心的浮点和矢量工作负载。

### 

执行端口

TaiShan v110 的整数执行端有四个端口。其中三个是通用 ALU，用于处理简单常见的运算，例如整数加法和按位运算。分支指令可以通过其中两个端口执行，但该核心与当时其他核心一样，每个周期只能维持一个分支指令。第四个端口专用于多周期整数运算，例如乘法和除法。整数倍数运算的执行延迟为四个周期。Goldmont Plus 和 Neoverse N1 类似地也具有 3+1 个整数端口设置，但它们都将分支指令放在第四个端口上，而不是将其用于多周期运算。将分支指令放在第四个端口上可能对吞吐量略有好处，因为分支指令通常比多周期运算更常见。将分支指令放在专用端口上也会自然地优先处理它们，因为没有其他指令类别会争用同一个端口。这有助于更快地发现错误预测，从而减少工作浪费。另一方面，TaiShan v110 的布局可能通过按延迟特性对端口进行分组来简化调度。

TaiShan v110 上的 FPU 有两个端口，这在当时低功耗和高密度优化设计中很常见。两个端口均可处理 128 位向量长度的浮点融合乘加运算，并支持 FP32 运算。FP64 运算以四分之一速率执行。FP32 FMA 运算的延迟为 5 个周期。奇怪的是，FP32 加法和乘法只能分别由一个端口处理，尽管它们都具有与 FMA 运算相同的 5 个周期延迟。向量整数加法可以使用两个端口，延迟为 2 个周期。只有一个端口具有向量整数乘法器。

加载/存储


---------

两个 AGU 端口生成内存地址，并为 L1D 命中提供 4 个周期的加载到使用延迟。使用索引寻址时，延迟会增加 1-2 个周期。来自 AGU 的虚拟地址通过 32 个条目的全关联数据 TLB 转换为物理地址。1024 个 L2 TLB 可处理更大的内存占用。命中 L2 TLB 会增加 11 个周期的延迟，这对于低主频核心来说比较慢。AMD 的 Zen 2 和英特尔的 Goldmont Plus 分别具有 7 个和 8 个周期的 L2 TLB 延迟。值得注意的是，Zen 2 的 TLB 容量是后者的两倍，达到 2048 个条目，并且可以达到更高的主频。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4liar8Fe86upd7TULuibKaNCDvZvxbPawibcO96kpc0e7cbbcDXCLLQ9A6w/640?wx_fmt=png&from=appmsg)

  

必须将加载地址与先前的存储地址进行核对，以检测内存依赖性。存储转发延迟为 6-7 个周期，即使存储操作仅与后续加载操作部分重叠，也能显著保持这一延迟。内核的 L1D 似乎针对 16B 对齐的块进行操作。跨越 16B 边界时，转发延迟会增加 1-2 个周期。只要不跨越 16B 边界，独立的加载和存储操作就可以并行进行。

TaiShan v110 的 64 KB 数据缓存采用四路组相联设计，每周期可处理两次 128 位访问。两次访问均可进行加载，一次访问则可进行存储。数据缓存带宽优于英特尔的 Goldmont Plus，后者每周期也可处理两次 128 位访问，但仅限于一次加载和一次存储。加载操作的数量通常远多于存储操作，因此 TaiShan v110 在实际应用中应该具有带宽优势。Neoverse N1 是一种较新的密度优化设计，其 L1D 带宽与 TaiShan v110 相似。

二级缓存


--------

TaiShan v110 上的 L2 缓存容量为 512 KB，每个核心独享。尽管核心以四个为一簇排列，但不像英特尔的 E-Core 那样拥有簇级共享缓存。L2 的延迟为 10 个周期，因此在周期数方面比 Neoverse N1 或 Zen 2 更快。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lqaDCkIeDOQwsJW3aaqOWeIKjavFnJX07fXwhAicLCqmyibHwjQmlF3FA/640?wx_fmt=png&from=appmsg)

  

L2 平均每周期大约 20 字节，这表明内核在 L2 和 L1D 之间可能有一个每周期 32 字节的接口。使用“读-修改-写”模式并没有增加带宽，因此 L2 到 L1D 的接口可能不是双向的。不过，考虑到内核较大的 L1D 和适中的矢量功能，L2 带宽仍然足够。

TaiShan v110 的 L2 似乎是以牺牲容量为代价来追求高性能的。Goldmont Plus 则采用了相反的设计，使用了一个 4 MB 的大型共享 L2，因为 L2 也充当了最后一级缓存。华为可能希望依靠动态 L3 分区来降低平均 L2 未命中延迟，从而使 L2 设计能够专注于速度。

性能：SPEC CPU2017


===================

华为选择 SPEC CPU2017 的整数套件作为评估 TaiShan v110 的指标，因为其目标市场包括“涉及大量整数运算”的工作负载。在单核测试中，TaiShan v110 分别领先 Arm 的 Cortex A72 和英特尔的 Goldmont Plus 22.5% 和 7%。毫无疑问，它比前几代的处理器内核更胜一筹。但考虑到 TaiShan v110 的制程节点优势、更大的末级缓存以及更强大的 DRAM 控制器，它与 Goldmont Plus 的领先优势并不明显。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l8JyibkaJE8ntyH75Vice5ibmgGBWJhk0jEF2GicZ4IUqybSB9KjdprZzww/640?wx_fmt=png&from=appmsg)

  

与台积电 7nm 同类产品相比，TaiShan v110 的处境更加艰难。Arm 的 Neoverse N1 比 TaiShan v110 快 52.2%。AMD 的 Zen 2 则遥遥领先，这对于高性能设计来说在意料之中。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lJVnerMTsgWm0CgpDRlX5W9zQ2j1rZ2Lvp79wJ2hiaxXiaiaZibQiayNovSA/640?wx_fmt=png&from=appmsg)

  

虽然 TaiShan v110 总体上优于 Goldmont Plus，但在 505.mcf、525.x264 和 503.bwaves 上却落后。在这三种情况下，TaiShan v110 的每条指令预测错误率更高，分支预测准确率也更差。不知何故，这些测试对 TaiShan v110 的预测器提出了挑战，尽管它的分支预测器在其他对分支预测器施加压力的子测试（例如 541.leela）中达到了与 Goldmont Plus 类似的准确率。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lbEicibzKQknKsQBgawYEbNyRIJc6WU5Lgtom7RahhHWIzcNa1UjX0Hlg/640?wx_fmt=png&from=appmsg)

  

Neoverse N1 在每个子测试中都胜过 TaiShan v110。Neoverse N1 最大的优势来自 505.mcf 和 525.x264。前者中，Neoverse N1 的分支 MPKI 为 15.03，而 TaiShan v110 为 16.64。505.mcf 除了分支预测错误外，还受到后端内存访问的严格限制，这对任何 CPU 核心来说都是一场噩梦。Ampere Altra 的缓存设置和更好的分支预测器可能使其性能比鲲鹏 920 高出 100% 以上。525.x264 的情况更难理解。我怀疑我在获取分数报告时在鲲鹏 920 上的运行情况不佳，因为随后使用性能计数器的运行表明，根据实现的 IPC、实际指令数和时钟速度，分数差距不应该那么大。然而，由于时间限制和远程测试设置，没有机会进行跟进。

无论 525.x264 的表现如何，Neoverse N1 的优势显而易见。N1 拥有出色的分支预测器，在所有子测试中取分支预测准确率的几何平均值时，其性能几乎与 Zen 2 中的分支预测器相当。它的乱序执行引擎仅比 TaiShan v110 中的引擎略大。但 N1 的后端资源更加均衡。它拥有更多的整数端调度程序条目和更大的浮点/向量寄存器文件。TaiShan v110 经常在这两个方面感到压力。在内存子系统方面，鲲鹏 920 分区模式的任何优势似乎都被 Neoverse N1 更大的 L2 所抵消。

最后的话


========

鲲鹏 920 拥有一系列引人入胜的特性。它是服务器领域台积电 7 纳米工艺节点的早期采用者，领先于安培 Altra 和 Zen 2 服务器版本上市。它采用台积电的 CoWoS 封装，而当时 AMD 选择了更简单的封装走线，而安培则坚持采用单片设计。当其他公司（IBM 除外）仅以相当于“共享”的模式运行其 L3 缓存时，动态 L3 行为是一项突出的特性。我相信许多技术爱好者都研究过英特尔和 AMD CPU 上的多存储体 L3 设计，并想知道他们是否会尝试将 L3 数据更靠近最常使用它的内核。华为正是在尝试这样做。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lYR3Xv52mG8NBvA9QtE1Lg5aN9RNvkkia3bbkNiatvO6hiaiaO5cvwYUjzg/640?wx_fmt=jpeg&from=appmsg)

  

然而，鲲鹏 920 很难将这些特性转化为优势。如果芯片没有设置为像单片设计那样对软件运行，那么 CoWoS 的高跨芯片带宽似乎就被浪费了。L3 的分区模式根据数据共享行为提供不一致的性能。当单个核心需要使用大部分 L3 容量或核心共享数据时，L3 性能不佳。即使不利用 bank/核心局部性，Zen 2 均匀快速的 L3 也能更加一致、性能更高。Neoverse N1 使用更大的 L2 来使核心免受 L3 延迟的影响，在实践中看起来也是一个更好的选择。也许唯一的优势是其 chiplet 设计的灵活性，这使得华为能够在重复使用芯片的同时覆盖更广泛的产品类别。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lwPFE2jYqSdgMKYhMyG7FfN5KLoV4Vw111TUyYRrLu6jicDjCjfWaXUg/640?wx_fmt=png&from=appmsg)

  

在核心层面，很难不得出这样的结论：台积电的 7nm 优势也被浪费了。Neoverse N1 在同一节点上瞄准了类似的目标，并且做得更好。Arm 在密度优化设计方面的才能确实得到了体现。他们能够将更大的结构塞进相同的区域，包括一个带有 6K 条目 BTB 的分支预测器和一个更大的矢量寄存器文件。他们能够更好地调整核心结构，以减少延迟受限工作负载中的后端资源停顿。最后，他们能够为 Neoverse N1 提供两倍的 L2 容量，同时将其全部保持在与 TaiShan v110 相同的面积占用范围内。由于设计目标不同，与 AMD 的比较要困难得多。但有趣的是，Zen 2 在桌面核心上运行时实现了类似的面积效率，即使增加核心宽度和重新排序容量会导致收益递减。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lMcfX4nmNzkUFF5GBmvBvI5sQXYDWBoJtjxf17ribZIRrnOestoFNZpw/640?wx_fmt=jpeg&from=appmsg)

  

对比这些核心，我们可以看出 AMD 和 Arm 充分利用了台积电的 7nm 工艺，而海思则表现平平。但“适度”或许就足够了。华为并不需要 TaiShan v110 来与 Neoverse N1 和 Zen 2 正面交锋。它需要一个能够维持业务发展的优秀核心。TaiShan v110 完全有能力胜任这一角色。或许更重要的是，海思早期对台积电先进技术的采用以及对动态 L3 行为的尝试表明，海思工程师不惧于积极进取。这意味着 TaiShan v110 可以作为未来设计的跳板，为华为的未来提供保障。

chipsandcheese.com