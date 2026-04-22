---
eid: 0d8ad555f845c2cefe9167196af927e67b031c3d
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: []
---
国产CPU：一文掌握指令集概念
===============


提醒：请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取更新**（发送更新打包链接），后续所有更新均免费发放（**目前44本资料**）。

**获取清单：**

****人工智能芯片技术深度分析**、****InfiniBand架构和技术实战总结(第二版)、****Infiniband技术规范和协议解析、******人工智能芯片技术深度分析**、****存储系统基础知识全解（PPT版）、****服务器基础知识全解(PPT版)**、**SSD闪存技术基础知识全解（PPT版）**（持续更新中...）。

现代处理器的主要指令集架构（ISA）包括：x86指令集架构、RISC指令集架构。

*   CISC尽可能将任务一次性做完，高效但费脑（性能高、功耗大）；

*   RISC则是将任务拆解，分次做完，虽然对个人能力要求不高（性能低、功耗小），代价是效率更低。


其中，x86可以划分为x86-32（英特尔）、x86-64（英特尔）、AMD64（AMD）等三种。RISC可以划分为ARM、MIPS、Alpha、RISC-V。国产CPU在信创市场已形成“四种技术路径（x86、ARM、MIPS、Alpha）、六大主要厂商（兆芯、海光、鲲鹏、飞腾、龙芯、申威）”的发展格局。

**1、x86指令集**
============

第一个方面，x86指令集为了保持二进制的兼容性，即：上一代芯片的应用程序仍然能运行在下一代芯片中，使之前后系列的芯片成为一个“系列机”，扩展了许多新的指令，导致x86指令集的规模不断膨胀。

第二个方面，x86指令集在设计时，采取了一种强指令的方式，即：一条指令可以完成非常强大的功能。例如，一条指令可以完成内存不同位置的整个运算过程，或将一块数据直接从内存的一个位置移动到另一个位置，而且这种强大的操作是在1个时钟周期内完成的。


上图列出了英特尔官方统计的指令数量变化。在将近40年的发展历史中，x86由不足200条指令到今天超过1600条指令。


上图列出了x86指令集的MOV指令种类，其可以跳过一系列底层的微操作，实现一个较为复杂的指令功能。

基于以上的设计理念，x86指令集有以下的优点或缺点。注意，缺点也许是优点，优点也许是缺点，这是马克思辩证唯物主义的思想。

*   由于需要兼容以往的历史版本，x86的硬件设计复杂，这也成为了其历史包袱。但是，塞翁失马、焉知非福，二进制的兼容性获得了IBM的强力支持，让英特尔快速占领了PC和台式机市场。

*   一条指令的功能很强，这降低了对编译器的要求。另外，不需要考虑那么多的底层指令，早期的汇编程序员面对x86编程时也较为轻松。

*   多条高效率的指令并行，让单个核的性能强大。早期的处理器，单核架构足以满足应用需求。

*   必须要大量的冗余晶体管，以实现这种CISC复杂指令集设计。冗余的晶体管带来了大量的面积和功耗开销。


如今，x86指令集在笔记本、台式机、服务器等场景取得了近乎垄断的优势，和IBM有着紧密的联系。可以说，IBM的选择成就了x86指令集的今天，并成就了英特尔这家曾经名不见经传的小公司。

以上两段文字引自technews、半导体行业观察，其简要描述了IBM早期的选择及其巨大的市场成功。

**2、ARM指令集**
============

在上世纪80年代，计算机科学家们分析了大量的程序，发现80%的指令是很少用到的，处理器频繁地使用20%的那部分指令，比如Load指令、条件分支指令、Store指令、比较指令。如下图所示，该表格引自《计算机体系结构：量化研究方法（第六版）》。作者是David Patterson、John Hennessy。

关于ARM深入知识，请参考文章“[ARM处理器架构和天梯图解析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739689&idx=2&sn=4193845c0742a3bb4ea9ec9fe209e3cc&chksm=83e8d588b49f5c9e87db5b359d024e0ca1f3277db58a7248eac10cde4188fae782d86c683009&scene=21#wechat_redirect)”、“[ARM v8处理器概述、架构、及技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738653&idx=1&sn=dd7265ce3fe259dd52c715b41cfbe99e&chksm=83e8c9bcb49f40aac470a0b08e029627eac9380be9406aad2cf54bcff013c9651b26c742bd4d&scene=21#wechat_redirect)”、“[飞腾系和鲲鹏系：国产Arm架构CPU服务器正在崛起](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738520&idx=1&sn=ad8788ebcdcda9349a6526273f1cbbb3&chksm=83e8c939b49f402fa431ba2bf9a96272cd8565d81684f230096005f2067e8f552e24de2d5b25&scene=21#wechat_redirect)”、“[收藏：从全球超算战略看ARM指令架构在HPC领域的发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736880&idx=1&sn=d504e7c6d365d2ac6e8bee43e942a8da&chksm=83e8ce91b49f47871be00311f65092c0e455fb55087dc8d69b3846a8f496fb5877488959e044&scene=21#wechat_redirect)”、“[亚马逊最新Arm服务器芯片详解](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650732900&idx=1&sn=4fc485f5c67e03624c546c3e34211697&chksm=83e93f05b49eb6137db05be3485ce7de54c53ec26a6218807f594cd9bc10bb6ab69684c02194&scene=21#wechat_redirect)”和“[计算芯片变革：ARM取代x86成为趋势](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731153&idx=1&sn=14fe9dd5f36753bdecc7ff28193ebe5e&chksm=83e934f0b49ebde6e767277548de1b490731494d864e07f16717192853c0b015a667af32c933&scene=21#wechat_redirect)”等。


因此，早期的RISC指令集、MIPS指令集应运而生，它们砍掉了大量不常用的冗余指令，只保留了最基本、最常用、功能最简单的指令集合。基于这种RISC指令集设计的处理器架构代表是ARM架构，为了便于不同客户进行定制化修改，其每代均会推出以下三个授权版本：

*   Cortex-A内核，面向高性能应用。

*   Cortex-R内核，面向实时系统。

*   Cortex-M内核，面向嵌入式设备场景。


相比于x86指令集（CISC复杂指令集），ARM这种RISC精简指令集的变化主要是：

第一个方面，原来大量的冗余指令，以及由于历史原因兼容的指令，都在统计结果的基础上予以删除。

第二个方面，原来的一条x86强指令，在ARM中被多条基本的简单指令替代。

举一个例子：CISC提供的乘法指令，调用时可完成内存a和内存b中的两个数相乘，结果存入内存a，需要多个CPU周期才可以完成；而RISC不提供“一站式”的乘法指令，需调用四条单CPU周期指令完成两数相乘：内存a加载到寄存器，内存b加载到寄存器，两个寄存器中数相乘，寄存器结果存入内存a。

基于以上的设计理念，或者说，在这样的底层逻辑下，ARM指令集的处理器架构有如下优点或缺点：

*   砍掉了大量的x86冗余硬件设计，使得DEC译码器的设计更加简单，节省了大量的面积和功耗开销。

*   一条ARM指令的功能更加单一和基本，这种指令相比于x86的强指令可以称之为”弱指令“，执行这样的弱指令所需的功耗进一步降低。

*   由于原来一条x86强指令就可以搞定的事情，在ARM这里需要多条弱指令组合来做，大幅提高了编译器的设计难度，同时提高了汇编语言编程的难度。

*   由于ARM指令集的处理器，相比于x86指令集的处理器，其在硬件结构上更加简单，因此，单个ARM核的面积和功耗更小，但是其性能也更弱小。这就导致了我们堆叠多个弱小的ARM核来打一个强大的x86核。


**3、RISC-V指令集**
===============

RISC架构随后经历了RISC-I（1981）、RISC-II（1983）、RISC-III（1984）到RISC-IV（1988）四代，却始终未能得到重视。但在这个过程中，RISC的设计理念催生一系列新架构如MIPS、IBM PowerPC以及现在统治移动边缘端的ARM。

关于RISC-V深入知识，请参考文章“[RISC-V科普：理解开源ISA架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650733414&idx=1&sn=ca0cfb5a4a1fa44acafad783a35fc279&chksm=83e93d07b49eb411887d2be171c020493c55934f0d6922ba1a589a9f706d06ca0075a7907a8d&scene=21#wechat_redirect)”、“[玄铁RISC-V处理器入门及实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742328&idx=1&sn=626ba8b0e38b4b668855ff7dc0f1d561&chksm=83e8d859b49f514f14fc0502562ebe15e9a6476c4704713cfe816c822c50e9db04ab634a67d0&scene=21#wechat_redirect)”、“[开放指令集与开源芯片发展报告（RISC-V和MPIS）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728803&idx=1&sn=6ff5a8708c311da848fc3637a9076c0d&chksm=83e92f02b49ea6141e9b82d5bfd821a13c16c30ab2958c1b4646dc1a9e7f9d514c69a2dff868&scene=21#wechat_redirect)”、“[关于RISC-V和开源处理器误区解读](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728567&idx=1&sn=0845ea9373c0af118c1e452c74591f31&chksm=83e92e16b49ea7004c6e789e66e34bb5ca2971f3d5de08633b3bd6a3dddc0de73bf351a19fc4&scene=21#wechat_redirect)”、“[深度：RISC-V指令集架构和全球落地](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728067&idx=2&sn=3bf1a34adfbc1080bb2ed1d6d11a7352&chksm=83e920e2b49ea9f4e81992c5b8913d00d8333a10966c1ff1a8db1558a21746a24a8c3ed414d5&scene=21#wechat_redirect)”、“[深度：RISC-V技术和指令集架构](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728540&idx=2&sn=cb74fe5f6ccec6f04718c4245ebcf1c8&chksm=83e92e3db49ea72b71dec86af4402cc1cdb8612fb4bddcd846b989780736d34305bb10dfb638&scene=21#wechat_redirect)”和“[深度报告：RISC-V架构分析（50页PPT)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650727966&idx=1&sn=fe306c6601f1f3c577f707d619ce338f&chksm=83e9207fb49ea9698c6ea41a6a3e84eef4bad89178bbfa5b62ac6e6a0ba1b2a6bfe2d9d17ae6&scene=21#wechat_redirect)”。


21世纪初期，受当时开源运动在操作系统和应用软件领域取得了巨大成功（如Linux等）的影响，为开源芯片设计带来了崭新的前景。

大家认为，RISC-V有望创造继x86、Arm之后的第三波芯片浪潮。RISC-V的灵活性，对定制化、碎片化场景的支撑力度良好，因此目前主要应用于物联网等终端领域，但在电脑、服务器等领域也已经有了一些尝试。国内RISC-V发展重要事件有：

*   2018 年9 月 中国RISC-V 产业联盟宣布成立。

*   2018 年11 月 中国开放指令生态（RISC-V）联盟宣布成立，由倪光南院士担任联盟理事长。

*   2018 年11月 RISC-V 基金会中国顾问委员会宣布成立。

*   2019 年7月 阿里巴巴平头哥发布高性能玄铁910 RISC-V 处理器。

*   2019 年8月 兆易创新发布全球首个基于RISC-V 内核32 位通用MCU。

*   2020 年3月 基金会总部从美国搬迁到瑞士，宣称是规避政治风险。

*   2023年8 月，RISC-V中国峰会在京开幕，中国工程院院士倪光南、RISC-V国际基金会CEO 卡莉斯塔·雷德蒙德等出席峰会。

*   2023年11月，阿里平头哥推出了三款基于RISC-V架构的玄铁系列处理器，即将大规模商用。


**4、指令集总结**

这两种指令集之间的关系就好比是两种不同的烹饪风格。有些厨房可能更偏向于复杂多样的烹饪方式，而有些厨房则更喜欢简单高效的烹饪方式。同样地，CPU的设计者可以根据不同的需求选择使用CISC或者RISC指令集来设计CPU，以满足不同的应用场景和性能要求。

*   x86架构：封闭架构，由英特尔和AMD牢牢掌握话语权，AMD给HG授权zen1架构；VIA（台湾威盛）曾获得x86架构Licence授权，后来被Z芯收购；20多年来没有第四家授权，其他芯片公司想用也用不了。

*   主流架构，生态好，由于被Intel和AMD垄断导致封闭状态，影响了国产x86 CPU厂商的创新进程，目前仍然主要处于“消化、吸收”与“小创新”阶段，但其优势在于能兼容Wintel等原有x86生态；

*   Arm架构：开放架构，虽然由Arm公司所有，但授权开放，需要花钱购买。目前，H为和F腾拥有ARM v8架构永久性授权；阿里平头哥、中兴等国内厂商购买了ARM v9 架构IP授权。

*   主流架构，生态较好，由于开放授权的商业授权模式，使得国产ARM CPU厂商能够进行更大程度的创新，使得更自主，但需要付出昂贵的授权费。至于是否发展中国自主的ARM v9指令集（进入自主创新阶段），目前无法知悉，但考量因素肯定与生态有关，可能还没有到跟国际ARM生态“脱钩”阶段，毕竟ARM生态在快速追赶x86。

*   MIPS架构：开放架构，目前已开放了MIPS指令集的R6版本，以Wave Computing管理，但也难挽颓势，最后宣布终止开发，加入RISC-V基金会。LX前期基于MIPS架构授权研发，后衍生出LoongArch自主架构。

*   小众架构，生态弱，加上Wave Computing母公司“叛变”加入RISC-V基金会，国产CPU厂商不得不踏上“自主创新”阶段，直接牺牲掉MIPS原本就单薄的生态。自主创新固然难得可贵，但是需要重新构建自主生态，可谓是“任重道远”。

*   Alpha架构：开放架构，目前已经无实体主张该指令集的权利，但相关专利已被HP、Intel等瓜分。申W前期基于Alpha架构，后衍生出SW64自主架构。

*   小众架构，生态弱，加上很早就没“妈”了（无实体公司运营），所以国产CPU厂商选择“自主创新”，自然是顺理成章！自主创新固然难得可贵，但是单薄的生态，注定只能在小众市场进行落地。

*   RISC-V架构：开源架构，最特殊，不属于任何机构或国家，开源免费，想用就用，运营成本全靠基金会的兄弟们帮衬。由阿里平头哥主导，越来越多的创业公司加入RISC-V架构阵营。


关于CPU、服务器和存储详细技术及资料获取，请参考“[下载提醒：服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”，“[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)”、“[2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)”、“[2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744183&idx=1&sn=746c077657af91dbfdd746c42b4847a7&chksm=83e8e316b49f6a00d6034a396157decd73ce0e9eac94587040a98506484214884ef2d0ddd58f&scene=21#wechat_redirect)”、“[2023服务器产业链及市场竞争格局](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741387&idx=1&sn=55a02afd0d17077589e6c1a08715db10&chksm=83e8dceab49f55fc26e4a5517aad3dd948b201276d25d50ba7d22c44bb781b510d2faf5b3eed&scene=21#wechat_redirect)”、“[存储系统关键技术全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744809&idx=1&sn=a4cdc160176f3730fc812eb0a98836b8&chksm=83e8e188b49f689e141d705b9e63f6dc1861027c21897c14183b75cf751b6093c709d3e676c2&scene=21#wechat_redirect)”、“[**更新下载：存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”、“[存储芯片技术基础知识介绍（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744012&idx=1&sn=8d797a8085babdb6e7c5b5948bc745c7&chksm=83e8e2adb49f6bbb83b7148e1b40cd222907e4ffba26e4d9e6e4bd6506e7749e28a3324b6408&scene=21#wechat_redirect)”等等。

**相关阅读：**

[IA-64与x86-64处理器介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745279&idx=1&sn=93ee4ab4fa63e8dff89bc36fe72a0853&chksm=83e8efdeb49f66c8c447c97423b631d41cfb596389f870dcc60708ca9db5f59efdf304a61bc6&scene=21#wechat_redirect)

[从X86到ARM，跨越CPU架构鸿沟](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745252&idx=1&sn=7b6bf25a5a5bfe2fc705f89f44060699&chksm=83e8efc5b49f66d3d8e91018d473844378216ce70bfa2b1825d0ace4be904b8245037d040d77&scene=21#wechat_redirect)

[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)

[2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)

[ARM与x86：有何区别？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744890&idx=1&sn=16a070431e1b54ea72b58d2e9f99d90e&chksm=83e8ee5bb49f674db5f6a0c1ad2817c0c94ab7b844355a5af2c30f5abd634e14636864df6e56&scene=21#wechat_redirect)


**申明：**感谢原创作者的辛勤付出。本号转载的文章均会在文中注明，若遇到版权问题请联系我们处理。
