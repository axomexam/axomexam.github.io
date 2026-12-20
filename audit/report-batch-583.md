# Batch 583 — `data/content/science/physical-chemistry.json`

## Summary

| | |
|---|---|
| Questions audited | **250** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 247 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 51 | `answer_en` | The energy released when ions combine to form a crystal lattice. | The energy required to separate one mole of an ionic crystal into its gaseous ions. |
| 51 | `answer_as` | আয়নবোৰ লগ হৈ ক্রিস্টেল জালিকা গঠন কৰোঁতে নির্গত হোৱা শক্তি। | এক ম’ল আয়নিক স্ফটিকক তাৰ গেছেৰ আয়নত পৃথক কৰিবলৈ প্ৰয়োজনীয় শক্তি। |
| 51 | `options_en` | The energy required to break a covalent bond. / The energy released when ions combine to form a crystal latti… | The energy required to break a covalent bond. / The energy required to separate one mole of an ionic crystal … |
| 51 | `options_as` | সমযোজী বান্ধনি ভাঙিবলৈ প্ৰয়োজনীয় শক্তি। / আয়নবোৰ লগ হৈ ক্রিস্টেল জালিকা গঠন কৰোঁতে নির্গত হোৱা শক্তি। / ইল… | সমযোজী বান্ধনি ভাঙিবলৈ প্ৰয়োজনীয় শক্তি। / এক ম’ল আয়নিক স্ফটিকক তাৰ গেছেৰ আয়নত পৃথক কৰিবলৈ প্ৰয়োজনীয় শক্… |
| 102 | `answer_en` | The movement of solvent from a region of lower concentration to higher concentration through a semipermeable … | The movement of solvent from a region of lower solute concentration to higher solute concentration through a … |
| 102 | `answer_as` | অৰ্ধভেদ্য পৰ্দাৰ মাজেৰে কম ঘনত্বৰ পৰা বেছি ঘনত্বৰ অঞ্চললৈ দ্ৰাৱকৰ গতি। | অৰ্ধপাৰগম্য পৰ্দাৰ মাজেৰে দ্ৰাৱক কম দ্ৰাৱ্য ঘনত্বৰ পৰা অধিক দ্ৰাৱ্য ঘনত্বৰ ফালে গতি কৰে। |
| 102 | `options_en` | The movement of solute from a region of lower concentration to higher concentration through a semipermeable m… | The movement of solute from a region of lower concentration to higher concentration through a semipermeable m… |
| 102 | `options_as` | অৰ্ধভেদ্য পৰ্দাৰ মাজেৰে কম ঘনত্বৰ পৰা বেছি ঘনত্বৰ অঞ্চললৈ দ্ৰাৱৰ গতি। / অৰ্ধভেদ্য পৰ্দাৰ মাজেৰে বেছি ঘনত্বৰ প… | অৰ্ধভেদ্য পৰ্দাৰ মাজেৰে কম ঘনত্বৰ পৰা বেছি ঘনত্বৰ অঞ্চললৈ দ্ৰাৱৰ গতি। / অৰ্ধভেদ্য পৰ্দাৰ মাজেৰে বেছি ঘনত্বৰ প… |
| 244 | `question_en` | What is the standard state condition? | What temperature is usually used in thermochemical tables? |
| 244 | `question_as` | প্রামাণিক অৱস্থাৰ চর্ত কি? | তাপৰসায়নিক তালিকাত সাধাৰণতে কি উষ্ণতা ব্যৱহাৰ কৰা হয়? |
| 244 | `answer_en` | 1 atmosphere pressure and 25°C (298 K). | 25°C (298 K). |
| 244 | `answer_as` | 1 বায়ুমণ্ডলীয় চাপ আৰু 25°C (298 K)। | 25°C (298 K)। |
| 244 | `options_en` | 1 atmosphere pressure and 0°C (273 K). / 1 atmosphere pressure and 100°C (373 K). / 1 atmosphere pressure and… | 0°C (273 K). / 100°C (373 K). / 25°C (298 K). / 273°C (546 K). |
| 244 | `options_as` | 1 বায়ুমণ্ডলীয় চাপ আৰু 0°C (273 K)। / 1 বায়ুমণ্ডলীয় চাপ আৰু 100°C (373 K)। / 1 বায়ুমণ্ডলীয় চাপ আৰু 25°C … | 0°C (273 K)। / 100°C (373 K)। / 25°C (298 K)। / 273°C (546 K)। |

## Verification

```
python3 audit/audit_file.py data/content/science/physical-chemistry.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
