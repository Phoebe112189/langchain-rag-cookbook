---
eid: b5f3af9a979b
is_stale: false
matched_chains:
- storage:三星
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIgSFrvcx50C3qj3T5mSUSyz59mp2OicUYsDjm6PAPx8ic93HM4I4fHV6yic43mDRzpLFk3bOM5eCCFg/0?wx_fmt=jpeg)

O2 VoLTE：通过电话定位任何客户隐私已不复存在：数月以来，任何 O2 客户的位置都会在不知情的情况下暴露给呼叫发起者
=============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

介绍
==

LTE 语音 (VoLTE) 是一种通过基于互联网的协议在移动网络上拨打电话的方式，它采用了 IP 多媒体子系统 (IMS) 标准。IMS 的实施历来因其日益增加的复杂性和设备相互依赖性而引发诸多问题。这种复杂性的增加通常仅表现为设备不兼容问题。过去，需要特殊固件才能使用 VoLTE 和 WiFi 通话的设备并不罕见。

然而，我一直对这种日益增加的复杂性所带来的另一个风险感兴趣：**安全性。**

在 IMS 部署中，移动网络可以自行选择如何部署服务以及使用哪些配置。您的手机将直接与这些服务器通信。移动网络有责任确保这些服务器保持最新和安全，并确保其配置不会导致不必要的数据泄露。

不幸的是，今天我们将要看到的移动网络的一个很好的例子证实了我的担忧。

O2英国
====

2017 年 3 月 27 日，O2 英国推出了其首个 IMS 服务。\[1\]该服务被网络称为“4G 通话”，它提供了更高的语音质量和更好的通话数据体验，因为用户在拨打电话时不会降到 3G。

作为最近转到 O2 的人，我对网络的 IMS 实现很感兴趣，特别是网络支持通过 4G/WiFi 通话拨打的语音编解码器。

我使用已 root 的 Google Pixel 8 上的一款名为 Network Signal Guru (NSG) 的应用程序，呼叫了另一位 O2 客户（使用兼容 4G VoLTE 的设备）来尝试确定音频质量。

现代配备三星调制解调器的 Google Pixel 设备上的 NSG 中存在一个错误，这意味着应用程序的 VoLTE 部分不会自动填充用于当前通话的编解码器，这意味着我必须查看我的设备和网络之间发送的原始 IMS 信令消息才能找出原因。

信令消息
====

我很快就意识到有些不对劲。我从网络收到的响应极其详细且冗长，与我之前在其他网络上见过的任何响应都不一样。这些消息包含诸如 O2 使用的 IMS/SIP 服务器（Mavenir UAG）及其版本号等信息，以及处理呼叫信息的 C++ 服务在出现问题时偶尔会抛出的错误消息，以及其他调试信息。然而，最值得注意的是消息底部附近的一组五个标头：

    SIP Msg...  P-Mav-Extension-IMSI: 23410123456789  P-Mav-Extension-IMSI: 23410987654321  P-Mav-Extension-IMEI: 350266809828927  P-Mav-Extension-IMEI: 350266806365261  ...  Cellular-Network-Info: 3GPP-E-UTRAN-FDD;utran-cell-id-3gpp=2341010037A60773;cell-info-age=26371

用于演示的 IMS 信令消息的合成摘录；不是真正的 IMEI/IMSI/小区 ID。

两组 IMSI、两组 IMEI 以及一个 Cell ID 标头。真奇怪……

果然，当我将消息中的 IMSI 和 IMEI 与我自己的设备的 IMSI 和 IMEI 进行比较时，我不仅获得了发起呼叫的手机的 IMSI 和 IMEI，**还获得了呼叫接收者的**IMSI 和 IMEI 。

出于好奇，我查看了`Cellular-Network-Info`头部信息。我之前从未见过这个 SIP 头部信息，但经过一番快速研究，我终于学会了如何解码它。该值的开头`3GPP-E-UTRAN-FDD`表示该小区数据用于 4G（正式名称为 E-UTRAN）FDD（频分双工）。以下部分以 开头，`utran-cell-id-3gpp`分为 3 个部分：

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csCepR3Ylcxdj4opujmnoTuJZCUPAI1GxBvuicguCguTcQWfpe4ia1urntzPLOSBDPiaNVStntzRXicq0wIhIeYrVoC0/640?wx_fmt=svg&from=appmsg)

*   _前 5-6 位数字是接收者的_网络 PLMN
*   接下来的 4 个字符是_收件人的_十六进制位置区域代码 (LAC)
*   最后 7 个字符是_收件人的_Cell ID，同样为十六进制

最后一部分表示数据已存在多少秒。当设备当前未连接到网络时（例如，没有信号或依赖 WiFi 通话），就会出现此信息。

这意味着对于上面的例子，我们可以确定收件人：

*   目前已连接到 O2 网络 (234-10)
*   位于 LAC 0x1003（十进制：4009）内，小区 ID 为 0x7a60773（十进制：128321395）
*   使用 Google Pixel 9（IMEI：350266806365261）
*   拥有 O2 SIM 卡（IMSI：23410987654321）

**这很糟糕。**

有了这些信息，我们可以利用cellmapper.net等工具收集的公开众包数据，交叉引用这些信息来确定用户的大致位置。

首先，我们只需将 Cell ID 放入一个工具中，该工具就会计算出它对应的站点 ID：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIgSFrvcx50C3qj3T5mSUSyiaicbHxrAM1vPuqQAJFl3DL4oTYaaSZjOHN9Y5PxBIa2SSrO5fWr9hxQ/640?wx_fmt=png&from=appmsg)

Cellmapper 的小区 ID 计算器

然后我们只需在 Cellmapper 的地图上搜索该站点：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIgSFrvcx50C3qj3T5mSUSyVZ5FIA0dKSQlVmrJkEIF6fGJwbTWpFwCJxM0NsYP6b4gcOeesbdPBg/640?wx_fmt=png&from=appmsg)

Cellmapper 上的 O2 UK eNB 501255

在这里，您可以看到用户通话时所在的宏蜂窝小区。虽然宏蜂窝小区的覆盖范围相对较大（如蓝色轮廓的选定多边形所示），但在人口密集的城市地区，通常会使用大量覆盖范围较小的基站（例如小型基站，通常直接安装在路灯上）。这些区域中的每个基站通常可以覆盖小至 100 平方米的区域。在城市中，这可以成为一种_极其_精确的定位指标。

我还对另一位在国外漫游的 O2 客户测试了这次攻击，攻击非常成功，我能够将他们精确定位到丹麦哥本哈根市中心。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIgSFrvcx50C3qj3T5mSUSyV5UD5ESdssCDwQLGDFIR6a2t5eJlugXJHibpjt8mNsNcSnfbBdSMrkQ/640?wx_fmt=png&from=appmsg)

eNB 107258 位于 3DK，靠近 Vesterport St.，哥本哈根

我认为这里需要注意的是，我的设备本身**并没有什么特殊之处**。它没有对网络做出任何异常行为，也没有任何异常表现。它所做的只是允许我查看发送给它的信息。这实际上意味着，所有通过 IMS（4G 通话/WiFi 通话）拨打电话的 O2 设备都会接收信息，这些信息可以用来轻松定位通话接收者的地理位置。

我希望看到的变化
========

O2 必须从所有 IMS/SIP 消息中删除突出显示的报头，以保护客户的隐私和安全。禁用调试报头也是合乎逻辑的，因为我可以想象到这些报头可能会无意中泄露更多信息。网络核心之外的任何设备都没有理由看到这些报头。

作为O2的用户，我非常失望，竟然没有任何升级途径来举报此类潜在的攻击向量。竞争对手EE有清晰明确的升级途径（参见https://www.bt.com/about/contact-bt/responsible-disclosure），我想这应该可以避免这些信息被公开。我不想成为敌人，我只想安心使用我的手机。

结论
==

即使对移动网络只有基本的了解，攻击者也可以轻松找到任何 O2 客户。

作为 O2 用户，也无法**阻止这种攻击。禁用 4G 通话并**_不能_阻止这些标头被泄露，即使你的设备无法连接，这些内部标头仍然会泄露你上次连接的小区以及连接时间。