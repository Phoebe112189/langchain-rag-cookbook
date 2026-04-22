---
eid: 8b64086bba85
is_stale: false
matched_chains:
- core:NVIDIA
- core:CUDA
- core:B200
- core:HGX
- storage:HBM
- storage:HBM3
- storage:HBM3E
- M7:NVIDIA
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:17'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLarshs7zWib6JXU8qCCEqs7R6ACrOHgxEy2GuS71Akr4ia4C3wJOb61GUAUlG0pZTUWDRlCGQFqrMA/0?wx_fmt=jpeg)

AMD试图通过性能提升的ROCm 7软件赶超CUDA —— 承诺推理性能比上一代提高 3.5 倍，训练性能提高 3 倍
===========================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLarshs7zWib6JXU8qCCEqs790Ho7xoPDicRj9et69HlfhYyuCBqbuFcocGz3xs8ict6Yl9icjg9fxeicA/640?wx_fmt=jpeg&from=appmsg)

AMD 今年春季推出 MI355X，缩小了与 Nvidia Blackwell 加速器的性能差距。现在，AMD 只需克服 Nvidia 的 CUDA 软件优势，让开发者更容易获得这种性能。 

AMD 本周发布的 ROCm 7.0 软件平台正是朝着这个方向迈出的一步，该平台有望在推理和训练性能方面实现重大改进，这不仅有利于其最新芯片，也有利于其老款 MI300 系列芯片。所谓的CUDA 护城河可能会越来越窄。

如果您不熟悉，ROCm 是一套软件库和开发工具，包括 HIP 框架，它为开发人员提供了一个低级编程接口，用于在 GPU 上运行高性能计算 (HPC) 和 AI 工作负载。该软件堆栈在很多方面都让人联想到 CUDA 运行时，但它适用于 AMD GPU，而不是 Nvidia。

自 2023 年推出首款真正针对 AI 优化的图形加速器 MI300X 以来，AMD 扩展了对新数据类型的支持，提高了与流行运行时和框架的兼容性，并通过其 ROCm 运行时引入了针对硬件的优化。

ROCm 7 可以说是 AMD 迄今为止最大的更新。AMD 表示，与 ROCm 6 相比，客户可以预期 MI300X 的推理性能将提升约 3.5 倍。同时，该公司表示，它已成功将模型训练中的有效浮点性能提升了 3 倍。

AMD 声称，这些软件增强功能相结合，使其最新、最强大的 GPU MI355X 在 SGLang 中运行 DeepSeek R1 时，推理工作负载比 Nvidia 的 B200 提高了 1.3 倍。与往常一样，您应该对所有供应商的性能声明持保留态度。

虽然 MI350X 和 MI355X在浮点性能方面与B200大致相当，实现了 9.2 和 10 petaFLOPS 的密集 FP4，而 Nvidia 为 9 petaFLOP，但 AMD 部件拥有 108 GB 以上的 HBM3e。

AMD MI355X 的主要竞争对手实际上是 Nvidia 的 B300，它配备288 GB 的 HBM3e 并管理 14 petaFLOPS 的密集 FP4 性能，从理论上讲，这可以使它在推理工作负载方面占据优势。

说到 FP4 支持，MI350 系列是 AMD 第一代为 OCP 微尺度数据类型提供硬件加速的 GPU，我们在上个月OpenAI 的gpt-oss发布时对此进行了更详细的介绍。

这些较小的格式对推理和训练性能具有重大影响，可提高吞吐量并将内存需求降低 2 到 4 倍。ROCm 7.0.0 扩展了对这些低精度数据类型的更广泛支持，AMD 表示其 Quark 量化框架现已准备好投入生产。

与为该卡提供 FP8 支持相比，这是一个很大的进步，因为FP8 支持比 MI300 的发布晚了将近一年。

除了数据类型之外，ROCm 7.0.0 还引入了 AMD 的 AI Tensor Engine（简称 AITER），它具有专门的运算符，可实现最高的 GenAI 性能。

AMD 表示，在推理方面，AITER 可以将 MLA 解码操作速度提升 17 倍，将 MHA 预填充操作速度提升 14 倍。当应用于 DeepSeek R1 等模型时，GPU 开发者表示 AITER 可以将吞吐量提升 2 倍以上。

更重要的是，AITER 和 MXFP4 数据类型已经合并到 vLLM 和 SGLang 等流行的推理服务引擎中。AMD 告诉我们，启用该功能非常简单，只需安装依赖项并设置适当的环境变量即可。

其他改进包括支持最新的 Ubuntu 24.04.3 LTS 版本以及 Rocky Linux 9 和 KVM 直通，适用于那些想要为虚拟机添加 GPU 加速的用户。

ROCm 7 还增加了对 PyTorch 2.7 和 2.9、TensorFlow 2.19.1 和 JAX 0.6 的原生支持。

最后，对于那些在生产中部署大量 Instinct 加速器的用户，AMD 推出了一对新的仪表盘，旨在简化大型 GPU 集群的管理。AMD 的资源管理器提供了有关集群性能和利用率的详细遥测数据，以及访问控制和设置项目配额的功能，这样就不会让一个团队独占所有计算资源。

除了资源管理器之外，AMD 还推出了 AI Workbench，旨在简化流行基础模型的训练或微调过程。

ROCm 7.0 可从 AMD 的支持网站下载，也可在 Docker Hub 上以预先烘焙的容器映像形式下载。

theregister.com