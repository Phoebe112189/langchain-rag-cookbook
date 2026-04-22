---
eid: 9074ed127f89
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:DGX
- core:HGX
- breakthrough:architecture:MoE.*架构
priority: 10
research_type: T2
source_account: 算泥
strategic_alert: true
triage_date: '2026-02-01 19:48:02'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceq8XD03VtJRSAM3tL9PCuCL6Rx5jF5gswQNDq7NAS1uv6mea8rMUIJwg/0?wx_fmt=jpeg)

Transformers因OpenAI的GPT-OSS模型发布进行了重大升级，引领AI开源技术革命
=================================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

OpenAI开源GPT-OSS模型，直接催更了AI模型库的“武林盟主”Transformers进行一系列重大技术升级，让大语言模型的加载、运行和微调，变得快到飞起，而且其他模型也能轻松用上。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqFGN88TicQ2gqgYW6brRQdsKCaYnR8gZnSUIwsVQNborSaCWiclicCXDRw/640?wx_fmt=png&from=appmsg)

故事要从2025年8月说起，OpenAI开源了GPT-OSS模型。这是自GPT-2之后，OpenAI这位昔日的“屠龙少年”，首次重归开源的怀抱，给整个社区带来了一场酣畅淋漓的技术甘霖。GPT-OSS（Open Source System）模型系列，一个gpt-oss-120b，另一个是gpt-oss-20b，是目前顶尖的开放权重推理模型之一，并且还打包了一堆黑科技，比如MXFP4量化、高效内核、全新的聊天格式等等，核心目的就是让这些庞大的语言模型，即便是在我们普通人的消费级硬件上，也能欢快地跑起来。

就像OpenAI官方公告里说的那样：“我们正在发布gpt-oss-120b和gpt-oss-20b——两个最先进的开放权重语言模型，以低成本提供强大的真实世界性能。这些模型在灵活的Apache 2.0许可下可用，在推理任务上优于类似大小的开放模型，展示了强大的工具使用能力，并针对在消费级硬件上的高效部署进行了优化。”

#### 扒一扒GPT-OSS

GPT-OSS采用的是混合专家（MoE）架构。根据OpenAI官方给出的“体检报告”，GPT-OSS的底子是这样的：

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqBVnibXVu9jxDcvI0ibChEclFDK60bFFh172YTYry9icaA6GSrSBIzl7GA/640?wx_fmt=png&from=appmsg)

除了MoE架构，GPT-OSS在注意力机制这个核心部件上也玩出了新花样。它采用了密集注意力和局部带状稀疏注意力交替出现的模式，有点像GPT-3的升级版。

具体来说，有几个亮点：它使用了分组多查询注意力，组大小为8，这能有效减少计算注意力的内存占用和计算量。同时，它还用上了旋转位置嵌入（RoPE）来进行位置编码，这玩意儿特别擅长处理超长文本。

GPT-OSS模型还引入了一个叫“注意力汇”（Attention Sinks）的机制，不仅能提升模型质量，还能让模型更好地处理长上下文。vLLM团队都迫不及待地把这个功能加到了最新版的Flash Attention 3里。

至于“喂”给它们的数据，OpenAI主要用了英文的纯文本数据集，特别侧重在数理化生、编程和通用知识这些领域。分词器用的是o200k\_harmony，这个分词器是OpenAI o4-mini和GPT-4o所用分词器的“超集”，OpenAI也很大方地把它一起开源了。

GPT-OSS模型经历了一套非常复杂的后训练流程，包括监督微调和高强度的强化学习。目的就是让模型的行为符合OpenAI的模型规范，并且学会像人一样，在回答问题前先进行一步步的“思维链”（CoT）推理和使用工具。有趣的是，这两个模型还支持三种推理“努力级别”——低、中、高。开发者只需要在系统消息里简单设置一下，就能在延迟和性能之间找到自己想要的平衡点，非常灵活。

GPT-OSS的性能在推理、编程和工具使用方面，表现相当惊艳。我们直接看OpenAI官方公布的“成绩单”：

*   gpt-oss-120b在编程竞赛（Codeforces）、通用解题（MMLU和HLE）和工具调用（TauBench）这些项目上，比自家的o3-mini强，跟o4-mini打得有来有回，甚至更好。
    
*   在像健康咨询（HealthBench）和数学竞赛（AIME 2024 & 2025）这类专业领域，gpt-oss-120b甚至反超了o4-mini。
    
*   而小一点的gpt-oss-20b，虽然参数量少，但在很多测试中也能跟o3-mini掰掰手腕，有些任务上甚至还赢了。
    

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqjSkT7ZiaYsaY9SiaMUkgqQ8JOwicRRicibevpAAweKNibFibMLouLAdnsGIpg/640?wx_fmt=png&from=appmsg)

从这个表格里能清楚地看到，gpt-oss-120b的性能已经非常接近甚至超过了o4-mini，而gpt-oss-20b在考虑到其极高的计算效率后，这个成绩单可以说是相当耀眼了。

#### Transformers库的“核弹级”更新

OpenAI开源了这么厉害的模型，Hugging Face作为最重要的承载平台，自然不能掉链子。他们对自家的Transformers库进行了一次大刀阔斧的升级。这些升级不仅让GPT-OSS的潜力得以完全释放，还顺便把这些好用的新技术变成了通用工具，造福了整个AI社区。

就像Hugging Face在博客里说的那样：“为了通过transformers实现gpt-oss的发布，我们对库进行了相当大的升级。这些更新使得加载、运行和微调模型变得非常高效。......所有升级，以及它们如何成为transformers工具包的一部分，以便其他模型（当前和未来的）能够从中受益。”

我们知道，在深度学习里，内核（Kernel）是跑在GPU上的小程序，专门干矩阵乘法、激活函数这些脏活累活。以前，这些内核散落在各种不同的库里，要把它们都整合到Transformers里，会造成“依赖膨胀”和“编译地狱”，开发者用起来非常痛苦，因为这些内核不仅仅是Python代码，它们由低级的cuda代码组成，通过C++粘合在一起，并通过Python层暴露。这意味着它们必须在目标系统上编译，而这又需要每个内核库所需的任何构建系统。

Hugging Face搞了个“零构建内核”（Zero-build Kernels）功能，允许直接从模型中心（Hub）下载已经预编译好的二进制内核文件。你只需要告诉它你想用哪个内核，`kernels`包就会自动帮你找到和你系统兼容的版本，下载下来就能用，整个过程就像逛应用商店一样简单。

比如Liger RMSNorm、Megablocks MoE内核、支持注意力汇的新版Flash Attention 3，还有我们后面会详细讲的MXFP4 triton内核。开发者只需要在加载模型的时候，加上一个`use_kernels=True`的参数，就能享受到这一切便利。

    from transformers import AutoTokenizer, AutoModelForCausalLMimport logginglogging.basicConfig(level=logging.INFO)model_id = "openai/gpt-oss-20b"tokenizer = AutoTokenizer.from_pretrained(model_id)model = AutoModelForCausalLM.from_pretrained(    model_id,    dtype="auto",    device_map="auto",    use_kernels=True,)

跑起来之后，你会看到类似这样的日志，告诉你它正在从社区仓库里拉取高效的内核来加速计算，用户体验极佳。

    INFO:root:Using layer `LigerRMSNorm` from repo `kernels-community/liger_kernels`INFO:root:Using layer `MegaBlocksMoeMLP` from repo `kernels-community/megablocks`

根据Hugging Face的测试，这些内核在处理大批量数据时性能提升最明显。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqHQQgszYJFibgeWMAkkcp93NH1aU9CfibQtek8CUcgnr7MjQm6a3Kj3hQ/640?wx_fmt=png&from=appmsg)

大语言模型最大的问题之一就是太吃内存了。量化技术就是通过降低权重数据的精度来减小模型体积。比如从32位浮点（FP32）降到16位（BF16），模型大小直接减半。但传统的4位整数量化（INT4）在保持模型性能上一直是个难题，尤其是对小一点的模型，精度损失比较大。

而革命性的MXFP4（Microscaling FP4）则是一种全新的4位浮点格式，由开放计算项目（OCP）在2024年初推出，背后有AMD、NVIDIA、微软、Meta和OpenAI这些巨头站台。它的核心思想是“微缩放”：它不单独处理每个数值，而是把数据分成32个元素一小块，然后给每一块分配一个共享的8位指数缩放因子。每个值本身只用4位（1个符号位、2个指数位、1个尾数位）来存储。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqnXe0Hyqprmoy71uBMGBfoLug9ibNRczcchNK4FcKOFVvqzEBodpqchQ/640?wx_fmt=png&from=appmsg)

这种结构，使得MXFP4既能用极少的位数表示非常宽的动态范围，又能保持相当不错的精度，完美契合了现代AI模型权重分布的特点。Transformers库现在已经原生支持MXFP4，并且利用了优化的Triton内核来加速。更棒的是，这个功能是自动的，只要你的模型配置里包含了`'quant_method': 'mxfp4'`，并且你的硬件（计算能力 Compute Capability >=7.5的NVIDIA GPU）和软件环境（accelerate、kernels和triton>=3.4）支持，Transformers就会自动走MXFP4的路径。如果不支持，它也会优雅地回退到高精度模式（比如bfloat16）。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqwlAwSCxFvdx1IcsMqoRV2grceZjoicehHcCyiblyr1zJb6RibJeXZ7Wibg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqTTr3QhCBGQvqQO4t8yG7BnCgshtoV0BGbrcFOy6sGQ4NgQdtoGyIRg/640?wx_fmt=png&from=appmsg)

_NVIDIA_ _GPU_ _Compute Capability 表_

MXFP4带来的好处是实实在在的：激活之后，GPT-OSS 20B模型只需要大约16GB的显存，而GPT-OSS 120B也只需要大约80GB，这意味着在单张高端消费级或工作站级GPU上运行百亿甚至千亿模型成为了可能。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqn6sXBWkPcDGXyS8k59iaLDKhYibQSBP8qopGbA1NCBeckE8iaH8bjP5ew/640?wx_fmt=png&from=appmsg)

Hugging Face的基准测试甚至显示，在某些情况下，MXFP4内核的性能比前面提到的那些自定义MoE内核还要好。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqyIyaIGPpKRkZA6tJUI3jfQ3rflh8Sr69lJ3dRGU7vVp7x6kwxLR3JQ/640?wx_fmt=png&from=appmsg)

#### 玩转“分布式”，让模型在多张卡上起舞

当模型大到一张GPU也装不下的时候，就得上并行计算了。Transformers这次也带来了非常简单易用的并行方案。

首先是张量并行（Tensor Parallelism, TP）。这是一种在模型层内部进行水平切分的技术。想象一下，一个巨大的矩阵乘法，可以把它切成几块，分给不同的GPU去同时计算，最后再把结果汇总起来。这和把模型的前几层放一张卡、后几层放另一张卡的流水线并行不同，张量并行能让所有GPU同时保持忙碌。在Transformers里，开启张量并行简单到令人发指，只需要在加载模型时加一个参数`tp_plan="auto"`。

    # 运行方式：torchrun --nproc-per-node 4 tp_gpt_oss.py

对于GPT-OSS这样的MoE模型，还有一种更高效的并行方式，叫做专家并行（Expert Parallelism, EP）。既然MoE模型的专家是各自独立的，那我们完全可以把不同的专家放到不同的GPU上。当一个令牌需要某个专家处理时，我们只需要把它的数据传给对应的GPU就行了。这种方式的通信开销比张量并行更小。

在Transformers里启用专家并行同样简单，只需要在加载模型时传入一个分布式配置对象。

    # 运行方式：torchrun --nproc-per-node 4 ep_gpt_oss.py

最妙的是，当你启用专家并行时，张量并行也会被自动激活，让你同时享受到两种并行策略的好处，简直是双倍的快乐。

#### 榨干最后一滴性能的“黑科技”

除了上面这些大动作，Transformers还在很多细节上做了优化，进一步提升了效率。

比如，针对滑动窗口注意力模型的动态KV缓存。很多新模型为了节省内存和计算量，都用了滑动窗口注意力，也就是说在做计算时，每个位置只看得到它前面固定长度（比如4096个）的令牌。但以前的KV缓存实现不管三七二十一，还是会随着序列长度无限增长，造成了浪费。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqEibIEAne8ph9jVK3Dn5mVjYIUiaqCYWiaMMwT71fexj981M2icqmjYyRpg/640?wx_fmt=png&from=appmsg)

现在，Transformers引入了配置感知的动态缓存，如果它发现模型用了滑动窗口，那么KV缓存的大小增长到窗口大小后就会自动停止。对于像GPT-OSS这样混合了滑动和全局注意力的模型，这能把总的KV缓存内存直接砍掉一半。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqbmibHSGlmK6jxtbHrJNODIHgxw6cYVOYXaqgRdxwPp8N4EiaW9r2ic5dw/640?wx_fmt=png&from=appmsg)

在传统的静态批处理中，我们一次性给模型一批句子去生成，必须等这批里最长的那个句子生成完了，才能开始下一批，这导致GPU在很多时候都在“摸鱼”。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqHHic4F7Bvjr1icr89WlF2QFTNcGyCAPbHNxnCQ9vW05wx1j0XvU7PvsA/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqC6dASicUXVDTF226GcUqoNnp0p8HhITK8XN7ORAib1ayV2Fh3vjvfK7g/640?wx_fmt=png&from=appmsg)

而新增的连续批处理（Continuous Batching）则聪明得多，它会动态地调度请求，一旦批次里有某个生成任务完成了，就立刻把新的请求补进去，让GPU始终保持高负载运转。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqM7PDhuKCYyFRLsRTPC6LQ5Dv5iciccGonic82Yk6aicv6biazwiamHDiajkrA/640?wx_fmt=png&from=appmsg)

这对于评估和实验场景来说，能极大地提升吞吐量。这不是为生产级模型服务设计的——像vLLM和SGLang这样的框架在这方面很出色——但对于评估和实验非常有用。

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqezmzQ08rgiauUkhw2pd8BvjibaPibRv0dcAHW3mLgibqnUpPKKY8Q4upkA/640?wx_fmt=png&from=appmsg)

还有一个看不见但很重要的优化：更快地加载大型模型。以前加载模型时，PyTorch需要为模型的每一层去向GPU申请一次内存，对于有几千层的大模型来说，这个过程非常慢。

PyTorch分配器可以一次性保留一大块，然后快速从中分配切片。问题是分配器只有在获得一些内存后才会变快。这就好比，如果不先"stock the pantry"，仍然会多次缓慢地去"market"。

现在，transformers在开始复制模型权重之前"pre-stock the pantry"。这个功能是默认开启的，你不需要做任何代码改动就能享受到。

OpenAI的GPT-OSS开源，促使Hugging Face用一系列扎实而巧妙的transformers工程升级，为所有开发者铺平了通往高效大模型应用的道路。

参考资料：

https://openai.com/index/introducing-gpt-oss

https://huggingface.co/blog/faster-transformers

https://arxiv.org/pdf/2507.17417

  

END

  

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxYCicm2VVyaF7f0CvUv9ceqQO2mP1t8qxia78xmkR7VqeZ4mo6hLYxfb8BGKIkGYesQVCKPEvhCnuw/640?wx_fmt=jpeg&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)