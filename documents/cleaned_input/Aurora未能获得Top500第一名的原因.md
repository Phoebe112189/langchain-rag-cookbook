---
eid: 4b1036d54131ccc3e80ea7e2163b11bf2461b622
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: []
---
Aurora未能获得Top500第一名的原因


核心摘要

*   **性能特征**：Aurora系统正在安装中，有望超越Frontier成为性能最高的超级计算机。

*   **设计理念**：Aurora的设计决策是将更多的芯片空间和功率预算分配给AI和混合精度部件，而不是专注于高性能LINPACK运行，旨在平衡科学计算和AI计算。

*   **硬件选择**：Aurora的硬件设计选择与Frontier有所不同，例如Aurora中的英特尔GPU Ponte Vecchio没有专用于FP64（双精度计算）的矩阵引擎，这使得Aurora在高性能LINPACK基准测试中功耗劣势，但在低精度计算上效率更高。

*   **稳定性考量**：制造商优先考虑Aurora的长期稳定性，进行压力测试以实现目标MTBF，使组件能够长期稳定运行。


\-----\[以下为正文\]-----

位于美国阿贡国家实验室的Aurora超级计算机的制造商解释了为何该系统未能在全球最快超级计算机的Top500榜单中占据首位。

Aurora的性能略高于1 exaflops，位居第二，排名第一的Frontier性能约为1.2 exaflops。Aurora突破了exaflop门槛，使其成为仅有的两个突破这一门槛的系统之一。

主办方似乎更重视系统的实用性而非性能。只有时间能证明花费的数亿纳税人资金是否物有所值。

作为该系统的主要参与机构，阿贡国家实验室、HPE和英特尔解释了为什么Aurora尚未完成，并回答了基准测试的问题。

Aurora运行在英特尔称之为“Exascale Compute Blade”的芯片上，配备52核的Xeon CPU Max和英特尔数据中心GPU Max。

**基准测试尚未完成**

Aurora系统仍在安装中，系统的性能还有提升空间。

高性能LINPACK测试代表了整体系统性能的约80%到90%，仍有可能使Aurora超越Frontier登上榜首。

Aurora的理论性能估计为2 exaflops。实际性能测量约为此数值的55%，这与其他超级计算机的表现一致，通常在50%到70%之间。

**系统并非为高性能LINPACK运行而构建**

Aurora的硬件选择表明，该系统并非专为实现最高的高性能LINPACK基准而构建。

相反，该系统旨在平衡科学计算和AI计算。系统在有限的系统基准测试中实现了10.6 exaflops的混合精度计算性能。

科学计算正向混合精度计算转变，阿贡国家实验室、HPE和英特尔正在通过Aurora展望未来。同时，Aurora满足了需要双精度计算的传统科学应用需求。

Aurora的制造商有意不包括那些会提升Top500主要基准的处理单元。

**系统拥有更多AI硬件部件**

Aurora的设计决策是将更多的芯片空间和功率预算分配给AI和混合精度部件，而不是Frontier。

例如，Aurora中的英特尔GPU Ponte Vecchio没有专用于FP64（双精度计算）的矩阵引擎。相比之下，Frontier中的AMD MI250X具有专门的部件，用于更快、更高效的FP64矩阵计算。

专用的FP64引擎使MI250X在LINPACK基准测试中具有优势。然而，大多数科学计算无法利用MI250X的双精度矩阵单元。

“这是一个有意为之的设计决策，我们没有为双精度矩阵单元使用芯片。我们将额外的芯片用于加速低精度计算。例如，在bfloat16中，我们获得了更高的性能。这就是技术原因。”阿贡国家实验室的exascale项目负责人Rick Stevens表示。

这使得Aurora在运行高性能LINPACK基准测试时的功耗处于劣势，但在低精度计算上，Aurora获得了更多的效率。

**系统压力测试**

Aurora的制造商优先考虑Aurora的长期稳定性，而不是基准测试。

“这是一种全新的GPU架构，以规模化进入市场。作为技术的首个应用实例，构建一个如此庞大的系统确实不同寻常，因为这要求我们不仅要理解单个GPU和微架构的性能优化，还要进行规模化调试，这对各个组件的可靠性提出了极高的要求。”Stevens表示。

阿贡国家实验室正在进行压力测试，以实现目标MTBF（平均故障间隔时间），以实现稳定性，使组件能够运行十年或更长时间而不会出现故障。

**El Capitan正在崛起**

业内人士预测，劳伦斯利弗莫尔国家实验室的El Capitan超级计算机将在未来几年内最终夺得超级计算的桂冠。正在建设中的系统部分已经在Top500中排名第47，并将通过更多的基准测试提升排名。

这个20 petaflops的系统展示了AMD的硬件——第四代24核EPYC CPU和Instinct MI300A GPU。

\-----

Source:Agam Shah; Some Reasons Why Aurora Didn't Take First Place in the Top500 List; May 15, 2024


Source: https://www.intel.com/content/www/us/en/newsroom/news/intel-delivers-ai-accelerated-hpc-performance.html#gs.926sux

\--【本文完】\---

近期受欢迎的文章：

1.  [Aurora Exascale Architecture（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491832&idx=3&sn=167dac18cb66798534a1137f5e6d5eb4&chksm=ce883bf3f9ffb2e5649dd57afdc7be21b8bcf7d40e3fd9d5da7cb3f09d8d5397a2e1169eb8b2&scene=21#wechat_redirect)

2.  [NSF支持的网络基础设施上的AI和HPC融合](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490595&idx=1&sn=fda805ff6ce860d762867d3464701c88&chksm=ce8bc728f9fc4e3ed0892caecd47419055d70235dee9b5e614aadd483ce1fbb4f73c749250b7&scene=21#wechat_redirect)

3.  [全球超级计算大会（SC'23）回顾](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491750&idx=1&sn=33edc31fe11ce28c16862dcc64f8fa2a&chksm=ce883badf9ffb2bb69e5136915950aca1a92f9f44bd7d3a615687b9f1769a16d72f0f178a2a2&scene=21#wechat_redirect)

4.  [HPC/AI市场动态报告（SC23）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491454&idx=1&sn=2f2b0d7ee2bc4ea7aa02652b59432365&chksm=ce8bc475f9fc4d63d65c1093adbeb409b16c4cf302beb181bfc375dee2d8f566e90580805ce1&scene=21#wechat_redirect)

5.  [HPC系统管理最佳实践分享：德州超算中心（TACC）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247489846&idx=1&sn=ae19b74bedfd5cf01be377017770652c&chksm=ce8bc23df9fc4b2bd5982f49fb3dce6be242eca15c940fd05405cba88f90c8156e1b1dd02d13&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
