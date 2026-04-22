---
eid: 1468ec7e8910
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:CUDA
- core:cuDNN
- fsd:Tesla
priority: 8
publish_date: '2025-08-05'
research_type: T2
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:52'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UfbSepBA26gXt5FbHwTRCR57BiaD7q0omJWlRa9bZQVicW4u6gJ48O8MQ/0?wx_fmt=jpeg)

华为开源CANN，挑战英伟达的CUDA霸权
=====================

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

在 GPU 的竞争中，硬件性能只是表面——深层次在于软件生态系统壁垒。就在今天，华为宣布开源CANN，正面硬钢CUDA霸权。
==============================================================

![image-20250805224858565](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UIFSRecvQcltkaf2aEC7jPwS5uKk559W8O0YCMpTvNsDicMo04SG1tLg/640?wx_fmt=png&from=appmsg)

  

Nvidia 的地位是建立在一个由领先硬件、网络能力以及深厚软件生态系统构成的三巨头之上。在这个生态系统的核心是 CUDA，这是一个专有的编程框架，允许开发者高效地将计算映射到 Nvidia 的 GPU 上。CUDA 的价值不仅在于其性能，还在于其广泛的库、优化的工作流程以及与广泛使用的机器学习框架的紧密集成，使其成为行业标准。

这里又要再次提到前段时间龙芯董事长讲的：从设计的复杂度来讲，通用CPU是最难的，其次是图形GPU，而AI用的NPU/GPGPU是比较容易的。如果CPU复杂度是1的话，那么图形GPU的复杂度是0.3-0.4，而AI芯片的复杂度还不到0.1，它就是矩阵乘法和卷积运算，就是需要堆料。

而且从国内这几年突然就冒出来的一堆GPGPU公司就能看出，GPGPU的设计难度确实不是很大，但这些公司没有一个能挑战英伟达，就是因为英伟达成熟的CUDA生态。笔者之前跟一个CSP的朋友聊，他们内部已经把国内头部的GPGPU/NPU公司的芯片跑起来了，但也是在原厂大力支持下才跑起来的，但并没有更多的精力去适配其他国产GPU厂的硬件，主要原因当然是因为软件生态。所以国内的某些GPGPU公司，还是会尽量兼容CUDA，不然都没有参与进去的机会。

在英伟达之前发布的一个声明中，也可以英伟达对于CUDA生态的重视程度：**NVIDIA 的一大优势在于我们拥有超过 600 万开发者的全球网络，他们基于我们的平台进行开发。如果我们失去这个生态系统，要重新夺回将几乎不可能。**

这个声明中特意提到了华为，老黄也害怕华为抢了英伟达的开发者生态，但为时已晚，华为真的来了。

![image-20250805221828669](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UwxKo05Z9QJtAB52QuFgeCY29ojr5rEiaibRqtMeiaWl6YibUU2iaC6vSncQ/640?wx_fmt=png&from=appmsg)

  

在Substack的ChinaTalk上，有一篇文章分析了华为的CANN和英伟达CUDA的现状，经过原作者的允许，我们下面把里面的部分内容，结合笔者自己的理解重新梳理一下。

CUDA的发展
-------

CUDA 的发展历程是 GPU 从图形加速迈向通用计算的变革史。20 世纪 90 年代，GPU 作为图形加速器逐渐可编程，1999 年英伟达推出首款 GPU，其卓越浮点性能吸引研究人员用于通用计算。2003 年，Ian Buck 团队推出 Brook 编程模型，扩展了 C 语言的数据并行能力。2006 年，英伟达在 Tesla 架构基础上推出 CUDA，开启了 GPU 通用计算时代。2007 年，CUDA 1.0 发布，支持 C 语言编程，适配 GeForce 8800 系列 GPU。此后，CUDA 不断发展，2008 年的 CUDA 2.0 引入 C++ 部分支持，2010 年的 CUDA 3.0 引入 Fermi 架构 GPU。随着技术演进，CUDA 陆续支持了 Kepler、Maxwell、Pascal 等架构，到 2022 年 CUDA 12.0 发布，支持 Hopper 架构和 Grace CPU，持续提升高性能计算和深度学习性能。

![image-20250805222858199](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9UVB1Z6ZTTMaCK9rBFl0KInaPYdYhfO47l4NACfabAjbJO2XbR709ibXQ/640?wx_fmt=png&from=appmsg)

  

CUDA 已从单纯的编程模型发展为全栈软件生态的核心。随着英伟达软硬件在深度学习领域的普及，其持续优化 CUDA，构建了包括深度学习库 cuDNN 在内的丰富工具集，大幅降低了高性能模型部署的门槛和专业要求。这几年，CUDA 不断进化，吸引了众多开发者且至今仍在完善。尽管闭源，英伟达重视开发者反馈并常融入更新，还通过在线论坛提供交流支持，以建立基于CUDA的开发者生态。到现在，英伟达在全球已拥有超过600万的开发者。

这种成熟生态带来了显著的转换成本：开发者若离开 CUDA，不仅要重写大量代码，还可能面临替代库不成熟的问题，同时失去庞大社区的技术支持。如今，多数机器学习开发者虽不直接编写 CUDA 代码，而是使用 Python 及 PyTorch、JAX 等框架，但 CUDA 依然是连接这些框架与英伟达 GPU 架构的关键后端桥梁，地位举足轻重。

华为的软件替代方案
---------

华为对 CUDA 最直接的挑战来自 CANN（昇腾神经网络计算架构）—— 这是专为昇腾神经网络处理器打造的专有编程环境。CANN 在软件栈中的定位与 CUDA 相当，为在华为硬件上运行高性能机器学习模型提供必要工具。与之配套的还有华为的高级深度学习框架 MindSpore，其概念类似 PyTorch。这两者共同构成了华为原生的替代方案，对标英伟达主导的 “PyTorch + CUDA” 组合。

CANN 的研发至少可追溯至 2019 年（当年华为被列入美国实体清单）。华为 2024 年年度报告中四次提及 2024 年 9 月发布的 CANN 8.0，称这一进展是提升 AI 计算能力的重要一步。

为提高 CANN 的 adoption 率，华为借鉴了英伟达 2000 年代推广 CUDA 的策略：直接派遣工程师入驻客户现场，协助代码迁移。

不过，尽管在原生软件栈上投入巨大，华为似乎也意识到，短期内用 CANN 取代 CUDA 并不现实。因此，其部分策略已从 “替代” 转向 “互操作”，这一点在华为日益深入参与 PyTorch 生态中体现得尤为明显。

为降低开发者从英伟达生态迁移的难度，华为将与 PyTorch 的兼容性作为重点 ——PyTorch 是目前学术界和工业界广泛使用的主流开源机器学习框架。该框架最初由 Meta 旗下 AI 研究实验室于 2016 年开发，2017 年公开发布，2022 年转入 Linux 基金会旗下，由更广泛的企业网络共同管理，形成了 PyTorch 基金会。基金会的核心成员包括 Meta、微软、谷歌、亚马逊、AMD、英特尔、英伟达，以及 2023 年 10 月加入的华为。

PyTorch 能让开发者用简洁直观的 Python 代码定义、训练和部署机器学习模型，其流行得益于 “即时执行” 模式：每个操作都能立即运行，相比谷歌 TensorFlow 等其他框架，更便于调试、原型开发和迭代。

从一开始，PyTorch 就针对英伟达 GPU 进行了优化 —— 新算子和功能会先在 CUDA 上测试调优，性能基准测试也常基于英伟达硬件；通过 Python 包管理器安装 PyTorch 时，会自动配置为在英伟达 GPU 上运行。这使得该框架几乎成了英伟达的 “原生工具”，要在非英伟达硬件上使用它，不仅需要替换后端，还得进行完整的生态工程改造。

但就像我们前面提到的，毕竟昇腾属于NPU，不是GPU的架构，所以在国内客户刚开始使用时，华为也是派了专门的工程师去一起调试，帮助客户能把真实的应用场景在昇腾处理器上运行起来。这并不说昇腾做的不好，而是所有的软件都要经历这样一个过程，英伟达的CUDA也是这么过来的。

CUDA vs CANN
------------

下面这个表详细对比了英伟达的CUDA和华为的CANN在各方面的差异。

维度

英伟达 CUDA

华为 CANN

生态系统策略

自上而下、长期闭环设计

自下而上、快速迭代

开发者基础

400 多万，深度嵌入学术界和开源软件

数十万，聚焦中国生态系统

工具链成熟度

历经 16 年完善，已完备

快速追赶，具备可用的迁移工具包

算子库

3 万多个算子，全场景支持

快速增长，聚焦工业和政府用例

模型生态系统

NGC 包含 1.2 万多个预训练模型

与 MindSpore 及国内模型关联

云集成

嵌入亚马逊云科技、微软 Azure、谷歌云

聚焦华为云及政府云

异构支持

主要为 CPU + GPU

CPU + GPU + NPU + DPU，自定义拓扑

人工智能框架绑定

PyTorch/TensorFlow 中的默认框架

与 MindSpore 深度集成

商业策略

知识产权授权 + 企业订阅 + 云收入分成

计算激励 + 助力芯片采用的生态系统支持

安全合规

遵循全球标准，但受出口管制限制

符合中国安全法规（如 SM 加密）

行业聚焦

通用人工智能：金融、零售、自动驾驶

政府、工业、医疗

学术参与

GTC、CUDA 认证、大学教材

通过 “智能基座” 合作覆盖 500 多所大学

开发者支持

技术社区、会议、认证

免费计算、迁移协助、大学项目

对英伟达的影响
-------

1、华为的Ascend AI芯片通过开源CANN降低开发者使用门槛，可能抢占英伟达CUDA平台的部分市场份额，当然主要是在我国。英伟达在全球AI芯片市场占据主导地位，但华为的开源策略可能吸引对成本敏感或寻求替代方案的客户。

2、开发者生态的挑战 ，英伟达的CUDA平台因其成熟生态和广泛开发者支持而领先。华为开源CANN旨在构建Ascend生态，吸引开发者从CUDA迁移或并行开发。如果CANN生态快速成长，可能分流部分开发者资源，长期削弱英伟达生态的独占性。

3、开源CANN可能加速华为AI技术迭代，通过社区贡献优化Ascend性能。这对英伟达形成间接压力，促使其加快CUDA、cuDNN等工具的创新步伐，以维持技术领先。

但最后还要提一点，其实除了英伟达，其他的国产GPU厂商也会受到影响，等昇腾的生态做起来了，而且国内的先进工艺产能也提升了，华为如果供货充足的话，其他的国产AI芯片何去何从？除了CSP们为了供应商的均衡还是会买一些其他厂商，还有其他理由不选择华为吗？

  

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9U0p2S6MlInSqSdlfv6sOqvQz9XtoNgqCXQDyWD2jMaQJDCg151cdYlA/640?wx_fmt=png&from=appmsg&watermark=1&tp=webp&wxfrom=5&wx_lazy=1)

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e8lzIjicCGSVtGjmzs4jVm9U0nl9ISv4wRB0AhWPNl6X0JNHxODzVo2KYmrX2IMesHhpkw0YKibmDvg/640?wx_fmt=png&from=appmsg&randomid=xnedp6rj&watermark=1&wxfrom=5&wx_lazy=1&tp=webp)