# 删除报告：超越_RAG_缓存增强生成如何降低较小工作负载的延迟和复杂性.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/超越_RAG_缓存增强生成如何降低较小工作负载的延迟和复杂性.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__RAG__63e2b057.md

## 统计
- 原始行数: 70
- 正则后行数: 62
- 最终行数: 62
- 正则删除行数(估算): 11
- LLM二次删除行数: 0
- 最终删除行数(估算): 11
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hRJDaFNYTzNVh7D0wmnMB7KxX4PMq3PsfI933FDiabJQxOvSzoa8xXmCQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hRT8xaegbiaZJF9vJmwowP1dMH7WNBic5bLQiaqPw1P6qa9j8wyspaSHYJw/640?wx_fmt=png&from=appmsg)
- 然而，RAG 为 LLM 应用程序引入了一些限制。增加的检索步骤会带来延迟，从而降低用户体验。结果还取决于文档选择和排名步骤的质量。在许多情况下，用于检索的模型的局限性要求将文档分解成更小的块，这可能会损害检索过程。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hRiarEgL6IVVu5fJAUtCPQxYiaKELw9uoumYqVHjUQZtanzdoa6ea71XgQ/640?wx_fmt=png&from=appmsg)
- 他们使用了Llama-3.1-8B模型，该模型具有 128,000 个 token 上下文窗口。对于 RAG，他们将 LLM 与两个检索系统相结合，以获得与问题相关的段落：基本BM25 算法和OpenAI 嵌入。对于 CAG，他们将基准中的多个文档插入到提示中，并让模型本身确定使用哪些段落来回答问题。他们的实验表明，在大多数情况下，CAG 的表现都优于两个 RAG 系统。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hR37qz4K1jX7NRKtuXd7QrNvsdvwZbiaic5Q7iaI8MuSCeic9rhibAJSSTLRg/640?wx_fmt=png&from=appmsg)
- CAG 还显著减少了生成答案的时间，特别是当参考文本长度增加时。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hR8MUct3ZeiaaLJVVhtGp4nYtM62PDR3SVJ9f12T6Jo8JSYibVKlcDrKZQ/640?wx_fmt=png&from=appmsg)
- 尽管如此，CAG 并非灵丹妙药，应谨慎使用。它非常适合知识库不经常变化且足够小以适合模型上下文窗口的设置。企业还应注意其文档包含基于文档上下文的相互矛盾的事实的情况，这可能会在推理过程中混淆模型。 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hRJDaFNYTzNVh7D0wmnMB7KxX4PMq3PsfI933FDiabJQxOvSzoa8xXmCQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hRT8xaegbiaZJF9vJmwowP1dMH7WNBic5bLQiaqPw1P6qa9j8wyspaSHYJw/640?wx_fmt=png&from=appmsg)
- 然而，RAG 为 LLM 应用程序引入了一些限制。增加的检索步骤会带来延迟，从而降低用户体验。结果还取决于文档选择和排名步骤的质量。在许多情况下，用于检索的模型的局限性要求将文档分解成更小的块，这可能会损害检索过程。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hRiarEgL6IVVu5fJAUtCPQxYiaKELw9uoumYqVHjUQZtanzdoa6ea71XgQ/640?wx_fmt=png&from=appmsg)
- 他们使用了Llama-3.1-8B模型，该模型具有 128,000 个 token 上下文窗口。对于 RAG，他们将 LLM 与两个检索系统相结合，以获得与问题相关的段落：基本BM25 算法和OpenAI 嵌入。对于 CAG，他们将基准中的多个文档插入到提示中，并让模型本身确定使用哪些段落来回答问题。他们的实验表明，在大多数情况下，CAG 的表现都优于两个 RAG 系统。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hR37qz4K1jX7NRKtuXd7QrNvsdvwZbiaic5Q7iaI8MuSCeic9rhibAJSSTLRg/640?wx_fmt=png&from=appmsg)
- CAG 还显著减少了生成答案的时间，特别是当参考文本长度增加时。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJFPADHc7eFlK3QDXH8R9hR8MUct3ZeiaaLJVVhtGp4nYtM62PDR3SVJ9f12T6Jo8JSYibVKlcDrKZQ/640?wx_fmt=png&from=appmsg)
- 尽管如此，CAG 并非灵丹妙药，应谨慎使用。它非常适合知识库不经常变化且足够小以适合模型上下文窗口的设置。企业还应注意其文档包含基于文档上下文的相互矛盾的事实的情况，这可能会在推理过程中混淆模型。 
