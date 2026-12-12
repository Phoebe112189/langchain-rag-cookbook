---
eid: abb4a594594c
is_stale: false
matched_chains:
- core:NVIDIA
- core:英伟达
- core:黄仁勋
- core:H100
- core:B200
- core:GB200
- core:H800
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIvJXtV5PkBLBBOwLa18icv6bbMYyYkadlMzZ1kuufGLHORcFhlH9sJpzqazIVEoicHBh2L68XVtVWQ/0?wx_fmt=jpeg)

华为的强力AI策略似乎奏效了——据称CloudMatrix 384的性能优于运行DeepSeek R1的Nvidia处理器
=============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIvJXtV5PkBLBBOwLa18icv6bGWYKP8uxbvttwjic54OrG9wL8Yaf40DTzvPSLibNu25NXfdn65K7gEg/640?wx_fmt=png&from=appmsg)

（图片来源：华为）

华为的CloudMatrix AI集群在试图击败Nvidia时采用了一种相对简单的方法，该公司的研究人员和一家外部公司声称该方法至少在一个案例中取得了成功。最近的一篇技术论文预测（https://www.scmp.com/tech/tech-trends/article/3315068/how-huaweis-ascend-ai-chips-outperform-nvidia-processors-running-deepseeks-r1-model），Ascend 910C芯片集群在运行DeepSeek的R1 LLM时的性能已经超越了Nvidia的H800芯片。

华为与中国人工智能初创公司 SiliconFlow 合作发表了一篇技术论文，该论文发现华为 CloudMatrix 384 集群在运行 DeepSeek 模型方面的表现超越了英伟达。在运行 DeepSeek 的 6710 亿参数 R1 模型时，该集群的硬件和软件堆栈的性能超越了使用英伟达 H800 芯片（H100 的简化版，专门出口到中国）的系统，也超越了H100 本身。

对于被禁止接触芯片生产前沿技术的华为来说， CloudMatrix 384是一个强行解决方案。CloudMatrix 是一个机架级系统，它将 384 个双芯片组海思 Ascend 910C NPU 与 192 个 CPU 组合在一起，分布在 16 个服务器机架上，所有服务器内部和服务器间通信均采用光纤连接，以实现极快的互连速度。

该研究论文认为，华为推出 CM384 的目标是“重塑人工智能基础设施的基础”，另一位华为科学家表示，发表该论文本身就是“为了在国内技术生态系统中建立信心，使用中国开发的 NPU 超越 Nvidia 的 GPU”。

理论上，CloudMatrix 384 集群的原始性能比 Nvidia 的 GB200 NVL72 系统更高，可提供 300 PFLOP 的 BF16 计算能力，而 NVL72 仅为 180 BF15 PFLOPS。华为集群还拥有与 Nvidia 竞争 LLM 的软件；据称，CloudMatrix-Infer LLM 解决方案能够以每秒每 TFLOP 生成 4.45 个令牌的速度预填充提示，并以每秒每 TFLOPS 生成 1.29 个令牌的速度生成响应，论文声称其效率超过了 Nvidia 的 SGLang 框架。

当然，CloudMatrix 384 并非全面优于 Nvidia 的解决方案，其主要缺点在于功耗和效率。CloudMatrix 的功耗是 Nvidia GB200 NVL72 的四倍，总功耗为 559 千瓦，而 NVL72 的功耗为 145 千瓦。将更多芯片塞进一个单元，其计算能力超越了 Nvidia，但代价是效率，大约降低了 2.3 倍。

然而，对 CloudMatrix 感兴趣的中国客户被禁止访问由 Nvidia 驱动的 AI 集群，因此这些比较对他们来说意义不大。更不用说，中国大陆能源丰富，过去三年该地区的电价下降了近 40%。

正如英伟达首席执行官黄仁勋本月早些时候在法国VivaTech大会上所分享的那样，英伟达在芯片性能方面遥遥领先于华为。“我们的技术比他们领先一代，”黄仁勋声称，华为内部也很快表示赞同。但黄仁勋很快补充道：“人工智能是一个并行问题，所以如果每台计算机都不够用……那就再加点计算机吧。”

CloudMatrix 虽然拥有 16 个机架，而且能耗高，但凭借其超快的互连速度和强大的软件堆栈，对于追求极致 LLM 性能的中国客户来说，仍然是一个极具吸引力的选择。对于那些希望深入了解 CloudMatrix 384 的人来说，我们在其发布时发表的文章更深入地探讨了这款“AI 超级节点”超越 Nvidia 产品的原因。

tomshardware.com