# Batch 539 — `data/content/reasoning/decision-making.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 49 |
| Questions removed | **0** |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 46 | Conditions for recruitment as a Grade IV worker (Pe… | Option E is correct. Rinku meets the age (21) and class 8 conditions, but the medical fitness … | Option D is correct. Rinku meets the age (21) and class 8 conditions, but the mandatory medical fitness certificate has not been … |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/decision-making.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 539 (1-based question numbers)

This is a mixed case-decision bank: 19 questions have four response codes and
31 have five. Every candidate was checked condition by condition, and every
administrative-action question was checked against its stated rule.

### The one wrong key: Q47

Q47 is a Grade IV (Peon) case. The candidate Rinku meets age (21) and class 8,
but the application expressly says the **medical fitness certificate has not
been submitted**. Condition 3 requires that certificate. This is a known
failure of condition 3, not missing information, so the answer is **D (NOT
selected because condition 3 is not met)**, not E (Data insufficient). The key
was corrected E → D and the explanation rewritten.

### Everything else

The other 49 keys were correct. The main groups:

- **Selected:** Q4, Q5, Q8, Q10, Q26, Q32, Q46.
- **Rejected for a stated condition:** Q1, Q2, Q9, Q13-Q15, Q17, Q24, Q25,
  Q28, Q31, Q34, Q36, Q39, Q41, Q50.
- **Data insufficient:** Q3, Q16, Q43, Q48 (an attribute is genuinely unknown).
- **Administrative action:** Q6, Q7, Q11, Q12, Q18-Q23, Q27, Q29, Q30, Q33,
  Q35, Q37, Q38, Q40, Q42, Q44, Q45, Q49.

The Q47 distinction matters: "not mentioned" is data insufficient, but "not
submitted" is a known failure of a mandatory condition.

### Gate schema

The file mixes four- and five-option questions. `audit_file.py --allow-5` is
now scoped to `type: case_decision` with five options, so the five response
codes are preserved under R54. The eight `correct_unresolved` warnings were the
E-keyed questions.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check --allow-5` | **PASS 50/0**, 1 advisory |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — fixed response codes |
| `no_removal.py` | **50→50, 231→231** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **51/51 OK** |
| independent case scan | **50/50**, 1 key changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
