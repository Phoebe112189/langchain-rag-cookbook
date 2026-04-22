---
eid: d3a521b1aa6b
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:B200
- core:GB200
- core:NVLink
- storage:HBM
- packaging:台积电
- packaging:Chiplet
- thermal:液冷
- asic:Broadcom
- asic:博通
- asic:Marvell
- M7:NVIDIA
- M7:英伟达
- M7:GOOGL
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsef5Wfx8dHQ0WVv5Nw45CRZtLOUeXyhibqI6BSnbaJ1yLk11ez1KCtuA/0?wx_fmt=jpeg)

NVLink Fusion：Jensen用Galaxy-Brain策略击败UALink—定制AI芯片格局重塑。赢家和输家数量巨大
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

皮夹克先生再次智胜敌人。

最近宣布的“NVLink Fusion”是一项令人难以置信的战略举措，它重塑了整个 AI ASIC 市场。

要了解原因，我们需要了解技术细节。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsemThJlIc5dnBGDicdxEswu6nAaKZxaVCf5cbfqy9AicTVOqVcDtF0Tsw/640?wx_fmt=jpeg&from=appmsg)

  

===

内容：
===

  

===

1.  PHY 与协议
    
2.  公告说明
    
3.  IEEE 802.3ck/dj KR、VSR、Nvlink C2C、NVLink5
    

1.  覆盖范围和权衡
    
2.  为什么“开放”并不一定更好
    
3.  实用（视觉）概述
    

5.  战略影响
    

1.  英伟达
    
2.  Synopsys、Cadence 和 Alphawave
    
3.  博通
    
4.  Alchip、Marvell 和亚马逊
    
5.  Astera实验室
    
6.  联发科和谷歌
    
7.  富士通和高通
    
8.  AMD 和其他 UALink 的失败者
    

* * *

\[1\] SerDes 与协议
----------------

  

---

通信链路分为多个层。存在一个称为OSI的标准模型。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsUksbUiaoeaWeicT0DyOgMHf0fGQsZScTJUriaKW6M39MIWRcsicItxnBEQ/640?wx_fmt=png&from=appmsg)https://en.wikipedia.org/wiki/OSI\_model

  

你不需要完全理解这其中的奥妙。PHY 指的是“物理层”，通常被称为 SerDes。它是一种模拟硬件，负责将原始比特从 A 点移动到 B 点。PHY 之上的部分是用于管理更高级功能的数字逻辑或软件。

您熟悉的每个接口（以太网、PCIe、HDMI、USB、HBM、DDR）都有一个 PHY 和“其他东西”。

**PHY 是区别因素。**

**只有两家公司拥有高质量的 200Gbps SerDes PHY。**

**Nvidia 和 Broadcom。**

NVLink5、NVLink C2C、AMD Infinity Fabric、以太网、InfiniBand、UALink、Broadcom Scale-Up 以太网、PCIe 等等，这些术语指的是 PHY、上层以及整个堆栈……它们可以互换使用。这很容易造成混淆。

例如，NVlink5、以太网和InfiniBand在PHY层面的结构非常相似。

AMD Infinity Fabric 在结构上与 PCIe 类似。

**UALinik 和 Broadcom Scale-Up 以太网官方规格明确指出 PHY 应为 IEEE 802.3dj 以太网。**

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsu5iczy0D5wbYA9RTSk6QAZg5FK4RecWVZ9OyVpr9FUnDNJdbVMJjH4g/640?wx_fmt=jpeg&from=appmsg)UALink 草案 1.0 规范。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsnqGNvmCC8TS7q8Nt7YJQ2kad8Qb3h5MqQibAMveKQMlnm9BstoWFuRg/640?wx_fmt=png&from=appmsg)https://docs.broadcom.com/doc/scale-up-ethernet-framework

  

请记住，PHY 质量才是真正的差异化因素。其他所有东西都是低价值的数字和软件管道，任何一支半胜任的团队都能实现。

**换句话说，UALink 的优劣取决于客户实现的以太网 PHY。**

鉴于 Nvidia 和 Broadcom 均未积极参与 UALink，因此市场上不存在高质量的选择。

* * *

\[2\] 公告说明
----------

  

---

Ryan Smith（代表 ServeTheHome）制作了一张出色的图表来解释实际发生的情况。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsoiac8tUickYruR17SM8ibBnYt3vcLM3PINarWHAHbwlJd7rnRGoYJLVAA/640?wx_fmt=png&from=appmsg)NVIDIA 宣布推出 NVLink Fusion：将 NVLink 引入第三方 CPU 和加速器 - ServeTheHome

  

NVLink C2C（短距离 200G SerDes）现已开放作为 IP 模块授权给第三方。这意味着合作伙伴公司可以将此硬件直接添加到其芯片设计中。

NVLink5（长距离 200G SerDes）**尚未获得授权。Nvidia**将出售一款“融合芯片”，其一端采用 NVLink C2C，另一端采用 NVLink 5。直观地说，这是一个非对称重定时器。一个 SerDes 输入，另一个 SerDes 输出。

对 Nvidia 的护城河至关重要的长距离 SerDes IP**尚未获得授权。**该模块仅适用于 Nvidia 制造（并完全控制）的 Fusion Chiplet。

这允许 Nvidia 指定配置。正如 Ryan Smith 所说，只允许两种情况：

1.第三方ARM CPU（富士通、高通）+Nvidia GPU

2\. Nvidia Grace ARM CPU + 第三方 ASIC + Nvidia NVLink Fusion 芯片

**\[不支持\]**第三方 ARM CPU（富士通、高通）+ 第三方 ASIC + Nvidia NVLink Fusion 芯片

Nvidia 将直接拒绝销售融合芯片，将**UNSUPPORTED**配置限制在单节点操作，因为 NVLink C2C 的覆盖范围不足以退出单节点的 PCB。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsGdSL68T5MVvbic6lPpFr520aaw7DCyz74fysWfuHxKb8ryOCricBicxibw/640?wx_fmt=gif&from=appmsg)

  

* * *

\[3\] IEEE 802.3ck/dj KR、VSR、Nvlink C2C、NVLink5
-----------------------------------------------

  

---

官方以太网规范称为 IEEE 802.3，这些标准是付费的。

“ck”代表每通道 106.5Gbps 的速度，而“dj”代表每通道 212.5Gbps 的速度。

我的笔记本电脑上只有 802.3ck 的 PDF 文件，但相信我，dj（212.5Gbps）的规格跟外界人士的理解非常类似。虽然存在一些重大差异，但这些差异超出了本文的讨论范围。

出于对一个标榜“开放”同时又将关键文档锁定在非常昂贵的付费墙内的标准机构的不满，我将直接从（几百页的）规范中重新发布一些片段。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsvibiaibNrqW8gRl1lwn4b2QGZbRWCwAJZ0tuk5kLiaPMsocgzFweakt7xQ/640?wx_fmt=jpeg&from=appmsg)起诉我吧，混蛋。

  

### \[3.a\] 覆盖范围与权衡

###   

正如您在规范中看到的，字母表中还有其他成员，例如“KR”、“LR”、“C2M”和“VSR”。这是因为以太网根据覆盖范围划分为多个子标准。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTstVBsFRiaELEXLH5yfLybUPngWbW68hlvy0q0RaThqwziaaZuK3EDSjNw/640?wx_fmt=jpeg&from=appmsg)

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsudOFoDhYJCSmr8Sst86bIQoxlTI0T79mNR50N6jshPRrPTmbCaC9xw/640?wx_fmt=jpeg&from=appmsg)

  

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsPB3yicwDficwobd1cDic0pHzyA8eXBt4qeqYNN4iclxnicvtmESJjeJIqFQ/640?wx_fmt=jpeg&from=appmsg)

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTs1t4zrpSV3fR7C1E0xXRNo5HPKb0qicBpfmsNFvqBSkj01DJic0Llz1Tw/640?wx_fmt=png&from=appmsg)OIF 依托 IEEE。

  

模拟 (PHY/SerDes) 设计人员可以针对这些 REVERS 规格中的一个或多个进行设计。例如，一个 PHY IP 可能支持 KR、LR 和 C2M，但无法处理 VSR。另一个 PHY（来自同一家公司）可以设计为仅支持 C2M 和 VSR。

这需要在功耗、面积和性能之间做出权衡。为长距离设计的 PHY 会拥有大型 DSP（数字信号处理）链，大约有 40-80 个 FFE 抽头。而短距离以太网 PHY 可能只有 15-30 个 FFE 抽头。

还有很多变化可以做。我给你举一个模糊的例子（故意混淆）。

NVLink C2C 类似于 C2M 或 VSR 类型的以太网 SerDes。传输距离短、功耗低、芯片面积小。

NVLink5 类似于超级 KR 风格的以太网 SerDes。超长传输距离、大芯片面积、高功耗。

让我们看一些官方规范的片段，以便您可以直观地了解。

**注：**_IEEE 802.3 定义了一个标准封装模型，Tx 和 Rx 的插入损耗均为 4 dB。实际的焊点间损耗为表中所示值 + 8 dB。大多数人通过去嵌入来校准封装。IEEE 提供了一个“信息丰富且非官方”的 MATLAB 脚本，名为“COM”（通道操作裕度），用于执行这种去嵌入操作。每个人都在使用它。_

KR（背板）规格

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsykWCtaze04GLgFqU19yRSjS1O1iaO4vztaia7g8StdIJ1zJFQA7QPaww/640?wx_fmt=jpeg&from=appmsg)

CRC（芯片到芯片）规范要求在不同的（较低）插入损耗下进行测试。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsBhRicYL6pk9HLe3ZRBoHT9PojsZBYogslwPet7nA114UoFK4PIQYEIw/640?wx_fmt=jpeg&from=appmsg)

有 5-8 个，取决于你如何计算。

一个 SerDes 能否以节能、高性能的方式驱动所有这些通道？**不能。**

标准做法是至少制作两个 SerDes。一个用于超长距离传输，并应对大量干扰反射。另一个用于短距离传输，以满足对功耗敏感的应用。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsNt9BUfYHAWtJssV5PoEKlpTBvQJeWzturs7BY1KdibC6SkVvWMUShcQ/640?wx_fmt=png&from=appmsg)

  

* * *

### \[3.b\] 为什么“开放”并不一定更好

###   

解释这一立场的最好方法是举一些例子。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsLiaorHBicicV27bM4abiaFxibYgW28UV1xYXyG2BfvKpYvrMo5wKCrVOEDA/640?wx_fmt=jpeg&from=appmsg)

以太网发射器配备一个 5 抽头数字 FIR 滤波器。该数字预失真滤波器可以校正反射和信道条件，从而提升性能。当您插入以太网设备（实际上是任何现代 SerDes）时，远程接收器会请求不同的 Tx FIR 设置，这个过程称为链路训练。

由于双方需要提前就可能的配置空间达成一致，因此必须在标准内制定规则。

也许 7 抽头 FIR 滤波器会有帮助。如果你正在构建以太网，则必须使用 5 抽头。也许 NVLink5 有更多 FIR 抽头，可以适应来自背板的更强反射。目前还不清楚。

有些规则是合理的。例如，所有抽头的绝对值之和必须小于或等于 1。这是合理的，因为您不想在此阶段缩放信号，因为这会扰乱模拟发射机的规格。

人为限制每个抽头的符号和强度，这很不合理。为什么 C(1) 和 C(-1) 必须为负数？为什么要限制抽头的强度？

从数字滤波器理论来看，这些限制似乎毫无意义。如果你问一群 SerDes 工程师，为什么 Tx FIR 存在这些限制，95% 的人都答不出来。

* * *

每个工程标准里都塞满了些蠢东西。对于以太网来说，“差分有效回波损耗”（dERL）就够了。

“回波损耗”衡量的是电路的反射程度。反射是有害的，所以这个数值应该比较低。

传统上，你会在一台叫做 VNA 的仪器上测量 ERL，然后绘制 S 参数。线路必须位于某个掩模之下。就是这样。很简单。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsL63bmEosd14USkw6DJ7cLvqD5haEfHGKia33eNXyBpV5gQUzYnOmobA/640?wx_fmt=png&from=appmsg)很简单。把东西插到盒子里。测量波形曲线。如果波形曲线低于线性掩模，则通过。

  

现代以太网需要 dERL，这是一种低级、过于复杂、毫无意义的测量方法，你必须把 S 参数输入一个长达五千行、简直是地狱般的 MATLAB 脚本，结果它输出的数字根本没人能理解。英特尔的某个傻瓜想出了这个滑稽的测量方法，硬塞进了规范里。

我希望陈立武解雇他。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsNQLTY2ROlz5ricANgib564GVZfGnicvw13hp7EeMibFxx5RibouKskzIR1w/640?wx_fmt=png&from=appmsg)

  

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTs9KAK5kBaQzU8jVjiaQJNfgmndg77lN97zbtME7W2icBdzLo9KLzZqicicw/640?wx_fmt=gif&from=appmsg)

* * *

最后，我们有温度范围

以太网要求 PHY 在 -40C 至 +125C 的芯片温度下运行。

是的，这些数字确实是所需要的。

之所以有如此极端的温度要求，是因为以太网PHY可能用于工业/汽车场景。例如，在冷却性能较差的高温工厂，或者在积雪覆盖的环境中运行的基站。设计在如此宽的温度范围内表现良好的PHY不仅困难重重，**而且还会牺牲性能。**

你觉得 Nvidia 会在乎 NVLink 在零下 40 度还能正常工作吗？**才不是呢！**

他们设计的 SerDes 在 20-90C 芯片温度下能很好地工作，这可能是因为在液冷数据中心中会发生这种情况。

* * *

### \[3.c\] 实用（视觉）概述

###   

让我们看一下 GB200 板和机架式 NVL72 系统，以了解为什么 NVLink5 和 NVLink C2C 存在实质性差异，即使两者都是 200Gbps SerDes。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTs3dKYqw7DXmCEZIhJTicsXzic4QxA5VEZdwfElUneXAUr5E5b5Hh4f23A/640?wx_fmt=jpeg&from=appmsg)

可以看到，CPU 和 GPU 之间的距离（由 NVLink C2C 覆盖）相当短。**更重要的是，它只是一块 PCB，这意味着反射并不强烈。**

反射需要强大的 DSP 来校正。NVLink C2C（类似于 VSR 或 C2M 以太网 PHY）可以减少很多功能，从而节省功耗和芯片面积。

NVLink5 必须处理如今已成传奇的安费诺 (Amphenol) 立交桥电缆和背板。各位投资者一定想知道，为什么这玩意儿会造成这么多问题……希望现在你们明白了。

倒影！倒影！倒影！

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsc7yJSQZXwJj1BhfzW4gLAWfNO6jcnkchAjDjelIQiawSaNvSafLoa6g/640?wx_fmt=gif&from=appmsg)

倒影！倒影！倒影！

**每个连接器都可能出现阻抗不匹配和反射，**从而迅速干扰信号。同时测试如此多的连接一直是一场噩梦，但像**Multilane这样的创新公司**已经开发出一种独特的解决方案，正在迅速改善制造业的格局。

https://www.multilaneinc.com/

\[4\] 战略影响
----------

  

---

皮夹克先生的这一招真是“银河大脑”级别的。它把那么多竞争对手都玩翻了。真是太精彩了。詹森正在下420维的象棋，而超级赛亚人则在啃着西洋跳棋棋子和蜡笔。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsZttibMRZnCVlqruzcVSFGy2cUTO0q7ya3X77zmmUFg5gHLZhicqO5Wtg/640?wx_fmt=gif&from=appmsg)亚马逊 Trainium 3 程序管理的视觉近似值。

  

**NVLink Fusion 重塑了整个 AI ASIC 格局。**

### \[4.a\] 英伟达

###   

这对 Nvidia 来说是一次巨大的战略胜利。Jensen 在 UALink 尚未诞生之前就将其扼杀了。NVLink Fusion 项目的锁定效应令人难以置信。Nvidia 强制将 NVLink C2C PHY 和 MAC 集成到第三方芯片上，将这些设计锁定在 Nvidia 生态系统中。重要的差异化 IP（长距离 NVLink5）通过将其保留在 Nvidia 独家设计、通过台积电供应和跟踪的 Fusion 芯片中得到保护。

**钱不是目的。**即使英伟达向10位客户收取1亿美元的NVLink C2C IP的NRE费用，也只是10亿美元的一次性收入。实际上，从宏观角度来看，这根本算不上什么。顺便说一句，单个IP块1亿美元的NRE费用简直是天方夜谭。实际价格几乎肯定要低得多。

那么 Fusion 芯片呢？它体积小，良率高。即使英伟达的毛利率达到 90%，其收入相对于 Blackwell GPU 来说也微不足道，后者的毛利率高达 70-75%，而且平均售价也**高得多。**

别误会，这是英伟达试图扼杀博通以外的所有竞争对手。这可是个绝妙的长期战略举措。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsu5Yibv0ksHKc5fFmaSBTia7hG97kRUnWs0gdvIvt3fBrQQ5p4HfLMzHw/640?wx_fmt=png&from=appmsg)

### \[4.b\] Synopsys、Cadence 和 Alphawave

###   

这三家公司都遭受了不同程度的损失。Synopsys 和 Cadence 的 IP 部门的 TAM 刚刚大幅缩水，因为 Nvidia 现在正使用性能更胜一筹的 200G PHY 与他们直接竞争。

Synopsys 和 Cadence 作为投资都不错。核心 EDA 业务不受影响。IP 部门有点受灾。有些人可能会被解雇。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsZSJTFWJzaG1NZPwa3KKBltCricnnIqa6lgp4yfLBVVlMPX7S2REbS2A/640?wx_fmt=gif&from=appmsg)

Alphawave 陷入了困境。

高通的收购要约可能要泡汤了。哈哈。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsSkVXqN4pD9NKpFIMQ6T4jibicwv99lSXxHcypTs9sE8EcR8sziaZmWOIQ/640?wx_fmt=gif&from=appmsg)

我需要打破高级的 Risitas。

  

  

### \[4.c\] 博通

###   

您可能认为这会损害 Broadcom 的利益，但我认为 NVLink Fusion 在最坏的情况下也只是中性，可能对 Broadcom 有利。

英伟达正在扼杀几家与博通竞争的竞争对手。因此，市场变成了残酷的双寡头垄断，双方都在印钞，而客户别无选择，只能买单。

### \[4.d\] Alchip、Marvell 和 Amazon

###   

Trainium 3 垃圾箱大火一直是精彩的娱乐节目。

首先，亚马逊以相同的代号向世芯科技和 Marvell 支付了非工程费用 (NRE)，用于开发 Trainum 3。供应链上的劣势人士开始疯狂争论谁赢得了这个烂项目，直到最后真相大白：台湾买方说对了，世芯科技最终赢得了这个项目。

然后，Alchip 又搞砸了 Synopsys 200G SerDes 的集成，不得不重新设计。现在有传言说 Marvell 拿到了 Trn3 IO 芯片，尽管他们的 200G SerDes 也很糟糕。

随着 Alchip 和 Marvell 都加入 NVLink Fusion 计划，亚马逊正在想办法挽救这场混乱。

**Marvell 现在公开承认他们的 200G SerDes 很烂。**

![图像](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTslCgTaL8e74XAxRVV5T0BjDXKbmUc4toTKxPdlEBQH47lUQjnV8clEg/640?wx_fmt=jpeg&from=appmsg "图像")把那张额外的梅花 A 交给马特·墨菲！

  

### \[4.e\] Astera实验室

###   

Asteral Labs 正在开发自己的 200G SerDes，因为 Synopsys/Cadence/Alphawave 的 200G 不够好。目前，Astera Labs 正在重新封装 Synopsys 的 SerDes。他们知道需要改进。**他们那愚蠢的 PCIe 交换机上的每个端口都需要一个该死的重定时器。**

现在你知道了Astera Labs运营支出为何会暴跌，那么既然他们加入了NVLink Fusion，他们的研发部门会怎么样呢？PCIe交换机市场规模真的变小了很多。

### \[4.f\] 联发科和谷歌

###   

如果把企业比作人，那么 Hock Tan 已经牢牢抓住了 Google 的把柄。业内众所周知，Google 一直**在拼命**寻找**任何一家**拥有**可行**200G SerDes 的公司，以便能够取代博通。过去两年，Google 多次联系过每一家供应商，但无人能满足他们荒谬的 FEC 后要求。联发科在 N4P 上已经失败过一次，据传在 N3P 上又失败了。据一位台湾可靠人士透露，联发科 SerDes 团队的一半成员最近已经离开，加入了英伟达。

**也许他们知道，既然联发科已经加入了 NVLink Fusion 计划，他们就注定要失败。**

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTskDGuYXfw6r8JgrLSWJv3ZdOoV6Z1pUu9u3Pqy4c6d8yVSmONYeVLFg/640?wx_fmt=jpeg&from=appmsg)

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsvRuMTXicFib2hnJ85Qdeiac6DnSWicrBJTft6niaW3kAibqwecKiaMpviabfMw/640?wx_fmt=jpeg&from=appmsg)

  

皮夹克先生似乎已经杀死了联发科的 200G SerDes 团队，并迫使谷歌回到博通或 NVLink Fusion。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTskiaMlQXa2xyJicvO2KIUqFJ6zTAUrgE9DZeGBFpD5Jmt3kP4IkjuNqZQ/640?wx_fmt=png&from=appmsg)

### \[4.g\] 富士通和高通

###   

Nvidia Grace 中原生的 V2 ARM IP CPU 内核简直是垃圾。富士通和高通正在定制符合 ARM 标准的 CPU 内核，用于服务器产品。NVLink Fusion 对双方来说都是巨大的利好。它可以立即进入一个非常大的市场，而且利润率比 ARM 为超大规模内部 CPU 工作负载提供的云原生廉价 CSS 芯片更高。

我不想这么说，但这对高通来说……是好事。

（不过很有趣……高通高管讨厌 Nvidia）

### \[4.h\] AMD 和其他 UALink 的失败者

###   

UALink 是 AMD 捐赠给该联盟的一项规范。早期的 UALink 草案规范用粗体大字写着**“AMD 保密协议”（AMD CONFIDENTIAL UNDER NDA）**，并在每页顶部 AMD 徽标旁边标注。很巧妙。

詹森残忍地谋杀了 UALink，就像《权力的游戏》中的那个场景一样。

你还记得……红色婚礼。”

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTs0iaEXdIQ3pcmSTAVDiat3bb0aT6SeSorfkcUPO7sLZz2WjI3JicRWsYvA/640?wx_fmt=png&from=appmsg)

AMD 已经陷入困境，因为 UALink 交换机的开发进度非常落后。很可能在 2027 年才会量产。Semianalysis 已经多次强调过这个问题。

https://semianalysis.com/2025/04/23/amd-2-0-new-sense-of-urgency-mi450x-chance-to-beat-nvidia-nvidias-new-moat/

现在谁还想开发 UALink 交换机？Astera Labs 已经转投 NVLink Fusion 了。那些随机挖矿失败者摇身一变，成了 AI 交换机供应商，会不会帮助 AMD 击败 Nvidia Vera-Rubin 呢？**哈哈哈**

与 UALink 相关的每个人都是 NVLink 融合的失败者。

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLDUbE2xFicPsySoicxqLuibTsPbNl4x1H9QNicnXtGOyLSgMHPyrwZcUGxUdLQbJq6x4VojbTu3IAFRw/640?wx_fmt=gif&from=appmsg)

“UALink”中的“L”代表“LOSER”。

L

O

S

O

R

  

irrationalanalysis