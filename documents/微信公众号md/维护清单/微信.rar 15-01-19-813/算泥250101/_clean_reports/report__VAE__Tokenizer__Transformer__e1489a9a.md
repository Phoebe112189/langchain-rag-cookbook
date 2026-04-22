# 删除报告：何恺明团队重磅新作_去掉VAE_无需Tokenizer_纯Transformer预测数据比预测噪声更高效.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/何恺明团队重磅新作_去掉VAE_无需Tokenizer_纯Transformer预测数据比预测噪声更高效.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/_clean_reports/report__VAE__Tokenizer__Transformer__e1489a9a.md

## 统计
- 原始行数: 319
- 正则后行数: 284
- 最终行数: 284
- 正则删除行数(估算): 23
- LLM二次删除行数: 0
- 最终删除行数(估算): 23
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxculvMzw11X6a3o0F87juSTbOWgDhmw7eGHtyp92d1zl44EAr7YjHvPlug1Iseia8ZyOzPmuLhetw/0?wx_fmt=jpeg)
- 原创 suani suani [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSJAshbMh4qicztdcQP8F1deM6oppibY6ibpKhKswf0dRtQUyzKFZs2AWMA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSe5QDQ1IqX6c1qlB3qbicp0d8aoHYRqrea70icJk9QvPibicZOiaMpvIBl0A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSgVOX9WSibt17AjAPef5cbrJW6ia1SHiao3QVwunm4ZKge2RibSBb9tm8JQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSOnnIeneadnGEawDglPPMnxnsmnmTYiaozuNZgC3CU5NM69l0nnecykw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juS5bN9VialE49fXrXYvlhNic8icpQhf1zeX79PicGvTo1eZQXjngxC3UtXicQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSep40nHQ6e5DPIIYCPwLWXnCzcqce0Ur4rekXicUuLXkcyKgGIKib7txg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSvDj2qwhv30bWZHHtn6CAx5gs8iaYKjqMGdwCjibrUUNVYXAqkIQKJOJg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juS7okUrzYobnS2kSd8GKrqWwsp5ZKibJRa4aaPOCjRVy9ibslYIXibMOVicQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juS7l0yQv6e6YjPFFhGUGYCAMIfbMSr6ibW5ibZ60HBDH186EKk1HxSocSw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSicQ80TtoKf7D1q3icNTHnz9cgicTeibo5J4WcVvicIkVwRMUXHGS9DRpTVw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSqhJ6xZLXlCCC1p3mEOtmL6EicH439Zc1Yjkor9ssECLlP0M9DYB1BbQ/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://arxiv.org/abs/2511.13720
- https://people.csail.mit.edu/kaiming/
- https://github.com/LTH14/JiT
- [![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsoxculvMzw11X6a3o0F87juSTbOWgDhmw7eGHtyp92d1zl44EAr7YjHvPlug1Iseia8ZyOzPmuLhetw/0?wx_fmt=jpeg)
- 原创 suani suani [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSJAshbMh4qicztdcQP8F1deM6oppibY6ibpKhKswf0dRtQUyzKFZs2AWMA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSe5QDQ1IqX6c1qlB3qbicp0d8aoHYRqrea70icJk9QvPibicZOiaMpvIBl0A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSgVOX9WSibt17AjAPef5cbrJW6ia1SHiao3QVwunm4ZKge2RibSBb9tm8JQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSOnnIeneadnGEawDglPPMnxnsmnmTYiaozuNZgC3CU5NM69l0nnecykw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juS5bN9VialE49fXrXYvlhNic8icpQhf1zeX79PicGvTo1eZQXjngxC3UtXicQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSep40nHQ6e5DPIIYCPwLWXnCzcqce0Ur4rekXicUuLXkcyKgGIKib7txg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSvDj2qwhv30bWZHHtn6CAx5gs8iaYKjqMGdwCjibrUUNVYXAqkIQKJOJg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juS7okUrzYobnS2kSd8GKrqWwsp5ZKibJRa4aaPOCjRVy9ibslYIXibMOVicQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juS7l0yQv6e6YjPFFhGUGYCAMIfbMSr6ibW5ibZ60HBDH186EKk1HxSocSw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSicQ80TtoKf7D1q3icNTHnz9cgicTeibo5J4WcVvicIkVwRMUXHGS9DRpTVw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxculvMzw11X6a3o0F87juSqhJ6xZLXlCCC1p3mEOtmL6EicH439Zc1Yjkor9ssECLlP0M9DYB1BbQ/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://arxiv.org/abs/2511.13720
- https://people.csail.mit.edu/kaiming/
- https://github.com/LTH14/JiT
- [![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozz7fwicJ1vuRVkBsUqFp9AoxCQzIyECeCK50mcyicW1MY6JONjrSGYQ2P8wTQS9L7OA3U3EhlFNQPA/640?wx_fmt=png&from=appmsg)](https://mp.weixin.qq.com/s?__biz=MzE5OTExNjAzNw==&mid=2247487173&idx=1&sn=8860cb7487215f5869c13e134821dc2a&scene=21#wechat_redirect)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4Lct0eC9OInUTV3Zd1Ld4Y7TZ9PpxUkp0ibH7PxHls5xuBEBKwpDZ2cvBw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsozpEqZ7OrtMfZYYJP23q4LcYy0gSUDfBojibibCKNJ0TyoiccdVs3hFTGGTLpp89vCoRJ3sedDZV6WMg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)
