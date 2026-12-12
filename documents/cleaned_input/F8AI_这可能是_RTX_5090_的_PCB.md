---
eid: 55fc8c6f96a8
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9QggUY7SyeQuPSZQrsK7tNUk7WIlTKARuzJlWYGznatvO3thicTkNJWg/0?wx_fmt=jpeg)

这可能是 RTX 5090 的 PCB
===================

原创 a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9g67aDMslednH8ToIlgDwWaw1tBm9sybsZQLucqibic5V3DpZhJPcricXw/640?wx_fmt=png&from=appmsg)

超过 40 个电容器、16 个 GDDR 模块和一块巨大的 PCB。据称，上图展示了 NVIDIA 下一代旗舰游戏机型 GeForce RTX 5090 的设计。该图片是在 Chiphell 论坛上分享的，该论坛以类似泄密的记录而闻名。

由于 PCB 比标准 PCB 大得多，因此几乎可以肯定该卡是定制版本。它延伸到四个显示连接器之外，并且没有明显的 NVIDIA 标记。没有 NVIDIA 品牌表明这既不是 Founders Edition。但是 PCB 似乎带有 PG145 板，这是 NVIDIA 的参考设计。

GDDR 内存的布局似乎与之前泄露的设计相符。如前所述，布局类似于“Android”图形，每侧有五个模块，顶部有四个，GPU 下方有两个。总共有 16 个模块，可能允许配置 32GB、48GB 或 64GB，具体取决于使用 2GB、3GB 还是 4GB 模块。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9uReGkaa8enmNibLRUUWVL67lnXwNoTS4m07s6vHqQe8afgibia09bS6RQ/640?wx_fmt=png&from=appmsg)

据其他泄密者称，NVIDIA GeForce RTX 5090 预计将采用 GB202 GPU，据报道其尺寸为 24×31 毫米，封装尺寸为 63×56 毫米。看来封装尺寸匹配。PCB 只有一个电源连接器，因此很可能是 12V-6×2 连接器。

  

值得注意的是，上部 PCB 实际上是垂直反转的。HXL 将两个 PCB 放在一起，这显示了它可能看起来像：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9zhcd4nvMbDLQWVjRntIsibXibBl07vxL6MNRROktnPCfvYT80Jy43RTQ/640?wx_fmt=png&from=appmsg)

仔细观察 PCB 标记可确认这确实是基于 PG145 板 (GB202) 的 PNY 型号：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIDt3rJ1Tn8t6DVvRACyyu9J8S80nquOcSncSg2ZBiaqMmO0xT2bLFDKfCcZ3gRvZvHVF8MyoufBsg/640?wx_fmt=png&from=appmsg)

该卡还明显采用了 PCIe 5.0 接口，其独特的图案很容易辨认。换句话说，GPU 大小、PCIe 插槽和 GDDR 布局与之前泄露的信息一致，表明这确实是 RTX 5090 PCB。