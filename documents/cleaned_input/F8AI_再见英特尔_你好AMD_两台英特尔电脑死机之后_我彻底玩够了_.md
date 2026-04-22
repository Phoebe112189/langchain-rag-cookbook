---
eid: df44f7aebbbe
is_stale: false
matched_chains:
- core:CUDA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubKuEbRJzRZbKmfSgKHocG0dH9am5dmLD2vaFlwKq5Z5hOeV5cQ6eKOA/0?wx_fmt=jpeg)

再见英特尔，你好AMD！两台英特尔电脑死机之后，我彻底玩够了。
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我那台高端 2025 Linux PC上的英特尔 285K CPU**又**坏了！😡 值得注意的是，这颗 CPU 是三月份坏掉的原版 285K 的替换品。在我浏览了我常去的电子产品商店里关于英特尔 CPU 的评测后，我发现很多评测都提到了 CPU 的替代品，英特尔现在的 CPU 实在不稳定 😞。所以，我打算未来几年放弃英特尔 CPU，转而购买 AMD 锐龙 9950X3D CPU。

发生了什么？或者：批量作业导致死亡？
------------------

7 月 9 日，我开始尝试使用布局解析器和tesseract将一组扫描的纸质文件从图像转换为文本。

我预计将此任务卸载到 GPU 上会大幅提升速度，因此尝试使用CUDA构建布局解析器。通常情况下，在NixOS上无需自行编译软件，但 CUDA 并非免费，因此默认的 NixOS 缓存不支持使用 CUDA 编译软件。（提示：启用Nix 社区缓存，它也包含预构建的 CUDA 包！）

这次漫长的编译尝试失败了，并出现了一个奇怪的症状：我去上班了，过了一会儿，我的电脑就无法通过网络访问了，但风扇却一直以 100% 的速度旋转！😳 起初，我怀疑是 Linux 的一个 bug，但现在我认为这是 CPU 不可靠的第一个迹象。

当 CUDA 构建失败时，我改为运行批处理作业，而不启用 GPU 卸载。这大约耗时 4 个小时，功耗持续约为 300W。您可以在以下 CPU 使用率图表中看到：![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubE0qkYaYesuvQalwaG7pl3iaGdCB5icDEpUSGRaPFSic3Jt9oRy7qaj9Xg/640?wx_fmt=png&from=appmsg)

9日晚，电脑似乎仍能正常工作。

但第二天，当我像往常一样想把电脑从挂起到内存模式唤醒时，它却无法唤醒。更糟糕的是，即使拔掉电源线，等了几秒钟，按下电源键也没有任何反应。

后来我诊断出问题出在主板和/或CPU上。电源、内存和磁盘都使用不同的硬件。我最终把CPU和主板都退回去了，因为我无法进一步诊断到底是哪个坏了。

需要说明的是：我并不是说批处理作业搞坏了CPU。电脑早上就已经出现异常了。但批处理作业可能是导致问题发生的真正原因。

不，这不是热浪
-------

Tom's Hardware 最近报道称，“欧洲创纪录的热浪导致气温升高，英特尔 Raptor Lake 崩溃的次数也在增加”，这促使一些人将此归咎于欧洲普遍缺乏空调。

但这次，我在工作进行到一半的时候（大约下午4点）确实**打开了空调**，当时我注意到房间开始变热了。温度曲线如下：![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubDuwfCT1tNel2EzYKm6icg3ibkdBMMoKCBI6kSsODY1ebS3wfwNC6eKfw/640?wx_fmt=png&from=appmsg)

我认为 25 到 28 摄氏度是计算机的正常温度。

我还仔细检查了 CPU 温度（大约 100 摄氏度）是否过高，但结果并非如此：Tom's Hardware 的这篇文章显示的温度甚至更高，而英特尔规定的最高温度是 110 摄氏度。所以，在“仅”100 摄氏度的温度下运行几个小时应该没问题。

最后，即使英特尔 CPU在高温下容易_崩溃，但它们__永远不会损坏_。

买哪款 AMD CPU？
------------

我想要最快的 AMD CPU（用于台式机，而不是服务器），目前是锐龙 9 9950X，但也有带 3D V-Cache 的锐龙 9 9950X **3D**版本。根据具体用例，带或不带 3D V-Cache 的版本速度更快，请参阅Phoronix 上的对比。

最终，我选择了 9950X3D 型号，不仅因为它在许多基准测试中表现更好，还因为 Linux 6.13 及更新版本允许您控制是否优先选择具有更大 V-Cache 或更高频率的 CPU 内核，这听起来像是一个有趣的功能：通过更改此设置，也许人们可以看到某些工作负载对额外缓存的敏感程度。

除了CPU，我还需要一块新的主板（适用于AMD的AM5插槽），但其他所有组件我都保留了下来。最终我选择了华硕TUF X870+主板。我通常注重主板的低功耗，所以我特意选择了X870主板而不是X870E主板，因为X870E有两个芯片组（两者都很耗电，需要散热）！考虑到这次硬件更换的背景，我也很喜欢TUF系列对耐用性的重视……

表现
--

AMD 9950X3D 的性能似乎比 Intel 285K 略好一些：

工作量

12900K (2022)

28.5万（2025年）

9950X3D (2025)

构建 Go 1.24.3

≈35秒

≈26秒

≈24秒

gokrazy/rsync 测试

≈0.5秒

≈0.4秒

≈0.5秒

gokrazy Linux 编译

3分13秒

2分7秒

1分56秒

如果你好奇的话，每个工作负载使用的命令是：

1.  `cd src; ./make.bash`
2.  `make test`
3.  `gokr-rebuild-kernel -cross=arm64`

（我没有包括 gokrazy UEFI 集成测试，因为我认为存在不相关的差异，阻止将我的旧结果与当前测试的运行情况进行比较。）

功耗
--

在我的高端 2025 Linux PC中，我解释说我选择 Intel 285K CPU 是因为它的空闲功耗较低，有些人怀疑 AMD CPU 在这方面是否真的更差。

在 3 台不同的 PC 之间切换后，但外围设备相同，我现在可以回答顶级 CPU 在功耗方面有何差异的问题！

我从几天的使用情况中选择了几个具有代表性的时间点功率值：

中央处理器

主板

空闲功率

显示器空闲时电源

英特尔 12900k

华硕 PRIME Z690-A

40瓦

60瓦

英特尔285k

华硕 PRIME Z890-P

46瓦

65瓦

AMD 9950X3D

华硕 TUF GAMING X870-PLUS WIFI

55瓦

80瓦

观察两个典型的夜晚，以下是英特尔 285K 的功耗：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDub9LAZZE0TVD0dcmJYMKqZW2XicR0l3smq3OibWNwvWWOyQvhTOZjLRRKA/640?wx_fmt=png&from=appmsg)

...这是相同的 PC 设置，但使用 AMD 9950X3D：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubPz2CV0xbT0OsUrG85ljicPbNfCoUgYW0dlQl9OE3qGBhLaARUNpzJ7Q/640?wx_fmt=png&from=appmsg)

我总体的印象是，AMD CPU 在各方面都具有更高的功耗：基线更高，峰值更高（峰值消耗），并且峰值出现的频率更高/持续时间更长。

查看我的电能表统计数据，对于一个两人家庭，使用电磁炉做饭，我通常每天消耗大约 9.x 千瓦时电。

将我的 PC 从 Intel 换成 AMD 之后，每天的耗电量为 10-11 千瓦时。

结论
--

我开始购买英特尔 CPU，因为它们能让我组装出高性能电脑，完美运行 Linux，而且噪音很小。多年来，我一直遵循着这个原则：

*   早在 2008 年，我就购买了一款装在台式机箱中的移动英特尔 CPU（德语文章）。
*   然后，在 2012 年，我可以为我的 Linux PC 购买普通的英特尔 CPU（i7-2600K），因为它们在节能方面已经有了很大的进步。
*   这些年来，我买了一台 i7-8700K，后来又买了一台 i9-9900K。
*   这个公式最后一次对我起作用是在我的 2022 高端 Linux PC 上。

一方面，我有点难过这个时代的结束。另一方面，自从我早期的一台电脑上装了 AMD 的 K6 CPU 以来，我就一直对 AMD 情有独钟，事实上，我一直都在购买 AMD CPU（例如，我那台基于 Ryzen 7 的迷你服务器）。

也许 AMD 可以在即将推出的型号中进一步改善其空闲功耗？而且，如果英特尔能够坚持足够长的时间，也许他们能够再次稳定其 CPU 设计？我当然希望看到 CPU 市场上出现一些竞争。

michael.stapelberg.ch

![Intel CHIP "Dead Inside" Funny Parody Laptop  Sticker/Decal-Waterproof-Laptop/Binder/Bumpersticker : Amazon.ca:  Electronics](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKADbicBO7NNKxnTBcH5lDubmNoKiaj8icr98LLW6oicCdNwH1BDWnuiaTk10jpnqZDrDD5y0Kct5W7ZEw/640?wx_fmt=jpeg&from=appmsg)