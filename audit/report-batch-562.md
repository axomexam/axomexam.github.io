# Batch 562 — `data/content/reasoning/statement-course-of-action.json`

## Summary

| | |
|---|---|
| Questions audited | **40** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| — file format canonicalised (no content change) | 1 |
| Questions already correct (no change) | 40 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/statement-course-of-action.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 562)

**0 wrong keys; 1 format fix.** The file uses five options (A only I, B only II, C either, D neither,
E both). Each course of action was tested for practicality, proportionality and whether it actually
addresses the stated problem; extreme or punitive measures that do not solve the problem were rejected.

- **E — both (8):** Q0, Q5, Q10, Q15, Q20, Q25, Q30, Q35. Two complementary measures are needed.
- **A — only I (8):** Q1, Q6, Q11, Q16, Q21, Q26, Q31, Q36. Course II is extreme or wrong.
- **B — only II (8):** Q2, Q7, Q12, Q17, Q22, Q27, Q32, Q37. Course I is impractical or counterproductive.
- **C — either (8):** Q3, Q8, Q13, Q18, Q23, Q28, Q33, Q38. Two alternative remedies, each sufficient alone.
- **D — neither (8):** Q4, Q9, Q14, Q19, Q24, Q29, Q34, Q39. Both are irrational, punitive or impossible.

The distinction between C and E is the key judgement: Q3/Q8/Q13/Q18/Q23/Q28/Q33/Q38 offer alternative
locations or methods (either one solves the problem), while Q0/Q5/Q10/Q15/Q20/Q25/Q30/Q35 need both
measures together.

HEAD stored `tags` and some arrays on one line, so `FORMAT.serialization_differs` fired on an unchanged
file. It was re-dumped with `json.dumps(indent=2, ensure_ascii=False)` plus a trailing newline; a
field-by-field comparison shows no content change.

`audit_file.py --allow-5` previously scoped five options to assertion-reason, cause-effect,
data-sufficiency and case-decision items. `course_of_action` was added, so the five-option schema is
recognised without removing an option (R54).

### Checks

`audit_file.py --check --allow-5` **PASS 40/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 40→40,
200→200; `verified_coverage.py` PASS; `verify_quotes.py` 40/40 OK. Positions A8 B8 C8 D8 E8.
Source: https://en.wikipedia.org/wiki/Decision-making — quote: "decision-making can be regarded as a
problem-solving activity yielding a solution deemed to be optimal, or at least satisfactory".
