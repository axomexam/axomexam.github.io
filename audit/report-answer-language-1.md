# Batch answer-language-1 — `data/content/science/optics.json`

## Summary

| | |
|---|---|
| Questions audited | **250** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 249 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 92 | `question_as` | সূৰ্যোদয় আৰু সূৰ্যাস্তত সূৰ্য্য কিয় ৰঙা দেখায়? | সূৰ্যোদয় আৰু সূৰ্যাস্তৰ সময়ত সূৰ্যটো কিয় ৰঙচুৱা দেখায়? |
| 92 | `answer_as` | পোহৰৰ বিচ্ছুৰণৰ বাবে | বায়ুমণ্ডলত পোহৰৰ বিক্ষেপণৰ বাবে |
| 92 | `options_as` | পূৰ্ণ আভ্যন্তৰীণ প্ৰতিফলনৰ বাবে / পোহৰৰ অভিকৰ্ষণৰ বাবে / পোহৰৰ বিচ্ছুৰণৰ বাবে / পোহৰৰ বিচ্ছুৰণৰ বাবে | পোহৰৰ পূৰ্ণ আভ্যন্তৰীণ প্ৰতিফলনৰ বাবে / পোহৰৰ অপৱৰ্তনৰ বাবে / বায়ুমণ্ডলত পোহৰৰ বিক্ষেপণৰ বাবে / পোহৰৰ বৰ্ণ ব… |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 92 | Why does the Sun appear reddish at sunrise and suns… | The Sun appears reddish at sunrise and sunset due to the scattering of light. Due to the scatt… | When the Sun is near the horizon, its light follows a longer path through the atmosphere. Air molecules scatter shorter blue wave… |

## Verification

```
python3 audit/audit_file.py data/content/science/optics.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
