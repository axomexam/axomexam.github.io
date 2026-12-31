# Batch 1003 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-history/ahom-kingdom/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **200** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 4 |
| Questions already correct (no change) | 196 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 82 | `question_en` | Who fought the Battle of Saraighat? | Which force used the smaller boats in the Battle of Saraighat? |
| 82 | `question_as` | Battle of Saraighat কাৰ মাজত হৈছিল? | শৰাইঘাটৰ যুদ্ধত কোনটো বাহিনীয়ে তুলনামূলকভাৱে সৰু নাও ব্যৱহাৰ কৰিছিল? |
| 82 | `options_en` | the Ahoms and the British / the Ahoms and the British / the Ahoms and the Mughals / the Ahoms and the British | The British / The Mughals / The Ahoms / The Burmese |
| 82 | `options_as` | আহোম আৰু ব্ৰিটিছ / আহোম আৰু ব্ৰিটিছ / আহোম আৰু মোগল / আহোম আৰু ব্ৰিটিছ | ব্ৰিটিছ বাহিনী / মোগল বাহিনী / আহোম বাহিনী / মান বাহিনী |
| 83 | `question_en` | The Battle of Saraighat was fought between ___? | How many years apart were the battles of Alaboi and Saraighat, comparing their calendar years? |
| 83 | `question_as` | Battle of Saraighat ___ৰ মাজত হৈছিল? | আলাবৈ আৰু শৰাইঘাটৰ যুদ্ধ সংঘটিত হোৱা চন দুটাৰ মাজৰ ব্যৱধান কিমান বছৰ? |
| 83 | `options_en` | the Mughals and the Kochs / the Mughals and the Kochs / the Mughals and the Kochs / the Ahoms and the Mughals | 1 year / 4 years / 3 years / 2 years |
| 83 | `options_as` | মোগল আৰু কোচ / মোগল আৰু কোচ / মোগল আৰু কোচ / আহোম আৰু মোগল | 1 বছৰ / 4 বছৰ / 3 বছৰ / 2 বছৰ |
| 113 | `question_en` | Who fought the Battle of Alaboi? | Which two forces clashed at Alaboi in 1669? |
| 113 | `question_as` | Battle of Alaboi কাৰ মাজত হৈছিল? | 1669 চনত আলাবৈত কোন দুটা বাহিনীৰ মাজত যুদ্ধ হৈছিল? |
| 113 | `options_en` | the Ahoms and the Tai / the Ahoms and the Mughals / the Ahoms and the Tai / the Ahoms and the Tai | The Ahoms and the British / The Ahoms and the Mughals / The Mughals and the British / The Ahoms and the Burme… |
| 113 | `options_as` | আহোম আৰু তাই / আহোম আৰু মোগল / আহোম আৰু তাই / আহোম আৰু তাই | আহোম আৰু ব্ৰিটিছ / আহোম আৰু মোগল / মোগল আৰু ব্ৰিটিছ / আহোম আৰু মান |
| 114 | `question_en` | The Battle of Alaboi was fought between ___? | Near which present-day place in Kamrup was the Battle of Alaboi fought? |
| 114 | `question_as` | Battle of Alaboi ___ৰ মাজত হৈছিল? | কামৰূপৰ বৰ্তমানৰ কোন ঠাইৰ ওচৰত আলাবৈৰ যুদ্ধ হৈছিল? |
| 114 | `options_en` | the Ahoms and the Chutias / the Ahoms and the Chutias / the Ahoms and the Mughals / the Ahoms and the Chutias | Sualkuchi / Rangia / Dadara near Pacharia / Chaygaon |
| 114 | `options_as` | আহোম আৰু চুতীয়া / আহোম আৰু চুতীয়া / আহোম আৰু মোগল / আহোম আৰু চুতীয়া | শুৱালকুছি / ৰঙিয়া / পছৰীয়াৰ ওচৰৰ দদৰা / ছয়গাঁও |

## Explanations rewritten

4 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 82 | Which force used the smaller boats in the Battle of… | The row asks who fought the battle of saraighat. the row names a person or a post whose place … | The Kamrup district account compares the boats used by the two sides at Saraighat. The Mughal fleet had larger boats, while the A… |
| 83 | How many years apart were the battles of Alaboi and… | The row asks the battle of saraighat was fought between ___. the row describes a process, so t… | Alaboi was fought in 1669 and Saraighat in 1671. Subtract the earlier year from the later one to obtain 1671 − 1669 = 2. Counting… |
| 113 | Which two forces clashed at Alaboi in 1669? | The row asks who fought the battle of alaboi. the row names a person or a post whose place in … | After the Ahoms recovered Guwahati in 1667, Aurangzeb sent Ram Singh of Amber on a campaign into Assam. The Mughal army met the A… |
| 114 | Near which present-day place in Kamrup was the Batt… | The row asks the battle of alaboi was fought between ___. the row describes a process, so the … | Kamrup’s district history locates the battlefield near present-day Dadara in the Pacharia area. Sualkuchi also appears in the acc… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-history/ahom-kingdom/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
