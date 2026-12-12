---
eid: cf2726adeb5b
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9W3d1Iqn8Ytnt4QPYhdtPUqRZ85RylB9Oicw7xAVH9zMLVr5q1EEw8NpQ/0?wx_fmt=jpeg)

ARM 很棒，ARM 很糟糕（RISC-V 也一样）
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我一直对新奇的平台很感兴趣。早在 1990 年代末，我就在一台 Alpha 机器上运行 Debian，并参与了 Alpha 移植团队；之后，我帮助 Debian 在 amd64 上进行引导。目前，我大约有 8 台 Raspberry Pi 设备在使用中，我管理的免费 NNCPNET 互联网电子邮件服务运行在一家云服务提供商的 ARM 实例上。

基于 ARM 的设备在很多方面都很便宜：它们功耗低，而且有很多基于 ARM 的单板计算机价格低廉。事实上，我 8 岁孩子的电脑就是 Raspberry Pi 400。

所以我喜欢 ARM。

我一直在寻找支持 AES 加速的 ARM 设备（Raspberry Pi 4 没有），这样我就可以使用全盘加密了。由于 ARM 设备开始转向中端市场，因此有很多选择。Radxa 的 ROCK 5系列单板计算机最高支持 32GB RAM。Orange Pi 5 Max 和 Ultra 最高支持 16GB RAM，Raspberry Pi 5也是如此。Pine64 的Quartz64最高支持 8GB RAM。我相信所有这些设备都支持 ARM 加密扩展。它们体积都很小，而且大多数都很经济实惠。

但我也不喜欢 ARM。ARM 社区严重缺乏标准化。他们声称自己的设备运行 Linux，但实际上每个厂商都有自己定制的 Debian 分支，而且很可能还有内核分支。大多数厂商维护得都不太好。

想象一下，如果你购买的是 x86 硬件，你可能需要管理 AcerOS、Dellbian、HPian 等系统。它们大多数都没有安全支持（尤其是内核安全）。有些基于 Debian 11（2021 年发布），有些基于 Debian 12（2023 年发布），甚至没有一个基于 Debian 13（一个月前发布）。

这正是我们在 ARM 上遇到的情况。虽然 Raspberry Pi 4 及更低版本可以直接运行 Debian trixie，但 Raspberry Pi 尚未为 Pi 5 提供上游支持，而 Raspberry Pi OS 仅基于Debian bookworm（发布于 2023 年），并且明确表示不支持 Debian 的一项关键功能：您无法从一个 Raspberry Pi OS 版本升级到下一个版本，因此每两年就需要完全重新安装一次，而不仅仅是升级。OrangePiOS 仅支持 Debian bookworm——但值得注意的是，他们所有镜像的内核版本大多停留在 5.10（bookworm 附带 6.1 版本，而 bookworm-backports 支持 6.12 版本）。

Radxa 有一个页面介绍如何在特定主板上运行 Debian，但他们似乎实际上并不直接支持 Debian，而是支持他们自己的 Radxa 操作系统。每个主板都有不同的安装程序；例如，这个是 Rock 4D 的。查看后，我发现它使用了来自这里和这里的文件，带有自定义内核、gstreamer、u-boot，而且出于某种原因，他们把 zfs 放在了主目录中。

从 Pine64 来看，Quartz64 似乎基于较老的4.6 或 4.19 内核。不过，或许可以使用Debian 的 Pine A64+指令。Trixie 没有 Quartz64 的 u-boot 镜像，但有相应的设备树文件。

RISC-V 似乎更糟糕；我们不仅在那里遇到同样的问题，而且 trixie 中的支持更加有限，受支持的主板的性能也是如此。

另一种选择是基于 x86 架构的迷你电脑。市面上有很多基于 N100、N150 或赛扬处理器的迷你电脑。其中很多都支持 AES-NI，价格与高端 ARM 处理器大致相当。市面上也有一些值得关注的产品；例如，Radxa X4 SBC同时搭载了 N100 和 RP2040。许多厂商都提供无风扇迷你电脑。像 ZimaBoard 这样的公司也推出了一些有趣的产品，例如 ZimaBlade。

功率方面的差异越来越小；似乎较新的 ARM 主板需要 20W 或 30W 的电源，这可能使它们的价格与迷你 PC 的价格相近。至于成本，较新的 ARM 主板需要散热器和风扇，因此，当您添加 SBC、风扇、存储等组件时，您的价格就开始进入迷你 PC 的价格范围了。

很高兴看到各种搭载 ARM 和 RISC-V 处理器的小型单板电脑 (SBC) 可供选择，但到了一定时候，你不得不放弃，说“这个生态系统有很多问题”，然后考虑回归 x86。我不确定自己是否已经完全理解了，但已经快接近了。

**更新 2025-09-11**：我找到了 Pi 4 的高性能加密选项，但受到串行控制台问题的阻碍。

changelog.complete.org

![Melvine's AI Analysis # 31 - ARM Holdings and the AI Revolution: Powering  the Future of Intelligent Computing](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIppQnB9VoaekcKm6bGWu9WVicfQx6WHqaBFb0yxOUCc47Au7REfAGN1hv4VzgwYSuLJFIUNsFlK4w/640?wx_fmt=jpeg&from=appmsg)