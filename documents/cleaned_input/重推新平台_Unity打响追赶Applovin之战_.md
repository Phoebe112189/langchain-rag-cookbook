---
eid: 114dee3c1ce95ec5050a6a6b209d7774a8960294
research_type: T3
priority: 7
is_stale: true
strategic_alert: false
topic_tags: ["us_macro", "strategy", "ai_supplychain"]
---
重推新平台，Unity打响追赶Applovin之战？


本季度已经落后太久的unity迫不及待的发布上线了新的广告推荐系统vector，Vector 1.0全量替换 Unity Ads 旧模型，实时自学习 + 联邦分片，iOS/Android 均验证 ≥15 % ROAS 提升。


从季报来看，略微超预期，电话会议里面围绕vector1平台的内容最多，公司声称部分广告客户回流：Vector 性能提升已促使现有广告主追加预算；UA 客户无固定预算，上调速度取决于 ROAS 水平。

### 我摘取部分会议纪要对于公司AI广告平台的一些原文表述：

> “We’re not just an ad network. We’re a platform provider… we have a first-party relationship with all of our customers… that provides some fundamental advantages… we’re at the starting gate, we’re just beginning to run, and it’s all in front of us.”

> “Our self-learning models adapt in real time, helping customers navigate an increasingly competitive mobile marketplace.”

> “We don’t hesitate to move resources to our best-performing products, short-term revenue impacts notwithstanding.”

**公司认为当前最重要的战略 = “数据闭环 + 全栈触点”**

**管理层认为，unity掌握闭环数据优势，引擎 / Runtime 日活 >25 亿设备 → 一方事件级数据 → 训练 Vector 与后续 GenAI 模型。开发-运营-变现全链路，让模型既能生成内容，又能实时验证效果并回灌。**

**还有深厚的全栈触点护城河，90%+ 移动 3D 项目使用 Unity；同一 SDK 内即可调用 AI 生成、云服务、广告投放。对手（MAX、AdMob、Unreal）多为“单段”解决方案，难以复刻跨生命周期的用户视图。**

**公司表示将加快迭代速度，通过“Production Testing”+日级模型更新，实现****快发布-快实验-快验证**的循环；Vector 上线 6 周即完成全量迁移、ROI 立见。

听起来似乎很不错，本次平台升级有没有补齐unity的链路短板，能不能与applovin抗衡了？

### 1\. 业绩-驱动验证：Vector vs. AXON

###

指标

**Unity Vector**

**AppLovin AXON 2.0**

**上线状态**

2025 Q1 全量迁移（iOS+Android）提前数周完成

已运行两年，2023 Q4 升级为 2.0；2025 Q1 所有广告流量已迁移

**初期 ROAS/规模数据**

_+15-20 %_

 installs & IAP value vs. 旧模型（iOS），Android 曲线同步

87 % YoY app-installs增长，广告收入 +70 % YoY；AXON 2.0 被指“难以被复制”

**单日竞价延迟**

低于 70 ms（官方披露）

50 ms（MAX/AXON 路径）

**客户反馈**

大型 F2P 发行商已开始追加预算；ROAS 门槛型预算无上限

MAX 客户反馈 Day-0 ROAS 提升 50-60 % 案例

**结论：Vector 首波效果已达到“可比级别”的 ROAS 提升，证明 Unity 已跨过_技术可行_门槛，但 AXON 凭时间窗口与份额仍领先一个周期。Vector 2025-H2 的扩量速度**将决定能否真正“对抗”AXON。

* * *

### 2\. 广告链路打通度对比

价值链环节

**Unity**

 (Vector 体系)

**AppLovin**

 (AXON+MAX)

**SDK/流量接入**

Unity Ads SDK；LevelPlay (ironSource) mediation；引擎 Runtime 原生事件

MAX mediation SDK（业内覆盖率最高）

**一方数据**

引擎/Runtime 手游事件（设备级）

自有 MAX 流量 + Axon Pixel (web/e-commerce)

**DSP/ Bidder**

Vector 自学习模型（实时再训练）依赖第三方DSP

AppDiscovery DSP + AXON 2.0 AI Model

**Auction/ Mediation**

LevelPlay（瀑布+竞价）仍在整合；外部网络≈20 个

MAX 全竞价 + 均衡 eCPM 底价

**计费&归因**

Unity Analytics + 与 SKAN/Adjust 集成

内建 SKAN + Axon Pixel；可拉通 Shopify/网站

**创意生成**

Creative Labs (Beta) + Gen-Art Pipeline

SparkLabs + A/B 动态创意

**收入模型**

CPM 抽成 + 部分 IAP ROAS 分成（试点）

CPM 抽成（MAX）、CPI/CPA 混合

Unity：**生成->竞价->归因**三个环节尚在加紧串联，**LevelPlay** 与 **Vector** 数据总线仍在合并期，并且继续确实DSP环节。

AppLovin：**MAX + AXON + Pixel** 形成闭环已在线两年，因此现阶段链路完备度更高。

Unity Vector 已显示出“技术可行+ROI 兑现”**的早期拐点特征，但是否足以“平视”甚至挑战 AppLovin AXON，需要**份额曲线**与**链路贯通度**在未来两个季度进一步验证。在纯移动 UA 场景，AXON-MAX 仍占“规模与深度”高地；而 Unity 的差异化机会，在于**首方引擎数据**和**多平台/XR 延伸，两者代表不同的增长曲线与风险敞口——投资与业务策略应据此做差异化押注与对冲。

与applovin深度对比，unity还欠缺什么？从广告全链路来看，unity依然有缺失的部分，applovin继续保持闭环优势。

我们先来看看，AppLovin 的纵向整合路径——四大环节怎样形成闭环？


### 为什么，这一整合链路效果显著？

**① 数据稀缺性：ATT/隐私时代，用户级 ID 枯竭；MAX 掌握** **广告位实时上下文**，Adjust 补足 **安装后 LTV**，AXON 获得全市场最完整的 in-app 行为-收益对照表。

**② 算法—流量同域：DSP 出价、Mediation 排序、Ad-Network 返回三段都在 AppLovin 自家服务器完成 → 延迟、丢包、竞价信息不对称最小化，强化学习可日级更新。**

**③ 经济模型**

**广告主端**：提高 ROAS → 自然追加预算

**开发者端**：eCPM 提升 → 更多流量接入 MAX

形成“流量→数据→模型→更高 eCPM/ROAS→更大预算/库存”自增强飞轮。

**④进入壁垒**

新进入者要同时拿到 DSP 钱包 + 百亿级拍卖流量 + 归因后链，成本极高。iOS ATT 后，“只靠 DSP 或只靠 Mediation” 已难追平闭环优势。

AppLovin 的纵向整合不是简单的“多业务并列”，而是把 DSP（买方）＋MAX（卖方）＋Adjust（归因）＋游戏场景实验田 串成一个 AI 强化学习闭环，使得任何流量/预算变化都能在“秒级”传回算法并持续放大收益，这正是它能在同业中遥遥领先的根本。

unity与 AppLovin/AXON 的“链路打通”对比


*   AppLovin 已经形成了完美数据与业务闭环（AXON DSP ↔ MAX Mediation ↔ App），回传链路涵盖完整 post-install & revenue。

*   作为对比，Unity 当前“分裂”链路（Vector/Unity DSP ↔ LevelPlay Mediation ↔ App），反馈主要依赖 SKAN/Adjust，尚未做到买方-卖方统一数据闭环。


**左侧蓝色：AppLovin 闭环 —— Advertiser Budget → AXON DSP → MAX Mediation → App，再经 Adjust 回流形成完整 ROI 循环。**

**右侧橙色：Unity 当前链路 —— Advertiser 仍通过外部 DSP（虚线）→ Vector Bidder → LevelPlay Mediation → App，回传仅靠 SKAN/Adjust，买方钱包与竞价决策尚未纳入同一系统。**

_所以，_链路通畅度直接带来了AppLovin 效果的显著领先__


_AppLovin 把 买方钱包 + 卖方流量 + 归因结果 锁进一家服务器，同一套 RL 引擎日级循环；Unity 目前仍在“两处收钱，三处回数”，数据迟滞 + 权限碎片化让算法很难跑出 AXON 级别的 ROI 曲线。_


### 那么，对于Unity来说，应该如何“追赶曲线”？

*   **原生 Buying Console——把广告主预算留在自家钱包。**

*   **LevelPlay × Vector 单 SDK 合并——减少拍卖碎片；统一日志。**

*   **QoS 内循环——将 install / purchase 事件直接写回服务端 (<15 min)。**

*   **引擎 Runtime 特征注入——利用 Unity 独有帧率、崩溃、ARPU 实时信号训练 Vector，形成差异化因子。**


若几步全部落地，Unity 才可能在 18-24 个月把 ROAS-gap 收敛至个位数——否则 AXON 的闭环壁垒仍将持续扩大。

所以，问题的关键回到了，Unity 广告业务能否迎头赶上？
-----------------------------

我认为，unity还有必经的三道关
-----------------

关口

当前进度

成功标志

挑战

**DSP 能力补位**

Vector 仅覆盖 Unity Ads 流量，缺少横跨所有渠道的买方平台

打通 ironSource DSP 或自研/收购效果型 DSP

与广告主直接议价、预算控制权不足

**LevelPlay × Vector 单栈化**

技术合并进行中（H1-25 仍两套竞价）

统一 SDK + 单一竞价拍卖

流量重叠 & 内部份额消耗

**全闭环归因**

已对接 Adjust/SKAN，Cross-network Dashboard β

可视化 LTV-ROAS 即时回传 → Vector 学习

第三方 MMP 回传延时、数据权属

###

### 这个地方大家可能会有疑问，unity并购的ironSource不是有自己的DSP平台吗？为什么说unity缺少DSP环节？

### ironSource ≠ “完整 DSP”——为何 Unity 仍缺买方中枢？

### 误解一：“ironSource 已是 DSP，Unity 等于自带买方平台。”

### ironSource 旗下确有 Aura UA 和 Luna 等面向广告主的解决方案，但核心业务长期是 LevelPlay Mediation（聚合／SSP 性质） 与 Tapjoy 供给网络。• “ironSource DSP” 当年更多指 社交展示与再营销 小规模工具，历年财报内贡献极小，2023 收购后已被弱化为 UA Service 模块。

### 所以，现状瓶颈也很明显：

### 1. 出价/预算控制权：Unity-Ads/ironSource 仍以“网络”身份接单，绝大多数广告主实际通过 AppLovin / Moloco / Liftoff 等效果-DSP 下单。

### 2. 买方数据：投放预算、KPI、LTV 目标等关键买方数据不在 Unity 侧沉淀，Vector 只能用“流量端”信号训练。

###

误解二：“有 Mediation 就等于 DSP+SSP 双栈。”

### Mediation = 供给统一竞价路由器，仍站在 流量主 立场；DSP 则是 广告主 出价代理，两者角色相反。unity LevelPlay 只连通 SSP/Ad-Networks，把 eCPM 回传给开发者，并不持有广告主钱包。

###

误解三：“ironSource Aura 能提供用户获取”

### Aura 依托 OEM 预装渠道做 on-device 发现，面向广告主收费固定 placement 费，更像直销渠道而非 RTB-DSP。规模有限（Android 手机厂商生态），与实时 RTB 大盘脱节。

### 目前 Unity 的买方能力框架是这样的：


### 缺口：广告主“钱包”仍在第三方 DSP，Unity 只能作为供给-侧收 CPM，无法像 AppLovin 那样直接掌握 全链路预算→出价→回收 数据。

### Unity 下一步要做什么才算“真正拥有 DSP”？

1.  **Budget Wallet，**创建或收购一个可托管广告主预算、实时出价的 buying console，支持 API+SaaS 自助投放。

2.  **Unified Bidder，**将 Vector 作为核心 bidder 注入到 **外部库存**（Google Open Bidding、Exchange-Bidding）而不仅是自己网络。

3.  **Cross-Channel Attribution，**与 Adjust/SKAN 打通后，把 **买方成本 & LTV 数据** 写回模型做完全监督学习。

4.  **Sales Org，**独立“Advertiser Growth”团队，直接拉预算——而不是通过第三方 UA 伙伴。


**所以，ironSource 给了 Unity 流量中台（LevelPlay）和 OEM 直投（Aura）**

*   **但买方“DSP 内核”——预算账户 + 全域竞价 + 出价治理——仍待补位。**
*   当 Unity 能像 AppLovin 一样把 **Vector Bidder** 与 **Advertiser Wallet** 合二为一，才真正形成闭环，否则就只能做“强势 SSP / Ad Network”。


### unity 能否形成 **“DSP + Mediation” 双角色**？

###

条件

Unity 具备？

备注

**1) 广告主面板 (Bid-request & Budget control)**

✕ （依赖外部 UA 伙伴）

收购/R&D 缺一

**2) 覆盖 10 B+ 日级竞价流量**

√(Unity Ads+ironSource≈9 B)

需单栈整合

**3) 全链路一方数据归因**

部分

SKAN/Adjust 可接，但安卓端仍碎片

**4) 强化学习即时生效**

√ (已初步验证)

日志延迟仍影响高阶特征

**5) 利益冲突可控**

√ (无自研游戏)

较 APP 好处，易获开发者信任

所以，硬件 (流量+引擎数据) 基础有；买方技术栈与广告主生态仍为空缺 → 难以复制完整双角色。

拐点四大确认指标


指标

Q2 需观察阈值

说明

**Vector 份额增速**

同比 +300 bp（广告收入 YoY 转正）

若 Grow 业务 Q2-Q3 YoY>0 表示置换已被抵消

**ROAS 优势持平/扩大**

提升幅度维持 ≥10 %

若 <5 % 易被 MAX 抢回预算

**eCPM 提升 vs. MAX**

Unity CPM 列表价追平 APP

CPM 跟踪可用 App Annie / SensorTower

**Mediation 整合完毕**

VPN DAU 调研显示 LevelPlay + Vector 双 SDK 读取

技术栈完成打通→客户阻力最小

* * *

###

**Unity 拐点条件**

*   **份额加速：外部监测若 Q3 Unity Ads 安装份额>10 %（+3 ppt）→ 拐点确认。**

*   **全链整合：LevelPlay + Vector 单 SDK 流程上线，减少“数据孤岛”。**

*   **ROAS 优势维持：至少一个完整 iOS/Android 带宽周期 (>2-3 月) ROAS 保持双位数优势。**


**竞争格局前瞻**

**所以，AppLovin 优势继续放大：AXON 3.0 预计 2026 量产，叠加 Pixel（Web 电商）多域数据。

**Unity 最快节奏：2025 H2 聚合合并完成、Vector 日活规模翻倍；2026 年方可能实现 ROAS 对标。**

**\=> Unity 至少落后 18-24 个月。**

**

**短期 (6-12 月)：AXON 2.0 仍凭规模与 MAX 覆盖力领先；Unity 差距在“上下游数据打通”环节。**

**中期 (12-24 月)：若 Unity 成功把“引擎→广告→GenAI”闭环跑通，可在增量 XR、工业场景里弯道超车；AXON 则需突破游戏外增量场景（CTV、Web）。**

写在最后
----

**AppLovin 做对的核心：通过 MAX＋DSP 打造“广告位数据闭环→强化学习→利润差价”飞轮，ATT 后反成隐私赢家。**

**Unity 仍有机会：引擎 Runtime 终端、XR/工业新流量是独有筹码；若能在 2026 前补齐 DSP + 单栈聚合并完成 Vector 规模化，有望缩窄差距，但难以完全复制闭环收益模型。**

**未来 18 个月观察点：Vector ROAS 曲线、LevelPlay 合并完成度、Unity 新 DSP 能力建设——若三项皆达标，Unity 方可进入“追赶模式”；否则差距将被 AXON 3.0 继续拉大。**

全文完。

[Unity与Applovin的冰与火之歌](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484629&idx=1&sn=1b3093ae8bb0548e7da5ecba5103cdd3&scene=21#wechat_redirect)

[万字深度解析模式差异与TTD&Applovin的冰火两重天](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247485194&idx=1&sn=5731a5704abfb5e282ae35a37a704fd7&scene=21#wechat_redirect)
