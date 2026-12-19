# Batch 541 — `data/content/reasoning/drawing-inferences.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 50 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/drawing-inferences.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 541 (1-based question numbers)

This is an inference bank. Each option was classified as supported, too
absolute, reversed, or outside the passage. All 50 keys are correct.

### The three "cannot be inferred" questions

- **Q13:** dengue is not spread *only* through contaminated drinking water;
  the passage is about stagnant water and mosquitoes. C is the unsupported
  option.
- **Q28:** illegal sand mining is not the main income of *every* family near
  the river. A is the unsupported option.
- **Q38:** the report does not say the wetlands have *permanently* lost all
  their water. B is the unsupported option.

### Arithmetic checks

- **Q14:** 47 passed at least one subject, so 40 + 45 − 47 = 38 passed both,
  which is greater than the 3 who failed both. A is correct.
- **Q35:** 70% were eligible after the written test and only 30% cleared the
  interview, so 40% were eliminated at the interview against 30% at the written
  stage. C is correct.

### Why no changes

The file already passes the gate, has four distinct options in every question,
no AS gloss collisions, explanations over 100 characters, and a balanced
A13 B13 C12 D12 spread. A blind re-audit of all 50 questions matched every key,
so changing a key would be dishonest.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 50/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A13 B13 C12 D12 |
| `no_removal.py` | **50→50, 200→200** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **50/50 OK** |
| blind re-audit | **50/50** |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
