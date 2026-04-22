# 删除报告：解耦数据预处理层_Meta如何优化AI训练的数据摄取管道.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/解耦数据预处理层_Meta如何优化AI训练的数据摄取管道.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Meta_AI__b6a726be.md

## 统计
- 原始行数: 223
- 正则后行数: 194
- 最终行数: 194
- 正则删除行数(估算): 18
- LLM二次删除行数: 0
- 最终删除行数(估算): 18
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqenPsOOY7psalOWUvK3qibOAvtJbONI4BHW3LAp9NUazlpKoZgg9zFsg/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqUPqJgKZHziacOgUsIhib0sCIrsZKbYic2LWHCOpCCRPu8ScYXBuHRib3ng/640?wx_fmt=png&from=appmsg)图1：在生产环境中观察到的标准化数据集大小增长和数据摄取带宽增长。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqsdVE7ia0RDkpq1iaKiaftqj7ID3nfbibHtcnDBqN1eCa0l4B1V2CRMomibg/640?wx_fmt=png&from=appmsg)图2：Meta的最后一英里数据摄取基础设施（last-mile ingestion infrastructure）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqlnsNpmOlRK8f5seldy9xNic0mpNoJBTnzlycQPFEfLWSzJ91rrxxflg/640?wx_fmt=png&from=appmsg)图3：三个推荐模型的存储、读取计算和训练功率分配。存储和读取层的功率分配总和在许多排名模型中占主导地位，这限制了我们在数据中心能够部署的训练加速器数量，因为我们面临固定的功率预算限制。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqELwGdia0yxoL3Kvh3ywLx2UTDXBrvuiaIXqOakwlhJxBc4ibILEYJJiaXQ/640?wx_fmt=png&from=appmsg)图4：特征映射的原始数据布局。我们需要提取、解码和解密整个键、值和长度列，以获取所需的A和E特征。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqMooYzJ6RzYlCUGDNqQZOqL8DxjAKwqqfCB440NZbA5IJqd2pba8iaQQ/640?wx_fmt=png&from=appmsg)图5：特征扁平化将单个特征存储为连续流。当目标是选择性地读取特征子集时，这种格式更为高效。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqdjZAO1AsXdpYoXbkcxLMwrwdc3PcLVz8jaz5wwicoCvJKiaTIC3csoGg/640?wx_fmt=png&from=appmsg)图6：在我们的生产系统中，三种示例排名模型中，特征扁平化推出带来的标准化吞吐量增益。那些在存储层中选择性读取较小特征子集的模型（这在我们的AI训练生产环境中较为典型）从特征扁平化的数据表示中获益。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqgNY7BYy0aIuX8d8aYeMZn7OaOy7iaxiadVkquzKqHP0WKVbXD1DF5UGA/640?wx_fmt=png&from=appmsg)图7：通过启用DPP客户端侧重新分批以支持大批量探索，各读取节点的行每秒吞吐量提高了约20%至40%。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqVAJicTSJjibHBlYWGc2xvDvN2z7jsxcqm6EjZQlIoG6hooo4x9sOUNbA/640?wx_fmt=png&from=appmsg)图8：我们原始的内存批数据表示体现了图4中显示的特征的原始映射布局。从存储中读取扁平化特征，将该数据转换为传统的内存批表示，然后再将数据转换为张量，触发了不必要的数据格式转换。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqVb0VAYjhulrhor7pibudrzVqO5rsgicnsNrS2yUernIMZ6OzklG4EzZg/640?wx_fmt=png&from=appmsg)图9：读取器中的数据格式和扁平映射的内存表示示意图。这种内存格式消除了从存储层特征到训练必须消耗的张量之间不必要的数据布局转换。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRq2PxcS9ICOLicpRiasxVX7Kx4ibePhmrAtuR7icm2voqejQhK5mZVC6gKDw/640?wx_fmt=png&from=appmsg)图10：通过应用扁平映射的内存数据表示，各读取节点的行每秒吞吐量提高了9%至17%。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqykO1ZbfWIqfbWAefTVGqcA3BibkFK9lxlIW52Gfictetia9dic5A9v9zHw/640?wx_fmt=png&from=appmsg)图11：特征重排序示意图。特征重排序将常用特征以连续块的形式写入我们的存储层。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqhxVQaSrXlYZQUVQUQXJ1EPFVHWicibOZgVPseq807tCWQxfNs6T8FZzg/640?wx_fmt=png&from=appmsg)图12：特征重排序使存储层和读取层之间传输的数据量减少了45%至55%。我们还观察到，多个模型的服务时间缩短了30%至70%。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqiawYhLOtIRXtSpPjnYLrqY4WUmSMEua3vErSGYxGMh0ISgTrdicUBhBA/640?wx_fmt=png&from=appmsg)图13：与图4相比，数据摄取功率预算效率提高了35%至45%。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqenPsOOY7psalOWUvK3qibOAvtJbONI4BHW3LAp9NUazlpKoZgg9zFsg/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqUPqJgKZHziacOgUsIhib0sCIrsZKbYic2LWHCOpCCRPu8ScYXBuHRib3ng/640?wx_fmt=png&from=appmsg)图1：在生产环境中观察到的标准化数据集大小增长和数据摄取带宽增长。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqsdVE7ia0RDkpq1iaKiaftqj7ID3nfbibHtcnDBqN1eCa0l4B1V2CRMomibg/640?wx_fmt=png&from=appmsg)图2：Meta的最后一英里数据摄取基础设施（last-mile ingestion infrastructure）。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqlnsNpmOlRK8f5seldy9xNic0mpNoJBTnzlycQPFEfLWSzJ91rrxxflg/640?wx_fmt=png&from=appmsg)图3：三个推荐模型的存储、读取计算和训练功率分配。存储和读取层的功率分配总和在许多排名模型中占主导地位，这限制了我们在数据中心能够部署的训练加速器数量，因为我们面临固定的功率预算限制。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqELwGdia0yxoL3Kvh3ywLx2UTDXBrvuiaIXqOakwlhJxBc4ibILEYJJiaXQ/640?wx_fmt=png&from=appmsg)图4：特征映射的原始数据布局。我们需要提取、解码和解密整个键、值和长度列，以获取所需的A和E特征。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqMooYzJ6RzYlCUGDNqQZOqL8DxjAKwqqfCB440NZbA5IJqd2pba8iaQQ/640?wx_fmt=png&from=appmsg)图5：特征扁平化将单个特征存储为连续流。当目标是选择性地读取特征子集时，这种格式更为高效。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqdjZAO1AsXdpYoXbkcxLMwrwdc3PcLVz8jaz5wwicoCvJKiaTIC3csoGg/640?wx_fmt=png&from=appmsg)图6：在我们的生产系统中，三种示例排名模型中，特征扁平化推出带来的标准化吞吐量增益。那些在存储层中选择性读取较小特征子集的模型（这在我们的AI训练生产环境中较为典型）从特征扁平化的数据表示中获益。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqgNY7BYy0aIuX8d8aYeMZn7OaOy7iaxiadVkquzKqHP0WKVbXD1DF5UGA/640?wx_fmt=png&from=appmsg)图7：通过启用DPP客户端侧重新分批以支持大批量探索，各读取节点的行每秒吞吐量提高了约20%至40%。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqVAJicTSJjibHBlYWGc2xvDvN2z7jsxcqm6EjZQlIoG6hooo4x9sOUNbA/640?wx_fmt=png&from=appmsg)图8：我们原始的内存批数据表示体现了图4中显示的特征的原始映射布局。从存储中读取扁平化特征，将该数据转换为传统的内存批表示，然后再将数据转换为张量，触发了不必要的数据格式转换。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqVb0VAYjhulrhor7pibudrzVqO5rsgicnsNrS2yUernIMZ6OzklG4EzZg/640?wx_fmt=png&from=appmsg)图9：读取器中的数据格式和扁平映射的内存表示示意图。这种内存格式消除了从存储层特征到训练必须消耗的张量之间不必要的数据布局转换。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRq2PxcS9ICOLicpRiasxVX7Kx4ibePhmrAtuR7icm2voqejQhK5mZVC6gKDw/640?wx_fmt=png&from=appmsg)图10：通过应用扁平映射的内存数据表示，各读取节点的行每秒吞吐量提高了9%至17%。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqykO1ZbfWIqfbWAefTVGqcA3BibkFK9lxlIW52Gfictetia9dic5A9v9zHw/640?wx_fmt=png&from=appmsg)图11：特征重排序示意图。特征重排序将常用特征以连续块的形式写入我们的存储层。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqhxVQaSrXlYZQUVQUQXJ1EPFVHWicibOZgVPseq807tCWQxfNs6T8FZzg/640?wx_fmt=png&from=appmsg)图12：特征重排序使存储层和读取层之间传输的数据量减少了45%至55%。我们还观察到，多个模型的服务时间缩短了30%至70%。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0pibnVY19R9MbUAcbaX2tAdRqiawYhLOtIRXtSpPjnYLrqY4WUmSMEua3vErSGYxGMh0ISgTrdicUBhBA/640?wx_fmt=png&from=appmsg)图13：与图4相比，数据摄取功率预算效率提高了35%至45%。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
