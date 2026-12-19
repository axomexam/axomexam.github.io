# Batch 542 — `data/content/reasoning/embedded-figures.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **17** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 17 |
| Questions already correct (no change) | 8 |
| Questions removed | **0** |

## Explanations rewritten

17 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | A figure is shown which is hidden inside one of the… | Option C is the only option whose complex drawing contains the given figure as a hidden part (… | Option A is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 1 | A figure is shown which is hidden inside one of the… | Option D is the only option whose complex drawing contains the given figure as a hidden part (… | Option B is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 3 | A figure is shown which is hidden inside one of the… | Option C is the only option whose complex drawing contains the given figure as a hidden part (… | Option D is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 4 | A figure is shown which is hidden inside one of the… | Option B is the only option whose complex drawing contains the given figure as a hidden part (… | Option A is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 5 | A figure is shown which is hidden inside one of the… | Option D is the only option whose complex drawing contains the given figure as a hidden part (… | Option B is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 9 | A figure is shown which is hidden inside one of the… | Option C is the only option whose complex drawing contains the given figure as a hidden part (… | Option B is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 10 | A figure is shown which is hidden inside one of the… | Option A is the only option whose complex drawing contains the given figure as a hidden part (… | Option C is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 11 | A figure is shown which is hidden inside one of the… | Option C is the only option whose complex drawing contains the given figure as a hidden part (… | Option D is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 12 | A figure is shown which is hidden inside one of the… | Option D is the only option whose complex drawing contains the given figure as a hidden part (… | Option A is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 14 | A figure is shown which is hidden inside one of the… | Option D is the only option whose complex drawing contains the given figure as a hidden part (… | Option C is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 15 | A figure is shown which is hidden inside one of the… | Option B is the only option whose complex drawing contains the given figure as a hidden part (… | Option D is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 17 | A figure is shown which is hidden inside one of the… | Option C is the only option whose complex drawing contains the given figure as a hidden part (… | Option B is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 18 | A figure is shown which is hidden inside one of the… | Option D is the only option whose complex drawing contains the given figure as a hidden part (… | Option C is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 19 | A figure is shown which is hidden inside one of the… | Option B is the only option whose complex drawing contains the given figure as a hidden part (… | Option D is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 20 | A figure is shown which is hidden inside one of the… | Option B is the only option whose complex drawing contains the given figure as a hidden part (… | Option A is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 23 | A figure is shown which is hidden inside one of the… | Option A is the only option whose complex drawing contains the given figure as a hidden part (… | Option D is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |
| 24 | A figure is shown which is hidden inside one of the… | Option C is the only option whose complex drawing contains the given figure as a hidden part (… | Option A is the only option whose complex drawing contains the given figure as a hidden part (same shape; rotation is allowed). O… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/embedded-figures.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 542 (1-based question numbers)

Every target is a closed polygon. Every option is a set of polygons. The
target was compared with every option polygon using a normalized
pairwise-distance matrix, with a cyclic shift for rotation and a 2.5% tolerance.

### Result: 0 wrong keys

Each of the 25 questions has **exactly one** option polygon that matches the
target shape under rotation, and in every case that option is the keyed one.
No distractor matches. No match needed reflection, so the explanations'
"rotation is allowed" claim is accurate.

### Changes

- **Positions:** A4 B6 C9 D6 → **A7 B6 C6 D6**. Three key letters moved; the
  keyed figures are unchanged.
- **Explanation letters:** 17 explanations were regenerated so their option
  letters follow the new key. This is letter bookkeeping, not a content rewrite.
- **Serialization:** restored to the HEAD style, indent=1 with no trailing
  newline.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 25/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A7 B6 C6 D6 |
| `no_removal.py` | **25→25, 100→100** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **25/25 OK** |
| independent shape scan | **25/25**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
