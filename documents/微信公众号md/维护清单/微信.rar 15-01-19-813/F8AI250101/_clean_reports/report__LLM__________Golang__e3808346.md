# 删除报告：如何从不一致的_LLM_中获得一致的分类____一种从随机模型中进行确定性标记的技术_具有基准_Golang_实现_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/如何从不一致的_LLM_中获得一致的分类____一种从随机模型中进行确定性标记的技术_具有基准_Golang_实现_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__LLM__________Golang__e3808346.md

## 统计
- 原始行数: 283
- 正则后行数: 219
- 最终行数: 219
- 正则删除行数(估算): 21
- LLM二次删除行数: 0
- 最终删除行数(估算): 21
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLqibWbcwU4OCu4DcTqrUIga5xpRjCB21BNAIcAJ3ibicfOKQdPKcTWjAvQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL8WvbicyWwibrBSnzKc08usKAPGHFbpMbUKRe6j57QZGADB3usqTOmPtg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLhEkkMomc3IlbicQZY7HS6lYYBZjZ4AHsBSATmtx400zHALlJOdrvb8g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLel9TtRvWwMWpd55N0CkPicmwcwvcjNThIibZ1JJ4D4ZH75XJV8eOsliaA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLKq5By57swiaQMbfBiagRDGh0A4jHhPQZniazM2WtWiagz1f0ia0Wu1IL8ng/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLJU8oZiaiavSqgnFCLH7fCD3ZPiax5l2xcicVULS5mYYABsKiapfe7iaPs33Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL2cIEL0riauN87Y3VccuB8iaUgskHl4o188YKqu721Gqp94xACrWJRa6w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLu3ORmhicCCTh2mdGDt9IJoUr9O3HZwoIBQTxCvVph402SnJG4pyNdkA/640?wx_fmt=jpeg&from=appmsg)
- 当我们处理完第 10,000 条推文时，向量索引缓存的命中率已经超过 94%！基于以下公式：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL2UbPOoRdsgz6q6H5xib8oFoc5ftic1duNVJIjibuu8aDibOiauP6ib7rfJxw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLibOCTMyJWDPnqy0tHG8PONhNGClzlkrRbicped3MnLHZgWSCIfOzUpeg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLXgZJyEr32x2d34qQXicUc0RaXE2gibT6sK4ibZa8TiagiabX1Iib5v60yzlQ/640?wx_fmt=jpeg&from=appmsg)
- 我们以每条推文 0.00017 美元的价格开始矢量化，而不是通过 LLM 以每条推文 0.00013 美元的价格开始矢量化，但到第 500 条推文时，我们的矢量成本已经下降到以下水平，并且随着我们对更多数据进行分类，它们将继续这种下降趋势。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLPRiberktLHqZKN4Vxgxxpz76ibP2DVMyW1a9p5brlSk5XzhOvmZfkgYg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLicPicwiaJUN3YicPgSPezqK2rvDPYzVa9oAnUqfwplHjnMLl93DQZg3r5A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLdjIMg1HSwoC4xz6UNbxM7pg3cLzo2eviauB8tJOfsUgCZjMFLPU6Pww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLjpePCTFnlkBicr29FuWaibCNf7hfvlOBo5AianoU3mA70uwPh6FYUDUZA/640?wx_fmt=jpeg&from=appmsg)分类器使用示例
- ### 
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLyYiaElqQwm0BFlZyBTNkSMKh0fyxnocGjxz2S4Bmq9jzfFlT2LynGPw/640?wx_fmt=jpeg&from=appmsg)两次运行收集的基准指标

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLqibWbcwU4OCu4DcTqrUIga5xpRjCB21BNAIcAJ3ibicfOKQdPKcTWjAvQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL8WvbicyWwibrBSnzKc08usKAPGHFbpMbUKRe6j57QZGADB3usqTOmPtg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLhEkkMomc3IlbicQZY7HS6lYYBZjZ4AHsBSATmtx400zHALlJOdrvb8g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLel9TtRvWwMWpd55N0CkPicmwcwvcjNThIibZ1JJ4D4ZH75XJV8eOsliaA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLKq5By57swiaQMbfBiagRDGh0A4jHhPQZniazM2WtWiagz1f0ia0Wu1IL8ng/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLJU8oZiaiavSqgnFCLH7fCD3ZPiax5l2xcicVULS5mYYABsKiapfe7iaPs33Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL2cIEL0riauN87Y3VccuB8iaUgskHl4o188YKqu721Gqp94xACrWJRa6w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLu3ORmhicCCTh2mdGDt9IJoUr9O3HZwoIBQTxCvVph402SnJG4pyNdkA/640?wx_fmt=jpeg&from=appmsg)
- 当我们处理完第 10,000 条推文时，向量索引缓存的命中率已经超过 94%！基于以下公式：  
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFL2UbPOoRdsgz6q6H5xib8oFoc5ftic1duNVJIjibuu8aDibOiauP6ib7rfJxw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLibOCTMyJWDPnqy0tHG8PONhNGClzlkrRbicped3MnLHZgWSCIfOzUpeg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLXgZJyEr32x2d34qQXicUc0RaXE2gibT6sK4ibZa8TiagiabX1Iib5v60yzlQ/640?wx_fmt=jpeg&from=appmsg)
- 我们以每条推文 0.00017 美元的价格开始矢量化，而不是通过 LLM 以每条推文 0.00013 美元的价格开始矢量化，但到第 500 条推文时，我们的矢量成本已经下降到以下水平，并且随着我们对更多数据进行分类，它们将继续这种下降趋势。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLPRiberktLHqZKN4Vxgxxpz76ibP2DVMyW1a9p5brlSk5XzhOvmZfkgYg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLicPicwiaJUN3YicPgSPezqK2rvDPYzVa9oAnUqfwplHjnMLl93DQZg3r5A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLdjIMg1HSwoC4xz6UNbxM7pg3cLzo2eviauB8tJOfsUgCZjMFLPU6Pww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLjpePCTFnlkBicr29FuWaibCNf7hfvlOBo5AianoU3mA70uwPh6FYUDUZA/640?wx_fmt=jpeg&from=appmsg)分类器使用示例
- ### 
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL268hvCoqC8Ev9icZOY7qFLyYiaElqQwm0BFlZyBTNkSMKh0fyxnocGjxz2S4Bmq9jzfFlT2LynGPw/640?wx_fmt=jpeg&from=appmsg)两次运行收集的基准指标
