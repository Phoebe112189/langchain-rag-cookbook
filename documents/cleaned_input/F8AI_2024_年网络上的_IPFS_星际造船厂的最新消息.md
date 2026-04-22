---
eid: 7a5ce92245ec
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:26'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJHknuMWLz09MibkSNOaUvInCLlYsFkWQyXLVDg19yptj7k9KsbJXL5Kjm7JHUickkZ5rTbO9Uiaot3Q/0?wx_fmt=jpeg)

2024 年网络上的 IPFS：星际造船厂的最新消息
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInQOXnXxTrVjkPCAgibfwf7wAHq7caiao3OHicBvQbNYgas2AwvTJichvYgQ/640?wx_fmt=png&from=appmsg)

今年早些时候，我们推出了星际造船厂 （打开新窗口），作为领导 libp2p 开源开发和最流行的 IPFS 实现、工具和基础设施的维护者的演变。

在我们的介绍中，我们分享了我们的路线图和愿景，其中一个关键部分是让 IPFS 在网络上运行。

在这篇博文中，我们将分享自那时以来取得的所有进展以及我们对未来的计划。

**#网络上的 IPFS**
--------------

自 IPFS 出现以来，其主要目标之一就是实现在网络上使用 IPFS。即在网络上进行弹性、去中心化和经过验证的数据检索。

但是 IPFS 在 Web 上运行意味着什么呢？

**弹性**：即使某些提供商离线，也可以在浏览器中检索数据。  
**去中心化**：您可以从浏览器连接到其他对等点，以进行内容路由和检索，同时不受审查和破坏网络的瓶颈的影响。  
**已验证**：您可以在本地验证数据，确保完整性，而无需承担信任（又称不信任）。

数据是指可以通过 CID 寻址的任何内容：文件、目录、Web 应用程序/dapps、视频等。

虽然 Web 平台迄今为止覆盖范围最广，但由于平台固有的限制以及浏览器之间的差异，它也是 IPFS 运行最具挑战性的平台。

网关之类的东西`ipfs.io`是一把双刃剑，因为它们使 IPFS 内容可以在网络上访问，但它们也凸显了 IPFS 在网络上面临的挑战。公共网关最初被认为是引导网络的拐杖，直到一个更加分散和有弹性的解决方案到位，它成为了访问网络上 IPFS 内容的默认方式，这损害了 IPFS 的原则。

在星际造船厂 （打开新窗口）我们一直在通过 libp2p 和 IPFS 堆栈中的多个项目来应对这一挑战，以使网络上的 IPFS 成为现实：

*   已验证的获取
    
*   服务工作者网关
    
*   新的浏览器传输
    
*   使用 libp2p.direct 的 AutoTLS
    
*   HTTP 上的 IPFS
    
*   浏览器开发工具
    
*   委托路由 HTTP API
    
*   Bitswap 改进
    
*   libp2p 改进
    

让我们更详细地了解一下每个项目。

### **#已验证的获取**

已验证的获取 （打开新窗口）是我们今年早些时候发布的用于验证检索 IPFS 内容的 TypeScript 库 （打开新窗口）并建立在Helia之上 （打开新窗口）。我们设计它的目的是使通过 CID 进行 IPFS 检索变得像Fetch API一样简单 （打开新窗口）大多数开发人员已经熟悉了。我们专注于通过简单的 API 获得无缝的开发人员体验，同时抽象出 IPFS 的所有复杂性：内容路由、传输和验证。

Verified Fetch 非常适合作为 Web 应用程序或 dapp 的一部分异步加载内容寻址静态资产或子资源，例如图像、视频或 JSON。

从开发者体验的角度来看，验证提取遵循以下模式：

*   将 CID 作为输入
    
*   返回一个`Response`对象 （打开新窗口）
    

这个基础 API 界面虽然简单，但可以实现各种检索用例，同时抽象出数据类型、内容路由、传输和验证的复杂性。此外，返回`Response`对象可以轻松与浏览器的缓存机制集成并在Service Workers中使用 （打开新窗口）。

Verified Fetch 非常适合异步加载内容寻址的静态资产或“子资源”，例如图像、视频甚至 IPLD 编码数据。

但是如何从 IPFS 加载完整的 dapp 或网站呢？与静态资产不同，Web 应用程序和网站需要一种方法来将标准 URL 解析为其相应的内容寻址资源。

这就是 Service Worker Gateway 的作用所在，它建立在 Verified Fetch 之上。

**#服务工作者网关**
------------

Service Worker 网关 （打开新窗口）是一个在浏览器中运行的 Web 原生 IPFS 网关。它实现了IPFS 网关规范 （打开新窗口）在Service Worker中 （打开新窗口）除了在本地进行验证之外，还直接从网络提供商处获取 IPFS 内容。

在之前的博客文章中 （打开新窗口）中，我们研究了如何使用 IPFS 进行网络发布。可以总结如下：

*   Web 应用是静态的，即仅包含构成应用的 HTML、JS、CSS、图像等的文件和目录。这通常是前端框架或静态站点生成器的构建输出。
    
*   Web 应用程序的构建输出使用UnixFS进行编码 （打开新窗口）并由CID处理 （打开新窗口）它代表应用程序的根（见下图）。
    
*   有一些 IPFS 节点（又名提供商）拥有 CID 的块。
    

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvIn9YrDrnWN6XaysYZ3VMzZHGuKMSpFTyU6pNeU6WgLdzYOQvQ2JcH5LA/640?wx_fmt=png&from=appmsg)

### **#使用 Service Worker Gateway 实现去中心化前端**

Service Worker Gateway 为去中心化网络发布释放了新的可能性：

*   分散化：具有点对点检索。
    
*   无需信任：通过本地验证，消除对任何给定网关或提供商的隐性信任。
    
*   离线使用：访问过的页面缓存在 Cache API 中，为每个静态 Web 应用程序提供离线支持。
    

例如，IPFS 博客是静态生成的，每个版本都有不同的 CID。在 Fleek 的帮助下，每个版本都使用 UnixFS 进行编码，并赋予一个 CID （打开新窗口）并提供给 IPFS 网络。DNSLink （打开新窗口）记录也更新至最新发布的CID。

现在，您无需使用受信任的网关，例如，您可以使用blog-ipfs-tech.ipns.inbrowser.link`https://blog-ipfs-tech.ipns.dweb.link/`上的 Service Worker Gateway 加载博客 （打开新窗口）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInIgNylKWDP3xB30rShHYsZdNmeTliasEShtnsjsYAYCjqC3oliaOpbJQw/640?wx_fmt=png&from=appmsg)

> 注意： Service Worker Gateway 存在固有的权衡：它需要前期成本来获取和安装用于获取和验证数据的 Service Worker。这就是为什么首次加载可能比使用受信任的网关慢的原因。

### **#关于可组合性的说明**

服务工作网关还强调了 IPFS 和 libp2p 的 JavaScript / TypeScript 实现之间的可组合性：

Service Worker 网关 （打开新窗口）取决于已验证的抓取 （打开新窗口），这取决于Helia （打开新窗口）依赖于js-libp2p （打开新窗口）。

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInCLoABC0eztMvPp3jes9JIRLCZVKIrAc09W6Qia6maamsZsCKASUOxiag/640?wx_fmt=png&from=appmsg)

### **#Service Worker Gateway：新功能**

当我们着手这个项目时，我们专注于做好以下基本工作：

*   使用自定义网关和委托路由配置进行服务工作线程生命周期管理。
    
*   根据子域网关规范进行子域来源隔离 （打开新窗口）。
    
*   测试基础设施以确保符合规范。
    
*   基本错误处理和回退到可信网关。
    
*   正确缓存资产。
    
*   Verified Fetch 库和服务工作网关之间的职责划分，以确保它们都能用且不会重复功能。
    
*   从递归网关和 HTTP 网关提供商进行 HTTP 检索。
    

> 注意：递归网关和 HTTP 网关提供商之间存在细微差别。当内容不在本地可用时，递归网关（如`ipfs.io`和）将通过 CID 从提供商处获取内容。 另一方面，HTTP 网关提供商是通过IPNI发现的 IPFS HTTP 网关`trustless-gateway.link`  
> （打开新窗口）（使用`transport-ipfs-gateway-http`协议）仅返回其拥有的 CID 的块。

在过去的几个月里，我们一直在提高可靠性和用户体验。最重要的是，我们在后台添加了对使用 js-libp2p 进行直接点对点检索的支持。这意味着 Service Worker Gateway 现在可以利用启用了 WebTransport 或 Secure WebSocket 的更广泛的提供程序对等端。

这将我们带到下一个主题：浏览器传输，它在使网络上的 IPFS 和 libp2p 成为现实方面发挥着至关重要的作用。

**#浏览器传输**
----------

浏览器传输（协议）是网络的基础，也是网络上 IPFS 的致命弱点。如果你无法与其他用户沟通，你就无能为力。

浏览器使用多种传输协议在互联网上进行通信，每种协议都有自己的优点和缺点。假设 Web 应用处于安全环境中 （打开新窗口）即，与大多数现代 Web 应用程序一样通过 HTTPS 提供服务，可以使用以下传输协议：

*   HTTPS：通过 TLS 请求/响应 HTTP。
    
*   安全的 WebSocket：通过 WebSocket 进行安全的双向流通信。
    
*   WebRTC：最初设想用于实时浏览器到浏览器通信，例如视频、音频和数据流。
    
*   WebTransport：基于 QUIC 的 WebSockets 替代品。
    

下表总结了每种传输方式的功能：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvIn55xndMiaQzgdzH0XQGDyBEIAchqDcUZoL09t7FTLftrqKNtyozKhg8w/640?wx_fmt=png&from=appmsg)

> 注意：虽然从技术上来说，HTTPS 可以实现流式传输，但浏览器不允许在请求完全发送之前从响应中读取数据。请参阅此问题 （打开新窗口）了解更多详情。

### **#HTTPS 和安全 WebSockets**

HTTP 在浏览器和 IPFS 实现中得到广泛支持。也许最常见的是IPFS HTTP 网关 （打开新窗口），一种具有 HTTP 语义的通用检索 API，广泛应用于 IPFS 实现、工具和基础设施。

#### **#请求/响应与双向流**

HTTP 之类的请求/响应协议不太适合Bitswap之类的流媒体协议 （打开新窗口）。WebSocket（以及 WebRTC 和 WebTransport）是双向流式传输协议，非常适合基于 libp2p 的协议（如 Bitswap）。此外，所有现代浏览器都支持 WebSocket，并且与 Service Workers 兼容。

#### **#HTTP 和 WebSockets 的 TLS 证书**

事情变得稍微棘手的地方是HTTP 和 WebSockets的 TLS ，即 HTTPS 和安全 WebSockets，这是安全上下文和服务工作者所需要的。

HTTPS 和安全 WebSockets 需要 CA 签名的 TLS 证书和域，而 IPFS 网络中的大多数对等方默认情况下都没有这些证书和域。

为了解决这个问题，我们一直在开展一个项目，为所有可公开拨号的 IPFS 节点自动颁发通配符 Let's Encrypt TLS 证书。有关更多信息，请参阅下面的AutoTLS部分。

### **#WebRTC**

WebRTC 是一种浏览器到浏览器的通信协议，例如用于视频、音频和数据流。

在 IPFS 和 libp2p 的背景下， WebRTC有两种实现 （打开新窗口）：

*   WebRTC：用于浏览器到浏览器的通信。
    
*   WebRTC-Direct：用于浏览器到服务器的通信，无需受信任的 TLS 证书。
    

libp2p 中用于浏览器到浏览器通信的 WebRTC 规范 （打开新窗口）已于去年获得批准，其中包括一种利用电路中继交换 SDP 的去中心化信号机制。我们编写了一份详尽的指南 （打开新窗口）帮助您入门，并在 IPFS Camp 举办了研讨会。它也被Universal Connectivity使用 （打开新窗口）和IPFS 共享 （打开新窗口）展示浏览器到浏览器通信的可能性。

我们还看到生态系统随着Topology等项目的蓬勃发展 （打开新窗口）,轨道数据库 （打开新窗口）和Canvas （打开新窗口）依赖 js-libp2p 和 WebRTC 作为浏览器到浏览器通信的基础。

还值得注意的是，WebRTC 是唯一具有 NAT 打洞机制的浏览器传输，NAT 打洞是通过网络地址转换器 (NAT) 在两个对等端之间建立直接连接的过程。这是在像 IPFS 这样的去中心化网络中在两个对等端之间建立直接连接的关键部分。

### **#WebRTC直连**

WebRTC-Direct 是一种传输协议，允许浏览器到服务器的通信，而无需域名和 CA 签名的 TLS 证书。

从go-libp2p v0.36.1开始，WebRTC-direct 已稳定 （打开新窗口）从 0.30.0 版开始，Kubo默认启用 （打开新窗口）。

这是一个巨大的里程碑，因为这意味着浏览器可以在启用 WebRTC-direct 的情况下拨打可公开访问的 IPFS 节点，而无需 TLS 证书或域名。因此，我们建议升级到最新版本的 Kubo 以利用此功能。

### **#浏览器中 WebRTC 的局限性**

浏览器中使用 WebRTC 有两个注意事项：

*   WebRTC 在 Service Worker 中不可用。
    
*   Chrome 将每个窗口的 WebRTC 连接数限制为 500 个 （打开新窗口）此后它将阻止建立新的连接。
    

### **#网络运输**

两年前，IPFS 和 libp2p 项目对 WebTransport 的承诺下了赌注 （打开新窗口）这条路很坎坷。WebTransport 是一个很有前途的协议，尤其是对于 libp2p 和 IPFS 来说，因为它允许双向流式通信，并且比 WebSockets 有许多现代改进，而无需 CA 签名的证书和域名。这是一个游戏规则的改变者，因为 IPFS 网络中的大多数对等点都没有域名。

然而，WebTransport 规范仍处于草案阶段，浏览器实现中存在许多错误和问题 （打开新窗口），我们一直在与浏览器供应商合作解决这一问题。因此，一旦互操作性目标发生变化，浏览器兼容性就会中断。

虽然我们仍然相信 WebTransport 的长期前景，但我们已将当务之急重新调整为 WebRTC-Direct（现已推出）和安全 WebSockets（请参阅下面的AutoTLS）。尽管如此，我们仍将继续与浏览器供应商和标准机构合作，使 WebTransport 达到稳定且可互操作的状态。

**#使用 libp2p.direct 的 AutoTLS**
-------------------------------

AutoTLS 是一项新功能，它显著改善了浏览器（Helia、Service Worker）连接到 Kubo 节点的方式。

如上所述，安全 WebSocket 是唯一能够在 Service Workers 中可靠运行的流传输，但需要 TLS 证书和域。

为了解决这个问题，Shipyard 团队一直在致力于一个项目，为可公开拨号的 Kubo 节点自动颁发通配符 TLS 证书。这样，节点就可以使用Secure WebSockets libp2p 传输 （打开新窗口）无需注册域名。

我们将这项服务称为AutoTLS，它由`libp2p.direct`域提供支持。

自动TLS （打开新窗口）使可公开访问的 Kubo 节点（即可从公共互联网拨号的节点）能够获得其 PeerID 独有的通配符 TLS 证书，而`*.<PeerID>.libp2p.direct`无需注册和配置域名。这允许直接 libp2p 连接并使用安全 WebSockets 从浏览器直接检索 IPFS 内容。

### **#AutoTLS 的工作原理**

在底层，背后的基础设施`libp2p.direct`有两个作用：

*   ACME DNS-01 挑战 （打开新窗口）用于获取通配符 TLS 证书的代理`*.[PeerID].libp2p.direct`。为此，它会对请求证书的 PeerID 进行身份验证，验证其网络可达性，并为ACME 挑战设置 TXT DNS 记录 （打开新窗口）在`_acme-challenge.<PeerID>.libp2p.direct`。
    

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKehCYVic4sPbsTVAyTXam5srg1Ip6BkgL3myEh0CITND4HPXJNco7bIMsDJTViasAvDVAmlmfPtTn4Q/640?wx_fmt=svg&from=appmsg)

*   的权威 DNS 服务器`*.libp2p.direct`。值得注意的是，它解析的 IP 地址编码在 DNS 名称中，例如`1-2-3-4.<peerID>.libp2p.direct`解析为 IP 的 A 记录`1.1.1.1`。这使 DNS 服务器保持无状态且易于操作，同时确保即使 Kubo 节点的 IP 地址发生变化，也可以在无需协调的情况下进行解析。
    

![](https://mmbiz.qpic.cn/mmbiz_svg/78EkX665csDonIg5ALZKehCYVic4sPbsTHImlI5o4f9xlSbVXxAvG48KJILDVuQicz1QwEzqEFxD6ezicRYzgMqRWgHmO3hmger/640?wx_fmt=svg&from=appmsg)

> 注意： AutoTLS 不能替代 Let's Encrypt 或其他 TLS 证书颁发机构。它是一项补充服务，用于为您的 Kubo 节点的唯一 PeerID 获取 TLS 证书，而无需您自己的域名。

AutoTLS 是作为公共服务提供的，由Interplanetary Shipyard运营 （打开新窗口）并可选择与 Kubo 0.32.1 一起使用 （打开新窗口）。

我们还在js-libp2p中添加了对 AutoTLS 的支持 （打开新窗口），这将使 JavaScript 生态系统也能获得 AutoTLS 的好处。

AutoTLS 可在Kubo v0.32.1中使用 （打开新窗口）或IPFS Desktop v0.40.0 （打开新窗口）（包括 Kubo）。我们鼓励您试用并分享您的反馈 （打开新窗口）。

  

**#HTTP 上的 IPFS**
-----------------

贯穿本博文中许多项目的主题是使用 HTTP 作为互操作性的蓝图。

其原因如下：

*   HTTP 在网络生态系统中无处不在，并且深受开发人员的理解。
    
*   所有现代浏览器都支持 HTTP，并与 Service Workers 兼容。
    
*   HTTP 具有强大的缓存原语，被基础设施提供商和开源基础设施广泛采用，为灵活的缓存打开了大门，这与内容寻址数据的不可变性质非常匹配。
    

有关此内容的更多信息，请参阅 IPFS Camp 最近的一次演讲：

https://youtu.be/4GwxrQ9Z3Bk

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInZ7V3R4Eb8kR6srEneuKofhlmHE48fD99ibeia5nJzUBZicuX1AYIU5zGw/640?wx_fmt=png&from=appmsg)

  

**#浏览器开发者工具**
-------------

除了新的浏览器传输之外，我们还一直在开发一些开发人员工具，以便更轻松地调试依赖于 libp2p 和 IPFS 的 Web 应用程序。从历史上看，在浏览器中调试 IPFS 和 libp2p 意味着启用日志记录，然后通过 grep 查找日志。

我们现已发布浏览器扩展程序 （打开新窗口）它允许您检查 libp2p 节点并直接从浏览器开发工具与其交互。

那么它是如何工作的呢？浏览器扩展与指标实现配对 （打开新窗口）将其添加到 js-libp2p 节点。然后，扩展程序通过 RPC 从节点获取指标，并将其显示在浏览器开发人员工具中。

这依赖于相同的指标接口 （打开新窗口）js-libp2p 公开的，也可用于使用 Prometheus 监控 js-libp2p（在 Node.js 中）

在 IPFS Camp 的本次演讲中了解有关浏览器扩展的更多信息：

https://youtu.be/JChwfTA6SX0

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInwXIvKx99icFSCHxDY2dJhez4V0pia6FF3TN6hQ4WA6EfH53YUHPlZhbA/640?wx_fmt=png&from=appmsg)

  

  

**#委托路由 HTTP API**
------------------

委托内容路由 HTTP API （打开新窗口）允许 IPFS 节点使用 HTTP API 将内容和对等路由卸载到另一个进程/服务器。此外，它还允许组合和试验不同的路由系统。

由于该规范于 2022 年获得批准 （打开新窗口），得到了积极的反响，并逐步在生态系统中得到实施和整合：

*   IPFS 基金会提供公共委托路由端点 （打开新窗口）由某人支持 （打开新窗口）`https://delegated-ipfs.dev/routing/v1`使用Interplanetary Shipyard 运营的URL 。
    
*   cid.contact（打开新窗口）网络索引器公开一个兼容`/routing/v1/providers`端点，用于查找 CID 的提供商。
    
*   Helia 有一个客户 （打开新窗口）以及服务器实现 （打开新窗口）委托路由 HTTP API。客户端在Helia中默认配置 （打开新窗口）使用公共委托路由端点。
    
*   js-libp2p 还支持Helia 客户端的委托路由 HTTP API （打开新窗口）
    
*   博科索（打开新窗口）SDK 附带 Kubo 使用的委托路由 HTTP API 的客户端和服务器实现
    
*   Kubo 都使用委托路由 HTTP API 来查询 IPNI。此外，从Kubo v0.23开始，您可以公开委托路由端点 （打开新窗口）。
    

### **#委托路由 HTTP API 如何在网络上帮助 IPFS？**

分布式哈希表（DHT） （打开新窗口）是 IPFS 的默认路由系统，用于在网络中查找 CID 的对等点和提供商。但是，遍历 DHT 需要打开与网络中大约 log₂(N) 个对等点的连接，其中 N 是总对等点数。对于 IPFS 这样的网络，这可能意味着要与数十个对等点建立连接才能找到一个提供商。

委托路由 HTTP API 可以显著减少直接从提供商处获取内容寻址数据所需的网络连接数量，从而为 Web 浏览器等资源受限的客户端提供支持。

换句话说，您可以通过使用 HTTP API 将路由卸载到另一个进程/服务器（例如 的公共产品端点）来将连接数减少到 1 `https://delegated-ipfs.dev/routing/v1`。

### **#引入提供商和对等方记录的过滤**

在很多情况下，委托路由 HTTP API 的大多数结果都无法由客户端操作，因为客户端既不支持网络传输协议（例如 TCP），也不支持传输协议（例如 GraphSync）。

IPIP-484 （打开新窗口）引入了对提供商和对等方记录的过滤，从而实现了更高效的路由。对于浏览器，IPIP-484 减少了 API 返回的不可操作结果的开销。对于 Kubo 来说，这意味着与仅支持 GraphSync 的对等方建立连接的负载更少。此外，它使手动调试更容易 （打开新窗口）使用查询参数中的过滤器。

IPIP-484 已在Boxo中实现 （打开新窗口）SDK，某人 （打开新窗口），希莉亚 （打开新窗口）、久保 （打开新窗口）和彩虹 （打开新窗口）。

**#Bitswap 改进**
---------------

Bitswap （打开新窗口）是 IPFS 网络中最流行的数据传输协议。我们代表 IPFS 基金会运营公共 IPFS 网关的经验使我们有机会大规模测量和优化 Bitswap。

根据公共 IPFS 网关的跟踪和指标，我们已经确定并发布了 （打开新窗口）Boxo 对 Bitswap 的 Go 实现进行了许多性能改进 （打开新窗口），这是 Kubo 和 Rainbow 所使用的。

**#Libp2p 改进**
--------------

Libp2p 是上述大多数项目的依赖项，也是整个 IPFS 堆栈的基石。

除了前面提到的传输工作之外，我们还致力于对 libp2p 进行大量改进和规范，以支持上述项目。查看js-libp2p 路线图 （打开新窗口）了解更多详情。

### **#自动NAT版本**

自动NAT版本 （打开新窗口）是 AutoNAT 协议的新版本，可以为节点提供更精确的可达性信息。

它提供了更高的粒度来确定节点的可达性，例如 AutoNAT v2 允许我们确定 ( `ipv4/ipv6`, `tcp/udp`) 所有组合的可达性。

AutoNAT v2 在go-libp2p中实现 （打开新窗口）Kubo v0.30.0开始向公众推出 （打开新窗口）。

虽然与网络上的 IPFS 没有直接关系，但 AutoNAT v2 改进了非浏览器 IPFS 节点的网络层，这是 IPFS 网络基础设施的重要组成部分。

### **#NAT 打洞**

对NAT 打洞进行了大量修复和改进 （打开新窗口）已在 go-libp2p 中实现，这有助于改善 NAT 后面的 IPFS 节点的连接性。

> 注意：浏览器中的 NAT 打洞与 QUIC 和 TCP 中的 NAT 打洞不同。浏览器使用ICE 和 STUN 服务器进行 WebRTC NAT 穿越 （打开新窗口）而非浏览器 libp2p 对等体使用Circuit Relay v2 （打开新窗口）和DCUtR （打开新窗口）。

### **#js-libp2p Amino DHT 引导程序**

js \-libp2p Amino DHT 引导程序 （打开新窗口）是一个新的 Amino DHT 引导程序，类似于 go-libp2p 和 rust-libp2p，但在 js-libp2p 中实现。

除了拥有另一个引导程序作为公共物品的明显好处之外，它还使我们能够在高流量下对 js-libp2p 进行压力测试。通过使用 Prometheus 进行监控，我们已经能够发现并解决多个 js-libp2p 软件包中的许多错误。

引导程序支持 TCP 和安全 WebSockets，并且可以连接到`/dnsaddr/va1.bootstrap.libp2p.io/p2p/12D3KooWKnDdG3iXw9eTFijk3EWSunZcFi54Zka4wmtqtt6rPxc8`。

### **#通过 HTTP 进行 libp2p**

通过 HTTP 的 Libp2p （打开新窗口）定义 libp2p 节点如何提供并使用 HTTP 以及其他传输来支持具有 HTTP 语义的应用程序协议。这允许更多种类的节点参与 libp2p 网络。

例如，AutoTLS 服务的后端 （打开新窗口）公开一个 API，该 API 通过 HTTP 使用 libp2p 来验证 HTTP 请求中的 libp2p Peer ID。

有关此内容的更多信息，请参阅 IPFS Camp 的演讲：  

https://youtu.be/CNZBzt5tFvg

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJHknuMWLz09MibkSNOaUvInrcphTlQricscXpib1wRSYb9A4HABudbrBVWhP95104PqkpkGbAOKCk4g/640?wx_fmt=png&from=appmsg)

  

### **#WebSockets 单一加密**

从历史上看，libp2p 中的安全 WebSocket 涉及双重加密：

*   首先，使用与主机名绑定的 CA 签名的 TLS 证书来保护安全 WebSocket 连接。
    
*   然后，在 libp2p 层上，使用Noise再次对连接进行身份验证和加密 （打开新窗口）防止中间人攻击 （打开新窗口）通过验证 libp2p Peer ID。
    

虽然 Noise 对于 Peer ID 身份验证必不可少，但对于加密来说并非绝对必要。鉴于双重加密在资源消耗方面显然不是最佳选择，我们一直在进行优化，以将显式选择加入加密委托引入 TLS （打开新窗口）。

在撰写本文时，WebSocket API 中的限制阻止了该优化的实现。如果该优化得到批准和实施，则应能减少每个安全 WebSocket 连接的计算开销，而这些开销在打开许多连接时可能会增加。

**#下一步是什么？**
------------

在我们纪念这一里程碑的同时，我们也在展望下一阶段的工作。

未来几个月我们将重点关注以下几个领域：

*   AutoTLS 基础设施的生产化以及与 Kubo 和其他 IPFS 实现的集成
    
*   Boxo/Kubo 中的 HTTP 检索
    
*   更多示例、文档和指南
    
*   改进了 Service Worker Gateway 中的错误处理
    
*   将 Service Worker Gateway 集成到 IPFS Companion
    

**#支持我们的工作**
------------

Interplanetary Shipyard 是一个由经验丰富的全职维护人员组成的小团队。如果您使用 IPFS 和 libp2p，请考虑支持我们的工作 （打开新窗口）。

**#概括**
-------

上述所有项目均已完成或即将完成。这是 libp2p 和 IPFS 堆栈以及标准机构和浏览器供应商之间艰苦合作的结果。

网络上有弹性、分散且经过验证的IPFS 检索终于成为现实。

这项工作之所以能如此广泛和深入，是因为 IPFS 和 libp2p 项目的开源性质。但它也强调了资助星际造船厂团队的重要性，以便我们能够继续在整个生态系统中推动这些努力。

🍎 我们很高兴看到这些项目取得成果，并迫不及待地想看看 IPFS 社区在它们的基础上构建什么。