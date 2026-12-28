# Batch 1180 — `data/exams/dhs-dme-technical/technical-science/chemistry/polymers-materials/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **30** |
| Questions corrected | **12** |
| — answer / options / question text fixed | 5 |
| — explanation rewritten | 7 |
| Questions already correct (no change) | 18 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 12 | `options_as` | মেলামিন / বেকেলাইট / টেফলন / PVC | মেলামিন / বেকেলাইট / টেফলন / পিভিচি (PVC) |
| 15 | `options_as` | পলিথিন / মেলামিন / পলিষ্টাইৰিন / PVC | পলিথিন / মেলামিন / পলিষ্টাইৰিন / পিভিচি (PVC) |
| 18 | `options_as` | বেকেলাইট / পলিথিন / ষ্টাৰ্চ / PVC | বেকেলাইট / পলিথিন / ষ্টাৰ্চ / পিভিচি (PVC) |
| 19 | `options_as` | পলিষ্টাইৰিন / বেকেলাইট / পলিথিন / PVC | পলিষ্টাইৰিন / বেকেলাইট / পলিথিন / পিভিচি (PVC) |
| 25 | `options_as` | পলিথিন / PVC / নাইলন 6,6 / পলিষ্টাইৰিন | পলিথিন / পিভিচি (PVC) / নাইলন 6,6 / পলিষ্টাইৰিন |

## Explanations rewritten

7 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which of the following is a natural polymer? | Cellulose is a natural polymer found in plants. | Cellulose is built by plants from glucose units, so it is a natural polymer, while nylon and polythene come from factories. Starc… |
| 1 | Which of the following is a synthetic polymer? | Nylon is a synthetic polymer made in industries. | Nylon is made in a factory by joining diamine and diacid units, so it is a synthetic polymer; cellulose, silk and wool grow in na… |
| 2 | Polythene is a polymer of which monomer? | Polythene is formed by the polymerisation of ethene. | Polythene is made by joining many ethene molecules end to end, so its monomer is ethene. Vinyl chloride would give PVC instead. C… |
| 3 | Which of the following is a thermosetting plastic? | Bakelite is a thermosetting plastic that cannot be softened again by heating. | Bakelite sets hard on heating and cannot be softened again, which is what a thermosetting plastic does; polythene softens each ti… |
| 4 | Which of the following is a thermoplastic? | Polythene is a thermoplastic that softens on heating and can be moulded again. | Polythene softens on heating and hardens on cooling again and again, which is the mark of a thermoplastic; bakelite would set for… |
| 5 | The process of forming a large molecule (polymer) f… | Polymerisation is the process of joining small monomer units to form a polymer. | Polymerisation joins many small monomer molecules into one large molecule, as ethene becomes polythene; breaking a polymer apart … |
| 22 | The main disadvantage of synthetic plastics in the … | Most synthetic plastics are not broken down by microbes, so they accumulate as waste for centu… | Plastics do not rot because soil bacteria cannot break their carbon chains, so they stay in the ground for centuries and choke dr… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/technical-science/chemistry/polymers-materials/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
