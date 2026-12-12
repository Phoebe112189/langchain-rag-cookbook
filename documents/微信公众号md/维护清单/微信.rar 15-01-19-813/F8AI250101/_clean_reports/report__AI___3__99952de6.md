# 删除报告：我在构建_AI_代理时犯的_3_大错误.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/我在构建_AI_代理时犯的_3_大错误.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__AI___3__99952de6.md

## 统计
- 原始行数: 110
- 正则后行数: 97
- 最终行数: 97
- 正则删除行数(估算): 25
- LLM二次删除行数: 0
- 最终删除行数(估算): 25
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9BPLEjtpsWWH1icSDHWRkBTWJFnVCICEC8heYxUdpQF4qTvAeezltrlw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9x93o2FkwJYjbibALroG6qKBAv8xzNWVC8KKOll5BiaNzRIvAqjTBXrsQ/640?wx_fmt=png&from=appmsg)
- 代理已经成为人工智能领域的热门话题，和你们许多人一样，我最初想知道：“为什么我不能让我的 LLM 帮我做这个任务呢？”“提示模型和使用代理人有什么区别？”“哦不，我还要学习另一个人工智能概念吗？” 
- 这段旅程并非一帆风顺。和许多处于探索阶段的开发人员一样，我在构建个人助理应用的过程中也犯过错误。每一次失误都让我学到了宝贵的经验教训，改进了我构建代理的方法。 
- 在这篇文章中，我将分享我最常犯的三个错误，希望通过“公开建造”，我可以帮助您避免这些相同的陷阱。让我们开始吧！ 
- 我最初创建了一些模糊的提示，例如“您是一位乐于助人的助理，可以给人们发送电子邮件、创建文档并执行其他操作任务。请始终保持简洁明了的专业语气。”我假设，由于代理可以使用电子邮件工具和文档工具，因此他们会直观地了解何时以及如何正确使用它们。然而，事实并非如此，我的提示根本不够。 
- ![改进提示的图像，以“您是一位智能操作助手，可根据提供的行动项和附带上下文执行任务......”开头](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9fEBKJZWVFbbmib4Imb7wfGRPSbTKIjISyqjqptmD697gP4ZxI6IjwvA/640?wx_fmt=png&from=appmsg)
- 我从根本上误解了如何有效地提示代理。一旦我开始编写像上面这样的详细系统提示，在需要时提供示例，并在可能的情况下引用工具名称，我的代理的表现就会显著提高。 
- ![使用多种工具使代理超载的示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9MZnyZ27gKAPIiaA6danDviaeRZViaqyCyE6IJF8nAPA76WDP6qucFHCow/640?wx_fmt=png&from=appmsg)
- 我发现我的代理被各种选项弄得不知所措，难以管理复杂任务和多步骤请求（例如“访问此文档 \[文档链接\]，总结它，然后起草电子邮件”）中的上下文。代理会采取错误的步骤，忘记流程中的步骤，或者混淆 Google Docs 工具、URL 工具和幻觉中的 LLM 回复。此外，响应时间会根据任务的复杂程度而大幅增加。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9GtPwKLlo587REfCeoDbnytliaVlmknQRU0kE33SLNiaprzFOnN8zv4lQ/640?wx_fmt=png&from=appmsg)
- 这个错误让我明白，复杂的人工智能工作流程受益于分工，就像人类一样。每个代理都应该有明确界定的范围，并为特定工作配备合适的工具。只需确保正确分配和描述这些工具和工作即可。 
- 这让我犯了第三个错误，也可能是最严重的错误。在改进了我的代理提示并实现了多代理架构后，我以为我走上了正确的道路。但我很快遇到了另一个障碍：我的工具没有得到正确使用，或者在某些情况下根本没有使用。这让我在代理开发过程中犯了第二个错误，即没有正确命名或描述代理的每个工具。 
- 如果名称和描述不明确，代理有时会难以始终做出正确的决定，无法使用该工具，或者使用不当。如果出现上述描述，代理会尝试使用 URL 工具，而不是通过具有适当权限的 Google Docs API 访问文档。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9xqwjRKknIOsTBNsAPE2y0RZOiakq7FKcKia7hCRJpePyTo2ySibonrkOA/640?wx_fmt=png&from=appmsg)
- 改进立竿见影，意义重大。有了更清晰的命名约定和更详细、更规范的描述，代理开始始终如一地为每项任务选择正确的工具。工具描述本质上是代理的 API 文档。通过这个错误，我了解到代理就像 LLM 一样，其有效性取决于您提供的有关其可用工具的信息。 
- 在克服了这三个错误（低估提示的重要性、代理工具超载以及工具实施不力）之后，我对有效代理开发获得了宝贵的见解。 
- 对于那些正在踏上自己的代理构建之旅的人来说，我希望你能从这篇文章中学到一两件事。人工智能代理领域仍在快速发展和演变——今天行之有效的方法可能会随着模型的改进而改变。 
- 这个个人助理应用程序有什么用？ 
- 这位个人助理使用人工智能代理来处理多项任务、多步骤任务等，例如起草电子邮件、总结会议记录以及从数据库中检索知识。 
- 什么是 Langflow，为什么要使用它？ 
- 使用了什么工具？  
- 在哪里可以找到流程文件？ 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9BPLEjtpsWWH1icSDHWRkBTWJFnVCICEC8heYxUdpQF4qTvAeezltrlw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9x93o2FkwJYjbibALroG6qKBAv8xzNWVC8KKOll5BiaNzRIvAqjTBXrsQ/640?wx_fmt=png&from=appmsg)
- 代理已经成为人工智能领域的热门话题，和你们许多人一样，我最初想知道：“为什么我不能让我的 LLM 帮我做这个任务呢？”“提示模型和使用代理人有什么区别？”“哦不，我还要学习另一个人工智能概念吗？” 
- 这段旅程并非一帆风顺。和许多处于探索阶段的开发人员一样，我在构建个人助理应用的过程中也犯过错误。每一次失误都让我学到了宝贵的经验教训，改进了我构建代理的方法。 
- 在这篇文章中，我将分享我最常犯的三个错误，希望通过“公开建造”，我可以帮助您避免这些相同的陷阱。让我们开始吧！ 
- 我最初创建了一些模糊的提示，例如“您是一位乐于助人的助理，可以给人们发送电子邮件、创建文档并执行其他操作任务。请始终保持简洁明了的专业语气。”我假设，由于代理可以使用电子邮件工具和文档工具，因此他们会直观地了解何时以及如何正确使用它们。然而，事实并非如此，我的提示根本不够。 
- ![改进提示的图像，以“您是一位智能操作助手，可根据提供的行动项和附带上下文执行任务......”开头](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9fEBKJZWVFbbmib4Imb7wfGRPSbTKIjISyqjqptmD697gP4ZxI6IjwvA/640?wx_fmt=png&from=appmsg)
- 我从根本上误解了如何有效地提示代理。一旦我开始编写像上面这样的详细系统提示，在需要时提供示例，并在可能的情况下引用工具名称，我的代理的表现就会显著提高。 
- ![使用多种工具使代理超载的示例](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9MZnyZ27gKAPIiaA6danDviaeRZViaqyCyE6IJF8nAPA76WDP6qucFHCow/640?wx_fmt=png&from=appmsg)
- 我发现我的代理被各种选项弄得不知所措，难以管理复杂任务和多步骤请求（例如“访问此文档 \[文档链接\]，总结它，然后起草电子邮件”）中的上下文。代理会采取错误的步骤，忘记流程中的步骤，或者混淆 Google Docs 工具、URL 工具和幻觉中的 LLM 回复。此外，响应时间会根据任务的复杂程度而大幅增加。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9GtPwKLlo587REfCeoDbnytliaVlmknQRU0kE33SLNiaprzFOnN8zv4lQ/640?wx_fmt=png&from=appmsg)
- 这个错误让我明白，复杂的人工智能工作流程受益于分工，就像人类一样。每个代理都应该有明确界定的范围，并为特定工作配备合适的工具。只需确保正确分配和描述这些工具和工作即可。 
- 这让我犯了第三个错误，也可能是最严重的错误。在改进了我的代理提示并实现了多代理架构后，我以为我走上了正确的道路。但我很快遇到了另一个障碍：我的工具没有得到正确使用，或者在某些情况下根本没有使用。这让我在代理开发过程中犯了第二个错误，即没有正确命名或描述代理的每个工具。 
- 如果名称和描述不明确，代理有时会难以始终做出正确的决定，无法使用该工具，或者使用不当。如果出现上述描述，代理会尝试使用 URL 工具，而不是通过具有适当权限的 Google Docs API 访问文档。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKUosfCw3qDSSzEiczEtuWr9xqwjRKknIOsTBNsAPE2y0RZOiakq7FKcKia7hCRJpePyTo2ySibonrkOA/640?wx_fmt=png&from=appmsg)
- 改进立竿见影，意义重大。有了更清晰的命名约定和更详细、更规范的描述，代理开始始终如一地为每项任务选择正确的工具。工具描述本质上是代理的 API 文档。通过这个错误，我了解到代理就像 LLM 一样，其有效性取决于您提供的有关其可用工具的信息。 
- 在克服了这三个错误（低估提示的重要性、代理工具超载以及工具实施不力）之后，我对有效代理开发获得了宝贵的见解。 
- 对于那些正在踏上自己的代理构建之旅的人来说，我希望你能从这篇文章中学到一两件事。人工智能代理领域仍在快速发展和演变——今天行之有效的方法可能会随着模型的改进而改变。 
- 这个个人助理应用程序有什么用？ 
- 这位个人助理使用人工智能代理来处理多项任务、多步骤任务等，例如起草电子邮件、总结会议记录以及从数据库中检索知识。 
- 什么是 Langflow，为什么要使用它？ 
- 使用了什么工具？  
- 在哪里可以找到流程文件？ 
