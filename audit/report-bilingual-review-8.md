# Batch bilingual-review-8 — `data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography/physiography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **200** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 198 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 178 | `question_en` | Under the four-zone seismic map used in the Assam State Disaster Management Plan of 2022, in which seismic zo… | An earthquake starts beneath the Assam valley. What is the point on the ground vertically above the starting … |
| 178 | `question_as` | অসমৰ 2022 চনৰ ৰাজ্যিক দুৰ্যোগ ব্যৱস্থাপনা পৰিকল্পনাত ব্যৱহৃত চাৰিটা ভূকম্পীয় মণ্ডলৰ মানচিত্ৰ অনুসৰি অসম কোনট… | অসম উপত্যকাৰ তলত ভূমিকম্পৰ উৎপত্তি হ’লে উৎপত্তিস্থলৰ ঠিক উলম্ব ওপৰত ভূ-পৃষ্ঠত থকা বিন্দুটোক কি বোলা হয়? |
| 178 | `options_en` | Zone I / Zone V / Zone II / Zone III | Focus / Epicentre / Fault plane / Seismic zone |
| 178 | `options_as` | অঞ্চল 1 / অঞ্চল 5 / অঞ্চল 2 / অঞ্চল 3 | ভূমিকম্পৰ কেন্দ্ৰ / উপকেন্দ্ৰ / চ্যুতি তল / ভূমিকম্পপ্ৰৱণ অঞ্চল |
| 182 | `question_en` | Under the four-zone seismic map used in the Assam State Disaster Management Plan of 2022, which zone covers A… | During strong shaking, loose waterlogged sand on a river plain temporarily loses strength and behaves like a … |
| 182 | `question_as` | অসমৰ 2022 চনৰ ৰাজ্যিক দুৰ্যোগ ব্যৱস্থাপনা পৰিকল্পনাত ব্যৱহৃত চাৰিটা ভূকম্পীয় মণ্ডলৰ মানচিত্ৰ অনুসৰি অসম কোনট… | প্ৰবল কম্পনত নদীৰ সমভূমিৰ পানীৰে সংপৃক্ত ঢিলা বালিয়ে সাময়িকভাৱে শক্তি হেৰুৱাই তৰলৰ দৰে আচৰণ কৰে। এই প্ৰক্ৰি… |
| 182 | `options_en` | zone II only / zone III only / Zone V / zone I | Weathering / Deposition / Liquefaction / Evaporation |
| 182 | `options_as` | কেৱল মণ্ডল II / কেৱল মণ্ডল III / মণ্ডল V / মণ্ডল I | বতৰৰ প্ৰভাৱত শিলৰ ক্ষয় / অৱক্ষেপণ / তৰলীকৰণ / বাষ্পীভৱন |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 178 | An earthquake starts beneath the Assam valley. What… | The 2022 state plan places Assam in Zone V, the highest hazard class on its four-zone map. The… | The epicentre is located by projecting the underground focus vertically to the surface. The focus is where rupture begins, the fa… |
| 182 | During strong shaking, loose waterlogged sand on a … | The 2022 state plan places Assam in Zone V, the highest hazard class on its four-zone map. The… | Liquefaction occurs when shaking raises water pressure between loosely packed grains, weakening their contact. The ground may set… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-geography/physiography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
