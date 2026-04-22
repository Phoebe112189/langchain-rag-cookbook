---
eid: 0c037bbd7479
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:25'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLDjxbiaUfMmA5g3FGHBOxw9tvd5Bjrs8ehbFzdZV9R6ctURia9pF0bpoWRWPyCDq74t20peS9R9fYQ/0?wx_fmt=jpeg)

如何为 RAG 应用程序和 AI 代理添加记忆
=======================

3rdSon 3rdSon [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDjxbiaUfMmA5g3FGHBOxw9YVz52CRmPTz6ibgpHrzSY7G95Qf7YNoQMATjFDNus9cm0pF2QW3jibCg/640?wx_fmt=png&from=appmsg)

  

在过去 5 个月的某个时候，我构建了一个 RAG 应用程序，在构建完这个 RAG 应用程序后，我意识到在将其投入生产之前需要为其添加记忆。我上 YouTube 搜索视频，但找不到任何有意义的内容。我看了一些视频，但这些视频并不是关于向生产就绪的 RAG 应用程序添加持久记忆。他们只谈到了向 RAG 应用程序添加记忆存储，这不适合全尺寸应用程序。

就在那时，我意识到我需要自己弄清楚事情并写一篇好文章，指导读者了解向 RAG 应用程序或 AI 代理添加记忆所需的思维过程和步骤。

> 快速提示：如果您使用Streamlit进行构建，则可以按照本教程找到向 Streamlit 应用程序添加记忆的简单方法。

> 先决条件：
> 
> 1\. 在开始讨论之前，我想相信你已经知道 RAG 是什么以及为什么需要它。 如果你不熟悉这个概念，你可以 在这里阅读更多相关信息。
> 
> 2\. 我也想相信你已经知道如何构建 RAG 应用程序。如果你想学习如何构建 RAG 应用程序，你可以关注我之前的文章。
> 
> 3\. 在本教程中，我使用 MongoDB 作为我的传统数据库，使用 Langchain 作为我的 LLM 框架，使用 OpenAI GPT 3.5turbo 作为我的 LLM。但是，一旦您了解了工作流程，您就可以使用您选择的任何技术。
> 
> 4\. 接下来是`pip install`下面的库。

openai  
python-dotenv   
langchain-openai  
pymongo

现在您可以开始了
========

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLDjxbiaUfMmA5g3FGHBOxw9u8UHcD4ttaf3ndoaoicKlKpNClsTDSF0R4jVRpnUGfsgaC4oeJB6tSA/640?wx_fmt=png&from=appmsg)

  

什么是记忆？为什么 RAG 应用程序和 AI 代理需要它们？
==============================

我们以 ChatGPT 为例。当你问 ChatGPT 一个问题，例如“谁是现任美国总统？”时，它会告诉你“乔·拜登”，然后如果你进一步问“他多大了？”，ChatGPT 会告诉你“88”。

现在，问题是：“ChatGPT 如何能够将第二个问题与第一个问题联系起来，并在你提出的问题不那么具体的情况下给出你需要的答案？”这个问题的简单答案就是记忆的存在。

就像人类可以轻松地回忆过去的经历或问题一样，ChatGPT 也具有记忆功能，这可以帮助它知道你何时询问与前一个问题相关的问题。

> 在我最简单的定义中，对于 RAG 和 AI 代理，记忆或向 RAG 应用程序添加记忆意味着让 AI 代理能够从以前的问题中做出推断，并根据新问题、以前的问题和以前的答案为您提供新的答案。

现在你已经知道了什么是记忆，那么问题是：

如何向我的 RAG 或 AI 代理添加记忆？
======================

这是我提出的概念。

人类之所以有记忆，是因为都有储存信息的大脑，人可以根据大脑储存的信息（数据）来回答问题、做出决策。

因此，为了在构建 AI 代理或 RAG 应用程序时实现这一点，您还需要通过以下内容为 RAG 应用程序提供大脑：

> 1.数据库（用于存储用户的问题、人工智能的答案、聊天ID、用户的电子邮件等）
> 
> 2\. 每当有新问题提出时，检索用户先前问题的功能
> 
> 3\. 使用 LLM 检查当前问题是否与前一个问题相关的函数。如果相关，它将使用当前问题和之前的问题创建一个新的独立问题。这个问题现在将被嵌入并发送到矢量数据库或 AI 代理，具体取决于您正在构建的内容。  
> 但如果当前问题与过去的问题无关，它将按原样发送问题。

1.创建用于存储用户问题和AI答案的数据库
=====================

下面，我曾经`pymongo`创建了一个 Mongo 数据库，以便您了解您需要的字段类型。

from pymongo import MongoClient  
from datetime import datetime  
from bson.objectid import ObjectId  
  
\# Connect to MongoDB (modify the URI to match your setup)  
client = MongoClient("mongodb://localhost:27017/")  
db = client\["your\_database\_name"\] # The name of your database  
collection = db\["my\_ai\_application"\] # The name of the collection  
  
\# Sample document to be inserted  
document = {  
    "\_id": ObjectId("66c990f566416e871fdd0b43"),  # you can omit this to auto-generate  
    "question": "Who is the President of America?",  
    "email": "[\[email protected\]](/cdn-cgi/l/email-protection)",  
    "response": "The current president of the United States is Joe Biden.",  
    "chatId": "52ded9ebd9ac912c8433b699455eb655",  
    "userId": "6682632b88c6b314ce887716",  
    "isActive": True,  
    "isDeleted": False,  
    "createdAt": datetime(2024, 8, 24, 7, 51, 17, 503000),  
    "updatedAt": datetime(2024, 8, 24, 7, 51, 17, 503000)  
}  
  
\# Insert the document into the collection  
result = collection.insert\_one(document)  
print(f"Inserted document with \_id: {result.inserted\_id}")

> 在上面的代码中，我使用 创建了一个 MongoDB 连接`MongoClient`，并连接到 MongoDB 中的指定数据库和集合。然后，我定义了一个示例文档，其中包含`question`、`email`、`response`、`chatId`和 等字段`userId`，以及`isActive`、`isDeleted`、`createdAt`和 等元数据字段，`updatedAt`以跟踪每个条目的状态和时间戳。
> 
> 该`_id`字段使用 分配`ObjectId`，您可以省略它以让 MongoDB 自动生成它。`insert_one(document)`调用 时，文档将插入到`my_ai_application`集合中，MongoDB 将返回`_id`文档的唯一值，并打印该值以确认插入。
> 
> 确保您更改您的连接凭据和其他特定信息。

现在您已经创建了数据库，并且了解了数据库中需要的字段类型，现在让我们看看如何使用数据库来创建记忆。

2\. 创建一个函数，在用户提出新问题时检索用户先前的问题
=============================

下面，我们将定义一个函数，使用用户的`email`和`chat_id.`

from pymongo import MongoClient  
from datetime import datetime  
from bson.objectid import ObjectId  
  
\# Connect to MongoDB (modify the URI to match your setup)  
client = MongoClient("mongodb://localhost:27017/")  
db = client\["your\_database\_name"\] # The name of your database  
collection = db\["my\_ai\_application"\] # The name of the collection  
  
\# Sample document to be inserted  
document = {  
    "\_id": ObjectId("66c990f566416e871fdd0b43"),  # you can omit this to auto-generate  
    "question": "Who is the President of America?",  
    "email": "[\[email protected\]](/cdn-cgi/l/email-protection)",  
    "response": "The current president of the United States is Joe Biden.",  
    "chatId": "52ded9ebd9ac912c8433b699455eb655",  
    "userId": "6682632b88c6b314ce887716",  
    "isActive": True,  
    "isDeleted": False,  
    "createdAt": datetime(2024, 8, 24, 7, 51, 17, 503000),  
    "updatedAt": datetime(2024, 8, 24, 7, 51, 17, 503000)  
}  
  
\# Insert the document into the collection  
result = collection.insert\_one(document)  
print(f"Inserted document with \_id: {result.inserted\_id}")

> 您可以通过设置. 或来更改此项以从用户数据库中检索最后一个`five`甚至所有问题。`ten``.limit(5)``.limit(10)`
> 
> 但请注意：这些问题和新问题稍后仍将传递到系统提示中。因此，您需要确保不超过 LLM 的输入令牌大小。

现在您已经定义了一个从数据库检索过去问题的函数，您需要创建一个新函数，将当前问题与以前的问题进行比较，并在需要时创建一个独立的问题。

但如果新问题与之前的问题无关，它就会原封不动地推送用户的问题。

3\. 创建一个函数，通过将新问题与之前的问题进行比较来创建独立问题
==================================

下面我们将创建一个名为 的系统提示符`new_question_modifier`，然后在我们将要定义的函数中使用该系统提示符。  
正是这个系统提示符为我们进行了比较。

检查下面的代码以了解其工作原理。

from typing import List  
  
client = MongoClient("mongodb://localhost:27017/")  
db = client.your\_database\_name  
collection = db.my\_ai\_application  
\# no need to initialize this connection if you had already done it  
  
def get\_last\_three\_questions(email: str, chat\_id: str) -> List\[str\]:  
    """  
    Retrieves the last three questions asked by a user in a specific chat session.  
  
    Args:  
        email (str): The user's email address used to filter results.  
        chat\_id (str): The unique identifier for the chat session.  
  
    Returns:  
        List\[str\]: A list containing the last three questions asked by the user,  
                   ordered from most recent to oldest.  
    """  
    query = {"email": email, "chatId": chat\_id}  
    results = collection.find(query).sort("createdAt", -1).limit(3)  
    questions = \[result\["question"\] for result in results\]  
    return questions  
  
  
\# Call the function  
past\_questions = get\_last\_three\_questions("[\[email protected\]](/cdn-cgi/l/email-protection)", "52ded9ebd9ac912c8433b699455eb655")

`new_question_modifier`上述代码使用先前的问题、新问题和传递到 LLM（OpenAI）的问题创建了一个独立问题

> 但我所说的独立问题是什么意思呢？

> 独立问题是指 LLM 无需事先了解过去的对话即可理解的问题。  
> 让我举个例子来解释一下……
> 
> 假设您的第一个问题是“谁是美国总统？”，法学硕士回答“乔·拜登”，然后您问“他多大了？”
> 
> “他多大了？”这个问题不是一个独立的问题，因为如果不知道你在谈论谁，就没有人能够回答这个问题。
> 
> 那么上述函数的作用是：它将查看您的新问题“他多大了？”并将其与前一个问题“谁是美国总统？”进行比较。
> 
> 然后 LLM 会问自己，“最近的问题与过去的问题有关吗？”
> 
> 如果答案是肯定的，它现在会将这个新问题修改为“美国现任总统多大了？”或“乔·拜登多大了？”，然后返回这个新问题，以便将其嵌入并发送到向量数据库进行相似性搜索。
> 
> 但如果答案是否定的，它就会原封不动地传递您的问题。
> 
> 这种修改后的问题被称为独立问题，因为即使不知道之前的对话，任何人都可以理解它。
> 
> 我希望这是清楚的😁✌️

最后，在函数给出独立问题后，你现在可以将其发送到嵌入模型，然后从那里发送到向量存储进行相似性搜索

注意：所有这些步骤都必须在单个管道中，以便一个步骤的输出成为下一个步骤的输入，直到用户得到答案。我相信你明白我在说什么🤗

另外，不要忘记尝试不同的系统提示，了解哪种系统提示最适合您的用例。我在这里使用的系统提示只是一个示例，供您参考。