---
eid: 085f960e953a
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:27'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoD0Cl3eZYFmJE7Xt4Bfiap3jsOOZsjmVureUkyOibGRcZHS2Z6AkXokMw/0?wx_fmt=jpeg)

停止构建人工智能代理：你应该构建以下内容
====================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

我曾指导并指导过数十个构建 LLM 驱动系统的团队。我经常看到一种常见的模式，说实话，这很令人沮丧。

每个人都首先接触代理。他们建立记忆系统。他们添加路由逻辑。他们创建工具定义和角色背景故事。这感觉很强大，感觉像是在进步。

直到一切都崩溃。当事情出错时（事情总是如此），没人能找出原因。

**是智能体忘记了自己的任务吗？还是选择了错误的工具？还是有太多的部件需要调试？还是整个系统从根本上就很脆弱？**

我吃过不少苦头才明白这一点。六个月前，我用CrewAI组建了一个“研究团队”：三个代理，五种工具，理论上协调完美。但实际操作起来呢？研究员忽略了网页抓取工具，摘要员忘记使用引用工具，协调员在处理较长的文档时彻底放弃了。一个美好的计划最终以惊人的方式土崩瓦解。

这个流程图出自我在调试了无数个崩溃的代理系统之后的一堂课。注意到最后那个小方框了吗？可见你实际上很少需要代理。然而，每个人都是从这里开始的。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaojoemLUxRVULwX9ic5WsG1ne66qpa44icvLicPU6l4Vxfm12hssFx1qaQQ/640?wx_fmt=jpeg&from=appmsg)

这篇文章讲述了我从这些失败中学到的东西，包括如何完全避免它们。

我将要讲解的模式灵感来源于Anthropic 的《构建高效代理》一文。但这些并非理论。这些是我在教授这些系统时经历过的真实代码、真实的失败案例以及做出的真实决策。这里每个示例都来自我构建或调试过的实际项目。

你会发现为什么代理在大多数情况下都不是最佳解决方案。更重要的是，你会学到应该构建什么。

**您将学到什么：**

*   为什么代理通常不是正确的第一步
    
*   解决大多数问题的五种 LLM 工作流程模式
    
*   代理何时是合适的工具以及如何安全地构建它们
    

> 🔗 所有示例均来自此 GitHub 笔记本

  

不要从代理开始


---------------

每个人都以为代理就是入门的起点。这不是他们的错：框架让一切看起来很容易，演示视频很精彩，科技推特也喜欢这种炒作。

但是，在组建 CrewAI 研究团队后，我了解到：**大多数代理系统崩溃的原因在于复杂性过高，而不是过低。**

在我的演示中，我有三个代理一起工作：

*   可以浏览网页的研究代理
    
*   可以使用引用工具的摘要代理
    
*   管理任务委派的协调代理
    
      
    

很标准的东西，对吧？除了实践：

*   研究人员 70% 的时间都忽略了网络爬虫
    
*   摘要者在处理长文档时完全忘记使用引文
    
*   当任务定义不明确时，协调员就会放弃
    
      
    

那么等等：_“代理到底是什么？”_要回答这个问题，我们需要了解 LLM 系统的 4 个特点。

1.  **记忆：**让 LLM 记住过去的互动
    
2.  **信息检索：**添加 RAG 以获取上下文
    
3.  **工具使用：**授予 LLM 访问函数和 API 的权限
    
4.  **工作流控制：**LLM 输出控制使用哪些工具以及何时使用  
      
    

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniao2tbRNzJx0icEaViaXc8ra3l8eCVZkymOzAFeP0eghUk9LfmzARYcnsyg/640?wx_fmt=jpeg&from=appmsg)增强型 LLM - 图片来自 Anthropic 的《**构建有效代理》**

  

当人们说“代理”时，他们指的是最后一步：LLM 的输出控制工作流程。大多数人会直接跳到让 LLM 控制工作流程，而没有意识到**更简单的模式通常效果更好**。使用代理意味着将控制权交给 LLM。但除非你的任务非常动态，以至于无法预先定义其流程，否则这种自由通常弊大于利。大多数情况下，由人类掌控的更简单的工作流程仍然比成熟的代理表现更好。

我已经与数十个团队一起调试了这个确切的模式：

1.  我们有多个任务需要自动化
    
2.  代理似乎是显而易见的解决方案
    
3.  我们构建具有角色和记忆的复杂系统
    
4.  一切都崩溃了，因为协调比我们想象的要难
    
5.  我们意识到更简单的模式会更好
    

> **🔎 要点：**从更简单的工作流程开始，例如链接或路由，除非您知道需要内存、委派和规划。

您应该使用的工作流模式


---------------

这五种模式来自Anthropic 的分类法——已在我的笔记本中实现、测试和演示：

### 

（1）即时链接

_用例：“根据 LinkedIn 个人资料撰写个性化的外展电子邮件。”_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoibX7AiajmgzDiaLMEl2AAeOdGYQia06HWuIL2JkLE8XUaNak6w1Igyu6bg/640?wx_fmt=jpeg&from=appmsg)提示链工作流程 - 图片来自Anthropic 的《**构建有效代理》**

您想联系您感兴趣的公司中的人员。首先从 LinkedIn 个人资料中提取结构化数据（姓名、职位、公司），然后生成定制的外展电子邮件以开始对话。

**以下是 3 个简单的步骤：**

1.  将原始 LinkedIn 个人资料文本转换为结构化数据（例如姓名、职务、公司）：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoMdD2RJQIBOn7E6Ea1WTicB32Y6kgLs1Aoaqj58ZBJPnp6hOWIaFI0fQ/640?wx_fmt=png&from=appmsg)
    
      
    
2.  添加相关的公司背景以实现个性化（例如，使命、开放职位）：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoFeqMOEy5L94uA94Y3CLFh30RiaK2Y9HW13EY2NR4iaHuLhfmBQnaIAwg/640?wx_fmt=png&from=appmsg)
    
      
    
3.  使用结构化资料+公司背景生成个性化的外展电子邮件：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniao9icJJ7IwJAMjibJL1FibR7tWGY5ib4OCV4FbeqCa5JMGwMJWpLQVOBrA1Q/640?wx_fmt=png&from=appmsg)
    
      
    

#### 

指南：

✅ 使用情况：任务按顺序流动  
⚠️ 故障模式：如果一步失败，链就会断裂  
💡 易于调试，流程可预测

### 

（2）并行化

_用例：从个人资料中提取结构化数据_

现在链接操作已经生效，您希望同时处理多份个人资料并加快处理速度。将每份个人资料拆分成几个部分，例如教育背景、工作经历和技能，然后并行运行 extract\_structured\_data()。

**以下是两个简单的步骤：**

1.  定义并行提取关键配置文件字段的任务：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoiaSEQL7f1Fhcmic4zGjqAZo2ffH96eKQSLUu5zXnArZZKHsoCkMibo0Rg/640?wx_fmt=png&from=appmsg)
    
      
    
2.  同时运行所有任务并收集结果：  
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaotmGspHp0UXDWMu2WOZ5A7BblBYSV4CdnuUe8et4enSoXwH92mMs5BQ/640?wx_fmt=png&from=appmsg)
    

  

#### 

指南：

✅ 使用情况：独立任务并发运行速度更快  
⚠️ 故障模式：竞争条件、超时问题  
💡 非常适合跨多个来源的数据提取

### 

（3）路由

_用例：LLM 对输入进行分类并将其发送到专门的工作流程_

假设您正在构建一个支持工具，用于处理产品问题、账单问题和退款请求。路由逻辑会对每条消息进行分类，并将其发送到正确的工作流。如果信息不明确，则回退到通用处理程序。

**以下是两个简单的步骤：**

1.  根据配置文件类型选择处理程序：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoPBOF2fyR7ENy2dOa7R1AhOsVBrvcCrn1ABM0RKUm4knpBHhZHcfDJw/640?wx_fmt=png&from=appmsg)
    
      
    
2.  使用选定的处理程序处理配置文件：  
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoxyg9L6TyN7jkHa4zu1FuhNee7UCXjsweqOA9aibcwttbaZK0Rh59BnQ/640?wx_fmt=png&from=appmsg)
    
      
    

#### 

指南：

✅ 使用情况：不同的输入需要不同的处理  
⚠️ 失败模式：边缘情况通过路由  
💡 为未知情况添加 catch-all 路由

### 

（4）Orchestrator-Worker

_用例：LLM 将任务分解为 1 个或多个动态步骤_

您正在生成外发邮件。协调器会将目标公司分类为科技型或非科技型，然后委托专门的工作人员根据具体情况撰写邮件。

**以下是两个简单的步骤：**

1.  使用 LLM 将个人资料分类为技术或非技术：  
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoTHGH22JJj5FREfiblBvhiauoLTrfbOtFVngkZpPCIJ9V5BWN6xqTqkfg/640?wx_fmt=png&from=appmsg)
    
      
    
2.  根据分类路由至适当的工人：
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoS7YoXc3UniatCPNCx1alrictTiaLeOpMNPUgy1ro1LXg579OePWrIlzibw/640?wx_fmt=png&from=appmsg)

  

协调器-工作者模式将决策与执行分开：

*   协调器控制流程：其输出控制需要发生什么以及发生顺序
    
*   工人执行这些步骤：他们处理委托给他们的具体任务
    
      
    

乍一看，这可能类似于路由：分类器选择路径，然后处理程序运行。但在路由中，控制权完全移交给了外部人员。在本例中，编排器保留了控制权：它启动分类，选择工作器，并从头到尾管理整个流程。

这是 Orchestrator-Worker 模式的最小版本：

*   协调器控制流程、做出决策并协调子任务
    
*   工人根据这些决定执行专门的步骤
    
      
    

您可以使用多个工作者、顺序步骤或聚合逻辑来扩展它（我鼓励您这样做！如果您这样做，请向存储库发出 PR ），但核心结构保持不变。

#### 

指南：

✅ 使用情况：任务需要专门处理  
⚠️ 失败模式：Orchestrator 委派子任务不当或错误地分解任务  
💡 保持 Orchestrator 逻辑简单明确

### 

（5）评估器-优化器

_用例：优化外联电子邮件以更好地满足您的标准_

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaofhW2H8WJC1CwRDrhVLmsRibuyfTlUyOSVu1cSnd55V6zYtysAZAyIkw/640?wx_fmt=jpeg&from=appmsg)评估器-优化器工作流程 - 图片来自Anthropic的《**构建有效代理》**

  

您已安装电子邮件生成器，但想要改进语气、结构或对齐方式。您可以添加一个评估器，对每封邮件进行评分。如果未通过评分，则将其连同反馈一起发回生成器，并循环执行，直到达到您的标准。

**以下是两个简单的步骤：**

1.  从个人资料生成初始电子邮件：  
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaosr3ZQtPzasoMHzf7rZrBW0aEJFc0K4YdfU158Wdj5XDvFDBB1woEMw/640?wx_fmt=png&from=appmsg)
    
      
    
2.  循环直到电子邮件通过评估器或达到重试限制：
    
    ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoX96yf0HpvtlKfxCgibVkCPsrib7iaVkavQricCRVgmuJOj3ZYuMqDriaHibw/640?wx_fmt=png&from=appmsg)
    
      
    

#### 

指南：

✅ 使用情况：输出质量比速度更重要  
⚠️ 故障模式：无限优化循环  
💡 设置明确的停止条件

> **🔎 要点：**大多数用例不需要代理。它们需要更好的工作流结构。

何时使用代理（如果确实需要）


------------------

当有敏锐的人类参与时，代理会大放异彩。我的观点是：代理在不稳定的工作流程中表现出色，因为人工监督可以发现并纠正错误。

_当代理确实发挥良好作用时：_

#### 

示例 1：数据科学助理

一个负责编写 SQL 查询、生成可视化结果并提出分析建议的代理。您可以评估结果并修复逻辑错误。代理在探索数据方面的创造力胜过僵化的工作流程。

要构建类似的东西，你需要让 LLM 访问 run\_sql\_query()、plot\_data() 和 summary\_insights() 等工具。代理会根据用户的请求在它们之间进行路由——例如，编写查询、运行查询、可视化结果以及生成叙述性摘要。然后，它会将每个工具调用的结果及其内存上下文反馈到另一个 LLM 请求中。我们将在“使用 LLM 构建”课程中演示此模式的实例。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniao5f2mtERksR53sIfA9Rdmm1GfnV1TGe0Fdr78uYiaIYZTGc6YeDdlZBA/640?wx_fmt=jpeg&from=appmsg)

  

#### 

示例 2：创意写作伙伴

代理人负责集思广益，构思标题、编辑文案并提出结构建议。人类负责判断质量，并在必要时进行调整。代理人擅长运用人类的判断力进行构思。

#### 

示例3：代码重构助手

提出设计模式，捕捉边缘情况，并提出优化建议。开发人员审核并批准变更。代理发现人类遗漏的模式。

何时不使用代理


-----------

**企业自动化**  
想要构建稳定可靠的软件？别用代理。你不可能让 LLM 决定生产环境中的关键工作流程。不如使用编排器模式。

*   **高风险决策**  
    金融交易、医疗诊断和法律合规——这些需要确定性逻辑，而不是 LLM 猜测。
    
      
    

回到我的 CrewAI 研究团队：代理总是忘记目标，跳过工具。以下是我了解到的情况：

**失败点 #1：**代理人认为他们掌握了实际上并不掌握的上下文。  
**问题：**长篇文档导致摘要者完全忘记引用。  
**我现在会做的：**使用外显记忆系统，而不仅仅是角色提示。

**失败点 #2：**代理未能选择正确的工具  
**问题：**研究人员忽略了网络爬虫而选择一般搜索  
**我现在要做的事情：**用明确的工具菜单来限制选择

**失败点 #3：**代理无法很好地处理协调  
**问题：**当任务范围不明确时，协调员会放弃  
**我现在会做的事情：**建立明确的交接协议，而不是自由形式的委派

> **🔎 要点：**如果你正在构建代理，请将其视为完整的软件系统。不要忽略可观察性。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLNNYvcm0jKaPAnJqClPniaoMyktibpUib7PBbCqaIp6lfOda3BbH7yX0uOMBCibeYrDM4e1G1CO33icwA/640?wx_fmt=jpeg&from=appmsg)表格：何时使用 LLM、增强型 LLM 或代理（标题）

  

* * *

TL;DR


---------

*   ❌ 经纪人被过度炒作和滥用
    
*   🔁 大多数情况下需要简单的模式，而不是代理
    
*   🤝 代理在人机交互场景中表现出色
    
*   ⚠️ 不要使用代理来构建稳定的企业系统
    
*   🧪 构建可观察性和明确控制
    
      
    

代理被过度炒作，而且经常被滥用。在大多数实际应用中，简单的模式和直接的 API 调用比复杂的代理框架效果更好。代理确实有其作用——尤其是在需要监督和灵活性的人机交互场景中。但对于稳定的企业系统来说，它们会带来不必要的复杂性和风险。因此，我们应致力于构建具有强大可观察性、清晰的评估循环和明确控制的系统。

Hugo Bowne-Anderson