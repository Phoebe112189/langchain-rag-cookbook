# 删除报告：_论文_GIDS_基于GPU直接存储访问加速GNN框架采样和聚合操作.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_GIDS_基于GPU直接存储访问加速GNN框架采样和聚合操作.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__GIDS__GPU_GNN__904f1330.md

## 统计
- 原始行数: 424
- 正则后行数: 355
- 最终行数: 355
- 正则删除行数(估算): 35
- LLM二次删除行数: 0
- 最终删除行数(估算): 35
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDPehw8ErtpSiaNqicvYIjvHqGx1OCOA531FqpickDEJ7O5UqYuUbF9Wia9w/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   **作者**：Jeongmin Brian Park, Vikram Sharma Mailthody, Zaid Qureshi, Wen-mei Hwu
- **延伸阅读**
- *   [加速和保护对大型数据集的GPU访问（SCADA）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494969&idx=1&sn=80c7135547c87eaccb28d67f7e89ab2e&chksm=ce883632f9ffbf24d564607b018b774ce32df0945697f7ce1eb5079882dd48051e7fed75d744&scene=21#wechat_redirect)
- *   [加速GPU环境下的存储IO（57页PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492816&idx=1&sn=fae41975b13c95307212c145c686bc43&chksm=ce883fdbf9ffb6cd99a25ba19e4dc2994d5528a4404853a2d3cd44077a1be9f9017ab1bf77cb&scene=21#wechat_redirect)
- *   [VAST Data创新：将BlueField3 DPU转型为GPU服务器存储控制器（另2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=2&sn=2e7121f09d6f17d6f8672c152e42e9ff&chksm=ce8831c1f9ffb8d708ecfad901e99f69d1198f377760148c554200353281ce009accb8a5d4c4&scene=21#wechat_redirect)
- *   [加速GPU与存储或内存之间的数据传输](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490290&idx=1&sn=c35868ea87cd87972f3570b2aea32f1d&chksm=ce8bc1f9f9fc48efbed8067e05356df34cb7bc66598d0e57cc6fafc0c7e7647fe6892f298280&scene=21#wechat_redirect)
- *   [NVIDIA与4家存储厂商同台讨论：AI存储方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494711&idx=1&sn=f1172b62d3a3a5b7db8f5ad1bb3dbb5f&chksm=ce88373cf9ffbe2a373975cead86a6c964dba9379646c0a45fbd888966a7205cb16d2fdba9da&scene=21#wechat_redirect)
- 1 引言
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDlpPMd39rVLWP6x5AEU7OS2KJIFicrxH4DFryVNiaT39lAwIk3dd1LbwA/640?wx_fmt=png&from=appmsg)图1：GNN训练过程使用GIDS或BaM数据加载器的示意图。
- 本文的关键贡献主要如下：
- 背景
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDibIMOCJ0bicoEKVublFjSBKnEfbSJib9aCDXt13RhXOZMaHengMLbJwiag/640?wx_fmt=png&from=appmsg)
- 其中，N(v) 定义了节点 v 的邻域集合，hw 表示邻居节点 w 在第 l 层的节点嵌入，f 是一个参数化的更新函数。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDedYRoRhldMFSc1MkEwo8VYv0z8s1ZL4cBqVJP0Iekau6888VGGLGPA/640?wx_fmt=png&from=appmsg)图2：通过均匀随机选择生成的两层邻域采样子图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDXS1DrrfrDfYn9yT5r6YM2nVzoB936PeTB8sExCqCTRo2coDk1f4A9Q/640?wx_fmt=png&from=appmsg)图3：IGBsmall数据集上数据准备的请求生成率（CPU与GPU）及GPU请求消耗率对比图。本次测量所使用的CPU与GPU型号详见表1。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDdeMm3icCbePBYgIfIYoiar1w4SWzhvRgNLy5g4oE0LXBZMVCzswGa8BQ/640?wx_fmt=png&from=appmsg)图4：GNN训练过程使用内存映射DGL数据加载器的示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD0m4ibfrx5iaHicMxbBQUeibHC1MlRvjxbgcicKpWFibCbKA4ibWeNW9w9eSAw/640?wx_fmt=png&from=appmsg)图5：基线DGL数据加载器在不同图数据集上GNN训练时间分解图。节点特征数据从内存映射文件中访问，图结构数据则存储在CPU内存中。采用GraphSAGE模型作为GNN训练模型。图属性详见表2。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDhibPzNf7JUkDxy0kl94jfkQbicEkt7ssDQYfGcqfQKbLmpUXNNNIybNw/640?wx_fmt=png&from=appmsg)表2：GIDS评估所用真实世界数据集列表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDRJrz8ebWOJWmVAhs3UcYFUEPqqKSBTdrGbWjQGMnYVCofwn1SlIBKA/640?wx_fmt=png&from=appmsg)表3：IGB数据集微基准测试表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD2AANYoL0JXw0PuIPObhcOiby2UoZyHpFzVr8nicRuyTSvpPE59PJF6EA/640?wx_fmt=png&from=appmsg)表4：真实世界数据集数据大小分布表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDwbZN4DPjKW9x6PKrdCUpBK4xc0JOzKDwpIic6mzWOmcicGnP80odc39g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDkq3eUY90ERy8sNW8Q7zwbpJCeIsr9iczZVSt7iclQiaRMLboxibNLb4RCw/640?wx_fmt=png&from=appmsg)图6：GIDS数据加载器窗口缓冲技术示例图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD3BZicWflEgGgmT6PypricmZot0ia6InR8KeTqn6TibCpzbJp24lrMVb2uQ/640?wx_fmt=png&from=appmsg)图7：不同大小图在CPU和GPU图采样中的采样时间对比图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDG4mDmwsBUNvx5LtaK0T0vb2ic6bkiamrAUpjtOVg8icCJ6x8LslKvgYqw/640?wx_fmt=png&from=appmsg)表1：GIDS评估配置表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDXfIzf3zLt7LL2L6mTCQvloBgdKAaK6jFUQKuC8YOo2ZF1mKjSxOhZQ/640?wx_fmt=png&from=appmsg)图8：不同重叠访问数量下SSD带宽测量值与模型估计值对比图。该模型准确预测了测量值的趋势和数值。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDiaT4ibyUZVnmSuUBuib6wXLpNhl4Harmxn9giaPdTibHPlHym97U26DFUWQ/640?wx_fmt=png&from=appmsg)图9：动态存储访问累加器通过增加重叠存储访问提升BaM（1.25倍）和GIDS数据加载器（1.95倍）的GPU PCIe进口带宽。在GIDS中，由于（1）窗口缓冲带来的更高软件缓存命中率及（2）通过CPU常量缓冲区减少的存储访问次数，此改进更为显著，从而降低了SSD带宽的使用。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDJYKPsTV0e68IBbg6dDiajfjibzl4eL76Xsv7dCMusnO9QBe0e6RfylEA/640?wx_fmt=png&from=appmsg)图10：基线GIDS与带常量CPU缓冲区的GIDS特征聚合吞吐量对比图。GIDS通过逆PageRank有效将单个SSD带宽扩大至四个SSD的带宽，常量CPU缓冲区可带来高达3.53倍的高效带宽。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDJ8yqEfJ3klpFkNfia4efLcODk5PKm7lrSOXWKaou0sQSENATzO0XlOQ/640?wx_fmt=png&from=appmsg)图11：GIDS数据加载器在不同窗口缓冲深度下特征聚合过程性能对比图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD5Z2v6FecmOnpWVicJgLdvXyPsfhYvXBHumrHkA1mrgichc4ch9JXlWaA/640?wx_fmt=png&from=appmsg)图12：窗口缓冲与基线特征聚合性能对比图。GIDS通过窗口缓冲捕获更多局部性，从而实现更高的GPU软件缓存命中率。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD8iaUoaBdFs37sPgAK6VJEibTOtCov2iacvWpn5Oic0NJccHcl7Amc3Om8A/640?wx_fmt=png&from=appmsg)图13：Samsung 980pro SSD上GIDS数据加载器与基线数据加载器端到端（E2E）GNN训练性能对比图。与DGL mmap、Ginex和BaM数据加载器相比，GIDS分别实现了高达582倍、10.62倍和3.09倍的加速。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDGjOZ8Jicdqz1h1GoRkibGZo8icbk1NZaGzLmXMd5HiaSZjLy7ia1Hnscwdw/640?wx_fmt=png&from=appmsg)图14：Intel Optane SSD上GIDS数据加载器与基线数据加载器端到端（E2E）GNN训练性能对比图。与DGL mmap、Ginex和BaM数据加载器相比，GIDS分别实现了高达17.28倍、37.21倍和3.23倍的加速。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDN2jjOEXOAXV6UFUZYAYT3koSzb0hyUIdnBjDFPaNTiaTUKYAlnPecvg/640?wx_fmt=png&from=appmsg)图15：GIDS数据加载器与基线数据加载器在邻域和LADIES采样中特征聚合时间对比图。

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDPehw8ErtpSiaNqicvYIjvHqGx1OCOA531FqpickDEJ7O5UqYuUbF9Wia9w/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   **作者**：Jeongmin Brian Park, Vikram Sharma Mailthody, Zaid Qureshi, Wen-mei Hwu
- **延伸阅读**
- *   [加速和保护对大型数据集的GPU访问（SCADA）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494969&idx=1&sn=80c7135547c87eaccb28d67f7e89ab2e&chksm=ce883632f9ffbf24d564607b018b774ce32df0945697f7ce1eb5079882dd48051e7fed75d744&scene=21#wechat_redirect)
- *   [加速GPU环境下的存储IO（57页PPT）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247492816&idx=1&sn=fae41975b13c95307212c145c686bc43&chksm=ce883fdbf9ffb6cd99a25ba19e4dc2994d5528a4404853a2d3cd44077a1be9f9017ab1bf77cb&scene=21#wechat_redirect)
- *   [VAST Data创新：将BlueField3 DPU转型为GPU服务器存储控制器（另2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=2&sn=2e7121f09d6f17d6f8672c152e42e9ff&chksm=ce8831c1f9ffb8d708ecfad901e99f69d1198f377760148c554200353281ce009accb8a5d4c4&scene=21#wechat_redirect)
- *   [加速GPU与存储或内存之间的数据传输](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247490290&idx=1&sn=c35868ea87cd87972f3570b2aea32f1d&chksm=ce8bc1f9f9fc48efbed8067e05356df34cb7bc66598d0e57cc6fafc0c7e7647fe6892f298280&scene=21#wechat_redirect)
- *   [NVIDIA与4家存储厂商同台讨论：AI存储方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494711&idx=1&sn=f1172b62d3a3a5b7db8f5ad1bb3dbb5f&chksm=ce88373cf9ffbe2a373975cead86a6c964dba9379646c0a45fbd888966a7205cb16d2fdba9da&scene=21#wechat_redirect)
- 1 引言
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDlpPMd39rVLWP6x5AEU7OS2KJIFicrxH4DFryVNiaT39lAwIk3dd1LbwA/640?wx_fmt=png&from=appmsg)图1：GNN训练过程使用GIDS或BaM数据加载器的示意图。
- 本文的关键贡献主要如下：
- 背景
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDibIMOCJ0bicoEKVublFjSBKnEfbSJib9aCDXt13RhXOZMaHengMLbJwiag/640?wx_fmt=png&from=appmsg)
- 其中，N(v) 定义了节点 v 的邻域集合，hw 表示邻居节点 w 在第 l 层的节点嵌入，f 是一个参数化的更新函数。  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDedYRoRhldMFSc1MkEwo8VYv0z8s1ZL4cBqVJP0Iekau6888VGGLGPA/640?wx_fmt=png&from=appmsg)图2：通过均匀随机选择生成的两层邻域采样子图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDXS1DrrfrDfYn9yT5r6YM2nVzoB936PeTB8sExCqCTRo2coDk1f4A9Q/640?wx_fmt=png&from=appmsg)图3：IGBsmall数据集上数据准备的请求生成率（CPU与GPU）及GPU请求消耗率对比图。本次测量所使用的CPU与GPU型号详见表1。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDdeMm3icCbePBYgIfIYoiar1w4SWzhvRgNLy5g4oE0LXBZMVCzswGa8BQ/640?wx_fmt=png&from=appmsg)图4：GNN训练过程使用内存映射DGL数据加载器的示意图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD0m4ibfrx5iaHicMxbBQUeibHC1MlRvjxbgcicKpWFibCbKA4ibWeNW9w9eSAw/640?wx_fmt=png&from=appmsg)图5：基线DGL数据加载器在不同图数据集上GNN训练时间分解图。节点特征数据从内存映射文件中访问，图结构数据则存储在CPU内存中。采用GraphSAGE模型作为GNN训练模型。图属性详见表2。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDhibPzNf7JUkDxy0kl94jfkQbicEkt7ssDQYfGcqfQKbLmpUXNNNIybNw/640?wx_fmt=png&from=appmsg)表2：GIDS评估所用真实世界数据集列表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDRJrz8ebWOJWmVAhs3UcYFUEPqqKSBTdrGbWjQGMnYVCofwn1SlIBKA/640?wx_fmt=png&from=appmsg)表3：IGB数据集微基准测试表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD2AANYoL0JXw0PuIPObhcOiby2UoZyHpFzVr8nicRuyTSvpPE59PJF6EA/640?wx_fmt=png&from=appmsg)表4：真实世界数据集数据大小分布表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDwbZN4DPjKW9x6PKrdCUpBK4xc0JOzKDwpIic6mzWOmcicGnP80odc39g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDkq3eUY90ERy8sNW8Q7zwbpJCeIsr9iczZVSt7iclQiaRMLboxibNLb4RCw/640?wx_fmt=png&from=appmsg)图6：GIDS数据加载器窗口缓冲技术示例图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD3BZicWflEgGgmT6PypricmZot0ia6InR8KeTqn6TibCpzbJp24lrMVb2uQ/640?wx_fmt=png&from=appmsg)图7：不同大小图在CPU和GPU图采样中的采样时间对比图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDG4mDmwsBUNvx5LtaK0T0vb2ic6bkiamrAUpjtOVg8icCJ6x8LslKvgYqw/640?wx_fmt=png&from=appmsg)表1：GIDS评估配置表。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDXfIzf3zLt7LL2L6mTCQvloBgdKAaK6jFUQKuC8YOo2ZF1mKjSxOhZQ/640?wx_fmt=png&from=appmsg)图8：不同重叠访问数量下SSD带宽测量值与模型估计值对比图。该模型准确预测了测量值的趋势和数值。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDiaT4ibyUZVnmSuUBuib6wXLpNhl4Harmxn9giaPdTibHPlHym97U26DFUWQ/640?wx_fmt=png&from=appmsg)图9：动态存储访问累加器通过增加重叠存储访问提升BaM（1.25倍）和GIDS数据加载器（1.95倍）的GPU PCIe进口带宽。在GIDS中，由于（1）窗口缓冲带来的更高软件缓存命中率及（2）通过CPU常量缓冲区减少的存储访问次数，此改进更为显著，从而降低了SSD带宽的使用。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDJYKPsTV0e68IBbg6dDiajfjibzl4eL76Xsv7dCMusnO9QBe0e6RfylEA/640?wx_fmt=png&from=appmsg)图10：基线GIDS与带常量CPU缓冲区的GIDS特征聚合吞吐量对比图。GIDS通过逆PageRank有效将单个SSD带宽扩大至四个SSD的带宽，常量CPU缓冲区可带来高达3.53倍的高效带宽。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDJ8yqEfJ3klpFkNfia4efLcODk5PKm7lrSOXWKaou0sQSENATzO0XlOQ/640?wx_fmt=png&from=appmsg)图11：GIDS数据加载器在不同窗口缓冲深度下特征聚合过程性能对比图。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD5Z2v6FecmOnpWVicJgLdvXyPsfhYvXBHumrHkA1mrgichc4ch9JXlWaA/640?wx_fmt=png&from=appmsg)图12：窗口缓冲与基线特征聚合性能对比图。GIDS通过窗口缓冲捕获更多局部性，从而实现更高的GPU软件缓存命中率。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zD8iaUoaBdFs37sPgAK6VJEibTOtCov2iacvWpn5Oic0NJccHcl7Amc3Om8A/640?wx_fmt=png&from=appmsg)图13：Samsung 980pro SSD上GIDS数据加载器与基线数据加载器端到端（E2E）GNN训练性能对比图。与DGL mmap、Ginex和BaM数据加载器相比，GIDS分别实现了高达582倍、10.62倍和3.09倍的加速。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDGjOZ8Jicdqz1h1GoRkibGZo8icbk1NZaGzLmXMd5HiaSZjLy7ia1Hnscwdw/640?wx_fmt=png&from=appmsg)图14：Intel Optane SSD上GIDS数据加载器与基线数据加载器端到端（E2E）GNN训练性能对比图。与DGL mmap、Ginex和BaM数据加载器相比，GIDS分别实现了高达17.28倍、37.21倍和3.23倍的加速。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9pqY2twcGwJsZV0Ldkq4zDN2jjOEXOAXV6UFUZYAYT3koSzb0hyUIdnBjDFPaNTiaTUKYAlnPecvg/640?wx_fmt=png&from=appmsg)图15：GIDS数据加载器与基线数据加载器在邻域和LADIES采样中特征聚合时间对比图。
