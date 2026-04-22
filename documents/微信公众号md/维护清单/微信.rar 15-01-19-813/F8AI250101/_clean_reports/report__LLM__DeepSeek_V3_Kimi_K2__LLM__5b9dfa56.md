# 删除报告：LLM_架构大比较从DeepSeek_V3到Kimi_K2_现代LLM架构设计概览.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/LLM_架构大比较从DeepSeek_V3到Kimi_K2_现代LLM架构设计概览.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__LLM__DeepSeek_V3_Kimi_K2__LLM__5b9dfa56.md

## 统计
- 原始行数: 469
- 正则后行数: 394
- 最终行数: 394
- 正则删除行数(估算): 28
- LLM二次删除行数: 0
- 最终删除行数(估算): 28
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibvIQywsuGOicIicCUB4DIOJic8Uia05cQ9bbicFTcCGfPLiaxkbNOcUdWAaFA/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaibc7Ng8EzS9xNCCMrbgiciaAs2q6zmwSvFWNUdSY1hGlMbA9fkJrY4yIibg/640?wx_fmt=jpeg&from=appmsg)图 1：本文涵盖的架构子集。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibgLZ9v8sId877iaApYa4ZxmD3tx6vVsMyzHcoVDEueZxZibL0GFGwmywg/640?wx_fmt=png&from=appmsg)图 2：MHA 与 GQA 的比较。此处，组大小为 2，其中两个查询共享一个键值对。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib1Fqs02mt4fCJlesfcSP44VoQManl3EdUjJAWlphIG3VTCmYUHZRgkQ/640?wx_fmt=jpeg&from=appmsg)图 3：MLA（用于 DeepSeek V3 和 R1）与常规 MHA 的比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib5UzlDQaKaZAcHKVAjRJLrL1icicq7ZUD4icIThZKXwCpH064gwzV1jqeQ/640?wx_fmt=jpeg&from=appmsg)图 4：DeepSeek-V2 论文中的注释表，https://arxiv.org/abs/2405.04434
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibEF7d8JECQre4uIRMfYc03Okouah6GE6WoN1QeQ8NINzGDvQc3iaYZtw/640?wx_fmt=jpeg&from=appmsg)图 5：DeepSeek V3/R1 中的混合专家 (MoE) 模块（右）与具有标准前馈块的 LLM（左）的比较图。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaibhu0ibpVmlWZGjTM5WndtpxdMIUCv8dibhGPpTyAfGicHmKFkiaCQ1daQ5Q/640?wx_fmt=jpeg&from=appmsg)图 6：来自“DeepSeekMoE：迈向混合专家语言模型中的终极专家专业化”的注释图，https://arxiv.org/abs/2401.06066
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibxayUbsA5lUCic1JdqMmKpB1X1qgfjj2I3G9Wso2kLlCytKIpnNibF6gg/640?wx_fmt=jpeg&from=appmsg)图 7：不同 LLM 的建模基准性能（越高越好）与预训练成本（FLOP；越低越好）的关系。此图来自 OLMo 2 论文（https://arxiv.org/abs/2501.00656），带注释。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibyRPU5wmaRtkw1H2zo9DByfSJVNdHWcrvX3tSt7UXxn8ETUzzwaR8DQ/640?wx_fmt=png&from=appmsg)图 8：后规范、前规范和 OLMo 2 后规范风格的比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibztVHCROoRR0nt2sR5UWfiacG5J0RXjplfHwB8iaJJJ0CtviaibhzveV3Bw/640?wx_fmt=jpeg&from=appmsg)图 9：该图显示了 Pre-Norm（如 GPT-2、Llama 3 和许多其他版本）与 OLMo 2 的 Post-Norm 风格的训练稳定性。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaibn8UmtOcEfOsic2FKiaLlehIiaPxF4Pn5QFoRHacib1T0OIaDlM2eNJGicJQ/640?wx_fmt=png&from=appmsg)图 10：Llama 3 和 OLMo 2 的架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibEXBqD1fBkIL9Eia2KoyK7YibmQZYMPxoouFfOG2ByBQAicgryrI2d8L4Q/640?wx_fmt=jpeg&from=appmsg)图 11：Gemma 3 论文（https://arxiv.org/abs/2503.19786）中的带注释的图表，展示了通过滑动窗口注意力机制实现的 KV 缓存内存节省。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibFTuVXej17Be8D7v2ujXz8UiabVywicZMCbqh50rvKT6Vh2D9bMrro6MA/640?wx_fmt=jpeg&from=appmsg)图 12：常规注意力（左）和滑动窗口注意力（右）的比较。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibdhPKhkP14SLvOqzkuNFUUPnEgVtK9W4xxU25oAwibPcbDxoYbn2zFlw/640?wx_fmt=png&from=appmsg)图 13：Gemma 3 论文（https://arxiv.org/abs/2503.19786）中的注释图，显示滑动窗口注意力对 LLM 生成的输出困惑度几乎没有影响。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib5TRjxJq7eW8E4GCUEczqUw8nJiaRD50OWVPnHMyCZStbU3SibXpiaNtlg/640?wx_fmt=png&from=appmsg)图 14：OLMo2 和 Gemma 3 之间的架构比较；请注意 Gemma 3 中的附加规范化层。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibKibSmsic5EMf1sK6EXFhLQ8CF1IoR1HOCVGicV8d5IWGicT7qIhicibibPicicg/640?wx_fmt=png&from=appmsg)图 15：来自 Google 的 Gemma 3n 博客（https://developers.googleblog.com/en/introducing-gemma-3n/）的带注释的图表，说明了 PLE 内存节省。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibUQblZ0JbueLsPsjD8xiblacKqcCia4eIxNIibxNe5I5SQsQl4Y0wuawmg/640?wx_fmt=jpeg&from=appmsg)图 16：Gemma 3 27B 和 Mistral 3.1 Small 24B 的架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib1t288xV0FbNrIEUVr3w9CKeOaIrfhmU2WthiaFuHd5T5NGcSBFAKI9A/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibaAw7mibZJLAUO5icUbkkk3r2cqdz91nSEfKwWy9JibT5g0Knn2QqbBTOA/640?wx_fmt=png&from=appmsg)图 18：Qwen3 0.6B 和 Llama 3 1B 之间的架构比较；请注意，Qwen3 是一种更深的架构，具有更多的层，而 Llama 3 是一种更宽的架构，具有更多的注意力头。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib6DOUcwkaI1H8xbF0E0SpQlmlAJjheOj2bPA9iccMcGnPWZl91PjQzYA/640?wx_fmt=jpeg&from=appmsg)图 19：DeepSeek-V3 和 Qwen3 235B-A22B 的架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib3Hhkdr21q0br7W0FkUATyx9WLeEUhdiaB6YC8UicpRdg1qEsMh4ibW5jg/640?wx_fmt=jpeg&from=appmsg)图 20：来自 SmolLM3 公告帖 https://huggingface.co/blog/smollm3 的注释图，将 SmolLM3 的胜率与 Qwen3 1.7B 和 4B 以及 Llama 3 3B 和 Gemma 3 4B 进行了比较。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibGOojsEgEqIMibcVUF6jfORia06AmkfmT0QCvQjCfrASHibYGjqF2D6KGQ/640?wx_fmt=png&from=appmsg)图 21：Qwen3 4B 和 SmolLM3 3B 的并排架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibibArtpvWV5cudcJxI7T9VE2vL5IbGxVUMTnkmHTQkTUdVFA4XKK7tsw/640?wx_fmt=jpeg&from=appmsg)图 22：来自我的《从头开始构建大型语言模型》一书（https://www.amazon.com/Build-Large-Language-Model-Scratch/dp/1633437167）的修改图，展示了绝对位置嵌入。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibIqsTGmdjxibo6pJQCYsIn6DDCiaIUBkSCEm8xWlS7YVKVyibGMiczhST0A/640?wx_fmt=jpeg&from=appmsg)图 23：NoPE 论文（https://arxiv.org/abs/2305.19466）中的注释图，显示 NoPE 具有更好的长度泛化能力。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib2BTGYAJoIpib7ziahHc9FwJWTpOicibibtxxH71Gq2HMGvCm421pUfHw8uw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib4vZ916yESXjWKGbeU4FtPVmpzhiakwaBoguibYj0M27AQANZOibVyOCIw/640?wx_fmt=jpeg&from=appmsg)图 25：DeepSeek V3 和 Kimi K2 的架构比较。

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibvIQywsuGOicIicCUB4DIOJic8Uia05cQ9bbicFTcCGfPLiaxkbNOcUdWAaFA/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaibc7Ng8EzS9xNCCMrbgiciaAs2q6zmwSvFWNUdSY1hGlMbA9fkJrY4yIibg/640?wx_fmt=jpeg&from=appmsg)图 1：本文涵盖的架构子集。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibgLZ9v8sId877iaApYa4ZxmD3tx6vVsMyzHcoVDEueZxZibL0GFGwmywg/640?wx_fmt=png&from=appmsg)图 2：MHA 与 GQA 的比较。此处，组大小为 2，其中两个查询共享一个键值对。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib1Fqs02mt4fCJlesfcSP44VoQManl3EdUjJAWlphIG3VTCmYUHZRgkQ/640?wx_fmt=jpeg&from=appmsg)图 3：MLA（用于 DeepSeek V3 和 R1）与常规 MHA 的比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib5UzlDQaKaZAcHKVAjRJLrL1icicq7ZUD4icIThZKXwCpH064gwzV1jqeQ/640?wx_fmt=jpeg&from=appmsg)图 4：DeepSeek-V2 论文中的注释表，https://arxiv.org/abs/2405.04434
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibEF7d8JECQre4uIRMfYc03Okouah6GE6WoN1QeQ8NINzGDvQc3iaYZtw/640?wx_fmt=jpeg&from=appmsg)图 5：DeepSeek V3/R1 中的混合专家 (MoE) 模块（右）与具有标准前馈块的 LLM（左）的比较图。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaibhu0ibpVmlWZGjTM5WndtpxdMIUCv8dibhGPpTyAfGicHmKFkiaCQ1daQ5Q/640?wx_fmt=jpeg&from=appmsg)图 6：来自“DeepSeekMoE：迈向混合专家语言模型中的终极专家专业化”的注释图，https://arxiv.org/abs/2401.06066
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibxayUbsA5lUCic1JdqMmKpB1X1qgfjj2I3G9Wso2kLlCytKIpnNibF6gg/640?wx_fmt=jpeg&from=appmsg)图 7：不同 LLM 的建模基准性能（越高越好）与预训练成本（FLOP；越低越好）的关系。此图来自 OLMo 2 论文（https://arxiv.org/abs/2501.00656），带注释。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibyRPU5wmaRtkw1H2zo9DByfSJVNdHWcrvX3tSt7UXxn8ETUzzwaR8DQ/640?wx_fmt=png&from=appmsg)图 8：后规范、前规范和 OLMo 2 后规范风格的比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibztVHCROoRR0nt2sR5UWfiacG5J0RXjplfHwB8iaJJJ0CtviaibhzveV3Bw/640?wx_fmt=jpeg&from=appmsg)图 9：该图显示了 Pre-Norm（如 GPT-2、Llama 3 和许多其他版本）与 OLMo 2 的 Post-Norm 风格的训练稳定性。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaibn8UmtOcEfOsic2FKiaLlehIiaPxF4Pn5QFoRHacib1T0OIaDlM2eNJGicJQ/640?wx_fmt=png&from=appmsg)图 10：Llama 3 和 OLMo 2 的架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibEXBqD1fBkIL9Eia2KoyK7YibmQZYMPxoouFfOG2ByBQAicgryrI2d8L4Q/640?wx_fmt=jpeg&from=appmsg)图 11：Gemma 3 论文（https://arxiv.org/abs/2503.19786）中的带注释的图表，展示了通过滑动窗口注意力机制实现的 KV 缓存内存节省。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibFTuVXej17Be8D7v2ujXz8UiabVywicZMCbqh50rvKT6Vh2D9bMrro6MA/640?wx_fmt=jpeg&from=appmsg)图 12：常规注意力（左）和滑动窗口注意力（右）的比较。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibdhPKhkP14SLvOqzkuNFUUPnEgVtK9W4xxU25oAwibPcbDxoYbn2zFlw/640?wx_fmt=png&from=appmsg)图 13：Gemma 3 论文（https://arxiv.org/abs/2503.19786）中的注释图，显示滑动窗口注意力对 LLM 生成的输出困惑度几乎没有影响。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib5TRjxJq7eW8E4GCUEczqUw8nJiaRD50OWVPnHMyCZStbU3SibXpiaNtlg/640?wx_fmt=png&from=appmsg)图 14：OLMo2 和 Gemma 3 之间的架构比较；请注意 Gemma 3 中的附加规范化层。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibKibSmsic5EMf1sK6EXFhLQ8CF1IoR1HOCVGicV8d5IWGicT7qIhicibibPicicg/640?wx_fmt=png&from=appmsg)图 15：来自 Google 的 Gemma 3n 博客（https://developers.googleblog.com/en/introducing-gemma-3n/）的带注释的图表，说明了 PLE 内存节省。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibUQblZ0JbueLsPsjD8xiblacKqcCia4eIxNIibxNe5I5SQsQl4Y0wuawmg/640?wx_fmt=jpeg&from=appmsg)图 16：Gemma 3 27B 和 Mistral 3.1 Small 24B 的架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib1t288xV0FbNrIEUVr3w9CKeOaIrfhmU2WthiaFuHd5T5NGcSBFAKI9A/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibaAw7mibZJLAUO5icUbkkk3r2cqdz91nSEfKwWy9JibT5g0Knn2QqbBTOA/640?wx_fmt=png&from=appmsg)图 18：Qwen3 0.6B 和 Llama 3 1B 之间的架构比较；请注意，Qwen3 是一种更深的架构，具有更多的层，而 Llama 3 是一种更宽的架构，具有更多的注意力头。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib6DOUcwkaI1H8xbF0E0SpQlmlAJjheOj2bPA9iccMcGnPWZl91PjQzYA/640?wx_fmt=jpeg&from=appmsg)图 19：DeepSeek-V3 和 Qwen3 235B-A22B 的架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib3Hhkdr21q0br7W0FkUATyx9WLeEUhdiaB6YC8UicpRdg1qEsMh4ibW5jg/640?wx_fmt=jpeg&from=appmsg)图 20：来自 SmolLM3 公告帖 https://huggingface.co/blog/smollm3 的注释图，将 SmolLM3 的胜率与 Qwen3 1.7B 和 4B 以及 Llama 3 3B 和 Gemma 3 4B 进行了比较。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibGOojsEgEqIMibcVUF6jfORia06AmkfmT0QCvQjCfrASHibYGjqF2D6KGQ/640?wx_fmt=png&from=appmsg)图 21：Qwen3 4B 和 SmolLM3 3B 的并排架构比较。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibibArtpvWV5cudcJxI7T9VE2vL5IbGxVUMTnkmHTQkTUdVFA4XKK7tsw/640?wx_fmt=jpeg&from=appmsg)图 22：来自我的《从头开始构建大型语言模型》一书（https://www.amazon.com/Build-Large-Language-Model-Scratch/dp/1633437167）的修改图，展示了绝对位置嵌入。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8UiaibIqsTGmdjxibo6pJQCYsIn6DDCiaIUBkSCEm8xWlS7YVKVyibGMiczhST0A/640?wx_fmt=jpeg&from=appmsg)图 23：NoPE 论文（https://arxiv.org/abs/2305.19466）中的注释图，显示 NoPE 具有更好的长度泛化能力。
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib2BTGYAJoIpib7ziahHc9FwJWTpOicibibtxxH71Gq2HMGvCm421pUfHw8uw/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIh9KPXRgmgF8iaMuwlm8Uiaib4vZ916yESXjWKGbeU4FtPVmpzhiakwaBoguibYj0M27AQANZOibVyOCIw/640?wx_fmt=jpeg&from=appmsg)图 25：DeepSeek V3 和 Kimi K2 的架构比较。
