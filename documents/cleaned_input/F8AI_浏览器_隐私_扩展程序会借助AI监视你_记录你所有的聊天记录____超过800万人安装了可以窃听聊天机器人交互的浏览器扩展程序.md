---
eid: de7eab833527
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:18'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJYgAczqia2rOkLwh35ERes5SQjPRNBeTFiczXV1R5eYI0tGtVoj0LQSPvicHEfKUDfYL0hryhoQXjjA/0?wx_fmt=jpeg)

浏览器“隐私”扩展程序会借助AI监视你，记录你所有的聊天记录 —— 超过800万人安装了可以窃听聊天机器人交互的浏览器扩展程序
===============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJYgAczqia2rOkLwh35ERes5snkBm1suIvIibMLiahwxtr5b9PBicj6yPshuwKjW4cTRm6dSF33mD4ttA/640?wx_fmt=jpeg&from=appmsg)

广告拦截器和VPN本应保护您的隐私，但四款热门浏览器扩展程序却恰恰相反。据Koi Security的研究显示，这些恶意插件一直在收集超过800万用户的聊天机器人对话文本，并将其发送给开发者。

这四款看似有用的扩展程序分别是 Urban VPN Proxy、1ClickVPN Proxy、Urban Browser Guard 和 Urban Ad Blocker。它们通过 Chrome 网上应用商店和 Microsoft Edge 插件分发，但其中包含旨在捕获和传输浏览器与常用人工智能工具交互的代码。

Koi 的联合创始人兼首席技术官 Idan Dardikman 在周一发表的 一篇博客文章中表示：“Urban VPN Proxy 的目标是跨十个 AI 平台进行对话。”

该研究公司表示，目标平台包括 ChatGPT、Claude、Gemini、Microsoft Copilot、Perplexity、DeepSeek、Grok 和 Meta AI。

“针对每个平台，该扩展程序都包含一个专用的‘执行器’脚本，旨在拦截和捕获对话，”达迪克曼解释说，数据收集功能默认通过硬编码的配置标志启用。“没有用户可操作的开关来禁用此功能。停止数据收集的唯一方法是完全卸载该扩展程序。”

据 Dardikman 称，Urban VPN Proxy 扩展程序会监控用户的浏览器标签页，当用户访问目标平台之一（例如 chatgpt.com）时，它会将“执行器”脚本注入到页面中。

他解释说： “脚本一旦注入，就会覆盖fetch()和XMLHttpRequest这两个处理所有网络请求的基本浏览器 API。这是一种激进的技术。脚本会封装原始函数，使得该页面上的每个网络请求和响应都必须先经过扩展程序的代码。”

该脚本解析截获的 API 响应，然后打包数据并通过window.postMessage将其连同标识符 PANELOS\_MESSAGE 一起传输到扩展程序的content script。然后，content script 将数据传递给后台服务工作线程，以便通过网络将数据泄露到 analytics.urban-vpn.com 和 stats.urban-vpn.com 的端点。

_《The Register》_曾尝试联系 Urban VPN、其关联公司 BiScience 以及 1ClickVPN，并分别发送了他们的隐私保护邮箱地址。但所有三封邮件均被退回。

Dardikman指出，安全研究员Wladimir Palant和Secure Annex 的John Tuckner此前发布的调查材料详细介绍了 BiScience 收集点击流/浏览历史数据的情况，并表示他公司的调查结果表明，BiScience 正在扩展到收集人工智能对话数据。

他指出，虽然 Urban VPN 在设置提示和隐私政策中披露了 AI 数据收集，但 Chrome 网上应用商店的列表显示，数据不会在批准的使用案例之外出售给第三方，也没有明确提及 AI 对话。

“同意提示将人工智能监控包装成一种保护措施，”他说道。“但隐私政策却显示，这些数据会被出售用于营销。”他还补充说，在2025年7月之前安装Urban VPN的用户根本不会看到这个同意提示，它是通过5.5.0版本的一次静默更新添加的。

他还指出，即使 VPN 未激活，该软件也没有提供任何数据收集迹象。

Dardikman 指出，Urban VPN 获得了 Chrome 网上应用商店团队颁发的精选徽章。

他说：“这意味着谷歌的一位员工审核了 Urban VPN Proxy，并得出结论认为它符合他们的标准。要么是审核人员没有检查从谷歌自家人工智能产品（Gemini）收集对话的代码，要么是检查了但没有认为这是一个问题。”

他指出，Chrome网上应用商店的政策明确禁止将用户数据传输或出售给像BiScience这样的第三方数据经纪商。

谷歌尚未对此事作出回应。

问题似乎出在谷歌 Chrome 网上应用商店有限使用政策的一个漏洞上，该政策允许在有限的情况下（例如，安全或业务所有权变更）将数据传输给第三方，但不包括将数据传输给数据经纪人。

Palant在他的帖子中暗示，BiScience 及其关联合作伙伴实施了一些面向用户的功能，这些功能据称需要访问用户的浏览历史记录，以此声称符合“为提供或改进您的单一用途所必需”的例外情况，从而允许向第三方传输有限的数据。或者，他们通过实施安全浏览或广告拦截功能来声称符合安全例外情况。

Palant写道：“Chrome网上应用商店似乎将自身政策解读为允许用户数据传输，只要扩展程序在其隐私政策或其他用户披露中声称存在‘有限使用’例外情况。不幸的是，一些不法分子会虚假地声称存在这些例外情况，从而将用户数据出售给第三方。”

“如果您安装了任何此类扩展程序，请立即卸载，”达迪克曼总结道。“假设您自 2025 年 7 月以来与人工智能进行的所有对话均已被记录并与第三方共享。”

theregister.com