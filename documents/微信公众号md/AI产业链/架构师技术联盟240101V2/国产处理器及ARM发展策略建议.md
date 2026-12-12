
国产处理器及ARM发展策略建议
===============


​


按照芯片的组成，计算方式可以分为同构计算和异构计算。例如，由CPU提供算力的通用服务器为同构计算。CPU作为通用服务器中最核心的部件，负责指令读取、译码和执行。

CPU指令集可以分为两类：复杂指令集（CISC）和精简指令集（RISC）。复杂指令集以x86架构为主，通过可实现复杂功能的指令和灵活多样的编码方式来提高程序的运行速度；精简指令集出现在复杂指令集之后，主要有ARM架构、MIPS架构和Alpha架构等，精简指令集采用等长的指令，将一条指令分割成若干个进程或者线程，交给不同的处理器并行处理，效率较高，工艺相对简单且成本低。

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
复杂指令集（x86）凭借其多年来构建的完善的生态体系，占据了超过99.5%的市场份额，其代表厂商是Intel和AMD。
分析机构Mercury Research公布的2019年全球x86架构处理器市场数据显示 ，Intel份额为95.5%，AMD依靠霄龙(EPYC)处理器的上市，市场份额逐年增加，达到了4.5%。x86架构的国内厂商主要有海光和兆芯。精简指令集主要用于智能手机和嵌入式市场，长期以来由ARM占据着绝大多数的市场份额。
在ARM v8推出后，其市场不再局限于嵌入式和移动领域，高性能计算、服务器和桌面也都成为其重要拓展方向。精简指令集国外代表厂商有Ampere（ARM）和Marvell（ARM），国内厂商则有华为鲲鹏（ARM）、飞腾（ARM）、龙芯（MIPS）和申威（Alpha）。
x86阵营的海光和兆芯，通过技术合作获得架构授权。海光通过和AMD合作，获得x86指令集架构的授权和AMDNaples的IP授权，以及CPU设计的全部接近2000万行源代码。基于AMD的Zen1核心架构开发了海光第一代CPU，采用14nm工艺，支持32核，支持超线程技术，主频最高3.2GHz，性能和AMD的Naples相当，同时具备与x86生态的良好兼容性，目前基于海光自研全新微架构设计的海光第二代CPU已量产，第三代CPU也即将于2021年中量产。
目前海光CPU已经大量应用于电信、金融、能源、交通、教育等关键信息基础设施领域。兆芯通过威盛获得x86授权，产品线有面向桌面/嵌入式的“开先”和面向服务器的“开胜”两大产品系列，其中最新的桌面处理器KX-6000系列，基于16nm工艺，支持8核，主频3GHz，但是与国外高端CPU存在一定差距。
ARM阵营的华为和飞腾，购买ARM指令集架构授权，自行编写代码并设计芯片，掌握了完整的知识产权和技术。其中，飞腾于2020年7月发布的面向服务器的腾云S2500，基于16nm工艺，具有64个自主核，支持2-8路CPU互联，主频 2.1GHz。华为服务器芯片鲲鹏920，支持64核，主频2.6GHz，采用了先进的7nm工艺，在服务器CPU市场上具备较强的竞争力，目前已有12家整机厂商基于鲲鹏主板推出自由品牌的服务器。
除此以外，龙芯采用MIPS架构，推出的3A/3B 3000产品，主要面向桌面应用。申威采用Alpha架构，开发了大量自主知识产权的指令集，处理器芯片也不断更新演进，帮助中国的超级计算机拿下多次世界第一。从整体上看，国产CPU芯片产品线相对丰富，不同架构齐头并进，处于百花齐放状态，但也意味着国产CPU的生态体系需要持续完善。
相较于同构计算，得益于人工智能、大数据、VR/AR等新兴应用的快速涌现，以GPU、FPGA等为代表的异构计算模式也在快速发展。异构计算是CPU、ASIC、GPU、FPGA等各种使用不同指令集、不同体系架构的计算单元，在一个混合系统下执行计算的特殊方式。在这种组合下，CPU扮演着指挥统筹和核心控制的角色，与GPU、FPGA等协处理器相互配合实现高效的并行处理。当前，协处理器的通用性较低，针对不同场景，主要有以下几种类型：
GPU（Graphics Processing Unit）主要适用于人工智能和图像处理相关场景。典型的人工智能类应用有高性能计算、训练、推理等，图像处理类应用有视频图像渲染、云AR/VR、云游戏等。
目前，全球主要独立GPU显卡生产厂家有Nvidia、AMD和Intel。其中，Nvidia在人工智能及图像处理领域产品布局全面，性能、生态良好，占有全球70-90%的市场份额（数据来源：前瞻产业研究院）；AMD拥有较丰富产品，性能和生态略差；Intel的独立显卡产品处于起步阶段。
NPU（Neural-network Processing Unit）主要适用于推理、训练场景。目前，全球主要独立NPU卡生产厂家有华为和寒武纪等。华为NPU卡在智慧钢铁（如钢铁表面质检）、工业视觉（如缺陷检测）等领域有一定量的应用。寒武纪NPU卡主要应用在机器视觉（如图像分类、检测）、语音识别、自然语言（如智能客服）、搜索推荐等场景。
FPGA（Field Programming Gate Array，现场可编程逻辑门阵列）是由逻辑门电路组合成的可重复编程器件，在数据中心、通信、航空、国防等有较高并行计算需求的领域有广泛应用。FPGA应用对开发人员要求较高，需要了解底层硬件知识，目前FPGA厂家为了降低开发门槛，在不断优化开发平台，以期使FPGA开发更加快速、便捷。美国厂家Xilinx和Intel占据了90%左右的市场份额，国内厂家主要有紫光同创、广东高云和复旦微电子等。
本文将分析目前ARM架构CPU采用的指令集，操作系统和编译器的版本，并给出电信行业ARM架构CPU指令集、操作系统和编译器的统一标准建议。
**1、ARM指令集**

ARM架构是不断演进的，基于功能、性能和安全性的考虑, ARM公司每年都会推出不同的架构扩展并进行指令集的版本演进，同时ARM和生态伙伴会在Linux Kernel中持续增加功能来来支持这些最新的ARM架构扩展，从而对绝大部分上层应用屏蔽底层硬件系统架构的区别。

考虑到电信行业高可靠性的要求，并基于当前电信应用以及主流ARM架构CPU的现状, 建议今年将电信行业数据中心领域ARM指令集版本起点标准定义为ARM v8.0，推荐标准为ARM v8.2。以后每年审视，综合考虑各个厂家产品的实际研发进度，以及ARM指令集新的版本是否针对电信行业实际需求做过优化等因素，再决定是否升级指令集版本标准。

**2、编译器**

不同应用对编译器更新频度以及稳定等有不同要求。具体到电信行业，网络云场景偏重业务稳定性，因此稳定的GCC版本是其基本诉求；而对于IT云和公有云等场景，则要求最新的GCC版本充分释放算力。

GCC各个版本的升级都带来新的功能特性和性能收益，但考虑ARM服务器厂商的应用现状和遵循渐进的原则，建议今年电信行业ARM架构下编译器推荐版本为GCC9。相比较GCC7/8, 性能方面GCC9具有更强大的自动矢量化、循环展开等优化特性。前端语言方面，GCC9全面支持C++17，同时在后端架构适配方面，支持ARM Cortex-A76、ARM Neoverse N1等CPU核心，能够充分发挥ARM架构优势。此外，GCC9提供了最新的编译告警提示信息，可以更方便地帮助开发者进行开发调试。

以后每年审视编译器版本，遵循版本渐进的原则，同时考虑电信行业对编译器稳定的要求，原则上只采用发布一年以上的GCC新版本。例如2021年可推动各个CPU厂家采用2020年已发布的最新版GCC10。GCC10不仅包含许多新的体系结构功能，而且还是迄今为止性能最高的GCC版本。采用GCC10编译应用程序可以充分利用最新ARM架构的优势，例如GCC10完全支持SVE的ARM C语言扩展，这使得开发者可以访问4000多种内部函数，并在内核中使用SVE的许多高级功能。

此外，GCC10在自动向量化、循环展开等方面做了更多优化。以ARM Neoverse N1为例，采用GCC10进行编译相较于之前的版本，性能有极大的提升。


当前主流的Linux操作系统包括Ubuntu，SUSE，openEuler等。Ubuntu的开发由英国Canonical有限公司主导，基于Debian发行版和GNOME桌面环境，每2年发布一个LTS长期支持版本, 服务器版可以获得为期5年的技术支持。SUSE是Linux操作系统的发行版之一，源自德国。

现时SUSE属于Novell旗下的业务，同时亦是桌面 Linux 联盟（Desktop Linux Consortium）的发起成员之一。openEuler 是一个开源、免费的 Linux 发行版，将通过开放的社区形式与全球的开发者共同构建一个开放、多元和架构包容的软件生态体系。

电信行业本身对操作系统的性能、可靠性和有效性有着专门的高标准和要求。基于当前行业应用情况,建议今年将电信行业ARM架构操作系统版本基线定义为

*   Ubuntu Kylin18.04 LTS或以上

*   SUSE12.5或以上

*   openEuler LTS 20.03或以上


针对操作系统内核版本，建议使用Linux Kernel 4.18 或以上版本，更新的内核版本将带来更多功能增强和更多的设备支持。以Ubuntu Kylin 20.04 LTS采用的Linux 5.4内核为例，该内核的重要更新包括升级exFAT 文件系统驱动程序、优化 Nouveau 开源显卡驱动的显示颜色管理、以及RTL8125 网络设备和RK3288 VP8 解码支持等。

现代应用软件功能日益丰富，代码规模大，多采用组件化分工协作，不同组件还可能由不同组织提供和维护，相互依赖关系复杂。因此需要从IT技术全栈视角审视支持多样性算力适配和迁移的条件。典型的软件技术栈具体包括操作系统、虚拟化、数据库、中间件、应用软件等层次。

**服务器算力篇：**

*   [算力竞赛，开启AI芯片、光模块和光芯片需求](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515342&idx=1&sn=3574e8d9413cddd10b734c7dceaae241&chksm=faa244c4cdd5cdd2e5087ff7414554c3e13f5081bacf095ec9708950eddab0f4eb4b93058526&scene=21#wechat_redirect)

*   [AI算力租赁行业深度研究（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515103&idx=2&sn=80b0ec94ee0ef23b2b88c2b001c97fbb&chksm=faa243d5cdd5cac3667c4cc5cfa0d66dd44ce8c3915360691620f4cf3ef447bfaa9ba87ef4e2&scene=21#wechat_redirect)

*   [大模型算力：AI服务器行业（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514433&idx=1&sn=59c8e986d1d365ca8a35523fd5d861f9&chksm=faa2414bcdd5c85d5617d0a95ccf043ff41e5693fc87374092adff807f4299049f12fcb51706&scene=21#wechat_redirect)

*   [计算设备算力报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514099&idx=1&sn=183e51944ecae12bd5d817faf62b963b&chksm=faa24ff9cdd5c6ef533f416a9ccc59fada36b3cbdf98d23f234d5c3a87eae0f1ef7812b9a204&scene=21#wechat_redirect)

*   [UCIe封装与异构算力集成](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514055&idx=1&sn=62e6db55259bad9d1589e87cee3de47e&chksm=faa24fcdcdd5c6db1a2df496fa1f70a6a45de51ebb6ba909974d07c21c0e372a848e212aca2e&scene=21#wechat_redirect)

*   [算力技术未来发展路径概述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513900&idx=1&sn=587cad1b0cdc562720ff27aee302c7f8&chksm=faa24f26cdd5c630a1a01cf9e39efcf3e77e3cc9e35ffb8b6bc44a9032561d0099dc5135fd5c&scene=21#wechat_redirect)

*   [AI算力研究框架：时势造英雄，谋定而后动（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513616&idx=1&sn=d461a47d0c89267e60019facaad7f6b6&chksm=faa24e1acdd5c70c427aa93bf587707b84d08c05357157a93d11f18d9d43bfb82356afeb787e&scene=21#wechat_redirect)

*   [算力网络：在网计算（NACA）技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513467&idx=1&sn=592240970ec981bf59bfe3be985bace3&chksm=faa24d71cdd5c467a16e580aac0af20da98eaca6a3459f8b4c2b02d67bcd4bfdf892d9245793&scene=21#wechat_redirect)

*   [一文理解“高广深”先进算力网络](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512441&idx=1&sn=0ddebd208b46cf1250768e4f52541efc&chksm=faa24973cdd5c065aff5051e89d6768284a86c5d729be65ae6ac15e1422a4aa23de5e3b6a280&scene=21#wechat_redirect)

*   [联邦学习算力加速方案（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512385&idx=1&sn=8263f19cb0f4e328a115ba63a8bae0cc&chksm=faa2494bcdd5c05db42597e719bf06735ae22313ef27b07585ecaeaf2e46440621c9a5674d68&scene=21#wechat_redirect)

*   [中国AI服务器算力市场规模及空间测算（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512125&idx=1&sn=1482ec536081d2eda99ca7eae16407a7&chksm=faa24837cdd5c121059e6a4391d95a2f75f29ce9c37887f26a0b3f68d88d1b62412a09bede79&scene=21#wechat_redirect)

*   [多样性算力：新一代超异构计算架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511731&idx=1&sn=40fee5f1c9db10a9011ada8e66601ac0&chksm=faa256b9cdd5dfaf6dc39114bcd77722b55f5edd9f42ae01514e9cb5f6b633d6b59c6dc5a182&scene=21#wechat_redirect)

*   [大模型AI算力剧增，谁来扛国产GPU大旗？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511141&idx=1&sn=e5351c4da119b22bfae4f71684fe6006&chksm=faa2546fcdd5dd7964b2c7b29651561e98eed90c457690087c61cfdfebade5c5ff3d1bafb526&scene=21#wechat_redirect)

*   [超级芯片GH200发布，AI算力是H100两倍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510974&idx=1&sn=f222d48341ff892c7f5bafc87891e81c&chksm=faa253b4cdd5daa23d8f4dc915e5e7624f89cb9b260bf5d8fb7e837b8c1bd054de2a4a638df6&scene=21#wechat_redirect)

*   [中国绿色算力发展研究报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510688&idx=1&sn=f056b5e9c75d27aa7964dad2d69eef21&chksm=faa252aacdd5dbbca8728af434633c6660f16e19f59e776d48df5f4e98273bab0f4e8181a3b1&scene=21#wechat_redirect)

*   [详解：算力网络基础知识（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510656&idx=1&sn=05402646b35951c7dff469bdde8037f4&chksm=faa2528acdd5db9c5c74624fd10fd677ffa5f361958cf7bfac71cc45597e1de9ecb51913e1ac&scene=21#wechat_redirect)

*   [AIGC算力全景与趋势报告（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510478&idx=1&sn=ae7557980eef690d4fb361f5ca6e3621&chksm=faa251c4cdd5d8d2aab04329842968689164a07ff4cad851b5413db50b09bef50489043a4c99&scene=21#wechat_redirect)

*   [AI科普报告（2023）：算法、算力、数据和应用](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509528&idx=1&sn=ae3b97916008886e923dcf2d18dbd114&chksm=faa25e12cdd5d704839b2e6c6f23d5bcc35e062b603da04568e6525fe4457b2f52031d3fd359&scene=21#wechat_redirect)

*   [国内外AI芯片、算力综合对比](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509458&idx=1&sn=48a7c63eda411253f0f0682a8d6a0b6f&chksm=faa25dd8cdd5d4ceaa1a068e2cc74549f6fbb9c44ab99e40c58d5292ff63545719af497e3914&scene=21#wechat_redirect)

*   [华为算力编年史（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509448&idx=1&sn=fda4e35dea46150f4a8257718e390c1a&chksm=faa25dc2cdd5d4d430a557b5f46fe2b95dd175354ab640998959d8dea37922403f59fdbdf828&scene=21#wechat_redirect)

*   [AI算力研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509385&idx=1&sn=22ed54b57074757a11538bbe112dc29e&chksm=faa25d83cdd5d495464596116ab37230a5aa1c8d387577037b4254d38e3cce31eb305d2bbc8b&scene=21#wechat_redirect)

*   [大模型训练，英伟达Turing、Ampere和Hopper算力分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508159&idx=1&sn=22d1f54197c3f7239a75a514d5f2d6a7&chksm=faa258b5cdd5d1a342ec69a1f7a651241b7bd0ccd7e177bc2e30ef988ec38d2cdc479edb93be&scene=21#wechat_redirect)

*   [AI大语言模型原理、演进及算力测算](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508158&idx=1&sn=560b50436efd9a197b0ff7ce78c64b8f&chksm=faa258b4cdd5d1a2b48bdd5044446f5b599ad1ac0fed6240d3d213b4ca0555db676210a4515d&scene=21#wechat_redirect)

*   [大算力模型，HBM、Chiplet和CPO等技术打破技术瓶颈](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507557&idx=1&sn=b4b69bea6ab5b1379484e0416b682f21&chksm=faa2266fcdd5af79d60e95fc699ad1728fd975d2c39f1318bc78e6a823e972fc76d9522d8c62&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)
