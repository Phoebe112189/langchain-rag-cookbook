
FLUX.1 工具介绍
===========


今天，我们很高兴发布FLUX.1 Tools，这是一套模型，旨在为我们的基础文本转图像模型 FLUX.1 添加控制和可操纵性，从而实现对真实图像和生成图像的修改和重新创建。在发布时，FLUX.1 Tools包含四个不同的功能，它们将作为 FLUX.1 \[dev\] 模型系列中的开放访问模型以及 FLUX.1 \[pro\] 的补充 BFL API 提供：

*   FLUX.1 填充：最先进的修复和修复模型，可以根据文本描述和二进制掩码编辑和扩展真实图像和生成的图像。

*   FLUX.1 深度：根据从输入图像和文本提示中提取的深度图训练模型，以实现结构引导。

*   FLUX.1 Canny：经过训练的模型，可根据从输入图像和文本提示中提取的 Canny 边缘实现结构引导。

*   FLUX.1 Redux：允许混合和重新创建输入图像和文本提示的适配器。


此版本强化了我们的双重承诺：为研究社区提供尖端的开放权重模型，同时通过我们的 API 提供一流的功能。我们将 BFL API 中的每个工具作为FLUX.1 \[pro\]变体发布，并将推理代码和权重作为指导提炼的开放访问FLUX.1 \[dev\] 变体提供。此外，我们很高兴我们发布的模型将通过我们的合作伙伴fal.ai、Replicate、Together.ai、Freepik和krea.ai提供。

以下部分包含有关新模型的详细信息、其性能分析以及如何访问它们。我们很高兴看到我们的新工具将如何补充充满活力的 Flux 生态系统。

**使用 FLUX.1 填充进行修复和修复**
-----------------------

FLUX.1 Fill 引入了高级修复功能，超越了现有工具（如 Ideogram 2.0）和流行的开源变体（如 AlimamaCreative 的FLUX-Controlnet-Inpainting）。它允许无缝编辑，与现有图像自然融合。


此外，FLUX.1 Fill 支持外部绘画，使用户能够将图像扩展到其原始边界之外。


我们进行了基准测试，可在此处公开获取。结果表明，Flux.1 Fill \[pro\] 的表现优于所有其他竞争方法，使其成为迄今为止最先进的修复模型。其次是 Flux.1 Fill \[dev\]，其表现优于专有解决方案，同时推理效率更高。


Flux.1 Fill \[dev\] 在 Flux Dev 许可下可用，

*   Hugging Face 上提供的完整模型权重：https://huggingface.co/black-forest-labs/FLUX.1-Fill-dev

*   推理代码可在GitHub上获取：https://github.com/black-forest-labs/flux


Flux.1 Fill \[pro\]可在\[BFL API \]中使用：https://docs.bfl.ml


**使用 FLUX.1 Canny/Depth 进行结构调节**
--------------------------------

结构调节使用 Canny 边缘或深度检测来在图像转换过程中保持精确控制。通过边缘或深度图保留原始图像的结构，用户可以进行文本引导编辑，同时保持核心构图完整。这对于重新纹理图像特别有效。


在我们的评估中（基准测试请见此处），FLUX.1 Depth 的表现优于Midjourney ReTexture等专有模型。具体来说，FLUX.1 Depth \[pro\]提供了更高的输出多样性，而FLUX.1 Depth的 Dev 版本在深度感知任务中提供了更一致的结果。对于精明边缘模型（基准测试请见此处），  FLUX.1 Canny \[pro\]是同类中最好的，其次是FLUX.1 Canny \[dev\]。


FLUX.1 Canny / Depth 有两个版本：可实现最佳性能的完整模型，以及基于 FLUX.1 \[dev\] 的 LoRA 版本，可更轻松地进行开发。

Flux Depth / Canny \[dev\] 可在 Flux Dev 许可下使用

*   Hugging Face 上提供的完整模型权重：


*   \[ Depth \] https://huggingface.co/black-forest-labs/FLUX.1-Depth-dev

*   \[ Canny \] https://huggingface.co/black-forest-labs/FLUX.1-Canny-dev


*   Hugging Face 上可用的 LoRA 权重：


*   \[ Depth \] https://huggingface.co/black-forest-labs/FLUX.1-Depth-dev-lora

*   \[ Canny \] https://huggingface.co/black-forest-labs/FLUX.1-Canny-dev-lora


*   推理代码可在GitHub上获取：https://github.com/black-forest-labs/flux


Flux.1 Depth / Canny \[pro\] 在 BFL API 中可用 ：https://docs.bfl.ml


**使用FLUX.1 Redux进行图像变化和重新设计**
-----------------------------

FLUX.1 Redux 是所有 FLUX.1 基础模型的适配器，用于生成图像变化。给定一个输入图像，FLUX.1 Redux 可以重现略有变化的图像，从而可以细化给定的图像。


它自然地融入到更复杂的工作流程中，通过提示解锁图像重新设计。通过提供图像和提示，可以通过我们的 API 进行重新设计。我们最新的型号FLUX1.1 \[pro\] Ultra支持此功能，允许将输入图像和文本提示结合起来，以创建具有灵活纵横比的高质量 4 百万像素输出。


我们的基准测试表明，FLUX.1 Redux 在图像变化方面实现了最先进的性能。


Flux.1 Redux \[dev\] 在 Flux Dev 许可下可用，

*   Hugging Face 上可用的模型权重：\[ **Redux** \] https://huggingface.co/black-forest-labs/FLUX.1-Redux-dev

*   推理代码可在**GitHub上获取 ：** https://github.com/black-forest-labs/flux


支持 FLUX1.1 \[pro\] Ultra 的 Flux.1 Redux 在 BFL API 中可用 ：https://docs.bfl.ml
