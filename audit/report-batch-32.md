# Batch 32 — `data/content/articles/english.json`

## Summary

| | |
|---|---|
| Questions audited | **20** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 16 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 9 | `answer_en` | A conjunction is a word that joins words, phrases or sentences. Conjunctions are of three main types. Coordin… | A conjunction is a word that joins words, phrases or sentences. Conjunctions are of three main types. Coordin… |
| 9 | `answer_as` | সংযোজক হৈছে সেই শব্দ, যি শব্দ, বাক্যাংশ বা বাক্য সংযোগ কৰে। সংযোজক মূলত তিনিটা প্ৰকাৰৰ। Coordinating conjunct… | সংযোজক হৈছে সেই শব্দ, যি শব্দ, বাক্যাংশ বা বাক্য সংযোগ কৰে। সংযোজক মূলত তিনিটা প্ৰকাৰৰ। Coordinating conjunct… |
| 13 | `answer_en` | One word substitution means replacing a long phrase with a single word that has the same meaning. This is a v… | One word substitution means replacing a long phrase with a single word that has the same meaning. This is a v… |
| 13 | `answer_as` | এক-শব্দ প্ৰতিষ্ঠা মানে দীঘলীয়া বাক্যাংশক একে অৰ্থৰ এটা শব্দেৰে সলনি কৰা। অসমৰ প্ৰতিযোগিতামূলক পৰীক্ষাত এইটো … | এক-শব্দ প্ৰতিষ্ঠা মানে দীঘলীয়া বাক্যাংশক একে অৰ্থৰ এটা শব্দেৰে সলনি কৰা। অসমৰ প্ৰতিযোগিতামূলক পৰীক্ষাত এইটো … |
| 15 | `answer_en` | Spotting the error is one of the most important question types in Assam competitive exams, where a sentence i… | Spotting the error is one of the most important question types in Assam competitive exams, where a sentence i… |
| 15 | `answer_as` | ভুল চিনাক্তকৰণ অসমৰ প্ৰতিযোগিতামূলক পৰীক্ষাৰ আটাইতকৈ গুৰুত্বপূৰ্ণ প্ৰশ্ন ধৰণ, য'ত এটা বাক্য অংশত ভাগ কৰা থাকে… | ভুল চিনাক্তকৰণ অসমৰ প্ৰতিযোগিতামূলক পৰীক্ষাৰ আটাইতকৈ গুৰুত্বপূৰ্ণ প্ৰশ্ন ধৰণ, য'ত এটা বাক্য অংশত ভাগ কৰা থাকে… |
| 16 | `answer_en` | Sentence transformation means changing the structure of a sentence without changing its meaning. The most com… | Sentence transformation means changing the structure of a sentence without changing its meaning. The most com… |
| 16 | `answer_as` | বাক্য ৰূপান্তৰ মানে অৰ্থ নসলনিয়াকৈ বাক্যৰ গঠন সলনি কৰা। পৰীক্ষাত সোধা আটাইতকৈ সাধাৰণ ৰূপান্তৰবোৰ হৈছে simple… | বাক্য ৰূপান্তৰ মানে অৰ্থ নসলনিয়াকৈ বাক্যৰ গঠন সলনি কৰা। পৰীক্ষাত সোধা আটাইতকৈ সাধাৰণ ৰূপান্তৰবোৰ হৈছে simple… |

## Verification

```
python3 audit/audit_file.py data/content/articles/english.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
