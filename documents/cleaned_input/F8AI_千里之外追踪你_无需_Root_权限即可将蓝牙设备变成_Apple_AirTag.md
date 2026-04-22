---
eid: b379b5f71dde
is_stale: false
matched_chains:
- core:H100
- core:A100
- optical:LPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:16'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9YeOicG8s0VnpraoGKJS0sia6oiaibbTfdeg8OAzVcuTaWHBAMialTF5aSVQ/0?wx_fmt=jpeg)

千里之外追踪你！无需 Root 权限即可将蓝牙设备变成 Apple AirTag
========================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![攻击数十亿台设备](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9ibYK58r1hBqdyIG3BkVGVKZic79YdUBalwujHwLpoQnicrFkNUbAlmSaA/640?wx_fmt=png&from=appmsg)

  

远程攻击者可以利用此漏洞将您的设备（无论是台式机、智能手机还是智能手表）变成类似 AirTag 的追踪器，从而使攻击者能够追踪您的位置。它是如何工作的？全球有超过 15 亿部 iPhone 可以充当攻击者的免费追踪代理。

摘要
--

Apple 的“查找”网络利用了超过十亿台活跃的 Apple 设备，是世界上最大的设备定位网络。我们调查了滥用该网络来恶意跟踪蓝牙设备的可能性。我们提出了一种新颖的攻击方法_nRootTag_，它可以将计算机转变为可跟踪的“AirTag”，而无需 root 权限。这种攻击在几分钟内就取得了超过 90% 的成功率，成本仅为几美元。或者，可以构建彩虹表来立即搜索密钥。随后，它可以在几分钟内定位计算机，对用户隐私和安全构成重大风险。该攻击在 Linux、Windows 和 Android 系统上有效，可用于跟踪台式机、笔记本电脑、智能手机和 IoT 设备。我们的全面评估证明了 nRootTag 在各种场景中的有效性和效率。

查找我的离线查找概述
----------

![概述](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9LYKN0lIxkicaNOpYWwJyiadibFBpqTBZcEscx0RPfaPLPvzrmkVmbqia0Q/640?wx_fmt=jpeg&from=appmsg)

图中说明了“查找”离线查找的概览。 (1) 通过配对，AirTag 与所有者的设备共享公钥/私钥信息。 (2) 当 AirTag 与配对设备分离时，它会通过 BLE 广告（称为丢失消息）发布其公钥。 (3) 附近的 Apple 设备（称为发现者）会生成加密的位置报告，并将其与散列公钥一起发送到 Apple Cloud。 (4) Apple Cloud 允许任何人使用散列公钥检索相关位置报告，这些报告只能使用正确的私钥解密。 为了确保匿名性，发现者不会验证丢失消息是否从 Apple 设备发送。

nRootTag 的架构
------------

![模型树的大小](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9WqtLw8bwp5ibj0q0PejEnyoYHSibKqGqATQJTTHOjIGgy7O24uDUqBKA/640?wx_fmt=other&from=appmsg)

图中说明了我们设计的架构。（1）木马代码在要跟踪的计算机上运行。它检索广告地址，从我们的服务器获取匹配的公钥，然后发布丢失的消息。（2）服务器通过彩虹表查找或在线密钥搜索处理获取公钥的请求。（3）数据库系统包含密钥信息的彩虹表，为给定的广告地址提供相应的公钥/私钥对。（4）密钥生成和搜索有两个目的：它用于预先计算彩虹表，并被调用来动态搜索匹配的公钥/私钥对。最后，给定一个公钥，服务器使用其哈希值向 Apple Cloud 查询位置报告，然后使用私钥解密报告。

GPU 基准测试
--------

![ProbeX 概述](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKV6jLy4IicTJxrdQribib65y9GsLw8IqxgiaGJJaEZYWWzWldcZzIjLW1icUd9GicDBwsQElWuibWzcGPrw/640?wx_fmt=png&from=appmsg)

我们的研究考察了几款消费级 GPU，例如 RTX 3070、RTX 3080 和 RTX 4090，以及数据中心级 GPU，即 A100 (80GB) 和 H100 (80GB)。虽然 H100 实现了最高的密钥生成速度，但其高昂的成本使得 RTX 3080 成为更经济的性能选择。

  

Junming Chen, Xiaoyue Ma, Lannan Luo, Qiang Zeng