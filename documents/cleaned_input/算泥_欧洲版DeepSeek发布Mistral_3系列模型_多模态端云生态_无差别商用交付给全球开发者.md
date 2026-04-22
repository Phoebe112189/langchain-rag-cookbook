---
eid: fe0ab1d9a2c0
is_stale: false
matched_chains:
- core:NVIDIA
- core:H100
- core:H200
- core:B200
- core:GB200
- core:A100
- packaging:ASE
priority: 8
research_type: T2
source_account: 算泥
strategic_alert: false
triage_date: '2026-02-01 19:48:03'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoyqotr2WcibxFVEIiaS7h1kH8WOAFNID0EnVUdia2GtFg0nRrbibtaK9FMcGiauAkfnqTvBhAzR8UO4RdA/0?wx_fmt=jpeg)

欧洲版DeepSeek发布Mistral 3系列模型，多模态端云生态，无差别商用交付给全球开发者
================================================

原创 suani suani [算泥](javascript:void\(0\);)

在小说阅读器中沉浸阅读

算泥社区是集 “AI 大模型开发服务 + 算法 + 算力” 于一体的开源生态社区，欢迎关注！

  

刚刚，欧洲最强AI公司，Mistral AI正式发布全系开源模型Mistral 3。

从675B参数的云端巨舰到3B参数的边缘灵巧模型，彻底打通了从数据中心到终端设备的智能链路。

这是Mistral AI对计算效率与模型可用性的深度重构，通过Apache 2.0协议将顶尖AI能力无差别地交付给全球开发者。

将开源智能在性能与商业落地两个维度上再往前推进一步。

### 稀疏混合专家架构与端侧推理

Mistral Large 3作为家族中的旗舰拥有6750亿的总参数量。

Mistral AI采用了先进的稀疏混合专家（Sparse Mixture-of-Experts，MoE）架构。

在处理每一个Token时，仅激活410亿参数。

为了训练这头庞然大物，Mistral AI动用了3000张NVIDIA H200 GPU。

Mistral团队从零开始构建训练流程，充分利用了H200的带宽优势，确保了训练过程的高效与稳定。

这种前沿规模（Frontier-Scale）的训练投入换来了立竿见影的效果。

在权威的LMArena众包竞技场中，Mistral Large 3在开源非推理模型类别中斩获第二名，在所有开源模型中位列第六。

值得注意的是，这一成绩是在未使用额外的思维链（Chain of Thought）或强化学习策略的情况下取得的。

经过后训练（Post-training）的Instruct版本，在通用指令处理能力上已经实现了与开源顶级指令微调模型的相当的性能。

Mistral Large 3仰望星空，Ministral 3系列则脚踏实地。

这一系列模型包含3B、8B和14B三种参数规格，每种规格包含基础base，指令Instruct和推理Reasoning三种类型，专为边缘计算、本地设备和低延迟场景量身打造。

小模型不仅仅是参数的缩减，更是对性价比的重新定义。

Mistral官方数据显示，Ministral模型代表了当前同类产品中的最佳性价比（Best Performance-to-Cost Ratio）。

在实际应用中，生成Token的数量和模型大小同样关键。Ministral Instruct模型在达到同等性能水平时，往往能比竞争对手产生少一个数量级的Token。

这直接转化为更低的延迟和更少的算力消耗，让实时交互成为可能。

智能不分大小，Ministral 3全系标配了多模态能力。

无论是通过摄像头捕捉图像，还是理解复杂的文本指令，这些运行在笔记本电脑甚至平板上的模型都能游刃有余。

多语言支持更是达到了40种以上，打破了语言的藩篱，让全球不同地区的用户都能以母语与AI进行流畅交互。

对于那些对准确性要求极高、但对实时性要求不那么苛刻的场景，Reasoning变体允许模型花费更多时间进行深度思考（Think longer）。

以Ministral 3 14B的推理变体为例，在AIME '25数学竞赛基准测试中，它达到了85%的准确率。

这是一个令人咋舌的成绩，通常只有千亿参数级别的庞大模型才能触及这一高度。

Mistral通过精巧的算法设计，证明了小模型完全可以在逻辑推理等高难度任务上挑战巨头，为端侧智能应用打开了无限想象空间。

### 软硬一体化生态降低企业落地门槛

Mistral 3与NVIDIA、vLLM和Red Hat等业界巨头的紧密合作。深入到底层代码和硬件架构联合优化。

针对NVIDIA最新的Blackwell架构，如GB200 NVL72，Mistral与NVIDIA合作发布了NVFP4格式的Checkpoint。

这是一种利用llm-compressor构建的极致量化格式。

它在大幅降低模型显存占用的同时，几乎不损失模型精度。

这种优化后的Checkpoint使得Mistral Large 3这样庞大的模型，能够高效地运行在单节点8×H100或8×A100系统上。

对于企业用户而言，这意味着极大的成本节约。使用H100和A100的企业数据中心，无需为了部署新模型而大规模更换硬件，即可享受到Mistral 3带来的性能飞跃。

NVIDIA工程师还为Mistral 3系列量身定制了TensorRT-LLM和SGLang的高效推理支持，集成了最新的Attention和MoE内核，确保了从云端服务器到边缘设备（如Jetson和RTX PC）的一致性高性能体验。

软件层面的支持同样迅速。

通过与vLLM社区的紧密合作，Mistral 3发布当天即获得了vLLM框架的原生支持。

开发者无需等待适配，直接就能使用这一最流行的开源推理引擎运行新模型。

Red Hat的加入，在OpenShift AI等平台上，Mistral 3的部署变得像安装一个普通应用一样简单快捷。

### Apache协议，真正开源的商业自由

在开源AI领域，开放权重（Open Weights）与真正开源（Open Source）的界限有时并不清晰。

Mistral AI此次选择了坚定地站在最开放的一侧，Mistral 3全系模型均采用Apache 2.0许可证。这是一个在软件行业被广泛认可、极为宽松的开源协议。

Apache 2.0意味着真正的商业可用。企业可以免费将Mistral 3集成到自己的商业产品中，无需支付版税，也无需担心法律风险。

开发者拥有对模型的完全控制权，可以自由地进行微调、蒸馏、修改架构，甚至将修改后的版本作为闭源产品发布。

这种无限制的授权模式是对开源精神的最纯粹致敬。没有月活用户数的限制，没有复杂的附加条款，Mistral AI将创新的火种毫无保留地交到了社区手中。

这种开放策略将极大地激发全球开发者的创造力，围绕Mistral 3涌现出更多垂直领域的应用和优化版本。

为了让模型触手可及，Mistral 3实现了泛在化部署。

除了自家的Mistral AI Studio平台，模型还登陆了Amazon Bedrock、Azure Foundry、IBM WatsonX等主流云服务平台。

在Hugging Face上，开发者可以轻松下载Large 3和Ministral的权重。OpenRouter、Fireworks、Together AI等推理平台也第一时间上线了相关服务。

微调工具的支持同样丰富。

Unsloth AI和Modal等工具已经完成了适配，让开发者能够以极低的成本对模型进行个性化定制。

这种全方位的生态覆盖，确保了无论你是习惯使用API的开发者，还是喜欢本地部署的极客，都能找到最适合自己的使用方式。

Mistral 3像一份邀请函。它邀请全世界的开发者、研究人员和企业，走出闭源模型的围墙，拥抱一个透明、可控、高效的AI未来。

从3B的边缘灵动到675B的云端深邃，从通用的对话能力到专业的逻辑推理，从英、法语的流利对答到40多种语言的全球通识，Mistral 3让开放的，分布式的AI触手可及。

参考资料：

https://mistral.ai/news/mistral-3

https://huggingface.co/collections/mistralai/mistral-large-3

https://huggingface.co/collections/mistralai/ministral-3

  

END

‍‍

[![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)

![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)