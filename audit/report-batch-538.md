# Batch 538 — `data/content/reasoning/data-sufficiency.json`

## Summary

| | |
|---|---|
| Questions audited | **42** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 41 |
| Questions removed | **0** |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 32 | What is the perimeter of the square? Statement I: I… | Correct option A. Statement I alone gives the side as 6 cm, so the perimeter = 4 x 6 = 24 cm. … | Correct option C. Statement I gives the side as 6 cm, so the perimeter is 4 × 6 = 24 cm. Statement II gives the diagonal as 6√2 c… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/data-sufficiency.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 538 (1-based question numbers)

This is a data-sufficiency bank with the standard five response codes. Every
question was solved twice: each statement alone, then the two statements
together.

### The one wrong key: Q33

Q33 asks for the perimeter of a square.

- Statement I: side = 6 cm → perimeter = 4 × 6 = **24 cm**.
- Statement II: diagonal = 6√2 cm. Since a square's diagonal is side × √2,
  side = 6 cm → perimeter = **24 cm**.

So Statement II alone is also sufficient. The old key A said only Statement I
was sufficient; the correct key is **C (Either statement I or II alone is
sufficient)**. This is the one wrong answer in the file.

### Everything else

The other 41 keys were checked statement by statement:

- **Only one statement alone sufficient:** Q2, Q3, Q6, Q11, Q20, Q23, Q27,
  Q28, Q39.
- **Both statements needed:** Q1, Q5, Q7-Q10, Q12-Q19, Q21-Q22, Q24-Q26,
  Q29-Q32, Q34, Q37-Q38, Q40, Q42.
- **Neither sufficient:** Q4, Q35, Q36, Q41.

No positional rebalancing is applicable: the five response codes must stay in
their standard order.

### Gate schema

The file has five options in every question. `audit_file.py --allow-5` now
recognises the five standard data-sufficiency code texts, so the codes are
preserved under R54. The four `correct_unresolved` warnings were the E-keyed
questions; with the five-code scope they resolve.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check --allow-5` | **PASS 42/0**, 2 advisory |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — five fixed response codes |
| `no_removal.py` | **42→42, 210→210** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **43/43 OK** |
| independent statement scan | **42/42**, 1 key changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
