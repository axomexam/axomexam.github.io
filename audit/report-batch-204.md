# Batch 204 — `data/content/gk/solar-system-planets-order-sizes.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 4 |
| Questions already correct (no change) | 21 |
| Questions removed | **0** |

## Explanations rewritten

4 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 6 | Which planet is closest to the Sun? |  |  |
| 9 | Which planet is known as Earth's twin? |  |  |
| 12 | Which planet rotates on its side? |  |  |
| 24 | Which planet is farthest from the Sun? | Neptune is the eighth and last planet from the Sun. It lies about 4.5 billion km away from the… | Neptune is the eighth and last planet from the Sun, lying about 4.5 billion km away, and it takes almost 165 Earth years to compl… |

## Verification

```
python3 audit/audit_file.py data/content/gk/solar-system-planets-order-sizes.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
