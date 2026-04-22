---
eid: 796eeef310ae
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:11'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuicDWIVh3zfQylzhN2TEhyVnjjDlxY5oTib82LIXHR8BYqcGoOrr7pB1A/0?wx_fmt=jpeg)

恢复人工智能辅助软件开发生命周期的可靠性 —— 考虑AI生成代码的语义正确性。
=======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![3D 代码块，插图](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuc2PjAYSR5ADwUcU7hTDGcmh5eLiaxcJT5ichEol07F3lXcoBE7nkIrwg/640?wx_fmt=other&from=appmsg)

作为软件开发生命周期 (SDLC) 的一部分，生成式人工智能无疑提升了原始编码的速度。工具可以在几秒钟内生成语法正确的样板代码、REST 端点和数据转换逻辑。这种速度的提升将不确定的信任置于可靠性之上。我们现在面临着一个更根本的问题。它与人工智能生成的代码的速度或语法正确性无关，而是关乎语义正确性。SDLC 的瓶颈现在在于非功能性需求，例如延迟、弹性、容错和安全性。3

随着代码编写的边际成本接近于零，经济和运营价值的考量已从开发新应用功能所需的工程时间转变为信任的概念：即对系统在混乱的实际运行中满足其服务水平目标 (SLO) 的信心。软件开发生命周期 (SDLC) 中的稀缺资源不再是开发功能的工程时间，而是特定专家为保证系统可靠性而必须持有的信任。站点可靠性工程师 (SRE) 处于 SDLC 中 AI 革命的核心，他们并非 AI 生成输出的实用用户，而是与设计者无关的 AI 生成可靠性验证者。2

**测试**  

人工智能生成的测试很可能会远远超出单元测试的范围。它们可以并且将会融入复杂的流程，例如生成式模糊测试和结构感知模糊测试。6给定协议定义（例如 Protobufs 或 OpenAPI 规范），人工智能可以生成有效但意外的输入，从而暴露一些标准测试实践无法检测到的深层序列化错误。人工智能还可以通过模拟各种系统中断和操作故障来编排更复杂的混沌工程1 ，这些故障可能不会导致完全的破坏性，但会使其变得不可靠，例如服务器时钟不匹配或分布式系统中的节点发送错误数据。

但我们追求的并非测试覆盖率，而是风险规避。对于 SRE 来说，基本工作是如何引导 AI 系统。这意味着建立一个风险模型，甚至可能借助 AI 的帮助，该模型基于代码变更、圈复杂度和服务依赖关系图的中心性等标准，为测试优先级提供权重。对身份验证服务进行测试，P99 延迟 SLO 为 P99（延迟）<150 毫秒，其价值远高于对异步批处理作业进行一千次测试。AI 提供大规模模拟的引擎，SRE 提供目标函数，并确定在何处投入昂贵的计算资源来验证系统架构中最细粒度、最关键的测试。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuW0uqzN9dblh8kibicy2SXe3yqkCceRAyfgpMjibR5SQF7Xn1NCibYDckQQ/640?wx_fmt=other&from=appmsg)

图 1

图 1 展示了一个 AI 驱动的测试流程，其中 LLM 生成一组详尽的测试，然后由风险加权引擎进行筛选和优先级排序。该引擎的模型可以根据来自生产事件数据、依赖关系图和 SLO 定义的大量数据进行训练，从而将测试重点放在重要的代码路径上。

**迁移**  

虽然测试解决了代码和系统层面的可靠性问题，但在平台迁移过程中也会出现可靠性风险。Redis 到 Valkey 4, 7等迁移场景表明，即使 API 保持稳定，也必须重新验证信任。

从 Redis 迁移到 Valkey 的案例是可靠性风险潜伏在 API 兼容性抽象之下的典型案例。命令集基本相同，但实现上的差异可能会对生产系统产生直接影响。例如，Valkey 新增的基于 slot 的多线程7从根本上改变了 Redis 单分片单线程模型的关键性能方面，可能会引入新的竞争条件，或者仅仅改变复杂脚本的延迟分布。

AI 工具可以提供一种智能的方式来降低这一过程的风险。LLM 可以执行静态分析，不仅可以识别已弃用的命令，还可以识别可能对线程模型变化敏感的惯用语和模式（例如，在脚本中大量调用 KEYS 不会造成问题的可能性有多大？）。更重要的是，AI 可以执行工作负载合成。如果您提取并分析生产环境中 Redis 实例的 MONITOR 命令的输出，就可以创建一个高保真负载测试套件来模拟生产环境中的命令组合、键分布和并发性。这使得工程师能够发现“语义漂移”何时发生；也就是说，API 契约得到满足，但性能特征却发生了变化——这可能会在用户受到影响之前，在生态系统中 Redis 实例的下游引发问题。同样，SRE 将获取直方图和 HDR 报告，并验证 P99.9 延迟和内存分配模式在合成负载下是否保持在系统的错误预算范围内。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuVVzVY8TqpoYQLPCBoh6vlDZCuNRNlsO7e1jMmnuhwibTAef3oSiaMs9w/640?wx_fmt=png&from=appmsg)

图 2

图 2 展示了 Redis 与 Valkey 的仪表板和内存碎片化指标对比，两者均运行基于生产流量的 AI 合成工作负载。它不仅突出了 API 兼容性，还突出了延迟和内存碎片化的差异，这些差异可能会重新定义下游系统的可靠性。

**可观察性**  

即使经过仔细的测试，系统一旦投入使用，也可能会发生意想不到的变化。正因如此，可观察性（能够从复杂系统中获取有用信息）对于提升人工智能的可靠性至关重要。

在复杂的微服务环境中，可观察性并非数据问题，而是一个信号提取问题。AI 模型尤其擅长识别高基数指标、分布式跟踪、5和结构化日志之间的关联。如果 AI 模型注意到 API 网关上 5xx 错误激增，并将其与缓存未命中率的增加以及缓存层中一系列 Pod OOM Killed 事件关联起来，那么或许可以建议工程师进一步查找服务依赖关系链。所描述的关联仅仅是开始，而不是结束。SRE 需要投入的不仅仅是时间和精力，才能提供足够的推理链。在本例中，SRE 调查并发现最近的部署更改了高效的分页 HSCAN 操作，并将其替换为函数内的完整键空间 HGETALL。这一更改对缓存服务器的内存利用率产生了副作用，使其不再受到限制，最终导致缓存容器因 OOM Killed 事件而非正常终止。这反过来又导致 API 的缓存使用产生 API 错误。

显然，AI 可以从架构和操作层面识别分布式系统中的错误症状；然而，最有效的诊断方法还是工程师。不过，随着反馈逐渐融入模型，工程师有责任提供合理的背景解释。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuVSiaWiaWWT7dZnxMOGLuGDNZYJStAheMPG4KyBjsHVvs0PUv3FMLYGRQ/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbufNWRgZhsibyyxC1BO0KMpuOvs6cXf7rb71Qwk0ibj8nLibib226eK27KAw/640?wx_fmt=png&from=appmsg)

图 3

图 3 可用于呈现事件工作流程。“之前”状态显示一个事件和一系列不同的警报，这些警报都指向同一个 OOM Killed 事件。“之后”状态显示同一服务中发生了相同的 OOM Killed 问题，但 AI 关联引擎将这些警报归为一组，并为 SRE 提供了一个关于根本原因的假设。工程师能够将此假设映射到特定的代码级发现（HGETALL 被误用）。处理后的发现是工程师提供给模型的新数据的一部分。

**模型管理**  

AI 系统的使用并不意味着可靠性工程学科已经自动化，而是被重构了。传统的可靠性、创建和分析环节变成了管理和验证环节，或者更确切地说，工程师不再只是创建系统，还必须构建和完善 AI 模型，以帮助该服务在生产环境中运行。工程师成为模型的管理者，负责运用架构环境、业务逻辑和分布式系统的基本原理，将 AI 构建的通用逻辑模型转化为其生产环境的合理、高保真体现。

在这个弹性工程原则比以往任何时候都更加重要的世界里，工程师必须记住，人工智能提供规模化、新的杠杆能力的能力并不会免除人类工程师运用其深厚能力的责任，因此开发的系统不仅开发速度快，而且从根本上来说，其核心也是可验证的、可持续的。

By Rahul Chandel

**参考**

1\. Basiri, A.、Behnam, N.、de Rooij, R.、Hochstein, L.、Kosewski, L.、Reynolds, J. 和 Rosenthal, C. (2016)。混沌工程。_IEEE 软件_，33(3), 35-41。

2\. Beyer, B.、Jones, C.、Petoff, J. 和 Murphy, NR (2016)。_站点可靠性工程：谷歌如何运行生产系统_。O'Reilly Media。

3\. Forsgren, N.、Humble, J. 和 Kim, G. (2018)。_《加速：精益软件和 DevOps 的科学》_。IT Revolution Press。

4\. Redis 文档。(2024)。Redis 命令和架构，https://redis.io/docs/

5\. Sigelman, BH, Barroso, LA, Burrows, M., Stephenson, P. 等 (2010). Dapper，一个大规模分布式系统跟踪基础设施。技术报告，谷歌。

6\. Sutton, M.、Greene, A. 和 Amini, P. (2007)。_模糊测试：暴力破解漏洞发现_。Addison-Wesley。

7\. Valkey 项目。（2024 年）。Valkey _：一个开源的高性能数据存储_，https://valkey.io/