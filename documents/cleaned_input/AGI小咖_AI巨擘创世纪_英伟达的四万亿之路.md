---
eid: c960436e60b0
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:黄仁勋
- core:CUDA
- core:cuDNN
- core:H100
- core:B100
- core:B200
- core:GB200
- core:A100
- core:DGX
- core:NVLink
- storage:HBM
- pcb:CCL
- asic:TPU
- breakthrough:architecture:架构创新
- M7:微软
- M7:NVIDIA
- M7:英伟达
priority: 10
publish_date: '2025-09-17'
research_type: T3
source_account: AGI小咖
strategic_alert: true
triage_date: '2026-02-01 19:48:37'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbE9qcb6fkpfUQFnwBAT2RgIt2gWxRGpRshyOS5Etep3QXGBAqJdQQ9lA/0?wx_fmt=jpeg)

AI巨擘创世纪：英伟达的四万亿之路
=================

原创 云网智策 云网智策 [AGI小咖](javascript:void\(0\);)

在小说阅读器中沉浸阅读

**导言：共生演化的新纪元**

在本系列开篇《英伟达的CUDA豪赌》中，我们揭秘了其4万亿AI帝国的创世纪起点——源于4万美元的餐厅创业与一场百亿豪赌，为AI时代的到来奠定了惊心魄魄基石。

而一场学术竞赛的意外胜利又是如何点燃AI的“宇宙大爆炸”，英伟达与OpenAI等巨头共生共舞的过程中，又是如何助力其从芯片商蜕变为价值四万亿的AI帝国铸造者和AI时代的唯一“卖铲人”？

作为AI巨擘创世纪系列的第二篇制作——我们将带您见证2012年之后这场波澜壮阔的共生演化之旅。

  
 

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbET6SgH0aCTZd1b6mKfbKughYq4joln9LDvpjYQTvZLW7QNLYjrGjMRQ/640?wx_fmt=png&from=appmsg)

_《自然（Nature）》杂志封面：DeepSeek-R1研究登上封面_

2025年9月17日，DeepSeek-R1开创历史！由DeepSeek梁文锋担任通讯作者的论文首国际权威期刊《自然（Nature）》的封面。DeepSeek-R1推理模型成为全球最受欢迎的开源推理模型，Hugging Face下载量超1090万次，也是全球首个经过同行评审的主流大语言模型。《自然》在社论中高度评价道：几乎所有主流的大模型都还没有经过独立同行评审，这一空白“终于被**DeepSeek**打破”。2025年上半年**Deepseek R1/V3**的问世，AI巨擘抖了三抖，在4万亿攀登的路上摔了个大跟头。接下来我们继续AI巨擘创世纪系列第二篇的叙说。

**1.** **引爆点：AlexNet与深度学习的“宇宙大爆炸”**
-----------------------------------

### **1.1 舞台的搭建**

2012年6月在谷歌神秘的**“X实验室”**由**吴恩达（Andrew Ng）**与**传奇工程师杰夫·迪恩（Jeff Dean）**主导的**“谷歌大脑”**项目即被后来广为流传的“谷歌猫”实验：通过一个由**1000台服务器、16,000颗CPU**核心组成的庞大神经网络，持续三天的“静默观察”了**1000万**段未经任何**人工标注的YouTube视频**。这个数字大脑竟然能够自主学会了识别**“猫”**这一抽象概念，无需人为干预。这一标志性的**“谷歌猫”**实验首次向世界证明了大规模无监督学习的惊人潜力，通俗来讲就是大力出奇迹的土豪打法取得阶段性成功，为未来的AI革命奠定了基石。

同年时任斯坦福大学教授的**李飞飞（Fei-Fei Li）**于2007年启动的极乎疯狂的**ImageNet**项目也取得了阶段性成果：作为这个全球图像数据人工标注项目的**“总负责人”和“总包工头”**，借助**亚马逊**的众包平台（Amazon Mechanical Turk）历经数年的努力建成了一个拥有超过**1400万张图片**、被精确分类到**2万多个标签**下的庞大图像数据库。**ImageNet首次**为混乱的机器视觉领域树立了一个能公平竞技、衡量高下的**黄金标准**。

2010年，脱胎于此数据库的ImageNet**大规模视觉识别挑战赛（ILSVRC）**成为点燃了全球AI**“奥林匹克”竞赛**的火炬，直接催生了两年后那场颠覆整个行业的**深度学习大爆炸**。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbEudQoiadByDJhs1TwGGJuxFlqzEULzbM8ia8eaicYTYA29XQBcKpticKic2A/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbEiaVZrLZ3VENKhmBvoiaibJibctbX6KIkhr7cfokj9bLJQOlViaQicPVdayfA/640?wx_fmt=png&from=appmsg)

ImageNet项目：一个包含**_超1400万张图片_**_，覆盖_**_超2万个类别_**_的庞大数据库_

### **1.2** **划时代的突破：AlexNet时刻**

2012年9月30日，在李飞飞发起基于ImageNet数据集的第三届大规模视觉识别挑战赛（ILSVRC）上**AlexNet模型**横空出世——以15.3%的Top-5错误率，同时以绝对碾压的态势（亚军26.1%）一举夺魁。

**AlexNet**的胜利首次向全世界证明：深度卷积神经网络与GPU大规模并行计算的结合，是攻克复杂机器感知问题的终极路径。自此，深度学习的时代洪流被彻底点燃，成功**“引爆出圈”**。

**AlexNet**幕后英雄由多伦多大学的三位研究者共同开发：研究生**Alex Krizhevsky和Ilya Sutskever**，以及他们的导师、“深度学习教父”**Geoffrey Hinton**。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbEOibRjdbzUL6sibrNVk9ONI3nlK0nZIiaqz2HRuHUbEibY6moEK1LHnIf4w/640?wx_fmt=png&from=appmsg)

_AI教父辛顿的AlexNet团队合影，彼时伊利亚还头发茂盛_

之后的几个月，一场围绕他们团队的**“拍卖”**便已悄然上演，最终在2013年谷歌以**4400万美元**收购了他们创立的初创公司DNNresearch Inc. （凯德·梅茨记录人工智能发展历史的著作《深度学习革命》对这段历史有着非常生动的描述）。

此后，三位幕后英雄的轨迹深刻地影响了AI产业的走向：**Alex Krizhevsky**在谷歌工作五年后离开，他也是至今仍在AI教育和研究领域广泛使用的**CIFAR-10和CIFAR-100**数据集的主要创建者；**Ilya Sutskever**后来联合创立了**OpenAI并担任首席科学家**，在GPT系列大语言模型的开发中扮演了核心角色；而**Geoffrey Hinton**则与Yann LeCun、Yoshua Bengio共同获得了**2018年的图灵奖**，并在荣获**2024年诺贝尔物理学奖**后，多次公开表达了对AI未来潜在风险的担忧，与此同时呼吁加强对强人工智能发展的审视。所以，跟对导师很重要，说不定诞生下一个OpenAI就出自您之手。

### **1.3 “算力普惠”效应**

令人震惊的是支撑**AlexNet**这一历史性突破的，并非**“谷歌猫”**项目那样的千台服务器、万核CPU集群发挥大力出奇迹的土豪做法。

恰恰相反，**AlexNet**借助英伟达**CUDA平台**，仅使用了**两块当时主流的消费级显卡（GeForce GTX 580）**，历时**六天**便完成了全部训练。

这种“以小博大”的实现路径，以一种极具戏剧性的方式，彰显了GPU并行计算的惊人效率，也宣告了桌面级算力正式登上了**顶尖AI研究的殿堂**。彻底推倒了AI研究的准入门槛，在全球范围内催生了一场深刻的**“普惠效应”**。自此，世界各地的博士生、学者乃至初创公司仅凭一台高性能游戏PC便能投身于最前沿的AI浪潮，从而在草根阶层中培育出最广泛的用户基础和网络效应，不仅将**CUDA**推上学术界的标准王座，更为日后整个AI生态的指数级增长埋下了最关键的伏笔。

**2\. 共生演化：一场AI巨头间的代际之舞**
-------------------------

历史惊人地相似，又是一篇论文所引发的蝴蝶效应，再度掀起了滔天巨浪。

**AlexNet**开启了以**卷积神经网络（CNN）**为主导的计算机视觉AI浪潮，而真正将英伟达推向万亿市值巅峰的导火索来自于2017年一篇论文——**《Attention Is All You Need》**，论文所引发的**Transformer**架构革命由此催生出**生成式AI (Generative AI)** 新时代，2024年GTC大会上黄仁勋与《Attention Is All You Need》论文的七位作者历史性同台，留下珍贵的合影。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbEHprcLckIfLiaS5bicZyzvPha1XbNK3bibfO7TV7QzZaHf4c6rIy5o2Kbw/640?wx_fmt=png&from=appmsg)

黄仁勋与**《Attention Is All You Need》**论文七位作者

### **2.1 历史性的交付**

2016年**OpenAI**刚成立后不久，黄仁勋亲自登门造访并送上了世界上第一台价值12.9万美元专为AI设计的超级计算机—— **NVIDIA DGX-1** ，在**OpenAI**联合创始人**伊隆·马斯克**的共同见证下黄仁勋在机身上写下那句著名的题词：“To Elon & OpenAI team, for the future of computing and humanity.”

这一幕颇具象征意义，仿佛亚瑟王传奇中的“湖中仙女”，将神剑“Excalibur”亲手授予年轻的王者，助其开创一个属于人工智能的崭新王朝。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbE3RTUOeLFWKriac2cdvTt49wKXp18rtXN8OfZiaVkdkfUZPFMEVgicalgA/640?wx_fmt=png&from=appmsg)

**首台 DGX-1****交付****_：_**_黄仁勋和 OpenAI 联合创始人埃隆·马斯克_

### **2.2** **硬件与模型的“共振效应”**

从**GPT-3**到**GPT-5**，每一代**OpenAI**模型算法的跃迁，英伟达GPU硬件总能捷足先登、精准卡位，形成精准有效的**“共振效应”**，共同加速AI时代**“技术奇点”**的到来。

**模型**

**关键AI突破**

**上下文长度**

**英伟达架构**

**关键架构创新**

**GPT-3** 

情境学习 (In-context Learning)

2,048 tokens

**Volta (V100)**

**第一代 Tensor Cores：FP16/FP32**混合精度计算

**GPT-4** 

多模态 (Multimodality)

32,768 tokens

**Ampere (A100) / Hopper (H100)**

TF32精度 (Ampere): 原生加速，

**Transformer**引擎 (Hopper): 支持FP8精度；

**GPT-5** 

代理式AI (Agentic AI)

400,000tokens (API)

**Blackwell (B100/B200)**

服务于推理引擎(Reasoning Engines) 的全新第二代**Transformer**，支持FP4精度。

**3\. 巩固壁垒：从卖铲人到“AI工厂”**
------------------------

随着AI大模型走向**“大力出奇迹”**的规模化竞争，GPU之间有效的通信效率成为新的瓶颈。

### **3.1 Mellanox的关键收购**

2019年3月，英伟达宣布以约 69亿美元的现金收购以色列网络设备公司**Mellanox Technologies**（InfiniBand高速网络技术的绝对领导者），同时将GPU与Mellanox的网络技术深度整合进入数据中心业务板块，后来数据中心产品在市场上大放异彩，业绩屡创新高，成为AI巨擘中最具商业潜力、最璀璨夺目的皇冠上的明珠，2025年仅仅第三季度数据中心业务的利润就足以“回购”四个**Mellanox Technologies**。

### **3.2 MoE悖论：****新挑战与旧优势**

2025年1月27日众所周知**DeepSeek**发布最新的R1模型，直接导致英伟达市值在短期内蒸发近**6000亿美元**。

2025年9月18日由**DeepSeek**团队共同完成、梁文锋担任通讯作者的**DeepSeek-R1**推理模型研究论文，首次登上了国际权威期刊**《自然（Nature）》的封面**，除了披露更多模型训练的细节，并正面回应了模型发布之初的蒸馏质疑。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbEsFic3Hnt0XkXGvlo2TX2ficUibp92HYT3K5Id8SIcke44sHbm8bZ7FXmw/640?wx_fmt=png&from=appmsg)

_梁文锋《自然（Nature）》周刊论文_

**4\. 登顶之路：迈向四万亿的阶梯**
---------------------

我们一起回顾一下AI巨擘创世纪之**4万亿**的封神之路几个关键万亿级里程碑节点，看看69亿美元收购**Mellanox**的交易，如何完美诠释了何为**“价值引爆”**。如今Mellanox并入数据中心业务板块以后，仅一个季度的利润就足以“回购”**四个Mellanox，**有种站在巨人的肩膀上火箭起飞的感觉。

●**一万亿美元 (2023年5月):** **ChatGPT**的引爆出圈带动**H100**芯片卖爆了，数据中心业务**创历史新高**——2024财年第一季度营收创下42.8亿美元；

●**两万亿美元 (2024年2月):** 数据中心业务**又创新高**——2024财年第四季度营收184亿美元（同比增长高达409%）；

●**三万亿美元 (2024年6月):** **新一代Blackwell**架构成功点燃市场，数据中心业务**又又创新高**——2025财年第一季度营收高达226亿美元（同比增长427%）；

●**四万亿美元 (2025年第三季度):** 随着**Blackwell架构**进入大规模出货阶段，数据中心业务**又又又创新高**——2026财年第二季度营收达到**314亿**美元（**首次突破300亿美元**大关），同时创下**4.31万亿**美元的阶段性高点。

当然，4万亿美元的封神之路除了在内部取经路上降妖除魔打怪升级以外，还要抵挡来自外部市场的“滑铁卢”、“黑天鹅”、“拦路虎”、“行业地震”带来的震荡冲击，如2003年ATI将英伟达逐出微软下一代Xbox供应链、2008年GPU“颠簸门”质量危机、2018年加密货币“矿难”、2022年400亿美元收购ARM失败、2025年的众所周知**DeepSeek R1/V3**相继发布、**最大客户（谷歌(TPU)、亚马逊(Trainium/Inferentia)、微软(Maia)等）**加速自研AI芯片进程等。  

如今的商业世界没有所谓的纯甲乙方关系，更多的是求同存异、合作共赢关系，2025年9月18日，英伟达将斥资50亿美元入股英特尔，一举成为大股东！英特尔将为英伟达定制AI数据中心所需的x86 CPU，Intel股价瞬间飙升30%，这不仅仅是两大巨大技术上的珠帘合璧，更是在资本市场的一次完美合龙，未来“双航母战斗群”在计算帝国又可以在比较长时间所向披靡，呈现一超多强的局面，或许未来我们可以用上英伟达集成显卡、超融合CGPU卡（CPU和GPU）。

![](https://mmbiz.qpic.cn/mmbiz_png/UPhWkN3gKG5bicvltvibjzd01VJaic1vFbEiaOCZA4EedXcj6FXtb29ibRP3Y11bzotibXh4wBJlpyRicvnouChNM7JXw/640?wx_fmt=png&from=appmsg)

  

**5\. 护城河：坚不可摧的四大支柱**
---------------------

4万亿美元AI帝国路上 三大杀手锏 助力AI巨擘在披荆斩棘的路上铸造强有力的铠甲：

●**硬件/芯片 (Hardware/Chips):** 占据全球数据中心AI训练芯片市场超95%的绝对份额，新时代**“黄氏定律”**继续一脉相承（两年一代：**Hopper → Blackwell → Rubin**）。

●**软件/生态 (Software/Ecosystem):** 百亿豪赌建造的**CUDA**产品和开发生态，拥有来自全球各地的**400万**开发者共同围绕着**CUDA丰**富的专有库（**如cuBLAS, cuDNN, NCCL, TensorRT**）编写了数以亿行计的深度依赖代码，与此同时活跃的开发者社区、海量的教程文档、数万名认证专家构成了超越时间和空间的技术**CUDA技术后援团**。

●**高速互联网络 (High-Speed Interconnects):** 在**Scale-up**层面通过第五代**NVLINK和NVswith**组合实现高带宽、低时延、无阻塞的GPU互联网络，在**Scale-out**层面采用**InfiniBand**专用硬件与拥抱开放以太网络**Spectrum-X**一起实现GPU集群和GPU集群间的高速互联。

当然也有基于上述三大杀手锏的组合提供“拎包入住”式的AI全栈解决方案 (Full-Stack Solutions)，如**DGX SuperPOD和GB200 NVL72**，深刻演绎了从“卖铲人”到“AI工厂”的角色转变。

从**Dennys餐厅**一张**4万**美元的商业蓝图到如今一座价值**4万亿**美元的算力帝国，英伟达用三十年时间为我们书写了一部波澜壮阔、蜿蜒曲折、惊心动魄的崛起史诗。

站在**4万亿美元**的巅峰之上面向来自四面方的追赶者——从芯片巨头到云服务商，乃至开源社区的范式挑战——英伟达将如何加固其壕堑，捍卫这座用远见和耐心铸就的算力帝国？

关于未来的攻守之战，**AI巨擘创世纪系列**，将为您持续解码。