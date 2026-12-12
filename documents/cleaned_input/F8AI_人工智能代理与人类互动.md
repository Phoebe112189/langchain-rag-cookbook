---
eid: 23caf9fae861
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThaBySXBjbBoorXRcxtAlT1CWibibtNXEQj5JklHDhiay7X6M6aNRibZb3iayQ/0?wx_fmt=jpeg)

人工智能代理与人类互动
===========

灰林 灰林 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

Agentic 应用程序的自主性经常被视为代理实施的威胁和障碍。然而，LangChain 的最新工作展示了如何有效地将人类监督作为任务执行前的检查点，从而解决这些问题。
------------------------------------------------------------------------------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThavicW6FnIf0dr72vJD0MP4X7oR4UN6DzQeS5ib9BAt8gmEKqrXg8RV98Q/640?wx_fmt=png&from=appmsg)

介绍
==

传统的客户服务实施长期以来一直使用聊天机器人，其功能与 IVR（交互式语音应答系统）类似，但采用基于文本的交互而不是语音。

人们可以将_传统的_聊天机器人称为 ITR（交互式文本响应系统）。

在这些设置中，一旦自动对话达到某个点，移交给现场代理是一次性的。然后现场代理必须负责交互，完成交互，满足用户的意图，并关闭会话。

Agentic Applications 来救援……

代理应用程序
======

正如我在本文开头提到的，人们对代理应用的自主性抱有反乌托邦的恐惧。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThacZBJx5PfgK0zdrPq9T5fRTKZbB6QicnZvQzcN9xF2xYfia6biclAfnjVg/640?wx_fmt=png&from=appmsg)

有几个术语和短语可以互换使用来指代同一基本代理概念。

  

如下图所示，代理确实有一个或多个大型语言模型/基础模型作为其骨干，这些模型有助于将复杂任务分解为子任务。从子任务开始，创建代理可以遵循的行动链。

代理可以访问已定义的工具列表，它可以利用这些工具来解决挑战。每个工具都有一个描述，让代理知道何时按顺序选择工具来解决问题。正如我所提到的，代理会创建一系列步骤，并遵循这些步骤来得出最终结论。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThaIAbqjlESuicDRaLuI0E42fpc5ibVYxibValVbib2Vbicy7FS8OUZBo2eOicQ/640?wx_fmt=png&from=appmsg)

  

工具
==

提供给代理的工具可以包括用于研究门户的 API，例如 Arxiv、HuggingFace、GALE、Bing 搜索、Serp API 等。其中一个工具是代理可以使用的 Human-In-The-Loop 工具。

如果代理不知道下一步该做什么或得出什么结论，可以联系现场人工代理来获取特定问题的答案。

语言图谱
====

如下面的工作笔记所示，在 LangGraph 中，可以在需要人工干预的地方添加中断。如果认为在一个或多个人批准之前无法执行某些工具，也可以为这些工具添加中断。

因此，对于某些工具，可以添加人工干预，或者在 LangGraph 的图形环境中定义需要人工干预的节点。HITL 可以在特定节点之前或之后，因此人工参与可以是批准，也可以是在交互后检查交易。

`user_approval = input(“Do you want to go to Step 3? (yes/no): “)`

人类作为工具
======

需要考虑的关键点是整个对话及其上下文并未完全移交给代理。

_相反_，人工代理会选择性地参与，即使在人工交互后，自动化仍可继续进行。这引入了一种新模式，即仅在必要时才需要人工参与。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThaia8uvU8yjaUcZibH8PoFnb8RM8kNQ1KG7QaAgHBnRsRna9PtiaoqywaTw/640?wx_fmt=png&from=appmsg)

  

LangChain 示例
============

LangChain 实现了一个名为 LangGraph 的新框架...LangGraph 回归了对话和自动化的图形方法。

LangGraph 是一个基于图形的编排框架，它为代理工作流添加了控制。LangGraph 采用节点和边缘方法，其中每个节点构成一项任务或可视为一个步骤。边缘是节点之间的链接，这些链接受条件影响，从而确定状态移动到哪个节点。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eTha8iaQbtjDF9qrQibkZDZvAuyGOxSFYtoHMXsS4aicczFAXOWtFj8KrK3gA/640?wx_fmt=png&from=appmsg)

  

LangGraph Cloud 是一种用于部署和扩展这些应用程序的服务，其特色是易于进行原型设计、调试和共享的 Studio。

  

简单解释 LangChain 的 LangGraph
--------------------------

### LangGraph 是一种通过将对话流定义为图形来创建状态机的方法，并且更容易……

cobusgreyling.medium.com

  

LangGraph 允许您检查代理的行为并在自主性和遵循定义顺序之间取得平衡，从而使代理更加透明。

LangGraph 实现的实用 LangChain 示例
============================

下面是用 Python 创建图形的一个非常简单的示例……

from typing import TypedDict  
from langgraph.graph import StateGraph, START, END  
from langgraph.checkpoint.memory import MemorySaver  
from IPython.display import Image, display  
  
  
class State(TypedDict):  
    input: str  
  
  
def step\_1(state):  
    print("---Step 1---")  
    pass  
  
  
def step\_2(state):  
    print("---Step 2---")  
    pass  
  
  
def step\_3(state):  
    print("---Step 3---")  
    pass  
  
  
builder = StateGraph(State)  
builder.add\_node("step\_1", step\_1)  
builder.add\_node("step\_2", step\_2)  
builder.add\_node("step\_3", step\_3)  
builder.add\_edge(START, "step\_1")  
builder.add\_edge("step\_1", "step\_2")  
builder.add\_edge("step\_2", "step\_3")  
builder.add\_edge("step\_3", END)  
  
\# Set up memory  
memory = MemorySaver()  
  
\# Add  
graph = builder.compile(checkpointer=memory, interrupt\_before=\["step\_3"\])  
  
\# View  
display(Image(graph.get\_graph().draw\_mermaid\_png()))

打印出下面的图表……

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eTha8MB46RMDicJvg2MOZt00YRJdJzKNIcdBFq5uwUR3OXpjHHbDDQpPickw/640?wx_fmt=png&from=appmsg)

  

然后可以添加一个断点以供批准，流程在此暂停并等待许可。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThaFA7OT8PkkmSMIxhXyRibJbpHWv8jW6StWAGMP9tOhBib8hjayd1cJSrA/640?wx_fmt=png&from=appmsg)

  

下图中代理被启动，在采取行动之前有一个中断。同样，图形方法在很大程度上定义了代理，图形表示中指示了循环清除。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIVIGe9T8wQkQiadbtH1eThaFXz3TnMZZy6s6Vicrzf6sJMEzzfiaRUS9F0R8dlSVFBVhFM9svE0Ria3A/640?wx_fmt=png&from=appmsg)

  

最后
==

这是一个令人着迷的时刻，观察技术和建筑的演变在我们面前展开。

我们也见证了组织如何与最佳实践保持一致。

对于经验丰富的聊天机器人设计者和构建者来说，对话的图形表示并不是什么新鲜事；它们长期以来一直是构建环境的主要方法。然而，有趣的是，我们重新开始重视图形方法，我们回归到视觉和基于流程的表示。

在这里，“流”不仅指对话，还指过程。