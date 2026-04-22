# 删除报告：Anthropic_AI_workflow与agent怎么选_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/贝叶斯之美240101/Anthropic_AI_workflow与agent怎么选_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/贝叶斯之美240101/_clean_reports/report__Anthropic_AI_workflow_agent__81cd138f.md

## 统计
- 原始行数: 259
- 正则后行数: 238
- 最终行数: 238
- 正则删除行数(估算): 13
- LLM二次删除行数: 0
- 最终删除行数(估算): 13
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhAbfvt06m4PATZmaak7KwNK8HBwYjHaTILpQdoVcm1zABmOQricDRUUQ/0?wx_fmt=jpeg)
- 原创 BayesCrest BayesCrest [贝叶斯之美](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhVKTO2NeaDBGJz6NB2ic8jibib3aibwRePn1TTavEvQFFl0fcCCqzelE7wg/640?wx_fmt=png&from=appmsg)
- 1.  **提示链 (Prompt Chain)：将任务拆分为一系列子步骤，每个步骤的输出可作为下一个步骤的输入，中间还可插入编程检查或校验。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhM0E8gawnGfYmmib1BzjE6jbuUPicJx7xJcmWgLLjIjOIaibLsEmGof7pg/640?wx_fmt=other&from=appmsg)**
- 3.  **路由 (Routing)：对输入分类，并将其交给不同的后续处理流程或提示![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhunNFLEPzJgULRnj8rFnpQsCz5IAJK9FbamjWrzGjHblJ7I90TID2yA/640?wx_fmt=other&from=appmsg)客服场景中，识别“退款类问题”“技术支持类问题”等不同类型请求，分别进入不同的子流程。**
- 4.  **并行化 (Parallelization)：通过编程手段将任务拆分给多个 LLM 实例并行处理，并汇总结果。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhMbXH9uPsTFTcXDDuer6VschKOTt62IMOlTSgLMc4HePf4l104SbOeg/640?wx_fmt=other&from=appmsg)**
- 7.  **协调器 - 工作者 ：一个中央 LLM（“协调器”）会根据需要动态分解子任务，分配给不同“工作者”LLM，再将结果汇总。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhic4CP3TcgnuZPc0ictjpXB6YWBUANA9Nem44lG9eLIOFiaG74N7nfJ9HA/640?wx_fmt=other&from=appmsg)**
- 9.  **评估器 - 优化器 (Evaluator - Optimizer)：一个 LLM 负责生成初步答案，另一个 LLM 负责评估并提供改进反馈，二者在循环中迭代。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhhuP6HCqiaTaIozn0fSXnic4hGlwJkVINucc6Sm8FB8ClhFlnl8mIBh1A/640?wx_fmt=other&from=appmsg)**
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhstkKoX3LXkgcrE4vWCMk61EW0lYmXbzgQOA0iaiaKkhyJrt6D8V27zZw/640?wx_fmt=other&from=appmsg)Agent 更自主，能够在无明确固定路径的情况下，根据环境（工具调用结果、执行结果等）动态调整策略、多轮迭代。
- 11.  **[Salesforce：劳动力无限化与AI Agent模型](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484746&idx=1&sn=c09c33b1eb36cf2c43f66bbdb842103f&scene=21#wechat_redirect)**  
- 12.  **[聊聊AI应用落地最快的方案](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484716&idx=1&sn=d0c8279e6b1300935018202ff3ff94b3&scene=21#wechat_redirect)**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZdP2GVic08zibehic0rVsXKh2pXIkkTvh505rbut3gfowgsXqYkAiaxN9huibAbxO1icZV9zoyYEkQDEg/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhAbfvt06m4PATZmaak7KwNK8HBwYjHaTILpQdoVcm1zABmOQricDRUUQ/0?wx_fmt=jpeg)
- 原创 BayesCrest BayesCrest [贝叶斯之美](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhVKTO2NeaDBGJz6NB2ic8jibib3aibwRePn1TTavEvQFFl0fcCCqzelE7wg/640?wx_fmt=png&from=appmsg)
- 1.  **提示链 (Prompt Chain)：将任务拆分为一系列子步骤，每个步骤的输出可作为下一个步骤的输入，中间还可插入编程检查或校验。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhM0E8gawnGfYmmib1BzjE6jbuUPicJx7xJcmWgLLjIjOIaibLsEmGof7pg/640?wx_fmt=other&from=appmsg)**
- 3.  **路由 (Routing)：对输入分类，并将其交给不同的后续处理流程或提示![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhunNFLEPzJgULRnj8rFnpQsCz5IAJK9FbamjWrzGjHblJ7I90TID2yA/640?wx_fmt=other&from=appmsg)客服场景中，识别“退款类问题”“技术支持类问题”等不同类型请求，分别进入不同的子流程。**
- 4.  **并行化 (Parallelization)：通过编程手段将任务拆分给多个 LLM 实例并行处理，并汇总结果。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhMbXH9uPsTFTcXDDuer6VschKOTt62IMOlTSgLMc4HePf4l104SbOeg/640?wx_fmt=other&from=appmsg)**
- 7.  **协调器 - 工作者 ：一个中央 LLM（“协调器”）会根据需要动态分解子任务，分配给不同“工作者”LLM，再将结果汇总。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhic4CP3TcgnuZPc0ictjpXB6YWBUANA9Nem44lG9eLIOFiaG74N7nfJ9HA/640?wx_fmt=other&from=appmsg)**
- 9.  **评估器 - 优化器 (Evaluator - Optimizer)：一个 LLM 负责生成初步答案，另一个 LLM 负责评估并提供改进反馈，二者在循环中迭代。![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhhuP6HCqiaTaIozn0fSXnic4hGlwJkVINucc6Sm8FB8ClhFlnl8mIBh1A/640?wx_fmt=other&from=appmsg)**
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpRegeK4MrAhUmzA5DiaDcfmhstkKoX3LXkgcrE4vWCMk61EW0lYmXbzgQOA0iaiaKkhyJrt6D8V27zZw/640?wx_fmt=other&from=appmsg)Agent 更自主，能够在无明确固定路径的情况下，根据环境（工具调用结果、执行结果等）动态调整策略、多轮迭代。
- 11.  **[Salesforce：劳动力无限化与AI Agent模型](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484746&idx=1&sn=c09c33b1eb36cf2c43f66bbdb842103f&scene=21#wechat_redirect)**  
- 12.  **[聊聊AI应用落地最快的方案](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484716&idx=1&sn=d0c8279e6b1300935018202ff3ff94b3&scene=21#wechat_redirect)**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZdP2GVic08zibehic0rVsXKh2pXIkkTvh505rbut3gfowgsXqYkAiaxN9huibAbxO1icZV9zoyYEkQDEg/640?wx_fmt=png&from=appmsg)
