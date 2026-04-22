# Claude Handoff: Unified RAG Evaluation Agent

## 背景与目标
本项目在现有 RAG 系统中已经存在多种分散的评估脚本与测试（数据质量、路由、检索、图检索专项、RAGAS 端到端、在线 telemetry）。为了让评估更标准化、更易审计、更易扩展，新增了一个统一入口的评估 Agent（CLI）。

该 Agent 的目标是：
- 统一评估入口与输出结构（JSON + Markdown）。
- 复用现有评估脚本与逻辑，避免修改核心 RAG 业务流程。
- 明确 RAGAS 指标对齐情况与缺口。
- 为 Graph RAG 的专项评估预留统一接口与指标结构。

## Agent 位置与入口
- 统一评估 Agent 脚本：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/scripts/eval_agent.py`
- 入口示例：
  - `python3 scripts/eval_agent.py --mode lite --graph on`
  - `python3 scripts/eval_agent.py --mode full --graph on`
- 输出目录：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/evaluation_results/`
  - `eval_agent_<timestamp>.json`
  - `eval_agent_<timestamp>.md`
  - `rag_eval_inventory.md`

## 评估现状清单（Inventory）
- 评估清单文件：`/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/evaluation_results/rag_eval_inventory.md`
- 包含：
  - 当前已有评估与脚本位置
  - RAGAS 指标对齐与覆盖情况
  - 统一 Agent 模块划分建议
  - Graph RAG 前沿评估方法候选清单
  - Graph RAG 专用指标（路径命中、关系类型命中、证据覆盖、节点/边归因）

## 现有评估资源（被复用）
- 数据质量与元数据完整性：
  - `scripts/rag_quality_check.py`
  - `scripts/nvda_scope_backfill_eval.py`
- 路由决策评估：
  - `scripts/evaluate_query_router.py`
- 检索与融合单测：
  - `tests/test_parent_child_retrieval_v2.py`
  - `tests/test_graph_feature_injector_v2.py`
- Graph 2-hop 专项：
  - `scripts/evaluate_nvda_2hop.py`
- 端到端 RAGAS 评估：
  - `scripts/auto_eval_system.py`
- 在线 telemetry：
  - `config/rag_telemetry.jsonl`

## 统一 Agent 的模块结构
`eval_agent.py` 内部将评估模块化，输出统一 JSON 结构：
- `data_quality`: 运行 `rag_quality_check.py`，返回结构化摘要（若环境不可用则返回 error）
- `nvda_scope`: 运行 `nvda_scope_backfill_eval.py --no-backfill --dry-run`（best-effort）
- `routing`: 运行 `evaluate_query_router.py`，生成 JSON 报告并提取 summary
- `graph`: 运行 `evaluate_nvda_2hop.py`，生成 JSON/MD 报告并提取 summary
- `generation`: full 模式运行 `auto_eval_system.py`（RAGAS/LLM 指标）
- `retrieval`: full 模式以 auto_eval 输出为准；lite 模式跳过
- `telemetry`: 解析 `config/rag_telemetry.jsonl`，输出聚合统计

## 运行模式与策略
- `lite` 模式：
  - 不调用 LLM/RAGAS（避免 API 依赖与成本）。
  - 侧重结构性与可用性指标（数据质量、路由、图专项、telemetry）。
- `full` 模式：
  - 调用 `auto_eval_system.py` 获取 RAGAS 指标。
  - 仍保持 best-effort，失败不会中断整体报告生成。

## 串并行设计与工程细节
当前实现为串行执行（顺序运行），原因：
- 避免资源争抢（DB、Neo4j、LLM API 可能互相干扰）。
- 简化日志与故障定位。
- 减少“抖动”与超时叠加导致的级联失败。

若未来要并行：
- 建议先将每个模块改为独立子进程，统一超时管理。
- 对 DB/Neo4j 访问模块加互斥或限流。
- 对 LLM 调用模块设置单独的速率与重试策略。

## 防止抖动与中断的设计
- best-effort：任何模块失败不影响报告生成；失败会写入 `status=error` 和 `stderr`。
- 输出统一落盘：即使部分模块失败，JSON/MD 仍会生成。
- `lite` 模式提供最小可靠执行路径，避免外部依赖导致中断。
- Telemetry 解析有错误容忍（逐行解析，错误行跳过）。

## 预期验收标准（Acceptance Criteria）
1. 执行 `python3 scripts/eval_agent.py --mode lite --graph on`：
   - 必须生成 `evaluation_results/eval_agent_<timestamp>.json` 与 `.md`。
   - `rag_eval_inventory.md` 必须存在并含评估清单与 RAGAS 对齐表。
2. 执行 `python3 scripts/eval_agent.py --mode full --graph on`：
   - 如果环境变量齐全（DB、Neo4j、LLM API），应生成 RAGAS 评估报告并在统一 JSON 中记录 summary。
   - 即使 RAGAS 评估失败，整体报告仍需生成，且失败原因被记录。
3. 统一 JSON 结构必须稳定：
   - `meta`、`summary`、`modules` 字段必须存在。
   - 每个模块至少包含 `status` 字段。

## 审计关注点（建议 Claude 审计项）
- `eval_agent.py` 是否正确区分 `lite`/`full` 并避免 LLM 调用。
- 模块间输出结构是否稳定，是否具备版本化扩展能力。
- `rag_quality_check.py` 通过动态 import 执行，是否存在路径/环境问题。
- Graph 评估依赖 Neo4j，是否应加入显式超时与更明确的错误提示。
- 是否需要将 `retrieval` 与 `generation` 拆成独立模块（避免全依赖 `auto_eval_system.py`）。

## 改进方向（可选）
- 为每个模块增加超时控制（subprocess 级别）。
- 为 telemetry 增加窗口/分桶统计。
- 将 Graph 专项指标扩展为多-hop 和归因一致性评分。
- 引入 RAGAS 的 Context Precision / Entities Recall（当前仅部分覆盖）。

---

如需验证：
- 先运行 `lite` 模式确认落盘输出。
- 再按需运行 `full` 模式验证 RAGAS 评估稳定性。
