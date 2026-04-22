# 删除报告：_论文_GIDS_基于GPU直接存储访问加速GNN框架采样和聚合操作.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_论文_GIDS_基于GPU直接存储访问加速GNN框架采样和聚合操作.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_clean_reports/report__GIDS__GPU_GNN__4f0251b4.md

## 统计
- 原始行数: 390
- 正则后行数: 354
- 最终行数: 354
- 正则删除行数(估算): 10
- LLM二次删除行数: 0
- 最终删除行数(估算): 10
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- *   **作者**：Jeongmin Brian Park, Vikram Sharma Mailthody, Zaid Qureshi, Wen-mei Hwu
- **延伸阅读**
- *   [加速和保护对大型数据集的GPU访问（SCADA）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494969&idx=1&sn=80c7135547c87eaccb28d67f7e89ab2e&chksm=ce883632f9ffbf24d564607b018b774ce32df0945697f7ce1eb5079882dd48051e7fed75d744&scene=21#wechat_redirect)
- *   [加速GPU环境下的存储IO（57页PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492816&idx=1&sn=fae41975b13c95307212c145c686bc43&chksm=ce883fdbf9ffb6cd99a25ba19e4dc2994d5528a4404853a2d3cd44077a1be9f9017ab1bf77cb&scene=21#wechat_redirect)
- *   [VAST Data创新：将BlueField3 DPU转型为GPU服务器存储控制器（另2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=2&sn=2e7121f09d6f17d6f8672c152e42e9ff&chksm=ce8831c1f9ffb8d708ecfad901e99f69d1198f377760148c554200353281ce009accb8a5d4c4&scene=21#wechat_redirect)
- *   [加速GPU与存储或内存之间的数据传输](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490290&idx=1&sn=c35868ea87cd87972f3570b2aea32f1d&chksm=ce8bc1f9f9fc48efbed8067e05356df34cb7bc66598d0e57cc6fafc0c7e7647fe6892f298280&scene=21#wechat_redirect)
- *   [NVIDIA与4家存储厂商同台讨论：AI存储方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494711&idx=1&sn=f1172b62d3a3a5b7db8f5ad1bb3dbb5f&chksm=ce88373cf9ffbe2a373975cead86a6c964dba9379646c0a45fbd888966a7205cb16d2fdba9da&scene=21#wechat_redirect)
- 1 引言
- 本文的关键贡献主要如下：
- 背景

## LLM二次删除内容
无

## 最终删除内容（估算）
- *   **作者**：Jeongmin Brian Park, Vikram Sharma Mailthody, Zaid Qureshi, Wen-mei Hwu
- **延伸阅读**
- *   [加速和保护对大型数据集的GPU访问（SCADA）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494969&idx=1&sn=80c7135547c87eaccb28d67f7e89ab2e&chksm=ce883632f9ffbf24d564607b018b774ce32df0945697f7ce1eb5079882dd48051e7fed75d744&scene=21#wechat_redirect)
- *   [加速GPU环境下的存储IO（57页PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492816&idx=1&sn=fae41975b13c95307212c145c686bc43&chksm=ce883fdbf9ffb6cd99a25ba19e4dc2994d5528a4404853a2d3cd44077a1be9f9017ab1bf77cb&scene=21#wechat_redirect)
- *   [VAST Data创新：将BlueField3 DPU转型为GPU服务器存储控制器（另2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=2&sn=2e7121f09d6f17d6f8672c152e42e9ff&chksm=ce8831c1f9ffb8d708ecfad901e99f69d1198f377760148c554200353281ce009accb8a5d4c4&scene=21#wechat_redirect)
- *   [加速GPU与存储或内存之间的数据传输](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490290&idx=1&sn=c35868ea87cd87972f3570b2aea32f1d&chksm=ce8bc1f9f9fc48efbed8067e05356df34cb7bc66598d0e57cc6fafc0c7e7647fe6892f298280&scene=21#wechat_redirect)
- *   [NVIDIA与4家存储厂商同台讨论：AI存储方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494711&idx=1&sn=f1172b62d3a3a5b7db8f5ad1bb3dbb5f&chksm=ce88373cf9ffbe2a373975cead86a6c964dba9379646c0a45fbd888966a7205cb16d2fdba9da&scene=21#wechat_redirect)
- 1 引言
- 本文的关键贡献主要如下：
- 背景
