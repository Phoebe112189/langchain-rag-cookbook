---
eid: bb82d05ebdb05ac3222874e2a51ff44b04913716
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
英伟达AI服务器NVLink版与PCIe版的差异与选择


在人工智能领域，英伟达作为行业领军者，推出了两种主要的GPU版本供AI服务器选择——NVLink版（实为SXM版）与PCIe版。这两者有何本质区别？又该如何根据应用场景做出最佳选择呢？让我们深入探讨一下。

关于CPU、服务器和存储详细技术，请参考“[下载提醒：服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”，“[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)”、“[2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)”、“[2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744183&idx=1&sn=746c077657af91dbfdd746c42b4847a7&chksm=83e8e316b49f6a00d6034a396157decd73ce0e9eac94587040a98506484214884ef2d0ddd58f&scene=21#wechat_redirect)”、“[2023服务器产业链及市场竞争格局](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741387&idx=1&sn=55a02afd0d17077589e6c1a08715db10&chksm=83e8dceab49f55fc26e4a5517aad3dd948b201276d25d50ba7d22c44bb781b510d2faf5b3eed&scene=21#wechat_redirect)”、“[存储系统关键技术全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744809&idx=1&sn=a4cdc160176f3730fc812eb0a98836b8&chksm=83e8e188b49f689e141d705b9e63f6dc1861027c21897c14183b75cf751b6093c709d3e676c2&scene=21#wechat_redirect)”、“[**更新下载：存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”、“[存储芯片技术基础知识介绍（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744012&idx=1&sn=8d797a8085babdb6e7c5b5948bc745c7&chksm=83e8e2adb49f6bbb83b7148e1b40cd222907e4ffba26e4d9e6e4bd6506e7749e28a3324b6408&scene=21#wechat_redirect)”等等。

   **NVLink版的服务器**

SXM架构，全称Socketed Multi-Chip Module，是英伟达专为实现GPU间超高速互连而研发的一种高带宽插座式解决方案。这一独特的设计使得GPU能够无缝对接于英伟达自家的DGX和HGX系统。这些系统针对每一代英伟达GPU（包括最新款的H800、H100、A800、A100以及之前的P100、V100等型号）配备了特定的SXM插座，确保GPU与系统之间实现最高效率的连接。举例来说，一张展示8块A100 SXM卡在浪潮NF5488A5 HGX系统上并行工作的图片，直观展示了这种强大的整合能力。


在HGX系统主板上，8个GPU通过NVLink技术进行了紧密耦合，构建出前所未有的高带宽互联网络。具体来说，每一个H100 GPU会连接至4个NVLink交换芯片，从而实现GPU之间的惊人传输速度——高达900 GB/s的NVLink带宽。此外，每个H100 SXM GPU还通过PCIe接口与CPU相连，确保任意GPU产生的数据都能快速传送到CPU进行处理。


进一步强化这种高性能互联的是NVSwitch芯片，它把DGX和HGX系统板上的所有SXM版GPU串联在一起，形成了一个高效的GPU数据交换网络。未削减功能的A100 GPU可达到600GB/s的NVLink带宽，而H100更是提升至900GB/s，即便是针对特定市场优化过的A800、H800也能保持400GB/s的高速互连性能。


谈及DGX和HGX的不同之处，NVIDIA DGX可视为出厂预装且高度可扩展的完整服务器解决方案，其在同等体积内的性能表现堪称业界翘楚。多台NVIDIA DGX H800可通过NVSwitch系统轻松组合，形成包含32个乃至64个节点的超级集群SuperPod，足以应对超大规模模型训练的严苛需求。而HGX则属于原始设备制造商(OEM)定制整机方案。

   **PCIe版的服务器**

相比于SXM版GPU的全域互联，PCIe版GPU的互联方式更为传统和受限。在这种架构下，GPU仅仅通过NVLink Bridge与相邻的GPU实现直接连接，如图所示，GPU 1仅能直接连接至GPU 2，而非直接相连的GPU（如GPU 1与GPU 8）间的通信则必须通过较慢的PCIe通道来实现，这过程中还需要借助CPU的协助。目前最先进的PCIe标准提供的最大带宽仅为128GB/s，远不及NVLink的超高带宽。


然而，尽管在GPU间互联带宽上PCIe版稍逊一筹，但单就GPU卡本身的计算性能而言，PCIe版与SXM版并无显著差异。对于那些并不极端依赖于GPU间高速互连的应用场景，如中小型模型训练、推理应用部署等，GPU间互联带宽的高低并不会显著影响整体性能。

对比A100 PCIe与A100 SXM各项参数的图表显示两者的计算核心性能并无太大差别。


   **该如何选择？**

PCIe版GPU的优势主要体现在其出色的灵活性和适应性。对于工作负载较小、追求GPU数量配置灵活性的用户，PCIe版GPU无疑是个绝佳选择。例如，某些GPU服务器仅需配备4张或者更少的GPU卡，此时采用PCIe版即可方便地实现服务器的小型化，可轻松嵌入1U或2U服务器机箱，同时降低了对数据中心机架空间的要求。

此外，在推理应用部署环境中，我们经常通过虚拟化技术将资源拆分和细粒度分配，实现CPU与GPU的一对一匹配。在这个场景下，PCIe版GPU因其较低的能耗（约300W/GPU）和普遍兼容性而受到青睐。而相比之下，SXM版GPU在HGX架构中的功率消耗可能达到500W/GPU，虽然牺牲了一些能效比，却换取了顶级的互联性能优势。

综上所述，NVLink版（SXM版）GPU与PCIe版GPU各自服务于不同的市场需求。对于对GPU间互连带宽有着极高需求的大规模AI模型训练任务，SXM版GPU凭借其无可匹敌的NVLink带宽和极致性能，成为了理想的计算平台。而对于那些重视灵活性、节约成本、注重适度性能和广泛兼容性的用户，则可以选择PCIe版GPU，它尤其适合轻量级工作负载、有限GPU资源分配以及各类推理应用部署场景。

企业在选购英伟达AI服务器时，务必充分考虑当前业务需求、未来发展规划以及成本效益，合理评估两种GPU 服务器版本的优劣，以便找到最适合自身需求的解决方案。最终的目标是在保证计算效能的同时，最大化投资回报率，并为未来的拓展留足空间。

**原文链接：**

https://mp.weixin.qq.com/s/gEhjqMWHVfiMCDBt-VD0JA


**下载链接：**

**[走进芯时代系列](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247516842&idx=1&sn=fd8b4a9dbac2befd875b4218563c7f7b&scene=21#wechat_redirect)**

走进芯时代（76）：HBM迭代，3D混合键合成设备材料发力点

走进芯时代（75）：“半导核心材料”：万丈高楼材料起，夯实中国“芯”地基”

走进芯时代（74）：以芯助先进算法，以算驱万物智能

走进芯时代（60）：AI算力GPU，AI产业化再加速，智能大时代已开启

走进芯时代（58）：高性能模拟替代渐入深水区，工业汽车重点突破

走进芯时代（57）：算力大时代，处理器SOC厂商综合对比

走进芯时代（49）：“AI芯片”，AI领强算力时代，GPU启新场景落地

走进芯时代（46）：“新能源芯”，乘碳中和之风，基础元件腾飞

走进芯时代（43）：显示驱动芯—面板国产化最后一公里

走进芯时代（40）：半导体设备，再迎黄金时代

*   [Arm架构升级，v9与v8版本有何差异？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738550&idx=1&sn=cf73968d18217e41c346a7ece631b3bc&chksm=83e8c917b49f40015f35a2747e62955b436314c17994647a4dc051f0f8153fadb9c1873850e5&scene=21#wechat_redirect)

*   [从X86到ARM，跨越CPU架构鸿沟](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745252&idx=1&sn=7b6bf25a5a5bfe2fc705f89f44060699&chksm=83e8efc5b49f66d3d8e91018d473844378216ce70bfa2b1825d0ace4be904b8245037d040d77&scene=21#wechat_redirect)

*   [ARM vs x86云数据库性能深度测评与对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650746193&idx=1&sn=984ea1bc0d5fc7f2ac1923a0275e05a5&chksm=83e8eb30b49f62262719ab5d4df7e2704644fa823324ce7193340276bb27f408207dcee5d3f1&scene=21#wechat_redirect)

*   [从Arm v8到v9，服务器发展之路](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745268&idx=1&sn=76c3f16bd65ef7aaddaededee336503b&chksm=83e8efd5b49f66c337c12b8bf0e191e0ed105900cfe56884a59de517f4a90b997673a3aa4e0f&scene=21#wechat_redirect)

*   [ARM与x86：有何区别？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744890&idx=1&sn=16a070431e1b54ea72b58d2e9f99d90e&chksm=83e8ee5bb49f674db5f6a0c1ad2817c0c94ab7b844355a5af2c30f5abd634e14636864df6e56&scene=21#wechat_redirect)

*   [Arm增长突出，中国服务器市场占比达16%](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742882&idx=1&sn=7f6aa73f59dd8a09c8bb775a9f82fcd1&chksm=83e8e603b49f6f15e1026ec2a1ea8a92c56aa83896b5ddb22153a3a777b19616e7391df92466&scene=21#wechat_redirect)

*   [分布式软件：X86/ARM CPU混合部署](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740044&idx=1&sn=12fd329afa89faf3465f1564c53deae2&chksm=83e8d32db49f5a3b683947b22f002f8293a4e6746163b0aa683d74421395ccf8346fa81c34c4&scene=21#wechat_redirect)

*   [Arm竞争加剧，全球众多巨头涌入](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739873&idx=1&sn=3a8245b54e335e36cbe36267e06b8dde&chksm=83e8d2c0b49f5bd615d14488aafb30349bbca0fa19c15ff8caabe5be407856986b3024badd77&scene=21#wechat_redirect)

*   [ARM处理器架构和天梯图解析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739689&idx=2&sn=4193845c0742a3bb4ea9ec9fe209e3cc&chksm=83e8d588b49f5c9e87db5b359d024e0ca1f3277db58a7248eac10cde4188fae782d86c683009&scene=21#wechat_redirect)

*   [信创始于芯：Arm64体系结构编程与实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739584&idx=1&sn=934483d9011f7a43a16a4551076c53a7&chksm=83e8d5e1b49f5cf73a3e5818a63635fdd776c375aad74af7a665ffd1cbb6e1adb3f503e6c337&scene=21#wechat_redirect)

*   [ARM v8处理器概述、架构、及技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738653&idx=1&sn=dd7265ce3fe259dd52c715b41cfbe99e&chksm=83e8c9bcb49f40aac470a0b08e029627eac9380be9406aad2cf54bcff013c9651b26c742bd4d&scene=21#wechat_redirect)

*   [飞腾系和鲲鹏系：国产Arm架构CPU服务器正在崛起](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738520&idx=1&sn=ad8788ebcdcda9349a6526273f1cbbb3&chksm=83e8c939b49f402fa431ba2bf9a96272cd8565d81684f230096005f2067e8f552e24de2d5b25&scene=21#wechat_redirect)

*   [Fujitsu A64FX：继承SPARC64架构的Arm超级处理器](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736886&idx=1&sn=b03c2219c0c36f62e2eb1473ab3e857c&chksm=83e8ce97b49f47812898bcc949a182095b983fc0ca8fcb7a0275eb6b25d10f1025c5aab5e2ea&scene=21#wechat_redirect)

*   [收藏：从全球超算战略看ARM指令架构在HPC领域的发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736880&idx=1&sn=d504e7c6d365d2ac6e8bee43e942a8da&chksm=83e8ce91b49f47871be00311f65092c0e455fb55087dc8d69b3846a8f496fb5877488959e044&scene=21#wechat_redirect)

*   [众多科技巨头涌入ARM，国内研发进展及玩家详解](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735166&idx=1&sn=3e5e33787ac2a01e8cb6adbaca790397&chksm=83e8c45fb49f4d498f05514d8c1d199303be246ded7e36036025b7707add58c246f52c4d64b5&scene=21#wechat_redirect)

*   [亚马逊最新Arm服务器芯片详解](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650732900&idx=1&sn=4fc485f5c67e03624c546c3e34211697&chksm=83e93f05b49eb6137db05be3485ce7de54c53ec26a6218807f594cd9bc10bb6ab69684c02194&scene=21#wechat_redirect)

*   [计算芯片变革：ARM取代x86成为趋势](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731153&idx=1&sn=14fe9dd5f36753bdecc7ff28193ebe5e&chksm=83e934f0b49ebde6e767277548de1b490731494d864e07f16717192853c0b015a667af32c933&scene=21#wechat_redirect)

*   [国内外AI芯片、算力综合对比](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509458&idx=1&sn=48a7c63eda411253f0f0682a8d6a0b6f&chksm=faa25dd8cdd5d4ceaa1a068e2cc74549f6fbb9c44ab99e40c58d5292ff63545719af497e3914&scene=21#wechat_redirect)

*   [华为算力编年史（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509448&idx=1&sn=fda4e35dea46150f4a8257718e390c1a&chksm=faa25dc2cdd5d4d430a557b5f46fe2b95dd175354ab640998959d8dea37922403f59fdbdf828&scene=21#wechat_redirect)

*   [AI算力研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509385&idx=1&sn=22ed54b57074757a11538bbe112dc29e&chksm=faa25d83cdd5d495464596116ab37230a5aa1c8d387577037b4254d38e3cce31eb305d2bbc8b&scene=21#wechat_redirect)

*   [大模型训练，英伟达Turing、Ampere和Hopper算力分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508159&idx=1&sn=22d1f54197c3f7239a75a514d5f2d6a7&chksm=faa258b5cdd5d1a342ec69a1f7a651241b7bd0ccd7e177bc2e30ef988ec38d2cdc479edb93be&scene=21#wechat_redirect)

*   [AI大语言模型原理、演进及算力测算](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508158&idx=1&sn=560b50436efd9a197b0ff7ce78c64b8f&chksm=faa258b4cdd5d1a2b48bdd5044446f5b599ad1ac0fed6240d3d213b4ca0555db676210a4515d&scene=21#wechat_redirect)

*   [大算力模型，HBM、Chiplet和CPO等技术打破技术瓶颈](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507557&idx=1&sn=b4b69bea6ab5b1379484e0416b682f21&chksm=faa2266fcdd5af79d60e95fc699ad1728fd975d2c39f1318bc78e6a823e972fc76d9522d8c62&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
