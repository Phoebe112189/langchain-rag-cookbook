# DeepSeek Auditor Interface — 调用点与 AuditPrompt 模板

> 项目中调用 DeepSeek 的通用类/函数汇总，以及用于判断错误是否为 CRITICAL 的简易 AuditPrompt 模板。  
> 非侵入式，仅文档；未修改任何 .py。

---

## 1. 项目中调用 DeepSeek 的通用类/函数

以下为代码库中与 DeepSeek（或兼容 OpenAI API 的 deepseek-chat）相关的 **通用入口**（排除 docetl 子项目与纯备份文件）。

| 位置 | 类/函数 | 用途 |
|------|----------|------|
| **rag/global_retriever.py** | `GlobalRetriever.__init__` 中 `self.llm` | `ChatOpenAI(model="deepseek-chat", base_url="https://api.deepseek.com/v1")`，用于 `synthesize_global_report()` 的报告生成。 |
| **rag/global_retriever.py** | `GlobalRetriever.synthesize_global_report()` | 内部 `self.llm.invoke(prompt)`，单次调用，无 structured_output。 |
| **rag/intent_engine.py** | `IntentEngine.__init__` 中 `self.llm` | `ChatOpenAI(..., model_kwargs={"response_format": {"type": "json_object"}})`，DeepSeek 使用 JSON 模式。 |
| **rag/intent_engine.py** | `contextual_rewrite` / `multi_query_rewrite` / `decomposition_rewrite` / `step_back_rewrite` / `rerank_queries` / `check_knowledge_collision` | 均通过 `self.llm.invoke(messages)` 调用；返回需解析 JSON。 |
| **rag/agentic_rag_us_stock.py** | 全局 `llm = ChatOpenAI(model="deepseek-chat", ...)` | Agent 对话与 tool 决策、`generate_answer()` 中最终回答生成。 |
| **rag/naive_rag.py** | 全局 LLM 初始化 | 简化示例中的 DeepSeek 聊天。 |
| **scripts/generate_topic_clusters.py** | `TopicClusterGenerator.__init__` 中 `self.llm` | DeepSeek 生成投研综述 JSON；`generate_investment_summary()` 内调用。 |
| **record_manager.py** | RecordManager 内 LLM 初始化 | EID 分配等智能决策，优先 DeepSeek。 |
| **incremental_sync.py** | 实体去重用 LLM | 判断当前实体与库中实体是否为同一金融实体。 |
| **scripts/auto_eval_system.py** | 评估员 LLM | DeepSeek 作为 RAGAS 评估员。 |
| **scripts/quick_test_eval.py** | 评测用 LLM | DeepSeek 用于评测流程。 |
| **scripts/enrich_metadata.py** | 可选 DeepSeek | 元数据丰富化。 |

**通用模式**：  
- 均通过 `langchain_openai.ChatOpenAI` + `model="deepseek-chat"` + `base_url="https://api.deepseek.com/v1"`（或 `DEEPSEEK_BASE_URL`）与 `api_key=os.getenv("DEEPSEEK_API_KEY")` 调用。  
- Intent Engine 与 generate_topic_clusters 使用 `model_kwargs={"response_format": {"type": "json_object"}}` 以符合项目规则（DeepSeek 使用 JSON 模式而非 with_structured_output）。

---

## 2. 简易 AuditPrompt 模板（用于判断错误是否为 CRITICAL）

以下模板供 **后续** 在监控埋点或 LangSmith 中，对“异常/失败请求”做二次审计：输入为一次调用的元数据与错误信息，输出是否为 CRITICAL，便于过滤与告警。

```text
你是一个 DeepSeek 调用审计员。根据下面一次 LLM 调用的元数据与错误信息，判断该错误是否应标记为 CRITICAL。

## 输入
- component: {component}   # 例如 global_retriever.synthesize / intent_engine.contextual_rewrite
- role: {role}             # 例如 报告合成 / 意图改写 / 实体去重
- error_type: {error_type}  # 例如 Timeout / JSONDecodeError / ValueError
- error_message: {error_message}
- request_summary: {request_summary}  # 可选：query 前 200 字或 prompt 类型

## 判断规则
- CRITICAL：导致用户可见的失败或数据错误。例如：报告合成完全失败且无 fallback、意图解析失败导致错误路由、实体去重错误导致重复/错误 EID 写入。
- NON_CRITICAL：可降级或可重试。例如：单次改写超时但有默认 clean_query、评估脚本中单条样本失败、可选 Rerank 失败回退到未精排结果。

## 输出（严格 JSON）
{
  "is_critical": true | false,
  "reason": "一句话理由",
  "suggested_action": "optional: retry | fallback | alert | ignore"
}
```

**使用方式建议**：  
- 在 Agent_Evaluation_Context.md 中建议的 try-except 埋点里，将 `component`、`role`、`error_type`、`error_message`、`request_summary` 写入统一结构后，再调用上述 AuditPrompt（或等价规则引擎）得到 `is_critical` 与 `suggested_action`，用于日志分级与告警。

---

## 3. 与 .cursorrules 的对应

- 项目规定：DeepSeek 模型必须使用 **JSON 模式**（如 `response_format: {"type": "json_object"}`），而非 `with_structured_output`。  
- 本项目中 **IntentEngine**、**generate_topic_clusters** 的 LLM 调用已采用 JSON 模式；**GlobalRetriever** 的报告生成为自由文本，无需 JSON。  
- 若有新增 DeepSeek 调用且需结构化输出，应继续使用 JSON 模式 + 解析函数（如 `_parse_json_response`），以符合 .cursorrules 且便于审计时区分“解析失败”与“模型未按 JSON 返回”。

---

*仅阅读代码库并整理调用点与模板，未修改任何 .py。*
