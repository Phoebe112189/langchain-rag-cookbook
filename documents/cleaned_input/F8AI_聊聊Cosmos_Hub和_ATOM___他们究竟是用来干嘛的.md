---
eid: fc38315e2d73
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FKH59yumlTFodicWchysnDFTH0Eicgmia9MEjagnvngd9CVjhACfIdnUibQ/0?wx_fmt=jpeg)

聊聊Cosmos Hub和$ATOM — 他们究竟是用来干嘛的
===============================

[F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FBO0gGBS51vbsD2QG9IXWRp2UwjouicLomJymy1LibqcpAd8WPR8AzFHw/640?wx_fmt=jpeg&from=appmsg)

我们正在见证Cosmos生态的蓬勃发展，Terra，Osmosis，Juno等等应用链吸引几十亿，上百亿的资金。

Cosmos hub是这个生态的第一个区块链，截止3月27日，TVL是$357,933 （对，就是这么少），没有应用建立在这条链上。曾经的唯一应用Gravity DEX最近宣布改名为Crescent，并迁移至一条独立的应用链。Cosmos hub的原生通证$ATOM今年的最大作用就是用来领大生态内其他项目的空投。

Cosmos hub究竟是用来干嘛的，$ATOM的价值在哪里？

Cosmos Hub的现状
=============

Cosmos hub是一条Proof-of-Stake区块链，原生通证$ATOM作用包括交易费用、质押、以及治理投票。$ATOM目前是按市值排名前20大通证，市值在84亿美元。

这个项目的融资早在2017年，$ATOM的投资者和团队的锁仓期在2022年3月全部结束。$ATOM没有发行上限，通胀率按照质押率调整，在7%到20%之间。质押率越低，通胀率越高，来保证有足够的质押比例维护PoS链的安全性。

Cosmos生态的Hub
============

Cosmos生态中的应用产品都是以应用链的形式开发的，这些应用链通过IBC（Inter-blockchain communication）链接起来。当一个应用链启用IBC后，在Cosmos的术语里就会称之为一个Zone。如果一个Zone与很多其他的Zone相连，就会被称之为Hub。Hub是用来协助各个链通过IBC通信的中心。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7Fhx7tEaia2ickIsjny9Zb6meoLGbwq2RpYsKCvTcNxWRfN74DFpbs2a1w/640?wx_fmt=png&from=appmsg)

来源: Cosmos 白皮书

一个Zone就是一个启用了IBC的应用链，例如Terra，Osmosis，Juna都是Zone。如果有成百上千的Zone互相一对一连接，整个网络就变的非常的繁琐复杂。Hub用来作为中心点协助生态相互连接的。

但是，这个职责并不一定要由Cosmos hub承担。Cosmos生态的宗旨是无许可，任何app-chain都可以建立成一个hub。另一方面，尽管一对一的连接方式会令整个网络过于复杂，在主要app-chain之间建立相互的连接仍然是可行的。目前Cosmos生态事实上的大部分交易也是在几个主要app-chain之间进行的。

Cosmos 生态内最大的DEX， Osmosis有着最高的IBC交易量，其次是Terra和Cosmos Hub。按照Map-of-zoned的数据，Osmosis同时开通最多的数量的应用链链接。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FMmficJh93zME5qeQtQSe8BWNjT7QpphdFTB5wopjXG5AKzlmuA5o3RQ/640?wx_fmt=png&from=appmsg)

来源: https://mapofzones.com/

所以Cosmos Hub究竟能做啥？

跨链服务提供者
=======

现状下，Cosmos Hub和$ATOM确实用处不大。这也反映在价格的表现上了，生态里的App-chain，$Luna, $Osmo, $Juno表现显著好于$ATOM。

但Cosmos Hub不是没有用，只是需要一些前提条件，几个显著提高其重要性的功能正在推出的路上。

提供跨链安全性
-------

Cosmos里的每条PoS应用链都需要使用该链的验证者质押原生通证验证交易、生产新区块。每条应用链需要引导自己的验证者，PoS链的安全性取决于质押通证的总价值，质押通证的总价值越高，PoS链安全性越好。建立一条新链，激励足够多的通证持有人质押不是一件容易的事。假如一条刚刚建立的新链有2000万美元的TVL，但是质押通证总价值只有1000万美元。理论上验证者可以合谋以1000万的代价盗取2000万的价值。

已经非常成功的应用链也面临着TVL增长迅速，但是质押价值跟不上的情况。Osmosis上现在有16亿的TVL，质押率只有35%，质押的总价值只有9亿美元。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIianTzUiaxDF7iaJmlOlZoM7FKmStgCtIagJuKZut2zSyKQGqRxjO6qJmM92C3icSnS2qyqxxHgicULpQ/640?wx_fmt=png&from=appmsg)

我们知道PoS链是由验证者（validator）质押原生通证验证交易、达成共识、生产新区块。跨链安全指的是，质押$ATOM的验证者在负责Cosmos hub的交易验证同时，负责另一条应用链的交易验证，同时作为两条链的验证节点验证交易，达成共识并成产新区块。$ATOM质押者可以获得两条链的质押奖励。

Cosmos的跨链安全性是个可选的服务，这与另外两个多链生态Polkadot与Avalanche不同。Polkadot的主链relay chain的验证者负责了所有parachain的交易验证和安全机制。而Avalanche中，subnet必须质押一定数量的$AVAX。在他们各自的多链生态内，$DOT和$AVAX都被赋予了一定的强制性用途。在Cosmos生态，每条应用链使用自己的原生通证和质押者，跨链安全只是可选服务，提供跨链安全性这个服务也不只限于Cosmos hub。

安全性越好的PoS链适合作为跨链安全的提供者。在Cosmos社区内有着hub最简化这个理念的，尽量不在Cosmos hub链上开发应用协议。$ATOM是一个大市值的通证，又有很高的质押率，链上没有其他的应用协议和TVL，Cosmos hub作为纯粹的跨链安全提供者是极佳的选择，协助生态内的新应用链维护安全性。甚至Osmosis都表示会使用Cosmos hub提升安全性。

链间账户
----

以太坊平台上的dapps可组合性催生了活跃的DeFi生态。但Cosmos中每一条链是独立的，通证可以通过IBC跨链，但是链与链之间没有可组合性。像Terra这种独立链内部有不同的dapps之间能达到可组合性。

通过Interchain account（链间账户），链与链之间可以像以太坊智能合约与智能合约之间一般相互调用，形成跨链的可组合性。Cosmos hub即将迎来Theat升级，届时生态内的其他应用链可使用Cosmos hub作为链间账户进行跨链的合约调用。按照我的理解，链间账户同样不是Cosmos hub的专属功能，但是最适合承担这个职责的应用链。

最后一些想法
======

Cosmos hub的定位从一开始就是整个生态的服务提供者，只是它的作用需要一系列的前提条件，要有IBC，以及整个大生态需要活跃发展，有各种新链需要使用这些服务。上述这些条件要么已经实现、要么正在实现的路上，我们很可能正处在$ATOM显现其真正价值的转折点。

  

[阅读原文](javascript:;)