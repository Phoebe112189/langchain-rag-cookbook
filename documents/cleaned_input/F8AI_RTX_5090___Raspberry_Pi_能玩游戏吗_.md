---
eid: 649b8794b0de
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:12'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBybic3RFIiaQ3AhYEUr7m9AYkicF8sOEfPC9LjqvIngvkuUxq5Qr6K6mhzw/0?wx_fmt=jpeg)

RTX 5090 + Raspberry Pi：能玩游戏吗？
==============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Scott J. Goldman

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByHOiaV5rzk56jKHkUfxQK7NpPa5HktT4W9CPMQvSUNiaUShlcgch0eWmg/640?wx_fmt=jpeg&from=appmsg)

既然可以给显卡添加单板计算机 (SBC)，为什么还要给台式机添加独立显卡呢？

  

原来，树莓派 5 可以外接 GPU。所以我的第一个问题自然是：它能玩游戏吗？让我们来测试一下，并与一些类似的电脑进行比较。

在这场低端游戏电脑的巅峰对决中，我们将看看哪一台玩游戏性能最好：

### Beelink MINI-S13

*   **CPU：**四核 Intel N150 @ 3.6GHz
*   **内存：** 16GB DDR4
*   **PCIe：** M.2 Gen3 x4

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByrIa5jYyvrUkt7z200dRe9d9NpFgd6ib9sn8yTrXnjqibUKXiaJ3ESsfDw/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByiaw1aKQVFp6llVHRmqsGFdMsb4XRODxzZ65xstbBbBQJSeT1dSeGOUg/640?wx_fmt=jpeg&from=appmsg)

  

它的性能比树莓派 5 更强，但价格相近。而且由于它并非基于 ARM 架构，因此在运行游戏方面也具有潜在优势。

照片中显示的是默认配置（固态硬盘安装在高速 PCIe 插槽中）。为了进行本次实验，我将固态硬盘移至速度较慢的 x1 插槽，并将外置显卡插入速度较快的 x4 插槽。

### Radxa ROCK 5B

*   **CPU：** 8核 RK3588（4× Cortex-A76 @ 2.4GHz + 4× Cortex-A55 @ 1.8GHz）
*   **内存：** 16GB DDR4
*   **PCIe：** M.2 Gen3 x4
*   **另请参阅：**
    
     售后散热器和风扇组合
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByY5Q8Eia2gWk4ib7jum0DfoW5HibsBwfDicBialUq3tvd1OWLpeyt8mib2PTw/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByHULC0TyvFtq9j28PXjpqZzWx5hoLJ35v4Na23pTnTTNmStqzFaSIQg/640?wx_fmt=jpeg&from=appmsg)

  

它和树莓派 5 非常相似（都是 ARM 架构），但额外的核心使其性能更强劲一些。板载的 PCIe 插槽速度也更快。由于 PCIe 插槽将被 GPU 占用，我们将为两块 ARM 开发板都使用USB SSD 。

### 树莓派 5

*   **CPU：** 4核BCM2712（Cortex-A76 @ 2.4GHz）
*   **内存：** 16GB DDR4
*   **PCIe：** M.2 Gen2 x1（通过NVme HAT）
*   **另请参阅：**
    
     售后散热器和风扇组合
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBy8fmy9wbsicXtqPoHvaP1dNL3xicRDJjn0sK6KnJNVkia46vR4jvsWWmEw/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByoQAYgmV75C5wGK0n4BfMvNYswNjZXmzaoiaY7DUnHzpqnNwjicS8Vstg/640?wx_fmt=jpeg&from=appmsg)

  

这就是我们聚集于此的原因。它是业余爱好者的首选单板计算机 (SBC)。可惜的是，它也面临着最大的挑战：核心数较少，PCIe 带宽也明显较低。Pi 5 的 Gen2 x1 插槽速度约为 500 MB/s，而其他机器的 Gen3 x4 插槽速度约为 4000 MB/s，两者相差 8 倍。

### eGPU

我们将使用一款价格相对低廉的OCuLink 扩展坞来搭配我们价格昂贵的显卡。如果您不熟悉这项技术，它本质上是一根 PCIe 延长线，可以让您将显卡插入原本无法安装显卡的电脑中。该扩展坞由独立的电源供电。

本次实验中，我们使用的是 NVIDIA RTX 5090 Founders Edition（32GB 显存）。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByZvNgetgVibWRsFOMpV7sBKSUQDhBXjzGACAuib6zkIXZH3kJ2Sx0dYAg/640?wx_fmt=jpeg&from=appmsg)

OCuLink 电缆插入 M.2 卡，我们将在测试时把该卡插入每台机器中。

在基于英特尔处理器的Beelink机器上，从软件角度来看，这张显卡与普通显卡几乎没有区别。我们可以直接安装NVIDIA的驱动程序。

我们测试的基于 ARM 的计算机存在一些特殊问题（例如缺乏 DMA 一致性、内存对齐要求等），导致它们与大多数 GPU 驱动程序不兼容。幸运的是，@mariobalanca编写了一些补丁 (https://github.com/mariobalanica)，使得驱动程序能够在这些系统上运行。NVIDIA 在其针对 Ampere 架构系统的驱动程序的用户空间部分已经针对内存对齐问题提供了一些变通方案，因此其中一些方案也被沿用。

我已经将驱动程序打包好，您可以在 Ubuntu 或 Fedora 上运行，如果您想自己尝试一下，可以点击这里查看 (https://github.com/scottjg/nvidia-armsbc)。

如果你看到这里仍然不相信这真的有效，这里有一张截图：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByecNgiaLcMKvCnHE6OhVwicVa7djmwrR4tyKzZj6xLFvIxl2zPxeBk0wQ/640?wx_fmt=jpeg&from=appmsg)

  

CPU性能
-----

在开始游戏之前，让我们先来看看这些机器之间的比较。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByA06J9rjgJWR65yMayv1NHovSMpVic8iaMuTPoWWgJMA2JbibHbXUeibaOg/640?wx_fmt=png&from=appmsg)

大多数PC游戏都是为Intel CPU设计的。如果想在ARM架构的处理器上运行这些游戏，就必须使用名为FEX的兼容层。图表不仅显示了机器的原生性能，也显示了在FEX下性能的显著下降。平心而论，FEX是一项了不起的工程成就，但任何模拟都会带来性能损失。

在 FEX 系统下，树莓派 5 的性能似乎与 2008 年的英特尔酷睿 2 四核 Q9650 处理器相差无几。这不太乐观。不过，游戏玩家通常认为，对于大多数游戏来说，只要显卡够好，CPU 性能稍微低一些也无妨。我们肯定会对这种说法进行验证。

游戏
--

我尝试寻找那些内置基准测试功能且能在 FEX 和 Steam 的 Proton 兼容层下运行的游戏，并尽量选择对 CPU 要求不高的游戏。结果发现符合条件的游戏并不多。以下是我尝试过的一些游戏：

### 赛博朋克2077（2020）

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByoPgGWMMVp7bfxeFHZkmSSSGR2DpNjRBDM9yGgHXQyK8gwk245ZOhfA/640?wx_fmt=jpeg&from=appmsg)

是的，信不信由你，`vkcube`这并非你在这个配置下唯一能运行的游戏。通过各种兼容层（FEX、WINE/Proton、DXVK 等），你也可以在树莓派 5 上运行《赛博朋克 2077》。上面的截图是在 1080p 分辨率和超高光线追踪画质设置下运行的。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBy5ptBNya4rJlQb8QWvdOSduPv4wmIqaTe6scYx57o0AyiaKQF6XyhovA/640?wx_fmt=png&from=appmsg)

这款游戏在Beelink机器上可以运行，但需要降低一些设置。由于它是Intel平台的机器，为了方便后续测试，我还特意在Windows系统上测试了一下。通常来说，即使开启了所有兼容层，Linux系统下的游戏速度也会更快，但在这个例子中，在较低的设置下并非如此。

这些游戏对CPU的要求非常高，在低端CPU上表现不佳。我觉得在普通游戏PC上可能影响不大，但在这里，每一帧都至关重要，而且WINE提供的所有抽象层并非完全没有开销。

可惜的是，树莓派的帧率勉强超过 15 FPS，但在 ROCK 5B 上，低画质下勉强可以玩。当然，我不确定 22 FPS 的游戏体验会如何。

### 毁灭战士：黑暗时代（2025）

这款游戏不支持FEX，所以我没能收集到完整的基准测试数据。它的反作弊机制太复杂，无法正确模拟。

然而，该基准测试确实提供了一个独特的视角，让我们得以了解这些低功耗 PC 所面临的挑战。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBypNfib8eRAtOzg8S3yViawib7Nz76XibIkQyRbzo8Pl7ibrPhiall3mPxlEwA/640?wx_fmt=jpeg&from=appmsg)

你可以在这里看到它在Beelink上的运行情况。GPU在4K分辨率下处理超高画质帧数时表现非常出色，但CPU却捉襟见肘。你可以看到GPU几乎可以处理90帧，但由于CPU的瓶颈，整体帧率始终无法突破30帧。这就是主要问题所在。

### 异形：隔离 (2014)

我接下来想到，或许如果我们回到十年前，运气会更好。这款游戏实际上自带 Linux 版本。可惜的是，Linux 版本没有内置基准测试工具，所以我用 Proton/WINE 运行它。我还发现，从那以后，所有游戏在 ARM 主机上都会立即崩溃，所以我运行游戏时都`PROTON_USE_WINED3D=1`切换到了 OpenGL 渲染器。

对于不熟悉的人来说：DXVK 将 DirectX 调用转换为 Vulkan，而 WineD3D 则将其转换为 OpenGL。GPU 驱动程序在 ARM 架构上运行时，其 Vulkan 实现似乎在 FEX 下运行时存在一些问题，而 OpenGL 则避免了这些问题。如果您尝试复现此问题，请注意这一点。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByWXNM5ib4YgjdZPUxgwLgso2deZJJj3jCMEqQNGDpDTB09BgYV6TYLzA/640?wx_fmt=jpeg&from=appmsg)

说实话，以现在的标准来看，这游戏画面并不算好，即使是最高画质也一样。不过，它的光影效果确实不错。我承认我从来没真正玩过这游戏，所以没法评价它好不好玩。我只是运行了一下基准测试工具。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByiaWHA7eNMibg7QnJoWPhPQiaSI20tsZwdCV48esD3OKxibtyCSOUrsTYUQ/640?wx_fmt=png&from=appmsg)

我最初在 Beelink 上测试了这款游戏，感觉很有潜力。CPU 占用率相对较低。在 ROCK 5B 上似乎也能流畅运行，平均帧率达到 23 FPS。不过在树莓派上就不太确定了，帧率只有 15 FPS。

### 杀手：赦免 (2012)

好吧，好吧。我们已经知道树莓派的性能与 2008 年的 PC 相当，所以我想，让我们再往前推几年吧。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBy2n02Jk4ZdGsmrBBv2N22FekvNeK4AfL32h7mzg9ZpqSEicGfkicibjlsQ/640?wx_fmt=jpeg&from=appmsg)

这次窗口模式没能正常工作，但我保证它确实是在树莓派 5 上运行的。你可能从帧率计数器就能看出来。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBy4p8GFFYibw6Sbib4PP9ywzZgVMxPohbuX1f3Ms8dGMIEqUYZPvib6dpiag/640?wx_fmt=png&from=appmsg)

我认为，就这些 ARM 机器而言，它的性能基本上无法使用。

话虽如此，Beelink 在这款游戏中确实表现出色。Windows 系统下的性能也远超 Linux 系统。不过，两种系统下都能流畅运行。

说实话，我对此有点摸不着头脑。在 ARM 主机上不应该出现这么严重的问题。感觉像是性能方面的 bug，但很难说问题出在协议栈的哪个环节。唉。

### 正当防卫2试玩版（2010）

好的，那我们再往前追溯_几年_。幸好，这个演示版是免费的。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByH4eTj6oGUQMbeosEsiamSsNskJucnQkVibsShuhsRibibH8NXHG8lS78aA/640?wx_fmt=jpeg&from=appmsg)

还记得我之前说过，为了让这些游戏在 ARM 架构上运行，我必须禁用 DXVK 吗？在 Intel Windows 系统上，我反而必须启用 DXVK，因为游戏一启动就崩溃了。真奇怪。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBydIWq8gJsSAw0f0RujPLPhMJGibdibFOJw0FZdP06etWtjJOXmlcQknWw/640?wx_fmt=png&from=appmsg)

树莓派 5 平均帧率接近 40 FPS。2010 年是属于我们的一年！Windows 系统仍然占据主导地位。不过，由于 Beelink 的 Linux 系统和 Windows 系统现在都使用 DXVK，所以两者的性能差距更小了。

### 传送门2 (2011)

运行完这些程序后，我很好奇想试试《传送门2》。Valve是Proton和FEX的维护公司，你可能会觉得他们应该已经针对自家游戏优化过了。而且这款游戏也足够老了，很可能在树莓派上就能流畅运行。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJJBM8xafeeNE5gdSRA2TBy4fSEZKvU1D1Zcl0LH56WichnVPlpUNa9k7iblKiaTS2ZQUtV7J41jNgew/640?wx_fmt=jpeg&from=appmsg)

遗憾的是，《传送门2》本身并没有内置基准测试工具。不过，它确实有一个`timedemo`功能，可以录制自己的游戏过程，然后回放作为基准测试。我随机选择了一个关卡并进行了录制，然后在测试系统上运行了这段视频。由于游戏有原生版本，所以我同时测试了原生版本和Proton/WINE版本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByd8XlfibPdRmRbib27skibR7LgzXqOkywdad0YYA4FJSdy6yRIV59ahKBw/640?wx_fmt=png&from=appmsg)

现在我们有了原生 Linux 版本可以对比，它终于把 Windows 远远甩在了后面。最重要的是，树莓派 5 可以以 4K 分辨率流畅运行这款游戏，帧率远超 60 FPS。

所以我现在可以一本正经地说，用树莓派 5 玩 4K 游戏是完全可行的，当然，前提是它要配一块价格大约是树莓派 5 十倍的显卡。说真的，可能任何低端显卡都能胜任。反正我们也没能完全发挥出 5090 的性能。

功耗
--

这些机器的功耗也比较低。不过对于游戏电脑来说，我不太确定这一点有多重要。不用的时候直接关机就行了。话虽如此，游戏电脑的CPU即使在完全空闲状态下也可能消耗20-50瓦的功率。

为了进行这些测量，我分别测量了待机功耗和运行《赛博朋克4K超高清光线追踪》基准测试期间的平均功耗，测量点均为交流电源插座。这里只测量CPU功耗，不包括GPU功耗，因为我们主要比较的是CPU。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJJBM8xafeeNE5gdSRA2TByFDFnUlR27wOMMdlWVNmcHv2GflzJnIicOlSGEaXMeSsEuBvnGv7ocDg/640?wx_fmt=png&from=appmsg)

即使在高负载下，Pi 5 的功耗也低于 9W，而 Beelink 在基准测试中功耗接近 30W。一种解释是，Beelink 在游戏中的性能远超 Pi 5，其功耗也与之成正比。

换个角度来看，如果基于 ARM 的机器没有被 x86 的模拟所束缚，那么与 Intel CPU 相比，它们的每瓦性能可能会好得多。

结论
--

那么，树莓派 5 配上 RTX 5090 显卡能玩游戏吗？理论上来说，可以。但你会想这么做吗？可能不会。

*   **现代游戏（2020 年及以后）：**很可能无法运行。FEX 下的 CPU 性能下降非常严重。即使在最低的 720p 设置下，《赛博朋克 2077》在树莓派 5 上的平均帧率也勉强达到 16 FPS。
*   **2010 年左右的游戏：**如果你想玩一些老游戏，可能勉强可以。而且你可能也不需要像 5090 这样强大的显卡。

如果你真的想玩游戏，Beelink 无疑是最佳选择。虽然它的性能仍然很差，但价格便宜，原生支持 x86 架构，而且只要设置得当，在我测试过的所有游戏中都能达到 50 帧以上。在大多数 WINE/Proton 运行的游戏中，Windows 的性能始终优于 Linux，所以你最好还是直接在上面安装 Windows 系统。

在大多数基准测试中，ROCK 5B 略胜 Raspberry Pi 5 一筹，但优势并不明显。额外的核心和 PCIe 带宽似乎不如 FEX 模拟造成的原始性能损失那么重要。即便如此，它确实让某些游戏从勉强能玩提升到了勉强能玩。

鉴于ARM架构目前的发展势头强劲（Valve即将推出ARM VR头显，NVIDIA据传也将很快推出搭载NVIDIA GPU的SoC），我认为未来的平台优化会更好，在ARM架构上运行Linux游戏也更有可能成为现实。遗憾的是，目前我并不建议将你那块价格不菲的显卡硬塞到廉价的单板计算机（SBC）上，除非只是为了写一篇有趣的博客文章。