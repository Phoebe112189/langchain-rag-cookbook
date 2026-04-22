User: 这个 session 的任务是什么？技术栈决策是什么？

Assistant: Session 战术性配置信号生成 主线任务：实现 M7+QQQ 日内发散与动量套利系统 (Phase D)，前承 Phase A-C 的 Downside Beta EOD 因子 agent (Ang-Chen-Xing 2006, Δβ=β⁻-β⁺)。

已交付内容：
1. AsyncIO 事件总线 (bounded queue + drop-oldest 背压)
2. EWMA beta 剥离引擎 (half-life=10min, O(1) 在线更新, pre-update sigma 计算 z-score)
3. OBI + 0DTE gamma 微观结构特征
4. SignalModelProtocol (typing.Protocol) + LightGBM stub 适配器
5. SHAP 异步归因 (abs(prob-0.5)>0.3 才触发 TreeSHAP)
6. asyncpg 异步写入 + Polars Parquet fallback
7. NLP ABC 协议层 (无 LLM 硬依赖)
8. CLI daemon run_intraday_loop.py (白名单 terminal filter + rotating log)
9. 49/49 测试通过

User: 关键技术栈决策是什么？为什么？

Assistant: 技术栈决策记录 (session 战术性配置信号生成, task intraday_dispersion_arb)：

| 关注点 | v1 选型 | 决策理由 |
| Async runtime | asyncio stdlib | 零新依赖 |
| HF DataFrame | Polars only (hot path) | 规避 GIL — pandas↔Polars 转换在 asyncio 单线程内会霸占 GIL |
| DB driver | asyncpg | 绕过 supabase-py/httpx 阻塞路径 |
| Queue | asyncio.Queue maxsize + drop-oldest | 400 tps 量级足够；ZMQ 迁移门槛=drops_per_min>10 持续 24h |
| Intraday β | EWMA cov/var half-life=10min | SMA 对突发事件滞后；EWMA O(1) 在线更新 |
| Model protocol | typing.Protocol + adapter | 零锁定 LightGBM/TCN/Transformer |
| NLP | ABC Protocol | 无 LLM 硬依赖；Bloomberg/X feed 为用户注入点 |
| Attribution | SHAP 异步后台 task | 热路径零 SHAP 开销；阈值 abs(prob-0.5)>0.3 |
| Logging | 白名单 TerminalFilter + RotatingFileHandler | 终端只见 WARNING+[TAG] |
| Tests | pytest + pytest-asyncio | 49/49 通过 |

未决项：TCN 适配器 (v2)、LightGBM 训练 pipeline、Bloomberg feed 实现、QQQ bar 对齐、Streamlit intraday UI。
