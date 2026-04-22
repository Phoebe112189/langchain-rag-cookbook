# 删除报告：文本转SQL的问题.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/文本转SQL的问题.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/trash_bin/_clean_reports/report__SQL__90c3554a.md

## 统计
- 原始行数: 90
- 正则后行数: 85
- 最终行数: 85
- 正则删除行数(估算): 33
- LLM二次删除行数: 0
- 最终删除行数(估算): 33
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLOoibsYbefokK3lK1yALiaiaNOPyRNfA7e8IwI8qJfbCGFhhNpLg6jtL310NCj8AcUVwsj3OVLiaVNEQ/0?wx_fmt=jpeg)
- [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLOoibsYbefokK3lK1yALiaiaNbsWSUfzLOavia4LYVQvQoYKSibylzibCOTMHUOcia1iaoLsCucPZgPRPTlA/640?wx_fmt=jpeg&from=appmsg)
- CREATE TABLE leads (   
-   facility INT64,   
-   sales\_id INT64,   
-   patient\_id INT64,   
-   source STRING,   
-   cost INT64,   
-   campaign\_effectiveness STRING,   
-   zip\_code INT64,   
-   lost\_reasons STRING,   
-   lead\_id INT64,   
-   status STRING,   
-   email STRING,   
-   initial\_contact\_date DATE,   
- \-- Question: What are the top 3 most common reasons for losing a patient?  
- \-- First potential answer produced around ~80% of the time  
- \-- filters for distinct patient\_id but not on status   
- SELECT lost\_reasons, COUNT(distinct patient\_id) AS number\_of\_patients\_lost   
- FROM \`leads\`   
- WHERE lost\_reasons IS NOT NULL   
- GROUP BY lost\_reasons   
- ORDER BY number\_of\_patients\_lost DESC   
- LIMIT 3  
- \-- Second potential answer produced around ~20% of the time  
- \-- Assumes a patient\_id can be lost multiple time and filters on status = 'Lost'   
- SELECT lost\_reasons, COUNT(patient\_id) AS number\_of\_patients\_lost  
- FROM \`leads\`  
- WHERE lost\_reasons IS NOT NULL AND status \= 'Lost'  
- GROUP BY lost\_reasons  
- ORDER BY number\_of\_patients\_lost DESC  

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLOoibsYbefokK3lK1yALiaiaNOPyRNfA7e8IwI8qJfbCGFhhNpLg6jtL310NCj8AcUVwsj3OVLiaVNEQ/0?wx_fmt=jpeg)
- [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLOoibsYbefokK3lK1yALiaiaNbsWSUfzLOavia4LYVQvQoYKSibylzibCOTMHUOcia1iaoLsCucPZgPRPTlA/640?wx_fmt=jpeg&from=appmsg)
- CREATE TABLE leads (   
-   facility INT64,   
-   sales\_id INT64,   
-   patient\_id INT64,   
-   source STRING,   
-   cost INT64,   
-   campaign\_effectiveness STRING,   
-   zip\_code INT64,   
-   lost\_reasons STRING,   
-   lead\_id INT64,   
-   status STRING,   
-   email STRING,   
-   initial\_contact\_date DATE,   
- \-- Question: What are the top 3 most common reasons for losing a patient?  
- \-- First potential answer produced around ~80% of the time  
- \-- filters for distinct patient\_id but not on status   
- SELECT lost\_reasons, COUNT(distinct patient\_id) AS number\_of\_patients\_lost   
- FROM \`leads\`   
- WHERE lost\_reasons IS NOT NULL   
- GROUP BY lost\_reasons   
- ORDER BY number\_of\_patients\_lost DESC   
- LIMIT 3  
- \-- Second potential answer produced around ~20% of the time  
- \-- Assumes a patient\_id can be lost multiple time and filters on status = 'Lost'   
- SELECT lost\_reasons, COUNT(patient\_id) AS number\_of\_patients\_lost  
- FROM \`leads\`  
- WHERE lost\_reasons IS NOT NULL AND status \= 'Lost'  
- GROUP BY lost\_reasons  
- ORDER BY number\_of\_patients\_lost DESC  
