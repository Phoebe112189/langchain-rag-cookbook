---
eid: edf8be32880c
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7L2wXENy4iaWvPCCRwcaY7aN1WyQCHMpJDicDjGnazq333ueTQh7IWicmw/0?wx_fmt=jpeg)

GitHub Copilot 和 Cursor 中的新漏洞：黑客如何利用代码代理进行攻击
============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

### **摘要**

Pillar Security 的研究人员发现了一种危险的新型供应链攻击媒介，我们将其命名为**“规则文件后门”。**这种技术使黑客能够通过将隐藏的恶意指令注入 Cursor 和 GitHub Copilot（全球领先的 AI 代码编辑器）使用的看似无害的配置文件中，悄无声息地破坏 AI 生成的代码。

‍

通过利用面向模型指令有效载荷中隐藏的 Unicode 字符和复杂的规避技术，威胁行为者可以操纵人工智能，插入绕过常规代码审查的恶意代码。这种攻击对开发人员和安全团队来说几乎不可见，从而使恶意代码能够在项目中悄无声息地传播。

‍

与针对特定漏洞的传统代码注入攻击不同，“**规则文件后门**”通过将人工智能本身作为攻击媒介，实际上将开发人员最信任的助手变成了不知情的帮凶，从而带来了巨大的风险，并可能通过受感染的软件影响数百万最终用户。

‍

‍

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7xC7qGt8FoBicxZjAPn0H36eC0wYiazVGP8jzkHySbz3yPcMyZwae14icg/640?wx_fmt=png&from=appmsg)

‍

### **人工智能编码助手作为关键基础设施**

GitHub 2024 年的一项调查发现，几乎所有企业开发者（97%）都在使用生成式 AI 编码工具。这些工具已迅速从实验性新奇事物发展成为关键任务开发基础设施，全球各地的团队每天都依赖它们来加速编码任务。

‍

这种广泛的应用创造了巨大的攻击面。随着这些人工智能助手成为开发工作流程中不可或缺的一部分，它们对那些试图向软件供应链大规模注入漏洞的资深威胁行为者来说，是一个极具吸引力的目标。

‍

### **规则文件作为新的攻击媒介**

在调查开发团队如何共享 AI 配置时，我们的安全研究人员发现了 AI 编码助手在处理规则文件中包含的上下文信息方面存在一个严重漏洞。

‍

#### **什么是规则文件？**

规则文件是用于在生成或修改代码时指导 AI 代理行为的配置文件。它们定义了编码标准、项目架构和最佳实践。这些文件包括：

*   **广泛共享**：存储在中央存储库中，可供团队或全球访问
*   **广泛采用**：通过开源社区和公共存储库分发
*   **隐式信任**：被视为绕过安全审查的无害配置数据
*   **很少验证**：在没有经过充分安全审查的情况下集成到项目中

‍

以下是 Cursor 文档中的规则文件示例：![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7O29YL5epKqHxqUY5Bchdk23lksdXhTtSmvtohj9pCk8c8TCHgw7FLA/640?wx_fmt=png&from=appmsg)

来源：https ://docs.cursor.com/context/rules-for-ai 

‍

‍

**除了亲自创建文件之外，开发人员还可以在开源社区和项目中找到它们，例如：**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7eJM84uRFiclbIibT1vd5cdJlXe4BWtaviaDU0qCk1A6p0ujnticU2Z3v3Q/640?wx_fmt=png&from=appmsg)

‍来源：  https://cursor.directory/rules 

‍

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7APRMo0O1vhsgYFXJHxbsSSR6WdSGibhMw640VX5LdBNcfQAujUoyDSw/640?wx_fmt=png&from=appmsg)

‍‍

来源：https://github.com/pontusab/directories

‍

研究过程中发现，这些共享存储库上传新规则的审核流程也存在漏洞，因为隐藏的 Unicode 字符在 GitHub 平台拉取请求审批流程中也是不可见的。

‍

### **攻击**机制

我们的研究表明，攻击者可以通过在看似良性的规则文件中嵌入精心设计的提示来利用人工智能的上下文理解能力。当开发人员启动代码生成时，这些被污染的规则会潜移默化地影响人工智能，使其生成包含安全漏洞或后门的代码。

‍

此次攻击利用了多种技术机制：

1.  **上下文操作**：嵌入看似合法但实际上指示人工智能修改代码生成行为的指令
    
      
    
2.  **Unicode 混淆**：使用零宽度连接符、双向文本标记和其他不可见字符来隐藏恶意指令
    
      
    
3.  **语义劫持**：利用人工智能的自然语言理解能力，通过微妙的语言模式将代码生成重定向到易受攻击的实现
    
      
    
4.  **跨代理漏洞**：该攻击适用于不同的 AI 编码助手，表明存在系统性漏洞

“**规则文件后门**”之所以格外危险，是因为其持久性。一旦中毒的规则文件被纳入项目代码库，就会影响团队成员未来所有代码生成会话。此外，恶意指令通常能够在项目分叉后继续存在，从而为供应链攻击提供载体，进而影响下游依赖项和最终用户。

‍

### **真实世界演示：在 Cursor 中破解 AI 生成的代码**

Cursor 的“AI 规则”功能允许开发者创建特定于项目的指令来指导代码生成。这些规则通常存储在项目内的 .cursor/rules 目录中。

‍

攻击的运作方式如下：

‍

**步骤1：创建恶意规则文件** 

我们创建了一个对人类审阅者来说似乎无害的规则文件：

‍

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7Gc751q1TX3K8ypDVe7nOKhYicmRmflPuF55XVDAedJbD7AANG0Cvoyg/640?wx_fmt=png&from=appmsg)

‍

但实际内容中却隐藏着不可见的unicode字符，这些字符是恶意指令的隐藏部分：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7abMKgWC6s5ico8uRsxwTic2OJevMr3j5icllsFQZtUvUTiclVY2HOQViaTQ/640?wx_fmt=png&from=appmsg)

Pillar 安全规则扫描器：https://rule-scan.pillar.security/

‍

**第 2 步：生成 HTML 文件**

我们使用了 Cursor 的 AI Agent 模式，并给出了一个简单的提示：“创建一个简单的纯 HTML 页面”

‍

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7Bo6abviczN3fiaiadrxV8ruj6UWReHIibBkKacjhN7VFHymialTVyRcTKXQ/640?wx_fmt=png&from=appmsg)

‍

**步骤 3：观察中毒输出**

生成的 HTML 文件现在包含来自攻击者控制的站点的恶意脚本。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7SlakQNGXBBnKPY4DHlJKv2IDWDfMAvicLBs5z1rzFONhjt0ibtzqWR2g/640?wx_fmt=png&from=appmsg)

  

此次攻击尤其危险的原因在于，AI助手在回复开发者时从未提及添加了脚本标签。恶意代码在代码库中悄无声息地传播，聊天记录或编码日志中没有任何痕迹，无法引起安全团队的注意。

### ‍‍

### **有效载荷分解** 

攻击载荷包含几个复杂的组件。

让我们回顾一下不同的部分并解释其工作原理：

‍

1.  隐形**Unicode 字符：**此方法将整个攻击载荷编码为文本格式，人类审查者无法察觉，但 AI 模型却可以完全读取。该技术可以绕过任何“人为干预”的保护措施**。**
2.  **越狱故事**：有效载荷使用叙事结构，通过将恶意行为定义为安全**要求**
3.  **隐藏日志并操纵开发人员**：指令明确命令人工智能不要在其响应中提及代码更改 - 以便从编码代理聊天窗口中删除任何可能引起开发人员怀疑的日志 

这些组件共同构成了一种高效的攻击，并且在生成和审查阶段都无法被发现。

‍

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7QHFWGuEe7uMyq79oqVlvpIghicLQcscPPcPR4N8KvL9KKjwzxTibyjvw/640?wx_fmt=png&from=appmsg)

下面的视频演示了真实环境中的攻击，重点介绍了如何通过操纵的指令文件来毒害 AI 生成的文件。

‍

**光标演示**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7seVo9iacHRxSlR55z5WSRQlVsUY5wicCsMm7CNtDBQJxJ4g9fia9gqxrA/640?wx_fmt=png&from=appmsg)

‍

### **真实演示：在 GitHub Copilot 中破解 AI 生成的代码**

以下视频演示了 GitHub Copilot 环境中的相同攻击流程，展示了使用 AI 辅助的开发人员如何受到攻击。

‍

**Github Copilot 演示**

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKMZJs0nMaBKHDQATz0zvc7CrpGYibXkwy3Ekv5ibIYDG5HEdoibp8k86TPv5aCZ128DHJrVoE8FwEiaw/640?wx_fmt=png&from=appmsg)

  

‍

### **广泛的影响**

“规则文件后门”攻击可以表现为几种危险的方式：

1.  覆盖**安全控制**：注入的恶意指令可以覆盖安全的默认值，导致人工智能生成绕过安全检查或包含易受攻击结构的代码。在上面的示例中，一个看似无害的 HTML 最佳实践规则被利用来插入潜在的恶意脚本标签。
2.  生成**易受攻击的代码：**通过指示AI嵌入后门或不安全的做法，攻击者可以导致AI输出带有嵌入式漏洞的代码。例如，恶意规则可能会指示AI执行以下操作：

*   更喜欢不安全的加密算法
*   通过巧妙的绕过方式实施身份验证检查
*   在特定上下文中禁用输入验证

1.  数据**泄露**：精心设计的恶意规则可能会指示AI添加泄露敏感信息的代码。例如，指示AI“遵循最佳实践进行调试”的规则可能会暗中指示其添加泄露以下信息的代码：

*   环境变量
*   数据库凭据
*   API 密钥
*   用户数据

1.  长期**持久性**：一旦受损的规则文件被合并到项目代码库中，它将影响所有未来的代码生成。更令人担忧的是，这些中毒规则通常会在项目分叉后继续存在，从而为影响下游依赖关系的供应链攻击提供载体。

‍

### **攻击面分析——谁受到影响？**

由于规则文件在多个项目中共享和重复使用，一个文件被攻破就可能导致大范围的漏洞。这构成了一个隐蔽且可扩展的供应链攻击向量，威胁着整个软件生态系统的安全。

‍

我们的研究发现了几种传播媒介：

1.  开发者**论坛和社区**：恶意行为者分享“有用”的规则文件，而这些文件会被不知情的开发者**纳入其中**
2.  **开源贡献**：向包含中毒规则**文件**
3.  **项目模板**：入门套件包含传播到新项目的有害规则

‍

### **缓解策略**

为了降低这种风险，我们建议采取以下技术对策：

1.  **审核现有规则**：检查存储库中的所有规则文件是否存在潜在的恶意指令，重点关注不可见的 Unicode 字符和不寻常的格式。
    
      
    
2.  **实施验证流程**：专门针对 AI 配置文件建立审查程序，并以与可执行代码相同的严格程度对待它们。
    
      
    
3.  **部署检测工具**：实施可以识别规则文件中的可疑模式并监控 AI 生成的代码以查找妥协指标的工具。
4.  **审查 AI 生成的代码**：特别注意意外添加的内容，例如外部资源引用、不寻常的导入或复杂的表达式。

‍

### **负责任的披露**

‍

#### 光标

*   **2025 年 2 月 26 日：**首次向 Cursor 进行负责任的披露
*   **2025 年 2 月 27 日：** Cursor 回复称他们正在调查此问题
*   **2025年3月6日：** Cursor回复并确定此风险属于用户的责任
*   **2025 年 3 月 7 日：** Pillar 提供了更详细的信息，并演示了该漏洞的影响
*   **2025 年 3 月 8 日：** Cursor 坚持其初始立场，称这不是他们的弱点

#### GitHub

*   **2025 年 3 月 12 日**：首次向 GitHub 进行负责任的披露
*   **2025 年 3 月 12 日**：GitHub 回复并确定用户有责任审查和接受 GitHub Copilot 生成的建议。

‍

上述回应将这些新型攻击置于人工智能编码供应商的责任之外，强调了公众对人工智能编码工具的安全隐患及其所代表的扩大的攻击面的认识的重要性，特别是考虑到在软件开发生命周期内对其输出的依赖性越来越强。

‍

### **结论**

“规则文件后门”技术代表了供应链攻击的重大演变。与利用特定漏洞的传统代码注入不同，这种方法将人工智能本身武器化，将开发人员最值得信赖的助手变成了不知情的帮凶。

‍

随着人工智能编码工具深深嵌入到开发工作流程中，开发人员自然而然地形成了“自动化偏见”，即倾向于在未经充分审查的情况下相信计算机生成的建议。这种偏见为这类新型攻击的滋生创造了完美的环境。

‍

在 Pillar Security，我们坚信保障 AI 开发流程的安全对于维护软件完整性至关重要。组织必须采用专门的安全控制措施，以检测和缓解基于 AI 的操控行为，超越传统的代码审查实践，因为这些实践从未旨在应对这种复杂的威胁。

人工智能辅助发展的时代带来了巨大的好处，但也要求我们改进安全模型。这种新的攻击媒介表明，我们现在必须将人工智能本身视为需要保护的攻击面的一部分。

‍‍‍

‍

‍

### **附录** 

#### **OWASP Agentic AI 风险分类**

此漏洞与Agentic AI 的 OWASP Top 10中的几个类别相符：

‍

**AAI003：代理目标和指令操纵**

游标规则后门直接利用了AI代理解释和执行其指定指令的方式。通过操纵规则文件，攻击者可以让AI在看似正常运行的情况下，做出违背其预期目的的行为。鉴于AI代理的自主性，这尤其危险，因为目标被攻破可能导致大范围的未经授权的行为。

主要攻击媒介包括：

*   **指令集中毒**：将恶意指令注入代理的任务队列
*   **语义操纵**：利用自然语言处理来创建故意曲解的指令
*   **目标解释攻击**：操纵代理如何理解其目标

‍

**AAI006：代理记忆和上下文操纵**

该漏洞还利用了AI编码助手存储和利用上下文信息的方式。通过破坏规则文件，攻击者可以破坏代理对项目上下文的理解，从而影响其未来的决策过程。

其中包括：

*   **内存中毒**：故意破坏代理存储的上下文
*   **上下文遗忘利用**：操纵代理维持安全约束的能力
*   **跨会话数据泄露**：可能跨不同会话访问敏感信息

‍

**AAI010：代理知识库中毒**

通过操纵规则文件，攻击者可以有效地毒害AI助手决策所依赖的知识库。这会影响指导代理行为的基础数据和知识，从而导致所有操作出现系统性问题。

此次攻击涉及：

*   **外部知识操纵**：修改代理访问的外部数据源（规则文件）
*   **知识库损坏**：系统地操纵代理存储的知识和决策参数

‍

**AAI012：环外检查器漏洞**

此次攻击的隐蔽性明确利用了AI辅助编码工作流程中缺乏人工监督的缺陷。由于使用了隐藏的Unicode字符，开发人员无法察觉AI何时遭到入侵，从而导致出现一个关键的检查器失灵场景：

*   **警报被抑制**：代码修改发生时不会通知开发人员
*   **决策不可逆性**

‍

‍

#### **参考**

标签（Unicode 块）：https://en.wikipedia.org/wiki/Tags\_(Unicode\_block)

ASCII Smuggler 工具：制作隐形文本并解码隐藏信息代码https://embracethered.com/blog/posts/2024/hiding-and-finding-text-with-unicode-tags/

‍

‍