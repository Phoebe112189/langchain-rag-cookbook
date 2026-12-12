---
eid: d84a3b489d99a69f6e69504b4b74ab345e049963
research_type: T3
priority: 7
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
HBM线路图：三巨头争夺战
=============


HBM解决了传统 GDDR 遇到的“内存墙”问题，采用了存算一体的近存计算架构，不通过外部连线的方式与 GPU/CPU/Soc 连接，而是通过中间介质层紧凑快速地连接信号处理器芯片，极大的节省了数据传输所使用的时间与耗能。

而在空间占用上，HBM 采用的堆栈技术会使得在空间占用要比同比传统 GDDR 节省 94%。在应对目前云端 AI 的多用户，高吞吐，低延迟，高密度部署需求所带来的计算单位需求，I/O 数量也需要不断突破满足计算单位的需求。使用 GDDR 所适配的 PCB 技术并不能突破 I/O 数量瓶颈，而 HBM 的TSV 技术带来的存储器集成度极大提升，使得带宽不再受制于芯片引脚的互联数量，在一定程度上解决了 I/O 瓶颈，成为高算力芯片的首选。


**NVIDIA 和 AMD 依靠 HBM 持续提升 GPU 性能**

HBM 新型存储器较传统 GDDR 具有更高的带宽，更低的延迟和更好的等效比。随着 AI 对算力的高要求，高带宽内存显然是高性能 GPU 的最佳搭配，AMD 和 NVIDIA 两家尖端的 GPU都陆续配备了 HBM。


NVIDIA 已在搭载 HBM 的 GPU 型号上迭代 5 次，性能也在不断跟进以适配 AI 模型与训练的需求。在 7 年时间内，从 V100 架构时代搭载的 HBM2 已经演化到了 GB200 的 HBM3E，而内存宽带与容量则是在这几年内翻了数倍。

以同一 Hopper 架构下的 H100 SXM 和 H200 SXM为例，在其他硬件条件与接口协议相同的情况下，搭载了 HBM3E 的 H200 SXM 要比搭载了HBM3 的 H100 SXM 在带宽速率上提升了 43%，在容量上也是扩增了 76%。而对比落后了一整代，搭载了 HBM 2E 的 A100 SXM，带宽速率更是提高了 141%，所有的这一切提升都是HBM 性能迭代带来的优势。


归因于 AI 大模型的逐步迭代，GPU 迭代速度加快。核心供应商 NVIDIA 和 AMD 新品性能竞争，预计 2025 年加速 HBM 规格需求大幅转向 HBM3e，且将会有更多 12hi 的产品出现，带动单芯片搭载 HBM 的容量提升。根据 TrendForce 集邦咨询预估，2024 年的 HBM 需求位元年成长率近 200%，2025 年可望将再翻倍。


**SK 海力士持续领先，三星和美光加紧追赶**

自 2014 年首款硅穿孔 HBM 产品发布至今，HBM 技术已经发展至第五代，分别是：HBM（第一代）、HBM2（第二代）、HBM2E（第三代）、HBM3（第四代）、HBM3E（第五代），HBM代际升级主要体现在数据速率和容量密度上，HBM 芯片容量从 1GB 升级至 24GB，带宽从 128GB/s提升至 1.2TB/s，数据传输速率从 1Gbps 提高至 9.2Gbps。


从竞争格局来看，HBM 领域的主要供应商仍是存储器三大巨头 SK 海力士、三星以及美光，为应对全球 GPU 需求持续高增长的趋势。根据 Trendforce 数据，预计 2024 年 SK 海力士在 HBM 市场中的市占率预计为 47-49%，三星电子的市占率为 47-49%、美光的市占率为 3-5%。


**1）HBM3 及以前产品，海力士稳居行业龙头，三星和美光跨越式追赶**

SK 海力士在 2022 年率先三星推出了 HBM3，并与 NVIDIA 实行了强绑定，在 2022-2023 年NVIDIA 的主攻 H100 的存储器解决方案为 SK 海力士的 HBM3，导致 SK 海力士目前于 HBM3的占比愈 9 成。在 23 年下半年，SK 海力士向 NVIDIA 送去了 8Hi 24GB HBM3E 以供验证。


三星推出了首代 HBM 产品HBM2。并在 2019 年量产 HBM2E，但在 HBM3 的赛道上，因在 2019 年错判低估 HBM 市场成长率，解散了 HBM 小组，导致在研发力度上三星落后于海力士，在 2023 年下半年才进行了 HBM3 的量产计划，直到 2024 年才陆续通过 AMD MI300系列验证，因此有望 2024Q1 后才能逐渐放量 HBM3 产品。而在 HBM3E 上，三星仍不敌海力士，在 2023 年下半年送去的 12Hi 36GB HBM3E，仍未等到 NVIDIA 的技术验证通过，推测可能是 TC-NCF 技术 HBM 良率同比 SK 海力士较低所致。这一技术代差在 HBM3 就得以体现，SK 海力士的良率在 60-70%左右，而三星只在 10-20%左右。

由于美光在前期因为技术误判在 HMC 技术上投入过多资金，直到 2018 年才从 HMC 转向 HBM方向。因此，不想错过末班车的美光跳过了 HBM2，直接于 2020 年进行了 HBM2E 的量产，以后起之秀的身份进入了市场，随即加速迈过 HBM3 直接在 2023 年进行了 HBM3E 的研发，并在 2024 年 2 月份宣布开始量产 HBM3E，并应用在 SK 海力士的长期合作厂商 NVIDIA 的H200 芯片上，将在今年第二季度为 NVIDIA 供应 HBM3E 8Hi 24GB 的芯片，而 HBM3E 12Hi 36GB则已经在样本阶段了，这两种型号的带宽将超过 1.2TB/s。


**2）三家争相送样 HBM3E**

为了更妥善且健全的供应链管理，NVIDIA 也规划加入更多的 HBM供应商，其中三星（Samsung）的 HBM3（24GB）已于 23 年 12 月在 NVIDIA 完成验证。而HBM3e 进度依据时间轴排列如下表所示，美光（Micron）已于 23 年 7 月底提供 8hi（24GB）NVIDIA 样品、SK 海力士（SK hynix）已于 23 年 8 月中提供 8hi（24GB）样品、三星则于23 年 10 月初提供 8hi（24GB）样品。


**3）在角逐 HBM3E 的同时，三大存储原厂已经开始排布下一代存储产品 HBM4**

目前，SK 海力士已宣布研发 HBM4，并与台积电就 HBM4 研发和下一代封装技术合作签署谅解备忘录，计划从 2026 年开始批量生产 HBM 第六代产品——HBM4。SK 海力士有望采用台积电的先进逻辑工艺来提高 HBM4 的性能，针对搭载于 HBM 封装内最底层的基础裸片进行优化。台积电此前也表示，将采用 N5 和 N12FFC+工艺制造基础裸片，为 HBM4 提供更强的性能和能源效率。

在 HBM4 研发上，三星和美光也加紧追赶。尽管 SK 海力士目前稳居 HBM 市场龙头，但三星正加速追赶 SK 海力士。


**预计 2024 年 HBM 产值将翻 4 倍，达到 169 亿美元**

由于 HBM 售价高昂、获利高，进而导致较大资本开支，市场一般从产值和产能两个角度关注 HBM 的成长空间。根据集邦咨询数据，截至 2023 年底，行业内整体 DRAM 产业规划生产HBM TSV 的产能约为 250K/m，占总 DRAM 产能（约 1,800K/m）约 14%，供给位元年成长约260%。这主要归因于：

1）HBM 较常规 DRAM 面积较大、产线良率低。以 HBM 及 DDR5 生产差异来看，其 Die Size较 DDR5 同制程与同容量（例如 24Gb 对比 24Gb）尺寸大 35-45%；良率（包含 TSV 封装良率）则比起 DDR5 低约 20-30%。

2）HBM 生产周期更长，锁单较早，三大原厂加大产能规划。HBM 生产周期较 DDR5 更长，从投片到产出与封装完成需要两个季度以上，生产周期（包含 TSV）较 DDR5 多 1.5-2 个月不等上。

集邦咨询数据显示，2023 年 HBM 产值占 DRAM 整体产业约 8.4%，市场规模约 43.56 亿美元；预估至 2024 年底将达 169.14 亿美元，占 DRAM 整体产值约 20.1%。

**相关阅读：**

*   [算力竞赛，开启AI芯片、光模块和光芯片需求](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515342&idx=1&sn=3574e8d9413cddd10b734c7dceaae241&chksm=faa244c4cdd5cdd2e5087ff7414554c3e13f5081bacf095ec9708950eddab0f4eb4b93058526&scene=21#wechat_redirect)

*   [AI算力租赁行业深度研究（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247515103&idx=2&sn=80b0ec94ee0ef23b2b88c2b001c97fbb&chksm=faa243d5cdd5cac3667c4cc5cfa0d66dd44ce8c3915360691620f4cf3ef447bfaa9ba87ef4e2&scene=21#wechat_redirect)

*   [大模型算力：AI服务器行业（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514433&idx=1&sn=59c8e986d1d365ca8a35523fd5d861f9&chksm=faa2414bcdd5c85d5617d0a95ccf043ff41e5693fc87374092adff807f4299049f12fcb51706&scene=21#wechat_redirect)

*   [计算设备算力报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514099&idx=1&sn=183e51944ecae12bd5d817faf62b963b&chksm=faa24ff9cdd5c6ef533f416a9ccc59fada36b3cbdf98d23f234d5c3a87eae0f1ef7812b9a204&scene=21#wechat_redirect)

*   [UCIe封装与异构算力集成](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247514055&idx=1&sn=62e6db55259bad9d1589e87cee3de47e&chksm=faa24fcdcdd5c6db1a2df496fa1f70a6a45de51ebb6ba909974d07c21c0e372a848e212aca2e&scene=21#wechat_redirect)

*   [算力技术未来发展路径概述（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513900&idx=1&sn=587cad1b0cdc562720ff27aee302c7f8&chksm=faa24f26cdd5c630a1a01cf9e39efcf3e77e3cc9e35ffb8b6bc44a9032561d0099dc5135fd5c&scene=21#wechat_redirect)

*   [AI算力研究框架：时势造英雄，谋定而后动（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513616&idx=1&sn=d461a47d0c89267e60019facaad7f6b6&chksm=faa24e1acdd5c70c427aa93bf587707b84d08c05357157a93d11f18d9d43bfb82356afeb787e&scene=21#wechat_redirect)

*   [算力网络：在网计算（NACA）技术](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247513467&idx=1&sn=592240970ec981bf59bfe3be985bace3&chksm=faa24d71cdd5c467a16e580aac0af20da98eaca6a3459f8b4c2b02d67bcd4bfdf892d9245793&scene=21#wechat_redirect)

*   [一文理解“高广深”先进算力网络](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512441&idx=1&sn=0ddebd208b46cf1250768e4f52541efc&chksm=faa24973cdd5c065aff5051e89d6768284a86c5d729be65ae6ac15e1422a4aa23de5e3b6a280&scene=21#wechat_redirect)

*   [联邦学习算力加速方案（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512385&idx=1&sn=8263f19cb0f4e328a115ba63a8bae0cc&chksm=faa2494bcdd5c05db42597e719bf06735ae22313ef27b07585ecaeaf2e46440621c9a5674d68&scene=21#wechat_redirect)

*   [中国AI服务器算力市场规模及空间测算（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247512125&idx=1&sn=1482ec536081d2eda99ca7eae16407a7&chksm=faa24837cdd5c121059e6a4391d95a2f75f29ce9c37887f26a0b3f68d88d1b62412a09bede79&scene=21#wechat_redirect)

*   [多样性算力：新一代超异构计算架构](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511731&idx=1&sn=40fee5f1c9db10a9011ada8e66601ac0&chksm=faa256b9cdd5dfaf6dc39114bcd77722b55f5edd9f42ae01514e9cb5f6b633d6b59c6dc5a182&scene=21#wechat_redirect)

*   [大模型AI算力剧增，谁来扛国产GPU大旗？](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247511141&idx=1&sn=e5351c4da119b22bfae4f71684fe6006&chksm=faa2546fcdd5dd7964b2c7b29651561e98eed90c457690087c61cfdfebade5c5ff3d1bafb526&scene=21#wechat_redirect)

*   [超级芯片GH200发布，AI算力是H100两倍](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510974&idx=1&sn=f222d48341ff892c7f5bafc87891e81c&chksm=faa253b4cdd5daa23d8f4dc915e5e7624f89cb9b260bf5d8fb7e837b8c1bd054de2a4a638df6&scene=21#wechat_redirect)

*   [中国绿色算力发展研究报告（2023年）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510688&idx=1&sn=f056b5e9c75d27aa7964dad2d69eef21&chksm=faa252aacdd5dbbca8728af434633c6660f16e19f59e776d48df5f4e98273bab0f4e8181a3b1&scene=21#wechat_redirect)

*   [详解：算力网络基础知识（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510656&idx=1&sn=05402646b35951c7dff469bdde8037f4&chksm=faa2528acdd5db9c5c74624fd10fd677ffa5f361958cf7bfac71cc45597e1de9ecb51913e1ac&scene=21#wechat_redirect)

*   [AIGC算力全景与趋势报告（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247510478&idx=1&sn=ae7557980eef690d4fb361f5ca6e3621&chksm=faa251c4cdd5d8d2aab04329842968689164a07ff4cad851b5413db50b09bef50489043a4c99&scene=21#wechat_redirect)

*   [AI科普报告（2023）：算法、算力、数据和应用](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509528&idx=1&sn=ae3b97916008886e923dcf2d18dbd114&chksm=faa25e12cdd5d704839b2e6c6f23d5bcc35e062b603da04568e6525fe4457b2f52031d3fd359&scene=21#wechat_redirect)

*   [国内外AI芯片、算力综合对比](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509458&idx=1&sn=48a7c63eda411253f0f0682a8d6a0b6f&chksm=faa25dd8cdd5d4ceaa1a068e2cc74549f6fbb9c44ab99e40c58d5292ff63545719af497e3914&scene=21#wechat_redirect)

*   [华为算力编年史（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509448&idx=1&sn=fda4e35dea46150f4a8257718e390c1a&chksm=faa25dc2cdd5d4d430a557b5f46fe2b95dd175354ab640998959d8dea37922403f59fdbdf828&scene=21#wechat_redirect)

*   [AI算力研究框架（2023）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247509385&idx=1&sn=22ed54b57074757a11538bbe112dc29e&chksm=faa25d83cdd5d495464596116ab37230a5aa1c8d387577037b4254d38e3cce31eb305d2bbc8b&scene=21#wechat_redirect)

*   [大模型训练，英伟达Turing、Ampere和Hopper算力分析](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508159&idx=1&sn=22d1f54197c3f7239a75a514d5f2d6a7&chksm=faa258b5cdd5d1a342ec69a1f7a651241b7bd0ccd7e177bc2e30ef988ec38d2cdc479edb93be&scene=21#wechat_redirect)

*   [AI大语言模型原理、演进及算力测算](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247508158&idx=1&sn=560b50436efd9a197b0ff7ce78c64b8f&chksm=faa258b4cdd5d1a2b48bdd5044446f5b599ad1ac0fed6240d3d213b4ca0555db676210a4515d&scene=21#wechat_redirect)

*   [大算力模型，HBM、Chiplet和CPO等技术打破技术瓶颈](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507557&idx=1&sn=b4b69bea6ab5b1379484e0416b682f21&chksm=faa2266fcdd5af79d60e95fc699ad1728fd975d2c39f1318bc78e6a823e972fc76d9522d8c62&scene=21#wechat_redirect)

*   [走进芯时代：AI算力GPU行业深度报告](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247507158&idx=1&sn=9f4a370567cb973c021ccc56d61e1406&chksm=faa224dccdd5adca29edbe3ee98e3544db7a827685f9ffc0c5000a6e0e4bcc7291a27e547d0e&scene=21#wechat_redirect)


更新提醒：“[**存储系统基础知识全解（终极版）**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650743814&idx=1&sn=8a38067f2b13ad7ffcd0a124964ab67f&chksm=83e8e267b49f6b71d6cbb693083133199fce398a5689f58011fbe023ea878279ae4f8a0a1b00&scene=21#wechat_redirect)”和“[**服务器基础知识全解(终极版)**](https://mp.weixin.qq.com/s?__biz=MzAxNzU3NjcxOA==&mid=2650740144&idx=1&sn=8ab61c5124467332fed5f808ab18850c&chksm=83e8d3d1b49f5ac70927726b4c2e0f63a16204ec74ba056669b2425e02fea83793ffd10ca6d8&scene=21#wechat_redirect)”已经更新发布，还没有获取的读者，请在点击“原文链接”在微店留言获取（PDF阅读版本）。


**转载申明：转载**本号文章请**注明作者**和**来源**，本号发布文章若存在版权等问题，请留言联系处理，谢谢。
