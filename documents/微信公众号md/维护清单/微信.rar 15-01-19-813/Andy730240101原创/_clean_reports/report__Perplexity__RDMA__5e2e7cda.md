# 删除报告：_论文_Perplexity_用于大语言模型系统的RDMA点对点通信.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_Perplexity_用于大语言模型系统的RDMA点对点通信.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__Perplexity__RDMA__5e2e7cda.md

## 统计
- 原始行数: 265
- 正则后行数: 209
- 最终行数: 209
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVGbQicbwVjvQpfTdQlHH0IfDKToic9ZDSdqWian6cRWOVWIMFnB3sl2ficw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 推荐阅读：
- *   [Meta：大规模分布式AI训练的RoCE网络（演讲/文章）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500334&idx=1&sn=59ecbc79803c9dfe10d1896f12102221&scene=21#wechat_redirect)
- *   [Meta：大规模分布式AI训练的RoCE网络（论文）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500360&idx=1&sn=7937ed2e0077300b9e4dd9452c9fceea&scene=21#wechat_redirect)
- *   [面向大规模AI计算的高性能网络架构：Enfabrica ACF-S解决方案深度解析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500300&idx=1&sn=4a658204ee9e8a563e8bbd2caa2d168e&scene=21#wechat_redirect)
- *   [Meta大规模AI集群内部揭秘：构建60万个H100的强大算力](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=1&sn=18c7a9dd8e61817d1137b0debbe46630&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVrqc1tx0NHUEhaqicMLLEv6gBaX6eDtFbJAicJOoeVyvvD1ibRRUPGicD2g/640?wx_fmt=png&from=appmsg)
- *   题目：RDMA Point-to-Point Communication for LLM Systems
- *   作者：Nandor Licker, Kevin Hu, Vladimir Zaytsev, Lequn Chen
- *   时间：Submitted on 31 Oct 2025
- *   arXiv链接：https://arxiv.org/abs/2510.27656
- *   GitHub链接: https://github.com/perplexityai/pplx-garden
- 核心逻辑：为了在云端（特别是AWS EFA）高效部署万亿参数的MoE模型，必须解决现代LLM架构对灵活通信的需求与异构RDMA硬件（如EFA和ConnectX）间“供应商锁定”的矛盾。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVBvsqyJ7AGs8NZpVibJiaDplspNLFhXolHz0OgDJ4xDdyC7gLWdZfybfw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVrLTllrher3uZAibGMsxlUiaoO9lEN1ttZicdcicaaP40yic1MovnYfaDpgQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVyHPENOsJ9afbeGq7fUuYTv7J5PWmVXp8EEU9v3GevebFzznWibgF02Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVB0r6PksP0X6s83qw3kX31YIqnsnqGVibjuqpmFHZ5XB26XnILclAW0w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhV5F81TDTwsn0IHVGLU0KDNpxI49lxwjl6iaSo5ia14SE3dIxic4sL78b2Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhV52KcicFFx6zaIFf2JKW07lT72gXFL2EoWsSY0WbTyd9FDHjkUoic2avA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVOCJuX4C7hhibtOKo9gdicTSCGI57GknbKwr1JC53Odbv3eLKhtGA9jRw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVsHM0icZtMblclWaAuA9Mp8N6fCn2roqzYiblr28f0EvT0B3ScqJLibtbg/640?wx_fmt=png&from=appmsg)
- 参考文献
- *   DeepSeek R1 Technical Report, https://arxiv.org/abs/2501.12948
- *   Kimi K2 Technical Report, https://arxiv.org/abs/2507.20534
- *   DeepEP, https://github.com/deepseek-ai/DeepEP
- *   UCCL-EP, https://uccl-project.github.io/posts/uccl-ep/
- *   Improving Network Performance of HPC Systems Using NVIDIA Magnum IO NVSHMEM and GPUDirect Async, https://developer.nvidia.com/blog/improving-network-performance-of-hpc-systems-using-nvidia-magnum-io-nvshmem-and-gpudirect-async/
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9wUk74xE9KwibeJE5CGWxyYtOcXJprXZZhG9D8hV0vAwr78jj3FwmyHibPea1fHJzTmWcUfd8HQ2SA/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=3)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVGbQicbwVjvQpfTdQlHH0IfDKToic9ZDSdqWian6cRWOVWIMFnB3sl2ficw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- 推荐阅读：
- *   [Meta：大规模分布式AI训练的RoCE网络（演讲/文章）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500334&idx=1&sn=59ecbc79803c9dfe10d1896f12102221&scene=21#wechat_redirect)
- *   [Meta：大规模分布式AI训练的RoCE网络（论文）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500360&idx=1&sn=7937ed2e0077300b9e4dd9452c9fceea&scene=21#wechat_redirect)
- *   [面向大规模AI计算的高性能网络架构：Enfabrica ACF-S解决方案深度解析](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247500300&idx=1&sn=4a658204ee9e8a563e8bbd2caa2d168e&scene=21#wechat_redirect)
- *   [Meta大规模AI集群内部揭秘：构建60万个H100的强大算力](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=1&sn=18c7a9dd8e61817d1137b0debbe46630&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVrqc1tx0NHUEhaqicMLLEv6gBaX6eDtFbJAicJOoeVyvvD1ibRRUPGicD2g/640?wx_fmt=png&from=appmsg)
- *   题目：RDMA Point-to-Point Communication for LLM Systems
- *   作者：Nandor Licker, Kevin Hu, Vladimir Zaytsev, Lequn Chen
- *   时间：Submitted on 31 Oct 2025
- *   arXiv链接：https://arxiv.org/abs/2510.27656
- *   GitHub链接: https://github.com/perplexityai/pplx-garden
- 核心逻辑：为了在云端（特别是AWS EFA）高效部署万亿参数的MoE模型，必须解决现代LLM架构对灵活通信的需求与异构RDMA硬件（如EFA和ConnectX）间“供应商锁定”的矛盾。    
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVBvsqyJ7AGs8NZpVibJiaDplspNLFhXolHz0OgDJ4xDdyC7gLWdZfybfw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVrLTllrher3uZAibGMsxlUiaoO9lEN1ttZicdcicaaP40yic1MovnYfaDpgQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVyHPENOsJ9afbeGq7fUuYTv7J5PWmVXp8EEU9v3GevebFzznWibgF02Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVB0r6PksP0X6s83qw3kX31YIqnsnqGVibjuqpmFHZ5XB26XnILclAW0w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhV5F81TDTwsn0IHVGLU0KDNpxI49lxwjl6iaSo5ia14SE3dIxic4sL78b2Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhV52KcicFFx6zaIFf2JKW07lT72gXFL2EoWsSY0WbTyd9FDHjkUoic2avA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVOCJuX4C7hhibtOKo9gdicTSCGI57GknbKwr1JC53Odbv3eLKhtGA9jRw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p98v6Od5Ze1q7ClxxuMfAhVsHM0icZtMblclWaAuA9Mp8N6fCn2roqzYiblr28f0EvT0B3ScqJLibtbg/640?wx_fmt=png&from=appmsg)
- 参考文献
- *   DeepSeek R1 Technical Report, https://arxiv.org/abs/2501.12948
- *   Kimi K2 Technical Report, https://arxiv.org/abs/2507.20534
- *   DeepEP, https://github.com/deepseek-ai/DeepEP
- *   UCCL-EP, https://uccl-project.github.io/posts/uccl-ep/
- *   Improving Network Performance of HPC Systems Using NVIDIA Magnum IO NVSHMEM and GPUDirect Async, https://developer.nvidia.com/blog/improving-network-performance-of-hpc-systems-using-nvidia-magnum-io-nvshmem-and-gpudirect-async/
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9wUk74xE9KwibeJE5CGWxyYtOcXJprXZZhG9D8hV0vAwr78jj3FwmyHibPea1fHJzTmWcUfd8HQ2SA/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=3)
