---
eid: 906f019ff9716d0ed67bd30bc4a0e6aea74fd4b3
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
一文掌握ASIC半导体芯片知识
===============


以下文章来源于智能计算芯世界 ，作者浩仔

[

![](http://wx.qlogo.cn/mmhead/Q3auHgzwzM4ONlceHMYss7hGyk8VbObFSZv6HkSrboyxiaL4ygDCtfg/0)

**智能计算芯世界** .

聚焦人工智能、芯片设计、异构计算、高性能计算等领域专业知识分享。

](#)


​


ASIC (Application Specific Integrated Circuit )芯片是专用集成电路，是针对用户对特定电子系统的需求，从根级设计、制造的专有应用程序芯片，其计算能力和计算效率可根据算法需要进行定制，是固定算法最优化设计的产物。ASIC 芯片模块可广泛应用于人工智能设备、虚拟货币挖矿设备、耗材打印设备、军事国防设备等智慧终端。


在硬件层面，ASIC 芯片由基本硅材料、磷化镓、砷化镓、氮化镓等材料构成。在物理结构层面，ASIC 芯片模块由外挂存储单元、电源管理器、音频画面处理器、网络电路等IP核拼凑而成。同一芯片模组可搭载一个或几个功能相同或不同的ASIC 芯片，以满足一种或多种特定需求。


本文来自“[ASIC半导体芯片基础知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731269&idx=2&sn=2db6fb1313253395c5412fc46707e207&scene=21#wechat_redirect)”。


**ASIC 芯片分类**


（1） 根据定制程度不同，ASIC 芯片可被分为全定制ASIC 芯片、半定制ASIC 芯片及可编程ASIC芯片。


**① 全定制ASIC 芯片**


全定制ASIC 芯片是定制程度最高的芯片之一，研发人员基于不同电路结构设计针对不同功能的逻辑单元，于芯片板搭建模拟电路、存储单元、机械结构。逻辑单元之间由掩模版连接，ASIC 芯片掩模版也具备高度定制化特点。


全定制化ASIC 芯片设计成本较高，平均每单位芯片模块设计时间超过9 周。该类芯片通常用于高级应用程序。


相对半定制化ASIC 芯片，全定制化ASIC 芯片在性能、功耗等方面表现优秀。如应对相同功能，在同种工艺前提下，全定制化ASIC 芯片平均算力输出约为半定制化ASIC 芯片平均算力输出的8 倍，采用24 纳米制程的全定制化ASIC 芯片在性能上优于采用5 纳米制程的半定制化ASIC 芯片。


**② 半定制ASIC 芯片**

构成半定制ASIC 芯片的逻辑单元大部分取自标准逻辑单元库，部分根据特定需求做自定义设计。相对全定制ASIC 芯片设计成本较低，灵活度较高。


根据标准逻辑单元和自定义逻辑单元数量搭配模式不同，半定制ASIC 芯片可细分为门阵列芯片和标准单元芯片。


**a、 门阵列芯片**


门阵列ASIC 芯片包括有信道门阵列、无信道门阵列和结构化门阵列。门阵列ASIC 芯片结构中硅晶片上预定晶体管位置不可改变，设计人员多通过改变芯片底端金属层等方式调整逻辑单元互连结构。


**有信道门阵列ASIC 芯片：**该类芯片晶体管位置高度固定，设计人员可在晶体管行之间预定义的空白空间进行电路布局；


**无信道门阵列ASIC 芯片：**无信道结构下，晶体管行之间不存在电路布局空间，设计人员通常于门阵列单元上方进行布线；


**结构化门阵列ASIC 芯片：**该结构包括基本门阵列行及嵌入块。嵌入块可提高线路布局灵活度，但对芯片体积构成限制。该结构下，线路布局面积使用效率较高，设计成本较低，周转时间较短。


**b、 标准单元**


该类ASIC 芯片由选自标准单元库的逻辑单元构成。设计人员可按算法需求自行布置标准单元。除标准单元外，微控制器、微处理器等固定块也可用于标准单元ASIC 芯片架构。


**③ 可编程ASIC 芯片**


广义而言，可编程ASIC 芯片可分为FPGA 芯片和PLD 芯片。在实际生产过程中，将FPGA 芯片列为不同于ASIC 芯片的研究机构和企业数量不断增加，故本报告仅将PLD（Programmable Logic Device）视为可编程ASIC 芯片子类别。


PLD 亦称可编程逻辑器件，在结构上包括基础逻辑单元矩阵、触发器、锁存器等，其互连部分作为单个模块存在。设计人员通过对PLD 进行编程以满足部分定制应用程序需求。


（2） ASIC 芯片可根据终端功能不同分类为TPU 芯片、BPU 芯片和NPU 芯片。


① TPU 为张量处理器，专用于机器学习。如Google 于2016 年5 月研发针对

Tensorflow 平台的可编程AI 加速器，其内部指令集在Tensorflow 程序变化或更新算法时可运行。


② BPU 是大脑处理器，是由地平线科技提出的嵌入式人工智能处理器架构。


③ NPU 是神经网络处理器，在电路层模拟人类神经元和突触，并用深度学习指令集直接处理大规模电子神经元和突触数据。


**ASIC芯片特点**

CPU 等传统芯片通过读取、执行外部程序代码指令而生成结果，相对而言，ASIC 芯片读取原始输入数据信号，并经内部逻辑电路运算后直接生成输出信号。


**（1） 优点：**

相对CPU、GPU、FPGA 等类型芯片，ASIC 芯片在专用系统应用方面具备多元优势，具体表现在如下几方面。


**① 面积优势：**ASIC 芯片在设计时避免冗余逻辑单元、处理单元、寄存器、存储单元等架构，以纯粹数字逻辑电路形式构建，有利于缩小芯片面积。应对小面积芯片，同等规格晶圆可被切割出更多数量芯片，有助于企业降低晶圆成本。


**② 能耗优势：**ASIC 芯片单位算力能耗相对CPU、GPU、FPGA 较低，如GPU 每算力平均约消耗0.4 瓦电力，ASIC 单位算力平均消耗约0.2 瓦电力，更能满足新型智能家电对能耗的限制。


**③ 集成优势：**因采用定制化设计，ASIC 芯片系统、电路、工艺高度一体化，有助于客户获得高性能集成电路。


**④ 价格优势：**受到体积小、运行速度高、功耗低等特点影响，ASIC 芯片价格远低于CPU、GPU、FPGA 芯片。当前全球市场ASIC 芯片平均价格约为3 美元，远期若达到量产规模，ASIC 芯片价格有望保持持续下降态势。


**（2） 缺点：**

① ASIC 芯片定制化程度较高，设计开发周期长，成品需要做物理设计和可靠性验证，面市时间较慢。


② ASIC 芯片对算法依赖性较高。人工智能算法高速更新迭代，导致ASIC 芯片更新频率较高。


③ 因ASIC 芯片定制化程度较高，研发周期相对漫长，扩大了ASIC 成品被市场淘汰的风险。


**ASIC 芯片产品介绍**

① 谷歌于2016 年推出TPU，谷歌旗下2017 版AlphaGo 物理处理器中镶嵌4 个TPU，可支持谷歌云TPU 平台和机器学习超级计算机。


② IBM 通过模拟大脑结构于2014 年8 月推出制程为28 纳米的第二代TrueNorth芯片，可应用于实时视频处理。


③ 英特尔于2017 年推出Xeon 系列ASIC 芯片。该系列芯片可独立充当处理器，无需附加主机处理器和辅助处理器，可应用于机器深度学习。


④ 斯坦福大学推出基于新神经形态计算架构的ASIC 芯片运算速度为普通电脑9,000倍，可模拟约100 万个大脑神经元、几十亿个突触连接。


⑤ 新兴科创企业将ASIC 芯片应用拓展至安防、辅助驾驶、传统家电、智慧医疗等领域。


中国 ASIC 芯片产品销售规模持续增长依据包括但不限于以下因素：

① 边缘计算领域将成为专用深度学习 ASIC 芯片主要营收领域。

② 移动通信设备、头显设备（AR、VR、MR）、平板电脑、无人机、智能家居设备等消费性电子产品将成为 ASIC 芯片产品集中应用领域。

③ 以图形架构为基础的深度学习处理器盛行，ASIC 更适用于图形架构运算环境。

④ 预计 2022 年前后，能够同时进行训练和推理的人工智能终端设备将更加普及，ASIC芯片将被大量导入该类设备。


**GPU技术篇**

*   [GPU分析：全球竞争格局与未来发展](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514143&idx=1&sn=4cebf523260f0a61fd3baf14d8d301b9&chksm=faa24015cdd5c903f5ac2d6297ae77204312775bf317123b2186636e856dbd9b1e9be8bb1c5e&scene=21#wechat_redirect)

*   [2023年GPU显卡技术词条报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513898&idx=1&sn=2ee545c10f3717c7fb2e529870430e5b&chksm=faa24f20cdd5c6365eceba7db775b9390cb3e98b1696c8938afae0d189f87496c5803c129735&scene=21#wechat_redirect)

*   [英伟达GPU龙头稳固，国内逐步追赶（详解）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512085&idx=1&sn=6ae114f463ab94cbfc7124f88942d318&chksm=faa2481fcdd5c10902de362a30cd7db7fc1b90921c1c9acd749c234ae2b8027f9568c20b4465&scene=21#wechat_redirect)

*   [GPU/CPU领域散热工艺的发展与路径演绎](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510156&idx=1&sn=a08984a7196a9c666e56c79cdcd96d8a&chksm=faa25086cdd5d990a0b01a97c5f7af309dab1a69e3c5361369655fc486893e8509c8255a9481&scene=21#wechat_redirect)

*   [探析ARM第五代GPU架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509654&idx=1&sn=7e4922d34dc9dc59ab1c873ce9b052a5&chksm=faa25e9ccdd5d78a83f710e0452795874b267b37ef16a87bf602854d90190306ca7b8f13e22e&scene=21#wechat_redirect)

*   [新型GPU云桌面发展白皮书](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509640&idx=1&sn=7d112db9e4ca01957059345e3ef88ec1&chksm=faa25e82cdd5d7942050c59c831e117e79ba457b1e058b44b1e5bf8b7a26ace7822ccfc21f1d&scene=21#wechat_redirect)

*   [十大国产GPU产品及规格概述](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509584&idx=1&sn=1ba56b863b96478ca91f4e6ae1de5e4b&chksm=faa25e5acdd5d74c4b3646c4f84880f2d0b4ca5eb72dbd8971199b392b2a5813fc09eefcfadf&scene=21#wechat_redirect)

*   [GPU平台生态：英伟达CUDA和AMD ROCm对比分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508827&idx=1&sn=5befbf93a19518cafadc353bc915e717&chksm=faa25b51cdd5d247b3cd1debc9f6d4bfb265983b41b5cbc45d54b962e4b494a51616872bbb55&scene=21#wechat_redirect)

*   [GPU竞争壁垒：微架构和平台生态](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508253&idx=1&sn=a1811a1c11ba6e29936bf8440badc426&chksm=faa25917cdd5d001081afcacb44149b8c550eb10ba60c0581745348465827ccfdfc50260fb9e&scene=21#wechat_redirect)

*   [GPU微架构、性能指标、场景、生态链及竞争格局（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508015&idx=1&sn=ccfceba7f964886bd2f152c8d3495b05&chksm=faa25825cdd5d133d0aa68d3510065bf089ce1035672c130d690afaec1edeabd19c9d7363d32&scene=21#wechat_redirect)

*   [大模型训练，绕不开GPU和英伟达](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507549&idx=1&sn=732da6c9dee7405da66cd773deeb4b47&chksm=faa22657cdd5af41b089e73250d7404a5b59b72ef5882ad40ef73975e7bd509b0b157bd0e9bf&scene=21#wechat_redirect)

*   [Nvidia/AMD竞争：GPU架构创新和新兴领域前瞻探索](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247506257&idx=1&sn=02822bc3e60b0e13ca32ccde8b85f772&chksm=faa2215bcdd5a84d61de3c7329a15339c637ba5b9e372e3fca673828310ebf4e66f5778baf5f&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)

*   [独立GPU市场，AMD份额大跌？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505915&idx=1&sn=9494422c159a126b013ce8662f7a4633&chksm=faa22ff1cdd5a6e7f9b3f6b301f8d96ade9f7b82d3f214686f4907cb4f1c77af1690eb615da2&scene=21#wechat_redirect)

*   [CPU渲染和GPU渲染优劣分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505875&idx=1&sn=4df17f8620ab1ecbb3a7e90379a54c99&chksm=faa22fd9cdd5a6cfc92c54e74da2b22b2f36eb4cc6e84909b94f54ddad9d4941306ba4712b7e&scene=21#wechat_redirect)

*   [NVIDIA Hopper GPU：芯片三围、架构、成本和性能分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505715&idx=2&sn=4f79ac9ace79109fc20c1cc743eece87&chksm=faa22f39cdd5a62fcdaa93bfb161f5b288c53ce146dcb5297c1b1851ba92d4a8a3193fcea575&scene=21#wechat_redirect)

*   [国内GPU厂商及细分行业前景（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505711&idx=1&sn=fa01a833977f8533e1227c701c357ee6&chksm=faa22f25cdd5a633849175e8055f5dcf912d22e76538d684b16bde925f9bac92a5496c75b19d&scene=21#wechat_redirect)

*   [ChatGPT对GPU算力的需求测算与分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505639&idx=1&sn=b4c392a2a1476d3ce8d00c8a61856d62&chksm=faa22eedcdd5a7fbf1dbd36cf7d1bfe3e231e01d5560a529603f2c5a4fbe20c78336915dce2f&scene=21#wechat_redirect)

*   [AMD RDNA2 GPU架构详解](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505675&idx=1&sn=8c10b255e602bd6730df78890aa072c7&chksm=faa22f01cdd5a61710c8793538c24eed56034f285237f2f410e098441806e303d0e10536ab57&scene=21#wechat_redirect)

*   [GPU研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247505410&idx=1&sn=d83f375bc0e0a5b3fbaa9b9f4c1127de&chksm=faa22e08cdd5a71ec147c6395bb54b9e14ea5f6fcaa0f7c0a19414b14a2495b5bc472ff74990&scene=21#wechat_redirect)


更新提醒：“[**存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”和“[**服务器基础知识全解(终极版)**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&chksm=83e8d3d1b49f5ac70927726b4c2e0f63a16204ec74ba056669b2425e02fea83793ffd10ca6d8&scene=21#wechat_redirect)”已经更新发布，还没有获取的读者，请在点击“原文链接”在微店留言获取（PDF阅读版本）。


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
