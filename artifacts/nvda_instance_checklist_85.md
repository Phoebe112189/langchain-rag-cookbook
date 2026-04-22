# NVDA Instance 验收清单

- 时间: 2026-03-08T20:30:57.944657
- 目标实例: `neo4j://127.0.0.1:7687` / DB `nvda`

## 结果
- 实例隔离前后快照: ✅
- 100组达成: ✅
- Schema (Entity关系) evidence/confidence: ✅
- Schema (Entity关系) source_file: ✅
- HyperEdge 挂接: ✅
- Evidence 溯源: ✅

## 指标
- NVDA group: 85 / 85
- Entity->Entity 关系总数: 112
- 缺 evidence/confidence: 0
- 缺 source_file: 0
- NVDA HAS_HYPEREDGE: 7
- NVDA HyperEdge 下缺 source_file 的 Evidence: 0

## 失败样例
```json
{
  "missing_evidence_confidence": [],
  "missing_source_file": []
}
```