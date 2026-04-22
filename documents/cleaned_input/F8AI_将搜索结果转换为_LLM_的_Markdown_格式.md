---
eid: a97c7550c0fa
is_stale: false
matched_chains:
- optical:CPO
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVmMsMKxpUfbw8q3rbMzEgnnpWdQjbphxZCIZJeuo4UsYwn8YuYgPsVjw/0?wx_fmt=jpeg)

将搜索结果转换为 LLM 的 Markdown 格式
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVm03ggibmnD8aoUrMZXmYvkericIHUvoasO2sQZuZ0b72XB4Vx4Hhs49tw/640?wx_fmt=other&from=appmsg)
------------------------------------------------------------------------------------------------------------------------------------------------------------

简介
--

本文将介绍如何将搜索结果转换为 Markdown 格式，以适用于大型语言模型 (LLM) 和其他应用程序。

Markdown 是一种轻量级标记语言，它提供了一种简单、易读的方式来使用纯文本语法格式化文本。

  

用例
--

Markdown 的简单、可读格式允许将原始网页数据转换为适用于不同用例的干净、可操作的信息：

1.  **LLM 培训：**生成问答数据集或自定义知识库。
2.  **内容聚合：**创建训练数据集或编译研究。
3.  **市场研究：**监控竞争对手或收集产品信息。

SerpApi
-------

SerpApi 是一家网络抓取公司，允许开发人员从各种搜索引擎（包括 Google、Bing、Yahoo、百度、Yandex 等）提取搜索引擎结果和数据。它提供了一种以编程方式访问搜索引擎数据的简单方法，而无需直接处理复杂的网络抓取。

本指南重点介绍 Google 搜索 API，但所讨论的概念和技术可以适用于 SerpApi 的其他 API。

Google 搜索 API
-------------

Google 搜索 API 可让开发者以编程方式从实时 Google 搜索中检索结构化 JSON 数据。主要优势包括：

*   **CAPTCHA 和浏览器自动化：**避免手动干预或 IP 阻止。
*   **结构化数据：**输出清晰且易于解析。
*   **全球和多语言支持：**以特定语言或地区进行搜索。
*   **可扩展性：**不间断地执行大量搜索。

入门
--

本节提供了使用 SerpApi 获取 Google 搜索结果、解析网页内容并将其转换为 Markdown 的完整代码示例。虽然此示例使用的是 Node.js (JavaScript)，但同样的原则也适用于其他语言。

###   

### 所需软件包

确保在你的 Node.js 项目中安装以下页面。

**SerpApi JavaScript：**使用 SerpApi 抓取并解析搜索引擎结果。获取来自 Google、Bing、百度、Yandex、Yahoo、Home Depot、eBay 等的搜索结果。

https://github.com/serpapi/serpapi-javascript

**Cheerio：**一个快速、灵活、优雅的库，用于解析和操作 HTML 和 XML。

https://github.com/cheeriojs/cheerio

**Turndown：**使用 JavaScript 将 HTML 转换为 Markdown。

https://github.com/mixmark-io/turndown

###   

### 导入包

首先，我们必须导入所有必需的包：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVmibVa6zMtsNKMJvf0FHnrZdrkg0wBttMNHiaZDonOARbRpKXKI55XqicTg/640?wx_fmt=png&from=appmsg)

  

获取搜索结果

该`fetchSearchResults`函数使用 SerpApi 的 Google Search API 检索搜索结果：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVm17YGb4eBvObeLuB9feeCTW48NCksiaL4DpicjS4R4qaWeUgKtfWQczOQ/640?wx_fmt=png&from=appmsg)

创建一个**.env**文件，包含您的 SerpApi 密钥，然后安装 dotenv 包。或者，`process.env.SERPAPI_KEY`如果您只是在本地运行脚本，则用您的 API 密钥替换该过程。

  

解析网页内容

该`parseUrl`函数获取给定 URL 的 HTML、清理它并将其转换为 Markdown：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVmAsF4reASNLtayZzx5sVyTsYZLTPtLNMW0POpKrBkIdgB6x6khvIAcw/640?wx_fmt=png&from=appmsg)

此功能通过删除脚本和广告等非必要元素来确保 Markdown 干净、可读。

###   

### 净化关键词

为了防止出现文件名问题，我们可以在文件名中使用关键字之前对其进行清理：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVmZAT3ibOSwJgib3dXSoeJmbqL6zpBtBvSwmJj2icPoVb1aroUVO3EE7OyA/640?wx_fmt=png&from=appmsg)

  

### 写入 Markdown

该函数将解析的内容写入Markdown文件，并使用sanitize函数设置文件的名称：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVmuibEdm0qyOZ5dZ2nT8YXEbTh8GnaVJM1CdnwJJLeeKXuAYbF4Uw1N2g/640?wx_fmt=png&from=appmsg)

  

主程序

主脚本调用该流程。将关键字数组更新为与您的用例相关的关键字：

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLpwU6lHcfibTIPiazM8SqRVmctwgMrzerNHtr1uiaibbpP4V82kxlrOwhfOjbpdLU2yiaelLZPRgKR2kA/640?wx_fmt=png&from=appmsg)

  

总结以上内容，我们：

*   **设置输出目录：**确保文件保存到适当的位置。
*   **获取并解析结果：**处理每个搜索结果 URL 以获取相关内容。
*   **错误处理：**防止整个过程因个别错误而失败。

###   

### 下一步

虽然上述内容应该可以帮助您入门，但您可能需要进一步配置 Cheerio 或 Turndown 来拨入您要抓取的部分。

您可以在此处找到上述代码的存储库：

https://github.com/NateSkiles/search-results-to-markdown

  

---

结论
--

SerpApi 简化了通过编程方法访问结构化搜索引擎数据的过程。通过利用基于代码的解决方案，开发人员可以高效地从搜索结果中提取网页并将其转换为可用格式，从而实现数据收集和分析。