---
eid: 6924b8d5e23c
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLEHusatHtOXR9jomnPlvvicVMEkrGBcodvdQaia5oJAywLv0IGgmdBDk2cIUMMic5ubGsFDmwFvcZJA/0?wx_fmt=jpeg)

NPM 被恶意软件淹没，下载量超过 86,000 次——从 NPM 下载的软件包可能会从不受信任的网站获取依赖项。
=========================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLEHusatHtOXR9jomnPlvvic4D7Au71PJtzddhPsZS1jgicmibMRJ3pBYyguNW14SVNibBXzAiaUibzlSVg/640?wx_fmt=jpeg&from=appmsg)

自 8 月以来，攻击者利用 NPM 代码库的一个重大漏洞，入侵了该代码库，并植入了 100 多个窃取凭证的软件包，而这些入侵大多未被发现。

安全公司 Koi 周三公布的调查结果显示（https://www.koi.ai/blog/phantomraven-npm-malware-hidden-in-invisible-dependencies），NPM 的一个特性存在安全隐患：已安装的软件包会自动从不受信任的域下载并运行未经审查的软件包。Koi 表示，他们追踪的名为 PhantomRaven 的攻击活动利用了 NPM 的“远程动态依赖”机制，向 NPM 推送了 126 个恶意软件包，这些软件包已被下载超过 86,000 次。Koi 称，截至周三上午，其中约有 80 个软件包仍然可用。

盲点
--

Koi公司的Oren Yomtov写道：“PhantomRaven表明，老练的攻击者是如何越来越擅长利用传统安全工具的盲点的。远程动态依赖项对静态分析是不可见的。”

远程动态依赖项 (RDC) 提供了更灵活的依赖访问方式——依赖项是指许多其他软件包正常运行所必需的代码库。通常情况下，依赖项对安装软件包的开发者是可见的。它们通常从 NPM 的可信基础架构下载。

RDD 的工作方式不同。它允许软件包从不受信任的网站下载依赖项，即使是通过未加密的 HTTP 连接的网站也不例外。PhantomRaven 攻击者利用了这一漏洞，在上传到 NPM 的 126 个软件包中植入了恶意代码。这些代码会从 URL 下载恶意依赖项，例如 http://packages.storeartifact.com/npm/unused-imports。Koi 表示，这些依赖项对开发者和许多安全扫描程序来说是“不可见的”。它们会显示软件包包含“0 个依赖项”。NPM 的一项功能会导致这些不可见的下载被自动安装。

雪上加霜的是，每次安装软件包时，依赖项都会从攻击者服务器“全新”下载，而不是像 Koi 解释的那样进行缓存、版本控制或其他静态处理：

> 这为更精细的定向攻击打开了方便之门。理论上，攻击者可以检查每个请求的IP地址，并投放不同的有效载荷：向VPN上的安全研究人员投放良性代码，向企业网络投放恶意代码，向云环境投放专门的有效载荷。或者，他们可以采取长期策略——先发送数周的良性代码以建立信任并通过安全扫描，然后突然切换，开始投放恶意代码。

NPM 代表没有立即回复要求提供详细信息和询问该做法的电子邮件。

这些依赖项会彻底扫描受感染的机器，查找各种敏感信息，包括：

*   环境变量显示了开发人员内部系统的配置和其他信息
*   GitHub、Jenkins 和 NPM 凭证可能被用于后续的供应链攻击。
*   整个持续集成和持续交付环境负责将多个开发人员的代码变更自动集成到单个代码库中。  
      
    

Koi补充说，提取收集到的数据的过程“冗余得近乎偏执”。它依赖于HTTP请求、JSON请求和WebSocket的建立。

许多依赖项使用了已知会被人工智能聊天机器人“臆想”的名称。开发者经常向这些机器人查询所需的依赖项名称。LLM 的开发者和研究人员尚未弄清臆想的确切原因，也不知道如何构建不会出错的模型。在发现这些臆想的依赖项名称后，PhantomRaven 将它们用于从其网站下载的恶意软件包中。

经常从 NPM 下载软件包的用户应该查看 Koi 的帖子，其中列出了系统可能已被 PhantomRaven 入侵的迹象。这些迹象可用于系统扫描，以确定系统是否成为攻击目标。

arstechnica.com