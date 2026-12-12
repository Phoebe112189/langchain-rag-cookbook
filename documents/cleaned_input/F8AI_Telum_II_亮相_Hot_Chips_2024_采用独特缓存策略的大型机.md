---
eid: 404a82b75d91
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- storage:三星
- packaging:CoWoS
- packaging:先进封装
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibjia6ysuNnDGHa1g8bolFPOMAQcMro3EPFGcj1An6rYicvkYM2F5mVU7w/0?wx_fmt=jpeg)

Telum II 亮相 Hot Chips 2024：采用独特缓存策略的大型机
=======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如今，大型机仍然发挥着至关重要的作用，为金融交易提供极高的正常运行时间和低延迟。Telum II 是 IBM 最新的大型机处理器，其设计与其他服务器 CPU 截然不同。它只有八个核心，但运行频率高达 5.5 GHz，并配备 360 MB 的片上缓存。IBM 还配备了用于加速 IO 的 DPU 以及板载 AI 加速器。Telum II 采用三星领先的 5 nm 工艺节点制造。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeib8Ky4ibFRVytX3DY6Wg5XcibAMBiaGddv3iblMJEFAIH84SgDLJUVGUibhiaA/640?wx_fmt=jpeg&from=appmsg)

IBM 的演示已经被其他媒体报道过了。因此，我将重点介绍我认为 Telum (II) 最有趣的功能。DRAM 延迟和带宽限制通常意味着良好的缓存对性能至关重要，而 IBM 经常部署一些有趣的缓存解决方案。Telum II 也不例外，它继承了 IBM 前几代芯片的虚拟 L3 和虚拟 L4 策略。

虚拟 L3
-----

  

---

Telum II 拥有 10 个 36 MB 的片上 L2 缓存，这绝对是巨大的。相比之下，AMD Zen 3 桌面和服务器 CPU 上的 L3 缓存通常为 32 MB。Telum II 的 L2 缓存中有 8 个连接到核心，1 个连接到 DPU，最后 10 个则不连接到任何缓存。另一个比较对象是高通骁龙 X Elite 中的 Oryon 核心，它拥有 12 MB 的 L2 缓存，延迟为 5.29 纳秒。高通考虑的是紧耦合的大容量缓存。Telum II 的 L2 延迟为 3.6 纳秒，并且拥有更大的启动容量。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeib7Kian7cKw6EMJlcgwMI6zukhYeicibLibAk2l1ykqE7UMCEMdqOibYYEc8g/640?wx_fmt=jpeg&from=appmsg)

高通的 Oryon 的 L2 延迟为 5.28 纳秒

  

这些巨大的二级缓存 (L2) 非常适合降低内存访问延迟，但却让 Telum II 陷入了尴尬的境地。现代 CPU 通常拥有一个由多个核心共享的大型缓存。共享缓存可以在低线程负载下为单个线程提供更多容量，并在多线程负载下减少共享数据的重复。但 Telum II 中的八个核心已经占用了 288 MB 的 SRAM 容量，以及相关的面积和功耗成本。即使对于专用的大型机芯片来说，更大的三级缓存也会非常昂贵。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibIz2ViaMv1SkBrZbS0DgC6jLLepXuekPaokGNJZjaticHucB3pvGCQLUw/640?wx_fmt=png&from=appmsg)

绿色=L2，红色=L3

  

IBM 的解决方案是减少缓存中的数据重复，并重新使用芯片的大量 L2 容量来创建虚拟 L3 缓存。从IBM 的专利来看，每个 L2 都有一个“饱和度指标”，该指标基于其核心将数据带入其中的频率（以满足未命中情况）。当 L2 踢出缓存行以便为传入数据腾出空间时，被驱逐的缓存行将转到另一个具有较低饱和度指标的 L2。这样，已经突破自身 L2 容量极限的核心可以将该容量保留给自己。没有连接核心的 L2 切片始终具有最低的饱和度指标，使其成为从 L2 中驱逐出的缓存行的首选目的地。如果另一个 L2 已经拥有被驱逐缓存行的副本，Telum II 会将该缓存行的所有权归还给该 L2，而不是将其放入虚拟 L3，这同样可以减少数据重复。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibVc30LVdxqibOiaMicU3p77kEzYafanhtMQDicfgz9mia3beeiczIXfCIHhCw/640?wx_fmt=png&from=appmsg)

绿色 = L2，红色 = 虚拟 L3（从 L2 驱逐的线路在其他 L2 中保留）

  

跟踪饱和度指标并非 IBM 防止虚拟 L3 独占 L2 容量的唯一方法。IBM 的专利还提到将虚拟 L3 线路插入到 LRU（最近最少使用）中间位置。替换策略是指缓存在新线路插入时选择要踢出的线路。LRU 代表最近最少使用 (Least recently used)，是一种替换策略，会将最近最少使用的线路踢出。通常情况下，新插入的线路会被放入 MRU（最近最多使用）位置，最后被替换。但虚拟 L3 线路可以放置在中间位置，从而优先考虑核心引入的 L2 线路。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeib6anTUfsGHicKkU7L8UTjpO4MSxJDXnhfnSOPMEmx1E9JW9bb1W3tVicQ/640?wx_fmt=png&from=appmsg)

使用中间位置还可以让 IBM 控制虚拟 L3 可以使用的 L2 容量。例如，将虚拟 L3 填充放置在 LRU 和 MRU 位置的中间位置，会将虚拟 L3 限制为使用 L2 容量的一半。很容易看出 IBM 如何利用这一点来优雅地适应不断变化的应用需求。如果一个核心空闲，其 L2 可以开始在 LRU 位置插入虚拟 L3 填充，从而让虚拟 L3 使用该切片中的所有可用容量。

除了确保 L2 容量不被挤压之外，虚拟 L3 还面临另一个挑战。虚拟 L3 中的一条线路可能位于 Telum II 的十个 L2 切片中的任何一个。在 AMD、Arm 和 Intel 的 L3 缓存中，地址始终指向同一个切片。核心可以查看地址位的子集，并准确知道将请求发送到哪个 L3 切片。但 IBM 的情况并非如此。显然，IBM 通过检查所有 L2 切片以进行虚拟 L3 访问来解决这个问题。我问他们是否担心更多标签比较带来的开销，但他们说这不是问题，因为 L2 未命中率很低。重要的是要记住，工程师试图保持 CPU 设计的平衡，而不是投入大量资源来确保它在每一个方面都表现出色。Telum II 核心最多可以使用 36 MB 的 L2 容量。在其他因素相同的情况下，它未命中 L2 的次数应该比 Zen 5 核心在其 32 MB L3 中的未命中次数要少。 Zen 5 上的 L3 访问可能消耗更少的电力，但 AMD 需要这种情况，因为 Zen 5 内核的 L2 容量比 Telum II 内核低一个数量级。

为何止步于 L3？
---------

  

---

IBM 的大型机芯片并非孤立部署。最多可将 32 个 Telum II 处理器连接起来，形成一个大型共享内存系统。同样，IBM 也在着眼于更大的缓存容量，这次是跨整个系统，而不是单个 Telum II 芯片。他们再次应用了相同的虚拟缓存概念。Telum II 通过将 L3 缓存牺牲品发送到其他具有备用缓存容量的 Telum II 芯片，创建了一个 2.8 GB 的虚拟 L4 缓存。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibJCdCJ1HPDlPF2cxfNbibiaiamxffDMG5NcTaBibxibj0ibUAgGdyuH67HSNw/640?wx_fmt=png&from=appmsg)

先前 Z16/Telum 上的 CPC（中央处理器复合体）抽屉

  

我不确定 IBM 是如何实现虚拟 L4 的，但之前的 IBM 大型机设计或许能提供一些线索。IBM 将大型机 CPU 组织到 CPC 抽屉中，这有点类似于机架式服务器。CPC 无法像服务器那样独立运行，因为它不包含非易失性存储器或电源单元，但它确实将一组 CPU 和 DRAM 物理上紧密相邻地放置在一起。之前的 IBM 设计有一个抽屉宽度的 L4，Telum II 可能也会这样做。2.8 GB 的 L4 与八个 Telum II 芯片的片上缓存容量一致。如果一个抽屉有八个 Telum II 芯片，就像一个 Z16 抽屉有八个 Telum 芯片一样，那么 IBM 可能会将 L3 受害者持久化到整个抽屉中。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibK8Gog84JiaM1LskE0lN5H33RAzd2ZJnHpcIEuNicd40HIX4W75nJNmAg/640?wx_fmt=jpeg&from=appmsg)

再往前追溯，z15 有一个系统控制器 (SC) 芯片，带有一个巨大的 960 MB L4，在一个抽屉中共享

  

IBM 声称虚拟 L4 访问的延迟为 48.5 纳秒。要实现跨越抽屉边界的延迟将是一项相当大的挑战。尽管 Telum II 雄心勃勃，但我认为这未免有些过高。关于延迟问题，IBM 很可能认为 L3 错误发生概率足够低，因此 48.5 纳秒的 L4 延迟并不是什么大问题。IBM 在跨芯片边界实现如此低的延迟方面也功不可没。相比之下，Nvidia 的 Grace 超级芯片采用单片芯片，L3 延迟超过 42 纳秒。

回顾 Telum
--------

  

---

谈到 Telum II 的缓存策略，就不能不提最初的 Telum/Z16。IBM 正是在 Telum/Z16 上将虚拟 L3 和 L4 缓存引入其大型机产品线。Telum 在去年的 Hot Chips 2023 大会上亮相。此后，IBM 发布了更多关于 Telum 虚拟 L3/L4 设置如何运作的信息。这是一个相当简单的方案，每个 32 MB 的 L2 切片被分成两个 16 MB 的段。如果某个核心不需要其全部 L2 容量，其中一个段可以成为虚拟 L3/L4 的一部分。如果核心空闲，所有 32 MB 都可以用于虚拟 L3/L4。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeib7rPibEoYhvpnmEOibG9QnmTGoictquXk9k1zjvClKibRRQgeL9icb2XRiaXA/640?wx_fmt=jpeg&from=appmsg)

IBM 的技术概述进一步阐明，虚拟 L4 缓存是跨抽屉实现的。一个 Z16 抽屉包含八个 Telum 芯片，每个芯片拥有 256 MB 的 L2 容量。在抽屉上运行的单线程工作负载拥有其自己的 32 MB L2 缓存。所有其他片上 L2 缓存都成为该线程的 224 MB L3 缓存，抽屉内的其他 L2 缓存合并在一起，形成一个 1.75 GB 的虚拟 L4 缓存。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibp8g22z1XuK993wft7mZ5ZKL72TKwcRg6iaVzPclibXudZh6moPNQaT7g/640?wx_fmt=png&from=appmsg)

Telum II 进一步推进了这一策略，在 L2、虚拟 L3 和虚拟 L4 上拥有更高的缓存容量。Cheese 接受采访后，我问 Telum II 如何处理虚拟 L3，他们提到了一致性类。我完全不知道一致性类是什么。毕竟 IBM 使用了我不熟悉的不同术语，我搜索了好一阵子才弄清楚一致性类本质上是一个缓存集。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibU2rb0uNdaug0bArEB12P8woibdSKGbYJvaiaVANgzTl3rkJFTyDfOAAg/640?wx_fmt=jpeg&from=appmsg)

有趣的是，我问 IBM 为什么使用与业内其他公司不同的术语。他们说，IBM 最先提出了这个术语，后来业界才采用了不同的术语。这番话既轻松又有趣。但这也提醒我们，IBM 是开发高性能 CPU 的先驱公司。

最后的话
----

  

---

CPU 设计人员必须在单线程和多线程性能之间取得平衡。服务器 CPU 往往侧重于后者，而客户端设计则相反。Telum II 和之前的 IBM 大型机芯片处理金融交易等服务器任务，但奇怪的是，它们似乎更注重单线程性能。IBM 实际上已将每个芯片的核心数量从 Z15 的 12 个减少到 Telum 和 Telum II 的 8 个。对单线程性能的关注在 IBM 的缓存策略中也显而易见。在 Telum II 上运行的单线程可以享受类似客户端的 L2 和 L3 访问延迟，但每个级别的容量都提高了一个数量级。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibm2Wv1qMBrGetUHaQ47pghPajjVhr5dW8wMCADznj1L3Vp14485r1Jw/640?wx_fmt=jpeg&from=appmsg)

IBM 网站上 Telum II 芯片的渲染图

  

我想知道 IBM 的策略是否适用于客户端设计。AMD 最高端的 CPU 芯片上拥有大量的 L3 缓存容量。例如，Ryzen 9 9950X 每个 CCD 拥有 32 MB 的 L3 缓存和 8 MB 的 L2 缓存。两个 CCD 加起来可以提供 64 MB 的 L3 缓存和 16 MB 的 L2 缓存，总缓存容量为 80 MB。如果所有这些缓存都用于单个线程，那么它与 VCache 部件获得的 96 MB L3 缓存相差无几。假设一个双 CCD 部件，两个芯片上都带有 VCache，则可以拥有超过 200 MB 的虚拟 L3 容量。

当然，实现这一点并非易事。IBM 的大型机芯片采用非常快速的跨芯片互连。Zen 5 CCD 的 Infinity Fabric 链路仅分别提供 64 GB/s 和 32 GB/s 的读写带宽。IBM 上一代 Telum 芯片的双芯片模块间带宽已经是其两倍，甚至超过了同一模块上 Telum 芯片间的带宽。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIeYglCf8k3lSibicwQhSvAeibQ6PukdLSn8TQANiaicsEkN779s02tr71ickwj2ZyVfxXiaA4JLUbPeJ7Tw/640?wx_fmt=jpeg&from=appmsg)

AMD 或许认为消费者不愿为客户端 CPU 的先进封装技术支付溢价。但我真想知道，如果 AMD 能成为 GPU 市场的英伟达，发烧友们愿意为高端 SKU 支付 2000 多美元，会发生什么。正如 VCache 所展现的那样，游戏往往对缓存敏感。或许，采用 CoWoS-R RDL 中介层或类似封装技术以及虚拟 L3 的部件可以进一步提升游戏性能。

我要感谢 IBM 在 Hot Chips 2024 上的精彩演讲，以及在私下交谈中讨论其架构的部分内容。

chipsandcheese.com