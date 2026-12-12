---
eid: 07b975069f5f
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKrDCMqbMPnibSSiaGH4315eBDR1t2picmKxG0txDzF5NQicsrbHzySkAy9zIIRC6xAsA9cC81icJjDicCQ/0?wx_fmt=jpeg)

扩散大语言模型：语言人工智能的下一个重大飞跃？
=======================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKrDCMqbMPnibSSiaGH4315eBHS58QcnmmugXQTN7cD2DicWM1iaKh9KPhmOu79H7m2FqAJaWZHghzZEQ/640?wx_fmt=png&from=appmsg)

作为一名 ML 爱好者，我一直在关注该领域的酷炫进步。最近，我偶然发现了一家名为 Inception Labs 的公司的一些非常有趣的东西。他们推出了一种新型大型语言模型 (LLM)，它使用一种称为扩散的技术构建而成，而不是通常的方法。这尤其令人兴奋，因为研究人员一直在探索文本生成的扩散，作为克服当前 LLM 某些限制的潜在方法。这可能是一件大事，我想为您分解一下。

一段时间以来，我们所见过的大多数强大的语言模型，比如那些来自大公司的模型，都是基于一种称为自回归生成的模型。可以把它想象成从左到右逐字逐句地写一个句子。该模型根据之前的所有单词预测下一个单词。虽然这种方法给了我们惊人的结果，但它有一个内在的局限性：速度很慢。以这种方式生成文本是连续的——每个单词都依赖于前一个单词。随着模型变得越来越大，并试图进行更深入的推理，这个过程变得越来越慢，成本也越来越高。此外，自回归模型有时会产生重复或多样性较低的文本。

但如果有另一种方法呢？这就是扩散模型的作用所在。您可能听说过扩散模型为最酷的图像和视频生成器提供动力，例如 Sora、Midjourney 和 Riffusion。这些模型以“由粗到细”的方式工作。想象一下，从充满噪音的画布开始，然后一步一步地对其进行细化，直到出现清晰的图像。图像的扩散模型做了类似的事情，从随机噪声开始，逐渐将其“去噪”为连贯的图像。这个过程可以产生更多样化、结构更好的输出。

Inception Labs 采用了这种扩散思想并将其应用于语言模型！他们将他们的新模型称为扩散语言模型 (dLLM)，这些模型的第一个系列名为 Mercury。值得注意的是，许多人正在探索将扩散应用于文本的研究领域。文本由离散单元（标记）组成，与图像中的连续像素不同，因此研究人员正在寻找巧妙的方法来应用扩散。

那么，使用扩散生成文本是如何工作的呢？dLLM 不是一次预测一个标记，而是以更并行、更精细的方式生成文本。人们正在探索不同的技术。一种方法是将文本映射到连续的潜在空间中。想象一下将单词转换成一种数字代码，然后在这个代码空间中应用扩散过程，然后再将其转换回单词。另一种方法涉及标记损坏，从文本开始，逐渐用“噪声标记”替换单词，然后训练模型来逆转这个过程——将损坏的文本“去噪”回原始文本。

在 Mercury 的案例中，他们说他们的 dLLM 从嘈杂的文本之类的东西开始，然后迭代地改进它，通过几个步骤使其更清晰、更有意义。由于 dLLM 不必逐字逐句地生成文本，因此它们可以更广泛地思考所写内容的整体结构和含义。这也使它们能够更有效地纠正错误并避免那些奇怪的 AI“幻觉”。扩散模型本质上可以通过多个步骤优化输出，从而使生成的文本具有更好的推理能力和连贯性。

这些 dLLM（尤其是 Mercury）的最大优势是速度。Inception Labs 声称 Mercury 模型的速度比最快的传统 LLM 快 10 倍！他们报告称，在标准硬件上，其速度超过每秒 1000 个 token。这种速度以前只有使用专门的昂贵计算机芯片才能实现。虽然扩散模型有时因推理速度比自回归模型慢而受到批评，但 Mercury 似乎在这一领域取得了重大进展。研究表明，扩散在数据到文本生成和可控文本创建等特定领域非常有效。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKrDCMqbMPnibSSiaGH4315eB1fJPKJKUiaQNvvhT8OYDNibhwJFibxF3h92831escuvlldicJXkI2AhFOw/640?wx_fmt=png&from=appmsg)

他们的第一个公开可用的 dLLM 是 Mercury Coder，顾名思义，它是为编写代码而设计的。他们说 Mercury Coder 不仅可以生成高质量的代码，而且在编码基准测试中的表现也优于许多当前注重速度的模型，在某些情况下，在质量方面甚至可以与更大的模型相媲美，同时速度要快得多。有趣的是，在 Copilot Arena 等平台上的正面比较中，开发人员表现出对 Mercury Coder 生成的代码的偏好。

为了给你一些专家的观点，甚至著名的人工智能研究员 Andrej Karpathy 也在推特上谈到了这项创新，称它“作为第一个基于扩散的大型 LLM，很有趣”。他指出，大多数 LLM 在其核心方法（自回归）上都是“克隆”，而扩散从根本上是不同的，可能会导致这些模型中出现“新的、独特的心理学，或新的优势和劣势”。他鼓励人们尝试一下，我同意！这种方法上的差异可能是解锁新功能和解决当前 LLM 的一些限制的关键。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKrDCMqbMPnibSSiaGH4315eBIBOa9YGWYcUS5zoicUzy6kMyuWOxIotFGWDtRqstf0dVICicOhXR0jrw/640?wx_fmt=png&from=appmsg)

现在，如果您想知道这些 dLLM 是如何构建的，以下是我作为一名学习 ML 的人的想法：

*   它们的核心可能使用 Transformer 架构，类似于大多数现代 LLM，因为 Transformer 非常擅长理解数据中的关系。
    
*   它们不是按顺序预测单个标记，而是可能同时预测和细化标记块，甚至可能是并行的。
    
*   训练过程可能涉及对这些块进行去噪之类的操作。就像在图像扩散中，您训练模型以消除图像中的噪声一样，在这里，模型可能会被训练以从文本表示中去除“噪声”以得到连贯的输出。这可能涉及标记损坏或在潜在空间中工作等技术。
    
*   棘手的部分是弄清楚如何将“噪声”应用于离散单元的标记。这并不像添加高斯噪声那么简单，但研究人员可能已经找到了表示和操纵标记的巧妙方法，以实现文本的类似扩散的过程。可能涉及将 token 映射到连续空间等方法。
    
      
    

Inception Labs 认为，像 Mercury 这样的 dLLM 可以开启新一波 AI 功能。它们的速度和效率使其成为构建更高级 AI 代理的理想选择，可以实现更快、更复杂的推理，并提供对文本生成的更大控制。他们甚至认为 dLLM 可能更适合在资源有限的设备（如手机和笔记本电脑）上运行 AI 应用程序。此外，扩散模型还具有提高文本生成多样性和可控性的潜力。

挑战和下一步

虽然文本的扩散模型前景广阔，但它仍然是一个不断发展的领域。一些挑战仍然存在。一个关键挑战是推理速度，尽管 Mercury 似乎正在迎头应对这一挑战。另一个挑战是确保更长、更开放的文本生成任务的连贯性。研究人员正在积极应对这些挑战，探索使扩散模型更快、更稳健的技术，以适应所有类型的文本生成。未来的方向包括改进采样方法、探索多模态应用（如结合文本和图像），以及可能创建结合扩散和自回归方法优势的混合模型。

这绝对是语言模型领域令人兴奋的发展。它脱离了标准的自回归方法，可以为更快、更高效、更强大的人工智能铺平道路。扩散模型提供了一种完全不同的文本生成方式，这可能会带来令人兴奋的新可能性。如果你想看看 Mercury Coder 的实际应用，你甚至可以亲自在他们的游乐场尝试一下。我知道我会的！

关于文本扩散模型的关键要点：

*   提供一种非自回归的文本生成方法，可能克服传统 LLM 的局限性。
    
*   在提高生成文本的多样性、连贯性和可控性方面显示出希望。
    
*   推理速度一直是一个挑战，但像 Mercury 这样的模型正在取得重大进展。
    
*   活跃的研究领域，不断发展，并有可能在文本和多模态人工智能方面取得未来突破。
    

  

参考文献：

*   **Inception Labs — Mercury dLLMs:**
    

 https://www.inceptionlabs.ai/news — Learn more about Mercury and Inception Labs’ approach to diffusion language models.

*   **Mercury Coder Playground:**
    
     https://chat.inceptionlabs.ai/ — Try out Mercury Coder and experience diffusion-based code generation firsthand.
    
*   https://www.youtube.com/watch?v=0B9EMddwlOQ
    
*   **Survey on Diffusion Models in Text Generation:**
    
     “Diffusion models in text generation: a survey” — https://pmc.ncbi.nlm.nih.gov/articles/PMC10909201/ — A comprehensive academic survey providing a detailed overview of the field.
    
*   **Research Paper: Bridging the Gap Between Training and Inference:**
    
     “Can Diffusion Model Achieve Better Performance in Text Generation? Bridging the Gap between Training and Inference” — https://arxives.org/abs/2305.04465 — Explores techniques to improve the performance and speed of diffusion models for text.
    
*   **Apple Research on Latent Language Diffusion Model:**
    
     “Enhancing Paragraph Generation with a Latent Language Diffusion Model” — https://machinelearning.apple.com/research/latent-language-diffusion-model — Details Apple’s PLANNER model and its approach to paragraph generation using diffusion.
    
*   **Medium Article: Diffusion Language Models (DLMs): A New Frontier in Text Generation:**
    
     https://charanhu.medium.com/diffusion-language-models-dlms-a-new-frontier-in-text-generation-8fdafac17568 — A conceptual overview of diffusion language models.
    
*   **Minimal Text Diffusion GitHub Repository:**
    
     https://github.com/madaan/minimal-text-diffusion — Open-source code for a minimal implementation of diffusion models for text generation.
    
*   **Research Paper: DiffuD2T for Data-to-Text Generation:**
    
     “DiffuD2T: Empowering Data-to-Text Generation with Diffusion” — https://www.mdpi.com/2079-9292/12/9/2136 — Focuses on using diffusion models for improved data-to-text generation.
    
*   **Research Paper: AR-Diffusion for Text Generation:**
    
     “AR-Diffusion: Auto-Regressive Diffusion Model for Text Generation” — https://arxives.org/abs/2305.09515 — Introduces an auto-regressive approach to diffusion for text.