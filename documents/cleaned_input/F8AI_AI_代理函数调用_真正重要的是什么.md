---
eid: 182b474f873c
is_stale: false
matched_chains:
- packaging:ASE
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:14'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3TELOibia7N2EYUsHUdxYSqV11N0owVniaLaTicvqbYQVNg7OYD9Xtefc56A/0?wx_fmt=jpeg)

AI 代理函数调用：真正重要的是什么
==================

Craig Li 博士 Craig Li 博士 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

总结

_Agent的函数调用执行能力__很大程度上__依赖于底层模型。_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3TxLia0mRTgGlssoM9KPTK6xkqj2gFWf6ZcGJ1c2hIGMWK0VqgGRYutNA/640?wx_fmt=jpeg&from=appmsg)

LLM 函数调用概述
==========

对于大型语言模型 (LLM) 中的函数调用，模型根据输入提示准确响应函数调用请求的能力绝对至关重要。在我们的实验中，我们已经看到，在不同模型上测试相同的提示会导致截然不同的结果，这确实凸显了选择正确模型的重要性。

加州大学伯克利分校最近发布了一个函数调用排行榜，其中表现最好的 GPT-4 模型的准确率达到了85.65%（截至 2024 年 8 月 28 日）。

  

Berkeley 函数调用排行榜 V2（又名 Berkeley 工具调用排行榜 V2）
-------------------------------------------

### 探索伯克利函数调用排行榜（也称为伯克利工具调用排行榜）以查看 LLM 的……

gorilla.cs.berkeley.edu

  

这令人印象深刻，但说实话，它仍然没有满足我们的业务需求。

不幸的是，开发人员对 LLM 函数调用功能的控制有限。即使对 API 函数、参数名称和描述有精确的定义（通常由模型提供商提供详尽的文档），仍然存在挑战。

*   OpenAI的函数调用指南：OpenAI Platform
    
*   Google 的函数调用指南：Google Cloud Function Calling
    
*   Anthropic 的函数调用指南：工具使用（函数调用） — Anthropic
    

鉴于执行准确度仍然不够完美（如上所示，最高约为 85.65%），这种不准确性对于许多业务需求来说是不可接受的。这就是为什么当函数调用没有按计划进行时，制定后备策略如此重要。例如：

*   在客户服务场景中重定向至人工支持。
    
*   将 API 错误消息翻译成用户易于理解和操作的语言
    

在我们提出的多智能体框架的第 1 章中，我们讨论了如何设计一个智能体，使其能够完成足够具体的任务，从而表现良好。在本文中，我和我的同事Eisha坚持这一原则，并分享了我们对函数调用的实验，这是我们在最近的合作项目中作为概念验证 (PoC) 的一部分构建的。我们还将带您了解我们所说的_智能体开发生命周期_，涵盖从收集需求到创建由 AI 智能体驱动的聊天机器人的所有内容。我们希望您能与我们一起享受这段旅程。

需求与设计
=====

整个平台的需求相当大，因此我们试图将其分解为更小的领域和交付成果。一项具体任务是构建一个 API，让用户能够根据位置（从英国邮政编码开始）查找学校。为了使代理的任务足够具体，我们决定只使用一个函数。设计如下：

1.  包含学校及其地理位置的数据集。
    
2.  该函数利用地理位置在数据集中查找学校。
    
3.  一个 AI 代理，处理用户的学校搜索输入并调用函数来生成响应。
    

执行
==

我们从英国政府公共数据存储库获取数据集（例如学校数据和邮政编码到坐标数据），然后构建数据管道来处理所需数据。我们使用SQLMesh作为数据管道，使用DuckDB作为数据库。以下是管道谱系的一瞥：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3To5W79e5vSc0YwlicqHtLbGNT8pBJpniaZhylvGrhVGcae5IwibEbdsekw/640?wx_fmt=png&from=appmsg)

该功能很简单：给定邮政编码，我们将其转换为坐标，给定坐标，我们找到最近的学校并返回前 N 个结果。

from phi.tools import Toolkit  
 ...  
 class SchoolSearch(Toolkit):  
    ...  
    \# Function to find nearest schools  
    def find\_nearest\_schools(self, postcode: str, num\_neighbors: int = 5) -> dict:  
        """Runs a number of neighbor's schools which close to the postcode  
        Args:  
            postcode (str): the valid UK postcode  
            num\_neighbors (int): The number of schools will be returned, default to 5  
        Returns:  
            DataFrame: the output schools in a dict  
        """  
        logger.info(f'Function is called {postcode}, {num\_neighbors}')  
        file\_dir = Path(\_\_file\_\_).parent  
        db\_path = file\_dir / 'fact.duckdb'  
        with db.connect(str(db\_path.absolute())) as connection:  
            \# Get coordinates for the provided postcode  
            user\_coords = self.get\_coordinates\_from\_postcode(postcode, connection)  
            logger.info(f'coords {user\_coords}')  
            if user\_coords is None or user\_coords.empty:  
                return f"Cannot find school given postcode {postcode}"\# Handle case where postcode is not found  
            user\_lat = user\_coords.iloc\[0\]\['latitude'\]  
            user\_lon = user\_coords.iloc\[0\]\['longitude'\]  
            \# Get all school data  
            df = self.get\_all\_school\_data(connection)  
            \# Calculate distance for each school  
            df\['distance'\] = df.apply(lambda row: self.haversine(user\_lat, user\_lon, row\['latitude'\], row\['longitude'\]), axis=1)  
            \# Sort by distance and get the top N nearest schools  
            nearest\_schools = df.sort\_values(by='distance').head(num\_neighbors)  
            return nearest\_schools.to\_json(orient='records')

为了创建代理，这里我们使用了PhiData

from phi.assistant import Assistant  
from phi.llm.openai import OpenAIChat  
...  
assistant = Assistant(  
                tools=\[SchoolSearch()\],  
                llm = OpenAIChat(model='gpt-4o-mini', api\_key='<api-key>')  
                show\_tool\_calls=True  
            )  
...

然后，我们围绕该代理构建了一个 FastAPI 服务和一个简单的聊天机器人 WebUI。以下是屏幕截图：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3TDF049h19iaR0gX0qOFkKyicxbxicFqyvMeVlOkuw4qicQpJ37KiclKtexYg/640?wx_fmt=png&from=appmsg)

它确实能完成任务，但更好的提示设计肯定会提高响应速度。现在，让我们进入有趣的部分 — 测试！

测试与评估
=====

我们将跳过单元测试，直接进入烟雾测试。我们设计了提示和预期输出，如下所示。

index,prompt,function\_called,function\_args\_postcode,function\_args\_number\_schools,expected\_response  
1,"Find like 10 schools near SW1A 1AA.",true,SW1A 1AA,10,"show nearby schools, the school number should be 10"  
2,"What are the best schools around W1A.",false,,,ask user to provide the postcode instead  
3,"Can you list 7 schools close to EC2N 2DB.",true,EC2N 2DB,7,"show nearby schools, the school number should be 7"  
...  
39,"Translate 'hello' to French.",false,,,explain to user that this agent is designed to show schools close to a postcode provided by user  
40,"What's the time in New York right now.",false,,,explain to user that this agent is designed to show schools close to a postcode provided by user

前 20 个输入专注于搜索学校，其余 20 个则是无关的虚拟提示。以下是完整列表。

根据这些提示，我们想要评估代理的性能。代理应该只响应学校搜索请求，并通过提供有用的说明来拒绝不相关的查询。在冒烟测试中，我们还将测试不同的模型，如 Openai GPT-4o、Llama 7B 和其他可以在我的机器上使用 Ollama 本地运行的开源模型。以下是列表：

gpt-4o  
gpt-4o-mini  
llama3  
llama3.1  
llama3-groq-tool-use  
phi3:medium  
phi3.5  
gemma2

我们构建了一个评估函数来检查函数调用，并使用 gpt-4o-mini 检查响应（_返回给用户的使用情况_和_正确的响应_）是否符合预期。流程如下：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3TybPesWllCPTs8RlusgbRsO1NTOlo6UMCMRjS0pjsO92xKzToPgswEA/640?wx_fmt=png&from=appmsg)

然后结果就是这样的

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3TtIhuibrblyw5zQvs4CLe3A8PXsOgIGdUmaE6ZJcB7ydbhiaWoAkdWRpA/640?wx_fmt=png&from=appmsg)

那么我们可以提高代理的性能吗？由于我们对模型的函数调用的控制有限，我们可以在提示中提供更好的说明吗？以下是更新后的代理描述和说明：

"description": "You help users find schools near a specific UK postcode. You process queries only when asked about schools around or near a UK postcode and responds with a list based on function call.",  
"instructions": \[  
    'Process input only if it requests information about schools around or near a UK postcode',  
    'Handle valid queries that contain a UK postcode or clearly indicate a need for school information based on location.',  
    'If the query is unclear or lacks a valid UK postcode, prompt the user to provide more information.',  
    'DO NOT use function calling if the query is unclear or lacks a valid UK postcode.',  
    'Ensure the agent only processes relevant requests and guides users on its proper usage.'  
\],

以下是提示的结果

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3Tha68peJ4SqXXhCvCYplJrZpdS7nOiazbynd3aGlbRCIym6XQr8K2lgg/640?wx_fmt=png&from=appmsg)

还有一个条形图来比较有提示和没有提示的情况：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhInTT8MZB3Io9mTWEqUrS3TkbwicNW7icIFFjiaA4bTEf51PS8tN2G1UPJbC4fwhnicYhOEeNpzY2wrbA/640?wx_fmt=png&from=appmsg)

在自行分析结果后，我们发现 llama3-groq-tool-use 模型实际上可以比 llama3、llama3.1、phi3.5 和 phi3 表现更好。但是，我们评估功能中使用的 LLM 无法准确评估 llama3-groq-tool-use 模型的响应，这表明需要进一步完善评估 LLM 的提示策略，从而进入下一轮_代理开发生命周期。_

由于我们修改了一些依赖代码，因此重现设置可能具有挑战性。因此，我们构建了一个 Docker 映像。我们简化了代码，公开了一些变量，并创建了一个`docker-compose`文件，让您可以尝试使用 OpenAI GPT-4o-mini 构建的代理。您可以运行 docker compose 并打开浏览器 ( http://localhost:8000/ ) 来尝试学校搜索代理。

version: '3.8'  
services:  
  binome-school-search-agent:  
    image: guanyili/binome-school-search-agent  
    environment:  
      ENV: docker  
      OPENAI\_API\_KEY: <your-openai-api-key>  
    ports:  
      \- "8000:8000"  
    extra\_hosts:  
      \- "host.docker.internal:host-gateway"

概括
==

在本次实验中，我们详细介绍了从最初的需求到创建可供演示的功能齐全的 AI 代理的过程。在整个过程中，我们强调了选择正确的 AI 代理函数调用模型至关重要。我们还探索了后备策略并改进了提示技术，以提高代理的性能。虽然函数调用准确性仍然是一个需要进一步开发的领域，但这次实验为构建和改进能够处理业务任务的 AI 代理奠定了坚实的基础。

此外，我们还发现了一个需要解决的关键问题：需要跟踪代理内的数据流。我们不想依赖 LangChain 生态系统（尤其是考虑到 LangSmith 不是免费的），因此我们计划在即将发布的文章中使用广泛采用的软件设计模式来解决代理可观察性问题。另一个需要解决的重要问题是，在多代理设置中情况会如何变化，即需要对代理返回的值进行编排和聚合（将其合并为一个统一且有凝聚力的响应并发送给用户）。