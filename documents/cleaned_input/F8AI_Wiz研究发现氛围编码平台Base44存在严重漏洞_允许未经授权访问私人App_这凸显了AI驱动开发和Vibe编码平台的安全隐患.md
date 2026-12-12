---
eid: 40c6e119505e
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXLO0rQoGd3vJU8XRIC3gib0QcSJkyYyqgXj018uLcqibjc8vbRJblq2lQ/0?wx_fmt=jpeg)

Wiz研究发现氛围编码平台Base44存在严重漏洞，允许未经授权访问私人App：这凸显了AI驱动开发和Vibe编码平台的安全隐患
================================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXibSmOvDHqsclVQqDehBXU8jY65BuiavrNHeF5yFwoSNgpjtZUQdcUftQ/640?wx_fmt=other&from=appmsg)

LLM 革命之后，变化最深刻的领域之一是代码生成，尤其是氛围编码的兴起，其中自然语言提示取代了传统编程。这种转变使数百万没有或几乎没有技术背景的用户能够轻松构建功能齐全的应用程序。Loveable  
  
、Bolt 和 Base44 等平台走在了这一运动的前沿——它们推动了数百万个应用程序的创建，从个人工具到企业，这些应用程序现在依靠这些平台来构建内部聊天机器人、创建复杂的自动化流程，并信任它们保管敏感的公司数据。Wiz Research 的  
  
使命是发现新的人工智能和云风险，我们一直在研究这些人工智能开发平台的安全态势，以识别可能影响整个行业的常见漏洞——随着这些系统和技术融入政府和其他关键基础设施，这项使命变得更加重要。

**摘要**
======

Wiz Research 发现了一个影响流行氛围编码平台 Base44（最近被 Wix 收购，该平台发展速度惊人）的严重漏洞，该漏洞允许未经授权访问其用户构建的私人应用程序。

我们发现的漏洞非常容易利用——只需向未记录的注册和电子邮件验证端点提供一个非机密的 app\_id 值，攻击者就可以在其平台上为私有应用程序创建一个已验证的帐户。  
  
这实际上绕过了 Base44 提供的所有身份验证控制，包括单点登录 (SSO)，从而授予了对原本属于私有企业应用程序及其可能包含的敏感数据的完全访问权限。

发现漏洞后，我们立即负责任地向 Base44 和 Wix 披露了该问题，他们也迅速验证了我们的报告。该漏洞在不到 24 小时内就得到了修复，Wix 也确认没有证据表明该漏洞过去曾被滥用（请参阅下方声明）。

在这篇博文中，我们将详细介绍我们的发现过程，并讨论安全影响如何超越特定平台扩展到更广泛的人工智能开发生态系统。

**Vibe 编码平台 - 共享基础设施，共担风险**
===========================

“氛围编码”一词由 OpenAI 联合创始人 Andrej Karpathy 于 2025 年 2 月提出，用于描述一种开发方法，即用户完全信任 AI 生成代码，无需人工监督。各种平台和供应商迅速涌现，提供这种功能，让任何人都可以使用简单的语言构建应用程序，从而实现软件开发的民主化。

要了解我们发现的漏洞以及类似漏洞的严重性，必须了解 Vibe 编码平台的共享风险模型。所有应用程序都在供应商的共享基础架构上运行，这意味着每个客户都会继承供应商的安全态势。该模型引入了一个关键的单点故障——平台核心（尤其是在身份验证等关键组件中）的单个缺陷，会立即危及构建在其上的每个应用程序。  
  
企业迅速采用这些平台来执行关键功能（通过内部聊天机器人、自动化和业务工具处理敏感数据），这正是我们决定将研究重点放在这一新兴攻击面上的原因。通过了解这些系统性风险的潜在影响并与供应商合作解决这些风险，我们可以帮助确保这项变革性技术的安全发展，帮助供应商在寻求安全保障方面更加积极主动。

**曝光演练**
========

我们的侦察工作始于评估Base44的公开访问域名。通过使用简单的侦察技术（被动和主动发现子域名）绘制外部攻击面，我们识别出大约五个面向互联网的子域名。所有子域名都看似无害，托管着主要应用程序、文档和营销网站——这些域名最初都没有任何迹象表明存在值得关注的入口点。

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXlYKup8OXzWXvRHiat8X8g7cFFRp3LRUbicFUzd07BylDXs47QYbA0yZA/640?wx_fmt=other&from=appmsg)

  

  

继续研究，我们收到有关两个 Swagger-UI 界面的警报，这两个界面可通过app.base44.com和docs.base44.com公开访问，提供内部文档和 API 端点的信息。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXuibZZWmYb2IyLbMW0ejOloqxo7cnxJIiaGrFTQaicdZUUYLNMg76oPALw/640?wx_fmt=other&from=appmsg)

  

Swagger-UI 是一个开源工具，它提供了一个可视化和测试 API 的交互式界面，使人们更容易理解和与 Web 服务交互。

利用 Swagger 的界面，我们浏览了 API 端点，寻找任何可能泄露敏感数据、允许特权权限或无需身份验证即可访问的端点。API 文档井然有序地分为几个部分，但其中一部分立即引起了我们的注意：“auth” API。  

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXKDicfW8FKSkfXVSqLSfz8nYibzR4icrt1iaNANANUFd8hr6lkppFfoBic3w/640?wx_fmt=other&from=appmsg)

  

鉴于Base44是企业使用的Vibe编码平台，我们意识到任何身份验证篡改漏洞都将造成巨大影响。在深入研究API规范之前，我们首先研究了Base44如何为客户提供不同的身份验证方法：

1.  **公开（需要登录）** ——默认设置允许任何用户注册并访问应用程序
    
2.  **私有 Beta 身份验证**\- 仍然允许自行注册，有效保持公开
    
3.  **通过 SSO 实现私密性**——唯一真正的私密选项，限制受邀用户的访问，同时在身份验证流程中强制执行 SSO
    

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXXfiaaRThfkAibWUB5cTV9XryMeMot04USPunyYBaqvrHc1d1v5Dln0FA/640?wx_fmt=other&from=appmsg)

  

有了这些知识，我们想知道是否有任何身份验证 API 可以绕过这些限制。

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXZszeE0DroowUFibsM3mw6fuibHcROia4qJib5EloW2TT08sChBNx8ZoJicQ/640?wx_fmt=other&from=appmsg)

  

在检查了文档之后，我们发现了一个有趣的线索，最终变成了一个严重的配置错误—— `api/apps/{app_id}/auth/register`（通过提供电子邮件地址和密码注册新用户）和`api/apps/{app_id}/auth/verify-otp`  （通过提供一次性密码验证我们的用户）端点在没有身份验证的情况下暴露，允许任何人仅使用其期望的 app\_id 值来注册私人应用程序——在禁用注册的情况下尤其有趣。

问题变成了——我们如何获取 app\_id 值？这些值看起来像是随机字符串，例如`686d0a751a78bb2608517740`，但我们很快发现它们根本不是什么秘密。当我们导航到任何基于 Base44 开发的应用程序时，app\_id 都会立即显示在 URI 和 manifest.json 文件路径中，所有应用程序的 app\_id 值都硬编码在其清单路径中：`manifests/{app_id}/manifest.json`。

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXJibXNhzkUOXs1It4icmP1LdibTdgybkHrqQVevzpLKd24gsibcmUGibEfSw/640?wx_fmt=other&from=appmsg)

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXOiat92lQGw5dRgUHtvCoBIb4oYUgIuzXeicSu2xO3UF8t4icUgVicdttibA/640?wx_fmt=other&from=appmsg)

  

使用我们的目标应用程序的 app\_id，我们通过 Swagger-UI 界面成功注册了一个新用户帐户，通过电子邮件收到了 OTP 验证码，并验证了我们的新帐户 - 所有这些都针对我们不拥有的应用程序，并且该应用程序配置为仅 SSO 访问。

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXRRLTLdFax29bl0gRCSIx0R7rs9MMQ2fMkNicR7jdxhmvC2GppDXQEIA/640?wx_fmt=other&from=appmsg)

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXNqGuvicSheZqcMicCviaXRtgYicOGaGcYGICwogwc277qRdiaV9hlqSjbTw/640?wx_fmt=other&from=appmsg)

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJX3kMYPTlNSRR7VZV94PRqz1ycCI6jJm2HkzFv9k29cfibAeBrVC1Xuuw/640?wx_fmt=other&from=appmsg)

  

确认我们的电子邮件地址后，我们就可以通过应用程序页面内的 SSO 登录，并成功绕过身份验证。

我们使用了两种不同的方法来发现野外的 Base44 应用程序，这帮助我们主动通知了几个易受攻击的客户。1  
  
.**具有自定义域的企业应用程序**\- Base44 允许公司添加自定义域，它们都共享相同的 CNAME 记录 - 指向base44.onrender.com，利用这些知识，我们在侦察数据中识别了几个企业应用程序。

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXeKRxhZx3ozCdaoJiakYWmSJMQ6xOrYZmoficmDvXS8LgSFFr6edNjLsA/640?wx_fmt=other&from=appmsg)

  

2.**一般侦察**\- 任何 Base44 应用程序都呈现相同的登录页面流，配备提及字符串“base44”的标识符，我们使用 urlscan 等平台，通过搜索 HTML 数据帮助我们发现由 vibe 编码平台支持的其他应用程序。

  
![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXrPm3liaqtoyjl5vHKd7xCSGl6t2EHkyJg58kmIMThrTDD6ScYAibtS1Q/640?wx_fmt=other&from=appmsg)

  

**漏洞的影响**
=========

此漏洞意味着托管在 Base44 上的私有应用程序可能在未经授权的情况下被访问。在研究过程中，我们成功确认，多个企业应用程序存在身份验证绕过漏洞，这些应用程序利用了流行的 Vibe 编码平台，用于内部聊天机器人、知识库、PII 和人力资源运营——这些数据可能泄露给未经授权的攻击者。

此漏洞尤其令人担忧，因为它非常简单——只需基本的 API 知识即可利用。如此低的门槛意味着攻击者只需极低的技术水平，即可系统性地入侵平台上的多个应用程序。幸运的是，Wix 已确认目前尚无证据表明该漏洞已被利用。

**我受到影响了吗？**
============

如果您或您的组织使用 Base44 平台，特别是用于业务运营或存储敏感数据，那么您需要了解以下信息：

**该漏洞已完全解决。**在我们于 2025 年 7 月 9 日负责任地披露该漏洞后，Wix 在 24 小时内实施了修复，在允许用户注册之前正确验证了应用程序的隐私设置。

**没有恶意利用的证据。Wix**进行了彻底的调查，并确认在漏洞期间，Base44 用户群中没有出现任何滥用或入侵的迹象。

**客户无需采取任何行动。**由于此修复已由 Base44/Wix 在全平台范围内实施，因此使用该平台的组织无需采取任何额外措施。

**Wiz Research 验证了该修复程序 -** Wiz Research 独立验证了该修复程序完全解决了漏洞 - Base44 现在可以正确阻止在私人应用程序上进行未经授权的注册尝试。

虽然不需要立即采取行动，但组织可能希望：

*   检查 Base44 应用程序设置中的数据 -> 分析部分，查看在易受攻击期间（7 月 9 日及之前）是否有任何异常用户访问和注册您的任何私人应用程序
    
*   实施对第三方平台访问的额外监控，作为一般安全最佳实践
    
*   Wiz 客户可以使用库存页面来识别其环境中由我们的外部攻击面检测到的任何 Base44 应用程序。
    
      
    

**关键要点**
========

此漏洞凸显了我们评估AI开发平台时的一个关键缺陷。虽然安全讨论通常聚焦于AI特有的威胁，例如模型中毒或即时注入，但最直接的风险源于基础安全控制——正确的身份验证和安全的API设计。

Vibe Coding 平台创造了新的攻击面，而传统安全框架可能无法充分应对。随着这些平台的不断发展和企业应用，安全社区、供应商和组织必须携手合作，构建强大的安全基础。  
  
通过负责任的披露和开放的对话，我们可以帮助这些变革性的平台增强其安全态势，并以安全为核心进行开发，从而使企业能够更加放心地信任它们，并以前所未有的速度发展。

**Wix 旗下 Base44 的声明**
=====================

用户的安全和隐私至关重要。我们致力于在所有产品和平台上保持最高的安全标准。Wix 近期收购 Base44，很大程度上源于 Wix 致力于提供值得信赖、强大的技术，并以公司行业领先的基础设施和安全标准为后盾。

在接到 Wiz 研究团队关于潜在漏洞的通知后，我们立即进行了彻底调查，并迅速果断地采取行动，修复了 Base44 平台中的问题。我们已展开调查，目前尚未发现任何证据表明任何客户受到利用该漏洞的攻击者的影响。我们将继续认真对待此事，调查仍在进行中。

我们持续投入巨资，加强所有产品的安全性，并主动管理潜在漏洞。我们始终致力于保护用户及其数据。

**结束语**
=======

人工智能开发领域正以前所未有的速度发展，Vibe Coding 平台正在彻底改变企业构建软件的方式。然而，这种快速的创新周期往往超越了安全考量，从而引发系统性风险，影响整个生态系统，而非单个应用程序。

将安全性融入这些平台的基础建设，而非事后诸葛亮，对于在保护企业数据的同时，充分发挥其变革潜力至关重要。我们感谢 Wix 的及时配合和对我们披露信息的积极响应。

**披露时间表** 
==========

*   2025 年 7 月 9 日 - Wiz Research 发现并报告 Wix 和 Base44 的漏洞
    
*   2025年7月9日 - Wix 确认已收到报告，并正在修复。  
    2025年7月10日 - Wix 研究人员验证修复结果，外部用户将无法再注册私人应用。
    
*   2025 年 7 月 13 日——Wix 确认该问题已正式解决，同时报告称没有迹象表明 Base44 用户群受到损害。
    
*   2025 年 7 月 29 日 - 公开披露
    

  

wiz.io