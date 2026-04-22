# 删除报告：LLM_RL_CoT_chatGPT_o1逻辑增强的三大法宝_.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/贝叶斯之美240101/LLM_RL_CoT_chatGPT_o1逻辑增强的三大法宝_.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/贝叶斯之美240101/_clean_reports/report__LLM_RL_CoT_chatGPT_o1__0d9b701e.md

## 统计
- 原始行数: 374
- 正则后行数: 359
- 最终行数: 359
- 正则删除行数(估算): 24
- LLM二次删除行数: 0
- 最终删除行数(估算): 24
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IXZgpWk2ziau0PedtfspQXOW1MmzNbc3DhEzxzD9M8jbN5vGA7rzRewg/0?wx_fmt=jpeg)
- 原创 BayesCrest BayesCrest [贝叶斯之美](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IFB6QqcpCJmEEpuv0hbK9tHw691J1ibMAQPLz57kjLZfGS0x15BUicagg/640?wx_fmt=other&from=appmsg)
- **怎么增强大模型的逻辑推理能力，让大模型在实际的生产环境中发光发热，其实尤为迫切。**因为产业界已经投入了巨额的AI capex，但是AI的产出端迟迟未能起量，ROI更是算都算不过来，市场迫切需求看到更多的AI场景，但我前期也分析了很多次，AI应用是远比云计算复杂度更高的应用生态，云计算只是工作负载的形式转变，AI应用在云的基础上还需要加入一层大模型，而大模型当前还不稳定，所以，能快速放量吗？  
- **以知识图谱为例，产业界已经跑了很多成功案例出来：**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3ImJrX74ZbvFrRa72qHHgQdzzjjELO4uvzqNicHA578ay1Om83vj5B4qQ/640?wx_fmt=png&from=appmsg)
- _**NOW在利用AI LLM时，与知识图谱进行深度融合，核心也是在于利用知识图谱来增强大模型的推理能力，从而在实际生产环境里面大规模应用，结合知识图谱的推理约束，大模型的结果能更加准确且符合逻辑，而这恰恰是产业所需要的。**_  
- **在数据环节，NOW通过知识图谱（Knowledge Graph） 收集并组织来自不同数据源的知识和信息，以结构化的方式展示数据之间的关系。**这为智能工作流提供了丰富的数据基础。 知识图谱帮助理解和关联不同数据点，提供上下文和背景信息，以支持更准确的逻辑推理与AI决策。 
- **通过利用大语言模型与知识图谱**，NOW AI利用人工智能和机器学习技术，对知识图谱中的数据进行分析和处理，生成有价值的洞察和预测。 通过自然语言处理（NLP）、机器学习（ML）和其他AI技术，NOW AI能够自动化处理复杂任务，提升决策效率和准确性。 
- 有了前面两者的支持，ServiceNow就能实现更为智能的工作流。通过智能工作流，企业可以自动化日常任务，减少人为干预，提升整体运营效率。 我们可以自动化处理繁琐的任务，减少人为错误和时间浪费。 也可以，通过AI提供的数据洞察和预测，支持更明智的业务决策。 且知识图谱和AI模型可以根据业务需求进行调整和扩展，适应不同场景和行业。 
- **—  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/pkWC42uvwknkBf6vnSIdHvYdF3xoZafMOSANo1IS0EUx8PJbkLDiae8R2Y3iac8jibmIicB3Mk1ibxLwppR124Hia0fQ/640?wx_fmt=jpeg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- **—  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IeLrOmdLcHz0yLMZ2W3iaxu9uYffZBbneiaARqhqRgLUSn0iciaDSCEu7uQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IdDh3zDz56aF8Gwwj4gXspl5M1iabriccJHBRiaApNJMEFQP57zjDRnQqw/640?wx_fmt=png&from=appmsg)
- **而这其中创新的核心在于RL与COT的深度结合：**  
- **写在结尾**  
- 2.  [AI的分歧时刻是什么？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484510&idx=1&sn=2da043ed25fe6df2500c50eaba24a63e&chksm=fd9fa970cae82066e1e55d918e83eadecca947603f715b4bbd0f7e3380c0c3ca2a304b854f12&scene=21#wechat_redirect)  
- 3.  [大规模裁员？不，AI正推动企业招聘！](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484490&idx=1&sn=bd02e3149ba1eb786c91cb2d755410ea&chksm=fd9fa964cae82072657834e9c63a75f8002df33bb2f4c3a6e460e8f5ad3af25be6132df2f131&scene=21#wechat_redirect)**[](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484490&idx=1&sn=bd02e3149ba1eb786c91cb2d755410ea&chksm=fd9fa964cae82072657834e9c63a75f8002df33bb2f4c3a6e460e8f5ad3af25be6132df2f131&scene=21#wechat_redirect)  
- 4.  [英伟达史上最重要财报Miss，确认顶部？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484442&idx=1&sn=1956134e482a07cd2cff15db3f677eb3&chksm=fd9fa934cae82022b9f376437b103b8f29ce8f4c70c120418b18c71d968d75479fe63651c097&scene=21#wechat_redirect)  
- 5.  [10万亿美金薪酬支出将因"AI+咖啡"而迎来巨变？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484431&idx=1&sn=7f6921f787d4fb658230845faa7c7eea&chksm=fd9fa921cae820371ff6aba66dfbc95061bd8fe8df3de26b37baecbec454a47755137139b684&scene=21#wechat_redirect)  
- 6.  [从杰文斯悖论看生成式AI最大的机会](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484417&idx=1&sn=0bc3e340b5799281b301d9aea3a24944&chksm=fd9fa92fcae820396418f99cc2ee13eed6dc0c946e33711a936194333590ecf2d9c62a2ce15d&scene=21#wechat_redirect)  
-  **BayesCrest** 

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IXZgpWk2ziau0PedtfspQXOW1MmzNbc3DhEzxzD9M8jbN5vGA7rzRewg/0?wx_fmt=jpeg)
- 原创 BayesCrest BayesCrest [贝叶斯之美](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IFB6QqcpCJmEEpuv0hbK9tHw691J1ibMAQPLz57kjLZfGS0x15BUicagg/640?wx_fmt=other&from=appmsg)
- **怎么增强大模型的逻辑推理能力，让大模型在实际的生产环境中发光发热，其实尤为迫切。**因为产业界已经投入了巨额的AI capex，但是AI的产出端迟迟未能起量，ROI更是算都算不过来，市场迫切需求看到更多的AI场景，但我前期也分析了很多次，AI应用是远比云计算复杂度更高的应用生态，云计算只是工作负载的形式转变，AI应用在云的基础上还需要加入一层大模型，而大模型当前还不稳定，所以，能快速放量吗？  
- **以知识图谱为例，产业界已经跑了很多成功案例出来：**  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3ImJrX74ZbvFrRa72qHHgQdzzjjELO4uvzqNicHA578ay1Om83vj5B4qQ/640?wx_fmt=png&from=appmsg)
- _**NOW在利用AI LLM时，与知识图谱进行深度融合，核心也是在于利用知识图谱来增强大模型的推理能力，从而在实际生产环境里面大规模应用，结合知识图谱的推理约束，大模型的结果能更加准确且符合逻辑，而这恰恰是产业所需要的。**_  
- **在数据环节，NOW通过知识图谱（Knowledge Graph） 收集并组织来自不同数据源的知识和信息，以结构化的方式展示数据之间的关系。**这为智能工作流提供了丰富的数据基础。 知识图谱帮助理解和关联不同数据点，提供上下文和背景信息，以支持更准确的逻辑推理与AI决策。 
- **通过利用大语言模型与知识图谱**，NOW AI利用人工智能和机器学习技术，对知识图谱中的数据进行分析和处理，生成有价值的洞察和预测。 通过自然语言处理（NLP）、机器学习（ML）和其他AI技术，NOW AI能够自动化处理复杂任务，提升决策效率和准确性。 
- 有了前面两者的支持，ServiceNow就能实现更为智能的工作流。通过智能工作流，企业可以自动化日常任务，减少人为干预，提升整体运营效率。 我们可以自动化处理繁琐的任务，减少人为错误和时间浪费。 也可以，通过AI提供的数据洞察和预测，支持更明智的业务决策。 且知识图谱和AI模型可以根据业务需求进行调整和扩展，适应不同场景和行业。 
- **—  
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/pkWC42uvwknkBf6vnSIdHvYdF3xoZafMOSANo1IS0EUx8PJbkLDiae8R2Y3iac8jibmIicB3Mk1ibxLwppR124Hia0fQ/640?wx_fmt=jpeg&tp=wxpic&wxfrom=5&wx_lazy=1&wx_co=1)
- **—  
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IeLrOmdLcHz0yLMZ2W3iaxu9uYffZBbneiaARqhqRgLUSn0iciaDSCEu7uQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/jOC7NbgbJpTZBicuS11sFHsjWNiaBjKQ3IdDh3zDz56aF8Gwwj4gXspl5M1iabriccJHBRiaApNJMEFQP57zjDRnQqw/640?wx_fmt=png&from=appmsg)
- **而这其中创新的核心在于RL与COT的深度结合：**  
- **写在结尾**  
- 2.  [AI的分歧时刻是什么？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484510&idx=1&sn=2da043ed25fe6df2500c50eaba24a63e&chksm=fd9fa970cae82066e1e55d918e83eadecca947603f715b4bbd0f7e3380c0c3ca2a304b854f12&scene=21#wechat_redirect)  
- 3.  [大规模裁员？不，AI正推动企业招聘！](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484490&idx=1&sn=bd02e3149ba1eb786c91cb2d755410ea&chksm=fd9fa964cae82072657834e9c63a75f8002df33bb2f4c3a6e460e8f5ad3af25be6132df2f131&scene=21#wechat_redirect)**[](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484490&idx=1&sn=bd02e3149ba1eb786c91cb2d755410ea&chksm=fd9fa964cae82072657834e9c63a75f8002df33bb2f4c3a6e460e8f5ad3af25be6132df2f131&scene=21#wechat_redirect)  
- 4.  [英伟达史上最重要财报Miss，确认顶部？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484442&idx=1&sn=1956134e482a07cd2cff15db3f677eb3&chksm=fd9fa934cae82022b9f376437b103b8f29ce8f4c70c120418b18c71d968d75479fe63651c097&scene=21#wechat_redirect)  
- 5.  [10万亿美金薪酬支出将因"AI+咖啡"而迎来巨变？](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484431&idx=1&sn=7f6921f787d4fb658230845faa7c7eea&chksm=fd9fa921cae820371ff6aba66dfbc95061bd8fe8df3de26b37baecbec454a47755137139b684&scene=21#wechat_redirect)  
- 6.  [从杰文斯悖论看生成式AI最大的机会](https://mp.weixin.qq.com/s?__biz=MzU4NDEwNTAyNQ==&mid=2247484417&idx=1&sn=0bc3e340b5799281b301d9aea3a24944&chksm=fd9fa92fcae820396418f99cc2ee13eed6dc0c946e33711a936194333590ecf2d9c62a2ce15d&scene=21#wechat_redirect)  
-  **BayesCrest** 
