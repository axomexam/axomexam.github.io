# Batch 150 — `data/content/gk/moon-phases-eclipses-tides.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 23 |
| Questions removed | **0** |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 5 | What is a lunar month or synodic month? | A synodic month is measured from one New Moon to the next. It lasts about 29.5 days, slightly … | The synodic month is the interval from one New Moon to the next, and it lasts about 29.5 days, a little longer than the 27.3 day … |
| 12 | What is a partial solar eclipse? | A partial solar eclipse happens when only a portion of the Sun is hidden. The Moon covers part… | In a partial solar eclipse only part of the solar disk is covered by the Moon, and the amount that is covered depends on where th… |

## Verification

```
python3 audit/audit_file.py data/content/gk/moon-phases-eclipses-tides.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
