## EVAL: trading-desk-rag-phase-a
Created: 2026-03-30

### Eval Dataset
- Questions: `eval/trading_desk_eval_questions.json` (20 questions)
- Answers: `eval/trading_desk_eval_answers.json` (20 ground truths)

### Coverage Matrix

| semantic_intent | Count | Question IDs | Phase A Target |
|-----------------|-------|--------------|----------------|
| single_stock    | 6     | 3,4,5,11,12,14 | A-1 prompt + A-2 scope boost |
| macro           | 5     | 6,7,8,10,17    | A-1 prompt + A-2 no penalty |
| compare         | 3     | 9,13,19         | A-1 prompt |
| event           | 2     | 1,20            | A-1 prompt |
| compound        | 1     | 15              | A-1 fallback |
| vague           | 1     | 16              | A-1 fallback |
| doc_parse       | 1     | 2               | A-1 fallback |

| doc_type        | Count | Question IDs |
|-----------------|-------|--------------|
| tmtb_wrap       | 5     | 1,2,3,11,12 |
| trading_desk    | 4     | 4,5,6,17     |
| flow_show       | 5     | 7,8,9,10,13  |
| research        | 2     | 14,18        |
| cross-doc       | 4     | 9,13,15,19   |

### Capability Evals
- [ ] A-1: answer_relevancy mean > 0.55 (baseline 0.372)
- [ ] A-1 single_stock subset (6 questions): answer_relevancy > 0.60
- [ ] A-1 macro subset (5 questions): answer_relevancy > 0.50
- [ ] A-1 compare subset (3 questions): answer_relevancy > 0.50
- [ ] A-2: context_precision mean > 0.70 (baseline 0.606)
- [ ] A-2 single_stock subset: scope_weight=1.25 applied on correct ticker chunks
- [ ] A-3: no chunk with quality_score < 0.4 appears in top-3 results

### Regression Evals
- [ ] faithfulness mean >= 0.77 (no more than 5% regression from 0.815)
- [ ] context_recall mean >= 0.88 (no more than 5% regression from 0.930)
- [ ] vague/compound/doc_parse questions (2,15,16) don't crash or produce empty answers
- [ ] All 20 questions return non-empty answers (no DB connection errors)

### Success Criteria
- pass@3 > 90% for capability evals
- pass^3 = 100% for regression evals
- answer_relevancy improvement must be statistically significant (per-question paired comparison)

### Notes
- Questions 9, 13, 15, 19 require cross-document retrieval (two Flow Show issues or TMTB+Trading Desk)
- Question 16 (vague) intentionally tests fallback to hard template
- Question 2 (doc_parse) tests table extraction fidelity
- DB SSL SYSCALL issue must be resolved before running eval
