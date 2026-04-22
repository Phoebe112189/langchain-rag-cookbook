---
eid: 5d45b8b5caf7a2748ad47ce28de425972d21b2c9
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
面向AI高性能网络关键技术：超节点（SuperPod）


提醒：更新下载，已领请忽略！

数据中心4件套姊妹篇已全部发布：可购买“架构师技术全店资料打包汇总(全)”，或单独购买《服务器基础知识全解(终极版 第二版)》、《存储系统基础知识全解（终极版）》，《SSD闪存技术基础知识全解（终极版）》和《数据中心网络基础知识全解（精编版）》获取完整版。

之前购买过“架构师技术全店资料打包汇总(全)（已持续更新至48本）”的读者免费发放全店更新（请在发货的汇总链接下载），或请凭借购买记录在微店留言获取（PDF阅读版本）。

——以下正文——

本文来自“2025年AI网络技术白皮书”，系列文章：

[面向AI高性能网络关键技术：Scale Up（纵向扩展）技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761598&idx=1&sn=e9db8944a09482fa3b900b56276188d2&scene=21#wechat_redirect)

[AI网络架构变革与性能演进分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761597&idx=1&sn=995867378dd151c8660f9903d4f33da5&scene=21#wechat_redirect)

[面向AI高性能网络关键技术：UALink技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761619&idx=1&sn=6f9acc71662e9e5a3bca5ff0fd4df184&scene=21#wechat_redirect)

[面向AI高性能网络关键技术：4种新型互连技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650761626&idx=1&sn=353c69eeecd5e3b69d3ae81f1ae68785&scene=21#wechat_redirect)


超节点(SuperPod)是近年来为应对AI大模型训练与推理需求而发展起来的新型算力基础设施架构，它通过高速互连技术将大量计算单元(如GPU、TPU、NPU等)紧密集成，构建一个高带宽域(HBD)。

具体来说，超节点是指在一个物理机柜或一组紧密耦合的计算单元内部，通过高密度集成计算单元和专用的高速互联技术，实现近似单机性能的超大规模并行计算系统。它旨在突破传统服务器内部以及服务器之间通过PCle或标准以太网互联的带宽和延迟瓶颈，将数十甚至数百个加速器紧密连接，形成一个逻辑上的超大服务器，以支持张量并行、专家并行等对内部通信要求极高的并行计算任务。

超节点计算架构的关键特征包括：

●高密度算力集成：在有限空间内集成大量GPU或其他AI加速器，提供极致的计算密度。

●高速互联：采用NVLink、InfiniBand等高速互联技术，实现GPU之间以及GPU与网络之间的高带宽、低延迟通信，消除数据传输瓶颈。

●算力与网络深度融合：网络不再仅仅是数据的传输通道，而是与计算紧密结合，实现网络感知计算、网络融合计算，甚至计算重塑网络。例如，在超节点内部，通过引入节点内交换芯片，增强卡间P2P带宽，有效提升节点内网络传输效率。

●统一资源管理与调度：实现计算、存储和网络资源的统一纳管和融合路由调度，提升资源利用率和管理效率。

当前业界典型的超节点方案包括：

(一)英伟达DGX SuperPOD(以NVL72为例)

英伟达作为AI加速领域的领导者，其DGX SuperPOD系列是业界广泛采用的AI超级计算平台。其中，GB200 NVL72 SuperNode是其最新的代表性产品之一。GB200 NVL72 SuperNode将36个Grace CPU和72个Blackwell GPU集成到一个液冷机柜中。它采用“GPU-GPU NVLink ScaleUp+Node-Node RDMAScaleOut”的互联方式。


● Compute Tray:整个系统包括18个Compute Tray,每个Compute Tray包含2个GB200超级芯片，每个GB200超级芯片又包含2个Blackwell B200 GPU和1颗Grace CPU,整个机柜共72个B200 GPU和36个Grace CPU。

通过NVLink和NVLink-C2C技术，实现GPU之间以及GPU与CPU之间的高速内存共享和数据传输。单个Compute Tray提供7.2TB/s(单向28.8Tb/s)带宽，NVL72整机柜的Compute Tray提供129.6TB/S的NVLink带宽。

● Switch Tray:共包含9个Switch Tray,每个Switch Tray内置2颗NVSwitch芯片，整个机柜提供18个NVLink Switch芯片。整机柜后部通过线缆将ComputeTray和Switch Tray进行互联。单个Switch Tray提供14.4TB/s(单向57.6Tb/s)带宽，NVL72整机柜的Switch Tray提供129.6TB/s的NVLink带宽。这样超节点整机柜Compute Tray的GPU和Switch Tray的交换芯片之间就可以实现全连接。

● Scale Up:NVL72内部采用NVLink5和NVSwitch构建Scale Up网络，提供极高的带宽(每个Compute Tray通过NVLink/NVSwitch具有7.2TB/s的ScaleUp连接带宽)和超低时延(铜电缆连接节省了光模块引入的时延)。所有GPU可以访问整个超节点其他GPU的HBM内存和Grace CPU的DDR内存，实现统一内存空间。

● Scale Out:通过CX8800Gbps RNIC接入InfiniBand RDMA Scale Out网络，实现多个NVL72 SuperNode组成更大规模的SuperPOD(例如8个DGX GB200NVL72组成一个包含576块B200 GPU的SuperPOD)。

(二)华为CloudMatrix 384

CloudMatrix 384是华为推出的超大规模AI超节点解决方案，由384颗昇腾910C NPU芯片通过全连接拓扑结构互联而成。它创新性地提出了对等计算架构，将总线从服务器内部扩展到整机柜甚至跨机柜。


● Compute Tray:每个Compute Tray包含8块910C NPU,并且内置了7个L1-HCCS-SW交换芯片(上联Scale Up)+1个CDR交换芯片(上联Scale Out)。910C NPU采用Chiplet技术，集成了2颗910B和8颗HBM2e内存，单卡算力达到FP16781.25 TFLOPS,内存带宽3.2TB/s。每张NPU基于HCCS(High-speedComputing Cluster System)GPU-GPU私有高速互联协议使用8个通路分别连接到L1-HCCS-SW交换芯片，实现无阻塞带宽收敛比。

● Switch Tray:每个Switch Tray(CloudEngine 16800交换机)有16个业务槽，每个业务槽最大支持48个400G接口，整机支持768个400G接口。采用单层扁平化拓扑，构建NPU全互连(All-to-Al1)拓扑结构，消除传统网络的带宽瓶颈。

● Scale Up:CloudMatrix384的Scale Up带宽高达269TB/s,是NVL72的2.1倍。因物理距离限制，采用400G低功耗光模块(LPO),省略了传统DSP芯片以降低时延和功耗。

● Scale Out:采用Spine-Leaf 8导轨拓扑，通过400G光模块构建Scale Out网络，实现超节点间的互联，总带宽是NVIDIA NVL72的5.3倍。

(三)ETH-X

由ODCC牵头，联合中国信通院、腾讯等单位发起的ETH-X项目可以支持单个超节点64卡的计算能力，和英伟达的私有NVLink方案不同，ETH-X采用更为开放的RoCE方案。

● Compute Tray:每个Compute Tray包含4张GPU和1个X86 CPU,CPU和GPU之间通过PCle Switch对接。整个机柜共64张GPU.同时每个Compute Tray提供4个NIC用于Scale Out方向的扩展。

● Switch Tray:每个Switch Tray包含1颗支持RoCE的高性能51.2Tbps以太网交换芯片，整个机柜提供8个Switch芯片.GPU和Switch芯片支持100G serdes。

ETH-X整机柜GPU互联带宽为204.8Tbps.8个Switch Tray支持409.6Tbps的带宽，一半用于超节点柜内连接GPU,另一半的带宽用于背靠背连接旁边机柜的超节点或者通过L2HB Switch做更大的HBD域Scale Up扩展。

Intel Gaudi3GPU提供4.8Tbps的带宽，整个超节点机柜需要12个Switch Tray。ETH-X也支持Switch Tray没有外部Scale Up扩展口的方案，所有serdes连接都用于柜内互联，只需要4个2U高的Switch Tray。


请之前购买过**全店打包**“**架构师技术全店资料打包汇总(全)**”的读者，请凭借购买记录在微店留言**免费获取**（PDF阅读版本）。后续所有更新均免费发放（**目前48本资料**）。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
