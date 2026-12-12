---
eid: c46b3079a9b6
is_stale: false
matched_chains:
- asic:TPU
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:20'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKuqdqyASdibIaDYfkSiaackGbUHGUwkgB18NicM5ic0YWweFXpg8MQ6Dwiag/0?wx_fmt=jpeg)

伦敦通勤代理，从概念到精美地图
===============

原创 安德斯·奥恩 安德斯·奥恩 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsK9VHAkzqzibaSRiaMoF1wCSewyrq6TQB8wYvTIosS6gD4ceswWFTT8TCQ/640?wx_fmt=png&from=appmsg)

大型语言模型 (LLM) 的希望在于，它们将缩小含义（语义）与其表述（语法）之间的差距。这包括调用软件函数和查询数据库，这些操作都采用严格的语法 — 一个错误的字符可能会导致数小时的思考和故障排除。

使用工具的 LLM 是一种很棒的新方法。任何通过函数调用来处理既定意图或请求的业务相关任务都可以用_语义层_来增强，以缩小含义和表述之间的差距。

我来具体说一下：任务是规划一次在英国伦敦的旅行或通勤。

目前已有功能和工具可以部分解决这一问题，例如伦敦交通局 (TfL) 的 Web 应用程序编程接口 (API)。但是，这些 API 是“机器语言”。对于有旅行意图和需求的人来说，API 是不够的。我们可以通过使用工具的 LLM 来填补这一空白。

我将在接下来的部分中大致描述问题和解决方案。然后，我将展示如何使用 Anthropic 的 LLM 来实现它。所有代码都将被记录下来，并可在 Github repo 中找到。阅读完这篇博文后，您将了解使用工具的 LLM 实用程序，并有办法构建有用的原型。

主辅机和语义层
-------

想象一下，您计划乘坐地铁、公交车、自行车、出租车、步行等方式往返于伦敦的各个地方之间。进一步想象一下，您对换乘次数或沿途使用自行车的频率等有偏好。

解决该任务的过程如下所示，首先由委托人（例如，人类通勤者）提出请求，最后由委托人从助手处收到以分步导航计划、地图或其他对象形式的旅程计划。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKib96PoFbaNCDWRciaaMItrMPSQ1icnasusHUpeibs6dOaibYxnqQe0G40DQ/640?wx_fmt=png&from=appmsg)

校长、助理、机器的工作流程，按照顺时针顺序服务校长的要求。

  

路线优化是一个成熟的问题，有许多算法可供借鉴。计算机_根据_明确规定的目标执行此步骤。此步骤包含在上图中的琥珀色机器框中。

校长不必了解机器层的 API 或算法。校长只需提供满足其要求并适合其信息消费风格和模式的计划。校长游走于意义和语义、文化和语言领域，而机器则扎根于公式和语法、算法和代码。

助理负责处理委托人和机器之间的工作。助理了解工具及其正确使用方法，还知道如何解释委托人，并且像项目经理一样，知道如何定义有意义的工作单元。

使用工具的 LLM 可以自动化、扩展和加速辅助层。辅助层中发生的情况限制了速度或成本，因此很容易被颠覆。

简单来说，使用工具的LLM是做什么的？
-------------------

大多数高级 LLM 提供商都支持使用工具，尤其是针对其高级模型。实际上，这些 LLM 已调整为生成符合特定结构和语法的文本字符串。

为什么这可以实现工具的使用？因为在机器和软件工程领域，结构化数据和严格的类型和语法规则是最重要的。

要创建使用工具的 LLM 应用程序，LLM 的输入必须包含该特定语法的规范。用户对 LLM 的输入提示并不是全部。接收完整包（输入提示和语法规范）的 LLM 随后可以评估是否生成自由文本响应、特定语法的响应或两者的组合。

应用程序开发人员需要将 LLM 生成的输出转换为函数调用、数据查询或类似内容。

与使用 LLM 进行流畅的来回聊天（例如 ChatGPT、Claude、Le Chat）相比，使用工具的 LLM 的应用程序需要应用程序开发人员做更多工作。语法规范、它们与要调用的函数的关系以及如何处理函数的输出需要额外的代码和逻辑。

下面的教程将介绍这一完整的工作。

人工智能助手层助力伦敦行程规划
---------------

我将简单阐述校长对已实施解决方案的看法。

下面的动画展示了一段测试对话。校长的请求（绿色文本框）以人类读者可以理解的方式表达。请求融合了各种语法和隐含的时间指涉（“早上 6 点”、“五点”、“傍晚”）和地点指涉（“家”、“泰特现代博物馆”、“从那里”）。

  

![](https://mmbiz.qpic.cn/mmbiz_gif/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKysE1sv4aDpHYTic52ED8JB3EalTiaTYw1icZgREo5QHhGCjGIGZTozxJA/640?wx_fmt=gif&from=appmsg)

校长与旅程规划师Vitaloid之间的交流

  

旅程规划器（我将其命名为_Journey Planner Vitaloid_）正确提取了请求的内容并将其映射到对 TfL API 的三次调用，其中路线优化算法发挥了神奇的作用。旅程规划器还使用这些工具来制作地图。它输出的地图如下所示：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsK74Y6Tqkia1HnibZt97M7Nx7KmeFfxI6DvbFQibsVI1byd6r7kSR9iblFUw/640?wx_fmt=png&from=appmsg)

从家（贝克街）到工作地点（廉价街），乘坐公共交通（地铁和公交车），然后步行穿过千禧桥到泰特现代美术馆，接着经由滑铁卢回到家；图片由作者使用 folium Python 库制作。

  

上述交流中没有描述旅程计划细节。但是，详细数据是可用的，并存储在应用程序的数据结构中。因此，当我（委托人）回复说我希望获得一个或多个不同旅程的步骤摘要时，使用工具的 LLM 会解释该请求，生成相关的函数调用，然后在函数调用返回的详细信息中简洁而正确地总结这些步骤。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKicMECYJATmkkbYFOPaQH8jnN1w9aCY82vY44hIEWwY5ibhww6OM1YU3w/640?wx_fmt=png&from=appmsg)

使用来自 TfL API 的结构化语法生成的详细分步描述来跟进负责人的请求。

  

从外观上看，这很像众所周知的 LLM 聊天机器人。

区别在于，使用工具的 LLM 为旅程规划器 Vitaloid 配备了算法功能，而这些算法功能不仅仅是_语义_ _处理_。此外，伦敦交通局通过其 API 发布的任何实时更新（如中断）都可以立即成为旅程规划器输入数据的一部分。

虽然公共交通规划只是一个例子，但它展示了配备工具的 AI 语言模型如何弥合人类需求（用人类术语表达）与计算机系统之间的差距。通过这种结合，我们可以创建实用、可扩展的助手解决方案。虽然这种方法比不使用工具使用 AI 需要更多努力，但我将在本教程中证明，使用标准 Python 库和 Anthropic 的 Python 库仍然非常可行。

因此，人类专家助理可以为可扩展的计算机系统注入解决助理任务的手段。提示和工具使用共同为人工智能增添了另一个维度。

教程方法
----

我以自上而下的方式运行本教程。也就是说，我从助手层中最高级的对象开始，然后逐步向下移动，直到到达与机器层的交互。

因此，我分享的代码片段可能会引用本教程该阶段尚未定义的对象。这些是高级对象所依赖的低级对象。别担心——我们会在适当的时候讲到这些细节。可以把它想象成一层一层地剥开，才能看到完整的画面。

完整的代码可以在这个 Github 仓库中查看。

教程：路由器代理实例
----------

应用程序有一个对象与主体通信：_路由器代理_。该代理又可以访问其他三个代理_作为工具_。路由器引擎通过调用 LLM 客户端来解释来自主体的请求，然后提示其他代理处理从主体请求推断出的子任务。

因此，该应用程序是一个小型代理工作流程。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKRf5PskZg5zvpf2taP8YuDRiab8GCaF3wFqAFPvheSuK1TRAkk37FSkA/640?wx_fmt=png&from=appmsg)

代理、其工具集和依赖关系的简化类图。

  

因此，当主体提供其请求时，路由器代理将启动一组操作。下面的动画图说明了对象之间的数据生成和数据流的一个案例。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKDiaSHdHGQSJBc6HH4jBNw8wNiaPibxYwNZ49u0kNeibyzjA1D4PXN2ocrw/640?wx_fmt=png&from=appmsg)

代理工作流中的数据流说明；在路由器代理将某些内容发送回主体之前，两个子任务代理按顺序参与。

  

在该`build_agents.py`文件中，以下几行代码构建了路由器代理对象`agent_router`。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKMTrfib5BrEXNRoXgtDYHyKsGHQ3mH0dEyibkaib4iaAAKCGb7Ckmp7GGPA/640?wx_fmt=png&from=appmsg)

对象`Engine`是 LLM 模型、系统提示和工具集的组合单元。它处理文本（例如委托人的请求），并生成文本响应。我将在后面详细讨论引擎的工作原理。

工具集以对象的形式存在`SubTaskAgentToolSet`。它关注的范围是如何调用工具，以及向路由器代理的LLM模型声明可用工具的语法。

还要注意，系统提示源自 Jinja 模板，例如参见以下几行：

    system\_prompt\_template = Environment(  
        loader=FileSystemLoader(PROMPT\_FOLDER),  
    ).get\_template(system\_prompt\_template)

我遵循使用 Jinja2 模板创建和管理提示的惯例，其他人已经描述了其好处。

教程：用于调用工具并声明它们的工具集
------------------

使用工具的 LLM 必须了解可用的工具。即：

*   工具的名称以及每个工具处理的任务类型。
    
*   每个工具需要调用的参数的名称、结构和含义。
    

大多数 LLM 提供商使用非常相似的设计来使其 LLM 能够识别工具。下面的 JSON 文件是我为 Anthropic 的 LLM 使用的规范，其中三个代理作为工具，路由器代理可以在处理文本时使用这些代理。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKY7vQAJHMA5R3t4cxUczW8uUTaS4PicmTSswbwdk8Rz9IZJibAmxSsosQ/640?wx_fmt=png&from=appmsg)

这三个工具被指定为需要一个名为的字符串输入`input_prompt`，并且这三个工具中的最后一个还需要一个名为的对象，该对象`input_structured`由两个整数`jourey_index`和组成`plan_index`。

_请特别注意描述字段_。这些是 LLM 在处理所有输入文本及其工具规范时将解释的小提示。例如，校长要求以标准语言规划从 A 点到 B 点的旅程的提示应该：

1.  通过与工具描述的语义匹配，让 LLM 识别出`journey_planner`要调用的工具。
    
2.  使LLM生成具有特定结构和语法的字符串，其内容与该工具的输入模式的规范相匹配。
    

适用正常的工程考虑。当创建工具集时，高质量的描述有助于 LLM 进行正确的语义匹配。

_请注意，执行工具函数的不是 LLM。LLM_会生成符合工具规范的结构化输出字符串。应用程序开发人员必须按照 LLM 输出指定的方式执行工具函数。

在应用程序中，单个对象封装了工具规范语法和工具执行：`ToolSet`及其子类。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsK1sl0K0vEBNticXO1CtrwVmtqvCGZVNBD73uFh1icFJEakzicouEVkCloA/640?wx_fmt=png&from=appmsg)

上面的代码`SubTaskToolSet`定义了之前的代码。在其中，您可以看到三种方法，它们的名称与之前的 JSON 工具规范文件中的名称相对应。此外，输入参数的名称与规范文件中的名称相同。

换句话说，如果 LLM 返回指定工具使用的适当字符串，这些就是将被调用的函数。

从父类中`SubTaskToolSet`继承`__call__`方法，该方法接受工具名称和关键字参数，然后使用适当的名称执行类方法。

还要注意，工具集包含一个属性`tool_spec`，该属性返回与前面显示的工具规范 JSON 文件相对应的字典。

教程：处理 LLM 输入和输出的引擎
------------------

是`Engine`处理与 LLM 的来回往来的主要对象，并在适当的时候执行给定的工具`ToolSet`。引擎对象的逻辑通常是实现的，这样应用程序的所有四个代理都是类的实例`Engine`。

_一个设计问题_：如果已经执行了工具，代理是否应该解释输出，或者工具输出也是代理输出？

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKqJzL14ibk8TGwWxsruTzYxsoib646iczYMFqymrB6nWLm62via2uHo5NGw/640?wx_fmt=png&from=appmsg)

Engine 类的输入文本处理的单元和逻辑。

  

路由代理总是包含一个解释步骤。原因是路由代理必须将子任务的结果综合成对主体请求的完整响应。

另一方面，子任务代理将更简单。它们关注的是解释路由器代理给它们的指令和数据，并将其转换为工具参数和工具函数调用。一旦获得工具输出，就会将其返回给路由器代理。

我们可以想象子任务代理也应该解释其工具输出的用例和应用程序。不过，在这种情况下，我认为对子任务代理输出的约束很有用。我可以完全控制工具输出中包含哪些数据——这仍然属于语法和代码的范畴。路由器代理是唯一负责将所有内容整合在一起并以主体语言响应主体的代理。

下面的代码片段显示了该类的前半部分`Engine`。该`process`方法是上面调用的方法`SubTaskAgentToolSet`。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKSrQpLZDT6ibic7oO2z5dxZ5n4hMgk66vbNfUZqlEibM1ZiajlInYxbDf4Q/640?wx_fmt=png&from=appmsg)

该方法的前三分之二`process`完成输入提示的组装和工具调用方式的参数设置（Anthropic 客户端所需，请参阅下文）。

请注意，这`MessageStack`是我创建的一个方便的数据类\- 本质上是一个 Python 字典，带有一些额外的功能，以便于数据访问。

类`MessageParam`、`TextBlock`以及后来的`ToolUseBlock`和`ToolResultBlockParam`是 Anthropic 的 Python 库的一部分，是帮助识别特定文本字符串的 LLM 输入/输出类型的数据类型。

一旦整理好了提供 LLM 的文本，代理人就会在方法内将完整的数据包发送给 Anthropic LLM 客户`what_does_ai_say`。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKBepKHd2rhgUDOr9yGGxFMQeq0JCvx2yhicZvRibLsOpuOIB2c7rm1uFA/640?wx_fmt=png&from=appmsg)

Anthropic 的LLM Python 客户端在此处有记录。它是第一个执行的程序，它从实例中获取各种文本输入和工具规范`ToolSet`。

然后对来自 LLM 的对象`response`进行如下处理：

1.  其文本内容被附加到消息集合中，以便它可以成为后续 LLM 调用的一部分。
    
2.  `ToolSet`响应内容可以由多个条目组成；如果其中一个条目是工具调用的规范，则使用代理的实例调用工具函数。
    
3.  工具输出附加到消息集合中。请注意，每个工具调用的规范都赋予一个唯一 ID，该 ID 必须与相应的工具函数输出相关联。否则，LLM 将无法解释工具输出。
    
4.  如果 LLM 生成了工具调用的规范（从 的值可以看出`response.stop_reason`），那么问题是是否应该解释工具输出。如果是，则递归调用`what_does_ai_say`。由于工具输出已添加到消息中，LLM 将在后续迭代中知道工具输出。如果不是，则结束执行。
    

一旦`what_does_ai_say`成功终止，该`process`方法将通过组装工具输出或 LLM 生成的自由文本内容来结束，并将其作为代理输出返回。

可以改进此代码以更好地处理异常。工具可能会失败，递归函数应该进行一些检查以确保它们不会陷入无限循环。但这是一个原型，所以我将这些增强功能留到下次再做。

该类`Engine`使用 LLM 实现了一种相当通用的工具。它将对 Anthropic LLM 的调用包装在处理以下问题的逻辑中：

*   和 LLM 之间来回传递的信息堆，
    
*   如何识别工具调用规范，
    
*   如何将所述规范传递给工具集实例的通用接口以执行该功能，
    
*   如何处理工具输出，特别是是否要返回或进一步解释它。
    

教程：使用 LLM 的工具已准备就绪
------------------

我再次展示之前的图像。工具集和引擎代码定义了此数据流中的所有部分。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKRz6mzkCAba5UesJFuBbSbNxD6DeYSGicHAke7zN8Y5u01Y9M7vDlKsQ/640?wx_fmt=png&from=appmsg)

  

到目前为止，该代码都是通用的——除了一些命名之外，没有什么是特定于伦敦旅程规划任务的。

在基于机器层输出生成任何文本之前，必须定义子任务代理的特定工具集。因此需要编写函数和工具规范 JSON 文件。然后，如上所示，我们将所有这些封装在一个`ToolSet`子类中，并将其连接到`Engine`Anthropic LLM。

如果您对助手有想法，只需对目前的代码进行适度调整即可。助手层及其语义处理已准备就绪。

但机器层并不总是那么整齐，以至于可以恰好融入其中`ToolSet`。伦敦旅行规划师就是这种情况。因此，在接下来的部分中，我将重点介绍其他实际考虑因素，以及代理及其关系的多种设计选择是如何出现的。我预计在其他应用程序中也会出现类似的考虑因素。

教程：规划代理和 TfL API 片段
-------------------

规划代理工具集应包含向 TfL API 发出请求的功能，特别是Journey API 端点。

不过，Journey 端点并不简单。输入和输出都由嵌套和不同的数据组成。我没有尝试让 LLM 能够处理所有这些复杂性，而是创建了 TfL API 的“片段”——针对目标用例的更简单的接口。

我对这种设计选择的理由是，我希望 LLM 更有可能将路由器代理的指令与对机器层的有效且正确的调用相匹配。

这又是一个我对代理施加约束以使其专注于我希望它解决的任务的情况。有必要吗？我是否可以将所有信息转储到 LLM 中并相信它能解决所有问题？只有测试才能说明问题，但我的直觉是约束会有所帮助。

我不会对 TfL Journey API 及其有效负载进行全面剖析。读者可以在我的 Github 存储库中的此文件中找到相关逻辑。创建了三个关键对象，稍后将在代码中使用：

*   `JourneyPlannerSearch`它调用 TfL Journey API，给出参数。
    
*   `JourneyPlannerSearchParams`其中包含 TfL Journey API 的已验证参数。
    
*   `JourneyPlannerSearchPayloadProcessor`其中包含从 TfL Journey API 的可能返回有效负载中检索数据选择的逻辑。
    

该类`Planner`在各个地方与这三个对象进行交互：

  

  

从方法中可以看出`make_plan`，TfL API 的有效负载处理增加了复杂性。它可以返回两种类型的输出：

*   出发地和目的地不能含糊不清。如果含糊不清，则从 TfL API 端点返回的状态代码为正常的 200，并且`Planner`实例化`Plan`（参见上面的第 25 行）。
    
*   如果出发地点或目的地有歧义，TfL API 会返回一组消歧选项，即对所指位置的最佳猜测。`Planner`通过使用所有建议的消歧位置重新运行规划器来处理这种情况。
    

换句话说，他们`Planner`可以往返几次。

此外，TfL API 会为每次_行程_返回多个计划选项（通常为四个）。除非_计划_不涉及换乘，否则计划包含多个_行程。对于某些交通方式（例如自行车），行程还可以包含有序的__步骤_集合。

嵌套的东西很漂亮。

为了管理这些结构化数据，我创建了一个自定义数据类`Plan`，其部分内容如下：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKPqm43UH1ExvUYB1HgJoLefCs22QibfbWz3lpmaBYRRBuzs8uoqeqfVQ/640?wx_fmt=png&from=appmsg)

我还定义了一个`Journey`数据类，其中包含实例集合`Plan`。我还定义了一个`JourneyMaker`对象，其中有一个方法`make_journey`可以执行`Planner`并收集一个或多个旅程，然后可以从实例中检索这些旅程`JourneyMaker`。

所有对象的详细信息均可在此文件中找到。

所有这些分层都是为了使与代理连接的工具功能的接口相对简单且语义清晰。我不想混淆 LLM 并将所有这些复杂性都转嫁给它。

我最终为规划代理定义的工具集是：

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsKRMLCekzTIEvPyvEgibibzjcpXm2Z46bRy2fxIPial5skSzibec7RdKar4Q/640?wx_fmt=png&from=appmsg)

这`compute_journey_plans`是主要的工具函数，它通过上面讲到的各种抽象和层，最终导致调用 TfL API 并处理其有效负载，直到获得`Journey`实例和实例的集合。`Plan`

请注意，`compute_journey_plan`仅返回有关计划的元数据，_而不是_计划详细信息。相反，详细信息是_在_计划计算后由其他工具检索的。它们对应的函数是`get_computed_journey`和`get_computed_journey_plan`。

我之所以做出这个选择，是因为所有旅程和所有计划的数据量可能非常大。如果提供的替代方案非常多，那么路由代理要么必须向委托人询问进一步的说明，要么使用从委托人的请求中推断出的一些额外信息，来呈现哪个计划。

难道我们不能把所有行程计划数据都转储到路由代理的 LLM 中，然后让它进行整理吗？为什么要有中间步骤？

现在读者应该知道我的想法是保留一些约束，不要让 LLM 因嵌套语义和大量与任务无关的数据而过度混乱。但这只是我的猜测——我在最后一般会讨论这些设计问题。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsK7B8xqfNHj9siaEib80ve8wLKxWV0YMxnibacoMjwf6ejPswzgEwmmFJvQ/640?wx_fmt=png&from=appmsg)

行程规划代理及其调用 TfL API 的计算计划工具的数据流。右侧框说明了行程规划代理调用的计算行程计划工具函数内的工作流程

  

和路由器代理一样，规划代理的构建过程中会将其每个依赖项都注入到其他对象中。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsK8xbsk15N0kvRZNIcpuQ3emTaTgtFWIMCeMJWqMLjKuJrx5WsJzFTzw/640?wx_fmt=png&from=appmsg)

教程：输出工件并在代理之间传递索引

毫无疑问，有很多方法可以向校长传达响应请求而制定的计划。从原型到产品的过程包括设计原型并使其与校长喜欢的应用程序和沟通方式兼容。

语义层和使用 LLM 的工具也可以为此做出贡献。

因此，为了说明目的，我为这个原型输出工件代理实现了三种不同的工具：

*   创建地图，在地图上绘制计划路线。
    
*   日历条目，用于提醒计划的时间和地点。
    
*   对路线的详细描述，包括在哪里转弯、搭乘哪趟火车或公共汽车、在哪里下车等。
    

我不会描述每个步骤是如何实现的。感兴趣的读者可以在此处的文件中获取代码。

不过，我将重点介绍一个设计问题，我预计许多其他代理工作流程也必须考虑这个问题。

计算完旅程及其计划后，只有它们的元数据会返回给路由器代理，正如我在上一节中提到的那样。计划的详细信息保存在实例的内存中`JourneyMaker`。它们通过两个整数索引检索：旅程索引（如果没有消歧义，则为 0）和计划索引。您可以在旅程制作工具集的一种方法中看到这一点，如下所示：

    def get\_computed\_journey\_plan(self, journey\_index: int, plan\_index: int) -> str:  
        return self.maker\[journey\_index\]\[plan\_index\].to\_json(indent=4)

但是，路由器代理必须知道，当路由器代理生成指令时，输出工件代理需要这两个索引。

这就是为什么代理作为工具 JSON 文件对于输出工件代理看起来有点不同。该文件完整显示在上方，相关部分如下：

  {  
    "name": "output\_artefacts",  
    "description": "Generate the output artefacts for the journey planner, which communicate the journey plan to the user. Artefacts this tool can create are (1) map of London with the travel path drawn on it; (2) ICS file (a calendar file) that can be imported into the user's calendar; (3) detailed free text of the steps of the journey plan.",  
    "input\_schema": {  
      "type": "object",  
      "properties": {  
        "input\_prompt": {  
        "type": "string",  
        "description": "Free text prompt that contains the text relevant to the output artefact to create."  
        },  
        "input\_structured": {  
            "type": "object",  
            "properties": {  
                "journey\_index": {  
                "type": "integer",  
                "description": "The index of the journey which plans to turn into one more more output artefacts"  
                },  
                "plan\_index": {  
                "type": "integer",  
                "description": "The index of the plan to turn into one more more output artefacts"  
                }  
            },  
            "required": \["journey\_index", "plan\_index"\]  
        }  
      },  
      "required": \["input\_prompt","input\_structured"\]  
    }  
  }

所以

1.  如果路由器代理在其消息堆栈中有相关索引，并且
    
2.  如果路由器代理调用输出工件代理，则
    
3.  所选计划索引作为结构化数据对象（因此不仅仅是自由文本提示）从路由器代理传递到以`input_structured`必填字段`journey_index`和命名的对象中的子任务代理`plan_index`。
    

换句话说，当调用输出工件代理的 LLM 时，提示包含此结构化内容。因此，该 LLM 可以在生成工具规范字符串时包含这些索引，

例如，地图绘制的工具规范 JSON 部分如下所示：

  {  
    "name": "draw\_map\_for\_plan",  
    "description": "Draw the map of London for one (and only one) specific journey plan, wherein the trajectory of longitude and latitude line segments are drawn, each leg of a plan with different colour. By default the tool opens the webbrowser to display the map.",  
    "input\_schema": {  
      "type": "object",  
      "properties": {  
        "journey\_index": {  
          "type": "integer",  
          "description": "The index of the journey which plans to retrieve"  
        },  
        "plan\_index": {  
          "type": "integer",  
          "description": "The index of the plan to retrieve and display on the map"  
        },  
        "browser\_display": {  
          "type": "boolean",  
          "description": "Whether to display the map in the web browser or only to save it as a file; by default it is true"  
        }  
      },  
      "required": \["journey\_index", "plan\_index"\]  
    }  
  }

它包括两个强制索引，包含在路由器代理创建的提示中。还有一个可选的布尔参数，用于确定地图在创建时是否应显示在浏览器中，如果 LLM 推断主体的请求暗示了某件事或另一件事，则可以设置该参数。

这是在代理之间传递结构化数据的最佳设计吗？

另一种方法是让代理共享另一个数据对象。我们可以想象一个_助手参数_的数据结构，输出工件代理始终将其加载到发送给 LLM 的提示中：

Draw a journey plan on the map of London as specified in the selected plan.  
  
\=== Variable values ===  
{  
  "journey\_index": 0,  
  "plan\_index": 3  
}

如果路由器或旅程规划代理对这个想象的数据对象有写权限，那么结构化数据就可以在代理之间传递，而不局限于它们之间传递的文本提示。

至少对于当前的问题，在我运行的测试中索引没有丢失或扭曲。但是，如果代理工作流变得高度嵌套，代理之间传递的结构化数据更多，代理对代理提示是否仍然是在代理之间传递数据的可靠方式？

助理的视角和非常投入的路由器代理
----------------

我之前向旅程规划器 Vitaloid 说明了校长对旅行请求的看法。下面的泳道图说明了助理的看法和工作。

  

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLia8f7SUczLF1hlOSzrWcsK925KU4Ra8zFGsK5VGHibDeH2NvGcaWQgEoA5Gic3wNBCSyOIFHHhOSxA/640?wx_fmt=png&from=appmsg)

文本数据在组件之间传递从请求到响应的截断过程。

  

盒子里装有各种不同种类和内容的字符串，由每个盒子所在泳道的对象创建，并将字符串传递给箭头指向的对象。

当前代理流程的一个特点是，路由器不是同时创建所有三个规划代理规范，而是一次创建一个。在每个规划代理返回其计算的交通计划的元数据字符串后，路由器代理会评估情况。也就是说，它会重新处理消息并确定需要另一个规划代理调用，直到所有三个行程都规划完毕。

这提出了关于代理粒度和责任分配的重要设计考虑。使用不同的提示和工具规范，可以让路由器代理减少参与数据流，并有效地将更多工作交给子任务代理。助手可以由更多交错的代理和工具组成，每个代理和工具都有严格定义的职责。

相反，路由器代理可以配备子任务代理的所有工具，从而成为所有来回字符串的作者。虽然如今大多数 LLM 的大型上下文窗口支持这种整合设计，但这意味着 LLM 会处理大量数据，即使我们知道这些数据与解决方案无关。例如，当提示要求路线规划时，地图制作工具显然是不必要的开销。

代理和代理-工具关系的最佳配置最终面临着与传统软件架构相同的基本权衡：运营成本、交付 MVP 的时间以及可扩展性要求。此外，代理特定的考虑因素（如提示复杂性、令牌使用效率以及代理自主性和受控委托之间的平衡）也起着至关重要的作用。与许多架构决策一样，关键在于找到适合您特定用例的平衡点，同时保持系统未来发展的灵活性。

  

上面描述的代码可在 GitHub 上进行进一步实验。