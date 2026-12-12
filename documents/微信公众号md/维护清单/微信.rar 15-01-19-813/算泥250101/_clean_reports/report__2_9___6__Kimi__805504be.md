# 删除报告：长上下文快2_9倍_解码快6倍_Kimi_用线性注意力实现性能与效率双突破.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/长上下文快2_9倍_解码快6倍_Kimi_用线性注意力实现性能与效率双突破.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/算泥250101/_clean_reports/report__2_9___6__Kimi__805504be.md

## 统计
- 原始行数: 213
- 正则后行数: 179
- 最终行数: 179
- 正则删除行数(估算): 22
- LLM二次删除行数: 0
- 最终删除行数(估算): 22
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsox7RJvMBUl1APL954GFaocHDY8ljkkOfAAibQHqRQicqpxzcXl5cyNj6CuV833Nuervk1ibB4Unlh4xQ/0?wx_fmt=jpeg)
- [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOR2Q9cGZGnib1sCuZy3wdpdib2zuah0xn2wbqUaWE92Fnz5HfvFFEa6KQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOzto1Nfnyh0DkZ9EcSNhKr2bdVXO3was8mO0wKz44B7Be8WDvjGKkiaw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOPCIlAzGYeEwBfYJhKeQ0ia5DDWRjLs3tCoE5Sd9v4lAW1nKUUPBicdibg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOAnVBEXypiajQXPw0aj8NDSOv3GFHb0sfxX9fbzkHBLYU9ftbWpmliclg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOQhpPb9faIfmhmicW05OibRJibXquvV3xwh9FbQGGNmjGInG1Ko7Wlvpibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO1Y693V1r53D9Aj2a7px3Q2nN2AF531wJYQuPNZzdbC5fQm8FNbTtzA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO26zFb6qxUlkxxs5H4K2KtVeV7AFSiaF3ZNkhvnL6QFngrKsL6d35LHA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO40YjK11XZd8aytgBY37bcUOY0HVYOOBzG80TNkWxOR4ttmArPFLvWg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOt9bo1RhohqOibib5aNRL06sgnAsKqaWsh5Yok5VTgAlJ3K4FOaz1WXgw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOHHPFQwhd4r3PNETfibM4FD6tr0Zkh5SGJFFXczZuKHDoEUWcahfNCxg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO0eSa5cEI2hsnYOP9ILiaCx91gNBj7BAjAsF09uzJjlFxkfBibRoHAhog/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOQCWeDeIfh5EpbXHMvrJKzkQrZw7Gt0icYzlcqp6RJibZOqDgk0RKB1iaA/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://huggingface.co/papers/2510.26692
- https://arxiv.org/pdf/2510.26692
- https://github.com/MoonshotAI/Kimi-Linear
- https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsox7RJvMBUl1APL954GFaocHDY8ljkkOfAAibQHqRQicqpxzcXl5cyNj6CuV833Nuervk1ibB4Unlh4xQ/0?wx_fmt=jpeg)
- [算泥](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOR2Q9cGZGnib1sCuZy3wdpdib2zuah0xn2wbqUaWE92Fnz5HfvFFEa6KQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOzto1Nfnyh0DkZ9EcSNhKr2bdVXO3was8mO0wKz44B7Be8WDvjGKkiaw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOPCIlAzGYeEwBfYJhKeQ0ia5DDWRjLs3tCoE5Sd9v4lAW1nKUUPBicdibg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOAnVBEXypiajQXPw0aj8NDSOv3GFHb0sfxX9fbzkHBLYU9ftbWpmliclg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOQhpPb9faIfmhmicW05OibRJibXquvV3xwh9FbQGGNmjGInG1Ko7Wlvpibw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO1Y693V1r53D9Aj2a7px3Q2nN2AF531wJYQuPNZzdbC5fQm8FNbTtzA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO26zFb6qxUlkxxs5H4K2KtVeV7AFSiaF3ZNkhvnL6QFngrKsL6d35LHA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO40YjK11XZd8aytgBY37bcUOY0HVYOOBzG80TNkWxOR4ttmArPFLvWg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOt9bo1RhohqOibib5aNRL06sgnAsKqaWsh5Yok5VTgAlJ3K4FOaz1WXgw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOHHPFQwhd4r3PNETfibM4FD6tr0Zkh5SGJFFXczZuKHDoEUWcahfNCxg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqO0eSa5cEI2hsnYOP9ILiaCx91gNBj7BAjAsF09uzJjlFxkfBibRoHAhog/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/sz_mmbiz_png/bVibMfbuuqMmYWooCqEibgQpM0KbCaYFqOQCWeDeIfh5EpbXHMvrJKzkQrZw7Gt0icYzlcqp6RJibZOqDgk0RKB1iaA/640?wx_fmt=png&from=appmsg)
- 参考资料：
- https://huggingface.co/papers/2510.26692
- https://arxiv.org/pdf/2510.26692
- https://github.com/MoonshotAI/Kimi-Linear
- https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Instruct
- ![](https://mmbiz.qpic.cn/mmbiz_png/FW3bYDODsoxop3F7iaYlwMlIyuFiaeB1Pd5smqpbJZ2UJduhzXp03RibPKeYjkN7xibFw6pXIpTYZibZfjszEVP1s3w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/FW3bYDODsozodDVq67I6Ntb5tZWFiawibwtYicrXagUQ8XUg4yU2wJArw8kqODLHDsnTLq7CaTLibcQ4eokj0aDB0Q/640?wx_fmt=jpeg&from=appmsg)
