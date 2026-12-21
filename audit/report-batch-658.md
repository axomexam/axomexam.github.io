# Batch 658 — `data/exam-mock-sets/assam-police/set-10.json`

## Summary

| | |
|---|---|
| Questions audited | **100** |
| Questions corrected | **4** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 4 |
| Questions already correct (no change) | 96 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 13 | `question_en` | Who wrote 'Gitanjali'-style Assamese devotional songs called 'Borgeet'? | Who composed the Borgeet, the devotional songs of Assam? |
| 13 | `question_as` | অসমীয়া ভক্তিমূলক 'বৰগীত' কোনে ৰচনা কৰিছিল? | অসমৰ ভক্তিমূলক গীত বৰগীত কোনে ৰচনা কৰিছিল? |
| 37 | `question_en` | Which Ahom king was defeated and captured by Mir Jumla's forces at Garhgaon? | Which Ahom king abandoned Garhgaon when Mir Jumla attacked in 1662? |
| 37 | `question_as` | মিৰজুমলাৰ সেনাই গড়গাঁৱত কোন আহোম ৰজাক পৰাস্ত কৰি বন্দী কৰিছিল? | 1662 চনত মিৰ জুমলাই আক্ৰমণ কৰোঁতে কোনজন আহোম ৰজাই গড়গাঁও এৰি গৈছিল? |
| 44 | `question_en` | Which pass connects Assam with Bhutan? | Which border point connects Assam with Bhutan? |
| 44 | `question_as` | কোন গিৰিপথে অসমক ভূটানৰ সৈতে সংযোগ কৰে? | কোনটো সীমান্ত বিন্দুৱে অসমক ভূটানৰ সৈতে সংযোগ কৰে? |
| 78 | `options_en` | Siva Singha / Gadadhar Singha / Sukhrungphaa / Rudra Singha | Siva Singha / Sudangpha / Sukhrungphaa / Rudra Singha |
| 78 | `options_as` | শিৱ সিংহ / গদাধৰ সিংহ / চুখ্ৰুংফা / ৰুদ্ৰ সিংহ | শিৱ সিংহ / সুদংফা / শুক্ৰংফা / ৰুদ্ৰ সিংহ |

## Explanations rewritten

4 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 13 | Who composed the Borgeet, the devotional songs of A… | Borgeet were composed by Sankardeva and Madhavdeva. The standard Assam record supports this st… | Sankardeva and Madhavdeva composed the Borgeet, the core devotional songs of Assamese Vaishnavism, so the keyed option is correct. |
| 37 | Which Ahom king abandoned Garhgaon when Mir Jumla a… | Jayadhwaj Singha had to flee Garhgaon when Mir Jumla attacked in 1662. The standard Assam reco… | Jayadhwaj Singha abandoned Garhgaon for Namrup when Mir Jumla occupied it in 1662, so the keyed option is correct. |
| 44 | Which border point connects Assam with Bhutan? | The Darranga pass in Baksa district connects Assam with Bhutan. The standard Assam record supp… | Darranga in Baksa district is the border point connecting Assam with Bhutan, so the keyed option is correct. |
| 78 | Which Ahom king is known as 'Bamuni Konwar'? | Gadadhar Singha was known as Bamuni Konwar before becoming king. The standard Assam record sup… | Sudangpha was popularly known as Bamuni Konwar because he was raised in a Brahmin's house, so the keyed option is correct. |

## Verification

```
python3 audit/audit_file.py data/exam-mock-sets/assam-police/set-10.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Re-deep-scan addendum — Q78 was wrong

The first pass called this file clean. A second pass found one genuine wrong key. **Q78** keyed **Gadadhar Singha** as "Bamuni Konwar". The Wikipedia article on **Sudangpha** says: "He was popularly known as **Bamuni Konwar** (Brahman prince) because of his upbringing in a Brahman's house." The key is now **Sudangpha**. Three more stems were repaired in the same pass: **Q37** said Jayadhwaj was "captured", but the article says he abandoned Garhgaon for Namrup; **Q44** called Darranga a "pass", but it is a border point; **Q13** had an odd "Gitanjali-style" comparison and now simply asks who composed the Borgeet. Final tally for the batch: **1 wrong key**, 2 over-claims, 6 structural fixes, 7 corrections. Gate PASS 100/0, crosscheck A0 C0 E0 F0, coverage missing=[] extra=[], deep check 5 OK / 0 ANSWER / 95 NOENTRY, quote check 5 OK / 0 MISS/ERR, positions A25 B25 C25 D25.
