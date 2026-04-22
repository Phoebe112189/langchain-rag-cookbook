# 删除报告：如何高效地注入知识__大型语言模型预训练的知识注入缩放律.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/如何高效地注入知识__大型语言模型预训练的知识注入缩放律.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__doc__024291d6.md

## 统计
- 原始行数: 350
- 正则后行数: 314
- 最终行数: 314
- 正则删除行数(估算): 18
- LLM二次删除行数: 0
- 最终删除行数(估算): 18
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbubicJN7kPeS6t4nsSvykzKVOghq3NOJCmcV1adRO38Ggyg0FBFhdwwiaw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- Kangtao Lv, Haibin Chen, Yujin Yuan, Langming Liu,  
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbur5qwtjyCFSjmg04DgIIOd6Kqxq90H2rIXNibuiaEFbdiaXibbfibnZJlSWA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu8vaXNbbOylWwzxOVoNHyrHWQOTx5ag5c7Sj9Ao5zNU9vs8XSAwWhNA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuso5vsnQfk2ombHialia0grlcy1cTxbThzdtaiap804Kv9CC2GLI9OBEeQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuwTxC2ooPB6fEQ4kklXEj8sHH2S4A4jmcdIT0CQic0jGNs3AtP5nUcag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbunSlVpibzMjDzYeIkfCEgPwv7bdHjzas2NrCpMWARGicCYiaLOPXgtkaSA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuUtpathg6qzRibAuVBa8u30rP2fgjAmiczgj1dbFKbu3lP9PTc5vJUsAg/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbudfLibazRxZ4lYj76ricSibFUqlRJsmVrS391aS4Q1tK6zekbCXfHiaZTbw/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbum0ib6CFz8QgxjElyu0ksxKBSUibxibfvyCOAfuuMTQHyibOPJKcR7APyGw/640?wx_fmt=png&from=appmsg)
- 由于基础预训练的 LLM（没有指令对齐）对输入变化很敏感，甚至微小的句法变化也会导致不同的输出，He 等人（2024) ，我们采用了严格的评估策略。从C3数据集Dong等人的形式中汲取灵感。(2023)，我们将每个问题重新表述为多项选择题格式。一个真实答案对应于原始对象，而三个负面干扰项由 GPT-4 生成，以确保它们风格相似且具有等效的标记长度。所有选择选项均使用以下模板格式化：问题：<问题> 答案：<选项>。句子的困惑度 (PPL) 表明模型对该句子的熟悉程度——较低的 PPL 表示生成Gonen 等人 (2023);胡和周（2024)。在我们的模板中，由于<option>之前的所有标记都是相同的，因此每个句子（由同一个问题与不同的选项连接而成）的 PPL 有效地反映了模型生成该特定答案的倾向。我们计算每个选项的 PPL，并将 PPL 最低的选项指定为模型的响应。如果所选选项与真实对象匹配，则认为该知识已被记住。图1展示了一个基于 PPL 的评估示例 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu5lpamgfIG6s80k6LM2UiagGAYrTMIhLLoWm6mPwrgMsnUlgQibsNLskw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu7DZSu9FYIM2XJwumdDgwDMX835NiaMA3ibk9iaqK7Rj0R9Yvpdl0frSSw/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbudgu6hmgrAbRwUhNibTzz9m6sbIUYciazKlqVldsy2LhAiaEAjEPfDu9gA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu7d4HgKiceM0jxnmsp8QW6jHTnsuDWC7ErQlHa6RU6sq2Lp0UuYWxRTA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbunLibthNrROSSI85hdiawibXssyTZAretGleHYKcVf7LuBP2EZA3UAhOXw/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbubicJN7kPeS6t4nsSvykzKVOghq3NOJCmcV1adRO38Ggyg0FBFhdwwiaw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- Kangtao Lv, Haibin Chen, Yujin Yuan, Langming Liu,  
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbur5qwtjyCFSjmg04DgIIOd6Kqxq90H2rIXNibuiaEFbdiaXibbfibnZJlSWA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu8vaXNbbOylWwzxOVoNHyrHWQOTx5ag5c7Sj9Ao5zNU9vs8XSAwWhNA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuso5vsnQfk2ombHialia0grlcy1cTxbThzdtaiap804Kv9CC2GLI9OBEeQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuwTxC2ooPB6fEQ4kklXEj8sHH2S4A4jmcdIT0CQic0jGNs3AtP5nUcag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbunSlVpibzMjDzYeIkfCEgPwv7bdHjzas2NrCpMWARGicCYiaLOPXgtkaSA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbuUtpathg6qzRibAuVBa8u30rP2fgjAmiczgj1dbFKbu3lP9PTc5vJUsAg/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbudfLibazRxZ4lYj76ricSibFUqlRJsmVrS391aS4Q1tK6zekbCXfHiaZTbw/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbum0ib6CFz8QgxjElyu0ksxKBSUibxibfvyCOAfuuMTQHyibOPJKcR7APyGw/640?wx_fmt=png&from=appmsg)
- 由于基础预训练的 LLM（没有指令对齐）对输入变化很敏感，甚至微小的句法变化也会导致不同的输出，He 等人（2024) ，我们采用了严格的评估策略。从C3数据集Dong等人的形式中汲取灵感。(2023)，我们将每个问题重新表述为多项选择题格式。一个真实答案对应于原始对象，而三个负面干扰项由 GPT-4 生成，以确保它们风格相似且具有等效的标记长度。所有选择选项均使用以下模板格式化：问题：<问题> 答案：<选项>。句子的困惑度 (PPL) 表明模型对该句子的熟悉程度——较低的 PPL 表示生成Gonen 等人 (2023);胡和周（2024)。在我们的模板中，由于<option>之前的所有标记都是相同的，因此每个句子（由同一个问题与不同的选项连接而成）的 PPL 有效地反映了模型生成该特定答案的倾向。我们计算每个选项的 PPL，并将 PPL 最低的选项指定为模型的响应。如果所选选项与真实对象匹配，则认为该知识已被记住。图1展示了一个基于 PPL 的评估示例 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu5lpamgfIG6s80k6LM2UiagGAYrTMIhLLoWm6mPwrgMsnUlgQibsNLskw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu7DZSu9FYIM2XJwumdDgwDMX835NiaMA3ibk9iaqK7Rj0R9Yvpdl0frSSw/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbudgu6hmgrAbRwUhNibTzz9m6sbIUYciazKlqVldsy2LhAiaEAjEPfDu9gA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbu7d4HgKiceM0jxnmsp8QW6jHTnsuDWC7ErQlHa6RU6sq2Lp0UuYWxRTA/640?wx_fmt=png&from=appmsg)
- ![请参阅标题](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhIE5gqaDFXEVxHEXT1rWEbunLibthNrROSSI85hdiawibXssyTZAretGleHYKcVf7LuBP2EZA3UAhOXw/640?wx_fmt=png&from=appmsg)
