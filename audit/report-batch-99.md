# Batch 99 — `data/content/gk/fall-of-kamarupa.json`

## Summary

| | |
|---|---|
| Questions audited | **15** |
| Questions corrected | **12** |
| — answer / options / question text fixed | 6 |
| — explanation rewritten | 12 |
| Questions already correct (no change) | 3 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 3 | `answer_en` | The western part of Kamarupa | The western part |
| 3 | `answer_as` | কামৰূপৰ পশ্চিম অংশ | পশ্চিম অংশ |
| 5 | `answer_as` | 12শ শতাব্দীৰ পিছত বিভাজন | 12শ শতাব্দীৰ পিছত কামতা আৰু আন ৰাজ্যলৈ বিভাজন |
| 7 | `answer_en` | The Khen dynasty (later the Koch dynasty) | The Khen dynasty |
| 7 | `answer_as` | খেন বংশ (পিছত কোচ বংশ) | খেন বংশ |
| 10 | `answer_en` | Kamata (near present-day Gosanimari/Cooch Behar) | Kamata (near Gosanimari/Cooch Behar) |
| 10 | `answer_as` | কামতা (বৰ্তমান গোচানীমাৰী/কোচবিহাৰ অঞ্চলৰ ওচৰত) | কামতা (গোচানীমাৰী/কোচবিহাৰৰ ওচৰত) |
| 11 | `question_en` | Which ruler of the Khen dynasty later revived the name Kamata? | Who founded the Khen dynasty of Kamata? |
| 11 | `question_as` | খেন বংশৰ কোন শাসকে পিছত কামতা নাম পুনৰুজ্জীৱিত কৰিছিল? | কামতাৰ খেন বংশ কোনে প্ৰতিষ্ঠা কৰিছিল? |
| 11 | `correct` | 1 | 0 |
| 11 | `answer_en` | Prithu | Niladhwaj |
| 11 | `answer_as` | পৃথু | নীলধ্বজ |
| 14 | `question_en` | The name 'Kamata' later gave rise to which modern region? | The name 'Kamarupa' later gave rise to which modern region? |
| 14 | `question_as` | 'কামতা' নামটো পিছত কোন আধুনিক অঞ্চলৰ নাম হৈছিল? | 'কামৰূপ' নামটোৰ পৰা পিছত কোনটো আধুনিক অঞ্চলৰ নাম হ'ল? |

## Explanations rewritten

12 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | The ancient kingdom of Kamarupa came to an end arou… | The unified Kamarupa kingdom declined during the 12th century AD and broke up into smaller sta… | The last Pala rulers lost authority through the twelfth century, and by about 1140 the valley had broken into smaller units that … |
| 1 | The final decline of Kamarupa was caused by? | Continuous external invasions combined with internal fragmentation weakened and finally ended … | External invasions from the west and internal fragmentation of the ruling family into rival branches left no single power able to… |
| 3 | The kingdom of Kamata emerged from which part of Ka… | The Kamata kingdom arose in the western part of the old Kamarupa territory. | The western portion, ruled from Kamarupanagara, passed to the line whose kings are called the Kamata rulers. |
| 4 | The decline of the Pala dynasty of Kamarupa was com… | The Pala line of Kamarupa ended with Vaidyadeva and further invasions from the west. | Vaidyadeva was the last effective Pala ruler, and the invasions that followed his death ended Pala authority in the region. |
| 5 | Which event is considered the final end of the unif… | The final end of a unified Kamarupa is dated to the fragmentation after the 12th century into … | By the twelfth century no single ruler controlled the valley, and that break-up is what historians treat as the end of the unifie… |
| 6 | The successors of Kamarupa in the east were known a… | In the east the successors of Kamarupa were independent kingdoms such as the Chutiya and Kacha… | In the east the Chutiya and Kachari rulers set up their own kingdoms as the old authority collapsed, and both later became major … |
| 7 | The Kamata kingdom was later ruled by which dynasty? | The Kamata kingdom was later ruled by the Khen dynasty and afterwards by the Koch dynasty. | The Khen dynasty held Kamata until Alauddin Hussain Shah defeated its last king in 1498, after which the Koch dynasty rose under … |
| 9 | The invasions of which kings weakened Kamarupa in t… | In the 11th-12th centuries invasions by the Senas and other western kings weakened Kamarupa. | Raids by the Sena kings and other western powers weakened the kingdom in the eleventh and twelfth centuries, on top of its intern… |
| 10 | After the fall of ancient Kamarupa, the Kamata king… | The capital of the Kamata kingdom was Kamata, identified near present-day Gosanimari in the Co… | The Kamata kings ruled first from Kamarupanagara and later from Kamatapur, which is identified with Gosanimari near Cooch Behar. |
| 11 | Who founded the Khen dynasty of Kamata? | The early Khen ruler Prithu is associated with reviving the name Kamata. | Niladhwaj established Khen rule at Kamata, and the line lasted until 1498 when Alauddin Hussain Shah defeated the last of its kin… |
| 13 | Historically, the fall of Kamarupa marked the begin… | Historically the fall of Kamarupa marks the beginning of the medieval period in Assam's histor… | With Kamarupa gone the record moves to the medieval kingdoms of the region, so historians treat that break as the start of the me… |
| 14 | The name 'Kamarupa' later gave rise to which modern… | The name Kamata is linked to the later Kamrup region and district of Assam. | The modern district name Kamrup continues the older Kamarupa, while Kamata belongs to the kingdom that came after it. |

## Verification

```
python3 audit/audit_file.py data/content/gk/fall-of-kamarupa.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
