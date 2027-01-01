# Batch answer-evidence-17 — `data/exam-mock-sets/adre-grade-4/set-5.json`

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
| 130 | `question_en` | Which state is known as the 'Land of the Golden Pagoda'? | The Golden Pagoda at Tengapani in Namsai district is located in which Indian state? |
| 130 | `question_as` | কোন ৰাজ্যক 'সোণালী পেগোডাৰ দেশ' বুলি জনা যায়? | নামচাই জিলাৰ তেঙাপানীত থকা সোণালী পেগোডাটো ভাৰতৰ কোনখন ৰাজ্যত অৱস্থিত? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 130 | The Golden Pagoda at Tengapani in Namsai district i… | The Golden Pagoda at Namsai is in Arunachal Pradesh, which is known by that description, so th… | The Golden Pagoda, also known as Kongmu Kham, stands at Tengapani in Namsai district of Arunachal Pradesh. Assam lies nearby, but… |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/adre-grade-4/set-5.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
