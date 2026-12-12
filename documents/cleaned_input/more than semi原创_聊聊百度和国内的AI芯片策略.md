---
eid: fa924f100db3
is_stale: false
matched_chains:
- core:英伟达
- core:CUDA
- core:H100
- core:A800
- core:H800
- M7:英伟达
- M7:GOOGL
- M7:Google
priority: 8
publish_date: '2025-09-17'
research_type: T3
source_account: more than semi原创
strategic_alert: false
triage_date: '2026-02-01 19:47:53'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/K3flP3Hs1eicSoPKGjlbB46pSmrQjksMJkhfElg6XQUT5CBUCfJ9bz6bD73IibhbVZPj2TecYjTMr3oSfkxV6iaWg/0?wx_fmt=jpeg)

聊聊百度和国内的AI芯片策略
==============

原创 猫叔 猫叔 [More Than Semi](javascript:void\(0\);)

在小说阅读器中沉浸阅读

先说几点百度管理层的小会的内容，相信很多读者都看到这个消息了。

1、最让人意外的现金家底，之前市场误传百度账上只有 100 多亿美金现金，结果人家实际有 300 亿，差不多跟当前市值持平了。

2、主营业务每天能进 1 个亿现金流，这在国内企业里可不算常见。“现金打底 + 稳定盈利” 的王炸组合。

3、靠着robotaxi，百度居然已经是全球最大的服务商之一，订单量有时候能跟 Waymo 还多，可 Waymo 估值都给到 800 亿美金了，百度这部分业务却因为藏在 “其他收入” 里，连单独估值都没有。

4、AI 商业化的进展也很实在，去年这时候，AI 带来的收入才占 1%，现在一个季度就冲到 13%，不是靠 MAU 凑数，而是 “按结果收费”。

5、百度说自己可能是中国最大的 AI 赋能 SaaS 企业，规模能超飞书 5-6 倍、WPS 两倍，毛利还能到 70%-90%。

6、百度云不跟阿里比 “烧钱规模”，反而靠技术突围 。它是国内唯一能同时兼容英伟达 CUDA 和国产算力的厂商，客户用起来不用换系统，这在国产算力替代的大背景下太重要了。

7、芯片，之前也讲过很多昆仑芯的数据，非常亮眼。根据业内的一个估算，可能昆仑芯今年的营收跟寒王都有的拼。

  

关于金融时报的那个新闻，我们也说一下看法。

最开始的标题是这样的：

![image-20250917233856595](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicSoPKGjlbB46pSmrQjksMJVQO96Ty1w09dhkYQlhtZaCWv4oJgCebjytcue4uw2FzSuibB8AqM75Q/640?wx_fmt=png&from=appmsg)

  

这个标题看着就很奇怪，很不合逻辑，而且跟新闻的内容也不一致。因为文章在讲RTXPro 6000D，但标题确实所有芯片都不让买。

后来改成下面这个：

![image-20250917233554924](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicSoPKGjlbB46pSmrQjksMJic2y7sWhNbLs6rTFQwBRawnsc04o1jQBwS38qK21uKPUmNDSquWkib6A/640?wx_fmt=png&from=appmsg)

  

RTXPro 6000D不让买是符合逻辑的。

之前路透也有一篇报道讲这个芯片不好用，性能也不好，大厂们可能本来也没有买的意向。

![](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicSoPKGjlbB46pSmrQjksMJHPIz3PlbtQFgOYrM5ZgvAj9KeBkSrtm8mCfKF16jGwicZOD5RQY5bEA/640?wx_fmt=png&from=appmsg)

  

目前国产的推理卡应该表现的确实很好了，在这个背景下，没有必要再去买英伟达的阉割版，花这些钱还不如多多支持一下国产卡。

但对于训练的场景，我们还是要认识到跟英伟达的差距，不管国内国外，目前训练卡基本还是以英伟达为主。

之前路透设报道过关于B30A的芯片，也是为中国特供的，但性能已经超过了H100，远超H20，说明老美也意识到我们国产的芯片发展到了什么程度，再给一些杂七杂八的东西，我们是真的不会下单。

按照B30A的这个参数，拿来训练应该也是可以的，加上大厂们现在手里的上一代A800和H800也有些老旧了，如果B30A能放开，正好可以接替他们。所以笔者认为如果美国同意卖这个B30A，我们这边大概率也会批准CSP们去买。

![image-20250917234256632](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicSoPKGjlbB46pSmrQjksMJy6I1ibxFP06RlRicvNvwvVia1oso6YAKJQ5nc6xWkzDiaXLdjZE47CPKjg/640?wx_fmt=png&from=appmsg)

  

最后放一张国产芯片替代的图，这个图网上应该很容易找到，为避免荐股的嫌疑，我们把公司码掉。

![image-20250917223624681](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1eicSoPKGjlbB46pSmrQjksMJ31Eaiaw57ryZFNGTic4ZB3fMmXQfeoSUKic0iamvGibibwawE5OkGBFkgQsw/640?wx_fmt=png&from=appmsg)

  

星球中最近刚放了国外CSP大厂的ASIC情况：Google、Meta、xAI等自研芯片的进展、出货量、价格等，有兴趣的读者可以来星球查看。

知识星球

  

  

我们在星球中，每天都会更新行业信息、投行数据和精选分析报告，我们还会把关键的信息整理到网盘中，持续更新。

  

![图片](https://mmbiz.qpic.cn/sz_mmbiz_png/K3flP3Hs1e9wvupTZE2kEcQFrynvprWMEZkPl4iahOBMPficcve6Sr4ia66kfNzGcserzGAicyR292Y6jRCcccVibzQ/640?wx_fmt=png&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=9)