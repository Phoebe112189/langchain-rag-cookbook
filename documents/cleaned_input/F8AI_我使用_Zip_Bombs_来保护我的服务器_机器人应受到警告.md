---
eid: 1886740c663f
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKlw7XJNme9xUKbSQQmK1tUo1oMczngsMyD46F44rGgjdGlf616ic5egBfrRm6oa9rzjcC0ia3fVCGg/0?wx_fmt=jpeg)

我使用 Zip Bombs 来保护我的服务器：机器人应受到警告
===============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKlw7XJNme9xUKbSQQmK1tU6UjSmGqia6QPJpibdrU6l9vQCEuHLH0icbQxpuokEgF57t4MdIbxnmbmQ/640?wx_fmt=png&from=appmsg)

网络上的大部分流量来自机器人。这些机器人大多用于发现新内容。例如 RSS 订阅阅读器、抓取内容的搜索引擎，或者如今为 LLM 提供内容支持的人工智能机器人。但也存在恶意机器人。这些机器人来自垃圾邮件发送者、内容抓取者或黑客。在我以前的雇主那里，一个机器人发现了 WordPress 的一个漏洞，并在我们的服务器中插入了一个恶意脚本。然后，它将服务器变成了一个用于 DDOS 攻击的僵尸网络。我的早期网站之一就因为机器人生成垃圾邮件而完全从谷歌搜索结果中下架。后来，我不得不想办法保护自己免受这些机器人的侵害。就在那时，我开始使用 zip 炸弹。

Zip 炸弹是一种相对较小的压缩文件，但它可以扩展为非常大的文件，从而压垮机器。

早期在网络上开发的一个功能是使用 gzip 进行压缩。由于互联网速度慢且信息密集，其理念是在传输数据之前尽可能地压缩数据。因此，一个由文本组成的 50 KB HTML 文件可以压缩到 10 KB，从而节省 40 KB 的传输空间。在拨号上网的情况下，这意味着下载页面只需 3 秒，而不是 12 秒。

同样的压缩技术也适用于 CSS、JavaScript 甚至图像。Gzip 快速、简单，并能显著提升浏览体验。浏览器发出 Web 请求时，会包含标头，告知目标服务器其支持压缩。如果服务器也支持压缩，则会返回预期数据的压缩版本。

    Accept-Encoding: gzip, deflate

爬取网络的机器人也支持此功能。由于它们的任务是从网络各处获取数据，因此它们会使用压缩来最大化带宽。我们可以充分利用此功能。

在这个博客上，我经常会遇到扫描安全漏洞的机器人，而我通常都会忽略它们。但当我检测到它们试图注入恶意攻击或探测响应时，我会返回 200 OK 响应，并向它们发送 gzip 压缩包。我接收的文件大小从 1MB 到 10MB 不等，它们很乐意接收。大多数情况下，即使它们接收了，我也再也没有收到任何消息。为什么？因为它们在接收文件后就崩溃了。

    Content-Encoding: deflate, gzip

实际情况是，他们收到文件后，读取文件头，发现这是一个压缩文件。于是他们尝试解压这个 1MB 的文件，寻找所需的内容。但文件不断膨胀，直到内存耗尽，服务器崩溃。1MB 的文件解压后变成了 1GB。这足以摧毁大多数机器人。不过，对于那些不停歇的烦人脚本，我会给他们提供 10MB 的文件。这个文件解压后变成了 10GB，脚本瞬间就被干掉了。

在告诉你如何制作 Zip 炸弹之前，我必须先警告你，你的设备可能会崩溃甚至被毁。继续操作需自行承担风险。以下是制作 Zip 炸弹的方法：

    dd if=/dev/zero bs=1G count=10 | gzip -c > 10GB.gz

该命令的作用如下：

1.  `dd`：dd命令用于复制或转换数据。
2.  `if`：输入文件，指定`/dev/zero`产生无限零字节流的特殊文件。
3.  `bs`：块大小，将块大小设置为 1 千兆字节 (1G)，这意味着 dd 将一次以 1 GB 的块读取和写入数据。
4.  `count=10`：这告诉 dd 处理 10 个块，每个块大小为 1 GB。因此，这将生成 10 GB 的零数据。

然后，我们将命令的输出传递给 gzip，它会将输出压缩成 10GB.gz 文件。在本例中，生成的文件大小为 10MB。

在我的服务器上，我添加了一个中间件，用于检查当前请求是否恶意。我设置了一个黑名单 IP 地址列表，这些 IP 地址会反复尝试扫描整个网站。我还设置了其他启发式方法来检测垃圾邮件发送者。许多垃圾邮件发送者会尝试向某个页面发送垃圾邮件，然后再回来查看垃圾邮件是否已经到达该页面。我使用以下模式来检测它们。它看起来像这样：

    if (ipIsBlackListed() || isMalicious()) {    header("Content-Encoding: deflate, gzip");    header("Content-Length: "+ filesize(ZIP_BOMB_FILE_10G)); // 10 MB    readfile(ZIP_BOMB_FILE_10G);    exit;}

就这些。我唯一的代价就是现在有时需要提供 10MB 的文件。如果我的文章要火，我会把它压缩到 1MB，效果一样好。

还有一点，Zip 炸弹并非万无一失。它很容易被检测到并规避。毕竟，你只能读取部分内容。但对于那些盲目爬取网页、扰乱服务器的不熟练机器人来说，Zip 炸弹已经足够保护你的服务器了。