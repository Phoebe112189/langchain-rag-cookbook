---
eid: 6843056e15621953f81bebeefebde7b1e54e46be
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: []
---
Oracle双活两地三中心容灾架构
=================


​


两地三中心容灾解决方案中的“两地三中心”一般指的是一个生产中心、一个同城灾难备份中心、一个异地灾难备份中心。生产中心的数据同步地复制到同城灾难备份中心，同时，生产中心的数据异步地复制到异地灾难备份中心。

同城灾备中心通常具备与生产中心等同业务处理能力，应用可在不丢失数据的情况下切换到同城灾备中心运行，保持业务连续运行。在生产中心和同城容灾中心同时不可用时，可在异地的容灾中心实现业务的恢复，保持业务连续性。

相比仅建立同城灾难备份中心或异地灾难备份中心，“两地三中心”的方式结合两者的优点，能够适应更大范围的灾难场景，对于小范围的区域性灾难和较大范围的自然灾害，都能够通过灾难备份系统较快地响应，尽可能保全业务数据不丢失，实现更优的RPO和RTO。所以，两地三中心容灾解决方案得到了广泛的应用。

Oracle实现两地三中心部署主要是采用Oracle Data Guard技术，Data Guard可以实现两地三中心部署，这有利于实现容灾的目的，提高企业的可用性、可靠性和安全性。

本文来自“[**Oracle双活两地三中心容灾架构**](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247509769&idx=1&sn=3b3eff208ec13dd1b7a65d7134a218a2&scene=21#wechat_redirect)”，更多内容参考“[**Oracle双活两地三中心容灾架构**](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247509769&idx=1&sn=3b3eff208ec13dd1b7a65d7134a218a2&scene=21#wechat_redirect)”。


关于容灾备份详细技术及资料获取，请参考“[关于容灾及备份的关键指标](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650737072&idx=1&sn=88d11604a22aa3cf0f3d2c29b50cadd0&chksm=83e8cfd1b49f46c7b7be3e6c3f6357e770e6e9e8d55cbf9b2f25a883ebe361ffc0190058a617&scene=21#wechat_redirect)”、“[金融级数据库容灾技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731614&idx=2&sn=0fcda31916ff04f78ab7f6e82acde80d&chksm=83e9323fb49ebb29e3c15f54e6d404e89a57c766f32aa59d02fea17d9ce8316d7c5f01a904c3&scene=21#wechat_redirect)”、“[灾备技术：容灾与备份区别、灾备规划](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729841&idx=2&sn=a20fc76c5941f94e59a96bcba6df6886&chksm=83e92b10b49ea206ce62837e00d05e7d7ae7a6499f3b3e4313e7f6635bb0ca516c36b78bf303&scene=21#wechat_redirect)”、“[数据中心“容灾”和“备份”的区别](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721731&idx=1&sn=9eef5ad92e25f90b40f4969db5d47112&chksm=83e90ba2b49e82b4074def716f4314f5944c6e1e94dbb1b5b97d3a5ea5a88347d02645fa1fff&scene=21#wechat_redirect)”、“[核心交换机链路聚合、冗余、堆叠、热备份](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736866&idx=1&sn=cb63505f20e59ec815cce82624a816ea&chksm=83e8ce83b49f479556309d6d858fbd02861d9066b3335c0101c0bffa17edf71226ad94d854e6&scene=21#wechat_redirect)”、“[灾备技术：容灾与备份区别、灾备规划](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729841&idx=2&sn=a20fc76c5941f94e59a96bcba6df6886&chksm=83e92b10b49ea206ce62837e00d05e7d7ae7a6499f3b3e4313e7f6635bb0ca516c36b78bf303&scene=21#wechat_redirect)”、“[**收藏: 数据备份技术知识梳理**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650725992&idx=1&sn=df59f5a478b171979e5b6c40f06bf4bf&chksm=83e91809b49e911fcca0c6d0ad9c9b0fc44beb1e52cd1882bf1e279e143148aa8da21f7fbc10&scene=21#wechat_redirect)”、“[收藏：一文详解备份解决方案知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650721815&idx=1&sn=ba00a8ed086eb29a8d216d650bf5c83b&chksm=83e90876b49e8160f4f4de637245be6ed8849d2fec1b58020eacf674f439de678b3e6de7677a&scene=21#wechat_redirect)”、“[业界主流存储双活仲裁方式比较分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650735035&idx=1&sn=a49469577e0377380382b5e313ee2476&chksm=83e8c7dab49f4eccb4b7a9f59a6f66f0a1f949b40863197b089b9832da37442d0f64da835452&scene=21#wechat_redirect)”、“[数据中心的双活与灾备方案设计](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728910&idx=1&sn=0fb74cfa7453d66855f67b79488c3567&chksm=83e92fafb49ea6b946955dc2cf45bab1fe30f3cdbc45d985a6513702b68059a8c9be23c5843a&scene=21#wechat_redirect)”等等。
