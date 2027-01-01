# Batch answer-evidence-15 — `data/exams/adre-grade-4/general-knowledge-assam-gk/india-general-knowledge/india-rivers-mountains-states/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **279** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 276 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 195 | `question_en` | Which is the largest district of India by area? | Which district in Gujarat covers about 45,674 square kilometres and includes the Rann along India’s western f… |
| 195 | `question_as` | মাটিকালিৰ ভিত্তিত ভাৰতৰ আটাইতকৈ ডাঙৰ জিলা কোনখন? | ভাৰতৰ পশ্চিম সীমাত ৰণ অঞ্চল থকা গুজৰাটৰ কোনখন জিলাৰ মাটিকালি প্ৰায় 45,674 বৰ্গ কিলোমিটাৰ? |
| 195 | `correct` | 0 | 1 |
| 209 | `question_en` | Which Indian city is known as the 'City of Lakes'? | Which city is the capital of Madhya Pradesh and is known as the City of Lakes? |
| 209 | `question_as` | কোন ভাৰতীয় নগৰক 'হ্ৰদৰ নগৰ' বুলি জনা যায়? | উজনি হ্ৰদ আৰু নামনি হ্ৰদ থকা মধ্য প্ৰদেশৰ কোনখন ৰাজধানী চহৰ হ্ৰদৰ চহৰ নামেৰে জনাজাত? |
| 258 | `question_en` | Which state is known as the 'Land of the Golden Pagoda'? | The Golden Pagoda at Tengapani in Namsai district is located in which Indian state? |
| 258 | `question_as` | কোনখন ৰাজ্যক 'সোণালী পেগোডাৰ দেশ' বুলি জনা যায়? | নামচাই জিলাৰ তেঙাপানীত থকা সোণালী পেগোডাটো ভাৰতৰ কোনখন ৰাজ্যত অৱস্থিত? |
| 258 | `correct` | 3 | 1 |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 195 | Which district in Gujarat covers about 45,674 squar… | Leh is the largest district of India by area, in Ladakh. The other three are not this: Kutch i… | Kutch, also written Kachchh, covers a large tract of western Gujarat that includes the Rann. Leh lies in Ladakh. Barmer and Jaisa… |
| 209 | Which city is the capital of Madhya Pradesh and is … | Bhopal is known as the City of Lakes, for its upper and lower lakes. The other three are not t… | Bhopal is the capital of Madhya Pradesh. Its Upper Lake, also called Bhojtal, and its Lower Lake form a distinctive pair of water… |
| 258 | The Golden Pagoda at Tengapani in Namsai district i… | Assam is known as the Land of the Golden Pagoda, for its temples and monasteries. The other th… | The Golden Pagoda, also known as Kongmu Kham, stands at Tengapani in Namsai district of Arunachal Pradesh. Assam lies nearby, but… |

## Verification

```
python3 audit/audit_file.py data/exams/adre-grade-4/general-knowledge-assam-gk/india-general-knowledge/india-rivers-mountains-states/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
