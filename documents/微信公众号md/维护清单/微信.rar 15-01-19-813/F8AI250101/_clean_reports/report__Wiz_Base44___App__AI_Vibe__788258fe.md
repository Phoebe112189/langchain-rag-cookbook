# 删除报告：Wiz研究发现氛围编码平台Base44存在严重漏洞_允许未经授权访问私人App_这凸显了AI驱动开发和Vibe编码平台的安全隐患.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/Wiz研究发现氛围编码平台Base44存在严重漏洞_允许未经授权访问私人App_这凸显了AI驱动开发和Vibe编码平台的安全隐患.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__Wiz_Base44___App__AI_Vibe__788258fe.md

## 统计
- 原始行数: 201
- 正则后行数: 145
- 最终行数: 145
- 正则删除行数(估算): 25
- LLM二次删除行数: 0
- 最终删除行数(估算): 25
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXLO0rQoGd3vJU8XRIC3gib0QcSJkyYyqgXj018uLcqibjc8vbRJblq2lQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXibSmOvDHqsclVQqDehBXU8jY65BuiavrNHeF5yFwoSNgpjtZUQdcUftQ/640?wx_fmt=other&from=appmsg)
- LLM 革命之后，变化最深刻的领域之一是代码生成，尤其是氛围编码的兴起，其中自然语言提示取代了传统编程。这种转变使数百万没有或几乎没有技术背景的用户能够轻松构建功能齐全的应用程序。Loveable  
- 、Bolt 和 Base44 等平台走在了这一运动的前沿——它们推动了数百万个应用程序的创建，从个人工具到企业，这些应用程序现在依靠这些平台来构建内部聊天机器人、创建复杂的自动化流程，并信任它们保管敏感的公司数据。Wiz Research 的  
- 我们发现的漏洞非常容易利用——只需向未记录的注册和电子邮件验证端点提供一个非机密的 app\_id 值，攻击者就可以在其平台上为私有应用程序创建一个已验证的帐户。  
- 要了解我们发现的漏洞以及类似漏洞的严重性，必须了解 Vibe 编码平台的共享风险模型。所有应用程序都在供应商的共享基础架构上运行，这意味着每个客户都会继承供应商的安全态势。该模型引入了一个关键的单点故障——平台核心（尤其是在身份验证等关键组件中）的单个缺陷，会立即危及构建在其上的每个应用程序。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXlYKup8OXzWXvRHiat8X8g7cFFRp3LRUbicFUzd07BylDXs47QYbA0yZA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXuibZZWmYb2IyLbMW0ejOloqxo7cnxJIiaGrFTQaicdZUUYLNMg76oPALw/640?wx_fmt=other&from=appmsg)
- 利用 Swagger 的界面，我们浏览了 API 端点，寻找任何可能泄露敏感数据、允许特权权限或无需身份验证即可访问的端点。API 文档井然有序地分为几个部分，但其中一部分立即引起了我们的注意：“auth” API。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXKDicfW8FKSkfXVSqLSfz8nYibzR4icrt1iaNANANUFd8hr6lkppFfoBic3w/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXXfiaaRThfkAibWUB5cTV9XryMeMot04USPunyYBaqvrHc1d1v5Dln0FA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXZszeE0DroowUFibsM3mw6fuibHcROia4qJib5EloW2TT08sChBNx8ZoJicQ/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXJibXNhzkUOXs1It4icmP1LdibTdgybkHrqQVevzpLKd24gsibcmUGibEfSw/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXOiat92lQGw5dRgUHtvCoBIb4oYUgIuzXeicSu2xO3UF8t4icUgVicdttibA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXRRLTLdFax29bl0gRCSIx0R7rs9MMQ2fMkNicR7jdxhmvC2GppDXQEIA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXNqGuvicSheZqcMicCviaXRtgYicOGaGcYGICwogwc277qRdiaV9hlqSjbTw/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJX3kMYPTlNSRR7VZV94PRqz1ycCI6jJm2HkzFv9k29cfibAeBrVC1Xuuw/640?wx_fmt=other&from=appmsg)
- 我们使用了两种不同的方法来发现野外的 Base44 应用程序，这帮助我们主动通知了几个易受攻击的客户。1  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXeKRxhZx3ozCdaoJiakYWmSJMQ6xOrYZmoficmDvXS8LgSFFr6edNjLsA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXrPm3liaqtoyjl5vHKd7xCSGl6t2EHkyJg58kmIMThrTDD6ScYAibtS1Q/640?wx_fmt=other&from=appmsg)
- Vibe Coding 平台创造了新的攻击面，而传统安全框架可能无法充分应对。随着这些平台的不断发展和企业应用，安全社区、供应商和组织必须携手合作，构建强大的安全基础。  
- **披露时间表** 
- *   2025年7月9日 - Wix 确认已收到报告，并正在修复。  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXLO0rQoGd3vJU8XRIC3gib0QcSJkyYyqgXj018uLcqibjc8vbRJblq2lQ/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXibSmOvDHqsclVQqDehBXU8jY65BuiavrNHeF5yFwoSNgpjtZUQdcUftQ/640?wx_fmt=other&from=appmsg)
- LLM 革命之后，变化最深刻的领域之一是代码生成，尤其是氛围编码的兴起，其中自然语言提示取代了传统编程。这种转变使数百万没有或几乎没有技术背景的用户能够轻松构建功能齐全的应用程序。Loveable  
- 、Bolt 和 Base44 等平台走在了这一运动的前沿——它们推动了数百万个应用程序的创建，从个人工具到企业，这些应用程序现在依靠这些平台来构建内部聊天机器人、创建复杂的自动化流程，并信任它们保管敏感的公司数据。Wiz Research 的  
- 我们发现的漏洞非常容易利用——只需向未记录的注册和电子邮件验证端点提供一个非机密的 app\_id 值，攻击者就可以在其平台上为私有应用程序创建一个已验证的帐户。  
- 要了解我们发现的漏洞以及类似漏洞的严重性，必须了解 Vibe 编码平台的共享风险模型。所有应用程序都在供应商的共享基础架构上运行，这意味着每个客户都会继承供应商的安全态势。该模型引入了一个关键的单点故障——平台核心（尤其是在身份验证等关键组件中）的单个缺陷，会立即危及构建在其上的每个应用程序。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXlYKup8OXzWXvRHiat8X8g7cFFRp3LRUbicFUzd07BylDXs47QYbA0yZA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXuibZZWmYb2IyLbMW0ejOloqxo7cnxJIiaGrFTQaicdZUUYLNMg76oPALw/640?wx_fmt=other&from=appmsg)
- 利用 Swagger 的界面，我们浏览了 API 端点，寻找任何可能泄露敏感数据、允许特权权限或无需身份验证即可访问的端点。API 文档井然有序地分为几个部分，但其中一部分立即引起了我们的注意：“auth” API。  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXKDicfW8FKSkfXVSqLSfz8nYibzR4icrt1iaNANANUFd8hr6lkppFfoBic3w/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXXfiaaRThfkAibWUB5cTV9XryMeMot04USPunyYBaqvrHc1d1v5Dln0FA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXZszeE0DroowUFibsM3mw6fuibHcROia4qJib5EloW2TT08sChBNx8ZoJicQ/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXJibXNhzkUOXs1It4icmP1LdibTdgybkHrqQVevzpLKd24gsibcmUGibEfSw/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXOiat92lQGw5dRgUHtvCoBIb4oYUgIuzXeicSu2xO3UF8t4icUgVicdttibA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXRRLTLdFax29bl0gRCSIx0R7rs9MMQ2fMkNicR7jdxhmvC2GppDXQEIA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXNqGuvicSheZqcMicCviaXRtgYicOGaGcYGICwogwc277qRdiaV9hlqSjbTw/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJX3kMYPTlNSRR7VZV94PRqz1ycCI6jJm2HkzFv9k29cfibAeBrVC1Xuuw/640?wx_fmt=other&from=appmsg)
- 我们使用了两种不同的方法来发现野外的 Base44 应用程序，这帮助我们主动通知了几个易受攻击的客户。1  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXeKRxhZx3ozCdaoJiakYWmSJMQ6xOrYZmoficmDvXS8LgSFFr6edNjLsA/640?wx_fmt=other&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLnG6r47Txs74c0TWylREJXrPm3liaqtoyjl5vHKd7xCSGl6t2EHkyJg58kmIMThrTDD6ScYAibtS1Q/640?wx_fmt=other&from=appmsg)
- Vibe Coding 平台创造了新的攻击面，而传统安全框架可能无法充分应对。随着这些平台的不断发展和企业应用，安全社区、供应商和组织必须携手合作，构建强大的安全基础。  
- **披露时间表** 
- *   2025年7月9日 - Wix 确认已收到报告，并正在修复。  
