# Batch river-answer-1 — `data/content/gk/tributaries-majuli-wetlands.json`

## Summary

| | |
|---|---|
| Questions audited | **26** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 25 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 4 | `question_en` | Which is the famous tributary that flows through Nagaon district? | Which river branches off from the Brahmaputra and flows through the heart of Nagaon town? |
| 4 | `question_as` | নগাঁও জিলাৰ মাজেৰে বৈ যোৱা বিখ্যাত উপনদী কোনখন? | ব্ৰহ্মপুত্ৰৰ পৰা ওলাই নগাঁও চহৰৰ মাজেৰে বৈ যোৱা নদীখনৰ নাম কি? |
| 4 | `answer_as` | কপিলী নদী। | কলং নদী। |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 4 | Which river branches off from the Brahmaputra and f… | The Kolong, also called Kailang, leaves the Brahmaputra at Jakhalabandha in Nagaon district an… | The Kolong, also spelt Kollong, flows through the centre of Nagaon town. It branches from the Brahmaputra. The Kopili also flows … |

## Verification

```
python3 audit/audit_file.py data/content/gk/tributaries-majuli-wetlands.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
