# 删除报告：RoCE_v2和InfiniBand网络对比分析.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/RoCE_v2和InfiniBand网络对比分析.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/架构师技术联盟240101/_clean_reports/report__RoCE_v2_InfiniBand__e5587ebd.md

## 统计
- 原始行数: 157
- 正则后行数: 63
- 最终行数: 63
- 正则删除行数(估算): 38
- LLM二次删除行数: 0
- 最终删除行数(估算): 38
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDYRriaLYqhtKNErHBRiaiaaWmxJFTicI0Xaro72RdVrq7daS3XaJ9VXOHVyR9dCzR2DpSuia6jOkRaemA/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwU3d9r6H5UiaMd8AuFh198pW9MMu0TdbsUVl6ISKHANFMVJ377Fspl8w/640?wx_fmt=jpeg)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwETJWdia4d7DuDib8iaxSGVWVDaOK7JvPJ6CEoM7icFwZHNRHGvey3bShtA/640?wx_fmt=png)
- HPC方法通过使用专门或高端的硬件，或是将多个单元的计算能力进行整合，能够有效地克服这些限制。将数据和运算相应地分布到多个单元中，这就需要引入并行概念。 
- 不同类型的建模问题具有不同的可并行程度。以参数化扫描为例，这种问题求解多个具有独立的几何、边界条件或材料属性的相似的模型，几乎可以完全并行计算。具体的实现方法是为将每一个模型设置分配给一个计算单元。这类问题非常适合并行计算，因此通常称为“易并行问题”并行问题对集群中的网络速度和延迟非常敏感。（在其他情况下，由于网络速度不够快，无法有效处理通信，很可能导致速度减慢。）因此，可以将通用硬件连接起来，加快这类问题的计算速度。 
- RDMA 允许在两台服务器的内存之间直接转移数据（参考：[**详解RDMA架构和技术原理**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719601&idx=1&sn=c3807b7e396d9552e0e38666242ea0ee&chksm=83e90310b49e8a065e451c0f8eca1b9241930980f65ee860976b7b3decb7c5b11a315d5218a2&scene=21#wechat_redirect)、[**谈谈高性能RDMA网络优势和实践**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719702&idx=1&sn=6e34c32d49c457417d610792a2aebc2e&chksm=83e903b7b49e8aa10b81fd5f87f3ad412bb3413eae11cf8fb800619c5e1b9e38a880889d78a4&scene=21#wechat_redirect)和[**深入浅出全面解析RDMA**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719335&idx=1&sn=58d419bfaab83523092a05edb04450e7&chksm=83e90206b49e8b10979b1559e8652e24d5b885beec2dac7cf8a48da191610ab4deeb7e50620c&scene=21#wechat_redirect)），而无需任何一台服务器的 CPU 参与（也称为零拷贝网络），因此可实现更高效的通信。这种处理在支持 RDMA 的网络接口卡（NIC）上进行，并且会避开TCP/IP 堆栈，因而加快数据转移。如此，就可以直接将数据传送到目标服务器上的远程内存中，降低用于其他处理的服务器的 CPUI/O 工作负载。 
- 对于在整体 HPC 计算平台中，存在这大量对延时并非绝对敏感的应用，而以昂贵的 IB 交换端口来承载数目众多的这些应用无形中增加了企业的计算成本、维护成本、管理成本，制约了 HPC 整体系统的扩展。从业界以太网络基于10G/25G/40G/100G 带宽增长的趋势的发展趋势来看，随着计算规模的不断扩增，原有很多基于 IB 建立的网络无论从带宽介质形态，端口密度等都需要扩容，对于非延时绝对要求的 HPC 应用接入，都倾向于采用以太网替换原有 IB 交换机以降低成本。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwAVZhs5foUYJRmTfMbr5ibK8HSZcBIKsSoohtiaGPiaPiaiaQu9dkH1NVSAQ/640?wx_fmt=png)
- 新 RoCEv2 标准可实现 RDMA 路由在第三层以太网网络中的传输。RoCEv2 规范将用以太网链路层上的 IP 报头和 UDP 报头替代 InfiniBand 网络层。这样，就可以在基于 IP 的传统路由器之间路由 RoCE。 
- *   **RoCE v1协议：**基于以太网承载 RDMA，只能部署于二层网络，它的报文结构是在原有的 IB架构的报文上增加二层以太网的报文头，通过 Ethertype 0x8915 标识 RoCE 报文。 
- *   **RoCE v2协议：**基于 UDP/IP 协议承载 RDMA，可部署于三层网络，它的报文结构是在原有的 IB 架构的报文上增加UDP头、IP 头和二层以太网报文头，通过 UDP 目的端口号 4791 标 识 RoCE 报文。RoCE v2 支持基于源端口号 hash，采用 ECMP 实现负载分担，提高了网络的利用率。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwpMyfSUwzSTYqzJzDPzydAEGWWSUELiczPYGiaJlwaWicZZIzticjt60MnQ/640?wx_fmt=png)
- 网络高性能产品的支持，极大简化了高性能网络架构，并降低了多级架构层次造成的延时，为关键计算节点接入带宽的平滑升级提供有力支撑。采用 RoCEv2 标准作为核心，通过对计算节点 RoCEv2、DCE/DCB 的支持，消除了程序移植带来的复杂性和额外的工作量，降低了计算节点 TCP/IP 堆栈对主机 CPU 的消耗。 
- **下载链接：**
- *   [NVMe SSD性能影响因素一探究竟（下）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745269&idx=1&sn=23a2f2904d74ffb3421e8061a6f84a2b&chksm=83e8efd4b49f66c2675fe4f418ee36981ac631ef72b54babfaf8fedafff533f10e6ad3df7e2e&scene=21#wechat_redirect)
- *   [NVMe SSD性能影响因素一探究竟（上）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744514&idx=1&sn=a835729cd73c94e7eec3f42fe4525069&chksm=83e8e0a3b49f69b56d25d464c2bfcbeb514d0acf8a70aa7e7a693607ca0dd730db7180cd2656&scene=21#wechat_redirect)  
- *   [收藏：NVMe协议基础原理介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)
- *   [NVMe技术基础知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730197&idx=1&sn=a32b39df0b33994743b0b9bf3a7f25bc&chksm=83e928b4b49ea1a2d0662838452ac96307337fe7f0557e23dceef30898740d32cba0eb97551c&scene=21#wechat_redirect)  
-     [](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)[基于RDMA/NVMe低时延存储系统设计](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736294&idx=1&sn=ebfad80545aa1639917f36432ae04e54&chksm=83e8c0c7b49f49d121a37a3809b5c3c7d2589cd41b78881436e5d2e17d8881bc51614cf001b3&scene=21#wechat_redirect)  
- *   [NVMe over Fabric网络技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736657&idx=1&sn=95969d2a1f04bc94b831904a80883a07&chksm=83e8ce70b49f47668a7422faff962702b4034dd0c1eedb62848ec96790b9b9b2c11d2bd7f469&scene=21#wechat_redirect)  
- *   [NVMe over Fabric存储网络技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731145&idx=1&sn=7fca88996e9515f46124ea1ea8eda373&chksm=83e934e8b49ebdfece0b2082bd98ac679266662f4aa127774dad152ef0ad8615d548749f4a6d&scene=21#wechat_redirect)  
- *   [NVMe网络协议发展趋势（附全文）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729147&idx=2&sn=f822df53569792fb45c5b2f8cd654a83&chksm=83e92cdab49ea5cc3b1587bd5e0b05f2790e6d97e1829ac488440e1202032e2f020bbbd8da0f&scene=21#wechat_redirect)  
- *   [NVMe技术开启SAN存储革命](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729487&idx=2&sn=685e85c7617b230236aa712338a10b1a&chksm=83e92a6eb49ea37826e7a7cbc3c180f37a0403f63b59a779fe707bb08d5389067cf380bca1f7&scene=21#wechat_redirect)  
- *   [最详尽的NVMe/TCP技术疑问解答](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721178&idx=1&sn=750956d3c2d89f58031d6fb44f95da7c&chksm=83e90dfbb49e84edad6f3e312ef3f970d3f616e05a62d7e67f43341904f1cebc53e01c1137d3&scene=21#wechat_redirect)  
- *   [NVMe over RoCEv2网络技术要求和测试规范](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728792&idx=1&sn=19085cf434c75b72d7ac2c00b9b41ed2&chksm=83e92f39b49ea62f8bae586197dcda6bc959b1e3b108493197d8e7268f1f0334bbfe87d09d75&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)
- **转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**41本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**249**元(原总价**439**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**小程序**链接获取**“****架构师技术联盟书店**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZDYRriaLYqhtKNErHBRiaiaaWmxJFTicI0Xaro72RdVrq7daS3XaJ9VXOHVyR9dCzR2DpSuia6jOkRaemA/0?wx_fmt=jpeg)
- [架构师技术联盟](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwU3d9r6H5UiaMd8AuFh198pW9MMu0TdbsUVl6ISKHANFMVJ377Fspl8w/640?wx_fmt=jpeg)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZC2rKxxlqeyKrUzuvVq8Vkn0WG6YS5fbtDGYB68b21PeqnnoZuqPtpB0PkvP6wPh0wpLj1cJbiczBA/640?wx_fmt=gif)
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwETJWdia4d7DuDib8iaxSGVWVDaOK7JvPJ6CEoM7icFwZHNRHGvey3bShtA/640?wx_fmt=png)
- HPC方法通过使用专门或高端的硬件，或是将多个单元的计算能力进行整合，能够有效地克服这些限制。将数据和运算相应地分布到多个单元中，这就需要引入并行概念。 
- 不同类型的建模问题具有不同的可并行程度。以参数化扫描为例，这种问题求解多个具有独立的几何、边界条件或材料属性的相似的模型，几乎可以完全并行计算。具体的实现方法是为将每一个模型设置分配给一个计算单元。这类问题非常适合并行计算，因此通常称为“易并行问题”并行问题对集群中的网络速度和延迟非常敏感。（在其他情况下，由于网络速度不够快，无法有效处理通信，很可能导致速度减慢。）因此，可以将通用硬件连接起来，加快这类问题的计算速度。 
- RDMA 允许在两台服务器的内存之间直接转移数据（参考：[**详解RDMA架构和技术原理**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719601&idx=1&sn=c3807b7e396d9552e0e38666242ea0ee&chksm=83e90310b49e8a065e451c0f8eca1b9241930980f65ee860976b7b3decb7c5b11a315d5218a2&scene=21#wechat_redirect)、[**谈谈高性能RDMA网络优势和实践**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719702&idx=1&sn=6e34c32d49c457417d610792a2aebc2e&chksm=83e903b7b49e8aa10b81fd5f87f3ad412bb3413eae11cf8fb800619c5e1b9e38a880889d78a4&scene=21#wechat_redirect)和[**深入浅出全面解析RDMA**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650719335&idx=1&sn=58d419bfaab83523092a05edb04450e7&chksm=83e90206b49e8b10979b1559e8652e24d5b885beec2dac7cf8a48da191610ab4deeb7e50620c&scene=21#wechat_redirect)），而无需任何一台服务器的 CPU 参与（也称为零拷贝网络），因此可实现更高效的通信。这种处理在支持 RDMA 的网络接口卡（NIC）上进行，并且会避开TCP/IP 堆栈，因而加快数据转移。如此，就可以直接将数据传送到目标服务器上的远程内存中，降低用于其他处理的服务器的 CPUI/O 工作负载。 
- 对于在整体 HPC 计算平台中，存在这大量对延时并非绝对敏感的应用，而以昂贵的 IB 交换端口来承载数目众多的这些应用无形中增加了企业的计算成本、维护成本、管理成本，制约了 HPC 整体系统的扩展。从业界以太网络基于10G/25G/40G/100G 带宽增长的趋势的发展趋势来看，随着计算规模的不断扩增，原有很多基于 IB 建立的网络无论从带宽介质形态，端口密度等都需要扩容，对于非延时绝对要求的 HPC 应用接入，都倾向于采用以太网替换原有 IB 交换机以降低成本。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwAVZhs5foUYJRmTfMbr5ibK8HSZcBIKsSoohtiaGPiaPiaiaQu9dkH1NVSAQ/640?wx_fmt=png)
- 新 RoCEv2 标准可实现 RDMA 路由在第三层以太网网络中的传输。RoCEv2 规范将用以太网链路层上的 IP 报头和 UDP 报头替代 InfiniBand 网络层。这样，就可以在基于 IP 的传统路由器之间路由 RoCE。 
- *   **RoCE v1协议：**基于以太网承载 RDMA，只能部署于二层网络，它的报文结构是在原有的 IB架构的报文上增加二层以太网的报文头，通过 Ethertype 0x8915 标识 RoCE 报文。 
- *   **RoCE v2协议：**基于 UDP/IP 协议承载 RDMA，可部署于三层网络，它的报文结构是在原有的 IB 架构的报文上增加UDP头、IP 头和二层以太网报文头，通过 UDP 目的端口号 4791 标 识 RoCE 报文。RoCE v2 支持基于源端口号 hash，采用 ECMP 实现负载分担，提高了网络的利用率。
- ![](https://mmbiz.qpic.cn/mmbiz_png/oRL2fUHmGZD4LqhOibtz31xBM803xbbhwpMyfSUwzSTYqzJzDPzydAEGWWSUELiczPYGiaJlwaWicZZIzticjt60MnQ/640?wx_fmt=png)
- 网络高性能产品的支持，极大简化了高性能网络架构，并降低了多级架构层次造成的延时，为关键计算节点接入带宽的平滑升级提供有力支撑。采用 RoCEv2 标准作为核心，通过对计算节点 RoCEv2、DCE/DCB 的支持，消除了程序移植带来的复杂性和额外的工作量，降低了计算节点 TCP/IP 堆栈对主机 CPU 的消耗。 
- **下载链接：**
- *   [NVMe SSD性能影响因素一探究竟（下）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745269&idx=1&sn=23a2f2904d74ffb3421e8061a6f84a2b&chksm=83e8efd4b49f66c2675fe4f418ee36981ac631ef72b54babfaf8fedafff533f10e6ad3df7e2e&scene=21#wechat_redirect)
- *   [NVMe SSD性能影响因素一探究竟（上）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744514&idx=1&sn=a835729cd73c94e7eec3f42fe4525069&chksm=83e8e0a3b49f69b56d25d464c2bfcbeb514d0acf8a70aa7e7a693607ca0dd730db7180cd2656&scene=21#wechat_redirect)  
- *   [收藏：NVMe协议基础原理介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)
- *   [NVMe技术基础知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730197&idx=1&sn=a32b39df0b33994743b0b9bf3a7f25bc&chksm=83e928b4b49ea1a2d0662838452ac96307337fe7f0557e23dceef30898740d32cba0eb97551c&scene=21#wechat_redirect)  
-     [](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)[基于RDMA/NVMe低时延存储系统设计](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736294&idx=1&sn=ebfad80545aa1639917f36432ae04e54&chksm=83e8c0c7b49f49d121a37a3809b5c3c7d2589cd41b78881436e5d2e17d8881bc51614cf001b3&scene=21#wechat_redirect)  
- *   [NVMe over Fabric网络技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736657&idx=1&sn=95969d2a1f04bc94b831904a80883a07&chksm=83e8ce70b49f47668a7422faff962702b4034dd0c1eedb62848ec96790b9b9b2c11d2bd7f469&scene=21#wechat_redirect)  
- *   [NVMe over Fabric存储网络技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731145&idx=1&sn=7fca88996e9515f46124ea1ea8eda373&chksm=83e934e8b49ebdfece0b2082bd98ac679266662f4aa127774dad152ef0ad8615d548749f4a6d&scene=21#wechat_redirect)  
- *   [NVMe网络协议发展趋势（附全文）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729147&idx=2&sn=f822df53569792fb45c5b2f8cd654a83&chksm=83e92cdab49ea5cc3b1587bd5e0b05f2790e6d97e1829ac488440e1202032e2f020bbbd8da0f&scene=21#wechat_redirect)  
- *   [NVMe技术开启SAN存储革命](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729487&idx=2&sn=685e85c7617b230236aa712338a10b1a&chksm=83e92a6eb49ea37826e7a7cbc3c180f37a0403f63b59a779fe707bb08d5389067cf380bca1f7&scene=21#wechat_redirect)  
- *   [最详尽的NVMe/TCP技术疑问解答](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721178&idx=1&sn=750956d3c2d89f58031d6fb44f95da7c&chksm=83e90dfbb49e84edad6f3e312ef3f970d3f616e05a62d7e67f43341904f1cebc53e01c1137d3&scene=21#wechat_redirect)  
- *   [NVMe over RoCEv2网络技术要求和测试规范](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728792&idx=1&sn=19085cf434c75b72d7ac2c00b9b41ed2&chksm=83e92f39b49ea62f8bae586197dcda6bc959b1e3b108493197d8e7268f1f0334bbfe87d09d75&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XMLR9XzLxkPFW9qMEaWZrmiaicVY564rPheaHnumtal58EtRgDFAv7BbJaoatpaNtqnfYGYBQUs50ibZo5p88otUw/640?wx_fmt=png&wxfrom=5&wx_lazy=1&wx_co=1)
- **转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
- **推荐阅读**
- 更多**架构相关技术**知识总结请参考“**架构师全店铺技术资料打包****(全)******”相关电子书(**41本****技术资料打包汇总详情**可通过“**阅读原文**”获取)。
- 全店内容持续更新，现下单“****架构师技术全店资料打包汇总(全)****”一起发送“[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”和“[存储系统基础知识全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”pdf及ppt版本，后续可享**全店**内容更新“**免费**”赠阅，价格仅收**249**元(原总价**439**元)。
- **温馨提示：**
- 扫描**二维码**关注公众号，点击**小程序**链接获取**“****架构师技术联盟书店**”电子书资料详情。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/oRL2fUHmGZD3IgalI3ZfOWvlZAkR2IYGibLwoC7xx5ho5WJhM958tPhPVLTpqmeMWMM8MHW7pQVo4v0ZAFZQrJQ/640?wx_fmt=jpeg&wxfrom=5&wx_lazy=1&wx_co=1)  
- ![](https://mmbiz.qpic.cn/mmbiz/oRL2fUHmGZChQQebuaGUdzQpZCQEQRvyujGC2pibHSgqBPl1PMxt49D8jtFWXZuppCUtnaRCGGrY355Vibb7VAVw/640?wx_fmt=gif&wxfrom=5&wx_lazy=1)
- [阅读原文](javascript:;)
