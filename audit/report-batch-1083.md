# Batch 1083 — `data/exams/assam-police-combo/world-geography/world-physical-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **150** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 148 |
| Questions removed | **0** |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 68 | Atmospheric pressure is recorded using which instru… | A barometer measures atmospheric pressure. A thermometer reads temperature, a hygrometer humid… | A barometer measures atmospheric pressure with a column of mercury or an aneroid capsule. A thermometer reads temperature, a hygr… |
| 69 | The instrument used to measure wind speed is a: | An anemometer measures wind speed. A rain gauge collects rainfall, a barometer reads pressure … | An anemometer measures wind speed with rotating cups or vanes. A rain gauge collects rainfall, a barometer reads pressure and a h… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/world-geography/world-physical-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
