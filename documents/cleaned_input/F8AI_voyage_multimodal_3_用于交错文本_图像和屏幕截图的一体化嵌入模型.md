---
eid: fee0e1aaa486
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKNAlUicEKAaC8CxtER7ZyjUfY9keyEONzoicYVBSEHutkakD3lDNfxxIQ/0?wx_fmt=jpeg)

voyage-multimodal-3：用于交错文本、图像和屏幕截图的一体化嵌入模型
==========================================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

TL;DR — 我们很高兴地宣布`voyage-multimodal-3`，这是多模态嵌入的最新成果，也是朝着无缝 RAG 和语义搜索迈出的一大步，用于搜索富含视觉和文本的文档。与现有的多模态嵌入模型不同，`voyage-multimodal-3`能够矢量化交错的文本 + 图像，并从 PDF、幻灯片、表格、图形等的屏幕截图中捕获关键的视觉特征，从而无需进行复杂的文档解析。`voyage-multimodal-3`在 3 个多模态检索任务（总共 20 个数据集）中进行评估时，与下一个最佳表现的多模态嵌入模型相比，检索准确率平均提高了 19.63%。

两个月前，我们发布了`voyage-3`和`voyage-3-lite`系列多语言文本嵌入模型，在各种数据集中提供一流的性能。今天，我们很高兴推出`voyage-multimodal-3`我们的第一个多模态嵌入模型，这是 RAG 和语义搜索的一大进步，可用于富含视觉和文本的知识库。

`voyage-multimodal-3`支持文本和内容丰富的图像，例如文本、图形、表格、PDF、幻灯片等的屏幕截图。生成的向量可捕获关键的文本和视觉特征，例如字体大小、文本位置、空格等。这消除了基于启发式的文档解析的需要，当布局复杂或夹杂图形和照片时，这种解析的准确性通常会受到影响。与处理单个文本或图像输入的现有多模态嵌入模型不同，`voyage-multimodal-3`它允许交错文本和图像以实现最大的灵活性。我们的示例笔记本演示了所有这些功能。

`voyage-multimodal-3`其架构与现代视觉语言转换器类似。这使得它与现有的多模态嵌入模型（包括但不限于 OpenAI CLIP large ( `clip-vit-large-patch14-336`) 和 Cohere multimodal v3 ( `embed-multimodal-v3.0`)）有显著不同。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKu0wnhbPicgL8Nd2E9rL8icaBYoicNoVyC9YUSAfU1UqPwbEBm7Grc5yaA/640?wx_fmt=png&from=appmsg)

在对 20 个多模态检索数据集和 34 个文本检索数据集进行的一系列评估中，我们发现`voyage-multimodal-3`：

1.  在表格/图形检索方面，其表现比 OpenAI CLIP large 和 Cohere multimodal v3 平均高出 41.44%（提高了 2.1 倍）和 43.37%（提高了 2.2 倍）；在文档截图检索方面，其表现比 OpenAI CLIP large 和 Cohere multimodal v3 平均高出 26.54% 和 25.84%；在文本到照片检索方面，其表现比 OpenAI CLIP large 和 Cohere multimodal v3 平均高出 6.55% 和 5.86%。
    
2.  在纯文本数据集上，其表现分别比 OpenAI v3 large 和 Cohere multimodal/English 1 v3 高出 5.13% 和 13.70%。
    

### 支持交错文本和图像

目前常用的多模态嵌入模型（如 Amazon Titan Multimodal G1、Google Vertex AI multimodal 和 Cohere multimodal v3）都是基于 OpenAI 的 CLIP，通过独立的网络处理不同模态的数据。也就是说，图像_必须_通过视觉塔进行矢量化，文本_必须_通过文本塔进行矢量化，这使得这些模型无法处理交错数据。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKJ4HibLYJ32uib8V5jvOAtdJ3odGUH2I2ouhdtFXj0oods4wbWmPiby4dg/640?wx_fmt=png&from=appmsg)

相比之下，`voyage-multimodal-3`直接在同一个 Transformer 编码器内对两种数据模态进行矢量化，确保文本和视觉特征都被视为统一表示的一部分，而不是不同的组件。这模仿了最新视觉语言模型的模型架构，仅用于矢量化而不是生成。因此，可以以保留视觉和文本信息之间的上下文关系的方式对交错的文本和图像、文档截图、具有复杂布局的 PDF、带注释的图像等进行矢量化。

### 带截图的混合模式搜索

由于一种称为“模态差距”的现象，所有 CLIP 类模型在混合模态搜索中的表现都不佳。如下图所示，最接近“我向你们致辞，第七十七届国会成员……”这一片段的向量不是其屏幕截图，而是其他文本。这导致搜索结果偏向相同模态的项目；换句话说，文本向量将更接近嵌入空间中不相关的文本，而不是相关的图像。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKRJNhY3YBavriarpyryh6eyXJT5BfgibNAjFxek13kLlPlkBFCyNWicBZQ/640?wx_fmt=png&from=appmsg)

为了定量说明这个问题，我们进行了一项涉及混合模态数据的实验。我们创建了两组内容相同的 PyTorch 文档：一组为纯文本（字符串），另一组为屏幕截图。通过将基于文本的文档子集与剩余子集的屏幕截图相结合，我们创建了一系列混合模态数据集。每个数据集代表不同比例的文本和屏幕截图，范围从 0% 到 100% 的屏幕截图。然后，我们评估了这些数据集上各种多模态模型的检索准确率，报告了每个模型在不同屏幕截图比例下的归一化折扣累积增益 (NDCG@10)。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKjNCYZY6nAibRuYPXenAb5ZcNdmuac3YsvdakWicjcpSCMq0nqUtmqEKw/640?wx_fmt=png&from=appmsg)

如上所示，基于 CLIP 的模型在截图比例增加到 90% 时，检索质量会下降，这凸显了受模态影响的检索偏差。此外，当所有文本都转换为图像时，这些模型的表现很差。

相比之下，`voyage-multimodal-3`不仅在所有比率下性能最高，而且整体性能几乎没有下降，这表明向量真正捕获了屏幕截图中包含的语义内容。这种稳健性归功于该模型通过相同主干处理所有输入模态的独特方法。

有了`voyage-multimodal-3`，就不再需要屏幕解析模型、布局分析或任何其他复杂的文本提取管道；您可以轻松地矢量化包含纯文本文档和非结构化数据（如 PDF/幻灯片/网页/等）的知识库——屏幕截图就是您所需要的。

### 评估细节

**数据集。**我们评估了`voyage-multimodal-3`20 个多模态数据集，涵盖三个不同的任务：表格/图形检索、文档截图检索和文本转照片检索。我们还评估了`voyage-multimodal-3`涵盖 6 个领域（法律、金融、对话、代码、网络和技术）的 34 个数据集的标准文本检索任务。

对于所有数据集，查询都是文本，而文档可以是图形、照片、文本、文档截图或这些的组合。对于每个任务，我们使用之前表现最好的模型作为基线。除了任务名称外，我们还在下表中提供了每个任务的相应描述和使用的数据集：

任务

描述

**数据集**

表格/图形检索

表格/图形检索衡量模型将包含表格或图形（图表、图形等）的图像与引用该图形的描述、标题或其他文本查询进行匹配的能力强度。

charxiv、mmtab 测试、ChartQA、Chartve、FintabnetQA、PlotQA、

文档截图检索

在此类别中，模型用于将查询与包含文本和图表的文档的扫描或屏幕截图进行匹配。

能源、医疗行业、人工智能、政府报告、InfoVQA、DocVQA、ArxivQA、TabFQuad、TAT-DQA、Shift Project

文本到照片检索

这是 CLIP 和其他类似 CLIP 模型使用的典型文本到图像匹配，其中查询与语义上最相关的照片相关联。

meme-cap、mm-imdb、winoground、docci

标准文本检索

标准文本检索通过将查询字符串与文档字符串进行匹配来检索相关文档。

LeCaRDv2、LegalQuAD legal\_summarization、AILA\_casedocs、AILA\_statutes、rag-benchmark-finance-apple-10K-2022、financebench、TAT-QA、finance-alpaca-csv fiqa-personal-finance-dataset、finance-financialmodelingprep-stock-news-sentiments-rss-feed、ConvFinQA、finqa、hc3\_finance、dialogsum、QAConv、HQA-data、LeetCodeCpp-new、LeetCodeJava-new、LeetCodePython-new、humaneval、mbpp、ds1000-referenceonly、ds1000、apps\_5doc、Huffpostsports、Huffpostscience、Doordash、Healthforcalifornia、Cohere、5GEdge、OneSignal、Langchain、PyTorch1024

请注意，标准文本检索任务涵盖用于评估`voyage-3`和`voyage-3-lite`排除长上下文和多语言数据集的所有数据集。有关更多信息，请参阅我们之前的博客文章。

**模型**。对于三个多模态任务，我们评估了 `voyage-multimodal-3` 四种备选多模态嵌入模型：OpenAI CLIP large（`clip-vit-large-patch14-336`）、Amazon Titan Multimodal Embeddings G1（`amazon.titan-embed-image-v1`）、Cohere multimodal v3（`embed-multimodal-v3.0`）和SigLIP So400M（`siglip-so400m-patch14-384`）。我们还评估了ColQwen2 v0.1（`colqwen-v0.1`），这是一个后期交互模型，每个文档输出许多嵌入。

对于标准文本检索任务，我们与OpenAI v3 large（）、Cohere multimodal/English 1 v3 和`voyage-multimodal-3`一起进行评估。`text-embeddings-3-large``voyage-3`

**指标。**给定一个查询，我们根据余弦相似度检索前 10 个结果并报告 NDCG@10。

### 结果

**多模态检索**。如下图所示，`voyage-multimodal-3`其表现优于 OpenAI CLIP large、Amazon Titan Multimodal G1、Cohere multimodal v3、SigLIP So400M 和 ColQwen2 v0.1：

*   表格/图表检索分别为 41.44%、45.00%、43.37%、20.66% 和 6.14%
    
*   在文档截图检索中分别为 26.54%、37.68%、25.84%、35.62% 和 0.98%
    
*   在文本到照片检索方面分别为 6.55%、5.16%、5.86%、3.42% 和 10.34%
    

**标准文本检索**。如下图所示，分别`voyage-multimodal-3`比 OpenAI v3 large 和 Cohere multimodal/English 1 v3 高出 5.13% 和 13.70%。的性能`voyage-multimodal-3`比 好 0.05% `voyage-3`，使得两者在纯文本文档的检索准确率方面不相上下。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKViap0Zoia7mGDG9TggZkwZCnUboicdqoyQPGnvsxuCLhibZa7BrufKvCHg/640?wx_fmt=png&from=appmsg)

所有评估结果均可在此电子表格中找到。

### 立即尝试 voyage-multimodal-3！

`voyage-multimodal-3`现已推出！前 2 亿个token免费。要开始使用，请查看我们的示例笔记本，或前往我们的 文档 了解更多信息。

如果您也对微调嵌入模型感兴趣，我们很乐意听取您的意见 - 请发送电子邮件至 [\[email protected\]](/cdn-cgi/l/email-protection) 。在X (Twitter) 和 LinkedIn上关注我们 ，并加入我们的 Discord 以获取更多更新。

* * *

1 Cohere multimodal v3 使用 Cohere English v3 ( `embed-english-v3.0`) 作为文本塔，这使得两个模型的向量在纯文本上相同。为了尽量减少混淆，我们使用“Cohere multimodal v3”作为图表中的唯一标签。