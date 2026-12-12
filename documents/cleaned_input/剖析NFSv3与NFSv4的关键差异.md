---
eid: f4fdf3ee213b2da08461e8512152507dabc93753
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
剖析NFSv3与NFSv4的关键差异
==================


几十年来，NFS一直作为首选的网络集群文件系统。对于使用Unix/Linux系统的用户来说，尤其是当他们需要在大规模存储文件并允许多台主机访问相同数据时，NFS已经融入他们的日常操作一部分。

NFSv3规范自1995年发布以来，几乎所有人都一直在使用这个版本。其大文件存储能力、易配置性和高效性使得NFSv3在过去的几十年中成为了主导版本。

**为什么选择NFSv4？**
===============

然而，NFSv4的出现为何逐渐吸引了人们的注意？

这并不仅仅是一种认知上的转变。虽然“更新”通常被视为“更好”，但NFSv4与NFSv3之间在功能和性能上确实存在一些微妙的差异。尽管我接触到的许多客户在可以选择NFSv3或NFSv4的情况下，往往看不出两者之间的明显区别，但在某些特定场景，特别是云部署中，NFSv4的某些特性可能会使它成为更理想的选择。

本文旨在深入剖析NFSv3与NFSv4之间的关键差异。将重点介绍安全性提升、网络行为的变化以及Locks模型的更新。特别需要指出的是，理解NFSv4.1中的Locks和Leases机制至关重要。对于在NFSv4上运行关键应用程序（如Oracle数据库）的用户来说，为了避免可能的数据库崩溃，可能需要调整他们的管理策略。

**NFSv4的版本**
============

当有人提到“NFSv4”时，通常指的是NFSv4.1。这个版本几乎可以肯定是你将会使用的版本。

NFSv4的首个版本是4.0，尽管它运行得相当不错，但NFSv4协议的设计初衷是为了实现可扩展性和不断发展。如今，你所看到的主要版本是NFSv4.1。在大多数情况下，你无需过多关注NFSv4.0中的改进。它在性能和韧性方面比NFSv4.0表现得更出色。

在本文中，当我提及NFSv4时，你可以假设我是在说NFSv4.1。这是目前最广泛采用和受支持的版本。（NFSv4.2的主要区别在于增加了对带标签的NFS的支持，这是一项大多数客户尚未实现的安全功能。）

**NFSv4的特性**
============

关于NFSv4规范最令人困惑的一点是其可选特性的存在。相比之下，NFSv3规范则相当严格。一个特定的客户端或服务器要么支持NFSv3，要么就不支持。然而，NFSv4规范中却充满了可选特性。

在ONTAP中，大多数这些可选的NFSv4特性默认是禁用的，因为它们并不常被系统管理员使用。你可能无需过多关注它们，但市场上确实存在一些应用程序，它们特别需要某些特性才能获得最佳性能。如果你使用了这类应用程序，相关文档中应该有一个涵盖NFS的部分，其中会解释你的存储系统需要什么，以及应该启用哪些选项。

如果你计划启用其中一个选项（delegations是最常用的可选特性），请务必先进行测试，以确保你的操作系统NFS客户端完全支持该选项，并且与你所使用的应用程序兼容。一些高级特性可能具有革命性的意义，但前提条件是操作系统和应用程序必须能够利用这些特性。

最后需要强调的是，你在实际使用中很少会遇到问题。对于大多数用户来说，NFSv4就是NFSv4，它只是一个可以正常工作的版本。

**异常情况＃1**
----------

_NFSv4.1引入了一个名为并行NFS（pNFS）的特性，这一特性对众多客户而言具有相当的吸引力。pNFS通过分离元数据路径与数据路径，简化了管理过程，并在大规模环境中显著提升了性能。_

_举例来说，假设你拥有一个包含20个节点的集群。通过启用pNFS功能，你可以在所有20个节点上配置一个数据接口，并从集群中的一个IP地址挂载你的NFSv4.1文件系统。这个IP地址充当控制路径的角色。随后，操作系统将检索数据路径信息，并自动选择最佳的网络接口用于数据流量。因此，你可以将数据分散到整个20节点集群中，而操作系统则会智能地确定用于数据访问的正确IP地址和网络接口。值得一提的是，pNFS功能还得到了Oracle的直接NFS客户端的支持。_

_然而，值得注意的是，pNFS功能在默认情况下是关闭的。虽然NetApp长期支持pNFS，但在其发布时，部分操作系统存在一些错误。因此，我们不建议客户意外启用此功能，以免因操作系统错误而面临潜在风险。此外，pNFS还有可能在不通知客户的情况下静默地更改正在使用的网络路径以移动数据，这可能会给客户带来困扰。因此，将pNFS保持禁用状态更为安全，这样客户就能确切地知道他们的存储网络是否使用了这一功能。_

**从NFSv3“升级”到NFSv4**

不要将这一过程视为升级。实际上，NFSv4与NFSv3并非优劣之分，而是有所不同。你是否能从这些差异中获益，完全取决于你的应用程序。

以Locks功能为例。NFSv3提供了一些基本的Locks功能，但这实质上是一个基于信任的Locks机制。NFSv3的Locks并不会受到服务器的强制执行。换句话说，NFSv3的客户端可以选择忽略这些Locks。然而，在NFSv4中，包括ONTAP在内的服务器在识别和强制执行Locks时都必须严格遵守规定。

这为应用程序带来了新的机遇。例如，IBM WebSphere和Tibco都提供了一些需要Locks功能的可集群应用程序。这些供应商可以在应用程序级别编写逻辑，以跟踪和控制应用程序的哪些部分正在使用哪些文件，但这需要付出一定的努力。相比之下，NFSv4可以在存储系统本身上原生地执行这些任务。NFSv4服务器会跟踪打开和Locks文件的状态，这意味着你可以构建集群应用程序，其中个别文件可以被专门的进程独占Locks以供使用。当该进程完成文件处理后，它可以释放Locks，使其它进程能够获取Locks。这一切都由存储系统负责执行Locks操作。

尽管这是一个非常实用的功能，但你是否真的需要它呢？如果你的应用程序是一个Oracle数据库，主要功能是读取和写入各种大小的数据，那么情况可能会有所不同。Oracle数据库已经在内部自行管理Locks和文件访问同步。实际上，NetApp对实际的Oracle数据库进行了大量的性能测试，并未发现NFSv3和NFSv4之间存在任何显著的性能差异。这主要是因为Oracle并没有编写其软件来利用NFSv4的高级功能。

因此，在决定从NFSv3迁移到NFSv4之前，请务必仔细考虑你的应用程序是否真的需要NFSv4所提供的功能。

**通过防火墙的NFS**
=============

虽然选择NFS版本对运行的应用程序影响甚微，但它对网络基础设施的影响却十分显著。特别是，与NFSv3相比，NFSv4在跨防火墙运行时表现得更为顺畅。

使用NFSv4时，你只需关注一个单一的目标端口（2049），而且NFSv4客户端需要定期更新文件和文件系统的Leases。这种机制确保了TCP会话始终保持活跃状态。通常，你只需打开防火墙上的端口2049，NFSv4即可稳定工作。

相比之下，通常很难让NFSv3通过防火墙顺利运行。客户在尝试使其工作时可能会遇到NFSv3文件系统挂起长达30分钟或更久的问题。问题的根源在于，几乎所有防火墙都配置为丢弃不属于已知TCP会话的网络数据包。如果有大量的NFSv3文件系统，其中某个文件系统可能会进入静默期，导致TCP会话的活动性降低。如果防火墙上的TCP会话超时限制设置为15分钟，并且某个NFSv3文件系统在15分钟内保持静默状态，防火墙将使TCP会话失效并停止传输数据包。

更糟糕的是，防火墙可能会默默地丢弃这些数据包。

当防火墙拒绝数据包时，客户端会尝试建立新的会话，但这并不是防火墙的正常工作方式。它们会默默地丢弃这些数据包。通常，我们并不希望防火墙拒绝数据包，因为这可能会向攻击者透露目标的存在。默默地丢弃无效的数据包更安全，因为它不会泄露防火墙另一侧的任何信息。

由于NFSv3的静默数据包丢失，客户端会在不断尝试重新传输数据包的过程中陷入挂起状态。最终，它会放弃并尝试建立新的TCP会话。防火墙会注册新的TCP会话，流量将恢复，但在此期间，你的操作系统可能会停滞5、10、20分钟或更长时间。大多数防火墙无法配置以避免这种情况。你可以增加未活动TCP会话的允许超时时间，但必须设置具有固定秒数的超时。

有些客户编写了脚本，在NFSv3挂载点上重复执行“stat”命令，以确保网络中有足够的活动来防止防火墙关闭会话。这对于一次性任务而言可能可以接受，但不建议依赖它来处理任何关键任务，并且它的扩展性不强。

即使你可以增加NFSv3的超时时间，你仍然需要确定要打开哪些端口，并确保它们在防火墙上的配置正确。你有2049用于NFS，111用于端口映射，635用于mountd，4045用于NLM，4046用于NSM，4049用于rquota等等。

相比之下，NFSv4的工作效果更好，因为它只有一个目标端口，加上Leases续订的“心跳”可以保持TCP/IP会话的活动状态。

**NFS安全性**
==========

NFSv4本质上比NFSv3更安全。例如，NFSv4的安全性通常基于用户名，而非用户ID。这使得入侵者更难伪造凭据以获取对NFSv4服务器上数据的访问权限。与NFSv3不同，NFSv4允许你轻松知道哪些客户端正在使用它。对于NFSv3，你可能只知道某个客户端曾在过去的某个时刻挂载了一个文件系统，但无法确定他们现在是否仍在使用这些文件，或文件系统是否仍然挂载。

**NFS安全性\- Kerberos**
---------------------

NFSv4还提供了增强其安全性的方案，其中最主要的是Kerberos。有三个类型：

lkrb5：安全认证

lkrb5i：数据完整性

lkrb5p：隐私保护

简而言之，基本的krb5安全性提供了更好、更安全的NFS访问认证。它本质上不是加密，但使用加密过程来确保访问NFS资源的人是他们声称的人。这可以视为一个安全的登录过程，其中NFS客户端对NFS服务器进行身份验证。

如果选择使用krb5i，它会在NFS对话的有效负载中添加一个验证层。如果恶意中间人获取了对网络层的访问权并尝试修改传输中的数据，krb5i会检测并阻止这种行为。入侵者可能能够读取对话中的数据，但无法拦截和篡改数据。

如果你担心入侵者能够在传输中读取网络数据包，你可以全面使用krb5p。krb5p中的“p”代表隐私，它提供完整的加密。

在实际应用中，很少有管理员使用这些选项，其中一个简单的原因是：恶意入侵者有多大可能性能够获取对数据中心的访问权限并开始窃听网络上的IP数据包？如果有人能够做到这一点，他们可能能够获取到实际的数据库服务器登录凭据，然后以实际用户的身份自由访问数据。

随着对云计算的兴趣增加，一些客户要求所有在传输中的数据都进行加密，且绝不允许例外，并要求使用krb5p。他们不一定在所有NFS文件系统上使用它，但希望有这个选项。这也是NFSv4安全性优于NFSv3的一个例子。虽然NFSv3的某些部分可以进行krb5p加密，但并非所有功能都支持“kerberized”。然而，NFSv4可以实现100%的加密。

尽管NFSv4与krb5p的加密并未得到普遍应用，因为加密/解密工作会带来一定的开销。这会增加延迟，降低最大吞吐量。大多数数据库不会受到太大影响，以至于用户会注意到差异，但这取决于IO负载和延迟敏感性。对于活动非常频繁的数据库的用户来说，使用完全的krb5p加密可能会遇到明显的性能损失。这对操作系统和存储系统都需要大量的CPU工作。CPU周期并不是免费的。

**NFS安全性- 私有VLAN**
------------------

如果你真正担心网络流量在传输过程中被拦截和解码，我建议你查看所有可用选项。是的，你可以打开krb5p，但你还可以考虑将某些NFS流量隔离到专用交换机上。许多交换机支持私有VLAN，其中个别网络端口可以与存储系统通信，但所有其它端口到端口的流量都被阻止。由于逻辑网络上没有其它端口，外部入侵者将无法拦截网络流量。只有客户端和服务器。这个选项可以降低入侵者拦截流量的风险，同时不会带来性能开销。

**NFS安全性 - IPSec**
------------------

此外，你可能还想考虑使用IPSec。对于任何网络管理员来说，IPSec应该都不陌生，因为它已经成为操作系统的一部分多年。它的工作原理与你PC上的VPN客户端相似，只不过是由服务器操作系统和网络设备来使用。

以ONTAP为例，你可以在Linux操作系统上配置一个IPSec端点，同时在ONTAP上也配置一个IPSec端点。之后，所有IP流量都将通过该IPSec隧道进行通信。实际上，所使用的协议并不十分重要（尽管不建议在IPsec上使用krb5p，因为你不需要对已加密的流量进行二次加密）。在IPSec下的NFS性能应该与在krb5p下的性能相当，而在某些环境中，配置IPSec可能比配置krb5p更为简单。

注意：如果你需要保护NFS连接但NFSv4尚不是你的选择，你仍然可以使用IPsec与NFSv3。

**NFS安全性 - 应用层**
----------------

应用程序本身也可以加密数据。

例如，如果你是Oracle数据库的用户，那么请考虑在数据库层面进行加密。这样不仅可以加密传输中的数据，还有一个额外的好处——备份数据也会被加密。你所读到的许多数据泄露事件，往往是因为有人将未受保护的备份留在了不安全的地方。Oracle的透明数据加密（TDE）会对表空间本身进行加密，这意味着即使备份位置被泄露，攻击者也只能访问到加密后的数据。只要Oracle钱包数据（其中包含解密密钥）不被存储在备份中，那么备份数据仍然可以保持安全。

此外，TDE具有更好的可扩展性。因为加密/解密工作是在所有的数据库服务器上分布的，这意味着更多的CPU可以共享这项工作。与krb5p加密不同，TDE不会给存储系统本身带来任何额外的开销。

**NFSv4.1 Locks和Leases**

在我看来，这是本文中最关键的部分。如果你对此主题不够了解，那么你可能会意外地导致数据库崩溃。

NFSv3是无状态的。这实际上意味着NFS服务器（如ONTAP）不会追踪哪些文件系统已经被挂载、是由谁挂载的，或者哪些Locks实际上是有效的。ONTAP确实具备一些功能，可以记录挂载尝试，从而让你了解哪些客户端可能正在访问数据，并且可能还存在咨询性Locks，但这些信息并不能保证百分之百完整。这是因为追踪NFS客户端状态并不是NFSv3标准的一部分。

相比之下，NFSv4则是有状态的。NFSv4服务器会追踪哪些客户端正在使用哪些文件系统、哪些文件存在、哪些文件或文件的哪些区域被Locks等等。这意味着需要定期通信以保持NFSv4服务器的状态数据是最新的。

在NFS服务器中，最重要的两种状态是NFSv4 Locks和NFSv4 Leases，它们之间紧密相连。你需要了解它们各自是如何独立工作的，以及它们是如何相互关联的。

**Locks**
---------

在NFSv3中，Locks是咨询性的。一个NFS客户端仍然可以修改或删除一个“被Locks”的文件。一个NFSv3Locks不会自动过期，必须被移除。这造成了问题。例如，如果你有一个创建NFSv3 Locks的群集应用程序，并且其中一个节点失败了，你该怎么办？你可以编写在存活节点上的应用程序以删除Locks，但是你如何知道这是安全的？也许“失败”的节点正在运行，但是没有与集群的其余部分通信？

在NFSv4中，Locks有一个有限的持续时间。只要持有Locks的客户端继续与NFSv4服务器检查，就不允许其它客户端获取这些Locks。如果客户端未能与NFSv4进行检查，那么Locks最终将被服务器收回，其它客户端将能够请求并获取Locks。

现在我们必须添加一个层级 - Leases。NFSv4Locks与NFSv4 Leases相关联。

**Leases**
----------

当一个NFSv4客户端与NFSv4服务器建立连接时，它会获得一个Leases。如果客户端获取了一个Locks（有很多类型的Locks），那么该Locks就与Leases相关联。

这个Leases有一个定义的超时时间。默认情况下，ONTAP将超时值设置为30秒：

EcoSystems-A200-B::\*> NFSserver show -vserver jfsCloud4 -fields v4-lease-seconds

vserverv4-lease-seconds

\--------- ----------------

jfsCloud4 30

这意味着一个NFSv4客户端需要每30秒与NFSv4服务器进行一次检查以更新其Leases。

Leases会自动通过任何活动进行续订，因此如果客户端正在工作，就不需要执行其它操作。如果一个应用程序变得安静并且没有在进行真正的工作，它将需要执行一种保持活动状态的操作（称为SEQUENCE）。这基本上只是在说“我还在这里，请刷新我的Leases。”

**问题**：如果你失去网络连接31秒会发生什么？

NFSv3是无状态的。它不期望来自客户端的通信。NFSv4是有状态的，一旦Leases期限到期，Leases就会过期，Locks将被撤销，并且被Locks的文件将对其它客户端可用。

对于NFSv3，你可以移动网络线路，重新启动网络交换机，进行配置更改，并且可以相当确信不会发生任何不良情况。应用程序通常会耐心等待网络连接再次工作。许多应用程序会一直等待到时间结束，但是即使是像Oracle RAC这样的应用程序也允许默认情况下丢失存储连接200秒。我个人曾经关闭并重新安装了为各种应用程序提供NFSv3共享的NetApp存储系统，知道一切都会在我完成工作并将系统重新连接到网络时恢复正常。

对于NFSv4，你有30秒的时间（除非你在ONTAP中增加了该参数的值）来完成你的工作。如果超过这个时间，你的Leases将超时。通常这会导致应用程序崩溃。

**例子：使用NFSv4的Oracle数据库遇到网络故障**
------------------------------

如果你有一个Oracle数据库，并且经历了超过Leases超时的网络连接丢失（有时称为“网络分区”），那么你的数据库将崩溃。

以下是在发生这种情况时，Oracle警报日志中可能出现的示例情况：

2022-10-11T15:52:55.206231-04:00

Errors in file /orabin/diag/rdbms/ntap/NTAP/trace/NTAP\_ckpt\_25444.trc:

ORA-00202: control file: '/redo0/NTAP/ctrl/control01.ctl'

ORA-27072: File I/O error

Linux-x86\_64 Error: 5: Input/output error

Additional information: 4

Additional information: 1

Additional information: 4294967295

2022-10-11T15:52:59.842508-04:00

Errors in file /orabin/diag/rdbms/ntap/NTAP/trace/NTAP\_ckpt\_25444.trc:

ORA-00206: error in writing (block 3, # blocks 1) of control file

ORA-00202: control file: '/redo1/NTAP/ctrl/control02.ctl'

ORA-27061: waiting for async I/Os failed

如果查看系统日志，你可能会看到几个这样的错误：

Oct 11 15:52:55 jfs0 kernel: NFS: nfs4\_reclaim\_open\_state: Lock reclaim failed!

Oct 11 15:52:55 jfs0 kernel: NFS: nfs4\_reclaim\_open\_state: Lock reclaim failed!

Oct 11 15:52:55 jfs0 kernel: NFS: nfs4\_reclaim\_open\_state: Lock reclaim failed!

除了应用程序的卡顿，日志消息通常是问题的第一个迹象。通常，在网络中断期间，由于进程和操作系统本身被阻塞，尝试访问NFS文件系统时什么都看不到。

这些错误会在网络恢复正常后出现。在上面的示例中，一旦连接恢复，操作系统会尝试重新获取Locks，但为时已晚。Leases已经过期，Locks已被删除。这导致了一个错误，向上传播到Oracle层，并在警报日志中引发消息。根据数据库的版本和配置，你可能会看到这些模式的变化。

尽管有技术可以实现检测Locks丢失并重新获取文件句柄的软件，但目前我不知道有哪个供应商实际采取了这一做法。

总的来说，NFSv3对网络中断的容忍度较高，而NFSv4则更为敏感，并强制执行一个定义好的Leases期限。

现在，如果30秒的超时时间不可接受，特别是在管理一个动态变化的网络环境中，比如交换机重启或线路重新连接导致的偶发性网络中断，那么你可能会考虑延长Leases期限。但在做此决策之前，了解NFSv4 Grace期的原因是非常重要的。

**NFSv4的Grace期**
----------------

我之前提到过，NFSv3是无状态的，而NFSv4是有状态的。这种差异也影响了存储故障转移操作和网络中断的处理方式。

当一个NFSv3服务器重新启动时，它几乎可以立即恢复提供IO服务。因为它不维护有关客户端的任何状态信息。因此，ONTAP的接管操作通常是非常迅速的。当控制器准备好开始提供数据时，它会发送ARP到网络，通知拓扑的变化。客户端通常能够几乎立即检测到这一点，并重新开始数据传输。

然而，NFSv4在这种情况下会有一个短暂的停顿。无论是NetApp还是操作系统供应商，都无法避免这种情况——这是NFSv4工作方式的一部分。

还记得NFSv4服务器需要跟踪Leases、Locks以及谁在使用哪些文件吗？如果一个NFS服务器发生故障并重新启动，或者在维护活动期间失去电源，或者在维护期间被重新启动，那么Leases/Locks和其它客户端信息将会丢失。服务器在恢复操作之前，需要弄清楚哪些客户端正在使用哪些数据。这就是Grace期存在的意义。

想象一下，你突然重新启动了NFSv4服务器。当它重新启动后，试图恢复IO的客户端会收到一个响应，大致意思是：“你好，我已经丢失了Leases/Locks信息。你需要重新注册你的Locks吗？”

这就是Grace期的开始。在ONTAP系统中，这个默认时间是45秒：

EcoSystems-A200-B::> NFSserver show -vserver jfsCloud4 -fields v4-grace-seconds

vserverv4-grace-seconds

\--------- ----------------

jfsCloud4 45

重启后，控制器将在所有客户端重新获取其Leases和Locks期间暂停IO。Grace期结束后，服务器将恢复IO操作。

**Leases超时与Grace期**
-------------------

Grace期和Leases期是密切相关的。如前所述，默认的Leases超时时间为30秒，这意味着NFSv4客户端必须至少每30秒与服务器通信一次，否则将失去Leases和Locks。Grace期的存在是为了让NFS服务器重建Leases/Locks数据，其默认时间为45秒。ONTAP要求Grace期比Leases期长15秒，以确保在设计上至少每30秒更新一次Leases的NFS客户端环境，在重新启动后能够与服务器通信。这样的45秒Grace期确保了所有期望至少每30秒更新Leases的客户端确实有机会这样做。

那么，如果30秒的超时时间不可接受呢？特别是当你管理一个动态变化的网络，其中交换机可能被重新启动或线路可能被重新连接，导致偶发性的网络中断时，你会如何应对？你可能会考虑延长Leases期限，但在做此决策之前，了解NFSv4 Grace期的含义是很重要的。

例如，如果你想将Leases超时时间增加到60秒，以承受60秒的网络中断，你将不得不将Grace期增加到至少75秒。ONTAP要求Grace期比Leases期限高15秒。这意味着在控制器故障转移期间，你将经历更长时间的IO暂停。

但通常，这不应该是一个问题。典型用户每年只更新一两次ONTAP控制器，并且由于硬件故障导致的非计划故障转移极为罕见。实际上，如果你的网络中有可能发生60秒的网络中断，并且你需要将Leases超时时间延长到60秒，那么你可能不会反对罕见的存储系统故障转移导致75秒的暂停。毕竟，你已经承认你的网络经常会暂停60秒以上。

然而，你确实需要了解NFSv4 Grace期的存在。当我注意到实验室中运行的Oracle数据库的IO暂停时，我最初感到困惑。我原本以为是网络延迟导致的故障转移问题，或者是存储故障转移过慢。毕竟，NFSv3的故障转移几乎是瞬间的，那么为什么NFSv4不像NFSv3那样快呢？这就是我深入了解NFSv4 Leases期限和NFSv4 Grace期实际影响的过程。

**深入探讨 - ONTAP Leases/Locks监控**
-------------------------------

如果你对Leases和Locks的状态非常关心，ONTAP能够为你提供详细信息。

由于存在两种查看NFSv4 Locks的方式，因此命令和输出可能会显得有些复杂：

lNFSv4服务器需要知道哪些NFSv4客户端当前持有NFSv4 Locks。

lNFSv4服务器需要知道哪些NFSv4文件当前被NFSv4客户端Locks。

因此，ONTAP的网络部分需要维护一个NFSv4客户端列表以及他们持有的NFSv4 Locks信息。同时，ONTAP的数据部分还需要维护一个打开的NFSv4文件列表以及这些文件上存在的NFSv4 Locks信息。换句话说，NFSv4 Locks既由持有它们的客户端索引，也由它们适用的文件索引。

请注意：下面的屏幕截图已进行简化处理，以避免过宽（200个字符）和过长（1000行）。你的ONTAP输出将包含更多的列和行。

如果你想从NFSv4客户端的角度获取NFSv4 Locks数据，可以使用vserver locks show命令。该命令支持各种参数和过滤器。

以下是在我的一个Oracle实验系统中，一个数据文件卷上的Locks示例：

EcoSystems-A200-A::vserver locks\*> vserver locks show -volume jfs0\_oradata0 -fields volume,path,lockid,client-id

volumepath                             lockid                              client-id

\--------------------------------------------- ------------------------------------ ----------------

jfs0\_oradata0/jfs0\_oradata0/NTAP/system01.dbf 72ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/system01.dbf 721e4ce8-e6e3-4011-b8cc-7cea6e53661b 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/sysaux01.dbf bb7afcdb-6f8c-4fea-b47d-4a161cd45ceb 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/sysaux01.dbf 2eacf804-7209-4678-ada5-0b9cdefceee0 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/users01.dbf  693d3bb8-aed5-4abd-939b-2fdb8af54ae6 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/users01.dbf  a7d24881-b502-40b6-b264-7414df8a98f5 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS000.dbf  1a33008c-573b-4ab7-ae87-33e9b5891e6a 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS000.dbf  b6ef3873-217a-46e3-bdc7-5703fb6c82f4 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS004.dbf  fef3204b-406c-4f44-a02b-d14adaba807c 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS004.dbf  9f9f737b-52de-4d7a-b169-3ba15df8bcc5 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS008.dbf  b322f896-1989-43ab-9d83-eaa2850f916a 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS008.dbf  cd33d350-ff79-4e29-8e13-f64ed994bc4e 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS012.dbf  e4a54f25-5290-4da3-9a93-28c4ea389480 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS012.dbf  f3faed7f-3232-46f4-a125-4d2ad8059bc4 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS016.dbf  be7ad0d4-bb70-45a8-85b5-45edcb626487 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS016.dbf  ce26918c-8a44-4d02-8c41-fafb7e5d2954 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS020.dbf  47517938-b944-4a0b-a9e8-960b721602f4 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS020.dbf  2808307d-46c9-4afa-af2a-bb13f0908ea3 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS024.dbf  f21b6f26-0726-4405-9bac-d9e680baa4df 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS024.dbf  0a95f55b-3dfa-45db-8713-c5ad717441ae 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS028.dbf  a0196191-4012-4615-b2fd-dda0ce2d7c3f 0100000028aa6c80

jfs0\_oradata0/jfs0\_oradata0/NTAP/IOPS028.dbf  fc769b9d-0fff-4e74-944a-068b82702fd1 0100000028aa6c80

首次执行此命令时，我迫不及待地问：“哎，Leases数据藏在哪里呢？这些Locks的Leases还剩下多少秒？”实际上，这些信息储存在别处。考虑到一个NFSv4文件可能同时受到多个具有不同Leases期限的Locks的保护，并且NFSv4服务器需要执行Locks操作，因此它需要在文件级别追踪详细的Locks数据。你可以通过执行vserver locks nfsv4 show命令来获取这些数据。对，命令几乎是相同的。

简而言之，vserver locks show命令会告知你当前存在的Locks情况，而vserver locks nfsv4 show命令则会提供有关Locks的详细信息。

让我们来仔细看看上面输出中的第一行：

EcoSystems-A200-A::vserver locks\*> vserver locks show -volume jfs0\_oradata0 -fields volume,path,lockid,client-id

volumepath                             lockid                              client-id

\--------------------------------------------- ------------------------------------ ----------------

jfs0\_oradata0/jfs0\_oradata0/NTAP/system01.dbf 72ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2 0100000028aa6c80

如果想知道这把Locks还有多少秒到期，可以运行以下命令：

EcoSystems-A200-A::\*> vserver locks nfsv4 show -vserver jfsCloud3 -lock-uuid 72ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2

没有找到符合你查询条件的条目。

等等，为什么会出现这样的结果呢？

原因是我当前正在使用双节点集群。那些以NFSv4客户端为中心的命令（如vserver locks show）只展示网络层的Locks信息。NFSv4服务器跨越集群中的所有ONTAP控制器，因此这个命令在所有控制器上的输出都是相同的。然而，个别文件的管理是基于拥有相应磁盘的控制器。这意味着低级别的Locks信息只能在特定的控制器上获取。

以下是高可用性（HA）对中的各个控制器：

EcoSystems-A200-A::\*> network int show

Logical    Status     Network            Current       Current Is

VserverInterface  Admin/Oper Address/Mask       Node          Port    Home

\----------- ---------- ---------- ------------------ ------------- ------- ----

EcoSystems-A200-A

A200-01\_mgmt1

up/up    10.63.147.141/24   EcoSystems-A200-01

e0M     true

A200-01\_mgmt2

up/up    10.63.147.142/24   EcoSystems-A200-02

e0M     true

如果通过SSH连接到集群，并且管理IP当前托管在“EcoSystems-A200-01”上，那么执行vserver locks nfsv4 show命令只会查看由该控制器所拥有文件上的NFSv4 Locks。

如果我打开一个SSH连接到10.63.147.142，那么我将能够查看由“EcoSystems-A200-02”所拥有文件的NFSv4 Locks：

EcoSystems-A200-A::\*> vserver locks nfsv4 show -lock-uuid 72ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2

Logical

InterfaceLock UUID                           Lock Type

\----------- ---------------------------------------------

jfs3\_nfs272ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2 share-level

这里是我可以查看Leases数据的地方：

EcoSystems-A200-A::\*> vserver locks nfsv4 show -lock-uuid 72ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2 -fields lease-remaining

liflock-uuid                           lease-remaining

\--------- ------------------------------------ ---------------

jfs3\_nfs1 72ae1cb3-7a7c-48c6-aaa5-5b3ba5b78ae2 9

这个系统的Leases时长被设定为10秒。当前有一个Oracle数据库在运行，意味着它在进行持续的IO操作，这也表明它会不断地更新Leases。若我切断那台主机的电源，你会观察到Leases剩余时间逐渐减少至0，随后随着Leases和相关Locks的到期而消失。

尽管大多数人并不需要深入了解这些诊断级别的细节，但我在解决与Leases相关的Oracle dNFS错误时，掌握了所有这些命令。我认为将它们记录下来是有价值的，以防其它人也遇到了同样棘手的问题。

那么，关于NFSv4的故事就到此为止。核心要点如下：

lNFSv4并不一定优于NFSv3。选择适合你需求的版本即可。

lNFSv4包含多项安全增强功能，但还有其它方法可以保护NFS连接。

l与NFSv3相比，NFSv4更容易通过防火墙运行。

lNFSv4对网络中断更为敏感，可能需要调整ONTAP NFS服务器设置。

**关于NFSv4的额外提示：**

如果你正在使用NFSv4，请务必记住设置域。尽管这在大型NFS技术报告中有所记录，但我在初次阅读时也忽略了，并且也见过其它客户忽略了这一点。这可能会令人困惑，因为如果你忘记设置域，NFSv4在大多数情况下仍会工作，但权限可能会出现一些异常行为。

以下是我实验室ONTAP系统的配置：

EcoSystems-A200-A::> nfs server show -vserver jfsCloud3 -fields v4-id-domain

vserverv4-id-domain

\--------- ------------

jfsCloud3 jfs.lab

以及我的主机配置：

\[root@jfs0 ~\]# more /etc/idmapd.conf | grep Domain

Domain = jfs.lab

请确保这两者是匹配的。如果我忘记更新默认的/etc/idmapd.conf文件，可能会引发一些异常情况。

\-----

Source:Steiner; NFSv3 and NFSv4: What's the difference?;2023-01-31


\---【本文完】\---

近期受欢迎的文章：

1.  [NetApp公司AI解决方案深度解析（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493306&idx=1&sn=78fc1b8ae6ebb90d5e2059d932394f1d&chksm=ce883db1f9ffb4a7a147893d4c38871620ae4bbaa7b724bb50a519bd07bd6df87d4e3565e311&scene=21#wechat_redirect)

2.  [颠覆传统：NAS的发展和革新](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493902&idx=1&sn=2488bcc70fe340bd061058a3d11b7bbf&chksm=ce883205f9ffbb136e53d7f4825a93add12f7592651f668dcc23d367a0535c7cb6081343c4e4&scene=21#wechat_redirect)

3.  [Hyperscale NAS技术概述](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493902&idx=2&sn=4d74dcbf3b21ccac6032d1272448e48f&chksm=ce883205f9ffbb13f0e71aa1d2d657400fff8fdbec887d5e01ba290c04f81734c33727ac3ebf&scene=21#wechat_redirect)

4.  [2024-2025年TOP5新兴厂商：多站点文件协作解决方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493526&idx=1&sn=461dfd70df2868aa82141bf2d0d9b44e&chksm=ce883c9df9ffb58b03bf58a93168d98225e7a573ad39044785dabf00e1361d1cb4f3ca5f3f9c&scene=21#wechat_redirect)

5.  [消除SSD网络文件系统性能瓶颈](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493913&idx=1&sn=c98d1c81dd801ae067b4d288e286dbba&chksm=ce883212f9ffbb045bbdabe0840797bb3fd1e4c23bf54b07f7605e0bcaee9406e6bfd5a05e11&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/关注领域）


[阅读原文](javascript:;)
