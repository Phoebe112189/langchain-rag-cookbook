---
eid: 0a3f10550f430d523bbca8f0e5bcb2d72bf1b594
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: []
---
存储激荡60载：DRAM、Flash、存算一体、HBM和CXL


处理器从内存中读取数据，而内存从闪存中加载数据。DRAM属于易失性存储器，使用电容存储，必须隔一段时间刷新，一旦停止刷新存储的信息就会丢失。而Flash属于非易失性的存储，在断电后不会丢失数据，是在ROM的基础上演进而来。DRAM读写速度比Flash快、成本高、功耗较大、寿命长、结构简单集成度高，Flash的优势在于容量大、成本低。

本文来自“[**存储激荡六十载：DRAM、Flash、存算一体、HBM和CXL**](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247510200&idx=1&sn=97411a6519cd9f9e09771afd9d592f4a&scene=21#wechat_redirect)”存储专题系列一：新应用发轫，存力升级大势所趋**、**存储专题系列二：存力需求与周期共振，SSD迎量价齐升。

存储的下游应用过去以手机、PC和服务器为主，以手机、PC为例的消费电子自去年以来需求持续低迷，至今复苏需求仍不明朗，而人工智能和汽车电子作为新兴应用方兴未艾，激发大量增量需求。在年初现象级AIGC应用ChatGPT出圈后，全球科技巨头争相在AI领域发力，将刺激更多配套的存储器用量。另一方面，随着新能源汽车发展与汽车智能化不断演进，汽车有望成长为新一代的智能终端，或将复制手机、PC的发展路径，依赖于存储空间的提升来支持ADAS、高精度地图、事故记录、娱乐等功能的突破。

我国已初步完成在存储芯片领域的战略布局，但由于起步较晚，且不时受到技术封锁，在DRAM、NAND Flash高端存储产品市场较韩系、美系龙头厂商仍有一定差距。

**下载链接：**

*   **[服务器基础知识全解(终极版)](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741318&idx=1&sn=109db31f0a49f20170ec5744b9c7a67e&chksm=83e8dc27b49f5531df8627770d66f835cc62954228702fde80e0f1c82c02cf9175bf83efbd2d&scene=21#wechat_redirect)**

*   **[存储系统基础知识（精编版）](https://mp.weixin.qq.com/s?__biz=MzU1NzQ0NjQ3NA==&mid=2247505347&idx=1&sn=23ad579a63c4c2594c4f37a24ed4e2ee&chksm=fc3731e6cb40b8f07f34370f8be7a90b532b16423b6933a32bbf5de328ddf0cd38177c9c4f1f&scene=21#wechat_redirect)**

*   [2023年服务器计算机CPU行业报告](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745237&idx=1&sn=eb307f474a6df8eaef1fd3dbf9f5d99d&chksm=83e8eff4b49f66e2101bac70d6046e388f36af596c39e679630181934cd8acb98f9663e42848&scene=21#wechat_redirect)

*   [2023年机架式服务器行业洞察](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744924&idx=1&sn=08116f9b46b9a83fef7a3937c258e901&chksm=83e8ee3db49f672b51a4137fc74d812b30631eb548871fb2592f20cea3b949862d50dd9fc85a&scene=21#wechat_redirect)

*   [2023~2025服务器CPU路线图](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744183&idx=1&sn=746c077657af91dbfdd746c42b4847a7&chksm=83e8e316b49f6a00d6034a396157decd73ce0e9eac94587040a98506484214884ef2d0ddd58f&scene=21#wechat_redirect)

*   [2023服务器产业链及市场竞争格局](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650741387&idx=1&sn=55a02afd0d17077589e6c1a08715db10&chksm=83e8dceab49f55fc26e4a5517aad3dd948b201276d25d50ba7d22c44bb781b510d2faf5b3eed&scene=21#wechat_redirect)

*   [存储系统关键技术全解（终极版）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744809&idx=1&sn=a4cdc160176f3730fc812eb0a98836b8&chksm=83e8e188b49f689e141d705b9e63f6dc1861027c21897c14183b75cf751b6093c709d3e676c2&scene=21#wechat_redirect)

*   [**更新下载：存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)

*   [存储芯片技术基础知识介绍（2023）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744012&idx=1&sn=8d797a8085babdb6e7c5b5948bc745c7&chksm=83e8e2adb49f6bbb83b7148e1b40cd222907e4ffba26e4d9e6e4bd6506e7749e28a3324b6408&scene=21#wechat_redirect)


关于NVMe技术，请参考文章“[NVMe SSD性能影响因素一探究竟（上）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744514&idx=1&sn=a835729cd73c94e7eec3f42fe4525069&chksm=83e8e0a3b49f69b56d25d464c2bfcbeb514d0acf8a70aa7e7a693607ca0dd730db7180cd2656&scene=21#wechat_redirect)”，“[NVMe SSD性能影响因素一探究竟（下）](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650745269&idx=1&sn=23a2f2904d74ffb3421e8061a6f84a2b&chksm=83e8efd4b49f66c2675fe4f418ee36981ac631ef72b54babfaf8fedafff533f10e6ad3df7e2e&scene=21#wechat_redirect)”，“[一文掌握RDMA、NVMe和NVMe-oF](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650744040&idx=1&sn=94f7d32e8d4d6fdb38be9a18416678ca&chksm=83e8e289b49f6b9f65bcc62988ef550cb02a36f956c63b6edbb31558fdf7b24d569f77ae8cb2&scene=21#wechat_redirect)”，“[收藏：NVMe协议基础原理介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736679&idx=1&sn=9deae2a2280e5a5a7a6057d51bc8e7ed&chksm=83e8ce46b49f47509c5539b3b6d2fc65a790128ea32d1c2f9c5bdf25e4cc650b41eb91e132b3&scene=21#wechat_redirect)”，“[漫谈NVMe、NoF和RDMA技术](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736673&idx=1&sn=04a5d6c40fba3e5560e42fee70ddd6d4&chksm=83e8ce40b49f475651950723afa959724166efc127c031eb957bdb67b5bcaf0ca7d80309c9f1&scene=21#wechat_redirect)”，“[NVMe over Fabric网络技术介绍](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736657&idx=1&sn=95969d2a1f04bc94b831904a80883a07&chksm=83e8ce70b49f47668a7422faff962702b4034dd0c1eedb62848ec96790b9b9b2c11d2bd7f469&scene=21#wechat_redirect)”，“[基于RDMA/NVMe低时延存储系统设计](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650736294&idx=1&sn=ebfad80545aa1639917f36432ae04e54&chksm=83e8c0c7b49f49d121a37a3809b5c3c7d2589cd41b78881436e5d2e17d8881bc51614cf001b3&scene=21#wechat_redirect)”，“[NVMe over Fabric存储网络技术分析](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650731145&idx=1&sn=7fca88996e9515f46124ea1ea8eda373&chksm=83e934e8b49ebdfece0b2082bd98ac679266662f4aa127774dad152ef0ad8615d548749f4a6d&scene=21#wechat_redirect)”，“[收藏：NVMe协议基础原理知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730556&idx=2&sn=8c3d9ac6f15c0e3d28aaeae37f4d42c1&chksm=83e9365db49ebf4b637c2c1edd30e33c36c9be3b01d67a2a07a64a2198c3c556f60ef29d9500&scene=21#wechat_redirect)”，“[NVMe技术基础知识](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650730197&idx=1&sn=a32b39df0b33994743b0b9bf3a7f25bc&chksm=83e928b4b49ea1a2d0662838452ac96307337fe7f0557e23dceef30898740d32cba0eb97551c&scene=21#wechat_redirect)”，“[深入剖析NVMe Over Fabrics](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650729655&idx=2&sn=5d0c52c98424d3a015b6e9f904e23d82&chksm=83e92ad6b49ea3c0fd1118a635bcc1dab8811d51e8ecf880da0659d3905e66c658ec6494d9a4&scene=21#wechat_redirect)”，“[NVMe over RoCEv2网络技术要求和测试规范](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650728792&idx=1&sn=19085cf434c75b72d7ac2c00b9b41ed2&chksm=83e92f39b49ea62f8bae586197dcda6bc959b1e3b108493197d8e7268f1f0334bbfe87d09d75&scene=21#wechat_redirect)”等等。


**免责申明：**本号聚焦相关技术分享，内容观点不代表本号立场，**可追溯内容均注明来源**，发布文章若存在版权等问题，请留言联系删除，谢谢。
