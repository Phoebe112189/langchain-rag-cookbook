---
eid: aa77a3906965c7aef4873103c83ac5ff56eab502
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
英伟达GTC：新一代GPU规格分析（2024）


​


本文来自“[**英伟达GTC专题：新一代GPU、具身智能和AI应用（精华）**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247517282&idx=1&sn=dcde5c63a445b27cf1d1439987adf8c9&scene=21#wechat_redirect)”。GTC 2024于美国加州圣何塞会议中心及线上举行，发布加速计算、生成式AI以及机器人领域突破性成果。

1）B100及后续芯片路线。B100预计采用BlackWell全新架构，与H200系列相比性能有望翻倍提升，GB200或于2024-2025年推出，芯片迭代周期缩短至1年，带动配套工艺及组件加速升级。

2）具身智能：AgilityRobotics、波士顿动力公司、迪士尼和Google DeepMind等公司将参加GTC机器人相关会议，现场将展出25款机器人。黄仁勋曾表示具身智能是AI下一个浪潮，2024年初英伟达投资人形机器人公司FigureAI并成立通用具身智能体研究实验室GEAR，大会或将更新相关成果。

3）AI应用。本次GTC共有亚马逊、Anthropic、Runway等1000多家参会企业，300多家参展商将展示英伟达平台在农业、汽车、云服务等行业的应用。多模态大模型助力AI赋能下游行业，提升推理侧算力与带宽要求，数据中心、CDN等或将受益AI应用带来的新一轮流量增长。

B100性能预计大幅提升，GB200有望超预期。英伟达将推出全新芯片架构BlackWell，或为英伟达首次采用多chiplet设计的架构。B100成为首款基于BlackWell架构的芯片，预计为MCM多芯片封装，台积电N3或N4P制程工艺，可能使用CoWoS-L，性能预计至少为H200的2倍，H100的4倍；首发内存或为200G HBM3e，约为H200的140%；或采用224Serdes。

为了更快推向市场，B100前期版本或使用PCIe5.0和C2C式链接，功耗700W，方便直接沿用H100的现有HGX服务器，后续将推出1000W版本，转向液冷，并将通过ConnectX8实现每GPU网络的完整800G。根据英伟达芯片路线图，GB200将于2024-2025年推出，由CPU和GPU通过NVLinkC2C连接构成，或采用NVLink5.0及192GB HBM3e内存，性能有望超预期提升。

更多GPU技术细节，请参考文章“[最新版：GPU显卡天梯图（2023年11月）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744562&idx=1&sn=56b0eb672d2d4b209f856b40d7415234&chksm=83e8e093b49f69851eeb9d1196cdef2bc9c2cb904a388b49af2a38bf19171efd550cd1b7e4d2&scene=21#wechat_redirect)”，“[全球GPU呈现“一超一强”竞争格局](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744316&idx=1&sn=c7aa9eb5443eb645c8c349af68771572&chksm=83e8e39db49f6a8bbba750337f53760b8495623c4e47d51303a0f9b03c53af4f83acee45aceb&scene=21#wechat_redirect)”，“[2023年GPU显卡词条报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743869&idx=1&sn=c217b78a19cbd89224f558afe187554a&chksm=83e8e25cb49f6b4a66792f4cd9d723d2f6df440802d9d216f7579134140699ad79036ae9ae60&scene=21#wechat_redirect)”，“[HBM崛起：从GPU到CPU](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743645&idx=1&sn=03a1bf6f7b852593e9309cdbc72538b6&chksm=83e8e53cb49f6c2a756387c0cf30fe7f5ecdff9fc81e4594502020734b68872d11e162f4f626&scene=21#wechat_redirect)”，“[英伟达GPU龙头稳固，国内逐步追赶（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742844&idx=1&sn=7bb7bed583160b5f4e53845448ff9c17&chksm=83e8e65db49f6f4b1dd2c8b997365322c38d5ec0f0b28b0dc9cdbc8c49fbd16e1095aea00a09&scene=21#wechat_redirect)”，“[英伟达L40S GPU架构及A100、H100对比](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742679&idx=1&sn=d27f86c70338856f765f65ddbc914d51&chksm=83e8d9f6b49f50e05e8dfd9daa2b9af2301c7942302b25553df8f4f9e9959d043075d97f8be6&scene=21#wechat_redirect)”，“[AI芯片第一极：GPU性能、技术全面分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650742258&idx=1&sn=68d38942427abf0f15147986de0fd8bc&chksm=83e8db93b49f5285bd854d9eae7ec09f669b750fd4ff92845d58cf999a87ba88240ef76ec644&scene=21#wechat_redirect)”，“[主流国产GPU产品及规格概述（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741835&idx=1&sn=3e6f0d9cb449354b5957e6245e3d0a5c&chksm=83e8da2ab49f533ca50cc4310f29ae82ed09b843e79028d3435135e1b3b5e7581f34f4808392&scene=21#wechat_redirect)”，“[新型GPU云桌面发展白皮书](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741252&idx=1&sn=abca98e5cdd403c76e46a0a4e78042b5&chksm=83e8dc65b49f5573e431dd56130e38fb9263459420fad4337f7636e70ca26de8d19d49a0d35c&scene=21#wechat_redirect)”，“[国内外GPU现状：海外龙头领跑，国产差距明显](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739882&idx=1&sn=bfa140edd09616a897a5eaacd7bc1d53&chksm=83e8d2cbb49f5bddb50a18d07bcae395be8abf1f3c26aeee66c6704d2c1afafae881eae119f6&scene=21#wechat_redirect)”，“[GPGPU流式多处理器架构及原理](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650739114&idx=1&sn=e67aaeccb80ce0f9da89121b603a1bc2&chksm=83e8d7cbb49f5eddcb3ff015e15fd9c41b64454fa665426142ed4043456825fbc1c95a7a4c44&scene=21#wechat_redirect)”等等。
