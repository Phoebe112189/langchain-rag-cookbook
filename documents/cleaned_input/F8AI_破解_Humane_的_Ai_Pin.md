---
eid: 70626ebd3bd9
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8auiaINiawib5ln4QYibBPM6iaNSG9yDn2Izra3SKM3oryyP5XUliawdDVtxTQ/0?wx_fmt=jpeg)

破解 Humane 的 Ai Pin
==================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

by Adam Gastineau

停工公告
----

2025 年 2 月 18 日，Humane 宣布将在十天内关闭始终在线的 Humane Ai Pin 的所有服务，并将其出售给 HP。我之前隐约知道 Ai Pin，绝对比一般的技术人员知道得更多，因为我有一个好朋友是最早的采用者之一，最终加入了 Humane 团队积极开发该设备，但我最终对它们知之甚少。我只知道它们很小，运行 Android 系统，具有良好的工业设计，并且有一个很酷的激光器。从我十几岁起，我就梦想着拥有一个个人的、本地的始终监听设备。在推动 Analogue Pocket 发展的经验之后，我对自己帮助塑造小众设备生态系统的能力更有信心了，所以我决定去寻找想要出售设备的不满用户。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8afLva0vicvacbXDjE1EGL82JDk31Y4NOAVtzO4oGw8c6faxKTR2fNY3w/640?wx_fmt=other&from=appmsg)

我很快就从Reddit上搞到了两个Pin、三个增强器和一个充电“蛋”，总共花了300美元（我一开始觉得这个价格可能有点高，但后来我看到它们每个都卖到300-500美元）。其中一个Pin应该是锁着的（没有前任用户的代码），所以可能无法使用，不过没关系，因为我们来这里就是为了学习和搞破坏。我支付了加急运费，以便在服务器关闭前拿到了设备。不幸的是，我的两个Pin在2月28日那个注定关闭的日子——也就是服务器关闭的那天——收到了……大约是在服务器关闭两小时_后_。Humane社区的Discord服务器（他们自称reHumane）上有一个大型社区电话会议，正在倒计时，等待服务器关闭。一些忠实粉丝和Humane的现任/前任员工讲述了他们使用Ai Pin的体验。总的来说，我觉得这是一次奇怪的体验，但看到大家对这些设备的热情还是很有意思的。不幸的是，我购买的设备中，“能用”的设备已经恢复出厂设置了。结果发现，没有Humane的服务器连接，你永远无法激活设备，所以我一直卡在了初始界面。后来我又申请了另一个PIN码（一个仍然密封的），这样我的PIN码总数就变成了三个，但这三个都卡在了初始界面，所以我永远没能体验到真正能用的Ai Pin是什么样的。

至少我现在有了硬件。现在我需要一种机制将 Pin 连接到计算机。Pin 在设备底部的月亮贴纸后面隐藏了四个焊盘；这些焊盘只是原始的 USB 2.0，并暴露了标准的 Android ADB。连接它们的唯一问题是它们的间距为 1.0 毫米，这非常小。要连接到此类设备上的测试焊盘，通常使用称为插入器的底座，通常使用压力敏感探头接触焊盘。有一些现有的连接器组件也许可以使用，但它们的间距不是 1.0 毫米，所以我很谨慎，不敢为真正需要制作 PCB 的少量零件付费。我最终从亚马逊购买了直径 0.68 毫米、16.55 毫米完全伸展的弹簧探头，并花了很长时间设计和迭代一种机制，以允许人类将这些引脚放置在相距 1.0 毫米的位置，同时仍然能够将电线焊接到它们上面。一位机械工程师朋友指出了明显更好的方法；扇出引脚，这被证明是迄今为止最好的策略。你可以在这里看到我糟糕的设计。最终，社区成员GoinGhost和@MaxMaeder制作了更强大的设计，并配有合适的 PCB 和元件，从那时起我就一直使用它们。后来，我制作了修改后的 3D 模型，以便更好地适应 Max 的中介层。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8aYeGIYYAKbPA47pA1DA1CaEa0zhmNg1qMvaGnFWlKcJuaJtAuEKMFEw/640?wx_fmt=jpeg&from=appmsg)

  

---

检查泄露的APK
--------

> 笔记：
> 
>   
> 
> 我对Android不太熟悉，上次开发Android系统大约是在15年前（而且也才刚刚开始）。获得Pin的使用权对我来说是一整套全新的学习内容。我对生成式人工智能的未来持怀疑态度，它对人类未来、版权等问题的担忧也让我深感担忧，但我把这个项目作为我尝试将 LLM 应用于技术工作的第一步。我可以非常自信地说，如果没有 LLM 的帮助，我根本不可能搞清楚我对Android系统所做的一切。代码生成的价值值得怀疑，但这项研究的价值是无价的，尽管 LLM 指导的几次项目，在一些完全不可行的事情上浪费了数小时（但对于像我这样不了解情况的人来说，这并非易事）。

我的 Pin 都恢复出厂设置了，Humane 的服务器也宕机了，我无法激活它们，所以没什么可玩的。然而，在 Humane 关闭的那天，也发生了一些其他的趣事。有人在 Archive.org 上发布了一个链接，链接指向从设备中窃取的多个泄露的 APK。需要注意的是，我这边的任何人都没有参与任何分发。没有分享，没有使用反编译代码，什么都没有。考虑到泄露的情况，没有可用的 Pin，也没有中介层设计，除了仔细查看那些泄露的文件，我几乎无事可做。由于 Android 主要基于 JVM 字节码，因此将大多数应用程序反编译成与原始源代码相当相似的东西是轻而易举的。Humane 没有对它们的二进制文件进行混淆，所以所有原始名称（变量、类、枚举）都保留了下来，使得代码相当容易阅读。当时，我们有很多人在积极研究。

我专注于完成初始引导，因为我的 Pin 卡在那里。我主要想检查的是逻辑错误，例如一个随机参数可能导致不同的代码路径，测试代码仍然存在（例如可以通过 ADB 命令启动的 Android Intent），全局设置，以及如果其他方法都失败了，如果在身份验证服务器连接上启用了证书锁定（它确实启用了），那么绕过证书锁定的方法。最终我决定，如果有办法绕过它，那么如果没有一些明显的漏洞可以注入代码或提供权限提升，我就无法做到。

神奇的 ADB 证书
----------

大约一周后的一天，我突然在 Signal 上收到一条随机匿名消息，其中包含一个 1,704 字节的文件。我用十六进制编辑器仔细检查了这个恶意文件，发现它看起来像一个真正的私钥。我将其移动到`.android/adbkey`，运行`adb kill-server`，然后`adb shell`突然在 Pin 的激光显示屏上出现了 ADB 连接提示。我成功登录了。私钥似乎也在同一时间被发布到互联网上，我的开发团队的其他成员也很快获得了访问权限。

首次访问
----

获得 Pin 的 ADB 访问权限后，我立即尝试运行一个演示应用，几分钟后，它就投射出了我的猫咪头像，并显示了摄像头的实时视频。这真是太棒了！也许我们拥有了所有硬件的完全访问权限，基本上可以随意修改设备了。我尽可能地转储了文件系统（由于非 root 用户访问权限受限，这必然是不完整的），并想出了如何禁用引导体验，让我回到（功能非常不完善的）基本`SystemNavigation`UI。然而，尝试连接到远程 HTTP 服务器时出现了异常，`avc`错误记录到了控制台。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8aXFYsaanI0zEcQpPfDxY0UxGt2zrXUX4QTMcPvdK05Lb5OzJ6RicaFdA/640?wx_fmt=other&from=appmsg)

  

  

寻找破解方法
------

大量探测表明，没有明显的方法可以将信号传入/传出用户安装的应用程序。Humane 的开发者对整个设备的安全性非常谨慎（这或许是他们奇怪的“隐私”理念的一部分，他们总是将数据发送到远程服务器，但至少你的设备不会被入侵？），因此他们严重依赖名为 SELinux 的较新的 Linux（和 Android）权限系统。`avc`我在打开 TCP 套接字时看到的那些错误是 SELinux 拒绝了该操作。Humane 调整了默认的 Android SELinux 配置，使用户和服务在任何时候都拥有所需的最低访问权限（这在嵌入式设备上可能有点出人意料，但这是一种很好的做法）。如果没有 root 权限或平台密钥，即使拥有 ADB 访问权限，你在 Android 上唯一可以安装的应用类型也属于 SELinux 域`untrusted_app`。这与从 Play 商店新安装的应用拥有的权限级别相同。考虑到这一点，Humane 阻止了与`untrusted_app`任何其他不受特定系统服务（例如 SystemServer，核心系统管理进程）控制的 SELinux 域之间的所有常见通信方法。不`tcp_socket`，命名套接字、DNS查询、命名管道等等。文件系统转储中有很多`.cil`文件是SELinux编译过程的残留。利用它们，你可以构建出我们拥有访问权限的部分图像，这对于探索攻击空间非常有帮助。

从`.cil`文件和快速演示应用可以看出，我们的 对文件系统的访问受到限制`untrusted_app`，因此如果我们可以在设备上运行指向文件系统的其他程序，我们也许能够使用该进程作为与世界对话的桥梁。以`shell`用户和域（ADB 的默认用户）身份生成的进程可以打开套接字（例如运行 时`ping google.com`），因此我们可以通过 ADB 在 Pin 上手动启动一个进程，该进程使用文件系统与普通的 Android 应用对话，使其具有某种通信功能。然后，我们可以通过这个推/拉文件连接代理 HTTP 或任何其他我们想要的 API。这会很慢而且不持久（需要在重启后重新运行漏洞利用程序；“受限越狱”），但它可以让我们继续前进。这就是撰写本文时 OpenPin 的工作方式。@MaxMaeder（OpenPin 的开发者）和我都大约同时意识到这是可能的，但他的工作实现速度比我快得多。我对我的解决方案的粗糙程度感到沮丧，并开始寻找更强大和“正确”的解决方案......

探测漏洞
----

浏览最近报告的 Android 漏洞后，发现了两个可能很有趣且理论上可以应用于 Pin 的漏洞。其中一个特别授予了完全访问`system`权限，但使用起来有些棘手。这是CVE-2024-31317，已在 Android 安全补丁 2024-06-01 中修补。最新版本的 Ai Pin OS 运行补丁 2023-04-01，因此它在有效窗口内。该漏洞基于几乎任何人都可以设置的全局设置，包括 ADB`shell`用户和普通用户`untrusted_app`，该设置没有适当的输入清理。该设置直接输入到 Zygote，即生成所有 Android 系统和应用进程的系统。如果您在构建设置负载时非常谨慎，则可以以设备上任何 SELinux“应用”权限的身份启动进程或应用（但这非常困难）。最高级别的应用权限是`system`，但还有其他有趣的应用定义，我们将在稍后使用。`system`这是仅次于 root 权限的最佳选择，许多 Android 核心系统都基于此权限运行，因此获得`system`访问权限几乎可以授予我们任何想要的权限。值得注意的是，你可以“克隆”磁盘上实际应用的 SELinux 权限，因此，如果 Android 检查该应用是否`com.android.settings`具有允许其修改 eSIM 设置的特殊权限，我们就可以窃取该权限并绕过检查。

我花了数周时间研究这个漏洞，在家里的实验室里搭建了一个 Android 构建环境，构建了可以测试的 Android 12L 虚拟机，调整了打印语句以跟踪这个复杂的多进程通信系统的流程和时间，该系统用于启动与 Android 事件系统相关的每个进程。这个漏洞在 Android 12 及更高版本上变得更加复杂，而且 Pin 是在 12L 上，这意味着流程更加混乱，需要跟踪的是原生代码和 Java 代码的混合。最终，我彻底了解了它背后的确切机制，并且（我尽力记录我的发现）可以加入到关于这个漏洞的公开讨论中，并希望为那些没有深入研究的现有文章增加一些清晰度（此后不久，我发现一群人在我的研究的帮助下试图将此漏洞应用到另一台嵌入式 Android 设备上）。

漏洞利用过程（详细解释见此处）：

1.  攻击者构建一个payload。在Android 12及以上版本中，此payload需要利用特定的时间和逻辑细节来强制Zygote进程启动系统执行我们的命令。为了简单起见，我们的payload如下所示：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8ayMvlIt83StYF8PGKH56mBrx7Occv6WztC62lyiciaVXcUu1AWicO8xlgg/640?wx_fmt=png&from=appmsg)

2.  攻击者将payload写入存在漏洞的全局设置`hidden_api_blacklist_exemptions`。如下所示，攻击者可以通过ADB进行操作，也可以在任何拥有`WRITE_SECURE_SETTINGS`相应权限的应用中进行操作（Play Store中的应用可能拥有该权限，因此这是一个非常危险的CVE漏洞）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8au1P6UtyooRkibwicIrnyj9A83QoZfDq5SGV2Up0SIEzmRf8QovQTSmjw/640?wx_fmt=png&from=appmsg)

3.  假设有效载荷形成正确并且您有有利的时机，攻击者的进程现在正在以提升的权限运行。

###   

### 引脚详情

您可以在https://github.com/penumbraOS/pinitd/issues/4中看到更详细的解释。

不幸的是，由于 Ai Pin 环境设置不当，成功触发漏洞并非 Ai Pin 的全部功能。如上图所示，攻击者使用启动另一个 Android 应用来触发漏洞。这是有意为之，因为 Zygote 进程和活动管理服务 (AMS) 之间实际上存在着微妙的进程间通信 (IPC)。当 AMS 请求进程生成时（通过用户点击应用图标或`am start`），它会向 Zygote 发送一个命令（类似于攻击者的有效载荷），要求其生成进程。然后，Zygote 会响应一些字节，指示生成的进程 PID 和一个无关的布尔值。

这对攻击者来说是个问题。当 Zygote 执行注入的进程生成命令时，它会将这额外的五个字节发送给 AMS。AMS 会感到困惑并杀死 Zygote，因为它显然已经崩溃了。AMS`init`会发现 Zygote 失去了`zygote`子进程，并运行一个初始化脚本，通过重启 Zygote、AMS 和大多数核心 Android 系统来软重启设备。这会毁掉攻击者之前取得的任何漏洞利用进展。正如 Meta 所展示的，攻击者会欺骗 AMS-Zygote 对。攻击者构建他们的有效载荷，使其包含比实际更多的换行符。如果在 AMS 请求应用生成之前_立即_`hidden_api_blacklist_exemptions`修改设置，Zygote 最终只会处理一个命令（易受攻击的命令），因为它会开始将下一个命令（应用生成）作为前一个命令的一部分来使用，并丢弃它，因为它没有任何意义。由于一个不相关的 Android 错误，命令中未使用的部分将从命令缓冲区中清除。由于我们让 AMS 在设置的同时请求启动一个应用，因此 AMS 期望从新进程获取上述五个字节，而 Zygote 提供了这些字节。这些字节来自错误的进程（即存在漏洞的进程，而不是从未真正启动的应用），AMS 对此毫无察觉。

Meta 对初始 CVE 报告的总结就是这样的，我希望它真的那么简单。不幸的是，Ai Pin 让一切变得复杂。由于 Zygote 作为一个不断自我克隆的进程运行，当一个 Android 镜像同时支持 32 位和 64 位架构时，它必须运行两个版本的 Zygote，每个位一个。该`hidden_api_blacklist_exemptions`设置同时应用于两个 Zygote。因此，在 Ai Pin 上，当我们启动漏洞利用时，64 位 Zygote 会获得一个有效载荷和一个正常的应用程序生成（因为我们使用 64 位应用程序作为触发器），但 32 位 Zygote 只获得一个有效载荷。由于该有效载荷声称其参数比实际参数多，因此 32 位 Zygote 崩溃了。如上所述，当发生这种情况时，`init`整个系统会软重启。我找不到一个允许快速连续启动 64 位和 32 位进程而不导致崩溃的时机。

由于时间上的一个巧合，我在一个月的开发时间内完全避免了这个问题。事实证明，如果你设置`hidden_api_blacklist_exemptions`、启动进程，然后_立即_`hidden_api_blacklist_exemptions`清除（这是防止漏洞利用程序破坏整个系统的必要步骤），这些命令实际上会乱序执行。AMS 不会将其 Zygote 命令与 CLI 命令同步发送，因此我们会在 spawn 实际发送之前执行下一个命令：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8ahXH2H2zOtfZpN0uVxePpFibXz1IibLOibjJwHn2DRibZtDuBEHiaz0Bvu1Q/640?wx_fmt=png&from=appmsg)

由于我们在 put`hidden_api_blacklist_exemptions`命令中的漏洞利用载荷声明其参数数量比实际数量多，Zygote 会吞噬下一个命令，即清除命令，而不是我们预期的应用程序生成命令。执行过程如下：

1.  Zygote 执行漏洞利用设置命令 put `hidden_api_blacklist_exemptions`。Zygote 执行下一个命令 clear 。
2.  Zygote 向 AMS 发送四个字节作为命令的结果。写入成功，因此写入`0x0000_0000`。
3.  AMS 预计应用程序生成需要 5 个字节；新生成的进程 PID 需要 4 个字节，布尔值需要 1 个字节。AMS 检测到 4 个字节，全部记录为进程 PID。PID 为 0。AMS 仍在等待另一个字节
4.  Zygote执行spawn app命令（clear被吃掉了）
5.  Zygote 向 AMS 发送 5 个字节。其中 4 个字节表示 PID（假设为`0xDEAD_BEEF`），布尔值为 0。
6.  AMS 期望一个字节来完成上一个应用程序的 spawn 命令，仅此而已。AMS 看到 PID 的第一个字节（`0xEF`），并表示布尔值已设置为`0xEF`。AMS 现在认为应用程序 spawn 已完成，不再等待任何内容。
7.  AMS 处于空闲状态，但 Zygote -> AMS 缓冲区包含四个字节（`0x00DE_ADBE`）

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8aEyyLMjBqTv1xnS6jB1qWHSTK48GvAOdHWBeeaRMFUVo62D10ic3y8Yg/640?wx_fmt=png&from=appmsg)

这种操作会混淆我们的字节，并替换新生成的进程的 PID。这通常不会造成问题，至少不会立即造成问题，但如果 AMS 之前已经有一个进程接收过该 PID，它就会终止进程。因此，在生成大约 3 个进程后，由于 PID 混乱/重叠，AMS 完全无法启动任何进程，Android 也无法启动新的应用、服务或其他集成系统。

利用漏洞
----

因此，成功触发漏洞并不足以真正让设备可用，因为我们要么导致设备崩溃重启，要么阻止新的 Android 进程启动。我继续开发系统的其他部分，而不是专门与漏洞利用相关的部分，同时在“破坏 Android 进程生成”模式下操作。我需要测试的每一个代码更改都需要完全重启并重新利用漏洞，即在启动漏洞利用之前启动所有 Android 进程。在花费大量时间尝试解决这个问题之后，我转而尝试将这两个问题结合起来。如果我能弄清楚如何在系统“重启”时生成一个进程并使其保持运行，那么每个人都会感到满意。

我很困惑，因为这个漏洞每次都向 AMS 返回错误的 PID，AMS 不应该知道要终止的正确进程，这表明它正在以其他方式跟踪进程的存在。考虑到这一点，我尝试了各种孤立进程的技术，但没有成功，在某个时候注意到来自 AMS 的这个日志消息：`Killing process group -1234 in uid 1000 as part of process cgroup 1234`。UID 1000 是`system`并且`1234`曾经是孤立之后我的漏洞利用进程的 PID。Linux cgroups 旨在用于资源管理，由 Google 自己创建。他们将其贡献给 Linux 内核，并在 Android 中大量使用它来管理电池寿命、内存以及终止与应用程序相关的恶意进程。如果有一种方法可以让我更改进程的父 cgroup _，并使_该 cgroup 在 Zygote 崩溃时自动重启后保持不变，我可能能够避免 AMS 终止我的进程以及清除任何损坏的 Zygote 状态。

以前面我们的应用程序为 PID 的例子来说`1234`，我们可以看到我们属于哪些 cgroups：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8atJib9WGZWoDYzvPYibMsUbyFjaDA0zhUTQIx1JIib6YEicxom14SkV1yVQ/640?wx_fmt=png&from=appmsg)

最重要的一点是：`0::/uid_1000/pid_1221`。这表明我们的进程隶属于名为 的主 UID 1000 组`pid_1221`。`1221`是启动我们这个孤立进程的实际应用程序的 PID。鉴于`uid_1000`权限如此之高，我们假设它会在软重启后继续存在（毕竟，软重启发生在 Android 系统，而不是 Linux 系统）。普通的 Linux 权限允许我们在那个 cgroup 中设置任何内容吗？

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8aqpHAvtLhhF6fpcrAYX9ZoiczYtJDEef1muZ6Z76u3k4libQBYw1kP8Cw/640?wx_fmt=png&from=appmsg)

如上所示，generic确实对UID 1000 ( ) 用户的`system`cgroup 控制接口 ( ) 具有写入权限。令人惊讶的是，Humane 的 SELinux 配置并没有阻止它（我不知道在 AOSP 上通常会不会阻止它，但考虑到 Humane 的 Android 系统锁定得如此严格，我真的以为这不会起作用）。我将尝试转换我的流程：`cgroup.procs``system`

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8aOtPsgTIR2CpuGrS8JDpQEouAkfqyyJNxOSSbkl97JkohKzRmsJEF4Q/640?wx_fmt=png&from=appmsg)

`0::/uid_1000/`这表明我们现在已经成功进入了所有用户 1000 的父 cgroup。我触发了漏洞（时机正确，由于`zygote32`如上所述查找额外参数导致系统崩溃），从而引发了软重启。我检查`ps`发现漏洞`1234`仍然存在。我启动了一个 Android 应用，它立即打开。我成功以`system`用户身份`shell`启动了一个进程_，并_保持系统稳定运行。现在我们拥有了真正的特权访问权限，可以开始访问硬件了。

### 真正的传输

但是等等，所有这些正常的 Linux 进程对我们有什么帮助呢？这并不能让我们正常启动的应用脱离`untrusted_app`网络通信，也不能让我们在原生二进制文件中呈现 UI 或做一些 Android 风格的操作。

我们可以在其他 SELinux 上下文中使用这些进程作为中继来传输数据，只要我们可以找到与 通信的方法`untrusted_app`。在浏览了 SELinux`.cil`文件之后，我得出结论，有两个途径可以从另一个 SELinux 域与`untrusted_app`；`radio`和进行通信`nfc`。这两个用户域都生成同名的 Android 服务，这些服务有权通过 Binder 与 进行通信`untrusted_app`。`radio`用于蜂窝和 wifi，所以我们可能不会触及它，但`nfc`我的设备上甚至没有运行任何进程。如果我们可以利用这个漏洞“成为”这个`nfc`“应用程序”（正如在 中定义的`seapp_contexts`，SELinux 在其中定义应用程序信息的文件），我们就可以提供我们自己的`nfc`服务，它实际上是我们用于所有 Ai Pin 的神奇路由器，即PenumbraOS SDK 和桥接器。

这正是我的做法。由于 Humane 对 SELinux 策略的限制，系统的某些部分只能执行某些操作。例如，`system`和`shell`用户都可以访问互联网，但`nfc`和`radio`不能。不过，所有这些域都可以相互通信，所以我最终构建了一个桥接树：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIGe6RABPsqaEjR9HqtJs8ahbia31U0Px7hcHrmwb7gKKTjib8awibibRjCPWKcfjado681Aw6SRGXZQQ/640?wx_fmt=png&from=appmsg)

`bridge-shell-service`可以执行应用程序不允许执行的 ADB 开发人员操作。具有比大多数场景`bridge-system-service`更高的权限。`shell`

`bridge-system-service`是首选的实施地点，因为它最像“应用程序”。它具有以下功能：

*   DNS
*   HTTP/WebSockets
*   手部追踪
*   Humane 内置的 STT 服务
*   输入/硬件 IO（触摸板、LED、eSIM）
    
      
    

`bridge-shell-service`主要是为了在必要时让应用程序调用 ADB shell。

窃取身份
----

这给了我们 Linux 级别的权限，但我们不一定有 Android 级别的权限，也不能使用互联网上几乎任何示例代码与常见的 Android 服务交互，因为它们都是用 Java 编写的。但如果你小心的话，CVE-2024-31317 可以让你完成很多事情。你可以在包名称`system`下生成一个进程`com.android.settings`，让 Android 的某些部分_实际上认为你是真正的设置应用程序_。可以想象，设置应用程序有权做很多事情。但是，当你运行本机二进制文件时，这会受到一定限制，因为 Android 主要存在于 JVM 和称为 Binder 的 IPC 系统之中。本机进程无法轻松地与系统服务（例如`phone`或`input`或任何其他东西）通信。有帮助的是，这里有一种使用从 CLI 启动 Java 进程的方法`/system/bin/app_process`，允许我们（大部分）像真正的应用程序一样与 Binder 对话。`app_process`几乎完全存在于系统启动时启动 Zygote，但它有几个参数使它对我们非常有用。运用一些 hack 技巧和反射机制，我构建了一些方法来模拟关键类以及一些用于使应用程序看起来“真实”的东西。你可以使用它们来执行以下操作：

    /system/bin/app_process -cp com.penumbraos.bridge /system/bin --application com.penumbraos.bridge.Entrypoint

    com.penumbraos.bridge

恢复用户空间
------

有了用例和生成稳定特权进程的能力`system`，我们需要将其打包成可部署在设备上并为我们设置用户空间环境的东西。我将此功能封装在一个`systemd`使用 -style 语法的 init 系统中，命名为`pinitd`。由于该漏洞可以通过普通应用触发，我们将`pinitd`一部分安装为原生二进制文件，该二进制文件将由漏洞触发，另一部分安装为普通应用，该应用将在 Android`BOOT_COMPLETED`广播中运行一些代码，以便`pinitd`在启动时自动启动。`pinitd`然后，它会完成所有设置工作进程所需的工作，这些工作进程将在配置所需的每个 SELinux 域、用户等下软重启后继续存在。通常情况下，这会在`nfc`、`shell`和`system`环境中生成工作进程（后两者模拟部分身份`com.android.settings`），但`pinitd`根据需要支持更动态的配置。这些是工作进程，而不是 init 系统要启动的实际服务，因为我们无法在启动后生成“新的”特权进程，因为这需要漏洞，这会导致程序损坏或崩溃。我们只能进行 fork。因此，我们在每个环境中创建一个 fork 工作进程，它会打开一个 TCP 套接字连接到控制节点。在所有环境设置完成后，`pinitd`向系统发送一个导致崩溃的 Zygote 命令，从而引发软重启。整个 Android 系统都会重置，类似 的事件`BOOT_COMPLETED`也会重新触发。这会`pinitd`再次启动 Android 应用，应用检测到这是第二次运行，然后就挂了。与此同时，`pinitd`二进制文件（在软重启期间一直运行）会连接到所有现有工作进程，并请求生成我们实际的 SDK 环境。

流程如下：

1.  正常的 Android 启动。`BOOT_COMPLETED`发送给所有已注册的 Android 应用程序
2.  `pinitd`应用程序接收`BOOT_COMPLETED`，唤醒
3.  `pinitd`应用更新会以破坏 PID 的形式执行漏洞，从而破坏 AMS 和未来的 Android 应用生成。漏洞以`pinitd`原生形式指向要生成的二进制文件
4.  本机`pinitd`启动，发现这是第一次启动，并根据其配置启动所有已注册的工作进程
5.  工作进程自行注册，并`pinitd`分离 cgroup，这样它和工作进程就不会被杀死
6.  `pinitd`再次执行漏洞，这次以崩溃形式
7.  `zygote32`崩溃时，所有核心 Android 系统进程都会重新启动。`pinitd`原生二进制文件仍然保持活动状态
8.  软 Android 启动。`BOOT_COMPLETED`发送到所有已注册的 Android 应用程序
9.  `pinitd`应用程序接收`BOOT_COMPLETED`，发现这是第二次启动，标记启动完成并播放启动铃声（硬编码为 Macintosh LC 启动铃声的再现）
10.  本机`pinitd`检查我们是否已从崩溃中恢复，并等待所有工人在延迟后连接
11.  `pinitd`根据配置向必要的工作人员发送请求，以分叉其服务进程
12.  工人开始注册服务
     
       
     

完成此过程后，我们现在拥有了基本可以运行的 Android 环境。一些操作需要链接到 PenumbraOS SDK（最值得注意的是 HTTP 操作），但它已经可以正常运行，并且以实际的方式公开了 API。从现在开始，感兴趣的开发者可以尝试使用这些奇怪但有趣的设备。

结论
--

这就是为了让 Ai Pin 免于沦为电子垃圾而付出的努力。显然，这花费了我大量的时间，而这些时间本应该用在更有成效的课题上，但这对我来说是一次非常有趣的学习经历。我不知道安全研究人员一直以来是如何做到这一点的。如果您对此感兴趣，或者特别有兴趣开发 Ai Pin 上的用户空间应用程序，我欢迎您使用 MABL 来提供帮助，MABL 是我专门为这个环境设计的启动器和语音助手。事实证明，对于一个试图复制先进、低功耗、高度私密的个人助理的人来说，入侵设备需要做大量的工作。您也可以直接联系我。

###   

### 另，关于 eSIM

让 eSIM 正常工作本身就是一次小小的冒险。很明显，Humane 并不打算让任何人连接到他们提供的 MVNO 以外的其他运营商。他们使用来自未知供应商的本地配置文件助手 (LPA)（类的形式为`es.com.valid.lib_lpa.controler`，是的，“控制器”就是这么拼写的），有趣的是，它存在一些严重的错误（我后来向 HP/Humane 报告了）。为了正确连接到设备上的 eSIM 硬件，您必须拥有完全正确的权限。这让我陷入了相当长的一段时间，因为我试图`humane.connectivity.esimlpa`利用这个漏洞复制 Humane 自己的 APK 的权限。断断续续地摆弄了几个星期后，我意识到 Humane 很可能`esimlpa`在用户版本中禁用了应用程序权限；它本来就不应该出现在我的设备上。不幸的是，他们`com.android.settings`也拥有访问 eSIM 硬件的权限。通过一系列模拟、依赖注入，最后再用 Frida 脚本修复实现中的一个无限循环错误`es.com.valid.lib_lpa`，我终于能够在我的 Pin 上激活 eSIM 卡了。模拟在我们的流程中构建了一个完整的虚拟世界，最终让我们能够进入真正的`humane.connectivity.esimlpa`LPA 并直接调用他们的代码。在撰写本文时，我只能让少数几家供应商的 eSIM 卡正常工作，但这是一个重大障碍，人们不确定我们能否克服。