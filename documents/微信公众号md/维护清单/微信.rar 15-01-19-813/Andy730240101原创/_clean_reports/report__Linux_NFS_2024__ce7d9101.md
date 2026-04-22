# 删除报告：Linux_NFS服务器2024_新特性_安全增强与未来展望.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/Linux_NFS服务器2024_新特性_安全增强与未来展望.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Linux_NFS_2024__ce7d9101.md

## 统计
- 原始行数: 471
- 正则后行数: 427
- 最终行数: 427
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk2vCQmVtQLNMjjFN9apLtfvibbOHN8QkQLRcP5QQcrjibumJDLxuAdaGQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkfsBMSOv70RNuD94YH6EhBb5DicNaWWsfexuzT786PZwooBnR5pao5lg/640?wx_fmt=png&from=appmsg)
- **演讲人：**Charles Lever，Oracle资深Linux内核架构师，专注于Linux内核NFS服务器和网络锁管理器（NLM）的开发与维护。他在NFS领域有着深厚的造诣，曾参与多项IETF RFC的编写工作，包括《默认情况下的远程过程调用加密》（RFC 9289），该文档描述了通过使用机会性的传输层安全性（TLS）来加密RPC事务的机制。此外，Lever还在NFS over RDMA和RPC与TLS等领域做出了重要贡献。他曾参与Linux fedfs-utils和Linux NFS/RDMA等项目，并在多个技术会议上发表演讲，分享他在NFS技术方面的深入研究和实践经验。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktLbQ3HaYTszkPSLPqgZarnKuuY2lM2PRTj3p1sdGv4FQzBlgf23hgw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk7tRWIibuEpXNic06lgZ5lP5icsuIM6DZRKDX9aj4olpLKkooKykMMhFibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktdacCTBCplFKlC1P1wX7DI6rq8iasnrxp7O0JgEc3eibSB057KrFEvbA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkduicAw4XflmVfO7gibu9x5G0iatguXnCJp24hVknEsrUrGWdV97p6veTg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkCXBc3nic1J6V7tZc5iaBia1HiaxsrInsV1nzHs8smLqyUY5SNATj6rrcww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkKWNU8RLO7kWB92pYdLa632vc1ckcmUwdsDaI8uFxMia5n2pdNu1ia83w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkRIJIYuP0YicmBicAPlsnHvNfusTGm98fHkn7h6pJTgzl9THGibxCR4oHw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkOfmw3HjP4DA9HicXsiaxexzetktIadCZ5O8ibr8jgzW4oicsX2wfDNVGUg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktsrdEkVo0FsicMdlSWQToZ07icKtCBArb8GsSt18s1fYz2IwLz2yNdIg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkPe9yhusUyicSuqgGC8Tx7l55TzvMR8CQ5qu7zq3UFCW2ic3Xh3XZQl7Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COko1QmxvpicZg2exiae2sn40wZy3648g2Siaiadq1pibwiajJcpEKmp993ibsUA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkgHDf5gUWwSGGyXPF48NjuibZWj0I428krNXtWkqkgqf0OnpzM3kaGpg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkJ2NMqgsbZqFQYEZcbMkUZO8PuiaOBQgTkVHRckdh6oNyEiae7jpTfKEA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk2Cz4v8RHia6ibHX7JP358v9k6kiamuwSXVEyC5bjZF61o7HFP3xrjBOAQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkHXmjFvUwibLzibKnbOxsjWxMaBk6s51FFxRPHjpiaOQdPccwsznd5IdKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk9XZFIibykkLlJGXfDS1rVMjqOnbCq5icSPNUpG6rMDJV3eibus3LbMcRQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkJKD5ZYpOn0AvLiaic0SZBFDwTuKCP0bpRF82NYrqBPe62wqJmWuAnZvQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COknUozxweVSibZCGPibLrkBhmrnXXKeEvAiaq1GlU5pJo3WFViclneW1dkfA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktac3cKZXJDhNXRwBw3MbicSvTNJ4S3CvsBqN6ucmhtzs2YUxZhmzjkg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk86vzibcG0icrJ0L3GSf5Qt5BicgZXbLjOXHYcGmWs0jbSz9Xc79R6mia7A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkd8UkF3P8p2ZjoJ8keKd9YjquGDGVzdn46J75169mDtCxdyFLonbo7Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkO4IicTcKzicDicantUyc43egoTU3d2yiah5iadA4kWIr7VUngzoemDCEB4Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk9At72tbSGc2iahvl4dzIH0Cm8OuesfTeJDzNQPjbwJzeNDGh4bmxYCw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk2vCQmVtQLNMjjFN9apLtfvibbOHN8QkQLRcP5QQcrjibumJDLxuAdaGQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkfsBMSOv70RNuD94YH6EhBb5DicNaWWsfexuzT786PZwooBnR5pao5lg/640?wx_fmt=png&from=appmsg)
- **演讲人：**Charles Lever，Oracle资深Linux内核架构师，专注于Linux内核NFS服务器和网络锁管理器（NLM）的开发与维护。他在NFS领域有着深厚的造诣，曾参与多项IETF RFC的编写工作，包括《默认情况下的远程过程调用加密》（RFC 9289），该文档描述了通过使用机会性的传输层安全性（TLS）来加密RPC事务的机制。此外，Lever还在NFS over RDMA和RPC与TLS等领域做出了重要贡献。他曾参与Linux fedfs-utils和Linux NFS/RDMA等项目，并在多个技术会议上发表演讲，分享他在NFS技术方面的深入研究和实践经验。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktLbQ3HaYTszkPSLPqgZarnKuuY2lM2PRTj3p1sdGv4FQzBlgf23hgw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk7tRWIibuEpXNic06lgZ5lP5icsuIM6DZRKDX9aj4olpLKkooKykMMhFibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktdacCTBCplFKlC1P1wX7DI6rq8iasnrxp7O0JgEc3eibSB057KrFEvbA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkduicAw4XflmVfO7gibu9x5G0iatguXnCJp24hVknEsrUrGWdV97p6veTg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkCXBc3nic1J6V7tZc5iaBia1HiaxsrInsV1nzHs8smLqyUY5SNATj6rrcww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkKWNU8RLO7kWB92pYdLa632vc1ckcmUwdsDaI8uFxMia5n2pdNu1ia83w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkRIJIYuP0YicmBicAPlsnHvNfusTGm98fHkn7h6pJTgzl9THGibxCR4oHw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkOfmw3HjP4DA9HicXsiaxexzetktIadCZ5O8ibr8jgzW4oicsX2wfDNVGUg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktsrdEkVo0FsicMdlSWQToZ07icKtCBArb8GsSt18s1fYz2IwLz2yNdIg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkPe9yhusUyicSuqgGC8Tx7l55TzvMR8CQ5qu7zq3UFCW2ic3Xh3XZQl7Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COko1QmxvpicZg2exiae2sn40wZy3648g2Siaiadq1pibwiajJcpEKmp993ibsUA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkgHDf5gUWwSGGyXPF48NjuibZWj0I428krNXtWkqkgqf0OnpzM3kaGpg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkJ2NMqgsbZqFQYEZcbMkUZO8PuiaOBQgTkVHRckdh6oNyEiae7jpTfKEA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk2Cz4v8RHia6ibHX7JP358v9k6kiamuwSXVEyC5bjZF61o7HFP3xrjBOAQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkHXmjFvUwibLzibKnbOxsjWxMaBk6s51FFxRPHjpiaOQdPccwsznd5IdKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk9XZFIibykkLlJGXfDS1rVMjqOnbCq5icSPNUpG6rMDJV3eibus3LbMcRQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkJKD5ZYpOn0AvLiaic0SZBFDwTuKCP0bpRF82NYrqBPe62wqJmWuAnZvQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COknUozxweVSibZCGPibLrkBhmrnXXKeEvAiaq1GlU5pJo3WFViclneW1dkfA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COktac3cKZXJDhNXRwBw3MbicSvTNJ4S3CvsBqN6ucmhtzs2YUxZhmzjkg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk86vzibcG0icrJ0L3GSf5Qt5BicgZXbLjOXHYcGmWs0jbSz9Xc79R6mia7A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkd8UkF3P8p2ZjoJ8keKd9YjquGDGVzdn46J75169mDtCxdyFLonbo7Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COkO4IicTcKzicDicantUyc43egoTU3d2yiah5iadA4kWIr7VUngzoemDCEB4Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p94WFFz9DtCoNQ8JpwP0COk9At72tbSGc2iahvl4dzIH0Cm8OuesfTeJDzNQPjbwJzeNDGh4bmxYCw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
