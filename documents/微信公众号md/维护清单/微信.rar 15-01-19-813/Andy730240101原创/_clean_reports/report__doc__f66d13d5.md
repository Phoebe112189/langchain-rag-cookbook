# 删除报告：大型语言模型推理详解.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/大型语言模型推理详解.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__doc__f66d13d5.md

## 统计
- 原始行数: 736
- 正则后行数: 682
- 最终行数: 682
- 正则删除行数(估算): 40
- LLM二次删除行数: 0
- 最终删除行数(估算): 40
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeu3QrS46JjuF5z8tBdvrx0hdQfaVp9Uu3a2ckgHKGm2Y5iaG8CwLI8V2w/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuD1JWhkTlnQDtIBHao5e8XoM9Plap7uMcZKNsxPY8Ud0eBibn7IBvewg/640?wx_fmt=png&from=appmsg)图1.Transformer解码器模型概览
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuytoDmgWaooThyVTrf94fZuNJ6eCDkDqycNFy3HstPmpJrW4e3nhhug/640?wx_fmt=png&from=appmsg)图2.简化的Transformer解码器模型示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeutwTkiaJU1VV6eVplKPcicokia71LE0BxGQkQhdBmVTPm4QoUFZcNHc59g/640?wx_fmt=png&from=appmsg)图3.Tokenization步骤示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuMEug3D76kOqSSZH0ibmE7Ot68tGfHj6Tm5dD6llH0oI78FTEOo8w9sA/640?wx_fmt=png&from=appmsg)图4.Token生成过程的初始化与解码阶段
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeupooTxvdzicU7DDZhvL9sXRT1WLMsdKyKqPQ6riaI8ibteRY15VIOBW2Zw/640?wx_fmt=png&from=appmsg)图5.反tokenize步骤示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuwmYa6aqibd4cic5CsgY5Vo3vfFBAQJrxg5Duibg720EykjDM94a0ukLFA/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuOVzSTL5PI8AlHyJX36o04vCVcbSl7Q5KxnFdL91ib70BrCNibPyjsWFQ/640?wx_fmt=png&from=appmsg)图1.Transformer解码器层（上）及其中两个自注意力层的详细展示，以输入序列长度为3为例
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeucxCdW8Xd1QzWnHcKic93x6hOgKXIOGPC5IZ7x8mNsrWOuCb033mxic4A/640?wx_fmt=png&from=appmsg)图2.生成阶段注意力层中的冗余计算
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeunHBmbeOVrJib7Lv7X66pYUeBwDojlEEYldoTQoLMa9byJ8wSPhxpZmQ/640?wx_fmt=png&from=appmsg)图3.启用KV缓存的生成步骤
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuSo3uQL1tBichnzwsWJYClH0icibbJannYiaR4QV72tud1uWRENgtteucyQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYcMo1G2EWEN316knygCZLzArSMGAv37Nrg6YKSbClkUkeAEtYAqRcQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuPiaNnyrN8kIxPtwd7aRLMKsMXnJiaDnr3vGP5liaEw0HJbI2OvSgSNMicw/640?wx_fmt=png&from=appmsg)表1.流行的多头注意力（MHA）模型规格
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeu34mO2Q3qUmJSR4Nz2z5Wj9RfF3ibKQwxVxdC55ibY1o1gXtVGnyrWKcw/640?wx_fmt=png&from=appmsg)表2.用于训练和/或为LLM提供服务的常用NVIDIA数据中心GPU规格
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeulqEgHoFB8ibHBuicRibwaOZUwwQTKJqQicH7LCBzib71OPFUDia2IwLTCRibg/640?wx_fmt=png&from=appmsg)表3.OpenAI的样本费率（截至2024年12月1日）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYcMo1G2EWEN316knygCZLzArSMGAv37Nrg6YKSbClkUkeAEtYAqRcQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuD33qSNH8icd6LJuMcqlq1gtOHGdibPfT8UvhbG65xeJMjhRpdnz26mEQ/640?wx_fmt=png&from=appmsg)图1.来自StreamingLLM论文的注意力（热力）图示例：大量注意力始终分配给第一个token和最后的相邻token（局部注意力）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuP6kiagEmkdE9EYf1g33uDE1IO17fJC5D32YnDoyG7PHOjXQdJNib0j1g/640?wx_fmt=png&from=appmsg)图2.FastGen论文中压缩策略示例：特殊token（绿色）+ 标点符号token（橙色）+ 局部注意力（蓝色）。被丢弃的token为灰色。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeudje1kZicNOYPWy9KicUic236XH09laPpx4MicNwDEl6sN71kOV4Hgn3C1w/640?wx_fmt=png&from=appmsg)表4.Llama-2模型规格
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuiaCRwWkJVjtficQPiarprn3aawXViaq8skpN20TXHO0ib40rQ2Tqic758Plg/640?wx_fmt=png&from=appmsg)图3.多头注意力（上）vs. 多查询注意力（下）（两个注意力头）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuX0HiatHMsVNXfFjuPswXVZEWGAxxicYzCZicRBEuTTSIdEiaFaibSSAF9lQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuDKnue7q6fWYMXlfia0gDbmzGXPoEGdaITEXAgmmfWXWWA4dfP66o2ag/640?wx_fmt=png&from=appmsg)表5.使用MQA或GQA的模型系列
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuuByibSIACthc5BHKE8mN4gtxZppmD3G6NXF7LicGT1JeItPgvkhMwbQw/640?wx_fmt=png&from=appmsg)图4.SGLang论文中的KV缓存共享示例（多轮对话），总共四个生成请求。蓝色框表示可共享的提示部分
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeugVia6bdg3xZpmzZ90wpw1MrwicSER8nBEICpziaXruIx0aN51edHCK42Q/640?wx_fmt=png&from=appmsg)图1.计算受限过程，计算和数据传输时间分别用黄色和蓝色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuj84apWkyzHy9F4D66ClXk0j6SaicxYClMmynrXFia7trnYpYevpx8ViaA/640?wx_fmt=png&from=appmsg)图2.内存带宽受限过程，计算和数据传输时间分别用黄色和蓝色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeurpJyBGVnsohJeMq9cjERpxqcWLuqGbe2fvIsjicibEciakpTVMQS5FmIA/640?wx_fmt=png&from=appmsg)图3.通信受限过程，计算、数据传输和网络通信时间分别用黄色、蓝色和绿色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeukrplS3QiaEibjE2bibRPxuqRUicnXo69ia8tdULgltw1ibRALmOvf4icmkLUQ/640?wx_fmt=png&from=appmsg)图4.带有重叠数据传输的通信受限过程
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeu9IC8VfTeG33eicCq7dwJsF46Kx7enpwJAnTmIxdqOn2zXv1tvdHDv8g/640?wx_fmt=png&from=appmsg)图5.带有计算、数据传输和软件开销时间的开销受限过程，分别用黄色、蓝色和紫色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeusECiaso1ia8vXCx7qbG24Pyc2fNTHk2EoXwSbJo741ZeyB34rpIhTMpQ/640?wx_fmt=png&from=appmsg)图6.应用于CNN的水平和垂直层（操作）融合示例，初始状态（上）和最终状态（下）\[8\]
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYnFogq5AFiaGI2zDTyO69ynYnicGrBt1h7KbtUQJ4Nu93gJBczTOEl7Q/640?wx_fmt=png&from=appmsg)图7.计算与内存带宽受限模式。计算和数据传输时间分别用黄色和蓝色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuxByd1UjQj39ibjMjqloZGozwG5dHDRrA7DVodpdEghFhQO5JSQM8OmQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeupnvteWunrRkOdW6TbicaOd9TUdwwUVuMLE00OMyOWBzRN45jocvaMMg/640?wx_fmt=png&from=appmsg)图8.内存带宽/计算受限的边界
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuNc7w8iaKLeXR11Rn2ibc3icrDCDK90HSnkxSPkYKc36fgdxc7E8LktXWQ/640?wx_fmt=png&from=appmsg)表1.NVIDIA数据中心GPU的规格，通常用于训练和/或服务LLMs
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYRmn9ClnVibR3U37FlLFJdgM0Ulic89EINStgAhXFiapbdGqLiayXRtXGw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeufvqmu31icUXo4qU7dsyH8VGEW50dzkoX2EjkDo2orBtNsTvqticRy02g/640?wx_fmt=png&from=appmsg)图9.屋顶线模型
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuFboCPIkvib7s5jc5lE2fzHJeMfmFAFB8IV5Ift9E1uiaqtnAB8CQ2W2A/640?wx_fmt=png&from=appmsg)图10.算术强度增加的三种情况
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuXRmC68Up8NZRCUPksJlfMamSxTOUpqqeFqsgZTnus3G2UxlxqPaS6g/640?wx_fmt=png&from=appmsg)图11.资源利用次优的屋顶线模型
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeu3QrS46JjuF5z8tBdvrx0hdQfaVp9Uu3a2ckgHKGm2Y5iaG8CwLI8V2w/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuD1JWhkTlnQDtIBHao5e8XoM9Plap7uMcZKNsxPY8Ud0eBibn7IBvewg/640?wx_fmt=png&from=appmsg)图1.Transformer解码器模型概览
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuytoDmgWaooThyVTrf94fZuNJ6eCDkDqycNFy3HstPmpJrW4e3nhhug/640?wx_fmt=png&from=appmsg)图2.简化的Transformer解码器模型示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeutwTkiaJU1VV6eVplKPcicokia71LE0BxGQkQhdBmVTPm4QoUFZcNHc59g/640?wx_fmt=png&from=appmsg)图3.Tokenization步骤示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuMEug3D76kOqSSZH0ibmE7Ot68tGfHj6Tm5dD6llH0oI78FTEOo8w9sA/640?wx_fmt=png&from=appmsg)图4.Token生成过程的初始化与解码阶段
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeupooTxvdzicU7DDZhvL9sXRT1WLMsdKyKqPQ6riaI8ibteRY15VIOBW2Zw/640?wx_fmt=png&from=appmsg)图5.反tokenize步骤示意图
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuwmYa6aqibd4cic5CsgY5Vo3vfFBAQJrxg5Duibg720EykjDM94a0ukLFA/640?wx_fmt=png&from=appmsg)![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuOVzSTL5PI8AlHyJX36o04vCVcbSl7Q5KxnFdL91ib70BrCNibPyjsWFQ/640?wx_fmt=png&from=appmsg)图1.Transformer解码器层（上）及其中两个自注意力层的详细展示，以输入序列长度为3为例
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeucxCdW8Xd1QzWnHcKic93x6hOgKXIOGPC5IZ7x8mNsrWOuCb033mxic4A/640?wx_fmt=png&from=appmsg)图2.生成阶段注意力层中的冗余计算
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeunHBmbeOVrJib7Lv7X66pYUeBwDojlEEYldoTQoLMa9byJ8wSPhxpZmQ/640?wx_fmt=png&from=appmsg)图3.启用KV缓存的生成步骤
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuSo3uQL1tBichnzwsWJYClH0icibbJannYiaR4QV72tud1uWRENgtteucyQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYcMo1G2EWEN316knygCZLzArSMGAv37Nrg6YKSbClkUkeAEtYAqRcQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuPiaNnyrN8kIxPtwd7aRLMKsMXnJiaDnr3vGP5liaEw0HJbI2OvSgSNMicw/640?wx_fmt=png&from=appmsg)表1.流行的多头注意力（MHA）模型规格
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeu34mO2Q3qUmJSR4Nz2z5Wj9RfF3ibKQwxVxdC55ibY1o1gXtVGnyrWKcw/640?wx_fmt=png&from=appmsg)表2.用于训练和/或为LLM提供服务的常用NVIDIA数据中心GPU规格
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeulqEgHoFB8ibHBuicRibwaOZUwwQTKJqQicH7LCBzib71OPFUDia2IwLTCRibg/640?wx_fmt=png&from=appmsg)表3.OpenAI的样本费率（截至2024年12月1日）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYcMo1G2EWEN316knygCZLzArSMGAv37Nrg6YKSbClkUkeAEtYAqRcQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuD33qSNH8icd6LJuMcqlq1gtOHGdibPfT8UvhbG65xeJMjhRpdnz26mEQ/640?wx_fmt=png&from=appmsg)图1.来自StreamingLLM论文的注意力（热力）图示例：大量注意力始终分配给第一个token和最后的相邻token（局部注意力）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuP6kiagEmkdE9EYf1g33uDE1IO17fJC5D32YnDoyG7PHOjXQdJNib0j1g/640?wx_fmt=png&from=appmsg)图2.FastGen论文中压缩策略示例：特殊token（绿色）+ 标点符号token（橙色）+ 局部注意力（蓝色）。被丢弃的token为灰色。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeudje1kZicNOYPWy9KicUic236XH09laPpx4MicNwDEl6sN71kOV4Hgn3C1w/640?wx_fmt=png&from=appmsg)表4.Llama-2模型规格
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuiaCRwWkJVjtficQPiarprn3aawXViaq8skpN20TXHO0ib40rQ2Tqic758Plg/640?wx_fmt=png&from=appmsg)图3.多头注意力（上）vs. 多查询注意力（下）（两个注意力头）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuX0HiatHMsVNXfFjuPswXVZEWGAxxicYzCZicRBEuTTSIdEiaFaibSSAF9lQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuDKnue7q6fWYMXlfia0gDbmzGXPoEGdaITEXAgmmfWXWWA4dfP66o2ag/640?wx_fmt=png&from=appmsg)表5.使用MQA或GQA的模型系列
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuuByibSIACthc5BHKE8mN4gtxZppmD3G6NXF7LicGT1JeItPgvkhMwbQw/640?wx_fmt=png&from=appmsg)图4.SGLang论文中的KV缓存共享示例（多轮对话），总共四个生成请求。蓝色框表示可共享的提示部分
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeugVia6bdg3xZpmzZ90wpw1MrwicSER8nBEICpziaXruIx0aN51edHCK42Q/640?wx_fmt=png&from=appmsg)图1.计算受限过程，计算和数据传输时间分别用黄色和蓝色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuj84apWkyzHy9F4D66ClXk0j6SaicxYClMmynrXFia7trnYpYevpx8ViaA/640?wx_fmt=png&from=appmsg)图2.内存带宽受限过程，计算和数据传输时间分别用黄色和蓝色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeurpJyBGVnsohJeMq9cjERpxqcWLuqGbe2fvIsjicibEciakpTVMQS5FmIA/640?wx_fmt=png&from=appmsg)图3.通信受限过程，计算、数据传输和网络通信时间分别用黄色、蓝色和绿色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeukrplS3QiaEibjE2bibRPxuqRUicnXo69ia8tdULgltw1ibRALmOvf4icmkLUQ/640?wx_fmt=png&from=appmsg)图4.带有重叠数据传输的通信受限过程
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeu9IC8VfTeG33eicCq7dwJsF46Kx7enpwJAnTmIxdqOn2zXv1tvdHDv8g/640?wx_fmt=png&from=appmsg)图5.带有计算、数据传输和软件开销时间的开销受限过程，分别用黄色、蓝色和紫色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeusECiaso1ia8vXCx7qbG24Pyc2fNTHk2EoXwSbJo741ZeyB34rpIhTMpQ/640?wx_fmt=png&from=appmsg)图6.应用于CNN的水平和垂直层（操作）融合示例，初始状态（上）和最终状态（下）\[8\]
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYnFogq5AFiaGI2zDTyO69ynYnicGrBt1h7KbtUQJ4Nu93gJBczTOEl7Q/640?wx_fmt=png&from=appmsg)图7.计算与内存带宽受限模式。计算和数据传输时间分别用黄色和蓝色突出显示
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuxByd1UjQj39ibjMjqloZGozwG5dHDRrA7DVodpdEghFhQO5JSQM8OmQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeupnvteWunrRkOdW6TbicaOd9TUdwwUVuMLE00OMyOWBzRN45jocvaMMg/640?wx_fmt=png&from=appmsg)图8.内存带宽/计算受限的边界
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuNc7w8iaKLeXR11Rn2ibc3icrDCDK90HSnkxSPkYKc36fgdxc7E8LktXWQ/640?wx_fmt=png&from=appmsg)表1.NVIDIA数据中心GPU的规格，通常用于训练和/或服务LLMs
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuYRmn9ClnVibR3U37FlLFJdgM0Ulic89EINStgAhXFiapbdGqLiayXRtXGw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeufvqmu31icUXo4qU7dsyH8VGEW50dzkoX2EjkDo2orBtNsTvqticRy02g/640?wx_fmt=png&from=appmsg)图9.屋顶线模型
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuFboCPIkvib7s5jc5lE2fzHJeMfmFAFB8IV5Ift9E1uiaqtnAB8CQ2W2A/640?wx_fmt=png&from=appmsg)图10.算术强度增加的三种情况
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p8ay7MKoIez5AVKk1X4exeuXRmC68Up8NZRCUPksJlfMamSxTOUpqqeFqsgZTnus3G2UxlxqPaS6g/640?wx_fmt=png&from=appmsg)图11.资源利用次优的屋顶线模型
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
