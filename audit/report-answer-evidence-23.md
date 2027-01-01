# Batch answer-evidence-23 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture/satriya-culture/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **150** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 149 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 66 | `question_en` | The Patbausi Satra is associated with which Vaishnavite leader? | Who established the Vaishnavite satra at Patbaushi in Barpeta according to the district’s cultural history? |
| 66 | `question_as` | পাটবাউসী সত্ৰ কোনজন বৈষ্ণৱ নেতাৰ সৈতে জড়িত? | বৰপেটা জিলাৰ সাংস্কৃতিক বিৱৰণ অনুসৰি পাটবাউসীৰ বৈষ্ণৱ সত্ৰ কোনে স্থাপন কৰিছিল? |
| 66 | `correct` | 3 | 0 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 66 | Who established the Vaishnavite satra at Patbaushi … | The Patbausi Satra is associated with Madhavdeva, who lived and wrote there after leaving Barp… | The district history attributes the foundation of the satra at Patbaushi to Sankardeva. Madhavdeva continued the movement and is … |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-art-culture/satriya-culture/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
