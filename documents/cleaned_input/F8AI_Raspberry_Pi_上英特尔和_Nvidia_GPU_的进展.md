---
eid: 3abd6cedfabd
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKV6jLy4IicTJxrdQribib65y96yXJibFIX8poqYGvvC0eq9kuDpyUcdFcBhfDcFESyeB2XjENR4S7B0Q/0?wx_fmt=jpeg)

Raspberry Pi 上英特尔和 Nvidia GPU 的进展
=================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![Raspberry Pi 5 旁边的 GPU Intel Arc B580](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9KuiayQvdryOmOg9dmwXSwJyA2npVwU0pvmmCD5MLdbOYy3k6xLN9SicA/640?wx_fmt=jpeg&from=appmsg)

Nvidia GPU 在 Arm 上运行良好已经有一段时间了——我刚刚将System76 Thelio Astra升级到 RTX 4080 Super，现在正在测试它。

但 Nvidia 似乎与 Ampere 有合作关系，这可能导致他们的驱动程序获得优先支持，并且可能在代码中出现一些特殊边缘情况，以解决 Altra CPU 上的几个 PCIe 怪癖。Nvidia_还_制造了自己的 Arm CPU——其中_很多_——因此 Arm 支持绝对是他们的优先事项。

不幸的是，这种支持并不适用于 Raspberry Pi。而英特尔这家在很多方面都与_Raspberry Pi 截然相反的_公司也推出了无法在 Pi 上运行的 GPU 驱动程序。至少，直到最近才如此。

适用于 Pi 5 的 Intel i915 和 Xe 驱动程序更新
---------------------------------

Intel A 系列卡使用 Linux 的 i915 驱动程序，而 B 系列使用较新的 Xe 驱动程序。这两个驱动程序都存在一些问题，导致它们无法在 Pi 上加载，但我们已在此针对 6.12 LTS 内核的补丁中解决了这些问题。

对于 A750，使用该补丁和比 Pi 附带的更新的 Mesa 编译版本，您可以获得完整的桌面环境和_一些_3D 加速。但它相当不稳定，可能是由于一些内存损坏：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9HgLbEQ6d26wC2ic09sumLQVykn3YxDFfxL9PgTvPFbgBZSnAJ3qGXqg/640?wx_fmt=png&from=appmsg)

对于 B580，我还没有进入桌面环境，但至少有一个闪烁的光标！这很了不起，对吧？

![Pi 5 上的 B580 上闪烁的光标](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9cwBvgLXNodBhPtGBRQpBGuJO2sJaD3acp6QkYVV2sMzQosuLCXYicKQ/640?wx_fmt=jpeg&from=appmsg)

所有进展和测试都记录在以下 GitHub 问题中：

*   英特尔 Arc A750
*   英特尔 Arc B580

而且我知道有人会问：可调整大小的 BAR 支持_应该可以_在 Pi 5 上运行，但目前英特尔驱动程序似乎无法使用它。我们正在积极调试此问题，并发布在这个问题上：Pi 5 上的可调整大小的 BAR 支持。

适用于 Pi 5 的 Nvidia 驱动程序更新
------------------------

对于 Nvidia，我测试的每张卡仍然会遇到同样的错误：

    [    6.079514] NVRM: nvAssertOkFailedNoLog: Assertion failed: Failure: Generic Error [NV_ERR_GENERIC] (0x0000FFFF) returned from status @ kernel_gsp_tu102.c:482[    6.079619] NVRM: RmInitAdapter: Cannot initialize GSP firmware RM[    6.080914] NVRM: GPU 0000:01:00.0: RmInitAdapter failed! (0x62:0xffff:1863)[    6.081257] NVRM: GPU 0000:01:00.0: rm_init_adapter failed, device minor number 0

我在 Nvidia Open GPU Kernel Modules repo 中发起了一场讨论：Raspberry Pi 支持（arm64）？。

令我惊讶的是，Andy Ritger 的回应是Nvidia 现在有一个内部错误报告 (#5053788)。

所以……我们拭目以待。我希望这是一个简单的错误，只需进行一些调整即可在 Pi 上运行。

结论
--

我在我的第二个 YouTube 频道上发布了一段简短的视频，其中包含一些英特尔卡的演示，您可以在下面观看：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9uh3Nnzn5o9IPGibkRia3LuicDSs5yEvKAbr9xUPqWiaYchvxortDRD5twg/640?wx_fmt=png&from=appmsg)

https://youtu.be/rrfjNy-SB0A

请务必关注Raspberry Pi PCI Express 数据库上的各种问题，以查看不同显卡的进展。