---
eid: a1b2c4c866a8
is_stale: false
matched_chains:
- core:DGX
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQg2GEQmgjKFnT65PnvbVBiabpclQM7EicOXAgTAuzLU6IhNIMdFVHwaf8A/0?wx_fmt=jpeg)

逆向工程 Solos 智能眼镜
===============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

背景
--

在如今仅支持音频的人工智能智能眼镜问世之前，我们偶尔会看到一些公司发布带_显示屏_的智能眼镜，但通常宣传力度不大，收效甚微。Solos 智能眼镜就是一个例子。这款眼镜于 2018 年发布，目标客户是骑行者和跑步者。该公司本身是从 Kopin 剥离出来的，Kopin 几十年来一直致力于为电子取景器和军用/工业抬头显示器 (HUD) 制造微型显示器。据我所知，这款眼镜发布时的售价为 500 美元，并没有取得太大的成功。

由于销量不佳，我得以在 eBay 上以 30 美元的价格买到一副全新的。现在，Solos 仍在生产智能眼镜，尽管他们已经像世界上其他公司一样，转向了纯音频 AI 眼镜。我给客服发了邮件，要求提供相关文档，但他们却非常谨慎（他们不想告诉别人如何使用你 7 年前推出的产品），除了给我配套应用的 APK 之外，什么也没做。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgia25byMqw3D2pYjk4VCAxrJl22VBibspMuRCIu7JXg8kdGxLRzCECOCg/640?wx_fmt=png&from=appmsg)

我在骑行时试用了这款应用。正如你在上面我链接的评论中看到的，这款眼镜会在骑行过程中循环显示多个信息屏幕，我觉得这种方式相当好用。它也有导航功能，但似乎出现了“bitrot”（误报）……它总是提示我偏离了路线，需要重新计算路线，然后当我到达目的地时，它会一遍又一遍地提示“您已到达”，直到我关掉它。

是的，你可以取下有点傻乎乎的黄色塑料镜片：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgR4PfmYqxrXKscZibpee0dEV197cJ4libnibiamlvTyxuGeyoFaahMnTLpw/640?wx_fmt=png&from=appmsg)

反正我其实并不需要可穿戴自行车码表，所以我开始琢磨怎么破解它们。我为什么感兴趣？因为我对可穿戴计算设备的显示器很感兴趣，而且它们既便宜又_无线_。

蓝牙捕获
----

我猜想这款眼镜可能没有运行太多内置软件，而是通过蓝牙从智能手机应用程序接收位图或矢量图形。幸运的是，你可以在 Android 系统中捕获蓝牙流量：

1.  在手机上启用开发者选项。
2.  在开发者选项菜单中，打开“启用蓝牙HCI监听日志”
3.  重新启动蓝牙，连接设备，做一些事情。
4.  关闭蓝牙，关闭监听日志选项。
5.  通过 USB 插入电脑，在手机上启用 USB 调试，运行`adb bugreport android_bugreport`
6.  解压缩结果`android_bugreport.zip`并查看`android_bugreport/data/misc/bluetooth/logs`；应该有一个可以在 Wireshark 中打开的文件。

分析
--

经过一番探索，我发现了一个看起来很像的模式。手机会发送一个以 1d60 开头的大数据包，然后是几个数据包，接着是短暂的停顿，然后是另一个以 1d60 开头的序列：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgIUCpYxLRDVScHRYXDUib0WAl1iacwA5cOxS6IV5YqBHVcE7y0q9gkpHQ/640?wx_fmt=png&from=appmsg)

我发现，如果我把这些有效载荷保存到一个文本文件中，我实际上可以用一小段 Python 脚本通过蓝牙重放它们，眼镜确实会重新显示我之前看到的内容！好吧，显然里面肯定有图像数据。

我分离了其中一个序列的前一百个字节并开始仔细查看：

    1d60050000001c4c000002000000010000000000ac01f000ff0000ad0000ff0000ad0000ff0000ad0000ff0000ad0000ff00

首先引人注目的是后半部分的重复序列`ff0000ad0000`。这个模式实际上重复了好几次，然后开始发生变化。我看到的输出是一个黑屏，上面有彩色文本和简单的图表，所以我假设`0000`代表黑色。我创建了一个具有相同标头但重复的新数据包`ff5555adcccc`，然后在屏幕左侧看到青色，右侧看到橙色。经过进一步检查，很明显这`ff0000`意味着“255 个像素的 0x0000（黑色）”和`ad0000`“173 个像素的 0x0000”。它是指定像素数的游程编码，然后是 RGB 5:6:5（小端）颜色。

检查标题，我认为它分解如下：

*   `1d60`：表示命令开始的神奇数字。
*   `05000000`：不清楚，可能是选择了一种绘图模式。我还看到了`0a00`、`0240`和，`0310`但它们后面的像素数据类型不一样。
*   \` `1c4c0000`：小端表示，表示紧随此标头之后的 RLE 编码图像数据的字节数。奇怪的是，只有当我将实际长度除以二时，它才能正常工作……
*   `02000000010`：不清楚，但这对所有具有 RLE 数据的数据包都是一样的，这里的值也相同。
*   `00000000`：我相信这是一个 x,y 偏移量，用于指示绘制的起始位置。全零表示从左上角开始，但该应用似乎喜欢在顶部绘制一个包含时间和电池电量的状态栏，然后刷新下方一个较小的框来显示仪表。我看到的值`45001200`与其他数据包中的值类似，偏移量为 69,18。
*   `ac01f000`：要遵循的 RLE 数据的 x,y 尺寸，在本例中为 0x01ac（428）乘以 0x00f0（240），这是显示器的分辨率。

唯一让我困惑的是长度字段。如果我要发送 0x20 字节的图像数据，实际上需要在该字段中填入 0x10。我在抓包中看到，他们会先发送例如 0x20 字节的数据，然后再重新发送两次完全相同的数据包序列。我不知道具体原因。

驱动显示器
-----

经过一些实验，我想出了以下 Python 脚本，它将读取任意数量的 428x240 图像文件（指定为命令行参数），对它们进行 RLE 编码，并在每张图像文件之间暂停 2 秒的情况下将其发送到设备：

    import bluetoothimport binasciiimport timefrom PIL import Imageimport sysdef get_rle(inputfile):    img = Image.open(inputfile).convert(mode="RGB",dither=Image.Dither.NONE)    count = 0    last = ""    s = ""    for y in range(240):        for x in range(428):            red, green, blue = img.getpixel((x, y))            red = red >> 3            green = green >> 2            blue = blue >> 3            rgb16 = ((red << 11) | (green << 5) | blue)            color = (0xffff & rgb16).to_bytes(2, 'little').hex()            if last == "":                last = color            if (last != color) or count == 0xff:                v = f'{count:02x}{last}'                s = s + v                count = 0            last = color            count = count + 1    return sbd_addr="cc:78:ab:59:6a:2b"port = 1sock=bluetooth.BluetoothSocket(bluetooth.RFCOMM)sock.connect((bd_addr, port))for arg in sys.argv[1:]:    # get the image string    img = get_rle(arg)    # break it up into chunks for shipping over bluetooth    chunk_size=900    imgchunks = [ img[i:i+chunk_size] for i in range(0, len(img), chunk_size) ]    for index, chunk in enumerate(imgchunks):        if index == 0:            length=(len(img)//2).to_bytes(4, 'little').hex()            print(length)            chunk = f'1d6005000000{length}02000000010000000000ac01f000' + chunk        sock.send(binascii.unhexlify(chunk))    time.sleep(2)

（我并不声称自己是一名优秀的 Python 程序员）

我发送了一张简单的图片来展示家里的现状：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQgtF5rEGNhD4uXXciaFYY1ibq2uKOLq2qucjD7nDQ2jOXiafbvlurW1DfYQ/640?wx_fmt=png&from=appmsg)

然后我尝试加载一张真正的照片。传输这么多数据需要一点时间，但效果出奇地好：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLMvX0cr0omOb1l9KEZlUQg7Y8skiaICGJJAapQjUzOnzurbunARgQZ9ERPPCPbcq4BbPVwd6iaGoUg/640?wx_fmt=png&from=appmsg)

如果您想做一些有用的事情，您只需运行`while true; python client.py /tmp/hud/*.png; sleep 1; done`并让 cron 脚本生成放入其中的图像即可`/tmp/hud`。

结论和后续步骤
-------

我已经让设备可以显示任意图像。仅凭这一点就足以显示一些有用的信息：电子邮件的主题行、天气预报、家庭网络服务的正常运行/宕机状态等等。我只需要设置管道来生成显示这些信息的图像，并按照合理的顺序推送它们。我上面展示的简单 bash 循环实际上是一个很好的开始！

最好的部分是，它是非破坏性的：只要我再次将眼镜与手机配对，我就可以打开应用程序并在骑自行车或跑步时使用它。

该设备还配备了麦克风和扬声器，这对于可穿戴系统来说可能是一个有用的补充（尽管我现在戴着一个蓝牙耳机来连接麦克风和扬声器就很满意了）。当我将眼镜与笔记本电脑配对时，音频设备并没有显示出来，但它们在我的安卓设备上就像普通耳机一样，这意味着我可能需要发送一个命令来打开它们。

John Floren