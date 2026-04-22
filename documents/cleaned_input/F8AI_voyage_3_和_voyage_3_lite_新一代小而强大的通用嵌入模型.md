---
eid: 77d06cb366b5
is_stale: false
matched_chains:
- breakthrough:pricing_power:成本.*降低.*[5-9][0-9]%
priority: 10
research_type: T2
source_account: F8AI
strategic_alert: true
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaCCde4EoHPicib6ops84mXGM5ZNTd9ruMPX81vpia9bxvicWAfmboHlAV7ibQ/0?wx_fmt=jpeg)

voyage-3 和 voyage-3-lite：新一代小而强大的通用嵌入模型
=======================================

原创 a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

TL;DR – 我们很高兴地宣布`voyage-3`和`voyage-3-lite`嵌入模型，推进检索质量、延迟和成本的前沿。`voyage-3`在所有评估领域（包括代码、法律、金融、多语言和长上下文）中，其平均性能比 OpenAI v3 large 高出 7.55%，成本降低 2.2 倍，嵌入维度缩小 3 倍，从而使 vectorDB 成本降低 3 倍。`voyage-3-lite`与 OpenAI v3 large 相比，其检索准确率提高了 3.82%，成本降低了 6 倍，嵌入维度缩小了 6 倍。两种模型都支持 32K 令牌上下文长度，比 OpenAI 多 4 倍。

在过去的九个月中，我们发布了一套 Voyage 2 系列嵌入模型，包括最先进的通用模型（例如`voyage-large-2`）和领域特定模型（例如`voyage-code-2`、`voyage-law-2`、`voyage-finance-2`和`voyage-multilingual-2`），所有这些模型都针对各自领域的数据进行了广泛的训练。例如，`voyage-multilingual-2`在法语、德语、日语、西班牙语和韩语中表现出卓越的检索质量，同时仍在英语中提供一流的性能。我们还针对具有特定用例和数据的公司（例如Harvey.ai）对模型进行了微调。

现在，我们很高兴推出 Voyage 3 系列嵌入模型`voyage-3`和`voyage-3-lite`，它们`voyage-3-large`将在几周后上市。这些模型在检索质量方面优于竞争对手1，同时显著降低了 vectorDB 的价格和下游成本。具体来说，`voyage-3`：

*   在所有八个评估领域（技术、代码、网络、法律、金融、多语言、保护和长上下文）中，平均比 OpenAI v3 large 高出 7.55%。
    
*   成本比 OpenAI v3 large 低 2.2 倍，比 Cohere English v3 低 1.6 倍，每 100 万个 token 0.06 美元。
    
*   与 OpenAI (3072) 和 E5 Mistral (4096) 相比，嵌入维度 (1024) 要小 3-4 倍，从而将 vectorDB 成本降低 3-4 倍。
    
*   与 OpenAI (8K) 和 Cohere (512) 相比，支持 32K 令牌上下文长度。
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaCQoFyia5tjcTnYIr0ichTtUVVjo7rmmGf3pAsDGK1AknZvibclia8iaVibDjg/640?wx_fmt=png&from=appmsg)

`voyage-3-lite`是针对延迟和低成本进行了优化的更轻量级的模型，它：

*   在各个领域，其表现平均比 OpenAI v3 large 高出 3.82%。
    
*   成本比 OpenAI v3 large 低 6.5 倍，每 100 万个 token 0.02 美元。
    
*   同等价格下，性能比 OpenAI v3 small 高出 7.58%。
    
*   与 OpenAI (3072) 和 E5 Mistral (4096) 相比，嵌入维度 (512) 要小 6-8 倍，从而将 vectorDB 成本降低 6-8 倍。
    
*   与 OpenAI (8K) 和 Cohere (512) 相比，支持 32K 令牌上下文长度。
    

下表总结了这些模型以及一些竞争对手的重要方面，并附上了检索质量与成本的图表2。

模型

方面

上下文  
长度

成本  
（每 100 万个 token）

检索  
质量  
（NDCG@10）

航程-3

1024

**32千**

0.06美元

**76.72**

voyage-3-lite

**512**

**32千**

0.02 美元

72.98

OpenAI v3 大

3072

8K

0.13美元

69.17

OpenAI v3 小

1536

8K

0.02 美元

67.08

连贯英语 v3

1024

512

0.10 美元

59.33

E5 米斯特拉尔

4096

4K

0.10 美元

70.13

BGE M3

1024

8K

**0.016 美元**

66.61

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaCAh06jPKO4gFbWA2cJDOLC4KYZNia0k8qib7BtDYxqVsNXVx5fhAX8dNQ/640?wx_fmt=png&from=appmsg)

`voyage-3`是`voyage-3-lite`多项研究创新的成果，包括改进的架构、从更大的模型中进行提炼、预训练中超过 2T 的高质量标记以及通过人工反馈进行检索结果对齐。

**建议**。任何通用嵌入用户都可以升级到，`voyage-3`以低成本获得更好的检索质量，或`voyage-3-lite`进一步节省成本。如果您对代码、法律、金融和多语言检索特别感兴趣，Voyage 2 系列领域特定模型（、、`voyage-code-2`和）仍然是各自领域的最佳选择，尽管它们的性能也极具竞争力（请参阅下面的部分）。如果您使用过 Voyage 嵌入，您只需  在Voyage API调用中指定 或作为 参数，用于语料库和查询。`voyage-law-2``voyage-finance-2``voyage-multilingual-2``voyage-3``"voyage-3"``"voyage-3-lite"``model`

评估细节
----

**数据集**。我们在 40 个领域特定检索数据集上进行评估，涵盖八个领域：技术文档、代码、法律、金融、网络评论、多语言、长文档和对话。每个数据集由一个要检索的语料库和一组查询组成。语料库通常包含特定领域的文档，例如 StackExchange 中的答案、法院意见、技术文档等，查询可以是问题、长文档的摘要或仅仅是单个文档。下表列出了除多语言之外的八个类别中的数据集。多语言领域涵盖 62 个数据集，涵盖 26 种语言，包括法语、德语、日语、西班牙语、韩语、孟加拉语、葡萄牙语和俄语。前 5 种语言中的每一种都有多个数据集。其他语言每种语言都涉及一个数据集，并在下面的多语言雷达图中分组到 OTHER 类别中。

**类别**

**描述**

**数据集**

科技

技术文档

Cohere、5G、OneSignal、LangChain、PyTorch

代码

代码片段、文档字符串

LeetCodeCpp、LeetCodeJava、LeetCodePython、HumanEval、MBPP、DS1000-仅参考、DS1000、apps\_5doc

法律

案例、法院判决、法规、专利

LeCaRDv2、LegalQuAD、LegalSummarization、AILA 案例文档、AILA 法规

金融

SEC 文件、财务 QA

RAG 基准 (Apple-10K-2022)、FinanceBench、TAT-QA、Finance Alpaca、FiQA 个人理财、股票新闻情绪、ConvFinQA、FinQA、HC3 Finance

网络

评论、论坛帖子、政策页面

Huffpostsports、Huffpostscience、Doordash、Health4CA

长上下文

各类主题的长篇文献：政府报告、学术论文和对话

NarrativeQA、Needle、Passkey、QMSum、SummScreenFD、WikimQA

对话

会议记录、对话

对话汇总、QA 转换、HQA

所有评估数据集的列表均可在此电子表格中找到。

**模型**。我们评估了`voyage-3`和`voyage-3-lite`几种替代方案，包括：OpenAI v3 small ( `text-embedding-3-small`) 和 large ( `text-embedding-3-large`)、E5 Mistral ( `intfloat/e5-mistral-7b-instruct`)、BGE M3 ( `BAAI/bge-m3`)、Cohere English v3 ( `embed-english-v3.0`) 和`voyage-large-2-instruct`。对于领域特定和多语言数据集，我们还评估了、、、`voyage-law-2`Multilingual E5 ( ) 和 Cohere multilingual v3 ( )。`voyage-finance-2``voyage-multilingual-2``infloat/multilingual-e5-large``embed-multilingual-v3.0`

**指标**。给定一个查询，我们根据余弦相似度检索前 10 个文档，并报告 归一化折扣累积增益 (NDCG@10)，这是检索质量的标准指标和召回率的变体。

结果
--

**跨域检索**。如前所述，并在本帖的第一个雷达图中显示，`voyage-3`在各个领域中，其表现平均比 OpenAI v3 large 高出 7.55%。此外，`voyage-3`如下面的条形图所示，其表现紧随 Voyage 的领域特定模型之后。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaCpptVibqFp9B4liauRaOyibiclLZscYtZYbA29iaWfTeRcx6REkJic7Jg7SKA/640?wx_fmt=png&from=appmsg)

**多语言检索**。如下面的雷达图所示，`voyage-3`的多语言检索质量略逊于`voyage-multilingual-2`，但延迟更低，成本只有一半。`voyage-3-lite`优于所有非 Voyage 模型，分别比 OpenAI v3 large、Cohere multilingual v3 和 Multilingual E5 高出 4.55%、3.13% 和 3.89%。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIWC8rFG3OdoZ2IeGY0k6iaCttibBvJSGa4BCFXBkwYhibgH0awuPqL2B6ub0Q2yDj1iam4q1sIS9fpMQ/640?wx_fmt=png&from=appmsg)

所有评估结果均可在此电子表格中找到。

尝试 Voyage 3 系列！
---------------

`voyage-3`立即尝试`voyage-3-lite`！前 2 亿个 token 免费。请前往我们的文档了解更多信息。如果您也对微调嵌入感兴趣，我们很乐意听取您的意见 - 请发送电子邮件至[\[email protected\]](/cdn-cgi/l/email-protection) 。在X (Twitter) 和 LinkedIn上关注我们 ，并加入我们的Discord以获取更多更新。

* * *

1.  Cohere English v3 中 LAW 和 LONG-CONTEXT 的平均 NDCG@10 分别为 33.32% 和 42.48%。我们将这些值四舍五入为 45%，以便进行雷达图可视化。↩︎
    
2.  E5 Mistral 和 BGE M3 是开源模型。我们按照 7B 参数模型的行业标准对 E5 Mistral 定价 0.10 美元，按照 Fireworks.ai 的350M 参数模型定价0.016 美元对 BGE M3定价0.016 美元。↩︎