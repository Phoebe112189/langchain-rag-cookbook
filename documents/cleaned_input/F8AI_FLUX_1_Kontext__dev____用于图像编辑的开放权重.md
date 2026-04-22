---
eid: b40fd0a9094e
is_stale: false
matched_chains:
- core:NVIDIA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnm9ISVe6U1ae3pqzvcqzmK8hq40FWtSyRiaWyUm41ch5XibBx8rexfU8g/0?wx_fmt=jpeg)

FLUX.1 Kontext \[dev\] - 用于图像编辑的开放权重
====================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![FLUX.1 Kontext [开发]](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnIW3ORmLTQeqKrM1T22GfhTaGIeoib7NTJquzK1lpqibzq4bA05RTzgKg/640?wx_fmt=png&from=appmsg)

迄今为止，所有功能强大的生成式图像编辑模型都只能作为专有工具使用。如今，情况发生了变化。我们发布了 FLUX.1 Kontext \[dev\]，这是FLUX.1 Kontext \[pro\]的开发者版本，它在一个 120 亿参数的模型中提供专有级别的图像编辑性能，并且可在消费级硬件上运行。

开放模型权重是技术创新的基石。FLUX.1 Kontext \[dev\]现已作为开放权重模型在 FLUX.1 非商业许可证下发布，可供研究和非商业用途免费使用。FLUX.1 Kontext \[dev\] 与现有的 FLUX.1 \[dev\] 推理代码兼容，并提供对 ComfyUI、HuggingFace Diffusers 和 TensorRT 等热门推理框架的即时支持。

模型权重可在HuggingFace上获取。我们的合作伙伴FAL、Replicate、Runware、DataCrunch、TogetherAI和ComfyUI为云端和/或本地推理提供了现成的 API 端点和代码。

该技术报告可在 arxiv 上查阅(https://arxiv.org/abs/2506.15742)。

树立开放图像编辑的新标准

FLUX.1 Kontext \[dev\] 专注于编辑任务。该模型支持迭代编辑，擅长在各种场景和环境中保留角色，并支持精确的局部和全局编辑。

![kontext dev 编辑示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnFoP22woicdpdQkxOtQqcaSRjWAPw1u3ibbnj7CF4gwTkenOXibZ3YMRnA/640?wx_fmt=png&from=appmsg)

在 Black Forest Labs，我们始终致力于为研究人员和开发者提供一流的开放工具，使其能够与现有的专有解决方案相媲美。为了验证 FLUX.1 Kontext \[dev\] 的性能，我们在多个图像编辑基准测试中进行了广泛的评估。

我们最新发布的图像编辑基准KontextBench上的人类偏好评估表明，FLUX.1 Kontext \[dev\] 在多个类别中的表现均优于现有的开放图像编辑模型（字节跳动 Bagel、HiDream-E1-Full）和封闭模型（谷歌的 Gemini-Flash Image）。由Artificial Analysis进行的独立评估也证实了这些发现。

![上下文评估](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnhic2XDDXebwC5NJoeFDZW508DI27XNPN56pNqic2xOfSicBeMZPjarDTA/640?wx_fmt=png&from=appmsg)

针对 NVIDIA Blackwell 架构进行了优化

我们与 NVIDIA 合作，专为新的NVIDIA Blackwell架构设计了优化的 TensorRT 权重，这大大提高了推理速度并降低了内存使用量，同时保持了高质量的图像编辑性能。

![Nvidia加速](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJqm6liaGQALzA4IcoxxzzNnOTayOV8O5fDGYvY5OByaW9Zw9k5Ria2VLFN0lzX9ezewUmChh8UMmqA/640?wx_fmt=png&from=appmsg)

除了原有的 FLUX.1 Kontext \[dev\] 权重外，我们还在Hugging Face 代码库中提供了 BF16、FP8 和 FP4 TensorRT 变体，让开发者能够根据自己的用例灵活地平衡速度、效率和质量。这些优化的权重确保 FLUX.1 Kontext \[dev\] 能够充分利用最新的硬件功能。

简化的商业访问：BFL 自助服务门户

我们将发布一个自助许可门户，其条款透明且商业化规范化，旨在简化我们所有开放权重模型的商业使用。这包括新颖的 FLUX.1 Kontext \[dev\]、FLUX.1 Tools \[dev\] 以及广受欢迎的文本转图像模型 FLUX.1 \[dev\]。

我们的自助服务门户提供透明的许可条款，使企业能够自信地将 FLUX.1 模型集成到其商业产品和服务中。现在只需点击几下即可购买我们开放权重模型的商业许可证，从而加快从开发到部署的进程。有关自助许可的更多信息，请访问BFL 帮助台。

许可证更新

Black Forest Labs 还更新了FLUX.1 \[dev\] 非商业许可证，具体内容如下：

1.  非商业用途。我们编辑了“非商业用途”的定义，以便更好地阐明 FLUX.1 \[dev\] 非商业许可证下非商业用途的构成。
    
2.  内容过滤器。为防止非法或侵权内容的创作和传播，FLUX.1 \[dev\] 非商业许可证要求在 FLUX.1 \[dev\] 模型中使用内容过滤器或人工审核。我们也对该许可证的赔偿条款进行了相应的调整。
    
3.  内容来源。使用 FLUX.1 \[dev\] 非商业许可下的 FLUX.1 \[dev\] 模型的用户必须遵守许可下有关内容来源的适用法律。
    
4.  限制。我们对 FLUX.1 \[dev\] 非商业许可证下 FLUX.1 \[dev\] 模型的禁止使用情况做了一些说明。
    

  

by Black Forest Labs

资源

*   模型权重：https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev
    
*   代码：https://github.com/black-forest-labs/fluxAPI 
    
*   文档：https://docs.bfl.ai/quick\_start/introduction
    
*   自助服务门户：http://bfl.ai/pricing/licensing
    
*   帮助：https://help.bfl.ai