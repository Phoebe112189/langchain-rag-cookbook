---
eid: c72ba51c1739
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOYqYiaWOpphrGrVPAicJhzx84QcHL6Wp0HnKwXDOOichWxTXcDF99kC41A/0?wx_fmt=jpeg)

深入探究 Apple 的 Darwin OS 和 XNU 内核
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

深入研究 Apple 的 Darwin OS 和 XNU 内核架构，追溯其从 Mach 和 BSD 根源到为 macOS、iOS 和 Apple Silicon 提供支持的演变。这篇文章探讨了混合内核的设计、它对新硬件和安全范式的适应性，以及为什么 XNU 仍然是 Apple 平台独特的弹性和可扩展基础。

这篇文章是我在阅读了 Thomas Claburn 在 Exclaves 上发表的这篇文章后，花了数周时间研究 XNU 的结果，稍后会详细介绍。我尽力将所有信息浓缩成一篇博客文章。我还试图保持各部分独立，以便您可以使用目录跳过，但这确实需要在某些地方重复，所以提前感谢您的耐心。虽然我对这个主题的理解很有信心，但在处理如此密集的内容时，一些错误是不可避免的，如果您发现任何错误，请假设它们是我的，请联系我，以便我纠正，也可以通过电子邮件或 mastodon 告诉我您的想法。提前谢谢，让我们开始吧！

介绍

Apple 的 Darwin 操作系统是类似 Unix 的核心，支撑着 macOS、iOS 和 Apple 所有现代操作系统平台。它的核心是 XNU 内核——一个幽默的缩写，代表“X 不是 Unix”。 XNU 是一个独特的混合内核，它将 Mach 微内核与 BSD Unix 的组件结合在一起。这种设计继承了 Mach 的丰富遗产（源自 1980 年代的微内核研究）以及 BSD 的强大稳定性和 POSIX 兼容性。其结果是内核架构通过将微内核消息传递技术与单片 Unix 内核结构相结合来平衡模块化和性能。我们将按时间顺序探索 Darwin 和 XNU 的演变——从 Mach 和 BSD 的起源到 Apple Silicon 上的 macOS 和 iPhone 上的 iOS 中的现代内核功能。接下来，我们将深入研究架构里程碑，分析 XNU 的内部设计（Mach-BSD 交互、IPC、调度、内存管理、虚拟化），并研究内核和关键用户空间组件如何随着时间的推移适应新设备和要求。

Darwin 和 XNU 开发历史

Mach 微内核起源 (1985–1996)

Darwin 的故事始于 Mach，这是卡内基梅隆大学 (1985) 的一个项目，由 Richard Rashid 和 Avie Tevanian 领导。Mach 被设想为下一代微内核，以应对 UNIX 内核日益复杂的问题。Mach 不提供单个大型内核二进制文件，而是仅提供基本的低级功能 - 内存管理（虚拟内存、地址空间）、CPU 调度（线程和任务）和进程间通信（通过消息传递进行 IPC）。更高级别的服务（文件系统、网络、设备驱动程序等）旨在作为 Mach 上的用户空间服务器运行。这种分离有望提高可靠性（崩溃的驱动程序不会导致整个系统崩溃）和灵活性（多个操作系统角色可以同时运行）。事实上，Mach 的设计允许在一个微内核上运行多个“角色” - 例如 UNIX 和另一个操作系统，这一概念类似于现代虚拟化。

到 1990 年，Mach 已发展到 Mach 2.5，这是一个微内核，但仍将一些 BSD 内核代码与内核空间共置以提高性能。真正的微内核版本 Mach 3.0 于 1991-1994 年问世。Mach 的虚拟内存 (VM) 系统影响深远，超出了该项目的范围 - 它被 4.4BSD 和后来的 FreeBSD 用作内存管理子系统。重要的是，Mach 引入了任务（封装地址空间和资源，大致相当于进程）和线程（CPU 执行单元）的概念作为一级内核对象。它还实现了一个高效的 VM，具有写时复制和内存对象抽象，以及使用 Mach 端口的基于消息的 IPC 机制。

与 Mach 的发展同步，NeXT Computer（由史蒂夫·乔布斯于 1985 年创立）需要为其工作站提供现代操作系统。 NeXT 很早就采用了 Mach：1989 年发布的 NeXTSTEP 是基于 Mach 2.5 内核构建的，并在其上层添加了 4.3BSD Unix 子系统。至关重要的是，NeXTSTEP 的内核（后来命名为 XNU）并不是一个带有用户空间服务器的纯微内核系统；相反，它采用了 Mach，并将 BSD 代码集成到内核地址空间中以提高速度。换句话说，NeXT 使用了 Mach 的抽象（任务、线程、IPC、VM），并在 Mach 基元之上以内核模式运行 BSD 内核。这种混合方法牺牲了 Mach 的一些极端模块化，以提升性能：它避免了当时困扰全微内核系统的繁重上下文切换和消息传递开销。NeXTSTEP 的内核还包括一个名为 DriverKit（用 Objective-C 编写）的面向对象驱动程序框架，用于将设备驱动程序开发为对象，这反映了 NeXT 对高级语言的偏好。

到 20 世纪 90 年代中期，Apple 最初的 Mac OS（经典 Mac OS）已经过时，缺乏现代操作系统功能，例如适当的多任务处理和内存保护。1996 年，Apple 寻求一个现有的操作系统作为其未来的基础。该公司于 1996 年 12 月收购了 NeXT，并选择 NeXTSTEP 作为新 Mac OS X 的核心。通过这次收购，NeXT 的 Mach/BSD 混合内核来到了 Apple，并带来了 Avie Tevanian（Mach 合著者）作为 Apple 软件副总裁的工程领导。Apple 将新操作系统项目命名为 Rhapsody，后来成为 Mac OS X。

Rhapsody 到 Mac OS X：集成 Mach 3.0 和 BSD（1997-2005）

收购 NeXT 后，Apple 着手将 NeXTSTEP 内核与 Mac 所需的附加功能和硬件支持合并。内核进一步更新，采用了更新的 Mach 和 BSD 技术。值得注意的是，Apple 将 OSFMK 7.3（开放软件基金会的 Mach 3.0 内核）的代码整合到 XNU 中。这意味着 XNU 的 Mach 部分现在源自 Mach 3.0 真正的微内核谱系（包括犹他大学 Mach 4 研究的贡献）。在 BSD 方面，NeXTSTEP 内核的 4.3BSD 子系统升级为 4.4BSD 和 FreeBSD 代码。这带来了更现代的 BSD 实现，具有改进的网络和强大的文件系统基础设施等功能。通过结合 Mach 3.0 和 FreeBSD 元素，Apple 将 XNU 塑造成一个强大的混合体：Mach 提供低级内核架构和抽象，而 BSD 提供 Unix API 和服务。

Apple 还用名为 I/O Kit 的新驱动程序框架取代了 NeXT 的旧 DriverKit，该框架用 C++ 的一个子集编写而成。I/O Kit 在内核中引入了一个面向对象的设备驱动程序模型，以强大的方式支持动态设备匹配和热插拔等功能。选择 C++（减去异常和多重继承，使用嵌入式 C++ 子集）作为 I/O Kit 可能会提高性能并避免内核中 Objective-C 的运行时开销。到 20 世纪 90 年代末，XNU 由三个核心部分组成：Mach 微内核层（现在基于 OSFMK 7.3）、BSD 层（主要源自 FreeBSD）和驱动程序的 I/O Kit。

Apple 于 1999 年发布了 Mac OS X 的首批开发者预览版，并于 2000 年发布了开源 Darwin 1.0，向开发者展示了 XNU 内核和基本的 Unix 用户空间。商业首发版 Mac OS X 10.0 (Cheetah) 于 2001 年初问世 (Darwin 1.3.1)。虽然初始版本的性能较差，但它们巩固了架构范式。早期的关键里程碑包括：

*   Mac OS X 10.1 (Puma，2001) – 提高了线程性能并添加了缺失的 Unix 功能。10.1 中的 Darwin 1.4.1 引入了更快的线程管理和实时线程支持。
    
*   Mac OS X 10.2（Jaguar，2002 年）——Darwin 6.0 带来了 BSD 层与 FreeBSD 4.4/5 的同步性，以及大量新功能：IPv6 和 IPSec 网络、用于发现的新 mDNSResponder 服务（Bonjour/Rendezvous）以及 HFS+ 文件系统中的日志记录。它还升级了工具链（GCC3）并添加了现代 Unix 实用程序。
    
*   Mac OS X 10.3（Panther，2003 年）——Darwin 7.0/7.1 集成了 FreeBSD 5 内核改进。这带来了细粒度内核锁定（摆脱了早期的巨锁模型），以更好地利用多处理器。Panther 的内核还引入了集成的 BFS（基本防火墙）和其他性能调整，如改进的 VM 和 I/O。
    
      
    

在这些版本中，XNU 仍然是 32 位内核（在 10.4 中引入了有限的 64 位用户进程支持以执行特定任务）。 Apple 在早期一直支持 PowerPC（Mac 的首选 CPU 架构），同时在源代码中悄悄保留了 Intel x86 兼容性（继承自 NeXTSTEP 的 x86 支持），为未来的过渡做准备。

Mac OS X 10.4（Tiger，2005）带来了重大的架构变化。这是 Apple 宣布 OS X 获得 UNIX 03 认证的第一个版本，这意味着该系统符合单一 UNIX 规范，可以合法使用 UNIX 名称。Darwin 8（Tiger 的核心）凭借 XNU 中集成的强大 BSD 层获得了此 UNIX 认证。Tiger 还引入了新的内核功能，如 kqueue/kevent（来自 FreeBSD，用于可扩展事件处理），并通过保持 XNU 跨平台为 Intel Mac 奠定了基础。Apple 随后于 2005 年宣布 Mac 将改用 Intel x86 处理器。XNU 的 Mach 基础使这种平台适应性变得更容易，因为 Mach 在可移植性层后面抽象了许多低级硬件细节。 2006 年初，Apple 发布了适用于 Intel 的 Mac OS X 10.4.4，演示了在 x86\_32 上运行的 XNU，其中大部分代码与 PowerPC 版本共享。

过渡到 64 位、多核和 iPhone OS（2005-2010 年）

到 2000 年代中期，计算已转向多核 64 位架构，Apple 的操作系统也必须随之发展。基于 Darwin 9 的 Mac OS X 10.5 Leopard（2007 年）是 XNU 的一个里程碑版本。它引入了广泛的 64 位支持：虽然早期版本可以以有限形式运行 64 位用户应用程序，但 Leopard 的内核本身可以在适当的硬件（x86-64）上以 64 位模式运行并支持 64 位驱动程序。Leopard 还放弃了对 PowerPC G3 等旧架构的官方支持，并引入了更强大的安全性和性能功能：地址空间布局随机化 (ASLR) 以阻止漏洞利用、用于限制进程的高级沙盒设施以及 Solaris 的 DTrace 检测框架用于低级跟踪。值得注意的是，Leopard 是最后一个完全支持 PowerPC 的 Mac OS X 版本——当时 Apple 正在将其整个产品线转向 Intel。

2007 年，Apple 还推出了 iPhone，其“iPhone OS”（后来命名为 iOS）也是基于 Darwin 构建的。第一个 iPhone OS 基于 Darwin 9（与 Leopard 核心相同）。这展示了 XNU 的多功能性：在同一个内核版本中，Apple 可以针对高端 PowerPC 和 x86 服务器、消费级 Intel 笔记本电脑以及资源受限的 ARM 移动设备。内核获得了对 ARM 架构的支持，并针对移动设备进行了量身定制的修改。例如，由于早期的 iPhone 内存非常有限且没有交换，因此内核的内存管理必须纳入积极的内存压力处理。Apple 在 iPhone OS 中引入了 Jetsam 机制，该机制可监控低内存情况并终止后台应用程序以释放内存（因为传统的磁盘交换在闪存上不可行）。 iPhone OS 还根据设计将所有第三方应用程序运行在沙盒中，并要求对二进制文件进行严格的代码签名 - XNU 的 Mach 和 BSD 层（Mach 的任务端口和内核中的代码签名实施，借助 amfid 等用户空间守护进程进行签名验证）提供了安全措施。

Mac OS X 10.6 Snow Leopard（2009）标志着 XNU 在 64 位 Intel 上的成熟。Snow Leopard（Darwin 10）完全停止了对 PowerPC 的支持，使 XNU 成为双架构内核（Intel Mac 的 x86\_64 和 i386）。它也是第一个在功能强大的 Mac 上附带可选的完全 64 位内核的 Mac（大多数默认为 32 位内核和 64 位用户空间，Xserve 除外）。Snow Leopard 带来了重大的并发性进步：引入 Grand Central Dispatch（libdispatch）用于用户空间任务并行化和内核对调度队列的支持。虽然 libdispatch 是一个用户空间库，但它与内核紧密协作，内核为调度队列提供底层线程池和调度。另一个新增功能是用于 GPU 计算的 OpenCL，同样需要用户框架和内核驱动程序之间的紧密集成。Snow Leopard 对英特尔和多核优化的精简关注使 XNU 更加高效。

在移动方面，iPhone OS 3（2009 年）和 iOS 4（2010 年）（2010 年更名为“iOS”）随之发展，增加了对 Apple A4/A5 ARM 芯片的支持和多任务处理等功能。XNU 的调度程序在 iOS 4 中进行了调整，以处理具有不同优先级带（前台、后台等）的后台应用程序概念，并支持出现的多核 ARM SoC（例如，2011 年的 Apple A5 是双核）。iOS 和 macOS 内核基本保持统一，使用条件代码来处理平台差异。从 OS X 10.7 Lion（2011 年）开始，XNU 完全放弃了对 32 位 Intel 内核的支持 - 它要求 Mac 配备 64 位 CPU，这反映了行业超越 32 位的趋势。Lion（Darwin 11）还改进了沙盒，并增加了对 Obj-C 中自动引用计数 (ARC) 等新功能的全面支持（编译器和运行时更改反映在系统中）。

现代 macOS 和 iOS 的演变（2011-2020）

从 2011 年起，Apple 的操作系统版本每年发布一次，Darwin 继续获得渐进但显著的增强，以支持新硬件和功能：

*   OS X 10.8 Mountain Lion（2012）和 10.9 Mavericks（2013）（Darwin 12 和 13）在内核中引入了电源和内存优化。Mavericks 添加了压缩内存，这是一项内核功能，其中非活动页面被压缩在 RAM 中以避免交换到磁盘。这与 iOS 应对低 RAM 的技术一致，并且它通过提高内存压力下的响应能力使 Mac 受益。Mavericks 还实现了计时器合并，其中内核将唤醒从空闲状态对齐以降低 CPU 功耗。这些变化表明内核如何适应能效需求，受到移动设计理念的影响。此外，大约在这个时候，Apple 推出了 App Nap，并增加了线程的服务质量 (QoS) 类的使用，这需要内核调度感知来根据 QoS 提示（例如，后台任务与用户启动的任务）限制或确定线程的优先级。XNU 的调度程序不断发展，以支持这些多优先级带和节能调度。
    
*   OS X 10.10 Yosemite (2014) 和 10.11 El Capitan (2015)（Darwin 14 和 15）延续了这一趋势。El Capitan 中一个重要的安全附加功能是系统完整性保护 (SIP)。SIP（也称为“无根”）由内核的安全框架强制执行，甚至可以防止根用户进程篡改关键系统文件和进程。SIP 通过 BSD 层的强制访问控制 (MAC) 框架实现，通过将更多信任转移到内核而不是用户空间来强化操作系统。对于 iOS（2015 年的 iOS 9），应用了类似的“无根”概念。Darwin 15 还见证了 Apple 进一步统一 OS X 和 iOS 的代码库，因为他们推出了 watchOS 和 tvOS（两者也都基于 Darwin）——XNU 必须适应在小型 Apple Watch 硬件（S1 芯片）上运行，直到功能强大的 Mac Pro，并具有可扩展的调度、内存和 I/O 功能。到目前为止，XNU 支持 ARM64（64 位 ARMv8，2013 年首次用于 iPhone 5s），并将在 iOS 11（2017 年）之前放弃对 iOS 的 32 位 ARM 支持。
    
*   macOS 10.12 Sierra（2016 年）、10.13 High Sierra（2017 年）、10.14 Mojave（2018 年）（Darwin 16-18）带来了文件系统的演变和进一步的安全性。High Sierra 引入了 APFS（Apple 文件系统）作为新的默认文件系统，取代了 HFS+。 APFS 需要内核支持快照、克隆和容器级别的加密。XNU 的 VFS 层（在 BSD 组件中）进行了扩展，以适应 APFS 的高级功能和性能特征。在此期间，kext（内核扩展）安全性得到了加强——macOS High Sierra 需要用户批准才能加载第三方 kext，macOS Mojave 引入了更严格的代码签名检查和强化的用户空间进程运行时，这也影响了内核如何验证和允许某些操作。另一个适应性是图形和外部设备支持，High Sierra 通过 Thunderbolt 提供的 eGPU 支持需要改进 I/O Kit 中的热插拔处理和外部 PCIe 设备的调度。
    
*   macOS 10.15 Catalina (2019)（Darwin 19）是 XNU 现代化的重要一步。Catalina 是第一个弃用大多数 32 位代码的版本（只有 64 位应用程序，而且内核多年来一直是 64 位的）。更值得注意的是，Apple 为设备驱动程序引入了一种新方法：DriverKit，它重新使用了 NeXT 旧驱动程序框架的名称，但采用了新的设计。现代 macOS 中的 DriverKit 允许许多驱动程序在内核之外作为驱动程序扩展 (dexts) 在用户空间中运行。这是第三方代码向微内核理念的转变——通过将驱动程序（USB、网络等）移至用户空间进程，Apple 提高了系统稳定性和安全性（如果有缺陷的驱动程序在内核之外，它就不会导致内核崩溃）。XNU 经过调整以促进这一点：内核为用户空间驱动程序提供对硬件的受控访问（通过 IPC 和共享内存），而不是将其代码加载为 kext。同时，Catalina 将操作系统文件系统拆分为只读系统卷，增强了内核的 SIP 保护（内核现在将系统文件在运行时视为不可变的）。这些变化表明，即使在诞生几十年后，XNU 的架构也可以在有利的情况下融入更多的用户空间职责，并利用 Mach IPC 机制安全地做到这一点。
    
      
    

Apple Silicon 时代（2020 年至今）

2020 年，Apple 进行了另一项重大转型：将 Mac 产品线从英特尔 CPU 转移到 Apple 定制的 ARM64 SoC（Apple Silicon 芯片，从 M1 开始）。由于 iOS，Darwin 长期以来一直支持 ARM，但在 ARM64 上运行 macOS 带来了新的挑战和机遇。macOS 11 Big Sur（2020 年）对应于 Darwin 20，是 Apple Silicon Mac 的第一个版本。XNU 已经是跨平台的，但现在它必须支持异构 big.LITTLE CPU 架构：Apple Silicon 芯片结合了高性能内核和节能内核。调度程序经过增强，具有异构感知能力，确保高优先级和重度线程在性能内核上运行，而后台和低 QoS 线程可以在效率内核上调度以节省电量。 Apple 可能利用线程 QoS 类（在早期的 macOS/iOS 中引入）将线程映射到适当的核心类型——这是 Mach 调度概念向非对称多处理新领域的扩展。

Apple Silicon 的另一个方面是统一内存架构（CPU/GPU 之间的共享内存）。虽然内核的内存管理器在很大程度上被框架抽象化，但它与 GPU 驱动程序（现在是 Apple 自己的，通过 I/O Kit 集成）配合使用，以管理缓冲区共享，而无需昂贵的复制。Mach VM 抽象非常适合这里——内存对象可以在用户空间和 GPU 之间共享，VM 重新映射而不是复制。此外，Apple Silicon 还带来了指针认证 (PAC) 和内存标记扩展 (MTE) 等硬件功能以确保安全性。XNU 的 ARM64 后端必须支持 PAC（它通过在异常帧和系统指针中使用 PAC 密钥来缓解 ROP1 攻击来实现）和可能的 MTE 来检测内存错误——这些是内核中针对架构的深度增强功能，可提高新硬件的安全性。

在虚拟化方面，Apple Silicon 促使人们重新评估虚拟化策略。在 Intel Mac 上，XNU 长期以来一直通过 Hypervisor 框架（在 macOS 10.10 Yosemite 中引入）支持虚拟化，该框架允许用户空间程序使用硬件 VT-x 支持运行虚拟机。借助 Apple Silicon，macOS 11 引入了一个新的虚拟化框架，该框架建立在 ARM64 的内核虚拟机管理程序之上（利用了 ARM VMM 功能）。值得注意的是，虽然开源 XNU 代码不包含 Apple Silicon 虚拟机管理程序，但如果在适当的 Apple 芯片上运行，则附带的内核会初始化虚拟机管理程序支持。这允许 M1/M2 上的 macOS 完全从用户空间控制器运行轻量级虚拟机（用于 Linux、macOS 客户机等），类似于 Linux KVM。在 iOS 设备上，Apple 一直禁用或限制虚拟机管理程序（没有公共 API），但硬件功能出现在 A14 芯片上。爱好者很快发现，在越狱的 A14 设备上，可以启用虚拟机管理程序来运行 Linux VM2。

除了 CPU 和虚拟化之外，Apple Silicon Mac 还运行许多与 iOS 相同的守护程序和服务，这表明系统架构正在趋同。XNU 内核现在为从服务器（macOS）、个人电脑、手机、手表、电视，甚至 bridgeOS（在 Apple T2/M1 辅助处理器上运行用于设备管理的 Darwin 变体）等所有设备提供支持。Darwin 的灵活性和可扩展性源于 Mach 基础：它在平台层抽象了硬件细节，因此添加新的 CPU 架构（PowerPC → x86 → ARM64）或缩小到有限的硬件在很大程度上需要实现 Mach 低级接口（如 MMU 的 pmap、线程上下文切换等）并保持高级内核逻辑不变。这种设计在 Apple 的转型中获得了回报。

  

总而言之，二十多年来，XNU 经历了重大变革，同时保留了其核心身份。表 1 重点介绍了 Darwin/XNU 里程碑和架构变化的时间表：

年份

发布 (Darwin 版本)

关键内核开发

1989

NeXTSTEP 1.0 (Mach 2.5 + 4.3BSD)

NeXT 的 XNU 内核混合体推出：Mach 微内核与内核空间中的 BSD 一起提高性能。驱动程序通过 Obj-C DriverKit。

1996

NeXT 被 Apple 收购

Rhapsody OS 开发开始，基于 OpenStep。Mach 2.5 + 4.3BSD XNU 将使用 Mach 3 和 FreeBSD 进行升级。

1999

Mac OS X Server 1.0 (Darwin 0.x)

随着 Apple 将 OSFMK Mach 3.0 (OSF/1) 和 FreeBSD 集成到 XNU，第一个 Darwin 版本 (0.1–0.3) 发布。

2001

Mac OS X 10.0 (Darwin 1.3)

Darwin 1.x：Core OS X 推出，带有混合内核、BSD 用户空间和 Cocoa API。Mach/BSD 集成的早期性能调整。

2003

Mac OS X 10.3 (Darwin 7)

XNU 与 FreeBSD 5 同步，带来 SMP 可扩展性（细粒度锁定）。

2005

Mac OS X 10.4 (Darwin 8) 

UNIX 03 认证内核。已准备好支持 Intel x86（利用 Mach 可移植性层）。

2006

基于 Intel 的 Mac OS X（Darwin 8.x）

 Apple 将 Mac 过渡到 x86。XNU 支持通用二进制驱动程序和 Rosetta 转换（x86 上 PowerPC 的用户空间模拟）。

2007

Mac OS X 10.5 (Darwin 9) 

内核支持 64 位（在 x86\_64 上）；最后支持 PowerPC。安全性：引入 NX 支持、ASLR、代码签名、沙盒。iPhone OS 1 (Darwin 9) 在 ARM 上发布，XNU 扩展到移动设备（无交换，沙盒始终打开）。

2009

Mac OS X 10.6 (Darwin 10)

仅限 Intel（放弃 PowerPC）。在功能强大的 Mac 上完全支持 64 位内核；Grand Central Dispatch（内核任务队列）；OpenCL 支持。iPhone OS -> iOS 3 (Darwin 10) 增加了改进的电源管理。

2011

Mac OS X 10.7 (Darwin 11)

放弃对 Mac 的 32 位内核支持；需要 x86\_64。扩展沙盒、FileVault 2 加密（内核加密）。iOS 5 带来双核调度。

2013

OS X 10.9 (Darwin 13) 

电源优化：压缩内存、内核中的定时器合并。通过引入 QoS 改进了多核调度。

2015

OS X 10.11 (Darwin 15) 

系统完整性保护（内核强制安全性）。增强的 AMFI（Apple Mobile File Integrity）用于内核和用户助手（amfid）中的代码签名。iOS 9 / watchOS（Darwin 15）在新的设备类别上首次亮相，内核在 Apple Watch（ARM Cortex-A7）上运行。

2017

macOS 10.13 (Darwin 17)

Mac 上新的 APFS 文件系统默认设置（iOS 10 中已有）。内核更改以进行克隆和快照。Kext 加载需要用户批准。iOS 11 放弃 32 位 ARM，完全 64 位内核。

2019

macOS 10.15 (Darwin 19)

旧版 I/O Kit 模型转变：为用户空间驱动程序引入了 DriverKit。系统扩展将网络和端点安全功能模块化，脱离了内核。macOS 拆分系统卷（只读），以加强内核对操作系统文件的保护。

2020

macOS 11.0 (Darwin 20) 

Apple Silicon 支持 - ARM64 Mac (M1) 上的 XNU。内核适应异构内核，统一内存。Rosetta 2 转换层（用户空间 JIT，内核强制对转换后的代码进行内存保护）。iOS 14 - 为开发人员提供新的虚拟化功能（例如，在 iPadOS 上运行轻量级 VM）。

2022

macOS 13 (Darwin 22)

 继续改进 Apple Silicon（例如，M1 Max 上的高功率模式，内核调度调整）。 iOS 16 – XNU 增加了对虚拟化 iOS/macOS 客户机的支持（用于 Xcode 模拟器和开发者模式功能）。

2024

macOS 14 (Darwin 23) 

持续改进（内存标记支持和针对 M2/M3 芯片的微调）。Darwin 仍然是 visionOS（Apple Vision Pro AR 耳机）的通用核心。

  

该时间线展示了 XNU 的 Mach/BSD 核心如何成为 Apple 可以逐步增强的稳定基础：添加 64 位支持、拥抱多核、加强安全性以及移植到新架构，同时保持向后兼容性。接下来，我们将深入研究 XNU 的内部架构 - 使所有这些成为可能的混合内核设计。

![MacOS-Architecture.png](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLlOfApKGnus0icyJpyUVgYOqKbjmu6icNX8IyBj2kibfGnAQdFSYys9roIp5EhYIKY9eJR7a1HXW4Pg/640?wx_fmt=other&from=appmsg)

文件：Mac OS X 架构图.svg。（2024 年 12 月 29 日）。Wikimedia Commons。2025 年 4 月 3 日 22:59 检索自 https://commons.wikimedia.org。

  

结论

Darwin 和 XNU 提供了一个引人入胜的案例研究，该操作系统既不是完全微内核也不是单片，而是一种明智的组合。它的演变说明了操作系统设计中的权衡：性能与模块化、通用性与专业化。XNU 的基于 Mach 的内核曾被认为是性能负担，但事实证明它能够适应新的架构并实现系统范围的功能（例如 Apple Silicon 上的无缝多操作系统集成或细粒度沙盒）。同时，BSD 层确保开发人员和应用程序拥有丰富的、符合 POSIX 标准的环境，以及所有预期的 UNIX 工具和 API，从而大大简化了平台的采用和软件可移植性。

在现代时代，随着硬件趋势转向专用处理器和更高的并行性，XNU 继续采用新技术（例如，调度队列、QoS 调度以及通过驱动程序直接支持机器学习加速器），同时保持稳健性。 Darwin OS 通过开源版本还为研究人员提供了一个了解商业级混合内核的窗口（尽管不是很好的窗口），激发了操作系统架构方面的努力，将经典微内核辩论的两个阵营的思想融合在一起。

因此，Apple 的 Darwin 已从小众的 NeXTSTEP OS 发展成为数百万台设备的核心，同时追溯到 Mach 和 BSD 的连续性。 每次重大转变——无论是新的 CPU 架构（PowerPC→Intel→ARM）、新的设备类别还是新的安全范例——XNU 都以架构答案来应对：扩展（而不是重写）内核，在需要时紧密集成组件，并在可能的情况下通过 Mach IPC 进行隔离。 Darwin 内核的这种平衡演变展示了成功的长期操作系统设计，这种设计在数十年的操作系统研究的基础上仍然处于商业操作系统的前沿。

Tanuj Ravi Rao