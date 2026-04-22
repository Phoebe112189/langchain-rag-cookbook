# 删除报告：伯克利等高校开源kvcached_KV缓存守护进程实现动态GPU共享_大幅提升GPU利用率_成本直降70_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/伯克利等高校开源kvcached_KV缓存守护进程实现动态GPU共享_大幅提升GPU利用率_成本直降70_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/_clean_reports/report__kvcached_KV_GPU___GPU___70__e2a6b6fd.md

## 统计
- 原始行数: 147
- 正则后行数: 116
- 最终行数: 116
- 正则删除行数(估算): 16
- LLM二次删除行数: 0
- 最终删除行数(估算): 16
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwY1Sqic2yCoDwSFJGfvEZEHmlNy6HpM96NIgks9w1ckNvmgYVcEzJjmRQ/0?wx_fmt=jpeg)
- 原创 suani suani [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwYJvndamaZADnKdjiacw3hgqp7MZrvsC8SxB6EGmEdyv7md72sJgWicQzg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_gif/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwY9fH1ZVE9GVnTAYibQM2OkgjyZDwwHLdmMnaLXJaibXpzGxTABLFXXialA/640?wx_fmt=gif&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwYBydPfpgn4oSeCTfjYAOpGaNE1wYlC23IjxFVsR5TGtCiak212dZjbyw/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://github.com/ovg-project/kvcached
- https://docs.nvidia.com/cuda/cuda-driver-api/group\_\_CUDA\_\_VA.html
- https://www.arxiv.org/abs/2505.04021
- https://arxiv.org/abs/2508.08448
- https://www.linkedin.com/pulse/ais-compute-crisis-billions-wasted-idle-gpus-due-poor-tony-shakib-fwtjc
- https://global.fujitsu/en-global/technology/key-technologies/news/ta-maximizing-gpu-utilization-20251009
- [![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozm1f5IVDjbb02aCxUxVtC8EE2H12ScaYS5ibMf6jQe2yIy6vYb2UzwAV3vYicBlvvVH1jspPZ9LtTQ/640?wx_fmt=jpeg&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247485114&idx=1&sn=e1e4d2cbebc62c14833e8607479598ac&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwY1Sqic2yCoDwSFJGfvEZEHmlNy6HpM96NIgks9w1ckNvmgYVcEzJjmRQ/0?wx_fmt=jpeg)
- 原创 suani suani [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwYJvndamaZADnKdjiacw3hgqp7MZrvsC8SxB6EGmEdyv7md72sJgWicQzg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_gif/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwY9fH1ZVE9GVnTAYibQM2OkgjyZDwwHLdmMnaLXJaibXpzGxTABLFXXialA/640?wx_fmt=gif&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoweOYiaWzJ0nOueCR4icKfQwYBydPfpgn4oSeCTfjYAOpGaNE1wYlC23IjxFVsR5TGtCiak212dZjbyw/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://github.com/ovg-project/kvcached
- https://docs.nvidia.com/cuda/cuda-driver-api/group\_\_CUDA\_\_VA.html
- https://www.arxiv.org/abs/2505.04021
- https://arxiv.org/abs/2508.08448
- https://www.linkedin.com/pulse/ais-compute-crisis-billions-wasted-idle-gpus-due-poor-tony-shakib-fwtjc
- https://global.fujitsu/en-global/technology/key-technologies/news/ta-maximizing-gpu-utilization-20251009
- [![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozm1f5IVDjbb02aCxUxVtC8EE2H12ScaYS5ibMf6jQe2yIy6vYb2UzwAV3vYicBlvvVH1jspPZ9LtTQ/640?wx_fmt=jpeg&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247485114&idx=1&sn=e1e4d2cbebc62c14833e8607479598ac&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)
