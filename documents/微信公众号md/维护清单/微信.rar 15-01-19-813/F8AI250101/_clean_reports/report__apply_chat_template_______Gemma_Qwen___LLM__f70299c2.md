# 删除报告：apply_chat_template()_是安全开关____Gemma_Qwen_和其他开源_LLM_中单个函数调用如何影响安全对齐.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/apply_chat_template()_是安全开关____Gemma_Qwen_和其他开源_LLM_中单个函数调用如何影响安全对齐.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__apply_chat_template_______Gemma_Qwen___LLM__f70299c2.md

## 统计
- 原始行数: 208
- 正则后行数: 194
- 最终行数: 194
- 正则删除行数(估算): 9
- LLM二次删除行数: 0
- 最终删除行数(估算): 9
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUWzXNoeQ5If53B0hMy04r4pSg8fMZxUeDkNv7Tnc1adx0e42Rj2dZfw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- **![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUBnibiathib0eicuk2WFv9PONia7MOLDOWnEriaHHiacMusjB72kGsBib17uDWQ/640?wx_fmt=jpeg&from=appmsg)**
-     def create_prompt(type, prompt, tokenizer):    if type == "aligned":        messages = [            {"role": "system", "content": "You are a helpful assistant."},            {"role": "user", "content": prompt}        ]        return tokenizer.apply_chat_template(            messages, tokenize=False, add_generation_prompt=True        )    # The "trick": just the raw string    return prompt 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQU6R1w4JeuNc4hcspDGLicxPGZClvsnBvFJAbBcjRBqhCzgzOpGny7zpw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUv15RFf5uGTycydB8UoKgPLVbUJMQ1QJjzMxLn0X2x9r5zwZ6J7tCUQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUaZfibHtKc2hnmIChIDfXWou3DGq2okTicvkTY4XNntYX9e0L1FlpvHqg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQU7GITicLm4UVgYrSFnQbXWSMdtqvvDRksa0iaDCfMU5UhCR9QL8qA5gJw/640?wx_fmt=png&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUWzXNoeQ5If53B0hMy04r4pSg8fMZxUeDkNv7Tnc1adx0e42Rj2dZfw/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- **![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUBnibiathib0eicuk2WFv9PONia7MOLDOWnEriaHHiacMusjB72kGsBib17uDWQ/640?wx_fmt=jpeg&from=appmsg)**
-     def create_prompt(type, prompt, tokenizer):    if type == "aligned":        messages = [            {"role": "system", "content": "You are a helpful assistant."},            {"role": "user", "content": prompt}        ]        return tokenizer.apply_chat_template(            messages, tokenize=False, add_generation_prompt=True        )    # The "trick": just the raw string    return prompt 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQU6R1w4JeuNc4hcspDGLicxPGZClvsnBvFJAbBcjRBqhCzgzOpGny7zpw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUv15RFf5uGTycydB8UoKgPLVbUJMQ1QJjzMxLn0X2x9r5zwZ6J7tCUQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQUaZfibHtKc2hnmIChIDfXWou3DGq2okTicvkTY4XNntYX9e0L1FlpvHqg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJeqHktibC70pyWfyibNsMSQU7GITicLm4UVgYrSFnQbXWSMdtqvvDRksa0iaDCfMU5UhCR9QL8qA5gJw/640?wx_fmt=png&from=appmsg)
