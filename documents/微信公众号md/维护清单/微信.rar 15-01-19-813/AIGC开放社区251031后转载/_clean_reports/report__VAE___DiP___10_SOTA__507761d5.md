# 删除报告：告别VAE压缩损耗_南京大学用DiP让扩散模型回归像素空间_实现10倍加速与SOTA级画质.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AIGC开放社区251031后转载/告别VAE压缩损耗_南京大学用DiP让扩散模型回归像素空间_实现10倍加速与SOTA级画质.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/AIGC开放社区251031后转载/_clean_reports/report__VAE___DiP___10_SOTA__507761d5.md

## 统计
- 原始行数: 295
- 正则后行数: 265
- 最终行数: 265
- 正则删除行数(估算): 20
- LLM二次删除行数: 0
- 最终删除行数(估算): 20
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowh32dnGoEiallEsYbguUWZDBMC9JvUD8oxTgG81oNBCLRhnBgoUq9rPONAxbdyBySDZ5QmUCQ59Qg/0?wx_fmt=jpeg)
- suani suani [AIGC开放社区](javascript:void\(0\);)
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
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=11)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=12)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=14)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsowh32dnGoEiallEsYbguUWZDBMC9JvUD8oxTgG81oNBCLRhnBgoUq9rPONAxbdyBySDZ5QmUCQ59Qg/0?wx_fmt=jpeg)
- suani suani [AIGC开放社区](javascript:void\(0\);)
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
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=11)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=12)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=14)
