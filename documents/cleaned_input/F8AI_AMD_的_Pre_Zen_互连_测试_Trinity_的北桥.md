---
eid: b437697efa76
is_stale: false
matched_chains:
- core:HGX
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHOr1YJeodibDibic8MpXMYaJThRgWrVnd9p7BzHxkLbZ8HfDvyAbMxIpLQ/0?wx_fmt=jpeg)

AMD 的 Pre-Zen 互连：测试 Trinity 的北桥
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如今，AMD 的 Infinity Fabric 互连技术已广泛应用于公司所有产品线。Infinity Fabric 为传输层提供了定义明确的接口，并允许不同的功能模块将互连视为黑匣子。该系统运行良好，足以支持 AMD 打造各种集成 GPU 产品，从 Steam Deck 的微型梵高 APU，到搭载四块 MI300A 芯片的大型系统。在所有这些产品中，Infinity Fabric 都支持一致的内存访问，因为 CPU 和 GPU 请求会汇聚到具有探测过滤器并可以从适当来源请求数据的一致从属设备 (CS-es)。

十多年前，AMD 也曾尝试打造强大的 iGPU，但当时他们的互连架构截然不同。他们的北桥架构得名于 Athlon 64 时代，当时 AMD 将芯片组北桥的功能集成到了 CPU 芯片上。AMD 的工程师在 Athlon 64 的开发过程中可能并未预见到需要紧密集成 GPU，因此互连架构的设计初衷是将几个 CPU 核心捆绑在一起，并以低延迟处理内存请求。但后来 AMD 收购了 ATI，并开始尝试通过打造强大的 iGPU 来充分利用其新的图形处理能力。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHkcxVLmkicuZaBJXcrib1M5wND3k7IeHKyGWcQDrS1vdsXkYicRhaSC5XA/640?wx_fmt=jpeg&from=appmsg)

“Trinity”是 AMD 于 2012 年推出的加速处理器 (APU)。它结合了两个双线程 Piledriver CPU 模块和一个 6-SIMD Terascale 3 iGPU。本文我将探讨 AMD 第二代 iGPU 与 A8-5600K 的互连方案，A8-5600K 是 Trinity 的简化版，启用了四个 Terascale 3 SIMD，CPU 睿频从 4.2 GHz 降至 3.9 GHz。我正在使用微星 FM2-A75MA-E35 主板测试这款芯片，主板上配有 16 GB 金士顿 DDR3-1866 10-10-9-26 内存。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHR2XuiaFhyh6ePR8vicS99nPyPNhdvQzJ6wsWHZ9JibtP0sKwuvFHIsR9g/640?wx_fmt=jpeg&from=appmsg)

Trinity 的片上网络类似于 AMD 的首款 APU Llano，并且与 AMD 的 Athlon 64 北桥有明显的相似之处。北桥位于单独的电压和频率域，在 A8-5600K 上以 1.8 GHz 的频率运行。它使用两级交叉开关设置。CPU 核心连接到系统请求接口 (SRI)，该接口将请求路由到一组队列。大多数内存请求都会进入系统请求队列 (SRQ)。SRI 还在单独的队列上接受传入的探测，并将其路由到 CPU 核心。第二级交叉开关（简称为 XBAR）连接到 SRI 的各个队列并将请求路由到 IO 和内存。XBAR 也可以处理 IO 到 IO 的通信，尽管这种流量在消费级系统中很少见。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHoXn6XqtibZ0eF9FZPFAqSXl2MZZ7BpjGxmhBPwY3yhPJ0UYNgEGOzkg/640?wx_fmt=jpeg&from=appmsg)

在 Trinity 上，XBAR 的调度程序 (XCS) 有 40 个条目，比台式机和服务器 Piledriver 芯片上的 64 个条目 XCS 略小。AMD 默认在 SRI、内存控制器 (MCT) 和上行通道之间分配 22+10+8 个条目，不过 BIOS 可以选择不同的 XCS 条目分配。XBAR 将内存请求发送到 MCT，MCT 根据类型和使用年限对请求进行优先级排序，并包含一个步进访问预取器。与 Infinity Fabric 的 CS 类似，MCT 负责确保缓存一致性，并可以将探测信息发送回 XBAR。MCT 还将物理地址转换为仅覆盖 DRAM 支持的内存空间的“规范化”地址。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHjEnlcSH2dIOZxGE9NibxpB2YhoTiaPI8IW5FibSU4aViaTmlRPvBwq2WIg/640?wx_fmt=png&from=appmsg)

Trinity 时代的所有 AMD CPU 都采用类似的 SRI+XBAR 配置，但 Trinity 的 iGPU 使其与纯 CPU 产品区别开来。iGPU 拥有自己的图形内存控制器 (GMC)，它可以在不同类型的请求之间进行仲裁，并调度请求以最大限度地提高 DRAM 带宽利用率。因此，GMC 的作用类似于 CPU 端的 MCT。“Radeon 内存总线”绕过 MCT，将 GMC 连接到 DRAM 控制器。AMD 文档偶尔会将 Radeon 内存总线称为“Garlic”，这可能是 Llano 开发期间使用的内部名称的延续。

第二个控制链路将 GPU 连接到 XBAR，就像任何其他 IO 设备一样。以前，该控制链路被称为“融合控制链路”或“洋葱”。我将使用“大蒜”和“洋葱”来指代这两个链路，因为这些名称更简洁。

“Garlic” Link（Radeon 内存总线）

  



-----------------------------------

Trinity 的“Garlic”链路允许 GPU 饱和 DRAM 带宽。它绕过了 MCT，从而绕过了北桥的缓存一致性机制。这是一个关键的设计特性，因为 CPU 和 GPU 通常不共享数据。监听 CPU 缓存以获取 GPU 内存请求会浪费电量，并使互连系统充斥着探测请求，而其中大多数请求都会漏掉。

绕过 MCT 还会跳过北桥的常规内存优先级机制，因此 MCT 和 GMC 具有各种机制来防止 CPU 和 GPU 相互争夺内存带宽。首先，MCT 和 GMC 可以限制 DRAM 控制器队列 (DCQ) 上的未完成请求数量。然后，DCQ 可以交替接受来自 MCT 和 GMC 的请求，或者可以设置为优先处理未完成请求较少的请求者。Trinity 默认采用前者。最后，由于 CPU 往往对延迟更敏感，Trinity 可以优先处理 MCT 端读取，而不是 GMC 请求。部分仲裁似乎发生在 DCQ 前面的队列中。AMD 的 BIOS 和内核开发者指南 (BKDG) 指出，GMC 和 DCT 之间有一个指向边带信号 FIFO 的 4 位读取指针，因此“Garlic”链路可能有一个包含最多 16 个条目的队列。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHgoicqXobd0BajBRsY93gYib3flqFeeBxTcFjSibtDutQcqm9p3wZ5S6rg/640?wx_fmt=png&from=appmsg)

从软件测试来看，Trinity 在 GPU 带宽需求不断增加的情况下，CPU 端延迟控制得相当不错。即使 GPU 对 DRAM 控制器的读写速度超过 24 GB/s，CPU 延迟仍然保持在 120 纳秒以下。在仅 CPU 带宽争用的情况下，加载延迟实际上会变得更糟，即使 Trinity 的 CPU 端无法完全饱和内存控制器。测试加载延迟时，我必须预留一个线程来运行延迟测试，因此上图中的带宽最高略高于 17 GB/s。在所有四个 CPU 逻辑线程上运行带宽测试线程，最终结果约为 20.1 GB/s。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHAuP6QH9kvickMUBQVKGtVjOIsNTsg4LzEIAuXT7GE7NBKTCjEfIRZnQ/640?wx_fmt=png&from=appmsg)

CPU 和 GPU 带宽负载混合显示，当 CPU 端带宽增加时，延迟会增加。同样，GPU 可以占用大量带宽，而不会对 CPU 内存延迟造成太大影响。SRI 和 XBAR 处的争用可能比 DRAM 控制器处更严重。

控制链路和缓存一致性（或非一致性）

  



--------------------------

集成 GPU 带来了在 CPU 和 GPU 之间实现零拷贝数据共享的前景，而不受 PCIe 总线的限制。数据共享在概念上很容易实现，但缓存一致性却并非如此，而缓存对于避免 DRAM 性能瓶颈至关重要。由于通过“Garlic”链路的请求无法监听缓存，“Garlic”无法保证它检索到的是 CPU 核心写入的最新数据。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHWz9veQKZVLBl8ZJBaU5uH5AyaMiamLdvoaSz8ibGpWPdsoLYwl2fftkA/640?wx_fmt=png&from=appmsg)

这就是“洋葱”链接的用武之地。OpenCL 程序员可以告诉运行时分配可缓存的主机内存，然后将其交给 GPU 使用，而无需显式复制。“洋葱”请求通过 XBAR 并切换到 MCT，MCT 可以向 CPU 缓存发出探测。这使得 GPU 可以访问 CPU 的可缓存内存空间并检索最新数据。不幸的是，“洋葱”无法饱和 DRAM 带宽，最高速度略低于 10 GB/s。Trinity 的互连也没有探测过滤器，因此探测响应计数超过每秒 4500 万次。奇怪的是，探测响应计数低于每 64B 缓存行发出一次探测的情况。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHia8e5qib0CRdxrlwHGxF2EvkGIWqzWTNPTTgicJwvWOMicLAYQjDl8vElA/640?wx_fmt=png&from=appmsg)

北桥性能计数器将“洋葱”请求计入 XBAR 的内存 IO 流量。“大蒜”流量不计入 XBAR，仅在 DRAM 控制器中观察到。奇怪的是，iGPU 在访问名义上在 GPU 内存空间之外分配的超大缓冲区（无 ALLOC\_HOST\_PTR 标志）时，也会产生内存 IO 流量，这意味着当 iGPU 耗尽由“大蒜”支持的内存空间时，它会使用“洋葱”链接。如果是这样，那么通过“洋葱”访问 iGPU 内存会比常规“大蒜”访问产生大约 320 纳秒的额外延迟。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHWPsTjo5kn4ZfaZlJ7o22ZLk27ps8kNNvF2VdrpQp8seG1Za5wCtV4w/640?wx_fmt=png&from=appmsg)

因此，Trinity 的 iGPU 在访问 CPU 端内存时会承受显著的带宽损失，即使两个内存空间都由相同的物理介质支持。AMD 后期推出的 Infinity Fabric 可以更无缝地处理这个问题，因为 CS-es 会观察所有 CPU 和 GPU 内存访问。Infinity Fabric CS-es 具有探测过滤器，使它们能够保持一致性，而不会产生大量的探测流量。

CPU 到 iGPU 内存访问

  



------------------------

指示 GPU 访问可缓存的 CPU 内存是实现零拷贝行为的一种方法。另一种方法是将 GPU 端内存映射到 CPU 程序的地址空间。这样做可以让 Trinity 的 iGPU 使用其高带宽“Garlic”链路，AMD 使用 CL\_MEM\_USE\_PERSISTENT\_MEM\_AMD 标志来实现这一点。但由于北桥不知道 GPU 通过其“Garlic”链路执行的操作，因此无法保证缓存一致性。AMD 的解决方法是使地址空间在 CPU 端不可缓存（技术上称为写入合并），这会严重影响 CPU 的性能。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHriaTSDzaBsibMExqiaiceb3WcRZNIgibtRCYMJMqkBoqWI0QII2od4x7UNg/640?wx_fmt=jpeg&from=appmsg)

除了无法享受缓存命中带来的更高带宽和更低延迟之外，CPU 也无法将来自同一缓存行的读取合并为单个填充请求。从北桥的角度来看，系统请求接口 (SRI) 向 XBAR 发送“已调整大小的读取”，而不是常规的“缓存块”命令。根据 Llano 的文档，CPU 到 iGPU 的内存请求路径仅支持单个待处理读取，这似乎也适用于 Trinity。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHaTtFIB9IrZUy3EnoIy5X2VoOzfecpjp7KvSWyricvodldmB444MZo5A/640?wx_fmt=png&from=appmsg)

由于 CPU 无法利用内存级并行性，带宽急剧下降。更糟糕的是，CPU 到 iGPU 内存路径在延迟方面似乎没有得到优化。在小型 8 KB 阵列中，指针追逐延迟约为 93.11 纳秒。相比之下，使用 1 GB 阵列，对具有 2 MB 页面的可缓存内存空间的请求实现的延迟低于 70 纳秒。我不确定 AMD 的驱动程序在将 iGPU 内存映射到 CPU 地址空间时使用多大的页面大小，但使用 8 KB 阵列应该可以避免 TLB 未命中并使两个数字具有可比性。在使用 Infinity Fabric 的 AMD 现代 Ryzen 8840HS 上，访问 GPU 内存时没有明显的延迟差异。此外，GPU 内存在映射到 CPU 端时仍然可缓存。然而，Ryzen 8840HS 的绝对内存延迟更差，超过 100 纳秒。

互连流量实践

  



===============

虽然 AMD 在设计 Trinity 时就瞄准了 GPU 计算，但它最大的卖点是作为一款经济实惠的游戏解决方案。许多现代游戏在 Trinity 上运行困难，甚至根本无法启动，因此我选择了一些较旧的工作负载，以了解 Trinity 的互连需要处理多少流量。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHw8txRmB6JKB7bvImVkBPczwNT6pTPoDEsWwed5qSvDNibKlOIT5zn7w/640?wx_fmt=jpeg&from=appmsg)

Unigine Valley 是 2013 年推出的 DirectX 11 基准测试。基准测试过程中收集的性能计数器数据显示，XBAR 中存在大量未观察到的 DRAM 流量，这可以归因于 iGPU 的“Garlic”链路。CPU 端内存带宽较低，通常保持在 3 GB/s 以下。在 1 秒的时间间隔内测量，总 DRAM 流量峰值达到 17.7 GB/s。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXH7iaH2wI2icUNMSfAjZibuhBr0qKAe9Fp36T7lJIlVdHPgXibDmzGKia4bUw/640?wx_fmt=png&from=appmsg)

《最终幻想 14》的苍穹之禁城基准测试是在《三位一体》发布几年后发布的。在“标准（笔记本电脑）”预设下，以 1280x720 分辨率运行，A8-5600K 的平均帧率为 25.6 FPS。显然，这算得上“相当高”，我对此也只是略有认同。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHFtZVk79icYw4QXU4eDc8mOFhIg79DwSeGD8RGjxLdrT7Lb1B10GFW7A/640?wx_fmt=jpeg&from=appmsg)

Heavensward 基准测试对带宽的需求更大，DRAM 带宽在 1 秒采样间隔内达到 22.7 GB/s。CPU 端占用的带宽也更多，通常保持在 3-4 GB/s 范围内，有时会飙升至 5 GB/s。不过，大部分 DRAM 流量可以归因于 iGPU，并使用“Garlic”链路。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHcCjV8h9flbA7icPjahWLUXibmwkNsE9dpEnUdIagAUIVKXXczLHfibeYg/640?wx_fmt=png&from=appmsg)

《上古卷轴OL》（ESO）是一款在《三位一体》发布几年后才推出的大型多人在线游戏，得益于FSR，它仍然可以在A8-5600K上运行（虽然勉强能跑）。我以1920x1080分辨率运行ESO，设置低画质，FSR设置为“画质”。帧率并不令人印象深刻，经常在20FPS以下。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHlS8eO8cTw3p5wHnIDYLyoibTNeINia24PjYsCWfIZ3YRuhvxU74WEX0Q/640?wx_fmt=png&from=appmsg)

CPU 带宽通常可以达到 4 GB/s 的高位，但这通常发生在加载或访问周围有大量玩家的中心区域时。与之前两个基准测试相比，GPU 端带宽需求较低，总带宽保持在 16 GB/s 以下。

RawTherapee 将相机原始文件转换为标准图像格式（例如 JPEG）。在这里，我正在处理来自尼康 D850 的 45 兆像素原始文件。RawTherapee 仅使用 CPU 进行图像处理，因此大多数 DRAM 流量是通过 XBAR 观察到的，这些流量来自 CPU。iGPU 仍然会占用一些带宽来刷新显示，偶尔还会使用 GPU 加速的 UI 功能。在本例中，我的 iGPU 驱动了一对 1920x1080 60 Hz 的显示器。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHTfVgONbBEfgJlurvg1iaa4QHrT24ERHrprTciassEbCnBbBdicicSYgumQ/640?wx_fmt=png&from=appmsg)

Darktable 是另一款原始数据转换程序。与 RawTherapee 不同，Darktable 可以将其部分图像处理流水线卸载到 GPU。AMD 很可能希望这款应用程序能够流行起来，并展示其 iGPU 的强大性能。借助 Darktable，Trinity 的北桥可以根据图像处理流水线的需求，同时处理来自 CPU 和 iGPU 的混合流量。IO 到内存的流量也不再只是舍入误差，这一点值得注意，因为“洋葱”流量就是通过这种方式计算的。其他 IO 流量（例如 SSD 读取）也可以在 XBAR 上进行统计，但这在本次工作负载中应该微不足道。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHV4ib4XFtwRcWh7EHe7Gu4o22hIQ4Gc23TWTjDeibhXPfyas980UJBlGA/640?wx_fmt=png&from=appmsg)

  

最后的话

  



=============

在 Trinity 时代，尽管 AMD 在 CPU 领域落后于英特尔，但强大的 iGPU 显然是 AMD 利用收购 ATI 的优势，开拓市场的绝佳途径。然而，AMD 的互连技术并不适合集成 GPU。“洋葱”和“大蒜”连接是一种折衷方案，旨在规避北桥的限制。使用这些连接，Trinity 无法获得 iGPU 应有的全部优势。零拷贝行为是可行的，而且应该比使用当代独立 GPU 的配置效果更好。但是，CPU 和 GPU 在访问对方的内存空间时，都会面临内存性能下降的问题。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZj1Ar7bDcEsYElwibZPNXHib8NPm1CZfngSraPfcS9iatibZ3OceVABAbEGReOofgalRQuh5oK4Og1w/640?wx_fmt=png&from=appmsg)

令 AMD 感到尴尬的是，英特尔的 Sandy Bridge 和 Ivy Bridge 拥有集成度更高的 iGPU 配置。英特尔的 iGPU 与 CPU 核心和三级缓存一起位于环形总线上。这自然使其成为三级缓存的客户端，并在那时统一了 CPU 和 GPU 的内存访问路径。几年后，AMD 才创建了自己的灵活互连方案，使 CPU 和 GPU 能够使用统一、一致的内存路径，而无需做出任何妥协。对 AMD 来说幸运的是，英特尔没有大型 iGPU 可以与 Ivy Bridge 搭配使用。

Trinity 的互连方式可能有些笨拙，但在图形工作负载下却毫不逊色。iGPU 可以轻松地通过“Garlic”链路获取带宽，并且不会影响 CPU 端的内存延迟。由于 GPU 端的 512 KB 只读二级纹理缓存相对较小，而 CPU 端没有三级缓存，Trinity 往往会产生大量的 DRAM 流量。像《最终幻想 14：苍穹之禁城》基准测试这样高带宽的工作负载会严重依赖芯片的 DDR3-1866 配置。但即使在这种工作负载下，也能节省一些带宽。与现代设计相比，Trinity 的交叉开关和独立的相干/非相干 iGPU 链路可能缺乏优雅和精密，但这足以让 AMD 在 2010 年代初开始推出强大的 iGPU。

chipsandcheese.com