---
eid: b3f3421683e8b5b35dec658e5e94f1bdce1ae3dc
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
NVIDIA SuperPOD认证：GPUDirect与AI存储性能的多维评估


核心内容

**1\. DDN (DataDirect Networks)**

 - 认证产品: A³I A1400X2T Lustre阵列

 - 技术特性: 提供并行文件系统访问能力，支持大规模AI数据集处理。

 - 认证情况: 已获得SuperPOD认证。

**2\. IBM**

 - 认证产品: Storage Scale System 6000 (SSS6000)

 - 性能数据:

   - 读取速度：340 GB/s

   - 写入速度：175 GB/s

 - 技术特性: 提供强大的读写性能，满足SuperPOD对于大规模AI任务的要求。

 - 认证情况: 已获得SuperPOD认证。

**3\. NetApp**

 - 认证产品: 运行BeeGFS的EF600

 - 技术特性: 提供并行文件系统访问，具备高性能和可扩展性。

 - 认证情况: 已获得SuperPOD认证。

 - 后续: NetApp的另一款产品ONTAP AFF阵列是否会获得SuperPOD认证尚未确定。

**4\. VAST Data**

 - 认证产品: Data Platform

 - 技术特性: 提供并行文件系统访问，专注于高性能和可扩展性，满足AI推理和训练的数据需求。

 - 认证情况: 已获得SuperPOD认证。

**5\. WEKA**

 - 技术特性: 提供并行文件系统访问，具备良好的可扩展性和高性能，支持AI数据管道。

 - 认证情况: 已获得SuperPOD认证。

**6\. 戴尔 (Dell)**

 - 计划认证产品: PowerScale OneFS

 - 技术特性: 通过“Project Lightning”项目为PowerScale OneFS添加并行文件系统支持，预计将帮助其满足SuperPOD的性能和可扩展性要求。

 - 认证情况: 尚未获得认证，但计划中。

**7\. Pure Storage**

 - 计划认证产品: 未明确具体型号

 - 技术特性: 关注大规模部署下的性能和扩展性，已经向NVIDIA提交性能基准，等待独立测试和认证。

 - 认证情况: 计划中，尚未获得认证。

**8\. Hitachi Vantara**

 - 现有认证: VSP One已通过BasePOD认证

 - 技术特性: 正在推进SuperPOD认证，预计将争取获得。

 - 认证情况: 目前尚未获得SuperPOD认证，但在准备中。

**9\. MinIO**

 - 技术特性: 提供开源的DataPOD对象存储，可水平扩展以支持任意数量的GPU服务器。

 - 认证情况: 虽然具备强大扩展性，但未计划寻求SuperPOD认证，因认证主要针对文件系统存储。

\-----

NVIDIA的GPUDirect技术虽然凸显了存储阵列的带宽重要性，但其SuperPOD认证更全面地评估了带宽、延迟、可扩展性及大规模数据集处理能力。

**参考**：[下一代生成式AI的DGX架构设计](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494869&idx=1&sn=70f5a1a828d3368a48a69a3a68123651&chksm=ce8837def9ffbec830c148cd437fb1e5befeda582cee1ddbd657625f7b0b64ac2a85bc1caab8&scene=21#wechat_redirect)

GPUDirect Storage（GDS）旨在通过绕过主机操作系统和CPU/内存，直接访问NVMe存储设备，从而提升I/O性能。各供应商公布的GDS性能数据为市场提供了一个对比基准。

**参考**：[各存储厂商支持GPUDirect的情况](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247489697&idx=1&sn=116449988369fdb1f4b4948516c7d24f&chksm=ce8bc3aaf9fc4abcb39fcf4a3cbd02470a30ab156c9787107cdd526afb69746fe52c01e4d73e&scene=21#wechat_redirect)


我们汇总了近年来十家供应商的测试结果。随着AI市场的成熟，训练和推理工作负载的界限日益明晰，同时生成式AI、向量搜索需求以及AI数据管道概念也逐渐兴起。现代AI存储系统必须支持整个数据管道的各个阶段，并满足推理和训练的数据访问需求。

基于此，NVIDIA对DGX SuperPOD（其最高端GPU服务器）认证的存储供应商提出了全面要求，不再仅限于高速数据传输到GPU。虽然带宽仍然重要，但已不是唯一衡量标准。我们认为，单纯评估每节点的GPUDirect性能是不全面的。评估应该更加综合：系统是否能提供足够的性能以确保SuperPOD高效运行，同时满足NVIDIA在延迟、持续性能、支持数千GPU的可扩展性、大规模AI数据集处理能力以及系统和软件兼容性等方面的要求？

性能固然关键，但不仅限于GDS带宽。可扩展性同样至关重要。Pure Storage高级总监Hari Kannan表示：“我们正在推进NVIDIA SuperPOD认证，这主要围绕性能展开。SuperPOD的核心在于保证大规模部署下的性能水平。为此，我们必须向NVIDIA提供性能基准，他们也会进行独立测试，以验证是否符合SuperPOD的所有基准要求。”这些具体基准尚未公开。

**参考**：[Pure Storage：我们致力于成为领先的AI数据平台](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495256&idx=1&sn=fc3eeb022de2b8800ff1454bcb206ed8&chksm=ce883553f9ffbc450c8e6d860cb9d3424451553da15e4a187e346dbac74c4cec1429edd8058b&scene=21#wechat_redirect)

目前已知的五家SuperPOD认证存储供应商包括：DDN的A³I A1400X2T Lustre阵列、IBM的Storage Scale System 6000、NetApp运行BeeGFS的EF600、VAST Data的Data Platform以及WEKA。这些供应商均提供并行文件系统访问能力。

**参考**：

*   [DDN公司AI解决方案深度解析（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493245&idx=1&sn=16ac8277ab9d1d13c1d35c426c5b1e09&chksm=ce883d76f9ffb460199618ee24ce6eb050ec0d7f7d46f8c3f202000baa4e09cdc6b141507974&scene=21#wechat_redirect)

*   [NetApp公司AI解决方案深度解析（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493306&idx=1&sn=78fc1b8ae6ebb90d5e2059d932394f1d&chksm=ce883db1f9ffb4a7a147893d4c38871620ae4bbaa7b724bb50a519bd07bd6df87d4e3565e311&scene=21#wechat_redirect)

*   [WEKA公司AI解决方案深度解析（PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493352&idx=1&sn=9de3c49c401fd082244eea69729b30a1&chksm=ce883de3f9ffb4f5a21243518dd96e063e68f2c51914946edbbdd40c2cb39b6ec3f5b7673143&scene=21#wechat_redirect)


据了解，IBM的NVIDIA SuperPOD认证显示，单台SSS6000的读性能可达340 GB/s，写性能可达175 GB/s。计划支持SuperPOD的存储供应商还包括戴尔的PowerScale和Pure Storage。

戴尔正通过“Project Lightning”项目为其PowerScale OneFS操作系统添加并行文件系统支持，这很可能有助于满足SuperPOD的性能和可扩展性要求。

**参考**：

*   [戴尔PowerScale存储升级，强化AI模型训练支持](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496041&idx=3&sn=5965c7aba97018181ea8a19eb27af32c&chksm=ce882a62f9ffa3741e54b6a861547d972994644d6e344076d1778ec0b4c16fa63ddd68b6a013&scene=21#wechat_redirect)

*   [增加并行文件系统功能是怎么实现的？（2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496290&idx=1&sn=738a81e8562f222a8f5c714ef54e9b91&chksm=ce882969f9ffa07fd52cf5cc52d31a83c2a15106752d4a4d1b4a6c15d622c33a398b96a8b44e&scene=21#wechat_redirect)


我们获悉，Hitachi Vantara已通过VSP One存储的BasePOD认证，预计他们也将争取SuperPOD认证。我们已询问NetApp的ONTAP AFF阵列是否会获得SuperPOD认证，如有回复将及时更新相关信息。

MinIO表示其开源DataPOD对象存储可水平扩展以支持任意数量的GPU服务器，但据我们了解，他们并未寻求SuperPOD认证。该认证主要针对文件系统存储，尽管底层可能由对象存储支持，但前端呈现的仍是文件系统。

**参考**：[参考架构：为超大规模AI构建高效数据基础设施](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247498766&idx=1&sn=91ac48e26cda936d8c42cc2ccdbb798b&chksm=ce882705f9ffae137e1a262b19728ef366e0a278d4329d6753f7999d09ee446dce85040fc43c&scene=21#wechat_redirect)

SuperPOD存储认证更像是一个兼容性测试，而非单纯的性能竞赛。NVIDIA的最佳市场策略是拥有多个通过SuperPOD认证的数据访问存储供应商，而非公布一个可比较存储供应商性能的SuperPOD基准。我们预计供应商的具体SuperPOD存储性能数据不会公开发布。

\-----

Source:How Nvidia assesses SuperPOD AI storage performance; Chris Mellor; September 3, 2024


\-\--【本文完】\---

近期受欢迎的文章：

1.  [AI/ML数据基础设施参考架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247495370&idx=1&sn=52a1fb27a725a6ac8a0e2d0dde3275d9&chksm=ce8835c1f9ffbcd77a7bc2e98f090b605b2650272071b6124203af3e28ef82922f79f2284537&scene=21#wechat_redirect)

2.  [NVIDIA DGX H100 系统（BasePOD）+ WEKA 参考架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493632&idx=1&sn=11e5f8f535cb60f6cdae5fb4e8c06497&chksm=ce88330bf9ffba1d62e71d34b8f91f918f57f6bf23d508b02bfb7e247d87bc1e9575c3e03b5b&scene=21#wechat_redirect)

3.  [NVIDIA DGX SuperPOD + VAST 参考架构](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247489066&idx=1&sn=26bf90938c7a0760a68b7936d0af88b3&chksm=ce8bcd21f9fc44374765d15c30224a7c721088668cc47a61dbd8af242618c8f06471f8a43619&scene=21#wechat_redirect)

4.  [AI基础设施突飞猛进：探寻最新进展](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247497828&idx=1&sn=cd773f0ad4ad189fbf3ad822506c2bb8&chksm=ce88236ff9ffaa7920d1f0a87ccbeba0154f64809bc61721be8aec496c0e8b061129061d10c7&scene=21#wechat_redirect)

5.  [LLM训练的存储需求：训练数据和检查点](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247498895&idx=1&sn=226c97f7173d58f5acd543db1cbeba88&chksm=ce882784f9ffae9234055eeee11ddfad3d22994c42560ee6ed7e521c5c289421851fece433a3&scene=21#wechat_redirect)


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
