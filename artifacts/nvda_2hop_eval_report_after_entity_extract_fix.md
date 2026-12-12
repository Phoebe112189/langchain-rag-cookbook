# NVDA 2-hop 检索专项评估报告

- 生成时间: 2026-03-11T09:29:11.642501
- Neo4j: `neo4j://127.0.0.1:7687` / DB `nvda`

## 汇总
- 用例数: 6
- 平均 Hybrid Graph 命中: 2.3333
- 平均 2-hop 路径数: 26
- 2-hop 关系类型命中率: 0.8333
- 2-hop 目标命中率: 0.3333
- 2-hop source_file 覆盖率: 1.0

## 明细
### Q1
- Query: 英伟达和台积电在AI芯片供应链上的关键关系是什么？
- Seeds: NVDA, TSMC
- Hybrid graph hits: 2 / topk=6
- 2-hop paths: 24
- 2-hop rel hit: True
- 2-hop target hit: False
- 2-hop source coverage: 1.0

### Q2
- Query: NVDA与HBM相关公司之间的两跳关联有哪些？
- Seeds: NVDA
- Hybrid graph hits: 2 / topk=6
- 2-hop paths: 24
- 2-hop rel hit: True
- 2-hop target hit: False
- 2-hop source coverage: 1.0

### Q3
- Query: 英伟达评级和目标价变化在图谱里能否通过两跳关联看到？
- Seeds: NVDA
- Hybrid graph hits: 2 / topk=6
- 2-hop paths: 24
- 2-hop rel hit: True
- 2-hop target hit: False
- 2-hop source coverage: 1.0

### Q4
- Query: NVDA与数据中心需求驱动的两跳关系链路是什么？
- Seeds: NVDA
- Hybrid graph hits: 2 / topk=6
- 2-hop paths: 24
- 2-hop rel hit: True
- 2-hop target hit: True
- 2-hop source coverage: 1.0

### Q5
- Query: 英伟达与竞争对手在性能或成本维度上的两跳对比关系有哪些？
- Seeds: NVDA
- Hybrid graph hits: 4 / topk=6
- 2-hop paths: 24
- 2-hop rel hit: False
- 2-hop target hit: False
- 2-hop source coverage: 1.0

### Q6
- Query: NVDA与云厂商（微软、亚马逊、谷歌）的两跳生态关系如何？
- Seeds: AMZN, GOOGL, MSFT, NVDA
- Hybrid graph hits: 2 / topk=6
- 2-hop paths: 36
- 2-hop rel hit: True
- 2-hop target hit: True
- 2-hop source coverage: 1.0
