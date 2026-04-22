# 删除报告：OpenAI研究科学家_从Transformer的历史塑造AI的未来（演讲）.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/OpenAI研究科学家_从Transformer的历史塑造AI的未来（演讲）.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__OpenAI___Transformer_AI__59d71553.md

## 统计
- 原始行数: 283
- 正则后行数: 250
- 最终行数: 250
- 正则删除行数(估算): 29
- LLM二次删除行数: 0
- 最终删除行数(估算): 29
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWtcXTo6iaFHsiafXqXwRaTbicpfV8cbJK3EFAZCcS2sDDRIwTyoRicic3vTw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 作者本人总结 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWHnreEYf3718D0dsI685g8w9JSgO5qFp0DY1D3czgpdRt0BfZLfxEwA/640?wx_fmt=png&from=appmsg)
- AI发展迅猛，难以跟上。与其耗尽精力追赶最新进展，我们应该研究变化本身。 
- 第一步是识别和理解变化背后的主导驱动力。对于AI而言，一个显著的驱动力脱颖而出：指数级下降的算力成本，以及利用这种算力逐步扩展的端到端模型。 
- 但这并不意味着我们应该盲目采用最端到端的方法，因为这种方式在实践上不可行。相反，我们应根据当前1）算力、2）数据、3）学习目标、4）架构的水平，寻找一个“最优”的结构来添加。换句话说，哪种最端到端的结构刚开始显现生命迹象？这些结构更具扩展性，在规模扩大时最终会超越那些结构更多的方案。 
- 之后，当这四个因素之一或多个有所提升（例如，我们获得了更多算力或发现了更具扩展性的架构），我们就该重新审视之前添加的结构，去掉那些阻碍进一步扩展的部分，反复进行这一过程。 
- 作为研究社区，我们热衷于添加结构，但很少愿意移除它们。我们需要做更多清理工作。 
- 本次讲座中，我以Transformer架构的早期历史为例，探讨了过去哪些结构是合理的添加，以及它们现在为何不再重要。 
- 我发现比较编码器-解码器（encoder-decoder）和仅解码器（decoder-only）架构特别有启发性。例如，编码器-解码器有个结构特点：输入和输出由独立参数处理；而仅解码器则对两者使用共享参数。在Transformer刚推出时，以翻译为主评估任务，输入是一种语言，输出是另一种语言，独立参数显得自然。 
- 但在现代多轮对话界面的语言模型中，这个假设变得别扭。当前轮的输出成为下一轮的输入，为什么要分开处理呢？ 
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWEplibZjGqvEOjEtg8NP3r0tosjibuGKgQRsJSiaFMy5MCPiaSlhx7HqJUg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWEVwnGicQe5R8GficRmibhTdtWmalr8wTVF3H4x6qPNE1TsQQFsOwpySrQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUW1ZbibHJNm2oOqIHq9ExlgOOQlWt9CCg3OvBEicGhfkw1Auww9icF6GCkw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWRjhlFwr8O6kXRW8NvNWnVzuN7mCwIPw5RvcaIcvfbGibPWZJoc9ib5fQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWLOnfXsJwQlVM8GoPeZkbb88bOvANiahk2nW4KdXEJ6hibPdbHK8wHJBQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWPQgoyjV18D0CjSskG1v7tqmyXmmtuIVItspPJZTkQicPibXeXMXMTfcQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWOmNohicoRyHAMbCygvj1GwQ6yFL3V9JM27MLmhVyrQoOJ89rDUe38mw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWEfzF5iceCEiabfouyRoafJCbs9aqibiawUEhGoYgLBmXYThn5eoB4GqO7w/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWb4fhcqiadxj5ymng3cCA6NxvRMzBiaAOQ6P1V3F7sdE6XOLnWw4mX7cQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWJ0CscW7htwBzr9FUTNgKmzLl3eeGNmoJ4iaNrJQSC3zxYbSekSgH9Sw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWNaZNSnBiblg1U9UQGddlVlUFHy0341red2B4ia8OvYkJf2aic2R8Smg7g/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWKn4gibWOIQ1xVnOm0UdGg6hiaeTp7ibNZrBADiaLFiaibqdM8wHkluoqTmYA/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWMib6ysyoqMIZBCHRkuOODAMuDG8icRIGt6zeK4nibxC8FNXSgpRmk6lPA/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWYIY5R3PtrZ7hhscWkmhWdUz9fRQnl4SqWzyCsWYYNOH7PrKAWe38Hw/640?wx_fmt=jpeg&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWtcXTo6iaFHsiafXqXwRaTbicpfV8cbJK3EFAZCcS2sDDRIwTyoRicic3vTw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 作者本人总结 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWHnreEYf3718D0dsI685g8w9JSgO5qFp0DY1D3czgpdRt0BfZLfxEwA/640?wx_fmt=png&from=appmsg)
- AI发展迅猛，难以跟上。与其耗尽精力追赶最新进展，我们应该研究变化本身。 
- 第一步是识别和理解变化背后的主导驱动力。对于AI而言，一个显著的驱动力脱颖而出：指数级下降的算力成本，以及利用这种算力逐步扩展的端到端模型。 
- 但这并不意味着我们应该盲目采用最端到端的方法，因为这种方式在实践上不可行。相反，我们应根据当前1）算力、2）数据、3）学习目标、4）架构的水平，寻找一个“最优”的结构来添加。换句话说，哪种最端到端的结构刚开始显现生命迹象？这些结构更具扩展性，在规模扩大时最终会超越那些结构更多的方案。 
- 之后，当这四个因素之一或多个有所提升（例如，我们获得了更多算力或发现了更具扩展性的架构），我们就该重新审视之前添加的结构，去掉那些阻碍进一步扩展的部分，反复进行这一过程。 
- 作为研究社区，我们热衷于添加结构，但很少愿意移除它们。我们需要做更多清理工作。 
- 本次讲座中，我以Transformer架构的早期历史为例，探讨了过去哪些结构是合理的添加，以及它们现在为何不再重要。 
- 我发现比较编码器-解码器（encoder-decoder）和仅解码器（decoder-only）架构特别有启发性。例如，编码器-解码器有个结构特点：输入和输出由独立参数处理；而仅解码器则对两者使用共享参数。在Transformer刚推出时，以翻译为主评估任务，输入是一种语言，输出是另一种语言，独立参数显得自然。 
- 但在现代多轮对话界面的语言模型中，这个假设变得别扭。当前轮的输出成为下一轮的输入，为什么要分开处理呢？ 
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWEplibZjGqvEOjEtg8NP3r0tosjibuGKgQRsJSiaFMy5MCPiaSlhx7HqJUg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWEVwnGicQe5R8GficRmibhTdtWmalr8wTVF3H4x6qPNE1TsQQFsOwpySrQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUW1ZbibHJNm2oOqIHq9ExlgOOQlWt9CCg3OvBEicGhfkw1Auww9icF6GCkw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWRjhlFwr8O6kXRW8NvNWnVzuN7mCwIPw5RvcaIcvfbGibPWZJoc9ib5fQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWLOnfXsJwQlVM8GoPeZkbb88bOvANiahk2nW4KdXEJ6hibPdbHK8wHJBQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWPQgoyjV18D0CjSskG1v7tqmyXmmtuIVItspPJZTkQicPibXeXMXMTfcQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWOmNohicoRyHAMbCygvj1GwQ6yFL3V9JM27MLmhVyrQoOJ89rDUe38mw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWEfzF5iceCEiabfouyRoafJCbs9aqibiawUEhGoYgLBmXYThn5eoB4GqO7w/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWb4fhcqiadxj5ymng3cCA6NxvRMzBiaAOQ6P1V3F7sdE6XOLnWw4mX7cQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWJ0CscW7htwBzr9FUTNgKmzLl3eeGNmoJ4iaNrJQSC3zxYbSekSgH9Sw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWNaZNSnBiblg1U9UQGddlVlUFHy0341red2B4ia8OvYkJf2aic2R8Smg7g/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWKn4gibWOIQ1xVnOm0UdGg6hiaeTp7ibNZrBADiaLFiaibqdM8wHkluoqTmYA/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWMib6ysyoqMIZBCHRkuOODAMuDG8icRIGt6zeK4nibxC8FNXSgpRmk6lPA/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picggfkY3EXdNuMb7WSCfJUWYIY5R3PtrZ7hhscWkmhWdUz9fRQnl4SqWzyCsWYYNOH7PrKAWe38Hw/640?wx_fmt=jpeg&from=appmsg)
- ![图片](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
