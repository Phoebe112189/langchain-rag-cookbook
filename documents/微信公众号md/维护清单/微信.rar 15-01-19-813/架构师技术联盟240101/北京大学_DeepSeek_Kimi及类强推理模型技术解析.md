
北京大学：DeepSeek、Kimi及类强推理模型技术解析
=============================


本文转自“[**北京大学：DeepSeek-R1、Kimi 1.5及类强推理模型开发解析**](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247528213&idx=1&sn=16c7b4c5a2245d410722dcfe558e0b26&scene=21#wechat_redirect)”，DeepSeek共研发开源十余款模型，目前最受关注的有V3对话模型和R1推理模型，分别于2024年12月26日和2025年1月20日先后发布。从反映关注度的微信指数上可以看出，两次模型发布都造成了后续DeepSeek关注度的飙升，12月28日DeepSeek指数达到约6000万，1月31日达9.8亿。

R1：是基于强化学习训练的推理模型，专注于代码生成和复杂数学问题解决，推理能力通过蒸馏技术可迁移至小型模型。

关于DeepSeek技术分析，北京大学此前分享过“[北京大学：DeepSeek与AIGC应用（研讨版）](https://mp.weixin.qq.com/s?__biz=MzUzMzY1NTkwOQ==&mid=2247527352&idx=1&sn=395135d55ee1e9d87946b7208d14164c&scene=21#wechat_redirect)”，“北京大学：DeepSeek与AIGC应用（研讨版）”，“北京大学：DeepSeek原理和落地应用（研讨版）”。今天，给大家分享另一份DeepSeek技术大餐，“北京大学：DeepSeek-R1、Kimi 1.5及类强推理模型开发解析”。
