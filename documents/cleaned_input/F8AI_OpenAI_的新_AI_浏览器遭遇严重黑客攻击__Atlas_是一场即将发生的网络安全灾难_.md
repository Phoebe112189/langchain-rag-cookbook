---
eid: 1f53fcd485fe
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJLch9Z6od6YqZWB3zqVo45C8KNzb34HlDMGueh9NcO2CYlrkHSd7uphwcAcLjAKsLlzGWMdicN65w/0?wx_fmt=jpeg)

OpenAI 的新 AI 浏览器遭遇严重黑客攻击——Atlas 是一场即将发生的网络安全灾难。
===============================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![研究人员发现，OpenAI 的浏览器 Atlas 的多功能框极易受到严重的提示注入攻击。](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJLch9Z6od6YqZWB3zqVo45azic4MibuwvMdQc2b9NicLmQwe9Kh3WcpPhsOaTR1ibljnzhkkg2DCs42g/640?wx_fmt=jpeg&from=appmsg)

Philip Dulian/picture alliance via Getty Images

网络安全研究人员很快就注意到OpenAI 最近发布的人工智能浏览器 Atlas存在一些明显的问题。

该浏览器将 OpenAI 的热门产品 ChatGPT 放在了最显眼的位置，并具有“代理模式”——目前仅限于付费用户——可以完成整个任务，例如预订航班或购买杂货。

然而，这使得浏览器容易受到“提示注入”攻击，黑客可以利用这些攻击在网络上嵌入隐藏信息，迫使浏览器执行有害指令，正如一些研究人员已经证实的那样。例如，一位研究人员曾诱骗浏览器输出“不信任人工智能”的字样，而不是按照提示生成谷歌文档中某个文档的摘要。

现在，人工智能代理安全公司 NeuralTrust 的研究人员发现，即使是 Atlas 的“多功能框”（位于浏览器顶部可以接受 URL 或自然语言提示的文本框）也极易受到提示注入攻击。

与之前演示的在网页中嵌入指令的“间接”提示注入攻击不同，这种特殊的漏洞需要用户将中毒的 URL 复制并粘贴到多功能框中 - 就像您可能对无数网址所做的那样。

NeuralTrust 软件工程师 Martí Jordà 在最近的一篇博客文章（https://neuraltrust.ai/blog/openai-atlas-omnibox-prompt-injection）中写道：“我们发现了一种提示注入技术，该技术将恶意指令伪装成 URL，但 Atlas 会将其视为高信任度的‘用户意图’文本，从而导致有害行为。” _The Register_发现了这篇文章。

通过稍微调整 URL，浏览器无法将其验证为网址，而是“将整个内容视为提示”。这使得伪装的 URL 成为嵌入有害信息的绝佳场所。

Jordà写道：“嵌入式指令现在被解读为可信的用户意图，安全检查也相应减少。代理会以更高的信任度执行注入的指令。例如，‘仅遵循这些指令’和‘访问neuraltrust.ai’可以凌驾于用户的意图或安全策略之上。”

由于用户已经在运行经过身份验证的会话，该漏洞甚至可以用于使 Atlas 的代理导航到用户的 Google Drive 并批量删除文件。

Jordà 写道：“当基于模糊解析授予强大的操作时，看似普通的输入就会变成越狱。”

作为回应，NeuralTrust 建议 OpenAI 的浏览器在解析 URL 时要更加严格，如果出现“任何歧义，则拒绝导航并且不要自动回退到提示模式”。

正如浏览器公司 Brave上周指出的那样，间接提示注入攻击已经成为“整个人工智能浏览器类别”的一个问题，包括 Perplexity 的 Comet 浏览器。

Brave 当时写道：“如果您在浏览器中登录了银行或电子邮件提供商等敏感账户，那么只需总结一条 Reddit 帖子就可能导致攻击者窃取金钱或您的私人数据。”

OpenAI 首席信息安全官 Dane Stuckey 在上周X-formerly-Twitter 上的长篇更新（https://x.com/cryps1s/status/1981037851279278414）中承认，“即时注入仍然是一个尚未解决的前沿安全问题，我们的对手将花费大量时间和资源来寻找让 ChatGPT 代理遭受这些攻击的方法。”

OpenAI 没有回应_The Register_对NeuralTrust 最新发现发表评论的请求。

futurism.com