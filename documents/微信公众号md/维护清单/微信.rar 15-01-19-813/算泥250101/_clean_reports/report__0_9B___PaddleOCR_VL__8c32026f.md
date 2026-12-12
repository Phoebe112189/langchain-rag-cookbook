# 删除报告：百度0_9B参数模型登顶全球第一_聊聊PaddleOCR_VL背后的技术细节.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/百度0_9B参数模型登顶全球第一_聊聊PaddleOCR_VL背后的技术细节.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/_clean_reports/report__0_9B___PaddleOCR_VL__8c32026f.md

## 统计
- 原始行数: 145
- 正则后行数: 104
- 最终行数: 104
- 正则删除行数(估算): 25
- LLM二次删除行数: 0
- 最终删除行数(估算): 25
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozdDlOXEXcdjQJLOhI798x21aJFd9ANuJNibA0icasepoljP1jf3UNG2Q8R0fGwcPXukcwGS8qq9yNQ/0?wx_fmt=jpeg)
- [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OT0J3selbbiaYPFlNkuGiakKAfNwOaFXmPlXIrK0J1zdKvoSiazvPchumA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OGibQJLL9aib7PwSdSpfV8nKUvfhbuZqkt8WcQnL6CSbYEymVmQ1Exssg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9O3vTaLITtDXRCia5Ef5MJJXTq0Uy5aNCl4jVQzDYqSfWO8IJIFr61UHw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OvxHxfq9HdgE2mmfzkkdz9KV8eVwF0gtDV7tvMccCDKjkHHMqW2ng8A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9Oj711CnKVbUIE86YvmMd7iaphscxqlZtXa9K7clJugv8n1HQZJlgjuFA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OSSQyuNdYwpZXs1r1tpDom5zibic5Db9zZJ9dpz6bnOR2Sb0g6qPhzLkg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OWCFADxofVfLyrKfFk8qqkmBDvs0FuAF3rnhZvxZCiaF6QwztiaJfwTYQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OkBG0aLcTVKwibDJYp7JWg8qr9qa15nGaQ9QRiaKlYAVTydFTeRoVceHg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OkOMA4RxSFLLfciaNPiaUAzGXxdeX5NEaq3n4cYn0TnrbQ5cHFINQ1Hsg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OIXbB0HEyYRzCaKjXQPKIFNGybec9I9WFkcgD6wb2sJa6jMhCd0z72g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9O8BO5cjlmcYvOjVctF3dD7BoJgGVwEtaCicWUHBXGG4NGeu8ibsyHYg0g/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- https://arxiv.org/abs/2510.14528
- https://x.com/PaddlePaddle/status/1979068238312136870
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- https://github.com/opendatalab/OmniDocBench
- https://github.com/PaddlePaddle/PaddleOCR
- [![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozm1f5IVDjbb02aCxUxVtC8EE2H12ScaYS5ibMf6jQe2yIy6vYb2UzwAV3vYicBlvvVH1jspPZ9LtTQ/640?wx_fmt=jpeg&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247485114&idx=1&sn=e1e4d2cbebc62c14833e8607479598ac&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozdDlOXEXcdjQJLOhI798x21aJFd9ANuJNibA0icasepoljP1jf3UNG2Q8R0fGwcPXukcwGS8qq9yNQ/0?wx_fmt=jpeg)
- [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OT0J3selbbiaYPFlNkuGiakKAfNwOaFXmPlXIrK0J1zdKvoSiazvPchumA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OGibQJLL9aib7PwSdSpfV8nKUvfhbuZqkt8WcQnL6CSbYEymVmQ1Exssg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9O3vTaLITtDXRCia5Ef5MJJXTq0Uy5aNCl4jVQzDYqSfWO8IJIFr61UHw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OvxHxfq9HdgE2mmfzkkdz9KV8eVwF0gtDV7tvMccCDKjkHHMqW2ng8A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9Oj711CnKVbUIE86YvmMd7iaphscxqlZtXa9K7clJugv8n1HQZJlgjuFA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OSSQyuNdYwpZXs1r1tpDom5zibic5Db9zZJ9dpz6bnOR2Sb0g6qPhzLkg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OWCFADxofVfLyrKfFk8qqkmBDvs0FuAF3rnhZvxZCiaF6QwztiaJfwTYQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OkBG0aLcTVKwibDJYp7JWg8qr9qa15nGaQ9QRiaKlYAVTydFTeRoVceHg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OkOMA4RxSFLLfciaNPiaUAzGXxdeX5NEaq3n4cYn0TnrbQ5cHFINQ1Hsg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9OIXbB0HEyYRzCaKjXQPKIFNGybec9I9WFkcgD6wb2sJa6jMhCd0z72g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxmTh0h6WvquunbIzuNXu9O8BO5cjlmcYvOjVctF3dD7BoJgGVwEtaCicWUHBXGG4NGeu8ibsyHYg0g/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- https://arxiv.org/abs/2510.14528
- https://x.com/PaddlePaddle/status/1979068238312136870
- https://huggingface.co/PaddlePaddle/PaddleOCR-VL
- https://github.com/opendatalab/OmniDocBench
- https://github.com/PaddlePaddle/PaddleOCR
- [![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozm1f5IVDjbb02aCxUxVtC8EE2H12ScaYS5ibMf6jQe2yIy6vYb2UzwAV3vYicBlvvVH1jspPZ9LtTQ/640?wx_fmt=jpeg&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247485114&idx=1&sn=e1e4d2cbebc62c14833e8607479598ac&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)
