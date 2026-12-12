# Agent Evaluation Context — LangSmith 自动化评估专用快照

> 为 LangSmith 注入与 Agent 评估提取的深度上下文；供自动化评估开发即插即用。  
> 非侵入式，仅文档；未修改任何 .py。

---

## 1. 依赖审计（langchain / langsmith）

以下为执行 `pip list | grep -E "langchain|langsmith"` 的记录（Phase 4 升级后、langchain-experimental 0.4.1 安装后）：

| 包名 | 版本 |
|------|------|
| langchain-classic | 1.0.1 |
| langchain-community | 0.4.1 |
| langchain-core | 1.2.7 |
| langchain-experimental | 0.4.1 |
| langchain-nvidia-ai-endpoints | 1.0.2 |
| langchain-openai | 1.1.7 |
| langchain-postgres | 0.0.16 |
| langchain-text-splitters | 1.1.0 |
| langsmith | 0.6.2 |

说明：core 1.2.7 与 experimental/community 0.4.1 兼容；若后续 pip check 出现 langchain-core 被降级到 1.0 以下或 langchain-community 被降级，可按 `requirements_pre_upgrade.txt` 恢复环境。

---

## 2. 报错样本（退化执行 / 逻辑报错）

以下 3 段摘自 **verify_phase4.py** 的验证逻辑与 **阶段4最终执行.md** 的叙述，为典型的“退化执行”或“逻辑报错”场景，可用于评估/回归用例设计。

### 样本 1：Neo4j 字段类型与解析不一致（TopicCluster consensus/divergence）

- **现象**：Neo4j 中 `TopicCluster.consensus`、`divergence`、`catalysts` 被存为 **字符串**（`json.dumps(list)`），而读取时代码曾按 list 使用，导致类型错误或迭代失败。
- **来源**：阶段4最终执行.md 中“我发现一个问题：Neo4j 存储的 consensus 字段是字符串数组，但被读取为字符串”。
- **验证脚本中的体现**：`verify_phase4.py` 的 Step 2 检查 `tc.topic IS NOT NULL AND tc.thesis IS NOT NULL AND tc.time_sensitivity IS NOT NULL`，未直接断言 consensus/divergence 类型；但 `global_retriever.py` 若未做 `parse_json_field` 会在此处暴露问题。
- **典型错误信息**：如 `TypeError: 'str' object is not iterable` 或 报告/展示中 consensus 被当成一整段字符串输出。

### 样本 2：嵌入/LLM 密钥缺失导致降级或失败

- **现象**：演示脚本依赖 OpenAI API key 做嵌入或报告生成，未配置时运行失败；改为使用 DeepSeek 的 base_url 与 API key 后恢复正常。
- **来源**：阶段4最终执行.md 中“需要设置 OpenAI API key。让我修改代码，使用 DeepSeek 的嵌入模型或者移除向量嵌入功能”。
- **验证脚本中的体现**：`verify_phase4.py` 的 Step 3 会 `from rag.global_retriever import GlobalRetriever` 并调用 `retrieve()`；若未设置 `NVIDIA_API_KEY`（嵌入）或 `DEEPSEEK_API_KEY`（报告 LLM），会抛出 `ValueError` 或请求异常。
- **典型错误信息**：`ValueError: 未找到 NVIDIA_API_KEY 环境变量` 或 `OpenAI API key not set` 等。

### 样本 3：验证断言阈值与当前数据不匹配（“退化”通过/失败）

- **现象**：Phase 4 验证脚本对社区数、关系数、TopicCluster 数设有固定下限（如 `cluster_count >= 15`、`relation_count >= 400`、`large_communities >= 10`）；若数据清洗、去重或重新跑社区检测后规模变化，验证会从“通过”退化为“失败”，或反之。
- **来源**：`verify_phase4.py` 中 `assert cluster_count >= 15`、`assert relation_count >= 400`、`assert stats['large_communities'] >= 10`；阶段4最终执行.md 中给出的实际数字（如 16 个 TopicCluster、470 个 REPRESENTS）与断言一致，但环境差异可能导致不满足。
- **典型错误信息**：`AssertionError: ❌ TopicCluster 数量不足（期望 >=15，实际 N）` 或 `❌ REPRESENTS 关系不足（期望 >=400，实际 M）`。

---

## 3. 监控埋点建议（DeepSeek 审计）

以下位置最适合放入 **try-except** 并进行 DeepSeek 调用审计（记录输入/输出/错误等级），便于 LangSmith 或自定义评估管线做“退化执行”与“逻辑报错”分析。

| 位置 | 文件 | 说明 |
|------|------|------|
| **报告合成 LLM.invoke** | `rag/global_retriever.py` | `synthesize_global_report()` 内 `self.llm.invoke(prompt)`。记录 prompt 长度、模型、是否超时/JSON 异常；失败时返回 fallback 报告。 |
| **意图/改写 LLM.invoke** | `rag/intent_engine.py` | `contextual_rewrite()`、`multi_query_rewrite()`、`decomposition_rewrite()`、`step_back_rewrite()`、`rerank_queries()`、`check_knowledge_collision()` 中的 `self.llm.invoke(...)`。记录 intent_type、clean_query、改写条数；解析 JSON 失败时已有默认值，可额外打 tag 供评估。 |
| **TopicCluster 摘要 LLM** | `scripts/generate_topic_clusters.py` | `generate_investment_summary()` 内 LLM 调用。记录 community_id、输入 token 量、是否返回合法 JSON；失败时当前会 raise，可改为返回占位摘要并打 tag。 |
| **Agent 生成答案 LLM** | `rag/agentic_rag_us_stock.py` | `generate_answer()` 中构造 context 后的 LLM 调用。记录是否使用缓存、context 长度、是否有结构化事实；便于评估“幻觉”或“未用检索结果”。 |
| **实体去重/仲裁 LLM** | `record_manager.py` / `incremental_sync.py` | RecordManager 内 EID 分配、incremental_sync 中实体相似度判断的 LLM 调用。记录 query、返回的 EID 或“是否同一实体”；便于审计身份一致性。 |

建议在每个上述调用外包裹 try-except，在 except 中：  
- 记录 `exception type`、`message`、`traceback`（可脱敏）；  
- 写入统一结构（如 `{ "component": "global_retriever.synthesize", "level": "ERROR", "query_id": "..." }`）；  
- 可选：将同一请求的 prompt/response 采样发送到 LangSmith 或内部审计日志，用于后续“CRITICAL”判断（见 DeepSeek_Auditor_Interface.md）。

---

## 4. 与评估脚本的对应关系

| 评估脚本 | 用途 | 可复用本快照 |
|----------|------|----------------|
| `scripts/auto_eval_system.py` | RAGAS + DeepSeek 评估员 | 依赖版本 §1；报错样本 §2 可作负面用例 |
| `scripts/rag_quality_check.py` | RAG 质量检查 | 埋点位置 §3 可作插桩清单 |
| `scripts/quick_test_eval.py` | 快速评测 | 断言阈值 §2 样本 3 可参数化 |
| `verify_phase4.py` | Phase 4 三步验证 | 样本 1/2/3 直接对应其步骤 |

---

*仅读取 verify_phase4.py、阶段4最终执行.md 与相关代码，未修改任何 .py。*
