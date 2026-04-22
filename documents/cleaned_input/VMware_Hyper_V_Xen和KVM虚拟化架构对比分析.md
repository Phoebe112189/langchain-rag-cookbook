---
eid: 72898606ce7b2317a832546bbb09da4d0295fee4
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["us_macro", "ai_supplychain"]
---
VMware、Hyper-V、Xen和KVM虚拟化架构对比分析


文章来自”[**VMware、Hyper-V、Xen和KVM虚拟化架构对比分析**](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247509638&idx=1&sn=bd7c2b2b7124262f4be222fc66e12f19&scene=21#wechat_redirect)“。

云计算如今已是一个相当热门的概念，各行各业包括政府，云建设都如火如荼地进行。华为正借助开源技术，向不同领域的客户提供多样化的云服务,包括提供全面的私有云、公有云和混合云。云简而言之就是把IT资源服务化。过去办公场景中我们每人一台PC，拥有独立的IT资源，而云可以将IT资源按需分配给需要的租户，实现按需、弹性拓展。以前每个人一台PC。现在大家共享一台超级PC，按需访问，不用时资源自动释放，可供其他用户使用，这样资源得以最大化利用，并且可以按需扩展，及时满足使用需求。

深入内容参考“[Arm v8架构虚拟化介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731206&idx=1&sn=113e7f3c3227e719f3a3375825a23608&chksm=83e934a7b49ebdb1260a3f81c2cea876b5d8fff67c9f2884bf1571f36ef7552f908162133bd5&scene=21#wechat_redirect)“、“[收藏：存储虚拟化技术详解](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650725165&idx=1&sn=77ea0bd2a6cb7d916dd90b1f2fceef52&chksm=83e91d4cb49e945a06b82eac44ecf151960fd26107930391d82111df97da8c5ef9055d8534a4&scene=21#wechat_redirect)”、“[收藏：存储虚拟化技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650722571&idx=1&sn=44e1b5d8f7727d08e93ee423b3770d6f&chksm=83e9176ab49e9e7ccfcce8b3bc95637be8d6bfb5c2880596c8f4bad9d998d45dc1e57d41fcaa&scene=21#wechat_redirect)”，主要介绍虚拟化的产生与发展，KVM的CPU、内存和IO虚拟化，ARM和X86的比较。

**相关阅读：**

*   [超融合HCI基础设施市场报告（2023Q4）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744376&idx=1&sn=7226a58dbf2d11b205decf63c0463be3&chksm=83e8e059b49f694fecbb7d6df9bf9828d4e1d700ee2d3af0658cb79eb57d30460a214843bca3&scene=21#wechat_redirect)

*   [市场分析：分布式存储、软件定义存储、超融合存储（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742949&idx=1&sn=efa1a755988b8548e09aea74099d8a46&chksm=83e8e6c4b49f6fd2f649a48c2f867cf10a896bf972e5332f1336efa4ac5140ab747a05b1723c&scene=21#wechat_redirect)

*   [数据中心超融合以太技术（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742845&idx=1&sn=6676be13c53e715db723f78ad431860f&chksm=83e8e65cb49f6f4a5e9c3f9a9df83cd084ea0b2fd8944d0930fd449cf50383318cbe3ec475c0&scene=21#wechat_redirect)

*   [超融合数据中心网络发展及趋势](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739852&idx=1&sn=633648e451f5c01ccd7e3d487f097b4c&chksm=83e8d2edb49f5bfbfe2a3e7b73e1355989262059614fb26dbb5d3eb2d6ce2526d0f20e9e66f1&scene=21#wechat_redirect)

*   [超融合技术方案建议及实践](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740040&idx=1&sn=7cd86e40a8090c1a647c05bbc2554ccc&chksm=83e8d329b49f5a3f1b817902a957416f18e03609ebf4c9e152671c12460d82f91a4cbd4b0afe&scene=21#wechat_redirect)

*   [超融合架构与云、传统架构对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739693&idx=1&sn=e42ee41db88c18cb9f29fb4b768e76c8&chksm=83e8d58cb49f5c9aec14d8e12d02053feb00c11c194488f6acb3b745f11b7a31fa8da63ddd8e&scene=21#wechat_redirect)

*   [2022中国超融合厂商格局（Gartner）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738534&idx=2&sn=7687b29751cc48c21d508c84b789f14f&chksm=83e8c907b49f401196fc8c2ebd62531c7350942685deaea5b1c9f99e7f2235eeb04cf64b674b&scene=21#wechat_redirect)

*   [中国HCI超融合竞争格局（2022）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650737254&idx=1&sn=45230de6dbf08e41e7f323def878d41f&chksm=83e8cc07b49f4511b6cc09105e735ef2d217014d6c190ef8ce853591f36adaf3dc5e71c764fa&scene=21#wechat_redirect)

*   [超融合数据中心网络解决方案](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736883&idx=1&sn=dd67c7d2321257ad5974bf7fdf6709a6&chksm=83e8ce92b49f478496d13ef801db639c04099921711c827047de948539321c865443d9010f70&scene=21#wechat_redirect)


云操作系统功能有些类似，但功能更复杂。云操作系统它负责管理和调配一个或多个数据中心的硬件资源，这些资源可能由数量巨大的服务器、存储设备组成，并逻辑上把它们整合一台虚拟计算机系统，供上层云应用使用。为了提升硬件资源使用效率，一台硬件设备会首先被虚拟成多个具备独立功能的虚拟设备，以便同时供多个应用调用，这就涉及到虚拟化技术，这也是云操作系统的关键技术之一。而当前具备这种虚拟化功能的技术维基百科列举的就有超过60种，其中有四种虚拟化技术是当前最为成熟而且运用最广泛的，分别是：VMware的ESX、微软Hyper-V、开源的Xen和KVM等，下面将针对这4种虚拟化技术架构进行分析。

**一、虚拟化架构分析**

1、虚拟化架构

从虚拟化的实现方式来看，虚拟化架构主要有三种形式：寄居虚拟化架构、裸金属虚拟化架构和操作系统虚拟化架构，其性能及主流产品如下


以虚拟化架构维度，分类如下

*   寄居虚拟化架构：Hypervisor运行在基础操作系统上，构建出一整套虚拟硬件平台，支持创建各种操作系统类型虚拟机。代表性产品：VMware WorkStation、Redhat KVM。优点：简单、易实现。缺点：上层Guest OS的处理需要逐层转换，发送到底层进行处理，依赖于Host OS。

*   裸金属虚拟化架构：Hypervisor直接运行在硬件上，直接与硬件交互提升效率。代表性产品：VMware ESXServer、Citrix XenServer、Microsoft Hyper-V。优点：交互效率提升，不依赖操作系统。

*   操作系统虚拟化架构：隔离性差，最后一种不常用，虚拟机运行在传统操作系统上，创建一个独立的虚拟化实例（容器Container），指向底层托管操作系统，缺点是操作系统唯一，如果底层操作系统跑的是Windows，那么VPS/VE就都得跑Windows，


在宿主架构中的虚拟机作为主机操作系统的一个进程来调度和管理，裸金属架构下 则不存在主机操作系统，它是以Hypervisor直接运行在物理硬件之上，即使是有类似主机操作系统的父分区或Domain 0，也是作为裸金属架构下的虚拟机存在的。宿主架构通常用于个人PC上的虚拟化，如WindowsVirtual PC，VMware Workstation，Virtual Box，Qemu等，而裸金属架构通常用于服务器的虚拟化。

2、虚拟化技术


以虚拟化技术维度，分类如下

全虚拟化：也称为原始虚拟化技术，运行在虚拟机上的操作系统通过Hypervisor来最终分享硬件，所以虚拟机发出的指令需经过Hypervisor捕获并处理。

半虚拟化：半虚拟化技术是后来才出现的技术，它就是在全虚拟化的基础上，把客户操作系统进行了修改，增加了一个专门的API，这个API可以将客户操作系统发出的指令进行最优化，即不需要Hypervisor耗费一定的资源进行翻译操作，因此Hypervisor的工作负担变得非常的小，因此整体的性能也有很大的提高。

硬盘辅助虚拟化：Hypervisor可以在部分功能上与硬件直接交互，提升性能。比如在CPU性能较差的网络IO方面与硬件直接交互。

**二、ESX虚拟化架构**


ESX虚拟化架构示意图

ESX是VMware的企业级虚拟化产品，ESX服务器启动时，首先启动Linux Kernel，通过这个操作系统加载虚拟化组件，最重要的是ESX的Hypervisor组件，称之为VMkernel，VMkernel会从 LinuxKernel完全接管对硬件的控制权，而该Linux Kernel作为VMkernel的首个虚拟机，用于承载ESX的serviceConsole，实现本地的一些管理功能。

VMkernel负责为所承载的虚拟机调度所有的硬件资源，但不同类型的硬件会有些区别。

虚拟机对于CPU和内存资源是通过VMkernel直接访问，最大程度地减少了开销，CPU的直接访问得益于CPU硬件辅助虚拟化(Intel VT-x和AMD AMD-V，第一代虚拟化技术)，内存的直接访问得益于MMU(内存管理单元)硬件辅助虚拟化。

虚拟机对于I/O设备的访问则有多种方式，以网卡为例，有两种方式可供选择：一是利用I/O MMU硬件辅助虚拟化的VMDirectPath I/O，使得虚拟机可以直接访问硬件设备，从而减少对CPU的开销；二是利用半虚拟化的设备VMXNETx，网卡的物理驱动在VMkernel中，在虚拟机中装载网卡的虚拟驱动，通过这二者的配对来访问网卡，与仿真式网卡相比有着较高的效率。半虚拟化设备的安装是由虚拟机中 VMware tool来实现的，可以在Windows虚拟机的右下角找到它。

**三、Hyper-V虚拟化架构**


Hyper-V虚拟化架构示意图

Hyper-V是微软新一代的服务器虚拟化技术，首个版本于2008年7月发布，Hyper-V有两种发布版本：一是独立版，如Hyper-V Server 2008，以命令行界面实现操作控制，是一个免费的版本；二是内嵌版，如Windows Server 2008，Hyper-V作为一个可选开启的角色。

其实Hypervisor仅实现了CPU的调度和内存的分配，而父分区控制着I/O设备，它通过物理驱动直接访问网卡、存储等。子分区要访问I/O设备需要通过子分区操作系统内的VSC(虚拟化服务客户端)，对VSC的请求由VMBUS（虚拟机总线）传递到父分区操作系统内的VSP(虚拟化服务提供者)，再由VSP重定向到父分区内的物理驱动，每种I/O设备均有各自的VSC和VSP配对，如存储、网络、视频和输入设备等，整个I/O设备访问过程对于子分区的操作系统是透明的。其实在子分区操作系统内，VSC和VMBUS就是作为I/O设备的虚拟驱动，它是子分区操作系统首次启动时由Hyper-V 提供的集成服务包安装，这也算是一种半虚拟化的设备，使得虚拟机与物理I/O设备无关。如果子分区的操作系统没有安装Hyper-V集成服务包或者不支持 Hyper-V集成服务包(对于这种操作系统，微软称之为Unenlightened OS，如未经认证支持的Linux版本和旧的Windows版本)，则这个子分区只能运行在仿真状态。其实微软所宣称的启蒙式 (Enlightenment)操作系统，就是支持半虚拟化驱动的操作系统。

Hyper-V的Hypervisor是一个非常精简的软件层，不包含任何物理驱动，物理服务器的设备驱动均是驻留在父分区的Windows Server 2008中，驱动程序的安装和加载方式与传统Windows系统没有任何区别。因此，只要是Windows支持的硬件，也都能被Hyper-V所兼容。

**四、Xen虚拟化架构**


XEN的虚拟化架构示意图

相对于ESX和Hyper-V来说，XEN支持更广泛的CPU架构，前两者只支持CISC的X86/X86\_64 CPU架构，XEN除此之外还支持RISC CPU架构，如IA64、ARM等。

XEN的Hypervisor是服务器经过BIOS启动之后载入的首个程序，然后启动一个具有特定权限的虚拟机，称之为Domain 0(简称Dom 0)。Dom 0的操作系统可以是Linux或Unix，Domain 0实现对Hypervisor控制和管理功能。在所承载的虚拟机中，Dom 0是唯一可以直接访问物理硬件(如存储和网卡)的虚拟机，它通过本身加载的物理驱动，为其它虚拟机(Domain U，简称DomU)提供访问存储和网卡的桥梁。

XEN支持两种类型的虚拟机，一类是半虚拟化，另一类是全虚拟化(XEN称其为 HVM)。半虚拟化需要特定内核的操作系统，如基于Linux paravirt\_ops(Linux内核的一套编译选项)框架的Linux内核，而Windows操作系统由于其封闭性则不能被XEN的半虚拟化所支持，XEN的半虚拟化有个特别之处就是不要求CPU具备硬件辅助虚拟化，这非常适用于2007年之前的旧服务器虚拟化改造。全虚拟化支持原生的操作系统， 特别是针对Windows这类操作系统，XEN的全虚拟化要求CPU具备硬件辅助虚拟化，它修改的Qemu仿真所有硬件，包括：BIOS、IDE控制器、 VGA显示卡、USB控制器和网卡等。

**五、KVM虚拟化架构**


KVM与XEN类似，KVM支持广泛的CPU架构，除了X86/X86\_64 CPU架构之外，还将会支持大型机(S/390)、小型机(PowerPC、IA64)及ARM等。

KVM充分利用了CPU的硬件辅助虚拟化能力，并重用了Linux内核的诸多功能，使得KVM本身是非常瘦小的，KVM的创始者Avi Kivity声称KVM模块仅有约10000行代码，但我们不能认为KVM的Hypervisor就是这个代码量，因为从严格意义来说，KVM本身并不是 Hypervisor，它仅是Linux内核中的一个可装载模块，其功能是将Linux内核转换成一个裸金属的Hypervisor。

KVM 用来模拟 CPU 的运行，但缺少了对 Network 和 I/O 的支持。QEMU-KVM 是一个完整的模拟器，它基于 KVM 上，提供了完整的 Network 和 I/O 支持。其中 Openstack 为了跨 VM 性，所以不会直接控制 QEMU-KVM，而是通过 libvit 的库去间接控制 QEMU-KVM 。

KVM利用修改的QEMU提供BIOS、显卡、网络、磁盘控制器等的仿真，但对于I/O设备(主要指网卡和磁盘控制器)来说，则必然带来性能低下的问题。因此，KVM也引入了半虚拟化的设备驱动，通过虚拟机操作系统中的虚拟驱动与主机Linux内核中的物理驱动相配合，提供近似原生设备的性能。从此可 以看出，KVM支持的物理设备也即是Linux所支持的物理设备。

**六、总结**

当前具备虚拟化功能的技术有多种，如微软Hyper-V、VMware Vsphere、KVM、Xen等，为了方便管理多种虚拟化技术并向上提供统一、标准的接口。

传统概念下的半虚拟化和全虚拟化的界线越来越模糊了，而且半虚拟化和全虚拟化得到了有机的整合，如半虚拟化的设备驱动和全虚拟化的虚拟机在上述四种虚拟化架构中得到了统一，很多虚拟化厂商也不再明确自己的虚拟化产品归类(如VMware和微软)。

随着CPU硬件辅助虚拟化技术发展到了二代，而且新版的操作系统对虚拟化技术的原生支持(如Windows7的Natively Enlightened，Linux的paravirt\_ops内核选项)，以及Hypervisor对虚拟机的CPU调度和内存管理越来越少的干预。则软件做得越少而硬件做得越多，如虚拟机之间内存管理所需用到的地址翻译由软件的影式分页(Shadow Paging)转变为由CPU硬件加速的嵌套分页(Nested Paging)，各种虚拟化技术既有全虚拟化技术对操作系统的兼容性，又有半虚拟化技术所带来的性能优势。

从架构上来看，各种虚拟化技术没有明显的性能差距，稳定性也在逐渐逼近中，各自有着自身的优势场景和市场群体。因此，我们在进行虚拟化技术选型时，不应局限于某一种虚拟化技术，而应该有一套综合管理平台实现对各种虚拟化技术的兼容并蓄，实现不同技术架构的统一管理及跨技术架构的资源调度，最终达到云计算可运营的目。众望所归我司扮演重要角色的OpenStack就是这样一个平台。

**来源：**

https://support.huawei.com/enterprise/zh/knowledge/EKB1002005920

**GPU技术篇**

**[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745891&idx=1&sn=ad5bb4a9bdd7932da5757b89b245ef7d&scene=21#wechat_redirect)
**

**[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&scene=21#wechat_redirect)
**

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


**DPU技术篇**

*   [DPU硬件标准化思考与探索（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742841&idx=1&sn=e125e914c7a029b0e15fbaf857ce2aae&chksm=83e8e658b49f6f4e5d4d1722447ae20f16e12065d7afeb0e1897f86cc3a4606e2855c54f7d73&scene=21#wechat_redirect)

*   [DPU：存储、网络等可编程关键应用](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742952&idx=1&sn=529d2ab9b61145d80b9d5582f9f58b9f&chksm=83e8e6c9b49f6fdfb681f957c63fb650c40dd0d2e805e1a478c6c57c809413bb8dbfb00e3a31&scene=21#wechat_redirect)

*   [2023直击DPU：“第三颗”主力芯片](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741382&idx=1&sn=65803ca745ca17f6321af148a2148105&chksm=83e8dce7b49f55f1024f86fcf9f87d71cdb9df151314c960c5c45331614874c66b2ac5c6c7c2&scene=21#wechat_redirect)”

*   [数据中心为什么需要DPU?](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739616&idx=1&sn=3e5cb90a65b0a75f961aba3c0bb6a96a&chksm=83e8d5c1b49f5cd7482f7c4645ed2c14f38fbef0999e0d0ad7c93ff423de483620478bc47584&scene=21#wechat_redirect)

*   [DPU全球混战，国内多家崛起（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739164&idx=1&sn=fa81f4f3641aaad28c92f87239b225de&chksm=83e8d7bdb49f5eabb3db0b77c9f261300a3fce0899ae7aaf814e8c36f70b9fc7342a6df63dde&scene=21#wechat_redirect)

*   [云计算通用可编程DPU发展（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739142&idx=1&sn=669a48b669fc2d6a9cb6dba3bd97effb&chksm=83e8d7a7b49f5eb1bd86dd4c6f7bb7678551f29f577eafc8adbea0754f55b6ee6163df73637f&scene=21#wechat_redirect)

*   [DPU全球格局，国内5家崛起（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738767&idx=1&sn=a5837843f4f03f9528a3f8f5faf6ab11&chksm=83e8d62eb49f5f386508e702a10098cbc03731b79c4bf0e598789301c464eea72eba9f02c786&scene=21#wechat_redirect)

*   [从市场预测，谈DPU产业链发展](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650738928&idx=1&sn=81afb03c6bb96a4a5acbeb13a8300753&chksm=83e8d691b49f5f87486d64f5a86556749c9901a77abcc46ce26ad87dd4300ef32f5ead56cf00&scene=21#wechat_redirect)

*   [主流DPU架构实现及技术对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735998&idx=1&sn=395763ca1b2cd30f95eef80c4bd9584f&chksm=83e8c31fb49f4a092ad206de3e84a44d4f0e87f08a682793d63af8d0c859443324741e84cd75&scene=21#wechat_redirect)

*   [详解DPU存储、安全卸载及架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504424&idx=1&sn=6a3310ccd3f914c27a8cd17cb1eafe55&chksm=faa22a22cdd5a3345e5e3c42109fae4456060b77c170ad30e43176b220e72e6261def84d15a3&scene=21#wechat_redirect)

*   [详解DPU网络卸载场景及架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504423&idx=1&sn=a48a988befb123bfaa8871cf5588e107&chksm=faa22a2dcdd5a33bfae5434573d205f17c89a4f7dd9988fee26db8b4b7fe61b80bf55c7b9010&scene=21#wechat_redirect)

*   [浅谈DPU产业发展现状](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247504375&idx=1&sn=b617bbca5a848d64afbbf12b1952daa9&chksm=faa229fdcdd5a0eb45920d18e6a011e1b9d17b60bdca31ff4c56f3e82f7a97ea19e08221b449&scene=21#wechat_redirect)

*   [DPU性能评测系统框架与测试流程](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247503186&idx=1&sn=23a30e91b14d8765fc747ae2c99d841c&chksm=faa23558cdd5bc4edb3c0a5280dc44a9bc36443b7e396b6becdf89f6b6535860e4acc01f4953&scene=21#wechat_redirect)

*   [DPU编程框架及关键技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502819&idx=1&sn=595e23e281f3b88eb04dee5300dc75be&chksm=faa233e9cdd5baffa8bc95380e2e409b5677f7dc31bf42f3339cb83cf5b283e0595c279d05db&scene=21#wechat_redirect)

*   [未来网络：SmartNIC/DPU技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247502735&idx=1&sn=a00b361f85b8e8a8e57027ef40e7612b&chksm=faa23385cdd5ba937eee05b46217c7f8c65bf0430bc6560d24c4d30fe41da1f6026ed1e74528&scene=21#wechat_redirect)

*   [收藏：DPU性能基准如何测评？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247501763&idx=1&sn=07c7a128469e20c8f18edf492cb5b5bf&chksm=faa23fc9cdd5b6df6025080bf0741db61b2a447c8f9a99df4a0c2a70c1a5b664f6cd93a333fb&scene=21#wechat_redirect)

*   [2022年中国DPU行业白皮书（最新版）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247501682&idx=1&sn=92ed4d11dbb2add1ba2e49f448594470&chksm=faa23f78cdd5b66eea13ea330524893ae38437edf32c22613d03d91d554bd6923ddf4b1a612f&scene=21#wechat_redirect)

*   [从DPU产业现状，谈英伟达DPU架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247500627&idx=1&sn=1ce6358e18a60a5d13dbf1574b808a41&chksm=faa23b59cdd5b24f18ef86e9018537020c09ff13e0fb3ea2f5ce03d2d0a1509fd606ffd755d3&scene=21#wechat_redirect)

*   [从DPU的崛起谈谈计算体系变革](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247498902&idx=1&sn=af79bbff3b230046d324c17d79aa8a0b&chksm=faa2049ccdd58d8ad6e06e3b0e4079e25e0ac246ed5c0e235c677fb75c490daea992ffbc2827&scene=21#wechat_redirect)

*   [详解：DPU五层架构软件栈模型](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247498381&idx=1&sn=163e6318cbd31f42ea4641411282cc57&chksm=faa20287cdd58b9123609703c2c1c40e2499947a86ad656b76de428b659903f354074f65fcc2&scene=21#wechat_redirect)


更新提醒：“[**存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”和“[**服务器基础知识全解(终极版)**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&chksm=83e8d3d1b49f5ac70927726b4c2e0f63a16204ec74ba056669b2425e02fea83793ffd10ca6d8&scene=21#wechat_redirect)”已经更新发布，还没有获取的读者，请在点击“原文链接”在微店留言获取（PDF阅读版本）。


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
