# 删除报告：文本嵌入是否完美地编码文本_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/文本嵌入是否完美地编码文本_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__doc__d2bb7582.md

## 统计
- 原始行数: 111
- 正则后行数: 100
- 最终行数: 100
- 正则删除行数(估算): 15
- LLM二次删除行数: 0
- 最终删除行数(估算): 15
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJyicC9mTI3lwWCn63veTF44Rf2g56pN8knUuK3kDXWJIxX8qibZ9fPqzOgPPUHGgtI6kBrIjN7yichw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ### ![文本嵌入是否完美地编码文本？](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44ovCsmMnVzQtXxenRE0wJKxDfl8an8uS1mPNLZvIcuosTrPMEOsW4zA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44vwnK4MS7cWjZsPZTZg9Hib1gib5cyURiaLyrD15rYQbSp7GUu1sXgeicaA/640?wx_fmt=png&from=appmsg)
- 那么，文本嵌入中存储了什么呢？除了语义相似性的要求之外，对于给定的文本输入，没有任何必须分配到哪个嵌入的限制。嵌入向量中的数字可以是_任何值_，并且会根据其初始化而变化。我们可以解释嵌入与其他嵌入的相似性，但永远无法理解嵌入中各个数字的含义。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44j3Z3HuLkQTjbneSwWrKG5xYD5tORIKC02yf6KqNpLEtKNhP13nUhIQ/640?wx_fmt=png&from=appmsg)
- 现在想象一下，你是一名软件工程师，正在为公司构建 RAG 系统。你决定将向量存储在向量数据库中。你注意到，在向量数据库中，存储的是嵌入向量，而不是文本数据本身。数据库中填满了一排排看似随机的数字，它们代表文本数据，但根本“看不到”任何文本数据。  
- 你知道这些文本对应于受公司隐私政策保护的客户文档。但你_实际上_并没有在任何时候将文本发送到外部；你发送的只是嵌入向量，在你看来，它们就像随机数。  
- 此外，非线性层肯定会破坏_一些_信息。现代神经网络中一个普遍存在的非线性层是“ReLU”函数，它只是将所有负输入设置为零。在典型的文本嵌入模型的多层级中应用 ReLU 函数后，不可能保留输入中的所有信息。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44I5yGNp6WWibzCQGg9e6n497vaUl1greODOCGRTqlKNicZXc7S5MVo58w/640?wx_fmt=png&from=appmsg)
- 如果图像表示可以进行逆向，那么为什么它不能用于文本呢？让我们考虑一个恢复文本嵌入的简单问题。在我们的简单设置中，我们将文本输入限制为 32 个标记（大约 25 个单词，一个长度合适的句子），并将它们全部嵌入到 768 个浮点数的向量中。在 32 位精度下，这些嵌入的大小为 32 \* 768 = 24,576 位，大约 3 KB。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44utCwrwibf1UHKxrDBrPhYa6TIibHJicySgUQ304GgFibsxY9czLjP59IvA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44PPK2U5hRmyYrMAbyQKy4TGcocx8skJ63KSLbhH4Feb07HWLtFjibaiag/640?wx_fmt=png&from=appmsg)
- 在处理了一些细节并训练模型后，这个过程效果非常好！一次前向修正就能将 BLEU 分数从 30 提升到 50。而且，该模型的一个优点是它可以自然地进行递归查询。给定当前文本及其嵌入，我们可以运行多个优化步骤，迭代生成假设，重新嵌入，然后将其作为输入反馈给模型。通过 50 个步骤和一些技巧，我们可以准确恢复 92% 的 32 个 token 序列，并达到 97 的 BLEU 分数！（通常，达到 97 的 BLEU 分数意味着我们几乎完美地重建了每个句子，也许只是偶尔会有一些标点符号的位置错误。）  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJyicC9mTI3lwWCn63veTF44Rf2g56pN8knUuK3kDXWJIxX8qibZ9fPqzOgPPUHGgtI6kBrIjN7yichw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ### ![文本嵌入是否完美地编码文本？](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44ovCsmMnVzQtXxenRE0wJKxDfl8an8uS1mPNLZvIcuosTrPMEOsW4zA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44vwnK4MS7cWjZsPZTZg9Hib1gib5cyURiaLyrD15rYQbSp7GUu1sXgeicaA/640?wx_fmt=png&from=appmsg)
- 那么，文本嵌入中存储了什么呢？除了语义相似性的要求之外，对于给定的文本输入，没有任何必须分配到哪个嵌入的限制。嵌入向量中的数字可以是_任何值_，并且会根据其初始化而变化。我们可以解释嵌入与其他嵌入的相似性，但永远无法理解嵌入中各个数字的含义。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44j3Z3HuLkQTjbneSwWrKG5xYD5tORIKC02yf6KqNpLEtKNhP13nUhIQ/640?wx_fmt=png&from=appmsg)
- 现在想象一下，你是一名软件工程师，正在为公司构建 RAG 系统。你决定将向量存储在向量数据库中。你注意到，在向量数据库中，存储的是嵌入向量，而不是文本数据本身。数据库中填满了一排排看似随机的数字，它们代表文本数据，但根本“看不到”任何文本数据。  
- 你知道这些文本对应于受公司隐私政策保护的客户文档。但你_实际上_并没有在任何时候将文本发送到外部；你发送的只是嵌入向量，在你看来，它们就像随机数。  
- 此外，非线性层肯定会破坏_一些_信息。现代神经网络中一个普遍存在的非线性层是“ReLU”函数，它只是将所有负输入设置为零。在典型的文本嵌入模型的多层级中应用 ReLU 函数后，不可能保留输入中的所有信息。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44I5yGNp6WWibzCQGg9e6n497vaUl1greODOCGRTqlKNicZXc7S5MVo58w/640?wx_fmt=png&from=appmsg)
- 如果图像表示可以进行逆向，那么为什么它不能用于文本呢？让我们考虑一个恢复文本嵌入的简单问题。在我们的简单设置中，我们将文本输入限制为 32 个标记（大约 25 个单词，一个长度合适的句子），并将它们全部嵌入到 768 个浮点数的向量中。在 32 位精度下，这些嵌入的大小为 32 \* 768 = 24,576 位，大约 3 KB。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44utCwrwibf1UHKxrDBrPhYa6TIibHJicySgUQ304GgFibsxY9czLjP59IvA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJyicC9mTI3lwWCn63veTF44PPK2U5hRmyYrMAbyQKy4TGcocx8skJ63KSLbhH4Feb07HWLtFjibaiag/640?wx_fmt=png&from=appmsg)
- 在处理了一些细节并训练模型后，这个过程效果非常好！一次前向修正就能将 BLEU 分数从 30 提升到 50。而且，该模型的一个优点是它可以自然地进行递归查询。给定当前文本及其嵌入，我们可以运行多个优化步骤，迭代生成假设，重新嵌入，然后将其作为输入反馈给模型。通过 50 个步骤和一些技巧，我们可以准确恢复 92% 的 32 个 token 序列，并达到 97 的 BLEU 分数！（通常，达到 97 的 BLEU 分数意味着我们几乎完美地重建了每个句子，也许只是偶尔会有一些标点符号的位置错误。）  
