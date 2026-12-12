---
eid: e752423d1c7486fedff1e26f6b5a275c44271242
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
分享：Sora技术深度解析
=============


​


文生视频大模型Sora横空出世，能够根据文本指令或静态图像生成1分钟的视频。其中，视频生成包含精细复杂的场景、生动的角色表情以及复杂的镜头运动，同时也接受现有视频扩展或填补缺失的帧。

**相关阅读：**

*   [大模型训练：如何解决GPU万卡互联挑战？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748153&idx=1&sn=4ad7ea74002fff4e5f50797a0e72566f&chksm=83e8f298b49f7b8e5e57d558c1e6f2f49cc2ae4251d4cccf10ff1d9facbb7bb0915a43a7a545&scene=21#wechat_redirect)

*   [英伟达GB200 NVL72全互联技术，铜缆方案或成为未来趋势？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748156&idx=1&sn=f3e0d704411003881b1f1a45e5b1b916&chksm=83e8f29db49f7b8b439fac27668888a97566aa18b559ceb0146c6846e0bf735ed0f7f15886e2&scene=21#wechat_redirect)

*   [InfiniBand与RoCE对比分析：AI数据中心网络选择指南](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748147&idx=1&sn=f4c6d367eb8ccc048ddc805c2b975cd8&chksm=83e8f292b49f7b849def4924824d35f016563f20f1857bb8ba660496c0debeac671ff6f4c65d&scene=21#wechat_redirect)

*   [英伟达未来AI芯片架构推演](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748146&idx=1&sn=18d57ae433c850e67185f7821c14661f&chksm=83e8f293b49f7b85ecebaa010df051dd5aba45402e12a21541c3323a52d2c8aea09b8758f763&scene=21#wechat_redirect)

*   [A100/H100/GH200集群：网络架构及光模块需求](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748111&idx=1&sn=ae405d3a842308508005769bc3dbc2d1&chksm=83e8f2aeb49f7bb80d88f91498486faac62dfbcfe726525186f894829b8c24c43ca297e9a162&scene=21#wechat_redirect)

*   [英伟达Blackwell性能翻5倍，AMD/Intel产品升级，国产厂商如果应对？](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748006&idx=1&sn=6883dc6e0bec98cc816c510ffeaf8abc&chksm=83e8f207b49f7b1151a0ea934fd6488cb789f5e985f067835d66df913902656c65f212a0dc6f&scene=21#wechat_redirect)

*   [2024中国“百模大战”竞争格局分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650748112&idx=1&sn=36934cf20102f4d18a412812f16bc753&chksm=83e8f2b1b49f7ba7214791b5ac9814b5bd6e3872bf7bd6a1d02a7679dd941c5a343f5893121b&scene=21#wechat_redirect)

*   [H100/H200、B100、X100 GPU架构演进总结](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650747859&idx=1&sn=0fdcfea9635f7a6ea2f1db1c86fae91f&chksm=83e8f5b2b49f7ca45ed0e01cabbc796cbd5ceeeb3f3a1267805c2de0596e4c57e30e2cdf0d1a&scene=21#wechat_redirect)

*   [英伟达AI服务器NVLink版与PCIe版的差异与选择](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650747853&idx=1&sn=095694fe5022cbcad9b6cb16cae0d585&chksm=83e8f5acb49f7cbaa49f2684d5a21601f8c46e7ecd32670394297b495624f07dfb709e739b3d&scene=21#wechat_redirect)


总体而言，不管是在视频的保真度、长度、稳定性、一致性、分辨率、文字理解等方面，Sora都做到了业内领先水平，引领多模态产业革命。此外，当Sora训练的数据量足够大时，它也展现出了一种类似于涌现的能力，从而使得视频生成模型具备了类似于物理世界通用模拟器的潜力。

Sora借鉴LLM中将文本信息转化为token的思路，针对视频训练视觉patch,实现视觉数据模型的统一表达，实现对多样化视频和图像内容的有效处理和生成，之后通过视频压缩网络分解为时空patches,允许模型在时间和空间范围内进行信息交换和操作。

从Sora技术报告来看，时空patches或借鉴谷歌ViViT操作。ViViT借鉴ViT在图片分割上的思路，把输入的视频划分成若干个tuplet,每个tuplet会变成一个token，经过spatial temperal attention进行空间和时间建模获得有效的视频表征token。

传统方法可能将视频简单分解为一系列连续的帧，因而忽略了视频中的空间信息，也就是在每一帧中物体的位置和运动。我们认为，由于连续帧存在时空连续性，Sora的时空patches可同时考虑视频中时间和空间关系，能够更加精准生成视频，捕捉到视频中细微的动作和变化，在保证视频内容连贯性和长度的同时，创造出丰富多样的视觉效果，灵活满足用户的各种需求。


关于CPU、服务器和存储详细技术，请参考“[下载提醒：服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)”，“[2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)”、“[2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)”、“[2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744183&idx=1&sn=746c077657af91dbfdd746c42b4847a7&chksm=83e8e316b49f6a00d6034a396157decd73ce0e9eac94587040a98506484214884ef2d0ddd58f&scene=21#wechat_redirect)”、“[2023服务器产业链及市场竞争格局](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741387&idx=1&sn=55a02afd0d17077589e6c1a08715db10&chksm=83e8dceab49f55fc26e4a5517aad3dd948b201276d25d50ba7d22c44bb781b510d2faf5b3eed&scene=21#wechat_redirect)”、“[存储系统关键技术全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744809&idx=1&sn=a4cdc160176f3730fc812eb0a98836b8&chksm=83e8e188b49f689e141d705b9e63f6dc1861027c21897c14183b75cf751b6093c709d3e676c2&scene=21#wechat_redirect)”、“[**更新下载：存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”、“[存储芯片技术基础知识介绍（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744012&idx=1&sn=8d797a8085babdb6e7c5b5948bc745c7&chksm=83e8e2adb49f6bbb83b7148e1b40cd222907e4ffba26e4d9e6e4bd6506e7749e28a3324b6408&scene=21#wechat_redirect)”等等。
