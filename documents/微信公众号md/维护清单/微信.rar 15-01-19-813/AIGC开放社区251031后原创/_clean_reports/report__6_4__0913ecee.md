# 删除报告：性能不减_吞吐量提升6_4倍_英伟达用混合算子和架构定义小模型新标准.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AIGC开放社区251031后原创/性能不减_吞吐量提升6_4倍_英伟达用混合算子和架构定义小模型新标准.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AIGC开放社区251031后原创/_clean_reports/report__6_4__0913ecee.md

## 统计
- 原始行数: 169
- 正则后行数: 137
- 最终行数: 137
- 正则删除行数(估算): 21
- LLM二次删除行数: 0
- 最终删除行数(估算): 21
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMke2hn3EMvSBSYoqVJeFDp9u7rB45sIGypkq5OaoZ3g1moGbibSPPeHCa7yBksicbaAjkQn5SYFPISA/0?wx_fmt=jpeg)
- 原创 AIGC开放社区 AIGC开放社区 [AIGC开放社区](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uiaStLiaCNC3HTwHqrYhGyukqrUiczq0tsPWMQIuVyp8OZhIRaQKI2XyibA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uaicvQ7vVEyYHdT3gAeOBQTk8kv82t8fQDlEA8O7jHYN1Liau1RicFCtxA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uyjlrSKOxEREp50H90VBFfibFBIsCDfxYicUWwtenWEptEzEA29LECiaFw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uNQYMeMosZONk09TS8ibRsu0DLWsu06ibpq4dFLibm3KCkiabOr6rJpy0Pw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4ujt9Et9jWiaAhv3T41S9RTuH7niaicBcjv0F6QUMeQCNSkVVWGoAXb5BeQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uE8ibD1iclV7LJUicXuTHeE9vloW22o7o30hEeQYvHu8mFrsgzXvmwIFow/640?wx_fmt=png&from=appmsg)
- 这些 Token 不代表任何实际含义，它们唯一的作用就是为线性算子提供预热，初始化内部的隐状态。仅需增加 256 个这样的元 Token，就足以让模型在处理长文本时迅速进入状态，显著提升了语言建模的稳定性。
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uoZicZ3mHv7fUwGyHLLibmiayedEZFCjmEkgPQbvniaReABsw8fHDaQAvSA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uT2NncAVkI2cibqxPVMZibvbmzZ4mXcPVialM4FtsXWw9TmdYWbCAggn5Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uf7ETB926lX6FX3bERHW4m2yAiae6ibZmIctnn56wUrfkCnWwiaznl5ShQ/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://arxiv.org/abs/2511.18890
- https://huggingface.co/nvidia/Nemotron-Flash-1B
- https://huggingface.co/nvidia/Nemotron-Flash-3B
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=11)
- [![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=12)](https://mp.weixin.qq.com/s?__biz=Mzg3Mzg5MjY3Nw==&mid=2247519924&idx=1&sn=1d9ab5f154bab99bf87b8ba6539385a2&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=14)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMke2hn3EMvSBSYoqVJeFDp9u7rB45sIGypkq5OaoZ3g1moGbibSPPeHCa7yBksicbaAjkQn5SYFPISA/0?wx_fmt=jpeg)
- 原创 AIGC开放社区 AIGC开放社区 [AIGC开放社区](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uiaStLiaCNC3HTwHqrYhGyukqrUiczq0tsPWMQIuVyp8OZhIRaQKI2XyibA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uaicvQ7vVEyYHdT3gAeOBQTk8kv82t8fQDlEA8O7jHYN1Liau1RicFCtxA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uyjlrSKOxEREp50H90VBFfibFBIsCDfxYicUWwtenWEptEzEA29LECiaFw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uNQYMeMosZONk09TS8ibRsu0DLWsu06ibpq4dFLibm3KCkiabOr6rJpy0Pw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4ujt9Et9jWiaAhv3T41S9RTuH7niaicBcjv0F6QUMeQCNSkVVWGoAXb5BeQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uE8ibD1iclV7LJUicXuTHeE9vloW22o7o30hEeQYvHu8mFrsgzXvmwIFow/640?wx_fmt=png&from=appmsg)
- 这些 Token 不代表任何实际含义，它们唯一的作用就是为线性算子提供预热，初始化内部的隐状态。仅需增加 256 个这样的元 Token，就足以让模型在处理长文本时迅速进入状态，显著提升了语言建模的稳定性。
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uoZicZ3mHv7fUwGyHLLibmiayedEZFCjmEkgPQbvniaReABsw8fHDaQAvSA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uT2NncAVkI2cibqxPVMZibvbmzZ4mXcPVialM4FtsXWw9TmdYWbCAggn5Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowWvCsicaxnWpcNo5p9V9B4uf7ETB926lX6FX3bERHW4m2yAiae6ibZmIctnn56wUrfkCnWwiaznl5ShQ/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://arxiv.org/abs/2511.18890
- https://huggingface.co/nvidia/Nemotron-Flash-1B
- https://huggingface.co/nvidia/Nemotron-Flash-3B
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=11)
- [![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=12)](https://mp.weixin.qq.com/s?__biz=Mzg3Mzg5MjY3Nw==&mid=2247519924&idx=1&sn=1d9ab5f154bab99bf87b8ba6539385a2&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=14)
