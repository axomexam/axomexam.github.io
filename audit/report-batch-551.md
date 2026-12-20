# Batch 551 — `data/content/reasoning/mirror-images.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 25 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/mirror-images.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 551)

All 25 figures were re-checked geometrically. For each question the original `fig` was reflected
across the vertical axis (`x -> 100-x`, circle `cx -> 100-cx`) and every option was compared
element by element. **The keyed option is the unique horizontal mirror in all 25 questions, so
there are 0 wrong answers and 0 changes.**

The other three options are always the original figure, the vertical (water) image and the 180°
rotation. Every explanation names those roles correctly (25/25), e.g. Q0: option D is the mirror,
option B the original, option A the water image, option C the 180° rotation. All four option
figures are distinct in every question.

Source for the reflection rule: https://en.wikipedia.org/wiki/Mirror_image — quote: "a mirror image
(in a plane mirror) is a reflected duplication of an object that appears almost identical, but is
reversed in the direction perpendicular to the mirror surface."

**Positions.** A7 B3 C7 D8 (B 12%, D 32%, longest run 3), already within R16, so no rebalance.

**Checks.** `audit_file.py --check` PASS 25/0. `crosscheck.py` A0 C0 E0 F0. `no_removal.py`
25→25, 100→100. `verified_coverage.py` PASS (25 confirmed). `verify_quotes.py` 25/25 OK.
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a` and options are
figures; the geometry scan in `deep-scan-551.md` replaces it (25/25). Blind re-audit 25/25.
`unverified_check.py` adds 0 open claims for this file.
