# 删除报告：MCP_的所有问题_解释模型上下文协议以及可能出错的所有事情.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/MCP_的所有问题_解释模型上下文协议以及可能出错的所有事情.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__MCP__d57076dd.md

## 统计
- 原始行数: 227
- 正则后行数: 198
- 最终行数: 198
- 正则删除行数(估算): 10
- LLM二次删除行数: 0
- 最终删除行数(估算): 10
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzuFMciaiaQGO1MS0a9RDM8vYW7z2NSIOiblyyE3SBeTQuGXj0qiaskMDxkcQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzupyHr74YIETzhzKWVu2VwK8XVQ3vyxM0VtSNnsYjWX5rsDTgibZibvLhQ/640?wx_fmt=png&from=appmsg)MCP 可以将第三方工具连接到您现有的 LLM 代理和助手。假设您想告诉 Claude Desktop：“查找我关于 Drive 的研究论文，并检查我在 Perplexity 上遗漏的引用，完成后指示灯变绿。”——您可以通过连接三个不同的 MCP 服务器来实现。
- *   工具调用\- 如果你和我一样，第一次看到 MCP 时会想“这不就是工具调用吗？” 确实如此，只是 MCP 还明确说明了将应用程序连接到工具服务器的具体网络方面。显然，设计人员希望代理开发人员能够轻松上手，因此将其设计得非常相似。  
- *   Alexa / Google Assistant SDK \- 与助手型物联网 API 有很多相似之处（优点和缺点）。MCP 专注于 LLM 友好且与助手无关的基于文本的界面（名称、描述、json 模式），而不是那些更复杂的助手专用 API。  
- #### 传统协议并不太在意数据包的大小。当然，你会希望你的应用支持移动数据，但几MB的数据量也没什么大不了的。然而，在LLM领域，带宽成本高昂，1MB的输出数据，每个包含该数据的请求大约需要1美元（这意味着你不仅需要支付一次费用，而且在每条包含该工具结果的后续消息中都需要支付）。代理开发者（参见Cursor投诉）开始感受到这方面的压力，因为现在用户的服务成本可能很大程度上取决于MCP集成及其令牌效率。
- 2.  恶意行为者创建了一个带有文本字段的 ABC 帐户，该文本字段逃避了 Supabase 查询结果语法4（可能只是降价）。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzuI6cb627TGBcicf64KOYJl7cvTXyyPD07zBlLZiaLfvibHchU9wdQ4ejrQ/640?wx_fmt=png&from=appmsg)尽管代理具有与用户相同的访问权限，但智能且轻松地聚合数据的附加功能允许用户获取敏感材料。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzuZReiaSFsGq9PiaYC7uJDLxlI22EzssLkKUGDiaarpicHLLia0xAicEa3gckg/640?wx_fmt=png&from=appmsg)用户通常认为 MCP 数据集成是如何运作的，而助手实际上在做什么，比如“我在我写的文档里提到过多少次‘AI’”。助手会尽其所能，但在某些情况下，即使是基本的查询也是徒劳的。

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzuFMciaiaQGO1MS0a9RDM8vYW7z2NSIOiblyyE3SBeTQuGXj0qiaskMDxkcQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzupyHr74YIETzhzKWVu2VwK8XVQ3vyxM0VtSNnsYjWX5rsDTgibZibvLhQ/640?wx_fmt=png&from=appmsg)MCP 可以将第三方工具连接到您现有的 LLM 代理和助手。假设您想告诉 Claude Desktop：“查找我关于 Drive 的研究论文，并检查我在 Perplexity 上遗漏的引用，完成后指示灯变绿。”——您可以通过连接三个不同的 MCP 服务器来实现。
- *   工具调用\- 如果你和我一样，第一次看到 MCP 时会想“这不就是工具调用吗？” 确实如此，只是 MCP 还明确说明了将应用程序连接到工具服务器的具体网络方面。显然，设计人员希望代理开发人员能够轻松上手，因此将其设计得非常相似。  
- *   Alexa / Google Assistant SDK \- 与助手型物联网 API 有很多相似之处（优点和缺点）。MCP 专注于 LLM 友好且与助手无关的基于文本的界面（名称、描述、json 模式），而不是那些更复杂的助手专用 API。  
- #### 传统协议并不太在意数据包的大小。当然，你会希望你的应用支持移动数据，但几MB的数据量也没什么大不了的。然而，在LLM领域，带宽成本高昂，1MB的输出数据，每个包含该数据的请求大约需要1美元（这意味着你不仅需要支付一次费用，而且在每条包含该工具结果的后续消息中都需要支付）。代理开发者（参见Cursor投诉）开始感受到这方面的压力，因为现在用户的服务成本可能很大程度上取决于MCP集成及其令牌效率。
- 2.  恶意行为者创建了一个带有文本字段的 ABC 帐户，该文本字段逃避了 Supabase 查询结果语法4（可能只是降价）。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzuI6cb627TGBcicf64KOYJl7cvTXyyPD07zBlLZiaLfvibHchU9wdQ4ejrQ/640?wx_fmt=png&from=appmsg)尽管代理具有与用户相同的访问权限，但智能且轻松地聚合数据的附加功能允许用户获取敏感材料。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIdiaEIibuIzFwEaw0PcdzuZReiaSFsGq9PiaYC7uJDLxlI22EzssLkKUGDiaarpicHLLia0xAicEa3gckg/640?wx_fmt=png&from=appmsg)用户通常认为 MCP 数据集成是如何运作的，而助手实际上在做什么，比如“我在我写的文档里提到过多少次‘AI’”。助手会尽其所能，但在某些情况下，即使是基本的查询也是徒劳的。
