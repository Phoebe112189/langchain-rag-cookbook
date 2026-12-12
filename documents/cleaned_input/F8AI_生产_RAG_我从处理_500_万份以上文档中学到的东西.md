---
eid: 500ad282818f
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLWmmqrLpatDulJIy5ribY5BIvtibflVtOxJAy0KFVpn8aQ00rNEnFerWw/0?wx_fmt=jpeg)

生产 RAG：我从处理 500 万份以上文档中学到的东西
============================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Abdellatif Abdelfattah

过去 8 个月，我一直埋头于 RAG 的研发，想分享一下哪些方法有效，哪些方法浪费了我们的时间。我们为 Usul AI（900 万页）和一家未具名的法律 AI 企业（400 万页）构建了 RAG。

Langchain + Llamaindex
----------------------

我们先从 YouTube 教程开始。首先是 Langchain → Llamaindex。几天后就完成了一个可运行的原型，并且对进展非常乐观。我们在部分数据（100 个文档）上进行了测试，结果看起来很棒。接下来的几天，我们用生产数据集运行了流程，并在一周内就完成了所有工作——真是不可思议。

但事实并非如此，结果并不理想，只有最终用户才能体会。接下来的几个月里，我们逐个重写了系统的各个部分，直到性能达到我们想要的水平。以下是我们按投资回报率排序的工作。

是什么推动了这一进程
----------

1.  **查询生成**：并非所有上下文都能被用户的最后一个查询捕获。我们让一个 LLM 审核了该主题，并生成了一些语义+关键词查询。我们并行处理了所有这些查询，并将它们传递给重排序器。这使得我们覆盖了更大的范围，并且不再依赖于混合搜索的计算分数。
2.  **重新排序**：您将添加的最高值是 5 行代码。块排序发生了_很大_变化，超出您的预期。如果您传入足够多的块，重新排序可以多次弥补错误的设置。我们发现理想的重新排序器设置为 50 个块输入 -> 15 个块输出。
3.  **分块策略**：这需要付出很多努力，你很可能要花费大部分时间。我们为两家企业构建了一个自定义流程，确保理解数据，审查数据块，并检查：a）数据块不会在单词或句子中间被切断；b）每个数据块都是一个逻辑单元，可以独立捕获信息。
4.  **元数据到 LLM**：我们首先将块文本传递给 LLM，我们进行了一项实验，发现注入相关元数据（标题、作者等）也可以大大改善上下文和答案。
5.  **查询路由**：许多用户提出的问题无法通过 RAG 解答（例如，总结文章内容，以及作者是谁）。我们创建了一个小型路由器，它可以检测这些问题，并使用 API 调用 + LLM 来解答，而无需使用完整的 RAG 设置。
    
      
    

我们的堆栈
-----

*   **矢量数据库**：Azure -> Pinecone -> Turbopuffer（便宜，原生支持关键字搜索）
*   **文档提取**：自定义
*   **分块**：默认使用 Unstructured.io，企业定制（听说 Chonkie 不错）
*   **嵌入**：text-embedding-large-3，尚未测试其他
*   **重新排序器**：无 -> Cohere 3.5 -> Zerank（不太知名但实际上很好）
*   **LLM**：GPT 4.1 -> GPT 5 -> GPT 4.1，由 Azure 信用分支付
    
      
    

走向开源
----

我们将所有学习成果都投入到一个开源项目：https://github.com/agentset-ai/agentset，遵循 MIT 许可证。  

![Architecting Production-Ready RAG Systems: A Comprehensive Guide to Pinecone](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLNhbichJnoib6TXQfMfuia5qM0VfOZzVZkA0jAoUYHMv30APiaqY3mSv2vA/640?wx_fmt=jpeg&from=appmsg)