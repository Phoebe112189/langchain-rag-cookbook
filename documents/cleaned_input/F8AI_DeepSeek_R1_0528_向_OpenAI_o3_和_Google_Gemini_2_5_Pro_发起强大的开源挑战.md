---
eid: b5811f9282d1
is_stale: false
matched_chains:
- alibaba
priority: 7
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:15'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0dj9EQ1NG3PzajbAvAIjuHD6IItdunTnru9Oca5ENROO4BvDImV3RcXww/0?wx_fmt=jpeg)

DeepSeek R1-0528 向 OpenAI o3 和 Google Gemini 2.5 Pro 发起强大的开源挑战
==============================================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djeotY0tIQ4GwSBw5dNFRfD5kh1ic4xQJPbRAk87J7KQSFQjZ8yvoib6Zw/640?wx_fmt=png&from=appmsg)

鲸鱼回来了。

今年1 月 20 日，DeepSeek 首次发布了热门开源推理 AI 模型 R1 ，震惊了全球AI 和商业界。如今，这家中国初创公司 DeepSeek（前身为香港知名量化分析公司 High-Flyer Capital Management 的子公司）发布了 DeepSeek-R1-0528，这是一次重大更新，使 DeepSeek 的免费开放模型在推理能力上与 OpenAI 的 o3 和 Google Gemini 2.5 Pro 等专有付费模型几乎持平。

此次更新旨在为数学、科学、商业和编程中的复杂推理任务提供更强大的性能，并为开发人员和研究人员提供增强的功能。

与其前身一样，DeepSeek-R1-0528 在宽松开放的 MIT 许可证下使用，支持商业用途并允许开发人员根据自己的需求定制模型。

开源模型权重可通过AI代码共享社区Hugging Face获取，并为本地部署或通过DeepSeek API集成的用户提供详细文档。

DeepSeek API 的现有用户将自动免费将其模型推理更新至 R1-0528。DeepSeek API 的当前费用为每 100 万个输入令牌 0.14 美元（正常时段，即晚上 8:30 至 12:30）（折扣时段降至 0.035 美元）。每 100 万个令牌的输出价格始终为 2.19 美元。

对于希望在本地运行该模型的用户，DeepSeek 已在其 GitHub 存储库上发布了详细的说明。该公司还鼓励社区通过其服务邮箱提供反馈和问题。

个人用户可以通过DeepSeek 的网站免费试用，但您需要提供电话号码或 Google 帐户访问权限才能登录。

增强推理和基准性能
---------

更新的核心是显著提高模型处理具有挑战性的推理任务的能力。

DeepSeek 在其 HuggingFace 的新模型卡中解释道，这些增强源于利用更多的计算资源并在训练后应用算法优化。这种方法已在各种基准测试中取得了显著的改进。

例如，在 AIME 2025 测试中，DeepSeek-R1-0528 的准确率从 70% 跃升至 87.5%，这表明更深层的推理过程现在平均每个问题有 23,000 个标记，而之前版本只有 12,000 个。

![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLXIQ3dgZlib2u28BlAcc0djO7SgmFuNZFu9W2xDxJic26IuD3Z3icr7Hca51fz2VgFDZnWEsoqCOZtg/640?wx_fmt=jpeg&from=appmsg)

编码性能也得到了提升，LiveCodeBench 数据集的准确率从 63.5% 提升至 73.3%。在要求严格的“人类的最后考试”中，性能提升了一倍多，从 8.5% 提升至 17.7%。

根据内部评估，这些进步使 DeepSeek-R1-0528 的性能更接近OpenAI 的 o3和Gemini 2.5 Pro等成熟模型——这两种模型要么有速率限制，要么需要付费订阅才能访问。

用户体验升级和新功能
----------

除了性能改进之外，DeepSeek-R1-0528 还引入了多项旨在增强用户体验的新功能。

此次更新增加了对 JSON 输出和函数调用的支持，这些功能可以让开发人员更轻松地将模型的功能集成到他们的应用程序和工作流程中。

前端功能也得到了改进，DeepSeek 表示这些变化将为用户创造更流畅、更高效的交互。

此外，模型的幻觉率已经降低，从而有助于实现更可靠和一致的输出。

一个值得注意的更新是引入了系统提示。与之前的版本不同，之前的版本需要在输出开始时输入一个特殊令牌才能激活“思考”模式，而这次更新则消除了这一需求，从而简化了开发人员的部署流程。

适合计算预算有限的用户的较小版本
----------------

除了发布此版本之外，DeepSeek 还将其思维链推理提炼为一个较小的版本，DeepSeek-R1-0528-Qwen3-8B，这应该可以帮助那些没有必要硬件来运行完整版本的企业决策者和开发人员

据报道，该精简版本在 AIME 2024 等任务上实现了开源模型中最先进的性能，比 Qwen3-8B 高出 10%，并与 Qwen3-235B 思维相匹配。

根据Modal的说法，以半精度（FP16）运行 80 亿参数的大型语言模型（LLM）需要大约 16 GB 的 GPU 内存，相当于每十亿个参数大约 2 GB。

因此，一块至少配备 16 GB VRAM 的高端 GPU（例如 NVIDIA RTX 3090 或 4090）足以运行 FP16 精度的 8B LLM。对于进一步量化的模型，可以使用配备 8-12 GB VRAM 的 GPU（例如 RTX 3060）。

DeepSeek 相信，这种提炼模型将对需要小规模模型的学术研究和工业应用有用。

人工智能开发人员和影响者的初步反应
-----------------

该更新已经引起了社交媒体上开发人员和爱好者的关注和赞扬。

Haider（又名“ @slow\_developer ”）在 X 上分享了 DeepSeek-R1-0528 的“编码能力令人难以置信”，并描述了它如何为一个单词评分系统挑战生成干净的代码和可运行的测试，并且两者在第一次尝试时就完美运行。据他所说，此前只有 o3 能够达到这样的性能。

与此同时，Lisan al Gaib 发帖称“DeepSeek 瞄准的是王者：o3 和 Gemini 2.5 Pro”，这反映出人们的共识，即新的更新使 DeepSeek 的模型更接近这些顶级表现者。

另一位 AI 新闻和谣言影响者Chubby评论说“DeepSeek 正在烹饪！”并强调新版本几乎与 o3 和 Gemini 2.5 Pro 相当。

Chubby 甚至推测，最新的 R1 更新可能表明 DeepSeek 正准备很快发布其期待已久且推测的“R2”前沿模型。

展望未来
----

DeepSeek-R1-0528 的发布彰显了 DeepSeek 致力于提供高性能开源模型的承诺，这些模型优先考虑推理能力和易用性。DeepSeek-R1-0528 将显著的基准性能提升与实用功能以及宽松的开源许可证相结合，使其成为开发者、研究人员和爱好者利用最新语言模型功能的宝贵工具。