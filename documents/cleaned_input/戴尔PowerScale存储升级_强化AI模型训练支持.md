---
eid: 3e5e8ce11e2afa1e69fc8d5017f9b65ea2e71604
research_type: T1
priority: 3
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
戴尔PowerScale存储升级，强化AI模型训练支持


PowerScale是戴尔对收购的EMC Isilon横向扩展文件存储器重新命名的品牌。目前，全闪存PowerScale系列拥有五款型号：F200、F210、F600、F710和F900。其中，F210和F710系统在二月份发布，它们采用了PCIe Gen 5总线和Sapphire Rapids Intel CPU。这些系统均作为PowerEdge服务器的DAS，运行OneFS操作系统，支持从3个节点扩展至252个节点。

F910与F900在结构上类似，均采用2RU机箱，配备24个NVMe驱动器。每个节点最大容量可达1.87PB，这得益于采用了61TB的SSD，我们推测可能是Solidigm提供的QLC SSD。戴尔非结构化数据解决方案（UDS）部门的高级产品经理Tom Wilson在他的F910博客中提到，F910的密度相比早期发布的F710每RU提高了20%。

F910实质上是F900的升级版，从Cascade Lake CPU升级到Sapphire Rapids CPU，并从Gen 3 PCIe升级到Gen 5总线。同时，它还需要搭配OneFS v9.8操作系统，而F210和F710则使用的是OneFS v9.7。


F910不仅适用于本地部署，其OneFS v9.8操作系统还可作为APEX文件存储在公有云（AWS和Azure）中使用。戴尔表示，F910的流媒体性能比F900提高了127%，并且比Azure NetApp Files的速度快六倍。此外，戴尔还宣称它是Nvidia DGX SuperPOD的首个以太网存储系统。

Wilson在博客中强调：“F910加速了AI管道中的模型检查点和训练阶段，并通过每个集群最多300PB的存储量保持GPU的利用率。”他还提到：“通过提供比上一代更高的每瓦性能（达到2倍），F910有效控制了存储成本并优化了存储利用率。”这里所指的上一代产品是运行OneFS 9.5的F900。

OneFS 9.8新增了对NFS v4.1的RDMA支持、适用于Azure的APEX文件存储以及针对IPv6网络的基于源路由的功能。PowerScale操作系统因其保护AI数据免受污染攻击和模型反演攻击的能力而备受关注。模型反演攻击（Model Inversion Attacks）指的是攻击者通过训练自己的机器学习模型来预测目标模型的输入数据，类似于使用AI模型数字孪生进行逆向工程。有关OneFS如何防御模型反演攻击的更多信息，可以参考Defense.AI博客（https://defence.ai/ai-security/model-inversion/），但具体防御措施尚未公开。

戴尔ISG营销高级副总裁Varun Chhabra在简报中宣布：“我们很高兴推出Project Lightning，它将在PowerScale中提供一个针对非结构化数据的并行文件系统。Project Lightning将带来极致性能和无与伦比的效率，实现接近线路速率效率——97%的网络利用率，并能够满足成千上万数据密集的GPU。”

“Lightning的性能将比传统的全闪存横向扩展NAS厂商高出20倍，使PowerScale成为最先进AI工作负载的理想平台。”

戴尔的Project Lightning有着丰富的历史背景。早在2010年，该项目就涉及PCIe/闪存缓存技术。如今，它已经发展到使PowerScale集群节点能够并行执行I/O操作。不过，戴尔尚未透露F910的软件是如何更改以增加并行文件系统访问功能的。例如，OneFS 9.8的发行说明中并未提及并行访问的相关内容。


目前尚不清楚并行文件系统支持是否已扩展至其它全闪存PowerScale产品。对此，我们已经向戴尔方面进行了咨询。

Chhabra在网络方面补充说：“随着GPU的尺寸和需求的不断增长，网络也必须能够跟上从GPU到GPU以及从服务器到存储的数据流量。网络的作用至关重要。为此，我们与Broadcom展开合作，并将有一系列重要公告，旨在帮助客户优化他们的AI网络架构，确保基础设施发挥出最佳性能。我们拥有一系列基于以太网的NIC、交换机和网络架构，并且这些方面都在不断进步。首先，我们推出了一款全新的基于Broadcom Tomahawk 5的PowerSwitch，支持400G和500G的交换。”

Wilson 表示：“我们计划在今年下半年宣布进一步的增强功能。”这些功能包括：

61TB QLC驱动器，将存储容量和数据中心密度加倍，以容纳训练复杂AI模型所需的大型数据集。

提供200GbE以太网和HDR 200G InfiniBand可选方案，旨在提高连接性、加快数据访问速度和实现更无缝的集群扩展；同时还将推出NVIDIA Spectrum-4和Quantum QM8790交换机。

PowerScale F910将于2024年5月21日起全球上市。可以在戴尔的规格表和PowerScale网站上找到更多关于戴尔AI优化PowerScale节点的信息。

戴尔的一位发言人告诉我们：“新的并行文件系统将在后续推出，我们今天不公布具体可用时间。”

PowerScale市场定位

戴尔的并行文件系统IO功能将PowerScale定位为与Lustre、IBM Spectrum Scale、VAST Data、WEKA和其它并行访问文件系统存储竞争者一较高下的产品。这一功能瞬间提升了PowerScale的竞争力，使其成为AI模型训练存储的有力竞争者，因为所有最快的Nvidia GPUDirect认证文件系统都是并行的，而非顺序的。

2月22日，Michael Dell在推特上写道：“如果存储不能快速提供数据，来自Nvidia的GPU往往会闲置。这正是我们创造PowerScale的原因，它是世界上最快的AI存储。”然而，这一评论与GPUDirect供应商的统计数据存在出入，后者显示，当时的顺序IO PowerScale相较于DDN、华为、IBM、NetApp的BeeGFS、VAST和WEKA等并行系统表现稍显落后。


如今情况应当有所改变，我们期待看到更新的PowerScale GPUDirect性能数据。

通过采用并行访问技术，PowerScale现在与NetApp的ONTAP文件系统（它是横向扩展但非并行的）以及Qumulo等竞争对手区别开来。

\-----

Source:Chris Mellor; Dell PowerScale storage upgraded in grab for AI model training; May 20, 2024


\--【本文完】\---

近期受欢迎的文章：

1.  [Dell+NVIDIA: AI工厂（5篇）](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494801&idx=2&sn=2e8465774e576855736e0d39d4248569&chksm=ce88379af9ffbe8c313d385f1fbc12e0c203fd2a69f4492a83904472bfa3bcf97911dbb4636d&scene=21#wechat_redirect)

2.  [AI的巨大势能已经显现：财报摘要 NVIDIA/DELL/NetApp/HPE/Pure Storage/IBM](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247494113&idx=1&sn=09e1b412c5c4afbb88927ebfbe37d454&chksm=ce8832eaf9ffbbfc74183935899212da7337937fb3e6a7de6b87612d3360eb72de6344a4927b&scene=21#wechat_redirect)

3.  [世界移动通信大会（MWC）2024：采访Michael Dell](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247493968&idx=1&sn=db529080da19ae287ecdae9f1a6f16c8&chksm=ce88325bf9ffbb4d2c3424fdb458ecc9f11d9cf78fe5aa5e4c089a763bf8c6eacbf1905774f1&scene=21#wechat_redirect)

4.  [HPE/Dell/Pure Storage/NetApp 财报摘要](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247488074&idx=1&sn=e83628402488bc752e3fa57722a1c0f8&chksm=ce8bc941f9fc40572e5466e39bc6579d97a90d41a565f57c4c6dfb0932e74b254b45ecd2629a&scene=21#wechat_redirect)

5.  [存储 TCO 分析：AWS、Dell EMC 与存储替代方案](https://mp.weixin.qq.com/s?__biz=Mzg3MDY0OTQ0NA==&mid=2247485836&idx=1&sn=c7542277b2013c0fa66373434f7c819a&chksm=ce8bd287f9fc5b915ac55ebe3acdf3384b2aee541301b67485a3ae74cdedfffb6736719e617d&scene=21#wechat_redirect)


更多交流，可添加本人微信

（请附姓名/单位/关注领域）


[阅读原文](javascript:;)
