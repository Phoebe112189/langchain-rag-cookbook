# RAG 评估系统评估报告
生成时间: 2026-01-10 19:42:02
总测试数: 15

## 📊 平均分数

| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 ⚠️ |
| context_recall | 0.500 ⚠️ |
| answer_relevancy | 0.500 ⚠️ |
| entity_match | 0.667 ⚠️ |

## 📋 详细评估结果

| # | 问题 | 实际回答 | 参考答案 | 差异分析 | 分数 |
|---|------|----------|----------|----------|------|
| 1 | 根据摩根士丹利的报告，2026年全球内存行业（特别是DRAM）预计将出现超级周期的五个主要原因是什么... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 报告列出了五个主要原因：1) AI内存容量增加（由Rubin Ultra和新ASIC驱动）；2) 以HBM/eSSD为中心的资本支出增加，而传统内存产能收缩；3) 扩大晶圆产能的洁净室空间有限；4) ... | ⚠️ 部分匹配 | 0.62 |
| 2 | 美光（MU）对2026财年第二季度（截至2026年2月）的营收环比增长指引是多少？这一指引与行业渠道... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 美光（MU）给出的2026财年第二季度（Feb-26 quarter）销售指引为环比增长37%。这与渠道检查发现的大多数一线OEM厂商已同意在2025年第四季度和2026年第一季度将常规DRAM价格分... | ❌ 差异较大 | 0.38 |
| 3 | 摩根大通（J.P. Morgan）对亚马逊（AMZN）和 Alphabet（GOOGL）在2026年... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 根据摩根大通的报告，其对亚马逊（AMZN）的评级为“增持”（Overweight，图中“C”可能代表增持），股价目标为305美元。对Alphabet（GOOGL）的评级也为“增持”（图中“C”），股价... | ❌ 差异较大 | 0.38 |
| 4 | 高盛（Goldman Sachs）对2026年美国GDP增长的预测是多少？与市场共识相比如何？主要的... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测2026年美国GDP增长为2.6%，高于市场共识的2.0%。主要的增长驱动力包括：关税影响减弱、减税带来的财政刺激，以及支持性的金融条件。 | ❌ 差异较大 | 0.38 |
| 5 | 在2025年底的渠道检查中，关于全球内存市场的三个关键发现是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 三个关键发现是：1) DRAM合同价格走强；2) 紧急订单增加；3) DRAM/NAND供应趋紧。 | ⚠️ 部分匹配 | 0.62 |
| 6 | 摩根士丹利在2026年展望中，对AI相关和非AI相关半导体领域的偏好是什么？他们对逻辑和内存芯片的看... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 摩根士丹利在2026年展望中更偏好AI相关半导体，而非AI相关半导体。他们认为无论是逻辑芯片还是内存芯片，都具有吸引力。 | ⚠️ 部分匹配 | 0.62 |
| 7 | 根据高盛的预测，到2026年底，大多数发达经济体的核心通胀率预计将接近什么水平？实现这一目标的主要有... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测，到2026年底，大多数发达经济体的核心通胀率预计将接近2%。实现这一目标的主要有利因素包括：特殊因素影响减弱以及生产率提高。 | ⚠️ 部分匹配 | 0.62 |
| 8 | 在“美洲资本市场2026年展望”中，报告对哪些类型的资产管理公司最为看好？这些公司的盈利对资本市场敏... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 报告对另类（Alternative）和传统（Traditional）资产管理公司最为看好。其中，CG, BX, TPG 和 KKR 这几家公司对资本市场敏感收入的盈利暴露度最高，约占其总收入的30%-... | ⚠️ 部分匹配 | 0.62 |
| 9 | 高盛对中国2025年的GDP增长预测是多少？与市场共识相比如何？支撑这一预测的主要部门是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测中国2025年GDP增长率为4.8%，高于市场共识的4.5%。支撑这一预测的主要是强劲的工业部门，它抵消了房地产和国内服务业的疲软。 | ⚠️ 部分匹配 | 0.62 |
| 10 | 报告指出，推动2026年DRAM超级周期的因素中，AI内存容量的增加主要由哪些新产品或技术引领？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | AI内存容量的增加主要由英伟达（NVDA）的Rubin Ultra平台和新的ASIC（专用集成电路）所引领。 | ⚠️ 部分匹配 | 0.62 |
| 11 | 根据“美洲资本市场2026年展望”，2025年全球已宣布的并购（M&A）交易量同比增长了多少？与周期... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 2025年全球已宣布的并购（M&A）交易量同比增长了40%以上。尽管增长显著，但其规模仍低于周期性平均水平，意味着未来还有进一步增长的空间。 | ⚠️ 部分匹配 | 0.62 |
| 12 | 在内存行业，2025年第四季度和2026年第一季度，一线OEM厂商同意的常规DRAM价格季度环比涨幅... | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 大多数一线OEM厂商已同意，2025年第四季度常规DRAM价格环比上涨30%以上，2026年第一季度环比上涨15%以上。 | ⚠️ 部分匹配 | 0.62 |
| 13 | 高盛对美联储（Fed）在2026年3月和6月会议的利率政策有何具体预测？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 高盛预测，美联储（Fed）将在2026年3月和6月的会议上各降息50个基点。 | ❌ 差异较大 | 0.38 |
| 14 | 报告提到，DRAM/NAND供应紧张的原因之一是新内存（如1c DRAM）面临什么生产挑战？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 新内存（如1c DRAM）面临的生产挑战是良率较低或制造周期时间较长。 | ❌ 差异较大 | 0.38 |
| 15 | 在内存芯片制造领域，限制晶圆产能扩张的一个关键物理约束是什么？ | 错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist LINE 1: SELECT ... | 限制晶圆产能扩张的一个关键物理约束是可用于扩产的洁净室空间有限。 | ⚠️ 部分匹配 | 0.62 |

## ⚠️ 失败案例详情

### 失败案例 1

**问题**: 美光（MU）对2026财年第二季度（截至2026年2月）的营收环比增长指引是多少？这一指引与行业渠道检查的发现有何关联？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[0.0136260986328125,-0.0406494140625,0.0287628173828125,-0.0248260498046875,0.007686614990234375,0.0191802978515625,0.00460052490234375,-0.0596008300 ... (19071 characters truncated) ... 04345703125,0.030548095703125,-0.020233154296875,-0.01457977294921875,-0.01194000244140625,-0.036712646484375,0.005954742431640625,-0.07025146484375]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'MU'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
美光（MU）给出的2026财年第二季度（Feb-26 quarter）销售指引为环比增长37%。这与渠道检查发现的大多数一线OEM厂商已同意在2025年第四季度和2026年第一季度将常规DRAM价格分别环比上涨30%以上和15%以上的趋势一致，共同印证了行业需求的强劲和供应紧张。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

### 失败案例 2

**问题**: 摩根大通（J.P. Morgan）对亚马逊（AMZN）和 Alphabet（GOOGL）在2026年的评级和股价目标分别是什么？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[0.00548553466796875,-0.0030498504638671875,0.0478515625,-0.0205078125,0.025054931640625,0.033599853515625,-0.0028972625732421875,-0.04779052734375,0 ... (19080 characters truncated) ... 5,-0.018157958984375,0.0182647705078125,0.0269012451171875,0.029571533203125,-0.0010318756103515625,0.021331787109375,0.06396484375,-0.0333251953125]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'AMZN'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
根据摩根大通的报告，其对亚马逊（AMZN）的评级为“增持”（Overweight，图中“C”可能代表增持），股价目标为305美元。对Alphabet（GOOGL）的评级也为“增持”（图中“C”），股价目标为385美元。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

### 失败案例 3

**问题**: 高盛（Goldman Sachs）对2026年美国GDP增长的预测是多少？与市场共识相比如何？主要的增长驱动力是什么？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[0.027252197265625,0.0167236328125,0.04486083984375,-0.004077911376953125,0.048431396484375,0.0034427642822265625,-0.01085662841796875,-0.04168701171 ... (19095 characters truncated) ... 099609375,0.0190887451171875,-0.0223846435546875,-0.0005435943603515625,-0.018646240234375,-0.0216217041015625,0.0127105712890625,-0.061248779296875]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'SACHS'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
高盛预测2026年美国GDP增长为2.6%，高于市场共识的2.0%。主要的增长驱动力包括：关税影响减弱、减税带来的财政刺激，以及支持性的金融条件。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

### 失败案例 4

**问题**: 高盛对美联储（Fed）在2026年3月和6月会议的利率政策有何具体预测？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[0.0247344970703125,-0.0207977294921875,0.0274505615234375,0.00864410400390625,0.03204345703125,-0.0169830322265625,0.01447296142578125,-0.0661621093 ... (19060 characters truncated) ... 594970703125,0.0250244140625,-0.01715087890625,-0.01198577880859375,0.0003771781921386719,0.00464630126953125,0.001560211181640625,-0.06414794921875]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'FED'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
高盛预测，美联储（Fed）将在2026年3月和6月的会议上各降息50个基点。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

### 失败案例 5

**问题**: 报告提到，DRAM/NAND供应紧张的原因之一是新内存（如1c DRAM）面临什么生产挑战？

**实际回答**:
错误: (psycopg.errors.UndefinedColumn) column langchain_pg_embedding.id does not exist
LINE 1: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_i...
               ^
[SQL: SELECT langchain_pg_embedding.id AS langchain_pg_embedding_id, langchain_pg_embedding.collection_id AS langchain_pg_embedding_collection_id, langchain_pg_embedding.embedding AS langchain_pg_embedding_embedding, langchain_pg_embedding.document AS langchain_pg_embedding_document, langchain_pg_embedding.cmetadata AS langchain_pg_embedding_cmetadata, langchain_pg_embedding.embedding <=> %(embedding_1)s AS distance 
FROM langchain_pg_embedding JOIN langchain_pg_collection ON langchain_pg_embedding.collection_id = langchain_pg_collection.uuid 
WHERE langchain_pg_embedding.collection_id = %(collection_id_1)s::UUID AND jsonb_path_match(langchain_pg_embedding.cmetadata, CAST(%(param_1)s AS JSONPATH), CAST(%(param_2)s::JSONB AS JSONB)) ORDER BY distance ASC 
 LIMIT %(param_3)s::INTEGER]
[parameters: {'embedding_1': '[-0.01107025146484375,-0.006134033203125,0.030548095703125,-0.0115203857421875,0.022735595703125,0.0126953125,0.0115509033203125,-0.0248565673828125, ... (18976 characters truncated) ... 75,0.006317138671875,0.0626220703125,0.015960693359375,-0.035797119140625,0.0335693359375,0.001010894775390625,-0.0213775634765625,-0.02459716796875]', 'collection_id_1': UUID('77c9bd9f-f15a-4cc9-9da0-882d3ba14e76'), 'param_1': '$.ticker == $value', 'param_2': Jsonb({'value': 'DRAM'}), 'param_3': 10}]
(Background on this error at: https://sqlalche.me/e/20/f405)

**参考答案**:
新内存（如1c DRAM）面临的生产挑战是良率较低或制造周期时间较长。

**平均分数**: 0.375

**各指标分数**:
| 指标 | 分数 |
|------|------|
| faithfulness | 0.500 |
| context_recall | 0.500 |
| answer_relevancy | 0.500 |
| entity_match | 0.000 |

