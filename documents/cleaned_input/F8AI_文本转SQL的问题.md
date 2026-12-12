---
eid: 66b296baa49b
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:24'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLOoibsYbefokK3lK1yALiaiaNOPyRNfA7e8IwI8qJfbCGFhhNpLg6jtL310NCj8AcUVwsj3OVLiaVNEQ/0?wx_fmt=jpeg)

文本转SQL的问题
=========

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLOoibsYbefokK3lK1yALiaiaNbsWSUfzLOavia4LYVQvQoYKSibylzibCOTMHUOcia1iaoLsCucPZgPRPTlA/640?wx_fmt=jpeg&from=appmsg)

当软件开发人员意识到 GPT3.5 可以编写语法正确的 SQL 时，人们竞相将文本转 SQL 构建到一切之中。自 W22 以来，每个 YCombinator 批次都包含一些“与数据聊天” 的初创公司，数据平台添加了自然语言界面，SaaS 供应商推出了可以回答关系数据问题的AI 助手。虽然这些模型的准确性在学术基准测试中不断提高（必须建立新的基准测试！），但基于文本转 SQL 构建的功能充其量只是平庸之作，最糟糕的情况是令人讨厌。有些人甚至开始质疑用户是否真的想要这些功能，尽管实际上几乎没有任何解决方案可以奏效。

在继续之前，让我们指出文本到 SQL 功能分为两大产品类别：

1.  SQL 副驾驶员——将初稿 SQL 提交给可以修改它的数据科学家
    
2.  自然语言查询\- 循环中没有人参与，用户看不到中间 SQL 或底层模式
    

本博客的重点是情况2，其中用户不是数据科学家并且不熟悉他们正在查询的模式。

对于后一种自然语言查询的情况，有两种看法：

1.  通过数据仓库自助服务 —您是一家小型公司或大型企业。您已投入大量资金以实现“数据驱动”。这包括建立数据仓库、来自各种来源的管道和大量 BI 仪表板。组织中仍然很少有人使用这些数据，数据团队抱怨业务团队的请求太多。如果分析业务团队能够直接从数据仓库自助服务，那么就会做出更好的决策，利润肯定会增加。
    
2.  SaaS 应用程序中的自然语言界面 —您是一家 SaaS 公司（CRM、HR + 薪资、分析等）的 CTO。现在是 2024 年，您必须成为一家 AI 公司。用户喜欢 ChatGPT，因此他们也一定喜欢通过 AI 助手与您的软件进行交互。工程资源被转移到构建基于 LLM 的 AI 助手，该助手可以从生产数据库中检索数据，而不是通过仪表板和报告指向和单击。
    

这两种愿景似乎都合理。那么，自 ChatGPT 问世两年来，花费了数百万美元，为什么这两种愿景都无法成为现实呢？现有的文本到 SQL 方法大致如下：

1.  将该工具连接到您现有的关系数据库，以连接到架构、表、列或视图的子集
    
2.  通过提供经过验证的样本来添加“上下文”，以便进行少量提示或微调。通过分块和添加来自非结构化来源（如业务文档）的元数据来添加更多上下文。
    
3.  构建一个 LLM 代理，以构建具有最相关语义上下文的提示，针对数据库执行它，并迭代以从错误中恢复
    

简而言之，他们试图让 LLM 理解由软件开发人员设计的数据集和模式，通过撒一些神奇的精灵粉尘（上下文）来优化读写性能。因此，解决方案如下：

*   非确定性——类似的提示可以产生不同的答案，如下例所示。
    
*   难以训练——添加上下文所花费的时间与最终的准确率之间没有直接关系。这是一种反复试验的方法。
    
*   不准确——根据上述结果，真实场景的准确率为 60%
    

以下是一个真实世界中的简单问题示例，该问题来自单个表，即使添加了广泛的配置和上下文，也会生成不确定的结果。该表是`leads`为医疗保健业务记录的营销数据，问题是`What are the top 3 most common reasons for losing a patient?`

CREATE TABLE leads (   
  facility INT64,   
  sales\_id INT64,   
  patient\_id INT64,   
  source STRING,   
  cost INT64,   
  campaign\_effectiveness STRING,   
  zip\_code INT64,   
  lost\_reasons STRING,   
  lead\_id INT64,   
  status STRING,   
  email STRING,   
  initial\_contact\_date DATE,   
  last\_contact\_date DATE);

已扫描上表并确定了低基数列：`status`列是低基数，因为它只能具有`converted`、`lost`或 的值`In progress`。此外，管理员还提供了经过验证的“黄金 SQL”，用于一些简短的提示和列的附加描述。

然而，一流的文本转 SQL 代理仍然会产生以下两个答案：

\-- Question: What are the top 3 most common reasons for losing a patient?  
  
\-- First potential answer produced around ~80% of the time  
\-- filters for distinct patient\_id but not on status   
SELECT lost\_reasons, COUNT(distinct patient\_id) AS number\_of\_patients\_lost   
FROM \`leads\`   
WHERE lost\_reasons IS NOT NULL   
GROUP BY lost\_reasons   
ORDER BY number\_of\_patients\_lost DESC   
LIMIT 3  
  
\-- Second potential answer produced around ~20% of the time  
\-- Assumes a patient\_id can be lost multiple time and filters on status = 'Lost'   
SELECT lost\_reasons, COUNT(patient\_id) AS number\_of\_patients\_lost  
FROM \`leads\`  
WHERE lost\_reasons IS NOT NULL AND status \= 'Lost'  
GROUP BY lost\_reasons  
ORDER BY number\_of\_patients\_lost DESC  
LIMIT 3

上述两个 SQL 语句根据数据得出的答案不同。这并不奇怪，因为即使对于一个没有额外信息的 SQL 熟练者来说，这两个答案都可能是正确的。事实上，如果数据干净，甚至可以假设这两个答案应该相同：如果每个`patient_id`只能成为一次潜在客户，并且对于任何丢失的潜在客户，`status`和都`lost_reasons`被正确记录。但在现实世界中，结构化数据很混乱，这种情况很常见。

为了使自然语言查询发挥作用，数据集必须围绕用户将从数据中提出的问题进行建模。对于我们上面的例子，`lost_lead`需要有一个确定性的指标。然而，从原始数据模式中得出一组确定性的指标来涵盖所有 KPI 是一项极其困难且需要手动完成的任务。我将在以后的文章中详细介绍如何简化这一过程。