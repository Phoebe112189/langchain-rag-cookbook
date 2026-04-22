---
eid: c01b3957d102
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7Fq9JBTr7HkMlnzN2JiaQIA2HrwnXBibDOBfWfI6Tboib8Yk8NoNcG2NE6g/0?wx_fmt=jpeg)

RAG 驱动应用程序中的路由 ---- 根据查询意图引导应用程序流程
==================================

萨米·马阿梅里 萨米·马阿梅里 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

根据用户查询的意图在 RAG 应用程序内路由控制流可以帮助我们创建更有用、更强大的基于检索增强生成 (RAG) 的应用程序。

我们希望用户能够与之交互的数据可能来自各种各样的来源，例如报告、文档、图像、数据库和第三方系统。对于基于业务的 RAG 应用程序，我们可能还希望用户能够与业务中各个领域的信息进行交互，例如来自销售、订购和会计系统的信息。

由于数据源种类繁多，信息的存储方式以及我们与之交互的方式也可能多种多样。有些数据可能存储在向量存储中，有些存储在 SQL 数据库中，有些则需要通过 API 调用来访问，因为它们位于第三方系统中。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FMBKht8ianzhnTaJR5VeHEbuTxiaxwXfqOTVJesXsOqNko5ibcWlBKIicqQ/640?wx_fmt=png&from=appmsg)

RAG 系统根据查询意图路由到不同的数据源

也可以为相同但不同的数据设置不同的向量存储，并针对不同的查询类型进行优化。例如，可以设置一个向量存储来回答摘要类型的问题，另一个向量存储来回答特定的定向类型的问题。

我们可能还希望根据问题路由到不同的组件类型。例如，我们可能希望将查询传递给 Agent、VectorStore，或者直接传递给 LLM 进行处理，所有这些都取决于问题的性质

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FibQHR0kfpe2lkxicjM4U93YAfefUoQRUW5vMx2uoaSic1QVMTlKCF3JlA/640?wx_fmt=png&from=appmsg)

根据用户的查询路由到不同的组件类型

我们甚至可能希望根据所问的问题定制提示模板。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7Fr9GTVLxiaTXnToJicWjdnwYhYw4yvzgEibvvEvticGPXcDS4U3c3guvy6w/640?wx_fmt=png&from=appmsg)

根据用户查询通过不同的提示模板进行路由

总而言之，我们想要改变和引导用户查询流程的原因有很多。我们的应用程序试图满足的用例越多，我们在整个应用程序中就越有可能有路由要求。

路由器本质上只是 If/Else 语句，我们可以使用它们来指导查询的控制流。

然而，它们有趣的地方在于，它们需要根据自然语言输入做出决策。所以我们正在寻找基于自然语言描述的离散输出。

而且由于许多路由逻辑都是基于使用 LLM 或机器学习算法，而这些算法本质上是非确定性的，因此我们无法保证路由器始终会 100% 做出正确的选择。此外，我们不太可能预测进入路由器的所有不同查询变体。但是，使用最佳实践和一些测试，我们应该能够使用路由器来帮助创建更强大的 RAG 应用程序。

自然语言路由器
=======

我们将在这里探讨我发现的一些由不同的 RAG 和 LLM 框架和库实现的自然语言路由器。

*   LLM 完成路由器
    
*   LLM 函数调用路由器
    
*   语义路由器
    
*   零样本分类路由器
    
*   语言分类路由器
    

下图描述了这些路由器，以及可以找到它们所在的框架/包。

该图还包括逻辑路由器，我将其定义为基于离散逻辑工作的路由器，例如针对字符串长度、文件名、整数值等的条件。换句话说，它们不是基于理解自然语言查询的意图

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FE4waB4mIk8uOxggmM9QV6P9fWibn4GibVJymtJic8n3amXBP2LVQzujNw/640?wx_fmt=png&from=appmsg)

不同类型的自然语言路由器

让我们更详细地探讨一下这些路由器

LLM 路由器
=======

它们利用 LLM 的决策能力根据用户的查询选择路线。

LLM 完成路由器
---------

这些使用 LLM 完成调用，要求 LLM 从您传递给其提示的单词选项列表中返回最能描述查询的单个单词。然后可以将该单词用作 If/Else 条件的一部分来控制应用程序流程。

这就是LlamaIndex 的LLM 选择器路由器的工作方式。这也是LangChain文档中给出的路由器示例。

让我们看一个基于 LangChain 文档中提供的代码示例，以便更清楚地了解这一点。如您所见，在 LangChain 中自行编写其中一个代码非常简单。

from langchain\_anthropic import ChatAnthropic  
from langchain\_core.output\_parsers import StrOutputParser  
from langchain\_core.prompts import PromptTemplate  
  
\# Set up the LLM Chain to return a single word based on the query,  
\# and based on a list of words we provide to it in the prompt template  
llm\_completion\_select\_route\_chain = (  
        PromptTemplate.from\_template("""  
Given the user question below, classify it as either  
being about \`LangChain\`, \`Anthropic\`, or \`Other\`.  
  
Do not respond with more than one word.  
  
<question>  
{question}  
</question>  
  
Classification:"""  
                                     )  
        | ChatAnthropic(model\_name="claude-3-haiku")  
        | StrOutputParser()  
)  
  
  
\# We setup an IF/Else condition to route the query to the correct chain   
\# based on the LLM completion call above  
def route\_to\_chain(route\_name):  
    if "anthropic" == route\_name.lower():  
        return anthropic\_chain  
    elif "langchain" == route\_name.lower():  
        return langchain\_chain  
    else:  
        return general\_chain  
  
...  
  
\# Later on in the application, we can use the response from the LLM  
\# completion chain to control (i.e route) the flow of the application   
\# to the correct chain via the route\_to\_chain method we created  
route\_name = llm\_completion\_select\_route\_chain.invoke(user\_query)  
chain = route\_to\_chain(route\_name)  
chain.invoke(user\_query)

LLM 函数调用路由器
-----------

这利用了 LLM 的函数调用能力来选择要遍历的路线。不同的路线在 LLM 函数调用中设置为具有适当描述的函数。然后，根据传递给 LLM 的查询，它能够返回正确的函数（即路线），供我们采用。

这就是Pydantic Router在 LlamaIndex 中的工作方式。这也是大多数代理选择正确工具的工作方式。它们利用 LLM 的函数调用能力，根据用户的查询为作业选择正确的工具。

语义路由器
=====

这种路由器类型利用嵌入和相似性搜索来选择最佳遍历路线。

每条路由都有一组与之关联的示例查询，这些查询将被嵌入并存储为向量。传入的查询也会被嵌入，并针对来自路由器的其他示例查询进行相似性搜索。选择与查询最接近的路由。

事实上，有一个名为semantic-router 的Python 包可以做到这一点。让我们看一些实现细节，以更好地了解整个过程的工作原理。这些示例直接来自该库的 GitHub 页面。

让我们设置两个路线，一个用于询问政治问题，另一个用于询问一般的闲聊类型问题。对于每个路线，我们分配一个问题列表，这些问题通常会被问到以触发该路线。这些示例查询称为_话语_。这些话语将被嵌入，以便我们可以使用它们针对用户的查询进行相似性搜索。

from semantic\_router import Route  
  
\# we could use this as a guide for our chatbot to avoid political  
\# conversations  
politics = Route(  
    name="politics",  
    utterances=\[  
        "isn't politics the best thing ever",  
        "why don't you tell me about your political opinions",  
        "don't you just love the president",  
        "they're going to destroy this country!",  
        "they will save the country!",  
    \],  
)  
  
\# this could be used as an indicator to our chatbot to switch to a more  
\# conversational prompt  
chitchat = Route(  
    name="chitchat",  
    utterances=\[  
        "how's the weather today?",  
        "how are things going?",  
        "lovely weather today",  
        "the weather is horrendous",  
        "let's go to the chippy",  
    \],  
)  
  
\# we place both of our decisions together into single list  
routes = \[politics, chitchat\]

我们指定 OpenAI 作为编码器，尽管任何嵌入库都可以使用。接下来我们使用路由器和编码器创建路由层。

encoder = OpenAIEncoder()  
  
from semantic\_router.layer import RouteLayer  
  
route\_layer = RouteLayer(encoder=encoder, routes=routes)

然后，当我们对路由器层应用查询时，它会返回应该用于查询的路由

route\_layer("don't you love politics?").name  
\# -> 'politics'

因此，再次总结一下，此语义路由器利用嵌入和相似性搜索，使用用户的查询来选择最佳的遍历路线。此路由器类型应该比其他基于 LLM 的路由器更快，因为它只需要处理一个索引查询，而其他类型则需要调用 LLM。

零样本分类路由器
========

“零样本文本分类是自然语言处理中的一项任务，其中模型在一组带标签的示例上进行训练，但随后能够对来自以前未见过的类别的新示例进行分类”。这些路由器利用零样本分类模型从您传递给路由器的一组预定义标签中为一段文本分配标签。

示例： Haystack 中的ZeroShotTextRouter ，它利用了 Hugging Face 的 Zero Shot Classification 模型。查看此处的源代码，了解奇迹发生的地方。

语言分类路由器
=======

这种类型的路由器能够识别查询所用的语言，并据此路由查询。如果您的应用程序需要某种多语言解析功能，则非常有用。

示例： Haystack 的 TextClassificationRouter。它利用 langdetect python 库来检测文本的语言，该库本身使用朴素贝叶斯算法来检测语言。

关键字路由器
======

LlamaIndex 联合创始人 Jerry Liu 撰写的有关 RAG 应用程序内部路由的文章除其他选项外，还提出了一个关键字路由器，该路由器会尝试通过在查询和路由列表之间匹配关键字来选择路由。

这个关键字路由器也可以由 LLM 驱动，以识别关键字，或者由其他关键字匹配库驱动。我找不到任何实现此路由器类型的包

逻辑路由器
=====

这些使用针对变量的逻辑检查，例如字符串长度、文件名和值比较来处理如何路由查询。它们与编程中使用的典型 If/Else 条件非常相似。

换句话说，它们不需要理解自然语言查询的意图，而可以根据现有的离散变量做出选择。

示例：来自 HayStack的ConditionalRouter和FileTypeRouter。

代理与路由器
======

乍一看，路由器和代理之间确实有很多相似之处，而且可能很难区分它们的区别。

之所以存在相似之处，是因为代理确实将路由作为其流程的一部分。它们使用路由机制来选择用于工作的正确工具。它们通常利用函数调用来选择正确的工具，就像上面描述的LLM 函数调用路由器一样。

然而，路由器是比代理更简单的组件，通常仅执行将任务路由到正确位置的“简单”工作，而不是执行与该任务相关的任何逻辑或处理。

另一方面，代理通常负责处理逻辑，包括管理他们有权访问的工具所做的工作。

结论
==

我们在这里介绍了目前在不同的 RAG 和 LLM 框架和包中发现的一些不同的自然语言路由器。

随着时间的推移，围绕路由的概念、包和库肯定会不断增加。在构建 RAG 应用程序时，您会发现，在不久的将来，路由功能对于构建对用户有用的应用程序来说确实是必不可少的。

路由器是这些基本构建块，允许您将自然语言请求路由到应用程序的正确位置，以便尽可能地满足用户的查询。