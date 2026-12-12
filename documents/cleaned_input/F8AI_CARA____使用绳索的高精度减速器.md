---
eid: 932bdf89921b
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0KogpkdcA2tpsQSiaSZyL6sYBDXazcofYf5KFosbiadF1pWJEyUjEA8Jg/0?wx_fmt=jpeg)

CARA —— 使用绳索的高精度减速器
===================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**介绍**
------

CARA（Capstans Are Really Awesome）是我继ZEUS、ARES和TOPS之后最新的四足机器人。经过一年的打造，CARA 无疑是我迄今为止最具活力、设计最精良的四足机器人。与大多数四足机器人不同，CARA 不使用任何齿轮或滑轮。相反，她的关节由绳索通过绞盘驱动器驱动。CARA 也是继Stanley之后第二个使用绞盘驱动器的四足机器人。如果您不熟悉绞盘驱动器的工作原理，我制作了一个 20 分钟的视频 -_使用绳索的高精度减速器_\- 来解释所有您需要知道的内容。CARA 直接以我在该视频中介绍的内容为基础。绞盘驱动器有几个优点：零间隙、高扭矩透明度、低惯性、低成本和运行安静。这些特性使其成为机器人理想的减速器。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C04j7ia33ePaawNx8DOh8Mq3mS7fvialPXxSDDp8F54Qh7n3RibYnrlt6hQ/640?wx_fmt=png&from=appmsg)

https://youtu.be/8s9TjRz01fo

**找到精确的8:1齿轮比**
---------------

这个项目的出发点是弄清楚如何使绞盘驱动器实现精确的 8:1 齿轮比。在我的绞盘驱动器视频中，我将所有驱动器的齿轮比都设计为 8:1——但测量后发现，它们实际上都不是这样。该视频的评论者非常准确地诊断出我的错误。我把大滚筒的外径设计成小滚筒外径的 8 倍，但这并没有考虑到绳索的直径。这种疏忽导致了1982 年_那道人人都做错的 SAT 题目。_我不应该使用外径，而应该使用有效直径——即与缠绕在滚筒上的绳索中心线相切的直径。滚筒的有效直径与齿轮的节圆直径相同。

理论上，使用有效直径应该可以得到完美的 8:1 齿轮比——但在实践中，情况会更加复杂。由于绳索细而柔韧，测量其精确直径非常棘手。当绳索缠绕在卷筒上并受到拉力时，测量会变得更加困难，因为拉力会稍微压缩绳索并减小其直径。虽然估算绳索直径可以接近 8:1 的齿轮比，但要达到真正的精度需要采用数值计算方法。首先，我使用估算的绳索直径构建了两个绞盘驱动器：一个齿轮比略低于 8:1，另一个略高于 8:1。测得的齿轮比分别为 7.912:1 和 8.213:1。为了实现不同的齿轮比，我在两个驱动器之间唯一改变的是大卷筒的外径。有了这两个已知的齿轮比及其对应的卷筒外径，我使用线性插值法计算出能够产生精确 8:1 齿轮比的卷筒外径。然后，我使用插值值构建了第三个绞盘驱动器。该驱动器的测量齿轮比为 8.000619:1，这证实了该方法的准确性。8:1 绞盘驱动器测试台的 CAD 文件可以在我的Patreon 商店和Patreon Builder Tier上获取。

理论上，知道8:1传动比的大卷筒直径应该能让我反推绳索的精确直径，然后用它来设计其他具有精确齿轮比的绞盘驱动装置。我还没有确认这种方法是否有效。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0FXPsbcS2KtqoZQjYvfleWmpdB1CXWLW11ciavFptm59iaS81Xl4GS0NA/640?wx_fmt=jpeg&from=appmsg)

_滚筒外径_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0sCLbxUIg8DPlowvdF2rRpzNucuooBOsBstgckSTQRoTN4U32mgt0aA/640?wx_fmt=jpeg&from=appmsg)

_滚筒有效直径_

**腿部设计**
--------

CARA 的腿部设计是她最重要的子组件，因此我花在设计一条腿上的时间比设计机器人其他部件的时间都多。在绞盘驱动视频中，我测试了两种不同的四足腿部设计：同轴五连杆机构和标准四足腿部。我选择五连杆机构有几个原因。首先，它在电机之间更均匀地分配负载。其次，它的结构更紧凑。第三，五连杆机构在四足机器人中很少得到充分利用。因此，为了体现其独特性，我认为它是 CARA 的最佳选择。

这条腿有三个关节：a、b 和 ab/ad。关节 a 和 b 属于五连杆机构，而 ab/ad 关节使整个连杆机构旋转。每个关节由一个 8：1 绞盘驱动器提供动力，使用2 毫米 Dyneema DM20 绳索，蠕变基本为零。每个绞盘驱动器由Eaglepower 90KV BLDC 电机驱动。这些薄饼形电机具有较大的间隙半径，这赋予它们高扭矩 - 非常适合准直接驱动（QDD） 。电机控制由ODrive S1 FOC 控制器处理。由于这些电路板有板载磁编码器，因此它们安装在电机轴下方。我使用定制的 3D 打印耦合器将8 毫米编码器磁铁连接到电机轴上。我还设计了定制的 3D 打印 ODrive 盖，带有穿孔以实现被动冷却。

机器人的脚由两个相同的 TPU 95A 半球制成，用螺丝固定在五连杆的下部连杆上。所有小鼓均采用PET-CF打印，其余结构部件则采用聚碳酸酯 (PC)打印。我为小鼓选择 PET-CF，因为它们承受的压力最大，而且与 PC 相比 PET-CF 具有更高的强度。回想起来，用 PET-CF 打印所有东西可能更好——它不会翘曲，而且成本只会多出 4 美元左右。缺点是打印时间会明显更长。脚和小鼓采用 100% 填充打印，而所有其他部件均使用 25% 的陀螺填充。陀螺图案具有各向同性强度、出色的强度重量比和快速的打印速度。

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0yDLwg1bv79eCZJhkHB0d8n4icYR2JKSEl0NZ1IJpy7rPJkVyCfDXbKQ/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0r9VrAmoYnIia6Zx3oia8hxe2RjQNkHcdlnsh8YfYnA5l9JFf1Q8X3QiaA/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0fkXO09MiaHNZWblgKygH59fSaKK81ibJWvicwHXmNgxoFUEseNib4MKW8A/640?wx_fmt=jpeg&from=appmsg)

  

**机器人设计**
---------

考虑到腿部构成了机器人的大部分结构，其设计相对简单。四条腿都安装在机器人的核心部件上，并用四根碳纤维管固定。这些管子贯穿机器人的整个长度，构成了机器人的结构框架。选择碳纤维是因为其具有较高的强度重量比。前后板为腿部提供额外的支撑。这些板也夹在碳纤维管的末端，以提高整体刚度。电子盒位于机器人的前部和后部，用于容纳电子元件和线路。与机器人的脚一样，机器人的手柄也采用TPU 95A打印而成。

机器人的大脑是Teensy 4.1 微控制器。所有来自 ODrive 的 CANH 和 CANL 线都连接到CAN 总线收发器，然后连接到 Teensy。CARA 由8 通道 RC 发射器和接收器控制。至于电源，机器人使用24V 3000mAh Kobalt 电池供电，该电池夹在Power Wheel 适配器上，并使用紧凑型 24V Kobalt 充电器充电。不可否认，对于 CARA 这种尺寸的机器人来说，3000mAh 相当低，但我从上一个项目（Impulse）中已经有两块这样的电池。为了省钱，我选择不买新电池。使用 40A 保险丝保护电子设备，并将稳压器设置为 5V，通过主电池为 Teensy 供电。对于方向反馈，CARA 使用BNO086 IMU。

CARA 重 31.41 磅（14.25 千克），尺寸为 24.82 × 17.98 × 16.83 英寸（630.55 × 456.81 × 427.51 毫米）。这和我之前的四足机器人TOPS的重量和尺寸大致相同，它们使用了相同的电机和电机控制器。CARA 的总成本约为 3,300 美元。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0NXaU8u8467hOADia2ViabTBq8QA8lcZkvU5bYlaTPmfyMJ2KicegXYxyg/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0XL8gUHibr0a9icM0CAw8gku43oicXvchHxQMIRhwtsOr3TYBmPK84683w/640?wx_fmt=jpeg&from=appmsg)

  

**编程**
------

#### **归位**

CARA 编程的第一步是创建关节的归位序列。该序列的工作原理与绞盘驱动视频中所示的相同。由于只有绝对式编码器测量电机轴的位置，因此关节的位置只能相对确定。归位序列首先将每个关节旋转至其物理极限，该极限通过电流消耗的上升来检测。一旦达到此极限，即可确定关节的绝对位置。每次启动时都必须运行一次此归位过程。

#### **运动学**

我为 CARA 推导出三组运动学方程：逆运动学 (IK)、正运动学 (FK) 和旋转运动学 (RK)。IK 方程确定将脚/末端执行器放置在空间中特定 X、Y、Z 位置所需的关节角度。FK 方程的作用相反 - 它们根据当前关节角度计算脚的 X、Y、Z 位置。这两组方程都用于轨迹规划。要将脚移动到特定位置，程序首先使用 FK 方程确定其当前位置。然后，在知道当前位置和目标位置的情况下，代码会在两者之间插入航点。这使得脚可以沿着平滑、可预测的路径到达目标位置，而不是突然跳到那里。我使用Arduino RAMP 库来插入这些航点位置。然后使用 IK 方程确定每个航点的关节角度。 RK 方程用于计算机器人身体绕其中心在横滚轴、俯仰轴和偏航轴上旋转所需的足部位置。使用 RK 确定足部位置后，再次使用 IK 方程计算关节角度。RK 主要用于姿态控制和稳定性控制。姿态控制允许机器人通过原地旋转来展示其动态性能，而稳定性（下文将进一步讨论）则确保机器人保持平衡。

#### **步态**

为了让CARA行走，我采用了摆线步态轨迹，这种轨迹可以让双脚平稳地起落，步态看起来也很自然。我还测试了三角形和矩形步态轨迹，但它们在平滑度、腿部间隙和自然外观方面表现较差。CARA的步态遵循小跑顺序，对角腿同时移动。每一步都包含两个阶段：摆动阶段和支撑阶段。摆动阶段发生在脚在空中向前移动时，而支撑阶段发生在脚在地面向后移动以推动机器人前进时。步态序列交替改变处于摆动阶段和支撑阶段的对角腿，从而形成连续的行走运动。除向前之外的任何方向行走都采用相同的小跑模式，只是双腿以一定角度而不是直线向前迈步。转弯的工作原理略有不同。转弯时，一对对角腿向外迈步，而另一对向内迈步。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0vovHrZxConK6EeKJGMNcTcqmQmSyMhGYCFryHDQib51jl82iafiaXibr4w/640?wx_fmt=png&from=appmsg)

  

#### **稳定**

CARA 是我实现稳定性控制的第一款四足机器人。有了稳定性控制，CARA 能够在斜坡上保持水平，并在行走时从外力中恢复。实现静态稳定性（静止时的稳定性）相对简单。机器人会使用 IMU 持续测量地面的倾斜角度，然后围绕其中心以相同但相反的角度旋转身体以保持水平。

动态稳定性（行走时的稳定性）大致遵循相同的方法，但有一个关键区别：机器人不会持续读取 IMU 来调整方向。相反，它仅在四只脚都着地时检查 IMU 以更新方向，这种情况每个步进周期都会发生一次。这确保了方向变化发生在机器人处于最稳定配置时。我还发现，在步进过程中过于频繁地更新机器人的方向会导致不稳定，因为机器人永远无法稳定下来。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIAPUUfefLFUPib2rMqQZ8C0DND0HG93al2hhdOXkxRH9Kbbr3mkJY3JEsCRmS2kiajEE8MlOaicn3BA/640?wx_fmt=png&from=appmsg)

  

**前进**
------

#### **需要修复的问题**

总的来说，我对CARA的最终成品很满意。她的设计非常坚固，我几乎不会改动太多。测试期间，一些部件确实在多条腿上断裂了，但我重新设计了它们，使其更加坚固。在未来的迭代中，我考虑改进的两个方面是电池和脚部材料。如前所述，目前的电池容量相对较低。我希望换用容量至少翻倍、电压更高的电池。这需要进行一些设计上的调整，因为目前的电池完全可以装进电子盒里。关于CARA的脚部，我希望换用一种比TPU更耐用的材料。在户外测试中，我注意到CARA的脚部在混凝土上行走时磨损很快。我认为硅胶材质更有利于长期耐用。在软件方面，我主要想改进的是步态排序。目前，CARA无法将腿抬得足够高来跨越障碍物，因为这会导致不稳定。解决这个问题——可能通过强化学习——将是一个有趣的后续项目。

#### **要添加的内容**

未来，我希望在 CARA 的硬件和软件上添加一些功能。在硬件方面，我认为给 CARA 装上类似Unitree B2-W 的轮子会很有趣。我还特意在 CARA 的顶部设计了安装点，以便将来安装其他附件。其中一个就是 GoPro 支架，我在视频中使用了它。我还想创建和/或改装更多独特的附件，比如 Nerf 玩具枪、激光雷达传感器，甚至是机械手。在软件方面，我希望赋予 CARA 更强的自主能力。物体检测将是一个很好的起点。

我下一个要制作的机器狗很可能是CARA的缩小版，更方便搭建，并附带一步步的搭建指南。这个项目大概会在2026年左右完成。

  

https://www.aaedmusa.com/