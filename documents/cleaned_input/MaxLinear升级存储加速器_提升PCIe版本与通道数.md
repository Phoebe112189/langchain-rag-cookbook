---
eid: 81df530bcdd94c69c6f57d8d854580b8b01d980c
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["strategy", "ai_supplychain"]
---
MaxLinear升级存储加速器，提升PCIe版本与通道数


MaxLinear发布了MxL8900存储加速器，作为MxL8800系列的强化版，不仅降低了延迟，还即将支持PCIe 5标准。

MaxLinear的Panther III加速卡，其功能与DPU插卡相似，但更多地被设计为CPU的减负工具。它直接从主机服务器的CPU中接管了压缩、重复数据删除及编码/解码等任务，以更快的处理速度和更低的能耗运行。据称，这款加速卡在处理结构化数据时能够实现高达15:1的数据缩减率，在非结构化数据上也能达到12:1的比例，进而分别将NVMe SSD的有效存储容量显著提升了15倍和12倍。

MxL8800系列支持PCIe 3和4，吞吐量范围从25 Gbit/s到200 Gbit/s，编码/解码延迟分别低于60微秒和27微秒。该系列最多可支持16张卡级联，将吞吐量提升至400到3200 Gbit/s。

在硅谷六月举行的IT新闻发布会上，MaxLinear营销总监Mark Moran介绍了这款新产品。Moran对Panther产品进行了这样的阐述：“我们不再将其称为DPU，因为DPU这一术语已被SmartNIC占据，业界现在通常将DPU与内置Arm处理器的设备相联系。而我们的产品内部并不包含Arm处理器，因为它们速度较慢。我们更倾向于称其为存储加速器。”


新一代MxL8900系列在保持吞吐量不变的同时，进一步降低了编码/解码延迟，分别降至40微秒和25微秒。


Moran特别强调了Panther在节省存储驱动器物理空间方面的优势，其12:1的有效容量提升显著降低了电力消耗。他设想，每12个驱动器被一个Panther卡替代，将极大缓解电力和空间受限的数据中心的压力，满足AI相关的存储需求。

他进一步指出：“如今，AI成为热门话题，但随之而来的问题是如何获取并存储所有数据。用户希望安全地存储所有数据，因为他们不知道哪些数据未来会变得有价值。”

通过Panther卡，一个原本配备8个10TB NVMe SSD的服务器可以提供相当于960TB的有效存储容量，同时每GB的有效成本也相应降低。

Moran还透露，即将支持PCIe 5，尽管具体性能数据尚未公布。鉴于PCIe 5的总线速度是PCIe 4的两倍，预计吞吐量将大幅提升。关于未来可能的新功能，Moran表示：“计划增加更多重复数据删除的卸载能力，提升压缩效率，并引入新的压缩级别。”

MaxLinear同时向OEM销售Panther芯片和Panther卡，戴尔便是其客户之一。

\-----

Source:Chris Mellor; MaxLinear upgrades storage accelerator with PCIe generation and lane count bumps; June 26, 2024


\--【本文完】\---

近期受欢迎的文章：

1.  [利用DPU加速HPC和AI：策略与获益](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247497774&idx=1&sn=094542c182e97c2cb7dfee7c8c3edaf0&chksm=ce882325f9ffaa33327442a05574a0b8ca343d78c699022c234efb1767218e0c4ce4c1f0e8cd&scene=21#wechat_redirect)

2.  [【一文】DPU的应用场景](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247491454&idx=3&sn=11a1b4d0604b1e18343d0c96188267f2&chksm=ce8bc475f9fc4d63f430d36801aedc2577d1e80d0636d1c1c63e8c284497f9faae8a21d0fe3c&scene=21#wechat_redirect)

3.  [Intel IPU E2100 DPU 正式发布](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496041&idx=1&sn=b4b12a57afbeaf5601e6c288249ef545&chksm=ce882a62f9ffa374d217649975311ec5e96df408170f1b35b5eaa7ff4660dbc1faf7fced78d0&scene=21#wechat_redirect)

4.  [VAST Data创新：将BlueField3 DPU转型为GPU服务器存储控制器（另2篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494346&idx=2&sn=2e7121f09d6f17d6f8672c152e42e9ff&chksm=ce8831c1f9ffb8d708ecfad901e99f69d1198f377760148c554200353281ce009accb8a5d4c4&scene=21#wechat_redirect)

5.  [打造基于DPU加速的PB级存储解决方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247496448&idx=1&sn=13e2af78f826e06941827884d5d335d7&chksm=ce88280bf9ffa11d28b133a4bae1c19fd8c7ee6dca815050ffd3c0cbd6e19dd04867ba56a0d5&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
