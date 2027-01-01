# Batch answer-evidence-12 — `data/exam-mock-sets/adre-grade-4/set-3.json`

## Summary

| | |
|---|---|
| Questions audited | **135** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 134 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 74 | `question_en` | The combined flow of the Brahmaputra and the Ganga is known as: | In Bangladesh, what is the combined Ganga and Jamuna channel called before it meets the Meghna? |
| 74 | `question_as` | ব্ৰহ্মপুত্ৰ আৰু গংগাৰ মিলিত প্ৰবাহক কি বুলি কোৱা হয়? | বাংলাদেশত গংগা আৰু যমুনা মিলিত হোৱাৰ পিছত মেঘনাত লগ পোৱাৰ আগলৈকে এই মিলিত জলধাৰাৰ নাম কি? |
| 74 | `correct` | 1 | 0 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 74 | In Bangladesh, what is the combined Ganga and Jamun… | Their combined flow forms the Meghna. This fact is recorded in the standard reference for the … | The Ganga and the Jamuna, the main Brahmaputra channel in Bangladesh, flow together as the Padma towards the Meghna. Jamuna names… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/adre-grade-4/set-3.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
