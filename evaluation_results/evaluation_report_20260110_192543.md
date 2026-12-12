# RAG 评估系统评估报告
生成时间: 2026-01-10 19:25:43
总测试数: 15

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 ⚠️ |
| context_recall | 0.500 ⚠️ |
| answer_relevancy | 0.500 ⚠️ |
| entity_match | 0.800 ✅ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | 根据摩根士丹利的报告，2026年全球内存行业（特别是DRAM）预计将出现超级周期的五个关键原因是什么... | 错误: ('Connection aborted.', ConnectionResetError(54, 'Connection reset by peer')) | 报告提出了五个原因：1) AI内存容量增加（由Rubin Ultra和新ASIC驱动）；2) HBM/eSSD相关的资本支出增加，而传统内存产能收缩；3) 洁净室空间有限，限制了晶圆产能扩张；4) 新... | ⚠️ 部分匹配 | 0.62 |
| 2 | 美光（MU）在2025年11月季度和2026年2月季度的销售增长指引是多少？这反映了行业怎样的趋势？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 美光对2025年11月季度的销售增长指引为环比增长21%，对2026年2月季度的销售增长指引为环比增长37%。这反映了DRAM市场在2025年末至2026年初的强劲增长趋势，与报告中提到的DRAM合约... | ❌ 差异较大 | 0.38 |
| 3 | 摩根大通对2026年美国互联网行业中的“MEGA CAP”公司亚马逊（AMZN）和 Alphabet... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 根据摩根大通的报告，对亚马逊（AMZN）的评级为“增持”（Overweight），目标价为305美元。对Alphabet（GOOGL）的评级为“增持”（Overweight），目标价为385美元。 | ❌ 差异较大 | 0.38 |
| 4 | 高盛对2026年美国GDP增长的预测是多少？与市场共识相比如何？主要驱动因素是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测2026年美国GDP增长为2.6%，高于市场共识的2.0%。主要驱动因素包括：关税影响减弱、减税带来的财政刺激，以及有利的金融条件。 | ⚠️ 部分匹配 | 0.62 |
| 5 | 在资本市场的2026年展望中，报告指出哪些类型的资产管理公司（股票代码涉及CG, BX, TPG, ... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 报告指出，在另类资产管理公司和传统资产管理公司中，CG、BX、TPG和KKR对资本市场敏感型收入的盈利敞口最大。这些公司总收入的30%到40%与资本市场活动（如并购、股权资本市场）相关。 | ❌ 差异较大 | 0.38 |
| 6 | 报告对海力士、三星和南亚科技的态度如何？并给出了什么操作建议？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 报告对海力士、三星和南亚科技持更加乐观的态度，并将它们的目标价（Price Objectives）上调至新高。 | ⚠️ 部分匹配 | 0.62 |
| 7 | 摩根士丹利在2026年展望中，对AI相关和非AI相关的半导体板块偏好如何？对逻辑和内存芯片的看法是什... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 摩根士丹利在2026年展望中，更偏好AI相关的半导体板块，而非AI相关板块。同时，报告认为无论是逻辑芯片还是内存芯片，都具有吸引力。 | ⚠️ 部分匹配 | 0.62 |
| 8 | 高盛预测2026年欧元区的经济增长率是多少？略高于共识的原因是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测2026年欧元区经济增长率为1.3%，略高于市场共识的1.2%。主要支撑因素是德国的财政扩张以及南欧（特别是西班牙）持续的经济强劲表现。 | ⚠️ 部分匹配 | 0.62 |
| 9 | 根据年末渠道检查，全球内存市场的三个关键要点是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 三个关键要点是：1) DRAM合约价格走强；2) 紧急订单增加；3) DRAM/NAND供应更加紧张。 | ⚠️ 部分匹配 | 0.62 |
| 10 | 高盛对2026年大多数发达经济体的核心通胀率有何预测？预计到2026年底将达到什么水平？主要推动因素... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测，尽管增长前景乐观，但到2026年底，大多数发达经济体的核心通胀率将接近2%。这主要得益于特殊因素的减弱以及生产率的提高。 | ⚠️ 部分匹配 | 0.62 |
| 11 | 在2026年资本市场展望中，报告预计哪些领域的活动复苏将获得动力？2025年全球已宣布的并购交易量同... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 报告预计并购（M&A）和股权资本市场（ECM）的活动复苏将获得动力。2025年，全球已宣布的并购交易量同比增长了超过40%。 | ⚠️ 部分匹配 | 0.62 |
| 12 | 报告提到，大多数一线OEM厂商已同意在2025年第四季度和2026年第一季度对常规DRAM价格进行怎... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 大多数一线OEM厂商已同意在2025年第四季度将常规DRAM价格环比提高30%以上，在2026年第一季度环比提高15%以上。 | ⚠️ 部分匹配 | 0.62 |
| 13 | 高盛对中国2025年的经济增长预测是多少？超出共识的原因是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测中国2025年经济增长率为4.8%，超出市场共识的4.5%。主要原因是强劲的工业部门抵消了房地产和国内服务业的疲软。 | ⚠️ 部分匹配 | 0.62 |
| 14 | 报告对2026年资本市场覆盖板块的整体看法是什么？认为哪类管理者提供了最引人注目的上行空间？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 报告对2026年资本市场覆盖板块持广泛积极（broadly constructive/positive）的看法。其中，另类资产管理公司和传统资产管理公司提供了最引人注目的上行空间。 | ⚠️ 部分匹配 | 0.62 |
| 15 | 推动2026-2027年DRAM超级周期的第一个原因是“AI内存容量增加”，这主要由什么产品或技术引... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | AI内存容量的增加主要由英伟达（NVDA）的Rubin Ultra平台和新的专用集成电路（ASICs）所引领。 | ⚠️ 部分匹配 | 0.62 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 美光（MU）在2025年11月季度和2026年2月季度的销售增长指引是多少？这反映了行业怎样的趋势？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[-0.0015611648559570312,-0.04669189453125,0.013763427734375,-0.01342010498046875,0.0222625732421875,0.0294952392578125,0.006519317626953125,-0.048614 ... (19071 characters truncated) ... 13134765625,0.019317626953125,-0.007694244384765625,-0.019439697265625,0.00141143798828125,-0.0304107666015625,0.0240325927734375,-0.058624267578125]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'MU'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
美光对2025年11月季度的销售增长指引为环比增长21%，对2026年2月季度的销售增长指引为环比增长37%。这反映了DRAM市场在2025年末至2026年初的强劲增长趋势，与报告中提到的DRAM合约价格大幅上涨（4Q25环比增30%+，1Q26环比增15%+）、紧急订单增加以及供应紧张的状况一致，预示着行业进入上行周期。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

### 失败案例 2

**问题**: 摩根大通对2026年美国互联网行业中的“MEGA CAP”公司亚马逊（AMZN）和 Alphabet（GOOGL）的评级及目标价分别是多少？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[-0.0273895263671875,-0.0182647705078125,0.0528564453125,-0.024566650390625,0.004230499267578125,0.033172607421875,-0.00795745849609375,-0.0654296875 ... (18944 characters truncated) ... 4204254150390625,0.0251007080078125,0.01910400390625,0.02093505859375,0.01538848876953125,-0.005062103271484375,0.045867919921875,-0.039093017578125]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'MEGA'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
根据摩根大通的报告，对亚马逊（AMZN）的评级为“增持”（Overweight），目标价为305美元。对Alphabet（GOOGL）的评级为“增持”（Overweight），目标价为385美元。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

### 失败案例 3

**问题**: 在资本市场的2026年展望中，报告指出哪些类型的资产管理公司（股票代码涉及CG, BX, TPG, KKR等）对资本市场相关收入的盈利敞口最大？这个比例范围是多少？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[0.023193359375,-0.02191162109375,0.07421875,0.00017523765563964844,0.051910400390625,0.022918701171875,-0.012481689453125,-0.035797119140625,0.03475 ... (19022 characters truncated) ... 6259765625,0.0186004638671875,-0.00180816650390625,0.040130615234375,0.00046825408935546875,-0.019439697265625,0.0287933349609375,-0.043609619140625]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'BX'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
报告指出，在另类资产管理公司和传统资产管理公司中，CG、BX、TPG和KKR对资本市场敏感型收入的盈利敞口最大。这些公司总收入的30%到40%与资本市场活动（如并购、股权资本市场）相关。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

