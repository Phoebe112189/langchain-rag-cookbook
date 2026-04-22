# Targeted Retrieval Regression Record

Date: 2026-04-05
Workspace: `langchain-rag-cookbook`

## Goal

Validate two things after the temporal-decay fix:

1. `math range error` no longer breaks `HybridRetrieverV3.retrieve()`
2. Compare/time queries for BofA Flow Show now generate temporal compare windows for English and Chinese phrasing

## Fixes Applied

- Hardened `_apply_adaptive_temporal_decay()` in `rag/hybrid_retriever_v3.py`
  - Clamped the exponent fed into `math.exp()`
  - If the exponent is non-finite or overflows, fall back to `decay_factor = 1.0`
- Expanded `_extract_temporal_constraints()` in `rag/hybrid_retriever_v3.py`
  - Added English month-name parsing
  - Added compare triggers for `comparing`, `compared`, `change`, `changed`, `shift`, `difference`, `diff`
  - Kept Chinese compare triggers unchanged

## Verification

### Temporal constraint parsing

- `Comparing January and March Flow Show data, how did BofA Private Client allocations shift?`
  - Parsed compare windows:
    - `2026-01`
    - `2026-03`
- `What changed in early January vs late March?`
  - Parsed compare windows:
    - `2026-01`
    - `2026-03`

### Retrieval behavior

- Direct retrieval on compare/time queries completed without `math range error`
- Retrieval now returns documents instead of falling back to a hard failure
- Compare queries still tend to surface Flow Show parent chunks, so recall quality is improved in stability but not fully closed on version selection

## Notes

- The current fix is a stability fix first.
- Remaining work is retrieval precision:
  - prefer the correct month window for old/new Flow Show comparisons
  - reduce fallback to semantically adjacent but temporally wrong chunks

