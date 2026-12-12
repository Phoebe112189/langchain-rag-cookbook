# 删除报告：加速200倍_单显卡1_8秒生成5秒高清视频_清华与Vidu解开了视频扩散模型的速度枷锁.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/加速200倍_单显卡1_8秒生成5秒高清视频_清华与Vidu解开了视频扩散模型的速度枷锁.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_clean_reports/report__200___1_8_5___Vidu__7699f1ba.md

## 统计
- 原始行数: 135
- 正则后行数: 106
- 最终行数: 106
- 正则删除行数(估算): 22
- LLM二次删除行数: 0
- 最终删除行数(估算): 22
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkspOoc9nbqoP2WyXRb1dq1g2NlsNibvQIQicvKTBr9n1OqWweS3S0fSFyDA5BJ256zzgromkYt543Q/0?wx_fmt=jpeg)
- 原创 AIGC开放社区 AIGC开放社区 [AIGC开放社区](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIdLVJKtTtJM6Qw3PG7gtdRxWr0IW0NghV7f41eHINuX8PJRyiblaptNw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIFCyzjpDia3rZMyxMxX21wFb5dOWOZImCTpSGIiccbFlo2mscoV7njauw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIFYM5vWHjursVDO0kBJCRT3SwKtUFPhY8pnDcgYTTEr9ErCqXPhbic6w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIibkVlKflO1m9V0APkFhFeAGVwlc5t7R1xoUJHtTDmSzjj3JrCKUkHdQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIyObDEqOBTgphF0qIDKCXtt4IDzvLgE1mDs5k794774pgWAJYj6Dv6A/640?wx_fmt=png&from=appmsg)
- 更多训练细节，团队表示将在下一版技术报告中提供。
- 上述训练得到的视频生成模型，在推理阶段采用了如下加速策略。 
- 将SLA的原始API替换为SageSLA，这是一个基于SageAttention的SLA CUDA实现。 
- 将扩散模型的采样步数进一步减少到一个很小的数值，例如 4 步或 3 步。 
- 以128 × 128的块级粒度将线性层（Linear layer）的参数量化为INT8。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTI6icbiaeOu6ZObHVbe8b2pC16JOqR9Oic7UEjtyMCGkL7F2hmPEAQQYYQg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIyzQrLr44aBzXicZZKFUjOr4eKmsQMic6Xj8DH8ibzGEicu7QlZ7exfDCBw/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://github.com/thu-ml/TurboDiffusion
- https://jt-zhang.github.io/files/TurboDiffusion\_Technical\_Report.pdf
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=11)
- [![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=12)](https://mp.weixin.qq.com/s?__biz=Mzg3Mzg5MjY3Nw==&mid=2247519924&idx=1&sn=1d9ab5f154bab99bf87b8ba6539385a2&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=14)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkspOoc9nbqoP2WyXRb1dq1g2NlsNibvQIQicvKTBr9n1OqWweS3S0fSFyDA5BJ256zzgromkYt543Q/0?wx_fmt=jpeg)
- 原创 AIGC开放社区 AIGC开放社区 [AIGC开放社区](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIdLVJKtTtJM6Qw3PG7gtdRxWr0IW0NghV7f41eHINuX8PJRyiblaptNw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIFCyzjpDia3rZMyxMxX21wFb5dOWOZImCTpSGIiccbFlo2mscoV7njauw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIFYM5vWHjursVDO0kBJCRT3SwKtUFPhY8pnDcgYTTEr9ErCqXPhbic6w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIibkVlKflO1m9V0APkFhFeAGVwlc5t7R1xoUJHtTDmSzjj3JrCKUkHdQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIyObDEqOBTgphF0qIDKCXtt4IDzvLgE1mDs5k794774pgWAJYj6Dv6A/640?wx_fmt=png&from=appmsg)
- 更多训练细节，团队表示将在下一版技术报告中提供。
- 上述训练得到的视频生成模型，在推理阶段采用了如下加速策略。 
- 将SLA的原始API替换为SageSLA，这是一个基于SageAttention的SLA CUDA实现。 
- 将扩散模型的采样步数进一步减少到一个很小的数值，例如 4 步或 3 步。 
- 以128 × 128的块级粒度将线性层（Linear layer）的参数量化为INT8。 
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTI6icbiaeOu6ZObHVbe8b2pC16JOqR9Oic7UEjtyMCGkL7F2hmPEAQQYYQg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsox9Egsodj9aRgobDlvCHcTIyzQrLr44aBzXicZZKFUjOr4eKmsQMic6Xj8DH8ibzGEicu7QlZ7exfDCBw/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://github.com/thu-ml/TurboDiffusion
- https://jt-zhang.github.io/files/TurboDiffusion\_Technical\_Report.pdf
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMmCsqFEt8ZDXFCRcaK4zMPfolPlc5iaV6nF0h27HuLDFwLIv2IAB63jNd319OicgEDGbaF69mz9DaGw/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=11)
- [![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMkvxLZ6qyzuEIa1sKPtqR9XSPSMAqdckRpK7QtLAsUagMhcc06NOTN8YUUgugV8Ip3aUqmjDTOHPg/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=12)](https://mp.weixin.qq.com/s?__biz=Mzg3Mzg5MjY3Nw==&mid=2247519924&idx=1&sn=1d9ab5f154bab99bf87b8ba6539385a2&scene=21#wechat_redirect)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_jpg/bVibMfbuuqMl5HlQqibQjxJnujf5SpFqzoFtLqibby9dDgtRNIhdgfXTI0kfe84CzqLHgRj5ic1z3diaU5zhocBdCWQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=13)
- ![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMkBwRXkicWXXrK7wrIZPK0We4uUpxoZmOUVaKNW4pxQj4j2ZicRCLmHTSfTKYCTaw4LhkqMsplC4tDQ/640?wx_fmt=other&from=appmsg&tp=webp&wxfrom=5&wx_lazy=1#imgIndex=14)
