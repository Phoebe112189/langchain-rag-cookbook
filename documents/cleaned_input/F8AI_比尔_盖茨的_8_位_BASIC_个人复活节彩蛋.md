---
eid: 67c024099ddd
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXWb6mqG9bgyEZ9EoibQhnWUk5RNbyqZSebmXF8mxMCs5LoX0tZTLt1mw/0?wx_fmt=jpeg)

比尔·盖茨的 8 位 BASIC 个人复活节彩蛋
========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

如果你在装有 BASIC V2（1979 年）的 Commodore PET 电脑中输入“WAIT6502,1”，屏幕左上角会显示字符串“MICROSOFT!”。传说比尔·盖茨在“与 Commodore 创始人杰克·特拉米尔发生争执后”亲自插入了这个彩蛋 ， “以防 Commodore 声称代码并非来自微软”。

在本期《计算机考古学》中，我们不仅会研究这个故事，还会追溯微软 BASIC 在各种计算机上的历史，看看微软是如何在 TSR-80 彩色计算机中添加第二个复活节彩蛋的——因为他们已经忘记了第一个。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXuhbyVKLl3o6YK37wZ6wT84JQ8PAOh6ngR6fTYJiaAiaE2JTuQ1QicG5Qg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXNtPICv1E6bKSXnsVYYBicPrBUdkCtxTSEnmibqRtJ7TxcaDz3tqCvedQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXDqWk6HbOg1F2GwicoH9ve7deSRbuxTMzkAyPHJfHnPib7sTu5Y5W5qwA/640?wx_fmt=png&from=appmsg)

#### 被苹果偷了？

整个故事听起来类似于苹果在 1983 年将“从苹果窃取”的图标嵌入 Macintosh 固件中，这样，万一克隆者复制了 ROM，在法庭上，史蒂夫·乔布斯可以在克隆机上按几个键，显示图标，并证明被复制的不仅仅是“功能机制”，而是整个软件都被逐字复制了。

#### Altair BASIC

让我们深入研究一下微软 BASIC 解释器的历史。1975 年，微软（当时仍拼写为“Micro-soft”）发布了Altair BASIC，这是一款 4 KB 的 BASIC 解释器，适用于基于 Intel 8080 的 MITS Altair 8800。尽管存在其他限制，但它仍然包含一个 32 位浮点库。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtX2WYCIZRUCTkdqic22ZtzKIF3lyzxKh7asM6gICOP25gNBIibaanAsJdQ/640?wx_fmt=jpeg&from=appmsg)

由 8 KB 代码组成的扩展版本（BASIC-80）包含额外的指令和功能，最重要的是，它支持字符串。

#### 适用于 6502 的 Microsoft BASIC

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXGtIC9wXRiaQLN6KJGTb3GliafqYCsqNlFBOZRsx6nIDHSiaXAL8D7azCg/640?wx_fmt=jpeg&from=appmsg)

1976年，MOS Technology推出了KIM-1评估板，这是一款基于该公司新款6502 CPU的评估板。微软将其用于英特尔8080的BASIC语言转换为可在6502上运行，同时保持解释器的架构和数据结构不变，并创建了两个版本：一个8 KB版本，带有32位浮点库（6位），以及一个9 KB系统，支持40位浮点（9位）。

一些消息来源声称，虽然 8080 的 BASIC 大小为 8 KB，但微软根本无法将 BASIC 6502 放入 8 KB 空间；而另一些 消息来源则声称 6502 有一个 8 KB 版本。事实则介于两者之间。俄亥俄州科学型 500/600 型（1977/1978 年推出的类似 KIM 的微型计算机套件）和 Compukit UK101 的 BASIC ROM 大小确实为 8 KB，但与 8080 版本不同，它没有为原始设备制造商 (OEM) 必须添加的机器特定 I/O 代码留出足够的空间，因此这些机器需要一块额外的 ROM 芯片来包含这些 I/O 代码。

1977年，微软将6位浮点代码改为支持9位，并加入了实际的错误提示符，而不是双字符代码，其他部分保持不变。一台装有BASIC的6502机器的ROM内存就超过8KB，为什么不把它做得更大一些来添加额外的功能呢？6位数学代码仍然是汇编时间选项；1981年的雅达利Microsoft BASIC就使用了这种代码。

1977年，俄亥俄科学公司推出了“Model 500”，这是第一台在ROM中内置（6位）Microsoft BASIC 1.0的机器。启动后，它打印：

OSI 6502 BASIC VERSION 1.0 REV 3.2 

COPYRIGHT 1977 BY MICROSOFT CO. 

OK

同年，MOS 开始销售适用于 KIM-1 的9 位 Microsoft BASIC 1.1磁带版本。它的启动信息如下：

MOS TECH 6502 BASIC V1.1 

COPYRIGHT 1977 BY MICROSOFT CO. 

OK

#### 沃兹整数 BASIC

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXRLazib5xmlMl1mENaE5eFEWAJxAs2u28r5B0Z5Cic3cncUqydNVwoKCw/640?wx_fmt=jpeg&from=appmsg)

1976 年推出的 Apple I 是除 KIM 之外第一款使用 MOS 6502 CPU 的系统，但史蒂夫·沃兹尼亚克编写了自己的 4KB BASIC 解释器，而不是授权微软的。1977 年，沃兹尼亚克的“Integer BASIC”的增强版出现在 Apple II 的 ROM 中；微软的 BASIC（称为“AppleSoft”）则作为磁带选件提供。在 Apple II Plus（1978 年）上，AppleSoft II 取代了 Integer BASIC。

#### 准将 PET

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXLQbNFHJ9zxcUHOEVK1K4AeTkiaa06iavBS4dc8qhXNgkYJlDnBrEIvPA/640?wx_fmt=jpeg&from=appmsg)

Commodore 于 1976 年 10 月收购了 MOS，并致力于将 KIM 平台转换为完整的计算机系统。他们获得了 Microsoft BASIC 6502 的授权（也是在 1976 年 10 月），将其更名为 Commodore BASIC，将“OK”提示符替换为“READY.”，删除了版权字符串，并于 1977 年将其包含在第一台 Commodore PET 的 ROM 中。

#### 复活节彩蛋

1979年，Commodore 开始为现有的 PET 提供包含 Commodore BASIC 2.0 版的更新 ROM。除了阵列处理方面的更新外，它还包含 WAIT 6502 彩蛋。

复活节彩蛋代码如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXCPvDuwnpy2pj1bpRjWzwxFOkeFEnlfHy2EhUH6UcBVlpMk6F229okA/640?wx_fmt=png&from=appmsg)

在 V2 之前的 BASIC 版本中，$D71A 处的分支直接跳过了下一行：如果没有第三个参数，则不获取它。在 V2 版本中，这一行被巧妙地修改，使双参数 case 分支指向一个小的补丁例程：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXnXJe9ubl9f81JCt3RrGPkUMHAfRMWul9HcM7Zsl5s4WEGXxxAOia4rA/640?wx_fmt=png&from=appmsg)

文本“MICROSOFT！”存储在$E082 处的 10 个连续字节中，巧妙地隐藏在用于 SIN() 函数的系数表之后：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXo9bBOq0OnicazjC7n7xsbWl2OhhPeaxNe8iaqtzuHFIvWxa5vSutykaw/640?wx_fmt=png&from=appmsg)

如果我们反转字节，我们得到

CD 89 43 52 8F 13 8F 46 54 A1

复活节彩蛋代码清除了高 2 位，导致

0D 09 03 12 0F 13 0F 06 14 21

复活节彩蛋代码不会通过库例程打印字符，而是将值直接写入屏幕 RAM。虽然 BASIC 使用的是 ASCII 字符编码，但 Commodore 字符集有其自己的编码，“A”从 $01 开始，但数字和特殊字符的位置与 ASCII 中的位置相同。因此，10 个隐藏和混淆的字节解码后为：

MICROSOFT!

#### 微软的代码？

Commodore 工程师以在 ROM 中添加彩蛋而闻名，但他们没有理由对字符串“MICROSOFT!”进行编码并将其隐藏得如此之好。“WAIT 6502”彩蛋直到 Commodore BASIC 第 2 版才出现，这与几乎所有声称 Commodore 以固定费用获得 Microsoft BASIC 许可并且从未向 Microsoft 索取更新，而是继续在内部改进 BASIC 的说法相矛盾。

Commodore 确实已经用微软自 V1 以来的修改更新了其源代码。6502 专家 Jim Butterfield表示：  
  
“Commodore 向微软支付了一笔额外费用，让他们对原版 BASIC 进行修订。其中包括修改关键字中的空格、移动零页，以及（Commodore 不知情的情况下）插入了 WAIT 6502,x 的笑话。”  

#### 瞄准 Commodore？

虽然整个 Microsoft BASIC仅依赖于 CPU，对其运行的硬件没有任何其他假设（无论是 Commodore、Apple、Atari 等），并且通过调用 BASIC 外部的 ROM 函数来完成所有输入和输出，但复活节彩蛋直接写入固定地址 $8000 的屏幕 RAM，并使用 PET 字符编码：复活节彩蛋显然是专门为 PET 编写的。

我们只能猜测微软，甚至可能是比尔·盖茨本人，为何要添加这个彩蛋。一个可能的原因是，微软想确保 Commodore 不能将“Commodore BASIC”的功劳据为己有——类似“苹果窃取案”。

或者只是为了向世界展示真正的作者是谁。吉姆·巴特菲尔德：事后想想，微软其实希望看到自己的名字出现在屏幕上。但合同里没有写。

#### 准将的反应

这个彩蛋只存在于 PET 上的 BASIC 版本 2 中。所有后续的 Commodore 计算机都没有包含它：分支被恢复，多余的代码以及 SIN() 系数后隐藏的 10 个字节都被删除了。

吉姆·巴特菲尔德：实施后不久，我在 CES 展会的 Commodore 展位上向 Len Tramiel（Commodore 工程部门的）展示了这个。他怒不可遏：“我们的机器内存空间不足，而那个 #$#!\*（盖茨）竟然把这种东西塞进去！！”

Commodore 员工Andy Finkel表示，由于空间原因，“Gates”（！）彩蛋必须被移除。它占用了额外的 51 个字节。

有趣的是，从六年后 C128 上的 BASIC V7 开始，Commodore 就开始称赞微软，就像这样：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXbmpjzZ9BxXfKo6qoour4PicfSvHnvft7uwepkMBXpDtZsk0S5iaxo6cA/640?wx_fmt=png&from=appmsg)

据Jim Butterfield称，这可能是由于有关 Microsoft BASIC for Amiga 的谈判。

#### PET 之前的复活节彩蛋

但微软并没有专门为 Commodore 编码其公司名称：KIM-1 的 9 位 BASIC 6502 版本 1.1 包含 10 个隐藏字节：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtX5cSJMb0pgia1icDWF5J5PZ9L8FpOqlzicKxGI7S3bmuFXSWrWQCY9iba1w/640?wx_fmt=png&from=appmsg)

这里的额外字节是：

A6 D3 C1 C8 D4 C8 D5 C4 CE CA

如果我们将每个字节与 0x87 进行异或，我们得到：

21 54 46 4f 53 4f 52 43 49 4d

这又是反过来的“MICROSOFT！”，不过这次是 ASCII 编码的。（注意，在 Commodore BASIC 中找不到这 10 个字节的异或或加减运算，无法将它们转换为 ASCII 码而不是 PETSCII 码。另外，感谢 Tom 的帮助。）

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXaJptGmgUsA9P7iawWDVrvm8mdkAx9FiakEBL1sDkI0lH5oA2apyCzG0Q/640?wx_fmt=jpeg&from=appmsg)

适用于基于 6502 的 Apple II 的 Microsoft BASIC 版本（称为“ AppleSoft ”）在所有 磁带和ROM版本中，系数后都包含相同的 10 个字节。例如，在AppleSoft II中，它们位于地址 $F075。

KIM-1 BASIC 于 1977 年发布，AppleSoft II 于 1978 年春季发布，PET 的 V2 ROM 于 1979 年春季发布。因此，微软最初并没有“针对”Commodore 推出这款软件，而是将数据提供给了所有客户——可能是在他们向 Commodore 发送了不含彩蛋的 V1 版本之后。当 Commodore 再次联系他们时，他们修改了代码库，对字符串进行了不同的编码，并添加了彩蛋代码来显示字符串。

#### PET 后的复活节彩蛋

在第二次将源代码交给 Commodore 之后，他们再次删除了“WAIT6502”代码，但在其主代码库中保留了 10 个编码字节：每个非 Commodore 的 1978 年后 6502 Microsoft BASIC 以及 40 位浮点库都包含 SIN() 系数后的 10 个编码字节 - 仍然采用 PET 编码：

*   橘色 Microtan 65
*   Tangerine Oric-1 和 Oric-Atmos
*   普拉维茨 8D

这是 microtan/tanex\_h2.rom 的片段：

0000fd8: 0f da a2 **a1 54 46 8f 13**   ....TF ..  

0000fe0: **8f 52 43 89 cd** a5 d5 48   .RC....H

Ohio Scientific Superboard II（及其克隆产品 Compukit UK101）以及 Atari Microsoft BASIC 磁带的 ROM 基于 32 位浮点版本，不包含复活节彩蛋数据。

#### 6800 和 6809 上的“微软！”

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtX4S8qzvia4qicLJLc7h4LT1iagBgFfibULicF6re30tY2xfIfJ5vCRuicrY7g/640?wx_fmt=jpeg&from=appmsg)

事情远不止于此：即使是 TRS-80 彩色计算机和 TRS-80 MC-10 上的 BASIC 版本（它们分别是 6809 和 6800 CPU 架构的版本，分别为 BASIC-69 和 BASIC-68），在 SIN() 系数后也编码了“MICROSOFT!”字符串。以下是 Spectral Associates 在其著作《Color Basic Unravelled II》中对 CoCo ROM 进行反汇编的片段。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXD1h5vznrib51qmKsQqwlpaG8KOPGVwHibhJ4LMQMBzx1DYRicqGicoMePA/640?wx_fmt=png&from=appmsg)

您可以发现微软并没有为剩余的 8 位架构重新实现 BASIC，而是实际上转换了 6502 代码，逐字复制了所有常量，甚至是他们不理解的常量，因为这些仍然是 PET 编码中的混淆字节。

#### 彩色电脑上的第二个复活节彩蛋

TSR-80 彩色计算机（1980 年）在 BASIC 中也有一个复活节彩蛋：如果您输入“CLS9”（或任何更大的数字），它将清除屏幕并打印“MICROSOFT”。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXRocvBFqLTjeKAeLojm1haN3jWNmTXkBfm6nmfk3JVyut1SeDjSOOSQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXqnMqpMo9V8D82ibD0icanoaZXPibs29zP0NkJFF8EnNBibV2AYFVcF2xaw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXEWV5FnDLUqynmDKAcIt8F5GjXpuQzY8BS9gzRe3QWRFGZvxWkMuorQ/640?wx_fmt=png&from=appmsg)

让我们看看它是如何完成的：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXo9qVDztfiba9xUZKuqJgbt4ptaEZNERRnqN4pN5Zo5icicJxxFxy6GqsA/640?wx_fmt=png&from=appmsg)

要打印的字符串存储在这里：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXjxXHl0md4VjoeKOnZRMxmzA9CExmmszib2PD0vxHOaxCYaoMcvQ35Vw/640?wx_fmt=png&from=appmsg)

没错，微软添加了一个不同的彩蛋，再次添加了字符串“MICROSOFT”，这次是以明文形式出现的。他们似乎忘记了原本用于 PET 的 10 个字节的混淆信息，这些信息在转换过程中已从 6502 版本复制到 6800 版本，并且仍然存在于 Color Computer ROM 中。

基于 6800 的 TRS-80 MC-10（也是 1980 年）上也存在同样的复活节彩蛋，其 ROM 中也有 10 个 PET 字节：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXll3PZbF409obSpALADWccDsDRsGNvl1uZAptlKJNLvpV5hNDAlXicoQ/640?wx_fmt=png&from=appmsg)

  

#### Microsoft BASIC 6502 时间线

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXYRfK9yrS2uDetFWGm9TdnlGniciaclMpMVicjGxhRplQRiboRtRH73QCxA/640?wx_fmt=png&from=appmsg)

*   版本 1.0（6 位数版本）在俄亥俄科学研究所使用，并且在垃圾收集代码中包含一个重大错误。
*   1.0 版（9 位版本）也用于第一代 Commodore PET，即 Commodore BASIC V1。它是已知最早支持 9 位浮点数的 Microsoft BASIC 语言。
*   KIM-1 使用的是包含错误修复的 1.1 版本。它是包含“MICROSOFT!”字符串（ASCII 码）的最旧版本。
*   AppleSoft BASIC I 源自 Microsoft BASIC 1.1。它包含 ASCII 字符串。
*   Microsoft BASIC 2.0 将 ASCII 字符串更改为 PET 屏幕代码，添加复活节彩蛋代码，并交给 Commodore。
*   源代码在迁移到 Commodore 后再次被移除。Tangerine Microtan 正是基于此。
*   在没有微软参与的情况下，Apple、Commodore 和 Tangerine 继续开发各自的分支。
*   VIC-20 和 C64 上使用的 BASIC V2 实际上是 PET BASIC 4.0 的精简版，而不是 PET BASIC V2 的移植版。

#### 那么这是比尔盖茨自己写的吗？

Altair BASIC 是由比尔·盖茨、保罗·艾伦（微软创始人）和蒙特·大卫多夫（承包商）编写的，正如原始资料打印输出中的评论所示：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtXN0zf2CpvXQJqws3p4tIMOjQiawiahFevYLNnmH4wljElaQllD08Otuog/640?wx_fmt=png&from=appmsg)

比尔·盖茨编写的是“运行时部分”（可能指的是指令的实现），而不是“非运行时部分”（可能指的是标记化、内存管理）和“数学包”。因此，WAIT 命令的实现应该是他的杰作——至少在 8080 上是这样。

那么，是谁编写了 6502 版本呢？KIM-1 BASIC 手册中提到了 8080 版本的原作者盖茨、艾伦和大卫多夫，但这可能只是从8080 版本的手册 中保留下来的。大卫多夫曾在1975 年和 1977 年夏天为微软工作，1976 年夏天编写 BASIC 6502 时他并不在场，但他可能将 6 位浮点代码改成了 9 位版本，该版本最初出现在 BASIC 6502 1.1（KIM-1，1977 年）中。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLiazz6HLdtlxFBV8sgYsPtX5z9T7RevaSmWlmdXyZrYXs9tiaAUeZibUxicrCpVQXBe4t9ObgWl0CcbA/640?wx_fmt=png&from=appmsg)

1977/1978 年俄亥俄州超级主板 II 型号 500/600 （6 位 BASIC 1.0）的 ROM 中写着 RICHARD W. WEILAND，而 1977 年的 9 位 KIM-1 BASIC 1.1 以及 1981 年的 Atari Microsoft BASIC 2.7 中则写着“WEILAND & GATES”。Ric Weiland 是第二位微软员工。这些写手同样是彩蛋：虽然在 ROM 转储中它们清晰可见，但只有当 BASIC 询问内存大小时，用户输入“A”时才会打印出来。

根据apple2history.org 的说法，Marc McDonald（员工编号 1）编写了 6502 版本，但更有可能的是，McDonald 编写了 6800 模拟器，而 Weiland 将 8080 BASIC 移植到 6800，然后McDonald 将 6800 模拟器改编到 6502，而 Weiland 编写了 6502 BASIC。

这一点，加上 6502 BASIC 1.0 版中的隐藏贡献，表明韦兰德是 6502 BASIC 的主要作者。盖茨的名字被添加到 1.1 版的隐藏贡献名单中，因此盖茨很可能对 1.1 版的更新做出了贡献。

因此，盖茨很有可能亲自编写了复活节彩蛋代码，考虑到他负责在 8080 上实现 WAIT，他在 BASIC 6502 1.1+ 中获得了荣誉，芬克尔和巴特菲尔德将 WAIT6502 称为“盖茨”的复活节彩蛋——毕竟，他会写代码。

#### 未解决的问题

*   Atari 的版本基于什么？有哪些版本？Atari 的 Microsoft BASIC 镜像很难找到。
*   如果 Atari 用大量命令扩展了它，为什么还要使用 6 位数版本（这样大小就不是问题了）？

#### 不同版本的带注释的反汇编

*   Altair BASIC 3.2 (4K) (8080) http://www.interact-sw.co.uk/altair/index2.html
*   Commodore 64 BASIC V2 (6502) http://www.unusedino.de/ec64/technical/misc/c64/romlisting.html
*   Commodore PET BASIC V1、V2、V4 (6502) http://www.zimmers.net/anonftp/pub/cbm/src/pet/basic.zip
*   苹果软件(6502) http://www.txbobsc.com/scsc/scdocumentor/index.html
*   TRS-80彩色电脑（6809） http://www.coco3.com/unravalled/color-basic-unravelled.pdf