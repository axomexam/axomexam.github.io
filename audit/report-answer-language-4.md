# Batch answer-language-4 — `data/mock-test/computer/ms-office/set-1.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 24 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `question_en` | Ctrl + Z is used for? | What does Ctrl + Z normally do in a Windows document editor? |
| 0 | `question_as` | Ctrl + Z কিৰ বাবে ব্যৱহাৰ হয়? | উইণ্ড’জত নথি সম্পাদনা কৰোঁতে সাধাৰণতে Ctrl + Z টিপিলে কি হয়? |
| 0 | `options_as` | Ctrl + Z (আনডু) / Ctrl + Z (আনডু) / জুম / ক্ল'জ | শেষৰ কামটো বাতিল কৰা / বাতিল কৰা কামটো পুনৰ কৰা / দৃশ্য ডাঙৰ বা সৰু কৰা / উইণ্ড’ বন্ধ কৰা |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | What does Ctrl + Z normally do in a Windows documen… | Ctrl + Z is listed in the Control key table against Undo, so the shortcut reverses whatever th… | In a Windows document editor, pressing Ctrl + Z undoes the last action that the editor can reverse. If you accidentally delete a … |

## Verification

```
python3 audit/audit_file.py data/mock-test/computer/ms-office/set-1.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
