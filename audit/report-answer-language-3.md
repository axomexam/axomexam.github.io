# Batch answer-language-3 — `data/exams/rrb-ntpc/general-awareness/general-science/chemistry/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **320** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 319 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 308 | `options_as` | ছলভে প্ৰক্ৰিয়া / কণ্টেক্ট প্ৰক্ৰিয়া / বেছেমাৰ প্ৰক্ৰিয়া / কণ্টেক্ট প্ৰক্ৰিয়া | ছলভে প্ৰক্ৰিয়া / হেবাৰ প্ৰক্ৰিয়া / বেছেমাৰ প্ৰক্ৰিয়া / কণ্টেক্ট প্ৰক্ৰিয়া |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 308 | The process used in the industrial manufacture of a… | The process used in the industrial manufacture of ammonia is the Haber process, because nitrog… | The Haber process combines nitrogen and hydrogen to make ammonia. One molecule of nitrogen reacts with three molecules of hydroge… |

## Verification

```
python3 audit/audit_file.py data/exams/rrb-ntpc/general-awareness/general-science/chemistry/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
