# Batch answer-evidence-41 — `data/exam-mock-sets/rrb-ntpc/set-1.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 99 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 9 | `question_en` | The amendment that restored the power of judicial review curtailed by the 42nd Amendment was the: | Which constitutional amendment repealed Article 226A, removing a restriction on High Courts examining the val… |
| 9 | `question_as` | 42 সংখ্যক সংশোধনীয়ে সীমিত কৰা ন্যায়িক পৰ্যালোচনাৰ ক্ষমতা পুনৰুদ্ধাৰ কৰা সংশোধনীটো আছিল: | কোনটো সংবিধান সংশোধনীয়ে অনুচ্ছেদ 226ক বিলোপ কৰি অনুচ্ছেদ 226ৰ অধীনত কেন্দ্ৰীয় আইনৰ বৈধতা পৰীক্ষাৰ ক্ষেত্ৰত … |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 9 | Which constitutional amendment repealed Article 226… | The 42nd Amendment had stopped the courts from testing the validity of central laws. The 43rd … | Section 8 of the Constitution (Forty-third Amendment) Act, 1977 repealed Article 226A. The provision had barred High Courts from … |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/rrb-ntpc/set-1.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
