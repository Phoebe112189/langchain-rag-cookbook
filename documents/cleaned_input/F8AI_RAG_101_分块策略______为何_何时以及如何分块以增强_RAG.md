---
eid: 96525852cb8a
is_stale: false
matched_chains:
- storage:HBM
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FFBfnTCHhDs3lxxaDiaevHDjzV2W7KkNcEANIvfo5ebb7aticibLXibbygw/0?wx_fmt=jpeg)

RAG 101：分块策略 ---- 为何、何时以及如何分块以增强 RAG
====================================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FSSlKYEpmIeQuqgcy7nhyt8EYNqccFtPzTVLde7t08vopzhVqndiaq5A/640?wx_fmt=png&from=appmsg)

我们如何分割球？（使用 Cava 生成）

  

  
大型语言模型在单个请求中可以处理的最大标记数称为上下文长度（或上下文窗口）。下表显示了GPT-4 所有版本的上下文长度（截至 2024 年 9 月）。虽然上下文长度随着每次迭代和每个新模型而增加，但我们可以为模型提供的信息仍然有限。此外，输入的大小与 LLM 生成的响应的上下文相关性之间存在反比关系，简短而集中的输入比包含大量信息的长上下文产生更好的结果。这强调了将我们的数据分解成更小、更相关的块的重要性，以确保 LLM 做出更合适的响应——至少在 LLM 无需重新训练即可处理大量数据之前。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7F3ficd3aicf7lCFn2fXG8gLkuXB1GicuGJwO1JBt6xgtmxIbKFWYhtGN6Q/640?wx_fmt=png&from=appmsg)GPT-4 模型的上下文窗口限制（引自OpenAI）

图像中表示的上下文窗口包括输入和输出标记。

为什么上下文长度很重要
===========

虽然较长的上下文为模型提供了更全面的画面，有助于模型理解关系并做出更好的推理，但另一方面，较短的上下文减少了模型需要理解的数据量，从而减少了延迟，使模型响应更快。它还有助于最大限度地减少 LLM 的幻觉，因为只向模型提供相关数据。因此，这是性能、效率和数据复杂程度之间的平衡，我们需要进行实验，以确定多少数据是合适的数据量，以便在合理的资源下产生最佳结果。

GPT-4 模型的 128k 个 token 看起来很多，所以让我们将它们转换为实际的单词并进行透视。来自OpenAI Tokenizer：

> 一个有用的经验法则是，一个标记通常对应于常见英语文本的约 4 个字符。这大约相当于一个单词的 ¾（因此 100 个标记约等于 75 个单词）

本文以阿瑟·柯南·道尔的《巴斯克维尔的猎犬》 （古腾堡计划许可证）为例。这本书有 7734 行，62303 个单词，大约有 83,700 个标记

如果您对精确计算 token 而不是近似值感兴趣，那么您可以使用 OpenAI 的tiktoken：

导入请求。  
从tiktoken导入encoding\_for\_model   
  
url = "https://www.gutenberg.org/cache/epub/3070/pg3070.txt"  
  
 response = request.get(url)   
if response.status\_code == 200 :   
    book\_full\_text = response.textcoder   
  
  
\= encoding\_for\_model( "gpt-4o" )   
tokens =coder.encode(book\_full\_text)   
  
print ( f"tokens 数量：{ len (tokens)} " )

这使得 token 的数量为`Number of tokens: 82069`

什么是分块
=====

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7F0CcQSzonzwUe4ibK4a9nwUkBJp3knCAIQl9DJmvEc9ibc5WMc2dew1LQ/640?wx_fmt=png&from=appmsg)

大块奶酪！！（使用 Canva 生成）

  

我喜欢wiki 对分块的定义，因为它不仅适用于认知心理学，也适用于 RAG。

> 分块是将一组信息的小片段组合在一起的过程。分块旨在提高材料的短期记忆力，从而绕过工作记忆容量有限的问题，使工作记忆更加高效

将大型数据集分割成更小、更有意义的信息片段的过程称为分块，以便更有效地利用 LLM 的非参数内存。分割数据的方法有很多种，可以提高 RAG 的分块检索能力，我们需要根据所使用数据的类型进行选择。

分块是 RAG 管道中一个至关重要的预检索步骤，它直接影响检索过程并显著影响最终输出。在本文中，我们将研究最常见的分块策略，并根据我们的数据评估它们的检索指标。

分离器的直觉
======

我们先不去研究不同库中现有的分块策略/拆分器，而是先开始构建一个简单的拆分器，并探索需要考虑的重要方面，以建立编写新拆分器的直觉。让我们从一个基本的拆分器开始，逐步解决它的缺点/局限性，从而改进它。

1\. 简单分块
--------

当我们谈论拆分数据时，首先想到的是在换行符处拆分数据。让我们继续实现。但如您所见，它留下了很多回车符。此外，我们只假设_\\n_和_\\r，_因为我们只处理英语，但如果我们想解析其他语言怎么办？让我们增加灵活性，以便传入要拆分的字符。

def  naive\_splitter\_v2 ( text：str，separators：List \[ str \] = \[ "\\n"，"\\r" \] ) -> List \[ str \]：  
    """在每个分隔符处拆分文本"""  
     splits = \[text\]   
    for sep in Separators：  
        splits = \[segment for part in result for section in part.split(sep) if section\]   
  
    return splits

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FiaaAD2omrasib2n54hSTHBmibicAccBuRDKtVFMgQMCHRV3eiauGEohmhoA/640?wx_fmt=png&from=appmsg)

naive\_splitter\_v2 的输出

  

您可能已经从输出中猜到了为什么我们将此方法称为 Naive。这个想法有很多缺点：

1.  没有块限制。只要一行有一个分隔符，它就会断开，但如果一个块没有这些分隔符，它的长度可能会是任意的。
    
2.  类似地，正如您在输出中清楚看到的那样，有些块太小了！如果没有周围的上下文，单个单词块就没有任何意义。
    
3.  行间断续：根据提出的问题检索到一个块，但如果我们在句中截断它，那么句子/行就完全不完整，甚至具有不同的含义。
    

让我们尝试逐一解决这些问题。

2\. 修复窗口分块
----------

我们首先解决第一个问题，即块大小过长或过短。这次，我们对大小设置一个限制，并尝试在达到该大小时准确分割文本。

def  fixed\_window\_splitter ( text: str , chunk\_size: int = 1000 ) -> List \[ str \]:   
    """按给定的 chunk\_size 分割文本"""  
     splits = \[\]   
    for i in  range ( 0 , len (text), chunk\_size):   
        splits.append(text\[i:i + chunk\_size\])   
    return splits

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7F8ITBOr0TrWHIfIz5BiatNiaJ2grr3yaB8jRLZ3wL7FxTdUHIfPWU8ic1g/640?wx_fmt=png&from=appmsg)

fixed\_window\_splitter 的输出

  

我们确实解决了块的最小和最大界限，因为它始终是 chunk\_size。但单词之间的间隔仍然保持不变。从输出中我们可以看到，我们正在失去块的含义，因为它在句子中间被分割。

3\. 固定窗口重叠分块
------------

确保我们不会在单词之间分裂的最简单方法是确保我们一直走到单词的末尾然后停止。虽然这会使上下文不会太长并且在预期的 chunk\_size 范围内，但更好的方法是在`x` 实际起始位置后面的某些字符/单词/标记处开始下一个块，以便上下文始终得到保留并且是连续的。

def  fixed\_window\_with\_overlap\_splitter ( text: str , chunk\_size: int = 1000 , chunk\_overlap: int = 10 ) -> List \[ str \]:   
    """以给定的 chunk\_size 分割文本，并从 start - chunk\_overlap 位置开始下一个块"""  
     chunks = \[\]   
    start = 0   
      
    while start <= len (text):   
        end = start + chunk\_size   
        chunks.append(text\[start:end\])   
        start = end - chunk\_overlap   
      
    return chunks

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FAzauicyEE7NCicKwdIGV1O60OD6X47fgsHRZNucRDpdW5WZu2PWBTEkA/640?wx_fmt=png&from=appmsg)

fixed\_window\_with\_overlap\_splitter 的输出

  

4\. 递归字符分块
----------

修复了`Chunk Size`和`Chunk Overlap`之后，我们现在可以解决单词中间或句子中间分割的问题。只需对我们最初的 Naive 分割器进行一些修改，即可解决此问题。我们获取一个分隔符列表，并在块大小增加时选择一个好的分隔符。同时，我们仍将继续以相同的方式使用块重叠。这是 LangChain 包中最流行的分割器之一，名为RecursiveCharacterTextSplitter。它的工作原理与我们的方法相同：

1.  从优先级最高的分隔符开始，即从开头_\\n\\n_开始，然后移动到_分隔符_列表中的下一个。
    
2.  如果分割超出了 chunk\_size，它会应用下一个分隔符，直到当前分割低于正确的大小。
    
3.  下一个分割从当前分割结尾后面的 chunk\_overlap 个字符开始，从而保持上下文的连续性。
    

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7F8xHefPRJXofCYqBYeoavvF2bd2iaWvtBAI5gXdJIaXyCoK73Hpz54MA/640?wx_fmt=png&from=appmsg)

recursive\_character\_splitter 的输出

  

4\. 语义分块
--------

到目前为止，我们只考虑了在哪里分割数据，无论是在段落末尾、新行、制表符还是其他分隔符。但我们还没有考虑何时分割，即如何更好地捕获有意义的块，而不仅仅是一定长度的块。这种方法称为语义分块。让我们使用Flair来检测句子边界或特定实体并创建有意义的块。使用_SegtokSentenceSplitter_将文本分割成句子，以确保它在有意义的边界处被分割。我们保持大小逻辑相同，进行分组直到达到_chunk\_size和__chunk\_overlap_的重叠以确保保持上下文。

def  semantic\_splitter ( text：str， chunk\_size：int = 1000， chunk\_overlap：int = 10 ) -> List \[ str \]：  
    from flair.models import SequenceTagger   
    from flair.data import Sentence   
    from flair.splitter import SegtokSentenceSplitter   
  
    splitter = SegtokSentenceSplitter()   
      
    \# 将文本拆分为句子  
    sentence = splitter.split(text)   
  
    chunks = \[\]   
    current\_chunk = ""   
  
    for sentence in sentences:   
        \# 将句子添加到当前块  
        if  len (current\_chunk) + len (sentence.to\_plain\_string()) <= chunk\_size：  
            current\_chunk += " " + sentence.to\_plain\_string()   
        else：  
            \# 如果添加下一个句子超出最大大小，则开始一个新块  
            chunks.append(current\_chunk.strip())   
            current\_chunk = sentence.to\_plain\_string()   
  
    \# 如果存在，则添加最后一个块  
    if current\_chunk：  
        chunks.append(current\_chunk.strip())  
  
    返回块

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FMejBM484QE4WC1BjiahqgctdSH6QCP5m5Y6ic9PeV0IdXiaBaTttt9k4g/640?wx_fmt=png&from=appmsg)

semantic\_splitter 的输出

  

LangChain 有两个这样的分离器，使用NLTK和spaCy库，所以请检查一下。

因此，一般来说，在静态分块方法中，`Chunk Size`和`Chunk Overlap`是确定分块策略时要考虑的两个主要因素。块大小是每个块的字符/单词/标记的数量，而块重叠是当前块中要包含的前一个块的数量，因此上下文是连续的。块重叠也可以表示为字符/单词/标记的数量或块大小的百分比。

您可以使用酷炫的ChunkViz工具来可视化不同的分块策略在不同块大小和重叠参数下的行为：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7F5Hl2ZB8R3TCaB5rvDh8FlsghJgaQpfq1wE9N1fScHKiaSoN50OtA1ibw/640?wx_fmt=png&from=appmsg)

ChunkViz上的《巴斯克维尔的猎犬》

  

5\. 嵌入分块
--------

尽管语义分块可以完成任务，但 NLTK、spaCy 或 Flair 会使用自己的模型/嵌入来理解给定的数据，并尝试告诉我们何时可以对数据进行语义分割。当我们转到实际的 RAG 实现时，我们的嵌入可能与我们的块合并在一起的嵌入不同，因此可以用完全不同的方式理解。因此，在这种方法中，我们首先拆分成句子，然后根据我们稍后将用于 RAG 检索的相同嵌入模型形成块。为了做不同的事情，我们将使用 NLTK 拆分成句子，并使用 OpenAIEmbeddings 将它们合并成句子。

def  embedding\_splitter ( text\_data, chunk\_size= 400 ):   
    import os   
    import nltk   
    from langchain\_openai.embeddings import AzureOpenAIEmbeddings   
    from sklearn.metrics.pairwise import cosine\_similarity   
    import numpy as np   
    from dotenv import load\_dotenv, find\_dotenv   
    from tqdm import tqdm   
    from flair.splitter import SegtokSentenceSplitter   
      
    load\_dotenv(find\_dotenv())   
      
      
    \# 设置 Azure OpenAI API 环境变量（确保这些变量已在您的环境中设置）  
    \# 您也可以直接在您的环境中设置这些变量  
    \# os.environ\["OPENAI\_API\_KEY"\] = "your-azure-openai-api-key"   
    \# os.environ\["OPENAI\_API\_BASE"\] = "your-azure-openai-api-endpoint"  
     os.environ\[ "OPENAI\_API\_VERSION" \] = "2023-05-15"   
      
    \# 使用 LangChain 的 Azure 支持初始化 OpenAIEmbeddings  
     embedding\_model = AzureOpenAIEmbeddings(deployment= "text-embedding-ada-002-01" )   \# 使用您的 Azure 模型名称  
      
      
    \# 步骤 1：将文本拆分为句子  
    def  split\_into\_sentences ( text ):   
        splitter = SegtokSentenceSplitter()   
      
        \# 将文本拆分为句子  
        sentence = splitter.split(text)   
        sentence\_str = \[\]   
        for sentence in sentences:   
            sentence\_str.append(sentence.to\_plain\_string())   
        return sentence\_str\[: 100 \]   
      
    \# 步骤 2：使用相同的 Azure 嵌入模型获取每个句子的嵌入  
    def  get\_embeddings ( sentence ):   
        embeddings = \[\]   
        for sentence in tqdm(sentences, desc= "生成嵌入" ):   
            embedding = embedding\_model.embed\_documents(\[sentence\])   \# 嵌入单个句子  
            embeddings.append(embedding\[ 0 \])   \# embed\_documents 返回一个列表，因此取第一个元素  
        return embeddings   
      
    \# 步骤 3：根据句子嵌入、相似度阈值和最大块字符大小形成块  
    def  form\_chunks ( sentences, embeddings, similarity\_threshold= 0.7 , chunk\_size= 500):   
        chunks = \[\]   
        current\_chunk = \[\]   
        current\_chunk\_emb = \[\]   
        current\_chunk\_length = 0   \# 跟踪当前块的字符长度  
      
        for i, (sentence, emb) in  enumerate ( zip (sentences, embeddings)):   
            emb = np.array(emb)   \# 确保嵌入是一个 numpy 数组  
            sentence\_length = len (sentence)   \# 计算句子的长度  
      
            if current\_chunk:   
                \# 计算与当前块的嵌入的相似度（块中嵌入的平均值）  
                 chunk\_emb = np.mean(np.array(current\_chunk\_emb), axis= 0 ).reshape( 1 , - 1 )   \# 块的平均嵌入  
                similarity = cosine\_similarity(emb.reshape( 1 , - 1 ), chunk\_emb)\[ 0 \]\[ 0 \]   
      
                if similarity < similarity\_threshold或current\_chunk\_length + sentence\_length > chunk\_size:   
                    \# 如果相似度低于阈值或添加此句子超出最大块大小，则创建一个新块  
                    chunks.append(current\_chunk)   
                    current\_chunk = \[sentence\]   
                    current\_chunk\_emb = \[emb\]   
                    current\_chunk\_length = sentence\_length   \# 重置块长度  
                else :   
                    \# 否则，将句子添加到当前块  
                    current\_chunk.append(sentence)   
                    current\_chunk\_emb.append(emb)   
                    current\_chunk\_length += sentence\_length   \# 更新块长度  
            else :   
                current\_chunk.append(sentence)   
                current\_chunk\_emb = \[emb\]   
                current\_chunk\_length = sentence\_length   \# 设置初始块长度  
      
        \# 添加最后一个块  
        if current\_chunk:   
            chunks.append(current\_chunk)   
      
        return chunks   
      
    \# 应用句子拆分  
    sentence = split\_into\_sentences(text\_data)   
      
    \# 获取句子嵌入  
    embeddings = get\_embeddings(sentences)   
      
    \# 根据嵌入形成块  
    chunks = form\_chunks(sentences, embeddings, chunk\_size=chunk\_size)   
      
    return chunks

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7F3ibC1TuZNibrUOgfHibkqSwolUx84A69G3Fsk8XR6oSpG6vzsWY3cmNEw/640?wx_fmt=png&from=appmsg)

embedding\_splitter 的输出

  

6\. 施事分块
--------

我们的嵌入分块应该更接近于使用所创建嵌入的余弦相似度来拆分数据。虽然这种方法效果很好，但我们有一个主要缺点：它不理解文本的语义。“我喜欢你”与“我_喜欢_你”在“喜欢”上带有讽刺意味，这两个句子将具有相同的嵌入，因此在计算时将对应于相同的余弦距离。这就是 Agentic（或基于 LLM）的分块派上用场的地方。它分析内容以根据独立性和语义连贯性在逻辑上识别要打破的点。

def  agentic\_chunking ( text\_data ):   
    from langchain\_openai import AzureChatOpenAI   
    from langchain.prompts import PromptTemplate   
    from langchain   
    llm = AzureChatOpenAI(model= "gpt-4o" ,   
                           api\_version= "2023-03-15-preview" ,   
                           verbose= True ,   
                           temperature= 1 )   
    prompt = """我在下面提供一份文档。  
    请将文档拆分为保持语义连贯性的块，并确保每个块代表完整且有意义的信息单元。  
    每个块都应该独立存在，保留上下文和含义，而不将关键思想拆分为多个块。  
    利用您对内容结构、主题和流程的理解来识别文本中的自然断点。  
    确保没有一个块超过 1000 个字符的长度，并优先将相关概念或部分放在一起。  
  
    不要修改文档，只需拆分为块并将它们作为字符串数组返回，其中每个字符串都是文档的一个块。  
    返回整本书而不是不要在某些句子之间停留。  
  
    文档：  
    {document}   
    “”“  
  
     prompt\_template = PromptTemplate.from\_template（prompt）  
  
    chain = prompt\_template | llm   
  
    result = chain.invoke（{ “document”：text\_data}）  
    返回结果

评估
==

我们将在即将发布的文章中介绍 RAG 评估技术；在这篇文章中，我们将看到RAGAS定义的两个指标、`context_precision`和`context_relevance`，它们决定了我们的分块策略的执行情况。

> 上下文准确率是一种指标，用于评估上下文中存在的所有基本事实相关项是否排名较高。理想情况下，所有相关块都必须出现在最高排名中。此指标使用问题、基本事实和上下文计算得出，值介于 0 到 1 之间，分数越高，准确率越高。
> 
> 上下文相关性衡量检索到的上下文的相关性，根据问题和上下文计算得出。值在 (0, 1) 范围内，值越高，相关性越高。

在下一篇文章中，我们将讨论代理分裂方法之一的提案检索，并计算所有策略的 RAGAS 指标。

结论
==

在本文中，我们介绍了为什么需要分块，并形成了构建一些策略及其实现以及一些知名库中相应代码的直觉。这些只是基本的分块策略，尽管每天都有越来越多的新策略被发明出来，以使更好的检索变得更好。

  

[阅读原文](javascript:;)