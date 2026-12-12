---
eid: decccca77f29
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:10'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbumf0jbO9Wrn6ibXIlT3bquPTcMw2jxRiah2vOklkjzyAkMeYQEp7xV9nA/0?wx_fmt=jpeg)

不要解析，函数调用就够了
============

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![不要解析，调用](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuAA7Jw7VLet2q7ZoZtRHJOcnibnlicicnrQtJkmpPUPExiaawOmWqv61auA/640?wx_fmt=jpeg&from=appmsg)

_“嘿，我刚才有点想不通，LLM 提示中使用的是什么格式？”_

停止。

停止。

_**停止。**_

真的，别再用格式了。它们已经被 API 取代了，你最喜欢的 API 原语就是**函数**。

提示语：

> 以下文字来自一位网友。请用一个词来表明对方是不是混蛋，“是”、“否”或“有点”。_**只用一个词，不要包含撇号、引号、分号、冒号、类似冒号的符号、换行符、回车符、制表符等。只用一行，不要包含任何额外的解释。不要使用法语、西班牙语、德语或日语，只使用英语。不要对你的答案进行Base64编码，请保留纯文本UTF-8编码，但显然不是真正的UTF-8编码，因为你是法学硕士。保持冷静，直接回答就好了吗？**_

累了吗？那就用函数吧。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbupk9y42PMCpVicZNWhibDicmHqhBdtsecHIgTb4svUYYuvR6MoiagNQLjbQ/640?wx_fmt=png&from=appmsg)

为什么要使用函数？
=========

因为模型是为它们而训练的。数量非常多，多得离谱。

自从o3-mini 推出以来，每一款产品都力求比上一款更具代理性。“代理性”是什么意思？意思是它的**功能调用**极其顺畅。

它们无处不在
------

所有模型都使用不同的格式来表示函数和调用。有些模型使用了一些`<|call|>`不规范的格式，有些则使用特殊的 token、XML 或 JSON。说实话，这无关紧要，因为你只会**使用它们的 API**，而且 API 始终是相同的。

表现力
===

如果你想捕获一个 怎么办`rationale`？这很简单：

    @tooldef select_answer(answer:str, rationale:str):...

如果这个东西可能失败怎么办？同样，这很简单：

    @tooldef select_answer(answer:str, rationale:str):...@tooldef fail(reason:str)...

使用两个函数很像`str | None`在 Python/mypy 中声明数据类型。没错，就是求和类型。

您还可以让 LLM 多次调用一个函数。或者根本不调用。或者以其他顺序调用。

最后的文本响应最终成为日志（您可以记录！或忽略）。

这是代理
====

抛开其他人对“代理”的定义，代理使用**反向控制**。

您无需自上而下地严格控制 LLM 做什么、如何做以及为什么做，您只需**提供功能**并为 LLM 提供做事的空间。

我不会说我上面写的那些简单代码就是代理。但如果你从这个角度来思考 LLM，提供函数并让控制反转，总有一天你会惊讶地发现你竟然有这么多代理。

积极思考。

保持低水平
=====

停止使用 AI 框架！

是的，我就是其中之一。原因是它把你从**细节**中抽象出来，所以你突然不确定它到底用的是函数、JSON 还是别的什么东西。

OpenAI 聊天完成 API 目前是行业标准。**但它确实很烂**。我对这个 API 没什么意见，只是有点老了。它无法控制缓存。较新的 API 有一个`document`或`file`概念，使用这个概念可以减少提示符注入的机会。或者说，它会对提示语中未使用的部分进行垃圾回收。

但如果你正在使用人工智能框架，你可能根本不知道这些功能是否真的有用！实验室提供的 API 功能强大得惊人。你**不需要**任何额外的工具。

结论
==

继续并调用函数！

timkellogg.me