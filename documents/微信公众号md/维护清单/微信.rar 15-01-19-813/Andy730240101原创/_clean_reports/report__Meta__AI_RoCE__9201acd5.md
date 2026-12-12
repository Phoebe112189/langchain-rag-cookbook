# 删除报告：Meta_大规模分布式AI训练的RoCE网络（演讲_文章）.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/Meta_大规模分布式AI训练的RoCE网络（演讲_文章）.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Meta__AI_RoCE__9201acd5.md

## 统计
- 原始行数: 301
- 正则后行数: 259
- 最终行数: 259
- 正则删除行数(估算): 36
- LLM二次删除行数: 0
- 最终删除行数(估算): 36
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aEFB4cMia23VGsoAboibepefqUXQ02DmlefkmQDW07fWID6ibia1qibHUZUA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- **1\. Meta选择RoCE网络的原因**  
- **2\. AI训练网络拓扑结构**  
- **3\. 负载均衡解决方案**  
- **4\. 拥塞管理策略**  
- **5\. 集体通信优化**  
- **6\. 经验教训**  
- **7\. 未来研究方向**  
- **8\. 部署成果**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aTQLdicWbLMdVXtRlib72mpic8Syqp7kPrdovxenQWWqNAcvOLgCVFhdRg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98a12hgnPtbuVdpdhDg8dO7FU5DmNPXGJndToGcRzaJSOw9nnrH7PPBIw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98a1nfQIJvVNibKuvkibmNgXtWqOlpOjJJnb5MHn7MV8oyIdCKKu6WdAnkA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aOgLISAUuuzo2WoB1sZIUcdQLLRXuAE9XFj5Iibf03Fbriafcn3RibkQVA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aUxkgia9d9QkDgWeCvNlW7yBBTicM6HuGIsf7FGu6ak7VyWtqhKmlOLzQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98at8KgMbUG1R3J6mGibhIbhwZAKNjajNrkibicDuHy2ia9TX1baOBcIPicXRQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aDku9ZbyBr7TNFxMuRTh7LLExoWFDnS6Gl6H7COJpvSicb5kF90icTabA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aWKpeAJ6EqvcX0dhVQRQSpfencJ7RQYvPvGmyRfrpGWuWeHedysU1IQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aqAYyZ0GyZZJkBPKZickoeMuloLrzJAPRF69jyXGkCpshT62MS55XDVw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98andZqdzy9GvrC3GFErSKRibPvXLEl4dyoiaia7M15S9MyJr91glGWxRvbA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aazT1WL4INMSNzcgaNMicNheDRVQOYG0sYFM9x3vRnicIKEicOcYicpVKNw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98arV9hTYlm0Id7MgcL6Q7rxiaziaGYNibyOeFWxdxI2k5pHZnJsZZDdIqng/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aN8NFAg8ssXxCUln1niavKkSTda0rpQVEZT1R8D2Cohc4yicibvfSz2LicA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aaJ8WY5Ko8SXKOz28nGHuHtGZvO70WTchoic3S1Yn0SHTsibEib7Ut6eicQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aia5QZsic7wibqzKp8bccDAko1ANWhAmicrtFQOVOGKacxjRpLcUa4ObnNg/640?wx_fmt=png&from=appmsg)
- **网络分离(Network Separation)** 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aSnGjRGZDoArerc9ibshqPFG2FyibfPicUZn7ibCNVmhggezhiahE7AJdo0A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98azbnj0U2Hv5vJyyuWBowQnXDabuFqVQhY78PicrLUMLniaLQQn7iaVeHFg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aCbtJ1EpRxLyhAYjT4xRrD4p1w4QR1mISXv2KkkyiaAIaA5ao9HZ3ic0Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98acwmBob9wtDYqP9Gswp6rZKibkrib9qOfvzjYb7PDU4FUKKMnXaDVn86w/640?wx_fmt=png&from=appmsg)
- 参考资料：
- *   Gangidi, A., & Zeng, J. H. (August 5, 2024). RoCE networks for distributed AI training at scale. Meta Engineering. Retrieved from https://engineering.fb.com/2024/08/05/data-center-engineering/roce-network-distributed-ai-training-at-scale/
- *   Gangidi, A. (2024, August 5). RDMA over Ethernet for Distributed AI Training at Scale. Retrieved from https://www.youtube.com/watch?v=wLW3UzUw5rY
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aEFB4cMia23VGsoAboibepefqUXQ02DmlefkmQDW07fWID6ibia1qibHUZUA/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- **1\. Meta选择RoCE网络的原因**  
- **2\. AI训练网络拓扑结构**  
- **3\. 负载均衡解决方案**  
- **4\. 拥塞管理策略**  
- **5\. 集体通信优化**  
- **6\. 经验教训**  
- **7\. 未来研究方向**  
- **8\. 部署成果**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aTQLdicWbLMdVXtRlib72mpic8Syqp7kPrdovxenQWWqNAcvOLgCVFhdRg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98a12hgnPtbuVdpdhDg8dO7FU5DmNPXGJndToGcRzaJSOw9nnrH7PPBIw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98a1nfQIJvVNibKuvkibmNgXtWqOlpOjJJnb5MHn7MV8oyIdCKKu6WdAnkA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aOgLISAUuuzo2WoB1sZIUcdQLLRXuAE9XFj5Iibf03Fbriafcn3RibkQVA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aUxkgia9d9QkDgWeCvNlW7yBBTicM6HuGIsf7FGu6ak7VyWtqhKmlOLzQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98at8KgMbUG1R3J6mGibhIbhwZAKNjajNrkibicDuHy2ia9TX1baOBcIPicXRQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aDku9ZbyBr7TNFxMuRTh7LLExoWFDnS6Gl6H7COJpvSicb5kF90icTabA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aWKpeAJ6EqvcX0dhVQRQSpfencJ7RQYvPvGmyRfrpGWuWeHedysU1IQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aqAYyZ0GyZZJkBPKZickoeMuloLrzJAPRF69jyXGkCpshT62MS55XDVw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98andZqdzy9GvrC3GFErSKRibPvXLEl4dyoiaia7M15S9MyJr91glGWxRvbA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aazT1WL4INMSNzcgaNMicNheDRVQOYG0sYFM9x3vRnicIKEicOcYicpVKNw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98arV9hTYlm0Id7MgcL6Q7rxiaziaGYNibyOeFWxdxI2k5pHZnJsZZDdIqng/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aN8NFAg8ssXxCUln1niavKkSTda0rpQVEZT1R8D2Cohc4yicibvfSz2LicA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aaJ8WY5Ko8SXKOz28nGHuHtGZvO70WTchoic3S1Yn0SHTsibEib7Ut6eicQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aia5QZsic7wibqzKp8bccDAko1ANWhAmicrtFQOVOGKacxjRpLcUa4ObnNg/640?wx_fmt=png&from=appmsg)
- **网络分离(Network Separation)** 
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aSnGjRGZDoArerc9ibshqPFG2FyibfPicUZn7ibCNVmhggezhiahE7AJdo0A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98azbnj0U2Hv5vJyyuWBowQnXDabuFqVQhY78PicrLUMLniaLQQn7iaVeHFg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98aCbtJ1EpRxLyhAYjT4xRrD4p1w4QR1mISXv2KkkyiaAIaA5ao9HZ3ic0Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picUfG7abiaOQcyl5I67eK98acwmBob9wtDYqP9Gswp6rZKibkrib9qOfvzjYb7PDU4FUKKMnXaDVn86w/640?wx_fmt=png&from=appmsg)
- 参考资料：
- *   Gangidi, A., & Zeng, J. H. (August 5, 2024). RoCE networks for distributed AI training at scale. Meta Engineering. Retrieved from https://engineering.fb.com/2024/08/05/data-center-engineering/roce-network-distributed-ai-training-at-scale/
- *   Gangidi, A. (2024, August 5). RDMA over Ethernet for Distributed AI Training at Scale. Retrieved from https://www.youtube.com/watch?v=wLW3UzUw5rY
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
