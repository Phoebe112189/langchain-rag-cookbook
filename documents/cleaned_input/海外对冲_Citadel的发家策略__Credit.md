---
eid: bc9412981ca5
is_stale: false
matched_chains:
- core:英伟达
- M7:英伟达
priority: 8
research_type: T3
source_account: 海外对冲
strategic_alert: false
triage_date: '2026-02-01 19:48:34'
---

![cover_image](https://mmbiz.qpic.cn/sz_mmbiz_jpg/uELNJttk9dXHlZjLTWia9tcFcjmjIibRI8YFFHdibwu4AibicHF8BaCvYY7EkJsA8nRdEy86dFSFrdGJc51EQPXOUicA/0?wx_fmt=jpeg)

Citadel的发家策略: Credit
====================

原创 赤兔一哥 赤兔一哥 [海外对冲](javascript:void\(0\);)

在小说阅读器中沉浸阅读

分几篇来看看Citadel的multi-stra到底有哪些策略，并且30年来经历了哪些演变。按照策略成立的时间从古到今写。

**第一部分：债（Credit & Convertibles)，1990**

首先，城堡起家的策略不是股票多空也不是量化也不是这几年他赚疯了的commodity。Ken Griffin最早的策略是可转债套利, 这个策略起家时间1990，也就是Citadel创立的时间。所谓可转债套利，就是发现可转债定价错误，本着mean reversion的心愿做多低估的转债，做空高估的股价(同一个公司的）。为什么可以这么做，因为可转债定价的锚在底层股票的估值上。这个原理和Bond RV做多国债现货, short futures类似，总体应该归在Event-Driven和Relative-Value (RV) 一类的策略里，这些策略的特点是和股市beta不相关，承担的是单个事件的独立、一次性风险（idiosyncratic risk）, 不是赚的“_长期持有好公司的一部分”_ 那种钱。CB套利，加上并购套利（也叫risk arbitrage）可以说是08前那一代对冲基金的压箱底赚钱工具。

我找到一份20年前(2002)的FOF的持仓报告，美国allocator对当时的Citadel有如下描述：

_Manager Biography：Kenneth C. Griffin Mr. Griffin is the president of Citadel Investment Group L.L.C. Since 1987, he has been responsible for managing various partnerships and managed accounts utilizing relative value and event-driven investment and trading strategies. In 1990, Mr. Griffin founded Citadel Investment Group, Inc., the predecessor to Citadel Investment Croup L.L.C. Prior to his work in investments, Mr. Griffin provided programming and consulting services to clients such as IBM, and co-founded Dirkovery Software Inc., the nationwide distributor of software to the educational community. Mr. Griffin graduated with honors from Harvard College, with a BA in economics._

这时是在他的旗舰Kensington Global Stratigies（1995年成立）发行6年后，当时的6年历史年化26%（指数MSCI World同期年化2.7%），vol只有5%，Max drawdown -2%，看这些数字你就知道这是计算机辅助的交易策略。投资者买这么个产品付2/20还是合理的，对冲基金配置还是有价值的。在当时的allocator眼中，格里芬是个有编程技巧的前IT人员，还卖过教育软件。Ken的成长故事见下面一篇文章：

[Citadel的历史业绩研究](https://mp.weixin.qq.com/s?__biz=Mzg4NDU4MjU0MQ==&mid=2247484049&idx=1&sn=79177b71f092742eb09fd7979e594611&chksm=cfb4b373f8c33a65bec92b5023873d4f67e7eed9a948c220147d17b142590110996597cb1588&scene=21#wechat_redirect)  

再看看这个FOF对当时Citadel策略的定位：

_Management Philosophy: The principal activity of the fund is in relative value trading strategies that involve the identification of assets not efficiently priced by the market in relation to the price of other, similar assets. The investment focus is in U.S. and Japanese convertible bonds, global merger arbitrage and U.S. equities pairs trading. The Trading Manager uses mathematical and statistical techniques, generally computer-aided, in an attempt to identify sets of long and short positions where relative inefficiencies appear to exist. Within the general relative value framework of the strategy, investments are made in a wide range of securities, including equities, convertible securities, warrants, options, corporate bonds, government bonds, financial futures, swaps and other instruments. The Manager may also from time to time invest in distressed securities. 可以简单称为“量化做债的”_

FOF给Citadel的投资策略标签很鲜明：就是利用计算机辅助做套利的交易员，大分类是相对价值，其核心子策略是美国的日本的CB套利，全球并购套利，和美国股票的配对多空交易。这些策略和另外一个历史悠久的多策略巨头HBK一模一样，这两家都在GFC之前就已经达到了100亿美金规模。从Griffin起家的策略，就可以看出他一直以来的投资理念，那就是市场中性。他既没有（也不信）长期持有时间的朋友，也没有赌利率方向的传统宏观。不过中性策略在08年也会崩塌。Citadel在08年回撤55%，09年虽然反弹62%实际又经历了好几年才爬出坑，AUM方面5年没动。

套利策略的遭遇严重回撤也很好理解，就是mean reversion的过程拉长了，跨年了。既然是可交易的证券（可转债，并购套利里的股票，etc.）就一定会经历市场melt down的痛苦，不过相比long only股票基金，这些套利的头寸逐渐收窄（获利）是相对确定的。举另外一个纯Merger Arb基金的例子，位于母校Evanston的Pentwater, 08年-37.3%，09年98.97%。Merger Arb最大的特点是hard catalyst, 就是白纸黑字的并购协议，在美国那个环境里95%的情况下必须执行，闹上法庭法官也不可能随便阻止一个交易, 因为白纸黑字是资本主义的命根子。所以这些并购套利交易并不太上hedge, 也就没有来自逼空的威胁了。在Event Driven里，CB套利只能算是soft catalyst, 因为CB和股票之间的隐含股价应该一致，这只是个愿望，没有合同规定。

回头说Citadel的回撤。GFC期间，雷曼倒闭那一个月Citadel就down 20%。损失来自几重原因，首先是本着一贯的抄底捡漏哲学（2002年抄底安然，2006年抄底Amaranth），城堡在1月就开始抄底贝尔斯登的资产，但显然是抄早了。另外，作为一个“玩债券”的，城堡可算了倒了血霉了。全世界投资者正在卖掉一切换现金，啥最容易卖掉？债券。Citadel的损失里1/4来自抄了底等着回归的CB，结果这些CB不但不均值回归还继续跌。第三重意外来自股票。为了防止银行股踩踏，9月17日网传SEC临时出台了不许做空的政策。Griffin差点没给当时的SEC主席Chris Cox跪下，因为他的每一个CB长仓都配了一个股票空头作为对冲。禁止做空意味着这些空头要暴涨，他的空头将全部挤爆。本来挺过几天就行了，但是在华尔街整体呈自由落体状的9月，他的counter-party迅速收紧头寸，意味着每一点mark to market的下跌，都将引发追加保证金，没钱追加就是持仓被银行甩卖，继而更大规模抛售，他基金的其他仓位也多米诺骨牌式下跌。

市场崩溃的时候，一个交易在理论上设计得再精妙也没用：皮之不存，毛将焉附。只有分散才是王道，如果一心想着优化，那一定埋下某个不知道在藏在哪里的大雷。我忍不住想起很多家办朋友僵在equity应该投指数还是ETF还是基金还是个股这类形而上的问题上无法自拔，类似的问题还有:应该择时还是应该持有，应该配置还是应该押注，等等。每日在脑子里左右互搏，生怕选错了就失去全世界，仿佛选了A就无法选BCD。其实这种思路就是想寻找最优解，而看不到市场的不确定性。这种问题类似刚生下来就要决策自己一辈子该吃面条还是米饭，其实都吃就可以，都是碳水。如果去年赚120亿美金，搞了30年投资还在世的Ken Griffin都搞多策略，那你一介投资小白既投指数又买基金还持有英伟达又能咋滴呢？不丢人。

实际上，分散也是格里芬在GFC之后的15年里坚持在执行的。另外，08之后Citadel全面改变了风控，所有的交易都考虑到factor exposure，就是size, momentum, value, growth, reversal, beta这类非基本面，但是在交易里有明显影响的风格因子。如果你从基本面出发选了20对最佳的套利交易，你可不能一股脑全下单。不看risk analytics的组合管理还处在西部世界蛮荒时代。你得看看这20对交易的各种因子的z-score, 有没有暴露过多的因子比如20对SaaS公司，等等。

现在古老的CB套利在城堡的Credit策略大类下面，也就是全部涉及credit(default risk)的子策略。其他子策略还有公司债基本面多空（根据基本面判断公司债是高估还是低估，交易或者持有到期获利），债券ETF/债券指数相对收益, 资本结构套利（同一个公司发行的证券中寻找定价错误，比如long他的subordinate bond, short他的senior bond, 或者long stock，short 他的CDS，等等），以及equity volatility strategy (股市出现高波动时赚钱，通过指数的期货和期权以及VIX实现，具有positive convexity)。

这个策略组的投资团队现在是整个公司里人最少的，只有55个人，估计不超过10个PM。尽管这是Citadel梦开始的地方，但是策略容量显然支撑不了公司的长期发展。大多数multi-stra平台的credit团队都不大，比如200亿规模的BAM只有2个credit PM。上边提到的，也是CB 套利起家的HBK(95亿规模)现在的纯CB套利基金只有1亿美元。平台的模式需要大量使用杠杆，这决定了其上面大部分策略都必须是相对收益或者中性，否者带着敞口一旦波动起来会被margin call，这就对底层证券的流动性提出了很高的要求。显然credit不是这类资产。做得好的平台是杠杆率、收益和波动之间的平衡稳态，这就更需要各个策略之间分散、相关性低，也靠各条业务线有defy gravity的大trader。说到底，multi-manager不可能是一篮子八仙过海的A股管理人，那是往一个方向加强，不是分散。

先写这么多吧。

Source：CNN，Alternative Capital Enhancement