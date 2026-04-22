# 删除报告：告别VAE压缩损耗_南京大学用DiP让扩散模型回归像素空间_实现10倍加速与SOTA级画质.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/告别VAE压缩损耗_南京大学用DiP让扩散模型回归像素空间_实现10倍加速与SOTA级画质.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/_clean_reports/report__VAE___DiP___10_SOTA__a54423b9.md

## 统计
- 原始行数: 297
- 正则后行数: 265
- 最终行数: 265
- 正则删除行数(估算): 21
- LLM二次删除行数: 0
- 最终删除行数(估算): 21
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowh32dnGoEiallEsYbguUWZDBMC9JvUD8oxTgG81oNBCLRhnBgoUq9rPONAxbdyBySDZ5QmUCQ59Qg/0?wx_fmt=jpeg)
- 原创 suani suani [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDGw4S0lhE6TGZqE7WFFCwicvqHs1aRGPTScBEcAJvtGMM6EGjAy3pEog/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDSYvplibLlrFo4o8uwoNPJSDeic7zaBvw00Hdnia3mbztqlSLu5yuJ4RxA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZD28rrq0zaS4KE6eONG9icfic9E1NU6VicUQjOOwQo3TmLcFKgf7F3qibnNA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDwg5RZw4aQVhfLLicQZicq3CiacUTBTqShvsia4MticIEtjO6hJGBFqyhXibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDFPxgicibDpYictRPIFzEQZxylEDey8z1kD8KUQjC2e0fuTOWT9ic4NBxcA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDFdBJSmYEcvOrWBmcXTPsxhym8Iy9fFYZrzuznl8mjZXYz74GyCDibmw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDbGfez94tllLs0DvOPEvFbjkKF3pOYdJIxNYOOxZ0OUy7elqIMCGqPQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDGJoHUESHWPf2P6NQBHpJoicTKBWribrc1OE80U1uVbfibpqmcxChNiaD9A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDYSGBQicXUUaQ5iaKUa58mnxWSbFVZXXA6yTe8C6upDGDBlNIjRCkxiayg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDPHSwfTgSCSsHs54N2WJicYXmdvz3eOL4z22HaBwAvic4ibYxIpeOkFfnw/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://github.com/NJU-PCALab/DiP
- https://arxiv.org/abs/2511.18822
- [![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowh32dnGoEiallEsYbguUWZDBMC9JvUD8oxTgG81oNBCLRhnBgoUq9rPONAxbdyBySDZ5QmUCQ59Qg/0?wx_fmt=jpeg)
- 原创 suani suani [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDGw4S0lhE6TGZqE7WFFCwicvqHs1aRGPTScBEcAJvtGMM6EGjAy3pEog/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDSYvplibLlrFo4o8uwoNPJSDeic7zaBvw00Hdnia3mbztqlSLu5yuJ4RxA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZD28rrq0zaS4KE6eONG9icfic9E1NU6VicUQjOOwQo3TmLcFKgf7F3qibnNA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDwg5RZw4aQVhfLLicQZicq3CiacUTBTqShvsia4MticIEtjO6hJGBFqyhXibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDFPxgicibDpYictRPIFzEQZxylEDey8z1kD8KUQjC2e0fuTOWT9ic4NBxcA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDFdBJSmYEcvOrWBmcXTPsxhym8Iy9fFYZrzuznl8mjZXYz74GyCDibmw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDbGfez94tllLs0DvOPEvFbjkKF3pOYdJIxNYOOxZ0OUy7elqIMCGqPQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDGJoHUESHWPf2P6NQBHpJoicTKBWribrc1OE80U1uVbfibpqmcxChNiaD9A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDYSGBQicXUUaQ5iaKUa58mnxWSbFVZXXA6yTe8C6upDGDBlNIjRCkxiayg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsowh32dnGoEiallEsYbguUWZDPHSwfTgSCSsHs54N2WJicYXmdvz3eOL4z22HaBwAvic4ibYxIpeOkFfnw/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://github.com/NJU-PCALab/DiP
- https://arxiv.org/abs/2511.18822
- [![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)
