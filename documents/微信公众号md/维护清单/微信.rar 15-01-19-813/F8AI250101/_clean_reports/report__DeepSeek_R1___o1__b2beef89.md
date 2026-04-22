# 删除报告：基准测试之外_DeepSeek_R1_和_o1_在实际任务中的表现如何.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/基准测试之外_DeepSeek_R1_和_o1_在实际任务中的表现如何.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__DeepSeek_R1___o1__b2beef89.md

## 统计
- 原始行数: 73
- 正则后行数: 63
- 最终行数: 63
- 正则删除行数(估算): 12
- LLM二次删除行数: 0
- 最终删除行数(估算): 12
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASzg0K1S5AyFbyMl0VtMIa319fZJwC4jU91hcYp3H6jFuuHEMquJvVwA/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASeJX4meLmWQjq274JuIJUs75W06Kiar5B4ibDb4nvV8PhgWVWOy7Tl8PQ/640?wx_fmt=jpeg&from=appmsg)
- DeepSeek-R1无疑引起了很多兴奋和担忧，尤其是对于 OpenAI 的竞争对手模型 o1。因此，我们在几个简单的数据分析和市场研究任务上对它们进行了并排比较测试。 
- 为了让这些模型处于同等地位，我们使用了 Perplexity Pro Search，它现在支持 o1 和 R1。我们的目标是超越基准，看看这些模型是否真的可以执行需要从网络上收集信息、挑选出正确的数据以及执行需要大量手动工作的简单任务的临时任务。 
- 为了完成这项任务，模型必须提取每月第一天的 Mag 7 价格信息，将每月的投资平均分配给各只股票（每只股票 20 美元），然后将其加起来并根据当前日期的股票价值计算投资组合价值。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibAStBf3rR5YFDIJFBtib9HF56xQlVBXdRWqxsvrICkPp19CLtM9LtOkziaA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASFtLZG3Ma8uYgv5g1INzwn0gnPSQIsRvIhy3ESG2YdjLBN7Tk7b0g0A/640?wx_fmt=png&from=appmsg)
- 例如，很明显，该模型已经正确解析了每只股票的 HTML 数据，并能够提取正确的信息。它还能够逐月计算投资，将它们相加，并根据表格中的最新股价计算最终价值。然而，最终价值仍留在其推理链中，未能进入最终答案。该模型还被 Nvidia 图表中的一行弄糊涂了，该行标记了该公司在 2024 年 6 月 10 日的 10:1 股票分割，最终错误地计算了投资组合的最终价值。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASMADna7qoyRxUEnwY2WmIQh33TUOTXJGLw1dRhLe2t29PLPUzkTjicGw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASS6LX28kQDEzYnfWUR7J9Lia7xWiamAnu6qibKibYSIQEYfzwaOB9ZktqaA/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASzg0K1S5AyFbyMl0VtMIa319fZJwC4jU91hcYp3H6jFuuHEMquJvVwA/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASeJX4meLmWQjq274JuIJUs75W06Kiar5B4ibDb4nvV8PhgWVWOy7Tl8PQ/640?wx_fmt=jpeg&from=appmsg)
- DeepSeek-R1无疑引起了很多兴奋和担忧，尤其是对于 OpenAI 的竞争对手模型 o1。因此，我们在几个简单的数据分析和市场研究任务上对它们进行了并排比较测试。 
- 为了让这些模型处于同等地位，我们使用了 Perplexity Pro Search，它现在支持 o1 和 R1。我们的目标是超越基准，看看这些模型是否真的可以执行需要从网络上收集信息、挑选出正确的数据以及执行需要大量手动工作的简单任务的临时任务。 
- 为了完成这项任务，模型必须提取每月第一天的 Mag 7 价格信息，将每月的投资平均分配给各只股票（每只股票 20 美元），然后将其加起来并根据当前日期的股票价值计算投资组合价值。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibAStBf3rR5YFDIJFBtib9HF56xQlVBXdRWqxsvrICkPp19CLtM9LtOkziaA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASFtLZG3Ma8uYgv5g1INzwn0gnPSQIsRvIhy3ESG2YdjLBN7Tk7b0g0A/640?wx_fmt=png&from=appmsg)
- 例如，很明显，该模型已经正确解析了每只股票的 HTML 数据，并能够提取正确的信息。它还能够逐月计算投资，将它们相加，并根据表格中的最新股价计算最终价值。然而，最终价值仍留在其推理链中，未能进入最终答案。该模型还被 Nvidia 图表中的一行弄糊涂了，该行标记了该公司在 2024 年 6 月 10 日的 10:1 股票分割，最终错误地计算了投资组合的最终价值。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASMADna7qoyRxUEnwY2WmIQh33TUOTXJGLw1dRhLe2t29PLPUzkTjicGw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKtWoWKzwb5VANbTiaWT3ibASS6LX28kQDEzYnfWUR7J9Lia7xWiamAnu6qibKibYSIQEYfzwaOB9ZktqaA/640?wx_fmt=png&from=appmsg)
