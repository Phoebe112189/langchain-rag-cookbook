# doc_id_v2 Spec (v2_path_sha256_20)

## Goal
Create a deterministic, cross-pipeline document ID from canonical source path.

## Canonicalization Rules
1. Unicode normalize using `NFKC`.
2. Trim leading/trailing spaces.
3. Convert `\\` to `/` and collapse repeated `/`.
4. Strip project root prefix (if known).
5. If full path contains `documents/`, keep suffix starting from `documents/`.
6. Lowercase final canonical path.

## Hash Rule
- `doc_id_v2 = sha256(canonical_path).hexdigest()[:20]`
- `doc_id_version = v2_path_sha256_20`

## Determinism
Same canonical path must always produce same `doc_id_v2` across OS and runtime.

## Test Vectors
- `documents/test.md`
- `DOCUMENTS/test.md`
- `documents\\test.md`
- `/Users/demo/langchain-rag-cookbook/documents/test.md`

All vectors above should resolve to the same canonical path and same `doc_id_v2`.
