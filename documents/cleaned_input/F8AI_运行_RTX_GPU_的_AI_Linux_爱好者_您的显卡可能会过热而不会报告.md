---
eid: 31224e04a084
is_stale: false
matched_chains:
- core:NVIDIA
- storage:GDDR6
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWgl3ibakViciaBf2EJ4sfu5fqNGkG2zbbStU47icOTDOFdWCsbKfESkbCLhQ/0?wx_fmt=jpeg)

运行 RTX GPU 的 AI Linux 爱好者，您的显卡可能会过热而不会报告
========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我上周意识到我的 3090 运行得太热了，但我甚至没有意识到这一点。

这种情况持续了近 6 个月，因为 Nvidia 的 Linux 驱动程序不公开 VRAM 或结点温度，所以我无法正确监控我的 GPU。顺便说一句，这些组件的节流极限是 105°C，这个温度太高了，不利于健康。

在网上查找，Nvidia 论坛上有一篇关于此问题的3 年前的帖子，积累了超过 350 条评论和 85000 次浏览。不幸的是，没有什么好结果。

作为回应，有人创建了https://github.com/olealgoritme/gddr6，它通过“直接 PCIe 读取”访问未记录的 GPU 寄存器来获取 VRAM 温度。很好。

但即使 VRAM 温度现在得到控制，可怜的 GPU 仍然会在繁重的 AI 工作负载下崩溃。也许是结温太高了？好吧，我怎么知道呢？

幸运的是，有人分叉了之前的项目并添加了结点温度读数：https://github.com/jjziets/gddr6\_temps。但是它无法编译，而且对于普通人来说似乎太复杂了。

因此上周末我从那个 repo 中获得了灵感并做了这个：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL8swKyxnQ8agGVyXXtFHWgzlBYicKH89FxgFVlPKsIrn3yBurrn8ftpplicf1pPun4YxlYtTTQFiasQ/640?wx_fmt=png&from=appmsg)

https://github.com/ThomasBaruzier/gddr6-core-junction-vram-temps

这是一个小型 CLI 程序，用于读取所有温度。所以您现在知道您的卡是否正在烧坏！

有趣的是，我的确实如此，温度大约为 105-110°C...显然我的卡有问题，我必须改日再把它拆开，但是以这种方式了解这一点真是太愚蠢了。

\---

如果您发现您的 GPU 也过热，这里有一个快速教程来限制它的功率：

    # 获取哪个 GPU ID 对应哪个 GPU

要指定所有 GPU，您可以删除`-i "$gpu_id"`

请注意，所有这些修改都会在重启时重置。

\---

我希望这个小故事和工具能够对你们中的一些人有所帮助。

保持冷静！

https://www.reddit.com/user/TyraVex