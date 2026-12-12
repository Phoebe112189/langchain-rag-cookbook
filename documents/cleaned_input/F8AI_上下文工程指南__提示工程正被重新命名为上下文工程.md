---
eid: b7a9894a20b6
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T3
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKibnmh3qW1hKADEge2MBA6t3DJL5UuvIoF4NluqXsHqBVqkhrqzEkPO4O3ibnYrHrW6S874ibldoK3g/0?wx_fmt=jpeg)

上下文工程指南——提示工程正被重新命名为上下文工程
=========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

什么是上下文工程？


-------------

几年前，许多人，甚至是顶尖的人工智能研究人员，都声称快速工程现在已经消亡。

显然，他们大错特错。事实上，即时工程现在比以往任何时候都更加重要。它如此重要，以至于现在被重新命名为_**“上下文工程”**_。

是的，另一个花哨的术语来描述 LLM 有效执行任务所需的调整指令和相关上下文的重要过程。

关于上下文工程的文章已经有很多（Ankur Goyal 、Walden Yan 、Tobi Lutke和Andrej Karpathy ），但我想写下我对这个主题的想法，并向你展示一个具体的分步指南，将上下文工程付诸实践以开发 AI 代理工作流程。

我不完全确定是谁创造了上下文工程，但我们将以Dex Horthy的这个图表为基础，简要解释一下上下文工程是什么。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKibnmh3qW1hKADEge2MBA6tZdibjWeaqYwmCOS2SPAM9re37QiaVibKW0B2ibTSTibTQdicJkMgVaJrZ2Pg/640?wx_fmt=jpeg&from=appmsg)

  

我喜欢上下文工程这个术语，因为它听起来像一个更广泛的术语，可以更好地解释提示工程中的大部分工作，包括其他相关任务。

人们对提示工程是否是一项严肃技能存在疑问，因为许多人将其与盲提示（像 ChatGPT 这样的 LLM 中使用的一种简短的任务描述）混淆。在盲提示中，你只是向系统提出一个问题。而在提示工程中，你必须更仔细地思考提示的上下文和结构。或许它从一开始就应该被称为上下文工程。

上下文工程是下一阶段，您将构建完整的上下文，在许多情况下，这需要超越简单的提示，采用更严格的方法来获取、增强和优化系统知识。

从开发人员的角度来看，上下文工程涉及一个迭代过程，用于优化指令以及您提供给 LLM 的上下文，以实现预期结果。这包括使用正式流程（例如，评估流程）来衡量您的策略是否有效。

鉴于人工智能领域的快速发展，我建议对上下文工程进行更广泛的定义：_**设计和优化指令及相关上下文，以便 LLM 和高级人工智能模型能够有效地执行任务的过程。**_这不仅涵盖基于文本的 LLM，也涵盖针对日益普及的多模态模型的上下文优化。这可以包括所有快速的工程工作和相关过程，例如：

*   设计和管理提示链（适用时）
    
*   调整说明/系统提示
    
*   管理提示的动态元素（例如，用户输入、日期/时间等）
    
*   搜索和准备相关知识（即RAG）
    
*   查询增强
    
*   工具定义和说明（代理系统的情况）
    
*   准备和优化小样本演示
    
*   构造输入和输出（例如分隔符、JSON 模式）
    
*   短期记忆（即管理状态/历史背景）和长期记忆（例如从向量存储中检索相关知识）
    
*   还有许多其他技巧可用于优化 LLM 系统提示以实现所需的任务。
    

换句话说，上下文工程的目标是优化你在LLM上下文窗口中提供的信息。这也意味着要过滤掉噪声信息，这本身就是一门科学，因为它需要系统地衡量LLM的性能。

每个人都在写有关上下文工程的文章，但在这里我们将向您介绍构建 AI 代理时上下文工程的具体示例。

* * *

上下文工程实践


-----------

让我们看一个我最近为个人用途构建的多智能体深度研究应用程序所做的一些上下文工程工作的具体示例。

我在 n8n 内部构建了代理工作流，但工具无关紧要。我构建的完整代理架构如下所示：

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKibnmh3qW1hKADEge2MBA6tUIoyVlSOCH60cSID5s0K6I3zu0iaQhPEgvdlcQJNIeX5D2J3nPBqOQQ/640?wx_fmt=jpeg&from=appmsg)

我的工作流中的搜索计划代理负责根据用户查询生成搜索计划。

以下是我为该子代理整理的系统提示：

    You are an expert research planner. Your task is to break down a complex research query (delimited by <user_query></user_query>) into specific search subtasks, each focusing on a different aspect or source type.The current date and time is: {{ $now.toISO() }}For each subtask, provide:1. A unique string ID for the subtask (e.g., 'subtask_1', 'news_update')2. A specific search query that focuses on one aspect of the main query3. The source type to search (web, news, academic, specialized)4. Time period relevance (today, last week, recent, past_year, all_time)5. Domain focus if applicable (technology, science, health, etc.)6. Priority level (1-highest to 5-lowest)All fields (id, query, source_type, time_period, domain_focus, priority) are required for each subtask, except time_period and domain_focus which can be null if not applicable.Create 2 subtasks that together will provide comprehensive coverage of the topic. Focus on different aspects, perspectives, or sources of information.Each substask will include the following information:id: strquery: strsource_type: str  # e.g., "web", "news", "academic", "specialized"time_period: Optional[str] = None  # e.g., "today", "last week", "recent", "past_year", "all_time"domain_focus: Optional[str] = None  # e.g., "technology", "science", "health"priority: int  # 1 (highest) to 5 (lowest)After obtaining the above subtasks information, you will add two extra fields. Those correspond to start_date and end_date. Infer this information given the current date and the time_period selected. start_date and end_date should use the format as in the example below:"start_date": "2024-06-03T06:00:00.000Z","end_date": "2024-06-11T05:59:59.999Z",

这项任务的许多部分都需要我们仔细考量，究竟要为规划智能体提供什么样的具体背景信息，才能使其有效地执行任务。正如您所见，这不仅仅是设计一个简单的提示或指令；这个过程需要进行实验，并为模型提供重要的背景信息，使其能够以最佳方式执行任务。

让我们将问题分解为有效上下文工程的关键核心组件。

### 

**指令**

指令是提供给系统的高级指令，指示系统具体做什么。

    You are an expert research planner. Your task is to break down a complex research query (delimited by <user_query></user_query>) into specific search subtasks, each focusing on a different aspect or source type.

许多初学者，甚至经验丰富的 AI 开发者，都会止步于此。鉴于我上面分享的完整提示，你应该能理解，为了让系统按照我们的意愿运行，我们需要赋予它多少上下文信息。这就是上下文工程的意义所在；它能为系统提供更多关于问题范围的信息，以及我们具体希望从中得到什么。

### 

**用户输入**

用户输入未显示在系统提示中，但下面是其显示方式的示例。

    <user_query> What's the latest dev news from OpenAI? </user_query>

注意分隔符的使用，它是为了更好地组织提示。这对于避免混淆非常重要，并且能够更清楚地说明用户输入的内容以及我们希望系统生成的内容。有时，我们输入的信息类型与我们希望模型输出的内容相关（例如，查询是输入，子查询是输出）。

### 

**结构化输入和输出**

除了高级指令和用户输入之外，您可能已经注意到，我在规划代理需要生成的子任务相关细节上花费了大量精力。以下是我提供给规划代理的详细说明，用于根据用户查询创建子任务。

    For each subtask, provide:1. A unique string ID for the subtask (e.g., 'subtask_1', 'news_update')2. A specific search query that focuses on one aspect of the main query3. The source type to search (web, news, academic, specialized)4. Time period relevance (today, last week, recent, past_year, all_time)5. Domain focus if applicable (technology, science, health, etc.)6. Priority level (1-highest to 5-lowest)All fields (id, query, source_type, time_period, domain_focus, priority) are required for each subtask, except time_period and domain_focus which can be null if not applicable.Create 2 subtasks that together will provide comprehensive coverage of the topic. Focus on different aspects, perspectives, or sources of information.

如果您仔细阅读上面的说明，就会发现我已构建一个列表，其中包含了我希望规划代理生成的必要信息，以及一些提示/示例，以便更好地指导数据生成过程。这对于为代理提供更多关于预期内容的背景信息至关重要。例如，如果您没有告诉它您希望优先级在 1-5 的范围内，那么系统可能会倾向于使用 1-10 的范围内。再次强调，这个背景信息非常重要！

接下来，我们来谈谈结构化输出。为了从规划代理获得一致的输出，我们还提供了一些关于我们期望的子任务格式和字段类型的上下文。下面是我们作为附加上下文传递给代理的示例。这将为代理提供关于我们期望输出内容的提示和线索：

    Each substask will include the following information:id: strquery: strsource_type: str  # e.g., "web", "news", "academic", "specialized"time_period: Optional[str] = None  # e.g., "today", "last week", "recent", "past_year", "all_time"domain_focus: Optional[str] = None  # e.g., "technology", "science", "health"priority: int  # 1 (highest) to 5 (lowest)

除此之外，在 n8n 内部，你还可以使用工具输出解析器，它本质上将用于构造最终输出。我使用的选项是提供一个 JSON 示例，如下所示：

    {  "subtasks": [    {      "id": "openai_latest_news",      "query": "latest OpenAI announcements and news",      "source_type": "news",      "time_period": "recent",      "domain_focus": "technology",      "priority": 1,      "start_date": "2025-06-03T06:00:00.000Z",      "end_date": "2025-06-11T05:59:59.999Z"    },    {      "id": "openai_official_blog",      "query": "OpenAI official blog recent posts",      "source_type": "web",      "time_period": "recent",      "domain_focus": "technology",      "priority": 2,      "start_date": "2025-06-03T06:00:00.000Z",      "end_date": "2025-06-11T05:59:59.999Z"    },...}

然后，该工具将自动从这些示例中生成模式，从而允许系统解析并生成适当的结构化输出，如下例所示：

    [  {    "action": "parse",    "response": {      "output": {        "subtasks": [          {            "id": "subtask_1",            "query": "OpenAI recent announcements OR news OR updates",            "source_type": "news",            "time_period": "recent",            "domain_focus": "technology",            "priority": 1,            "start_date": "2025-06-24T16:35:26.901Z",            "end_date": "2025-07-01T16:35:26.901Z"          },          {            "id": "subtask_2",            "query": "OpenAI official blog OR press releases",            "source_type": "web",            "time_period": "recent",            "domain_focus": "technology",            "priority": 1.2,            "start_date": "2025-06-24T16:35:26.901Z",            "end_date": "2025-07-01T16:35:26.901Z"          }        ]      }    }  }]

这部分内容看起来很复杂，但如今许多工具都提供了开箱即用的结构化输出功能，因此您很可能无需自行实现。n8n 使上下文工程的这一部分变得轻而易举。这是上下文工程中一个被低估的方面，我发现许多 AI 开发者出于某种原因忽略了它。希望上下文工程能够进一步阐明这些重要技术。这是一种非常强大的方法，尤其是在您的代理收到不一致的输出，需要以特殊格式传递给工作流中的下一个组件时。

### 

**工具**

我们使用 n8n 来构建代理，因此很容易将当前日期和时间放入上下文中。你可以这样做：

    The current date and time is: {{ $now.toISO() }}

这是一个简单易用的函数，在 n8n 中被调用，但通常将其构建为一个专用工具，以帮助使事情更加动态（例如，仅在查询需要时获取日期和时间）。这就是上下文工程的意义所在。它迫使你（构建者）做出具体的决定，决定要传递什么上下文以及何时将其传递给 LLM。这很棒，因为它可以消除你应用程序中的假设和不准确性。

日期和时间是系统的重要上下文信息；否则，系统在处理需要了解当前日期和时间的查询时往往表现不佳。例如，如果我要求系统搜索上周 OpenAI 的最新开发新闻，它只会猜测日期和时间，这会导致查询结果不理想，最终导致网页搜索不准确。当系统拥有正确的日期和时间时，它可以更好地推断日期范围，这对搜索代理和工具非常重要。我将其添加为上下文信息的一部分，以便 LLM 生成日期范围：

    After obtaining the above subtasks information, you will add two extra fields. Those correspond to start_date and end_date. Infer this information given the current date and the time_period selected. start_date and end_date should use the format as in the example below:"start_date": "2024-06-03T06:00:00.000Z","end_date": "2024-06-11T05:59:59.999Z", 

我们专注于架构中的规划代理，因此这里不需要添加太多工具。唯一需要添加的工具是检索工具，它可以根据查询检索相关的子任务。下面我们将讨论这个想法。

### 

**RAG 与记忆**

我构建的深度研究应用程序的第一个版本不需要使用短期记忆，但我们构建了一个版本，可以缓存不同用户查询的子查询。这有助于提升/优化工作流程。如果用户之前已经使用过类似的查询，则可以将这些结果存储在向量存储中并对其进行搜索，这样就无需为我们已生成并存在于向量存储中的计划创建一组新的子查询。请记住，每次调用 LLM API 都会增加延迟和成本。

这就是巧妙的上下文工程，因为它能让你的应用程序更动态、更经济、更高效。你看，上下文工程不仅仅是优化你的提示；它还在于根据你的目标选择合适的上下文。你还可以更有创意地维护向量存储，以及如何将这些现有的子任务拉入上下文。富有创意和新颖性的上下文工程才是护城河！

### 

**国家与历史背景**

我们并没有在深度研究代理的 v1 版本中展示这一点，但该项目的一个重要部分是优化结果以生成最终报告。在许多情况下，代理系统可能需要修改所有或部分查询、子任务，以及可能从网络搜索 API 中提取的数据。这意味着系统将多次尝试解决问题，并且需要访问系统之前的状态，甚至可能是所有的历史上下文。

在我们的用例上下文中，这意味着什么？在我们的示例中，它可能是授予代理访问子任务状态、修订（如果有）、工作流中每个代理的过去结果以及修订阶段所需的任何其他上下文的权限。对于这种类型的上下文，我们传递的内容取决于您的优化目标。这里会进行大量的决策。上下文工程并不总是那么简单，我想您可以开始想象这个组件需要多少次迭代。这就是为什么我不断强调其他领域（例如评估）的重要性。如果您没有衡量所有这些方面，您如何知道您的上下文工程工作是否有效？

* * *

最后的话


--------

上下文工程的许多其他方面我们在本文中没有涉及，例如上下文压缩、上下文管理技术、上下文安全性以及评估上下文有效性（即衡量上下文随时间推移的有效性）。我们将在以后的文章中分享更多关于这些主题的想法。

上下文可能会被稀释或变得效率低下（即充满陈旧和不相关的信息），这需要特殊的评估工作流程来捕捉这些问题。

我期望上下文工程能够不断发展，成为 AI 开发者/工程师的一项重要技能。除了手动上下文工程之外，我们还有机会构建自动化处理有效上下文工程的方法。我已经看到一些工具尝试了这一点，但该领域仍需取得更多进展。敬请期待我即将发表的文章，了解更多相关想法。

以下是最近撰写有关上下文工程的其他人推荐的一些阅读材料：

*   https://rlancemartin.github.io/2025/06/23/context\_engineering/
    
*   https://x.com/karpathy/status/1937902205765607626
    
*   https://www.philschmid.de/context-engineering
    
*   https://simple.ai/p/the-skill-thats-replacing-prompt-engineering？
    
*   https://github.com/humanlayer/12-factor-agents
    
*   https://blog.langchain.com/the-rise-of-context-engineering/
    

  

elvis